# Images du blog, v2 (N&B éditorial, sans texte)

## Direction retenue

Photographie noir et blanc neutre, lumière du jour douce par une grande fenêtre, studio clair (murs pâles, sol mat foncé à filets, sacs noirs unis, banc en bois clair), beaucoup d'air, image bord à bord, grain de film commun à toute la série. Aucun texte, chiffre, logo ni filigrane dans l'image : le titre est posé par la page. Personnes cadrées sans visage net (de dos, hors cadre, profil flou) ; sujets santé (règles, ménopause) traités en nature morte ou de dos. Règles complètes : `docs/design/moodboard.md` ; presets `blog-cover` et `blog-inline` : `visual/presets.yaml`.

## Fournisseur et production

- Gemini, modèle `nano-banana-pro-preview` (runtime `generate-images`), une référence de style : `visual/refs/studio-nb-window.webp` (vraie photo du studio).
- OpenAI (`gpt-image-2.6-sunburst`) non évalué : la clé `OPENAI_API_KEY` de Bitwarden est expirée (`expired_secret_key`). À comparer quand une clé valide existe ; les presets savent déjà l'utiliser (`defaults.ai_provider`).
- Pilote : `scripts/generate-blog-image.py` (rendu, puis niveaux de gris, recadrage centré, grain, webp < 200 Ko). Gemini rend en 1264x848 environ : la cover 1536x864 est légèrement agrandie, le grain masque l'écart.
- Sorties : covers 1536x864 dans `public/blog/v2/`, inline 1200x900 dans `public/images/blog/v2/`, 176 Ko au plus. Prompts et métadonnées : `visual/.generations/*-blog-*-gemini.json` ; verdicts : `visual/.generations/blog-v2-verdicts.md`.

## Correspondance

Les chemins sont ceux du frontmatter `image:` ou de la balise Markdown (racine `public/`). Inline : remplacer le marqueur `{/* TODO:image ... */}` indiqué par `![alt](chemin)`.

| slug | rôle | ancien chemin | nouveau chemin | texte alternatif proposé |
|---|---|---|---|---|
| a-quel-age-commencer-la-boxe | cover | `/blog/a-quel-age-commencer-la-boxe.webp` | `/blog/v2/a-quel-age-commencer-la-boxe.webp` | Une petite paire de gants de boxe d'enfant posée devant une paire d'adulte sur un banc en bois clair, près d'une fenêtre |
| activites-sportives-entreprise-geneve-comparatif | cover | `/blog/activites-sportives-entreprise-geneve-comparatif.webp` | `/blog/v2/activites-sportives-entreprise-geneve-comparatif.webp` | Tapis de yoga roulé, chaussons d'escalade, kettlebell, corde à sauter et gants de boxe alignés au sol, vus d'en haut |
| bienfaits-boxe-cadres-managers-geneve | cover | `/blog/bienfaits-boxe-cadres-managers-geneve.webp` | `/blog/v2/bienfaits-boxe-cadres-managers-geneve.webp` | Homme en chemise blanche aux manches retroussées qui enroule ses bandes de boxe, sa veste de costume pliée à côté de lui sur le banc |
| boxe-confiance-en-soi-femme-geneve | cover | `/blog/boxe-confiance-en-soi-femme-geneve.webp` | `/blog/v2/boxe-confiance-en-soi-femme-geneve.webp` | Femme debout de dos face à une grande fenêtre du studio, épaules ouvertes, gants baissés le long du corps |
| boxe-femme-geneve-guide-complet | cover | `/blog/boxe-femme-geneve-guide-complet.webp` | `/blog/v2/boxe-femme-geneve-guide-complet.webp` | Femme de dos en garde de boxe dans un studio lumineux, face à une grande fenêtre, sacs de frappe en arrière-plan |
| boxe-femme-massive-epaules-geneve | cover | `/blog/boxe-femme-massive-epaules-geneve.webp` | `/blog/v2/boxe-femme-massive-epaules-geneve.webp` | Épaule et bras d'une femme en garde, gant noir, musculature tonique sans volume, vus de profil en lumière latérale |
| boxe-perte-de-poids-femme-geneve | cover | `/blog/boxe-perte-de-poids-femme-geneve.webp` | `/blog/v2/boxe-perte-de-poids-femme-geneve.webp` | Jambes et pieds d'une femme qui saute à la corde sur le sol du studio, la corde floue dans le mouvement |
| boxe-regles-cycle-menstruel | cover | `/images/blog/boxe-regles-cycle-menstruel.webp` | `/blog/v2/boxe-regles-cycle-menstruel.webp` | Gants de boxe noirs, serviette blanche pliée et bouteille d'eau posés sur un banc en bois dans un studio calme et lumineux |
| boxe-self-defense-femme-geneve | cover | `/images/blog/boxe-self-defense-femme-geneve.webp` | `/blog/v2/boxe-self-defense-femme-geneve.webp` | Femme en garde haute qui se déplace dans un studio lumineux, vue de trois quarts |
| burn-out-prevention-sport-cadres-geneve | cover | `/blog/burn-out-prevention-sport-cadres-geneve.webp` | `/blog/v2/burn-out-prevention-sport-cadres-geneve.webp` | Homme assis seul sur un banc après une séance, avant-bras sur les genoux, gants posés à côté de lui, studio vide à la lumière du matin |
| combien-seances-boxe-par-semaine-debutant | cover | `/blog/combien-seances-boxe-par-semaine-debutant.webp` | `/blog/v2/combien-seances-boxe-par-semaine-debutant.webp` | Bandes de boxe blanches qui sèchent sur une barre en bois, gants noirs posés sur le banc en dessous |
| effet-boxe-corps-femme-geneve | cover | `/images/blog/effet-boxe-corps-femme-geneve.webp` | `/blog/v2/effet-boxe-corps-femme-geneve.webp` | Femme de profil, bras tendu en garde, dos droit et épaules ouvertes, cadrée sans le visage |
| equipement-boxe-debutant-geneve | cover | `/blog/equipement-boxe-debutant-geneve.webp` | `/blog/v2/equipement-boxe-debutant-geneve.webp` | Vue de dessus de l'équipement pour débuter la boxe : gants noirs, bandes, bouteille d'eau, serviette et baskets blanches |
| gants-de-boxe-femme-debutante | cover | `/blog/gants-de-boxe-femme-debutante.webp` | `/blog/v2/gants-de-boxe-femme-debutante.webp` | Mains d'une femme, bandées de blanc, qui enfilent un gant de boxe noir |
| la-boxe-est-elle-dangereuse-blessures-loisir | cover | `/blog/la-boxe-est-elle-dangereuse-blessures-loisir.webp` | `/blog/v2/la-boxe-est-elle-dangereuse-blessures-loisir.webp` | Gant de boxe qui touche une patte d'ours tenue par le coach, contact technique contrôlé, en gros plan |
| premier-cours-de-boxe-preparation | cover | `/blog/premier-cours-de-boxe-preparation.webp` | `/blog/v2/premier-cours-de-boxe-preparation.webp` | Mains qui lacent une basket blanche posée sur un banc, à côté d'un t-shirt plié et d'une paire de gants de boxe, avant un premier cours |
| prix-cours-boxe-geneve-2026 | cover | `/blog/prix-cours-boxe-geneve-2026.webp` | `/blog/v2/prix-cours-boxe-geneve-2026.webp` | Studio de boxe privé vide à la lumière du matin, trois sacs de frappe alignés, une fenêtre et un banc |
| prix-programme-sport-entreprise-geneve | cover | `/blog/prix-programme-sport-entreprise-geneve.webp` | `/blog/v2/prix-programme-sport-entreprise-geneve.webp` | Gants de boxe noirs posés sur une table blanche à côté d'un carnet fermé, d'un stylo et d'un verre d'eau |
| quelle-boxe-choisir-femme-geneve | cover | `/images/blog/quelle-boxe-choisir-femme-geneve.webp` | `/blog/v2/quelle-boxe-choisir-femme-geneve.webp` | Femme gantée vue de dos devant trois sacs de frappe de formes différentes, dans un studio lumineux |
| sport-en-entreprise-geneve-guide-drh | cover | `/blog/sport-en-entreprise-geneve-guide-drh.webp` | `/blog/v2/sport-en-entreprise-geneve-guide-drh.webp` | Quatre collègues alignés en garde pendant une séance de boxe en entreprise, vus de côté dans un studio lumineux |
| studio-boxe-prive-vs-salle-classique-geneve | cover | `/blog/studio-boxe-prive-vs-salle-classique-geneve.webp` | `/blog/v2/studio-boxe-prive-vs-salle-classique-geneve.webp` | Un coach et un seul élève face à face dans un grand studio lumineux et vide, vus de loin |
| team-building-boxe-geneve-cohesion-equipe | cover | `/blog/team-building-boxe-geneve-cohesion-equipe.webp` | `/blog/v2/team-building-boxe-geneve-cohesion-equipe.webp` | Vue de dessus de gants de boxe qui se rejoignent au centre d'un cercle pendant un team building |
| boxe-menopause-os-equilibre | cover | — (pas d'image) | `/blog/v2/boxe-menopause-os-equilibre.webp` | Studio de boxe vide à midi : gants et corde à sauter sur un banc sous une grande fenêtre, carré de soleil au sol |
| boxe-ou-crossfit-hyrox | cover | — (pas d'image) | `/blog/v2/boxe-ou-crossfit-hyrox.webp` | Kettlebell et gants de boxe noirs posés côte à côte sur le sol du studio, vus au ras du sol |
| boxe-ou-pilates-se-tonifier | cover | — (pas d'image) | `/blog/v2/boxe-ou-pilates-se-tonifier.webp` | Tapis de Pilates déroulé sur un parquet clair, une paire de gants de boxe posée à son extrémité |
| boxe-preparation-course-escalade | cover | `/blog/boxe-preparation-course-escalade.webp` (fichier absent) | `/blog/v2/boxe-preparation-course-escalade.webp` | Coureur en tenue d'hiver et gants de boxe qui frappe un sac en garde haute, vu de trois quarts dos |
| cardio-boxe-ou-boxe-technique | cover | — (pas d'image) | `/blog/v2/cardio-boxe-ou-boxe-technique.webp` | Main du coach qui corrige la position du coude d'un élève en garde, gros plan sur les gants et l'avant-bras |
| cours-boxe-prive-petit-groupe-collectif | cover | `/images/blog/cours-boxe-prive-petit-groupe-collectif.webp` (fichier absent) | `/blog/v2/cours-boxe-prive-petit-groupe-collectif.webp` | Vue plongeante sur le studio : un coach et un petit groupe de quatre personnes en garde, bien espacées sur le sol |
| seance-boxe-femme-specificites | cover | `/images/blog/seance-boxe-femme-specificites.webp` (fichier absent) | `/blog/v2/seance-boxe-femme-specificites.webp` | Femme vue de dos qui frappe un direct dans une patte d'ours dont seules les mains du coach sont visibles |
| boxe-menopause-os-equilibre | inline | — (TODO image-3 (brouillon, l. 53)) | `/images/blog/v2/boxe-menopause-os-equilibre-3.webp` | Jeu de jambes en boxe, petits sautillés sur le sol du studio, plan rapproché sur les pieds |
| boxe-menopause-os-equilibre | inline | — (TODO image-4 (brouillon, l. 68)) | `/images/blog/v2/boxe-menopause-os-equilibre-4.webp` | Pratiquante vue de dos en shadow boxing qui transfère son appui sur la jambe avant, coach flou au fond du studio |
| boxe-preparation-course-escalade | inline | — (TODO image-2 (brouillon, l. 33)) | `/images/blog/v2/boxe-preparation-course-escalade-2.webp` | Rotation du tronc et gainage sur un direct au sac, travail utile au coureur en hiver |
| boxe-preparation-course-escalade | inline | — (TODO image-4 (brouillon, l. 92)) | `/images/blog/v2/boxe-preparation-course-escalade-4.webp` | Chaussures de course à pied et gants de boxe posés côte à côte sur un banc de studio à Genève |
| boxe-regles-cycle-menstruel | inline | — (TODO image-3 (src/content/blog, l. 101)) | `/images/blog/v2/boxe-regles-cycle-menstruel-3.webp` | Femme qui travaille un direct lent et technique au sac de frappe, le coach juste derrière elle, intensité modérée |
| boxe-regles-cycle-menstruel | inline | — (TODO image-4 (src/content/blog, l. 121)) | `/images/blog/v2/boxe-regles-cycle-menstruel-4.webp` | Pratiquante assise de dos sur un banc en fin de séance, serviette sur l'épaule, gants posés à côté d'elle, face à la fenêtre |
| seance-boxe-femme-specificites | inline | — (TODO image-2 (brouillon, l. 45)) | `/images/blog/v2/seance-boxe-femme-specificites-2.webp` | Femme qui enchaîne des coups au sac de frappe pendant le bloc cardio d'une séance de boxe |
| seance-boxe-femme-specificites | inline | — (TODO image-3 (brouillon, l. 67)) | `/images/blog/v2/seance-boxe-femme-specificites-3.webp` | Déplacement latéral en appuis à la place de la corde à sauter, variante sans saut de l'échauffement de boxe |
| seance-boxe-femme-specificites | inline | — (TODO image-4 (brouillon, l. 85)) | `/images/blog/v2/seance-boxe-femme-specificites-4.webp` | Femme en gainage avec gants de boxe, exercice de tonification de la sangle abdominale en séance |

## Qualité à surveiller

- Profil de visage reconnaissable mais flou ou lointain : `burn-out-prevention-sport-cadres-geneve`, `boxe-self-defense-femme-geneve`, `sport-en-entreprise-geneve-guide-drh`, `bienfaits-boxe-cadres-managers-geneve` (bas du visage).
- `boxe-regles-cycle-menstruel-3` : le coach est de trois quarts, assez net, au second plan.
- `team-building-boxe-geneve-cohesion-equipe` : six gants pour quatre personnes demandées ; lecture correcte en vignette, moins à 100 %.
- `la-boxe-est-elle-dangereuse-blessures-loisir` : on lit « gant contre gant » plus que « gant contre patte d'ours ».
- `a-quel-age-commencer-la-boxe` : l'écart de taille enfant / adulte est réel mais discret.

## Non générés (schémas, infographies, illustrations)

À produire en HTML, tableau Markdown ou outil déterministe, jamais en image IA :

| slug | marqueur | contenu |
|---|---|---|
| activites-sportives-entreprise-geneve-comparatif | infographic image-2 | tableau comparatif des 6 formats |
| boxe-femme-massive-epaules-geneve | infographic image-2 | prise de masse homme / femme |
| boxe-perte-de-poids-femme-geneve | infographic image-2 | dépense calorique par heure (le brief demande fond sombre et or : contraire à la charte) |
| boxe-regles-cycle-menstruel | schema/diagram image-2 | frise des 4 phases du cycle |
| boxe-self-defense-femme-geneve | infographic image-3 | boxe / krav maga / self-défense |
| combien-seances-boxe-par-semaine-debutant | infographic image-2 ; illustration image-3 | semaine type ; signaux de surentraînement |
| effet-boxe-corps-femme-geneve | illustration image-4 | frise des 3 jalons |
| la-boxe-est-elle-dangereuse-blessures-loisir | infographic image-2 | blessures pour 1000 h |
| quelle-boxe-choisir-femme-geneve | schema/diagram image-3 | grille de décision par objectif |
| boxe-menopause-os-equilibre | schema image-2 | repères du consensus (rendu HTML préféré) |
| boxe-preparation-course-escalade | schema image-3 | semaine type sur 7 jours |

## Inline existantes (à générer : crédits Gemini épuisés)

Sujets prêts dans `visual/.generations/blog-v2-inline-pending.tsv` (preset, slug, sujet). Relance une fois les crédits rechargés, clé `GEMINI_API_KEY` dans l'environnement :

```bash
while IFS=$'\t' read -r preset slug subj; do
  python3 scripts/generate-blog-image.py gemini "$preset" "$slug" "public/images/blog/v2/$slug.webp" "$subj" visual/refs/studio-nb-window.webp
done < visual/.generations/blog-v2-inline-pending.tsv
```

Puis relire chaque image (logos sur les sacs, visages nets, mains en trop) comme pour le premier lot. Les portraits de Nicolas sont remplacés par un coach anonyme (de dos ou sans visage) ; mieux vaut y mettre une vraie photo de `src/assets/`. `burn-out-prevention-sport-cadres-geneve-1` est un schéma : hors IA.

| slug | ancien chemin | nouveau chemin | texte alternatif proposé |
|---|---|---|---|
| a-quel-age-commencer-la-boxe | `/images/blog/a-quel-age-commencer-la-boxe-2.webp` (fichier absent) | `/images/blog/v2/a-quel-age-commencer-la-boxe-2.webp` (à générer) | Gants d'un pratiquant d'âge mûr qui frappent les pattes d'ours tenues par le coach, gros plan sur les mains en mouvement |
| a-quel-age-commencer-la-boxe | `/images/blog/a-quel-age-commencer-la-boxe-3.webp` (fichier absent) | `/images/blog/v2/a-quel-age-commencer-la-boxe-3.webp` (à générer) | Coach qui corrige la garde d'un débutant d'une cinquantaine d'années, tous deux vus de dos |
| activites-sportives-entreprise-geneve-comparatif | `/images/blog/activites-sportives-entreprise-geneve-comparatif-3.webp` (fichier absent) | `/images/blog/v2/activites-sportives-entreprise-geneve-comparatif-3.webp` (à générer) | Deux collègues en exercice technique, l'un tient les pattes d'ours, l'autre travaille un direct contrôlé |
| activites-sportives-entreprise-geneve-comparatif | `/images/blog/activites-sportives-entreprise-geneve-comparatif-4.webp` (fichier absent) | `/images/blog/v2/activites-sportives-entreprise-geneve-comparatif-4.webp` (à générer) | Coach vu de dos qui montre la garde de boxe à deux participants |
| boxe-confiance-en-soi-femme-geneve | `/images/blog/boxe-confiance-en-soi-femme-geneve-2.webp` (fichier absent) | `/images/blog/v2/boxe-confiance-en-soi-femme-geneve-2.webp` (à générer) | Coach qui ajuste la hauteur de la garde d'une femme, vue par-dessus son épaule |
| boxe-confiance-en-soi-femme-geneve | `/images/blog/boxe-confiance-en-soi-femme-geneve-3.webp` (fichier absent) | `/images/blog/v2/boxe-confiance-en-soi-femme-geneve-3.webp` (à générer) | Appuis ancrés d'une femme en garde de boxe, cadrée de la taille aux pieds |
| boxe-femme-massive-epaules-geneve | `/images/blog/boxe-femme-massive-epaules-geneve-2.webp` (fichier absent) | `/images/blog/v2/boxe-femme-massive-epaules-geneve-2.webp` (à générer) | Épaules et bras toniques d'une femme en garde, vus de dos, sans volume musculaire |
| boxe-perte-de-poids-femme-geneve | `/images/blog/boxe-perte-de-poids-femme-geneve-3.webp` (fichier absent) | `/images/blog/v2/boxe-perte-de-poids-femme-geneve-3.webp` (à générer) | Femme tonique en garde devant un sac de frappe, silhouette de profil |
| boxe-perte-de-poids-femme-geneve | `/images/blog/boxe-perte-de-poids-femme-geneve-4.webp` (fichier absent) | `/images/blog/v2/boxe-perte-de-poids-femme-geneve-4.webp` (à générer) | Mains du coach qui posent les bandes de boxe sur la main d'une débutante |
| boxe-self-defense-femme-geneve | `/images/blog/boxe-self-defense-femme-geneve-2.webp` (fichier absent) | `/images/blog/v2/boxe-self-defense-femme-geneve-2.webp` (à générer) | Femme et coach face à face en garde, à distance, pendant un exercice de distance |
| boxe-self-defense-femme-geneve | `/images/blog/boxe-self-defense-femme-geneve-4.webp` (fichier absent) | `/images/blog/v2/boxe-self-defense-femme-geneve-4.webp` (à générer) | Pratiquante debout en fin de séance qui retire ses bandes, vue de trois quarts dos, posture assurée |
| burn-out-prevention-sport-cadres-geneve | `/images/blog/burn-out-prevention-sport-cadres-geneve-2.webp` (fichier absent) | `/images/blog/v2/burn-out-prevention-sport-cadres-geneve-2.webp` (à générer) | Homme en garde, concentré sur les pattes d'ours du coach, vu par-dessus son épaule |
| burn-out-prevention-sport-cadres-geneve | `/images/blog/burn-out-prevention-sport-cadres-geneve-3.webp` (fichier absent) | `/images/blog/v2/burn-out-prevention-sport-cadres-geneve-3.webp` (à générer) | Coach vu de dos devant la fenêtre d'un studio vide, posture calme |
| effet-boxe-corps-femme-geneve | `/images/blog/effet-boxe-corps-femme-geneve-2.webp` (fichier absent) | `/images/blog/v2/effet-boxe-corps-femme-geneve-2.webp` (à générer) | Haut du corps d'une femme en garde, coudes rentrés et dos droit, cadré sous le menton |
| effet-boxe-corps-femme-geneve | `/images/blog/effet-boxe-corps-femme-geneve-3.webp` (fichier absent) | `/images/blog/v2/effet-boxe-corps-femme-geneve-3.webp` (à générer) | Femme face au sac de frappe juste après un coup, bras et sangle abdominale en légère tension |
| gants-de-boxe-femme-debutante | `/images/blog/gants-de-boxe-femme-debutante-3.webp` (fichier absent) | `/images/blog/v2/gants-de-boxe-femme-debutante-3.webp` (à générer) | Mains d'une femme qui enroulent une bande de boxe autour du poignet, gants posés à côté |
| la-boxe-est-elle-dangereuse-blessures-loisir | `/images/blog/la-boxe-est-elle-dangereuse-blessures-loisir-3.webp` (fichier absent) | `/images/blog/v2/la-boxe-est-elle-dangereuse-blessures-loisir-3.webp` (à générer) | Coach qui guide un débutant aux pattes d'ours, boxe loisir sans combat |
| la-boxe-est-elle-dangereuse-blessures-loisir | `/images/blog/la-boxe-est-elle-dangereuse-blessures-loisir-4.webp` (fichier absent) | `/images/blog/v2/la-boxe-est-elle-dangereuse-blessures-loisir-4.webp` (à générer) | Coach en tenue sobre, pattes d'ours en main, cadré sans le visage |
| premier-cours-de-boxe-preparation | `/images/blog/premier-cours-de-boxe-preparation-2.webp` | `/images/blog/v2/premier-cours-de-boxe-preparation-2.webp` (à générer) | Tenue et équipement d'un premier cours de boxe alignés sur un banc : t-shirt, short, baskets, bandes et gourde |
| premier-cours-de-boxe-preparation | `/images/blog/premier-cours-de-boxe-preparation-3.webp` | `/images/blog/v2/premier-cours-de-boxe-preparation-3.webp` (à générer) | Débutant au sac de frappe, le coach qui guide son coude |
| premier-cours-de-boxe-preparation | `/images/blog/premier-cours-de-boxe-preparation-4.webp` | `/images/blog/v2/premier-cours-de-boxe-preparation-4.webp` (à générer) | Vestiaire lumineux avec banc, serviette pliée et douche vitrée |
| prix-cours-boxe-geneve-2026 | `/images/blog/prix-cours-boxe-geneve-2026-2.webp` | `/images/blog/v2/prix-cours-boxe-geneve-2026-2.webp` (à générer) | Gants de boxe noirs et bandes blanches suspendus à une patère au-dessus d'un banc de vestiaire |
| prix-cours-boxe-geneve-2026 | `/images/blog/prix-cours-boxe-geneve-2026-3.webp` | `/images/blog/v2/prix-cours-boxe-geneve-2026-3.webp` (à générer) | Séance individuelle : un élève frappe dans les pattes d'ours du coach, vue de dos |
| prix-programme-sport-entreprise-geneve | `/images/blog/prix-programme-sport-entreprise-geneve-4.webp` | `/images/blog/v2/prix-programme-sport-entreprise-geneve-4.webp` (à générer) | Coach de profil devant une grande fenêtre, pattes d'ours le long du corps |
| quelle-boxe-choisir-femme-geneve | `/images/blog/quelle-boxe-choisir-femme-geneve-2.webp` (fichier absent) | `/images/blog/v2/quelle-boxe-choisir-femme-geneve-2.webp` (à générer) | Garde de boxe anglaise d'une femme, gants près du visage, vue par-dessus l'épaule |
| quelle-boxe-choisir-femme-geneve | `/images/blog/quelle-boxe-choisir-femme-geneve-4.webp` (fichier absent) | `/images/blog/v2/quelle-boxe-choisir-femme-geneve-4.webp` (à générer) | Coach et pratiquante face à face pendant un exercice technique aux pattes d'ours |
| sport-en-entreprise-geneve-guide-drh | `/images/blog/sport-en-entreprise-geneve-guide-drh-2.webp` (fichier absent) | `/images/blog/v2/sport-en-entreprise-geneve-guide-drh-2.webp` (à générer) | Petit groupe de collègues qui travaillent un direct en ligne, vus de dos, coach face à eux |
| sport-en-entreprise-geneve-guide-drh | `/images/blog/sport-en-entreprise-geneve-guide-drh-3.webp` (fichier absent) | `/images/blog/v2/sport-en-entreprise-geneve-guide-drh-3.webp` (à générer) | Intérieur d'un studio de boxe lumineux et vide : sacs de frappe, banc et grandes fenêtres |
| sport-en-entreprise-geneve-guide-drh | `/images/blog/sport-en-entreprise-geneve-guide-drh-4.webp` (fichier absent) | `/images/blog/v2/sport-en-entreprise-geneve-guide-drh-4.webp` (à générer) | Coach vu de dos au centre du studio vide, pattes d'ours baissées |
| team-building-boxe-geneve-cohesion-equipe | `/images/blog/team-building-boxe-geneve-cohesion-equipe-2.webp` | `/images/blog/v2/team-building-boxe-geneve-cohesion-equipe-2.webp` (à générer) | Équipe réunie en cercle avant une séance de team building, gants sous le bras, vue en plongée |
| team-building-boxe-geneve-cohesion-equipe | `/images/blog/team-building-boxe-geneve-cohesion-equipe-3.webp` | `/images/blog/v2/team-building-boxe-geneve-cohesion-equipe-3.webp` (à générer) | Coach vu de dos qui montre un geste technique à un groupe de collaborateurs |
| team-building-boxe-geneve-cohesion-equipe | `/images/blog/team-building-boxe-geneve-cohesion-equipe-4.webp` | `/images/blog/v2/team-building-boxe-geneve-cohesion-equipe-4.webp` (à générer) | Gants et bandes posés sur un banc au premier plan, participants qui récupèrent en arrière-plan |

## Hors périmètre

Les anciennes images inline (`/images/blog/*-N.webp`) : 24 des 33 chemins cités dans les articles n'existent pas sur disque. Plusieurs ont un texte alternatif qui nomme Nicolas de Boccard alors qu'il s'agit d'images générées (`a-quel-age-commencer-la-boxe-3`, `burn-out-prevention-sport-cadres-geneve-3`, `sport-en-entreprise-geneve-guide-drh-4`, etc.). `burn-out-prevention-sport-cadres-geneve-1` est un schéma généré par IA.
