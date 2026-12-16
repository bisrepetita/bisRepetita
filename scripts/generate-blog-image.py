"""Pilote du lot blog v2 : une image via le runtime generate-images, puis post-traitement N&B (preset `post`).
usage : python3 scripts/generate-blog-image.py PROVIDER PRESET SLUG OUT_PATH "SUBJECT" [REF ...]
dépendances : python-dotenv Pillow PyYAML ; clés GEMINI_API_KEY / OPENAI_API_KEY dans l'environnement."""
import io, sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path.home() / ".claude/skills/generate-images/scripts"))
import yaml
from PIL import Image, ImageChops, ImageFilter, ImageOps
from render_prompt import render_prompt
from gemini_client import generate as gemini_generate
from openai_client import generate as openai_generate

PROJECT = Path(__file__).resolve().parent.parent
provider, preset, slug, out, subject, *refs = sys.argv[1:]
out = Path(out)
job = render_prompt(PROJECT, preset, subject, {"text_mode": "none"})
meta = job["metadata"]
if refs:
    meta["reference_images"] = refs  # relative to project root, like the preset
    ref0 = PROJECT / refs[0]
else:
    meta["reference_images"] = None
    ref0 = PROJECT / "visual/refs/studio-nb-window.webp"
raw = Path(tempfile.mkdtemp()) / out.name  # raw model output stays outside the repo
fn = openai_generate if provider == "openai" else gemini_generate
fn(prompt_text=job["prompt_text"], reference_image_path=ref0, output_path=raw,
   log_dir=PROJECT / "visual/.generations", slug=slug, preset=f"{preset}-{provider}", quality=95, metadata=meta)

post = yaml.safe_load(open(PROJECT / "visual/presets.yaml"))["presets"][preset]["post"]
src = Image.open(raw); print("raw size", src.size)
im = src.convert("L")
im = ImageOps.fit(im, (post["width"], post["height"]), Image.LANCZOS)  # centre crop to exact size
if post.get("grain"):  # one shared film grain for the whole series
    noise = Image.effect_noise(im.size, post["grain"]).filter(ImageFilter.GaussianBlur(0.5))
    im = ImageChops.add(im, noise, 1, -128)
for q in (82, 76, 70, 64, 58):
    buf = io.BytesIO(); im.save(buf, "WEBP", quality=q, method=6)
    if buf.tell() <= post["max_kb"] * 1024: break
out.parent.mkdir(parents=True, exist_ok=True)
out.write_bytes(buf.getvalue())
print(f"OK {out} {im.size} {buf.tell()//1024}KB q={q}")
