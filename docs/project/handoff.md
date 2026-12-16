# Reprise : Bis Repetita (site)
Mise à jour : 2026-12-16

## Où on en est
- **Refonte en production** depuis le 16 déc. : PR n°1 fusionnée dans `main` (merge commit `da2a790`). On continue sur la branche `refonte-2026` ; la remettre dans `main` (fast-forward ou PR) pour chaque mise en ligne.
- Réponses de Nicolas du 1er déc. (page de questions, collection `reponses`) reportées sur le site et les articles : Small Group « sur demande » (pas de grille reçue, pack retiré), pack Round by Round 10 = CHF 300, bon cadeau dès 8 ans, « quelle boxe » sans thèse boxe anglaise d'abord, avis self-défense et team building, brouillon du 20 oct. corrigé.
- Nouvelle DA des images du blog (N&B éditorial, sans texte, Gemini `nano-banana-pro-preview`) : DA dans `docs/design/moodboard.md` et `visual/presets.yaml`, table `docs/design/blog-images-v2.md`. 29 couvertures et 9 images inline intégrées et commitées (`4735cbf`), **pas encore en prod**.
- Meeeters (réseau de backlinks suisses) branché : serveur MCP `meeeters` (config locale Claude). Aucun lien à poser au 16 déc., rédaction rouvre le 17 déc. Méthode : `demarrer` puis `prochaine_etape` ; ne jamais `publier` sans oui de Jon. GSC fraîche : `.seo-data/meeeters-gsc-{90j,28j}-2026-12-16.json`.

## Travaux lancés en fin de session (résultat sur disque, à relire)
1. **Images** : un agent refaisait les 33 images inline restantes (ancien style couleur) dans `public/images/blog/v2/` et complétait la table `docs/design/blog-images-v2.md`, avec des alt qui ne nomment personne. Vérifier ce qui est arrivé (`git status`), relire quelques images, puis remplacer les `![…](/images/blog/{slug}-{n}.webp)` par les v2 et leurs alt.
2. **Audit + plan éditorial** : un agent écrivait `docs/seo/audit-articles-2026-12.md` (verdict par article : garder / rafraîchir / fusionner / supprimer + 301) et `docs/seo/plan-editorial-2027.md` (clusters femmes et entreprises, SERP et concurrents, calendrier dès le 5 janv. 2027, format CRISP, créneau Meeeters, articles croisés Wildcat / physio). Si absents ou incomplets : relancer.

## Prochaine action
Relire les deux livrables ci-dessus, puis : poser les fusions et redirections (`vercel.json`), reprogrammer les 7 brouillons selon le calendrier, intégrer les images inline v2, build, fusionner dans `main`, vérifier sur bisrepetita.ch (mobile + bureau).

## Vérifications (16 déc.)
- `npm run build` : 139 pages, ok. `npx eslint .` : 0 erreur, 6 avertissements. `npm run typecheck` : ok. `npm run test` : aucun test.
- Liens internes du `dist` : 0 cassé (la 404 `/politique-de-confidentialite` est corrigée par la nouvelle page).
- Prod : `/politique-de-confidentialite` 200, `/tarifs` affiche CHF 300, `/about` `/cours-gratuit` `/nicolas-de-boccard` `/blog/cours-de-boxe-geneve-guide-debutant` en 308, HSTS et X-Frame présents ; captures accueil mobile et bureau sans débordement (`design/shots/`).
- Garde-fou SEO (avant/après refonte) : seulement les écarts connus, `/cours-gratuit` disparu mais redirigé.
- Non vérifié : envoi réel du formulaire de contact en prod (API identique, nouveaux sujets seulement).

## État non commité
Branche `refonte-2026`, en avance sur `main` de 3 commits (brouillon du 20 oct., images v2, ce handoff). Fichiers que les agents ont pu ajouter après `4735cbf` : `public/images/blog/v2/*`, `docs/design/blog-images-v2.md`, `docs/seo/audit-articles-2026-12.md`, `docs/seo/plan-editorial-2027.md`.

## Bloquants et actions du propriétaire
- Adresses des sites Wildcat (Muay Thai, Thaïlande) et physio, pour les articles croisés.
- Clé OpenAI expirée dans Bitwarden (`OPENAI_API_KEY`) : à renouveler si on veut comparer avec Gemini.
- À faire relire : `/politique-de-confidentialite` (rédigée à partir du code, pas par un juriste).
- Nicolas : grille de prix Small Group ; post-partum (réponse « Non » ambiguë) ; assurance RC des mineurs (parent-enfant bloqué) ; accords écrits des coachs pour signer de leur prénom ; avis Pilates et cardio-boxe et raison des rounds de 2 min sans réponse ; coordonnées des CGV (`.com` / 078) différentes du site (`.ch` / 076), à ne pas fusionner sans lui (`docs/business/profile.md`).
- Jon : appeler Nicolas (manifeste, plan de reprise en 6 semaines) ; rebuild Vercel planifié pour les articles programmés.

## En production
https://bisrepetita.ch = `main` (`da2a790`), refonte complète. Les images v2 et la suite partiront au prochain merge.
