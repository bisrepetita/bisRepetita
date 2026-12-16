# Architecture : Bis Repetita (site)

## En une phrase
Site statique Astro 5 en français (`fr_CH`), déployé par Vercel, qui fait réserver sur l'application de Nicolas (`app.bisrepetita.ch`) et capte la recherche locale à Genève.

## Composants et frontières

- **Astro 5** (statique, `trailingSlash: "never"`), **Tailwind CSS v4** par le plugin Vite (`@tailwindcss/vite`) : pas de `tailwind.config.js`, tout est dans `src/styles/global.css` (directive `@theme`).
- **GSAP 3 + ScrollTrigger** pour les animations, **TypeScript strict** (`astro/tsconfigs/strict`).
- **Vercel** : production et prévisualisations par branche ; `api/contact.js` est la seule fonction serveur (formulaire de contact) ; redirections et en-têtes dans `vercel.json`.
- **Plausible** (mesure d'audience sans cookie), chargé dans `BaseLayout`.
- La réservation et le paiement vivent dans l'application de Nicolas, hors de ce dépôt : le site n'y fait que des liens.

### Plan du site

```
bisrepetita.ch/
├── /                                → Accueil
├── /studio                          → Le lieu, équipements, localisation
├── /tarifs                          → Grille tarifaire
├── /contact                         → Formulaire de contact + carte
├── /cgv, /politique-de-confidentialite
├── /cours-de-boxe-geneve            → Page pilier SEO (guide débutant, profils, FAQ)
├── /services/                       → Index des programmes
│   ├── coaching-prive (hub), coaching-solo, coaching-duo-trio, small-group-training,
│   ├── coaching-boxe-domicile, round-by-round (collectif, 8 max, 50 min),
│   └── corporate (+ team building), boxe-femme
├── /blog/, /blog/[slug], /blog/category/[category], /blog/tags/[tag]
├── /styleguide                      → Guide visuel interne
└── /404
```

Pages piliers du maillage interne : `/cours-de-boxe-geneve` (débutants, femmes, reconversion, compétiteur), `/services/boxe-femme` (« boxe femme Genève »), `/services/corporate` (« team building boxe Genève »). Les articles de chaque groupe pointent vers leur pilier ; détail dans `docs/seo/maillage.md`.

### Organisation du code

- `BaseLayout.astro` enveloppe chaque page : Inter (Google Fonts, axe opsz), GSAP, Navbar (barre blanche + panneau « Cours »), Footer. Chaque page passe un objet `metadata` pour le SEO.
- Les pages assemblent des **widgets** (`src/components/widgets/`, sections entières, enveloppées dans `WidgetWrapper.astro`) et des **primitives** (`src/components/ui/`). Interfaces dans `src/types/types.d.ts`.
- SEO : `src/components/seo/Seo.astro` (meta, OG) et `Schema.astro` (JSON-LD : WebSite, BlogPosting, SportsActivityLocation, Service, Person, FAQPage).
- Configuration centrale (contact, navigation, réseaux, carte) : `src/config/site.ts`.
- Animations : `src/utils/gsap.ts`, toujours dans `gsap.matchMedia()` avec `prefers-reduced-motion` ; attributs `data-split`, `data-photo-reveal`, `data-parallax`, `data-clip-grow`, `data-follow`, classes `.gsap-reveal`, `.gsap-stagger-cards`.

## Données
- Articles : collection `src/content/blog/*.{md,mdx}` (`src/content.config.ts`), frontmatter title, description, pubDate, author, image, tags, category. Brouillons dans `content/_drafts/blog/`.
- Données personnelles : seulement le formulaire de contact, transmis par `api/contact.js`, rien de stocké dans le dépôt.

## Invariants
- SEO : la règle est dans `PRODUCT.md` (Capabilities and Constraints). Garde-fou après chaque build : `node scripts/seo-snapshot.mjs dist > design/seo-after.json && node scripts/seo-diff.mjs design/seo-before.json design/seo-after.json`.
- Le système visuel est dans `DESIGN.md` (il fait foi).
- Imports relatifs (pas d'alias de chemin).

## Environnements et déploiement
- Travail sur `refonte-2026` ; mise en production = pousser `refonte-2026` en avance rapide sur `main`, que Vercel déploie sur `bisrepetita.ch`. Retour arrière : redéployer la version précédente dans Vercel.
- Un déploiement est fini quand l'URL publique montre le changement.

## Sécurité
- Seule surface publique dynamique : `api/contact.js`.
- Secrets dans `.env` (non versionné) ou Bitwarden Secrets Manager.
