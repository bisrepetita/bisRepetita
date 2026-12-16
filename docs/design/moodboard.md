---
extends: identity
base_style: editorial-cinematic
typography:
  in_image: "Aucune. Les images ne portent ni texte, ni chiffre, ni logo ; le titre vit dans la page (Inter, voir DESIGN.md)."
photography:
  color_grade: "true monochrome black-and-white photograph, neutral grey scale with no colour cast, no sepia, no warm or cool tint; clean whites, rich mid-greys, blacks kept to small areas"
  lighting: "soft natural daylight from a large window or an overcast skylight, gentle directional falloff, open shadows; the frame reads light and airy overall, never dark or moody"
  grain: "fine, even 35mm film grain, identical across the series; moderate contrast, matte blacks, no crushed shadows, no HDR"
  location: "a quiet private boxing studio: pale off-white or light grey walls, large windows, matte dark rubber floor with a few thin painted lines, black heavy bags, a simple pale wooden bench; uncluttered, no posters, no signage"
  composition: "fashion lookbook framing: straight horizon, right angles, generous negative space, one clear subject; full-bleed photograph, no border or frame; people cropped boldly (hands, torso, legs, back) rather than a centred face"
  people: "ordinary real-looking adults in plain unbranded sportswear in black, white or grey; faces turned away, out of frame, in shadow or softly out of focus, never a sharp frontal portrait, never a look-alike of a real or famous person; calm, controlled, never aggressive or sexualised"
  equipment: "plain black or white boxing gloves and pads, white hand wraps, completely plain black heavy bags, plain trainers and clothing without stripes; no brand, no lettering, no logo, no white marks or emblems on any object"
  mood: "calm, precise, premium, quiet concentration; repetition and control rather than spectacle"
  lens: "35mm or 50mm prime, natural perspective, moderate depth of field"
negatives:
  - "any text, letters, words, numbers, signage, watermark, caption"
  - "logo, brand mark, pseudo-logo, emblem, three stripes or lettering on clothing, shoes, gloves, pads or heavy bags"
  - "colour, sepia, gold, yellow, warm or cool tint, brown leather"
  - "dominant black background, dark moody gym, spotlight, rim light, glow, haze, smoke, lens flare"
  - "boxing ring under lights, crowd, competition, sparring, a punch landing on a person, blood, injury"
  - "vignette, border, frame, rounded corners, collage, split screen"
  - "sharp frontal face portrait, celebrity look-alike, stock photo smile, exaggerated sweat"
  - "HDR, oversaturated, plastic skin, CGI"
references:
  default_style: refs/studio-nb-window.webp
  series_anchor: refs/blog-v2-series-anchor.webp
  legacy_do_not_use:
    - refs/blog-cover-style.webp
    - refs/portrait-ambient.webp
    - refs/scene-wide.webp
---

# Moodboard — Bis Repetita

> Extension d'`identity.md` ; l'interface est décrite dans `DESIGN.md` (fait foi pour la cohérence site/image).
> Lu par `generate-images`, `generate-cover`. Presets : `visual/presets.yaml`. Journal : `visual/.generations/`.
> La v1 (photo couleur earthy + titre collé en surimpression PIL, or #B8A47E, Bricolage) est abandonnée.

## ADN visuel

Le blog suit le « lookbook suisse » du site : photographie noir et blanc neutre, lumière du jour douce, beaucoup d'air, angles droits, image bord à bord. Une image dit une seule chose : un geste, une matière, une posture. Le grain, le contraste et la lumière sont les mêmes d'une image à l'autre ; c'est la série qui fait le haut de gamme.

**Aucun texte dans l'image** (`text_mode: none` sur tous les presets blog) : ni titre, ni chiffre décoratif, ni logo, ni filigrane. Le titre de l'article est posé par la page.

## Références

| Fichier | Rôle | Fidélité |
|---|---|---|
| `visual/refs/studio-nb-window.webp` (copie de `src/assets/ambiance-bis-repetita.webp`, vraie photo du studio) | ton, grain, lumière de fenêtre | `style` |
| `visual/refs/blog-v2-series-anchor.webp` (cover v2 validée) | cohérence de série | `style` |
| `design/references/` (Kanso, DAS Studio, Zara) | air, angles droits, bord à bord | `inspiration` |
| `src/assets/*` (studio réel) | lieu et ambiance | `inspiration` ; jamais pour reproduire une personne réelle |

Les anciennes refs (`blog-cover-style`, `portrait-ambient`, `scene-wide`) restent sur disque pour le preset GMB et l'historique ; ne plus les utiliser pour le blog.

## Personnes

- Adultes ordinaires, tenue unie sans marque. Visage de dos, hors cadre, dans l'ombre ou flou : jamais un portrait frontal net d'une personne inventée.
- Jamais Nicolas ni un membre de l'équipe : leurs portraits viennent de vraies photos (`src/assets/`).
- Sujet santé (règles, ménopause) : pas de personne générée présentée comme cliente ; préférer nature morte, studio vide ou corps cadré sans visage.
- Pas de contact entre deux personnes autre que gants contre pattes d'ours.

## Sujets interdits

Sparring, coup porté sur une personne, ring sous projecteurs, foule, blessure, sang ; fond noir dominant, or, halo, glow ; équipement à logo ; balance, mètre ruban et autres clichés « perte de poids ».

## Notes prompt-engineering

- Les overrides `photography` ci-dessus sont injectés après le bloc `editorial-cinematic` ; les négatifs s'ajoutent aux siens.
- La cover est recadrée au centre en 16:9 (1536x864), l'inline en 4:3 (1200x900) : garder le sujet dans la bande centrale.
- Gemini n'accepte qu'une référence (`studio-nb-window`) ; `reference_images` (deux ancres, dont la cover de série) ne sert qu'à OpenAI.
- Post-traitement systématique (`scripts/generate-blog-image.py`) : conversion en niveaux de gris (garantit l'absence de dominante), recadrage aux dimensions du preset, grain gaussien commun (`post.grain`, les modèles rendent une image trop lisse et inégale d'une image à l'autre), webp < 200 Ko.
