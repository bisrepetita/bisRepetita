# Reprise : Bis Repetita (site)
Mise à jour : 2026-12-16

## Où on en est
- **Refonte en production** depuis le 16 déc. : PR n°1 fusionnée dans `main` (merge commit `da2a790`). On continue sur la branche `refonte-2026` ; la remettre dans `main` (fast-forward ou PR) pour chaque mise en ligne.
- Réponses de Nicolas du 1er déc. (page de questions, collection `reponses`) reportées sur le site et les articles : Small Group « sur demande » (pas de grille reçue, pack retiré), pack Round by Round 10 = CHF 300, bon cadeau dès 8 ans, « quelle boxe » sans thèse boxe anglaise d'abord, avis self-défense et team building, brouillon du 20 oct. corrigé.
- Nouvelle DA des images du blog (N&B éditorial, sans texte, Gemini `nano-banana-pro-preview`) : DA dans `docs/design/moodboard.md` et `visual/presets.yaml`, table `docs/design/blog-images-v2.md`. 29 couvertures et 9 images inline intégrées et commitées (`4735cbf`), **pas encore en prod**.
- Meeeters (réseau de backlinks suisses) branché : serveur MCP `meeeters` (config locale Claude). Aucun lien à poser au 16 déc., rédaction rouvre le 17 déc. Méthode : `demarrer` puis `prochaine_etape` ; ne jamais `publier` sans oui de Jon. GSC fraîche : `.seo-data/meeeters-gsc-{90j,28j}-2026-12-16.json`.

## Livrables à appliquer
1. **Audit** `docs/seo/audit-articles-2026-12.md` : 3 à garder, 13 à rafraîchir, 6 à fusionner (301 : massive → effet ; guide DRH → activités entreprise ; prix programme entreprise → team building ; cadres → burn-out ; équipement → premier cours ; studio privé vs salle → brouillon « privé, petit groupe ou collectif » le jour de sa sortie), 0 suppression. 6 articles absents de Google (3 jamais découverts : règles, quelle boxe, âge).
2. **Plan** `docs/seo/plan-editorial-2027.md` : semaine du 5 janv. = fusion massive → effet, liens des piliers vers les 3 articles non découverts, demande d'indexation GSC (Jon) ; 12 janv. = 3 fusions entreprise ; 19 janv. = quick wins femmes. Puis 1 article/semaine le mardi + Meeeters le 1er jeudi du mois ; brouillons santé seulement avec relecteur.
3. **Images** : 29 couvertures + 9 inline v2 en prod. 32 images inline restantes en attente (crédits Gemini épuisés, clé OpenAI expirée) : sujets prêts dans `visual/.generations/blog-v2-inline-pending.tsv`, alt dans `docs/design/blog-images-v2.md`, relance décrite là (Python avec python-dotenv, Pillow, PyYAML). Leurs emplacements sont des commentaires `TODO:image v2 en attente` (24 étaient des 404 en prod). Les 6 anciens « portraits de Nicolas » : préférer une vraie photo de `src/assets/`.

## Prochaine action
Appliquer la semaine du 5 janv. de l'audit (fusion massive → effet + redirection `vercel.json`, liens depuis les piliers), build, fusionner dans `main`, vérifier sur bisrepetita.ch.

## Vérifications (16 déc.)
- `npm run build` : 139 pages, ok. `npx eslint .` : 0 erreur, 6 avertissements. `npm run typecheck` : ok. `npm run test` : aucun test.
- Liens internes du `dist` : 0 cassé (la 404 `/politique-de-confidentialite` est corrigée par la nouvelle page).
- Prod : `/politique-de-confidentialite` 200, `/tarifs` affiche CHF 300, `/about` `/cours-gratuit` `/nicolas-de-boccard` `/blog/cours-de-boxe-geneve-guide-debutant` en 308, HSTS et X-Frame présents ; captures accueil mobile et bureau sans débordement (`design/shots/`).
- Garde-fou SEO (avant/après refonte) : seulement les écarts connus, `/cours-gratuit` disparu mais redirigé.
- Non vérifié : envoi réel du formulaire de contact en prod (API identique, nouveaux sujets seulement).

## État non commité
Branche `refonte-2026` = `main` (`c588b26`) ; seuls ce handoff et les deux documents d'audit/plan sont commités après.

## Bloquants et actions du propriétaire
- Adresses des sites Wildcat (Muay Thai, Thaïlande) et physio, pour les articles croisés.
- Images : recharger les crédits Gemini (https://aistudio.google.com/projects) ou renouveler `OPENAI_API_KEY` dans Bitwarden.
- À faire relire : `/politique-de-confidentialite` (rédigée à partir du code, pas par un juriste).
- Nicolas : grille de prix Small Group ; post-partum (réponse « Non » ambiguë) ; assurance RC des mineurs (parent-enfant bloqué) ; accords écrits des coachs pour signer de leur prénom ; avis Pilates et cardio-boxe et raison des rounds de 2 min sans réponse ; coordonnées des CGV (`.com` / 078) différentes du site (`.ch` / 076), à ne pas fusionner sans lui (`docs/business/profile.md`).
- Jon : appeler Nicolas (manifeste, plan de reprise en 6 semaines) ; rebuild Vercel planifié pour les articles programmés.

## En production
https://bisrepetita.ch = `main` (`c588b26`) : refonte + couvertures v2 vérifiées en ligne (200).
