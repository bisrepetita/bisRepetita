# Bis Repetita (site) : instructions

## Lire avant de travailler
1. `docs/project/handoff.md` (état courant).
2. `harness.toml` : taille, commandes, chemins de la doc.
3. Selon la tâche : `docs/project/index.md`, `PRODUCT.md` (produit), `docs/project/architecture.md`, `DESIGN.md` (système visuel, il fait foi), carte ou plan en cours dans `docs/plans/`.

La conversation et les décisions récentes du propriétaire priment sur les documents.

## Objectif
Site du studio de boxe de Nicolas de Boccard à Genève : public, but et positionnement dans `PRODUCT.md`. Il porte aussi le blog et, à partir de 2027, le plan d'acquisition (`docs/plans/acquisition-2027/`).

## Stack et commandes
Astro 5, Tailwind CSS v4, GSAP, TypeScript strict, Vercel (détail dans l'architecture).

Commandes : `[commands]` de `harness.toml`, seule source. Hors contrôle : `npm run dev` (serveur local, port 4321), `npm run preview`, `npm run fix` (Prettier puis ESLint).

## Conventions
- Tout le contenu et le texte d'interface en français.
- Icônes `lucide` et `tabler` via `astro-icon` (`<Icon name="lucide:arrow-right" />`).
- Images optimisées dans `src/assets/`, fichiers statiques dans `public/`.
- Variables inutilisées : préfixe `_`.
- Spec d'une fonctionnalité = sa fiche dans `docs/features/` ; plans dans `docs/plans/`. Jamais de dossier docs/superpowers/.
- Contexte SEO : `docs/seo/` (plan éditorial, maillage, audits) ; voix et preuves : `docs/brand/` et `docs/business/`.

## Documentation
Une fonctionnalité n'est terminée qu'avec sa doc, dans le même commit que le code. Chemins : `[docs]` de `harness.toml` ; règles d'écriture et décisions : `~/.claude/rules/docs.md`.

1. **Fiche** `docs/features/<slug>.md` (modèle : `docs/features/_modele.md`), tenue à jour à chaque changement de comportement.
2. **`CHANGELOG.md`** : une ligne sous `[Non publié]`, écrite pour l'utilisateur.
3. **Index** `docs/project/index.md` : statut et lien de la fiche.
4. **Décision** de produit ou d'architecture : une entrée dans `docs/project/decisions.md`.

Contrôle : `python3 tools/doc-check.py --fast` après chaque changement de doc, `--check` avant une fusion (la CI le lance aussi).

## Interdits et garde-fous
- Mise en production (pousser sur `main`) : seulement à la demande de Jon.
- Envoi réel du formulaire de contact, message à Nicolas ou à un client : accord de Jon d'abord.
- Changement d'URL, de title, de H1, de JSON-LD ou de redirection : décision d'abord, puis le garde-fou SEO de l'architecture.
- Secrets dans `.env` ou Bitwarden, jamais dans git. `docs/_research/` contient des conversations privées : ne pas les versionner.
- Ne jamais abaisser la barre pour passer au vert. Dans le diff, ces cinq gestes demandent l'accord du propriétaire : un seuil baissé ou un contrôle retiré ; un test désactivé, supprimé ou vidé de ses assertions ; un `ignore` ou `disable` ajouté (linter, typage, couverture, scanner de sécurité) ; un travail inachevé déguisé (stub, `catch` vide, `TODO` à la place du code) ; une exception ajoutée à une règle.
- Resserrer en silence, relâcher à voix haute : durcir un contrôle ne demande rien ; l'assouplir s'annonce, avec la raison.
- Ne jamais écraser un plan qui a encore des cases ouvertes : même travail, le mettre à jour ; autre travail, s'arrêter et demander.

## Cycle
`resume-project` → `deliver-plan` (un plan par session) ou `wayfinder` (carte en cours) → `wrap-session`.

- Design : `design-references`, puis `/impeccable`, qui tient `DESIGN.md`. Animations : `animations`, `gsap-core` et `gsap-scrolltrigger`.
- Revue d'interface : `review-ui`. Revue de code : `/code-review` ; `ponytail-review` avant de fusionner une branche importante.
