# Lot blog v2 : verdicts

Fournisseur : gemini `nano-banana-pro-preview`, référence `visual/refs/studio-nb-window.webp`. Prompt complet de chaque essai : JSON voisin (`*-{slug}-blog-*-gemini.json`).
OpenAI : 3 essais refusés (401 `expired_secret_key`), aucune image.

## Tests (3 covers, une itération)

- boxe-femme-geneve-guide-complet : retenue (devient `refs/blog-v2-series-anchor.webp`).
- sport-en-entreprise-geneve-guide-drh : retenue ; profils visibles mais flous au second plan.
- cardio-boxe-ou-boxe-technique : retenue.
- Seul ajustement après test : grain commun ajouté au post-traitement (rendu trop lisse).

## Rejets et reprises

| image | essai | verdict |
|---|---|---|
| a-quel-age-commencer-la-boxe | 1 | rejet : une seule paire de gants, le sujet (enfant / adulte) n'est pas lisible |
| cours-boxe-prive-petit-groupe-collectif | 1 | rejet : pantalon à trois bandes (marque évoquée) |
| premier-cours-de-boxe-preparation | 1 | rejet : composition cassée (bloc collé au milieu de l'image) |
| premier-cours-de-boxe-preparation | 2 | rejet : visage visible, gants informes |
| seance-boxe-femme-specificites | 1 | rejet : visage de trois quarts net |
| team-building-boxe-geneve-cohesion-equipe | 1 | rejet : gants et avant-bras incohérents |
| boxe-regles-cycle-menstruel-3 | 1 | rejet : logo lisible sur le sac |
| boxe-regles-cycle-menstruel-4 | 1 | rejet : pseudo-logos sur les sacs |
| boxe-menopause-os-equilibre-4 | 1 | rejet : profil visible et coach de face (sujet santé) |
| boxe-preparation-course-escalade-4 | 1 | rejet : chaussures à bandes de marque |
| seance-boxe-femme-specificites-4 | 1 | rejet : main en trop près des pieds |

Toutes les autres images : retenues au premier essai. Retenues avec réserve : section « Qualité à surveiller » de `docs/design/blog-images-v2.md`.

## Inline existantes (deuxième lot)

32 demandes refusées par Gemini (`RESOURCE_EXHAUSTED` : crédits prépayés épuisés), aucune image produite. Sujets en attente : `blog-v2-inline-pending.tsv`.
