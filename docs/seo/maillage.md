---
status: référence du maillage interne du blog, à tenir à jour à chaque publication
updated_on: 2026-10-17
---

# Maillage interne du blog

Les liens **sortants** de chaque nouvel article sont dans son brief (`content/_drafts/blog/{slug}.md`, section « Maillage interne »). Ce document couvre ce que les briefs ne peuvent pas porter : les **liens entrants** à poser dans l'existant, à la date de publication, et les trous des pages hub.

## 1. Règles

- Chaque article lie son hub en haut de contenu : `/cours-de-boxe-geneve` (débutant, sportif, marque), `/services/boxe-femme` (femme), `/services/corporate` (entreprise).
- 3 à 6 liens internes pour 1 000 mots. Ancres descriptives et variées, jamais « cliquez ici ». Pas deux ancres identiques vers deux cibles différentes.
- Un lien vers un article pas encore publié ne se pose pas : il entre dans la liste du §3 à la date de publication de la cible.
- Jamais de lien vers `/cours-gratuit` (redirigé, l'essai gratuit n'existe plus). CTA : `/#planning`, `/offrir-un-cours`, devis `/services/corporate`.
- Pas de lien entre une intention B2C et une intention B2B qui se ressemblent (ex. `activites-sportives-entreprise-geneve-comparatif` ↔ comparatifs grand public).

## 2. Clusters

| Hub | Articles en ligne | Nouveaux articles (date) |
|---|---|---|
| `/cours-de-boxe-geneve` | premier-cours-de-boxe-preparation, combien-seances-boxe-par-semaine-debutant, a-quel-age-commencer-la-boxe, la-boxe-est-elle-dangereuse-blessures-loisir, equipement-boxe-debutant-geneve, prix-cours-boxe-geneve-2026, studio-boxe-prive-vs-salle-classique-geneve | cours-boxe-prive-petit-groupe-collectif (20 oct.), cardio-boxe-ou-boxe-technique (29 oct.), boxe-preparation-course-escalade (5 nov.), boxe-parent-enfant-seance (10 nov.), boxe-ou-crossfit-hyrox (12 nov.), offrir-cours-boxe-noel-geneve (17 nov.), round-by-round-deroule-seance (19 nov.), ce-que-nous-refusons-studio-boxe (24 nov.), choisir-boxe-anglaise-thai-kickboxing (1 déc.), coaching-boxe-domicile-ou-studio (3 déc.), cours-sport-rembourses-assurance-complementaire (15 déc.), reprendre-boxe-six-semaines-bases (29 déc.) |
| `/services/boxe-femme` | boxe-femme-geneve-guide-complet, boxe-regles-cycle-menstruel, effet-boxe-corps-femme-geneve, boxe-perte-de-poids-femme-geneve, boxe-femme-massive-epaules-geneve, boxe-confiance-en-soi-femme-geneve, boxe-self-defense-femme-geneve, quelle-boxe-choisir-femme-geneve, gants-de-boxe-femme-debutante | seance-boxe-femme-specificites (22 oct.), boxe-ou-pilates-se-tonifier (27 oct.), boxe-menopause-os-equilibre (26 nov.), reprendre-boxe-apres-grossesse (14 janv.) |
| `/services/corporate` | team-building-boxe-geneve-cohesion-equipe, sport-en-entreprise-geneve-guide-drh, activites-sportives-entreprise-geneve-comparatif, prix-programme-sport-entreprise-geneve, bienfaits-boxe-cadres-managers-geneve, burn-out-prevention-sport-cadres-geneve | aucun : le cluster se regroupe (rapport GSC du 2026-10-17) ; section décembre ajoutée à team-building-boxe-geneve-cohesion-equipe le 3 nov. |

## 3. Liens entrants à poser à la publication

Chaque ligne se fait **le jour où l'article cible est publié**, dans le même commit. Ancre proposée entre guillemets.

| Date | Nouvel article (cible) | Article ou page à modifier → section | Ancre |
|---|---|---|---|
| 20 oct. | cours-boxe-prive-petit-groupe-collectif | prix-cours-boxe-geneve-2026 → « Quel format choisir selon votre budget » : **raccourcir** en renvoi (anti-cannibalisation) | « choisir entre cours privé, petit groupe et collectif » |
| 20 oct. | idem | studio-boxe-prive-vs-salle-classique-geneve → section formats | « lequel des cinq formats vous convient » |
| 20 oct. | idem | premier-cours-de-boxe-preparation → avant la réservation | « quel format choisir pour commencer » |
| 22 oct. | seance-boxe-femme-specificites | boxe-femme-geneve-guide-complet → section séance | « ce qui change vraiment dans une séance pour femme » |
| 22 oct. | idem | boxe-regles-cycle-menstruel → après les phases | « comment le coach ajuste la séance » |
| 27 oct. | boxe-ou-pilates-se-tonifier | effet-boxe-corps-femme-geneve → FAQ tonifier | « boxe ou Pilates pour se tonifier » |
| 27 oct. | idem | boxe-perte-de-poids-femme-geneve → H2 « Boxe ou course à pied » (fin) | « et face au Pilates » |
| 27 oct. | idem | seance-boxe-femme-specificites → H3 reprise (lien conditionnel du brief) | voir brief |
| 29 oct. | cardio-boxe-ou-boxe-technique | quelle-boxe-choisir-femme-geneve → H2 « selon votre objectif » | « cardio-boxe ou boxe technique » |
| 29 oct. | idem | cours-boxe-prive-petit-groupe-collectif → H2 5 (lien conditionnel du brief, sens inverse) | « la boxe technique, pas seulement du cardio » |
| 5 nov. | boxe-preparation-course-escalade | burn-out-prevention-sport-cadres-geneve → passage footing | « la boxe en renfort des coureurs » |
| 5 nov. | idem | combien-seances-boxe-par-semaine-debutant → cas sportif | « si vous préparez la Course de l'Escalade » |
| 10 nov. | boxe-parent-enfant-seance | a-quel-age-commencer-la-boxe → section enfants **et** FAQ : remplacer « Nous n'assurons pas de cours enfants » selon D1/D2 | « une séance de boxe parent-enfant » |
| 10 nov. | idem | la-boxe-est-elle-dangereuse-blessures-loisir → section enfants si elle existe | « encadrer un enfant » |
| 12 nov. | boxe-ou-crossfit-hyrox | cardio-boxe-ou-boxe-technique → FAQ | « boxe ou CrossFit » |
| 12 nov. | idem | boxe-preparation-course-escalade → fin | « et face au HYROX » |
| 17 nov. | offrir-cours-boxe-noel-geneve | page `/offrir-un-cours` → bas de page | « nos conseils pour l'offrir à Noël » |
| 17 nov. | idem | premier-cours-de-boxe-preparation → fin | « offrir une première séance » |
| 19 nov. | round-by-round-deroule-seance | cours-boxe-prive-petit-groupe-collectif → H3 Round by Round | « le déroulé d'une séance Round by Round » |
| 19 nov. | idem | page `/services/round-by-round` → FAQ ou section déroulé | « une séance de 50 minutes, minute par minute » |
| 19 nov. | idem | premier-cours-de-boxe-preparation → séance type (différence privé / collectif) | « en cours collectif » |
| 24 nov. | ce-que-nous-refusons-studio-boxe | studio-boxe-prive-vs-salle-classique-geneve → conclusion | « ce que nous refusons de faire » |
| 24 nov. | idem | page `/studio` → présentation | « nos partis pris » |
| 26 nov. | boxe-menopause-os-equilibre | effet-boxe-corps-femme-geneve → section durée | « après 45 ans et à la ménopause » |
| 26 nov. | idem | a-quel-age-commencer-la-boxe → section adultes | « boxe et ménopause » |
| 26 nov. | idem | boxe-regles-cycle-menstruel → fin | « quand le cycle s'arrête » |
| 1 déc. | choisir-boxe-anglaise-thai-kickboxing | quelle-boxe-choisir-femme-geneve → après le H2 « selon votre objectif » | « le comparatif des trois disciplines, pour tous » |
| 1 déc. | idem | cardio-boxe-ou-boxe-technique → FAQ | « boxe anglaise, thaï ou kickboxing » |
| 1 déc. | idem | a-quel-age-commencer-la-boxe → section discipline | « choisir entre boxe anglaise, thaï et kickboxing » |
| 3 déc. | coaching-boxe-domicile-ou-studio | page `/services/coaching-boxe-domicile` → FAQ | « domicile ou studio : comment choisir » |
| 3 déc. | idem | cours-boxe-prive-petit-groupe-collectif → H3 à domicile | « domicile ou studio, la comparaison détaillée » |
| 3 déc. | idem | studio-boxe-prive-vs-salle-classique-geneve → section lieu, si elle existe | « domicile ou studio » |
| 15 déc. | cours-sport-rembourses-assurance-complementaire | prix-cours-boxe-geneve-2026 → conditions ou FAQ | « cours de sport et assurance complémentaire : ce qu'il faut vérifier » |
| 15 déc. | idem | page `/tarifs` → note sous la grille, seulement si Jon et Nicolas l'acceptent, jamais de formule qui promet un remboursement | voir brief |
| 29 déc. | reprendre-boxe-six-semaines-bases | combien-seances-boxe-par-semaine-debutant → fin | « un plan de six semaines pour reprendre » |
| 29 déc. | idem | premier-cours-de-boxe-preparation → fin | « reprendre en janvier » |
| 29 déc. | idem | cours-boxe-prive-petit-groupe-collectif → H2 objectif | « reprendre en janvier, le plan de six semaines » |
| 14 janv. | reprendre-boxe-apres-grossesse | seance-boxe-femme-specificites → point post-partum | « reprendre la boxe après une grossesse, en détail » |
| 14 janv. | idem | boxe-ou-pilates-se-tonifier → passage post-partum | « quand reprendre après un accouchement » |
| 14 janv. | idem | boxe-femme-geneve-guide-complet → section reprise | « reprendre après une naissance » |
| 14 janv. | idem | boxe-menopause-os-equilibre → mention du plancher pelvien | « le plancher pelvien après un accouchement » |
| 14 janv. | idem | page `/services/boxe-femme` → FAQ | « boxe après une grossesse » |

## 4. Trous de l'existant (à corriger sans attendre)

Liens entrants depuis le blog, comptés le 2026-10-17 :

| Article | Entrants | Ajout proposé (source → ancre) |
|---|---|---|
| boxe-self-defense-femme-geneve | 1 | boxe-confiance-en-soi-femme-geneve → « se sentir capable de se défendre » ; `/services/boxe-femme` |
| gants-de-boxe-femme-debutante | 1 | boxe-femme-geneve-guide-complet (matériel) → « choisir ses premiers gants » ; seance-boxe-femme-specificites (brief, déjà prévu) |
| quelle-boxe-choisir-femme-geneve | 2 | boxe-confiance-en-soi-femme-geneve → « quelle boxe choisir » |
| effet-boxe-corps-femme-geneve | 2 | boxe-femme-massive-epaules-geneve → « l'effet réel sur le corps » |
| a-quel-age-commencer-la-boxe | 2 | combien-seances-boxe-par-semaine-debutant → « à quel âge commencer » |
| equipement-boxe-debutant-geneve | 2 | combien-seances-boxe-par-semaine-debutant → « le matériel pour débuter » |
| prix-programme-sport-entreprise-geneve | 2 | team-building-boxe-geneve-cohesion-equipe → « ce que coûte un programme » |
| burn-out-prevention-sport-cadres-geneve | 2 | team-building-boxe-geneve-cohesion-equipe → « prévenir l'épuisement » |

**Pages hub** : seuls `/cours-de-boxe-geneve` et `/services/boxe-femme` lient des articles, à la main (2 et 2). `/services/corporate` et `/services/boxe-femme` n'affichent pas le bloc `RelatedArticles` : l'ajouter avec `filterCategory="corporate"` sur la page corporate. Pour boxe-femme, les catégories (`guide`, `bien-être`) ne séparent pas le cluster femme : poser 3 liens choisis à la main (guide complet, effet sur le corps, séance femme dès le 22 oct.).

## 5. Contrôle

À chaque publication : `npm run build`, puis vérifier qu'aucun lien interne ne casse (`grep -oE '\]\(/[^)# ]*'` sur l'article, chaque cible doit exister dans `dist/`).

## 6. Lot janvier à avril 2027 (39 articles produits d'avance)

Ce lot est produit en entier avant la première publication (calendrier : `docs/seo/plan-editorial-2027.md` § 5). Chaque article sort avec ses liens définitifs, selon une seule règle :

- **Règle du lot** : un article A ne porte un lien vers un article neuf B que si B est publié avant A (date du calendrier). Sinon le lien n'est pas posé : il figure au § 6.1 et se pose **le jour où B est publié**, dans le même commit, dans A (donc dans le fichier déjà en ligne). Les liens vers les articles déjà en ligne, vers les pages piliers et vers les pages services sont posés d'emblée.
- Aucun article du lot ne lie une page en cours de fusion en janvier (`boxe-femme-massive-epaules-geneve`, `equipement-boxe-debutant-geneve`, `studio-boxe-prive-vs-salle-classique-geneve`, `sport-en-entreprise-geneve-guide-drh`, `prix-programme-sport-entreprise-geneve`, `bienfaits-boxe-cadres-managers-geneve`). Les liens `equipement` passent par `premier-cours-de-boxe-preparation`.
- Les listes ci-dessous sont générées depuis `content/_drafts/blog/_lot-2027-q1.json` (champ `linksDeferred`) ; ce fichier fait foi pour les liens posés (`linksNow`).
- Le contrôle mécanique d'un article du lot refuse tout lien vers un article pas encore publié à sa date.
- Le slug `offrir-cours-boxe-noel-geneve` du brouillon devient `offrir-cours-de-boxe-geneve` (réécrit toute l'année) : les lignes du § 3 qui portent l'ancien slug sont caduques.

### 6.1 Liens différés : à poser à la publication de la cible

Une ligne = dans l'article de la colonne « Où », ajouter un lien vers la cible le jour de la publication de la cible. L'ancre est choisie dans le contexte (descriptive, variée).

| Date de publication de la cible | Cible (à lier) | Où : articles du lot à compléter |
|---|---|---|
| 2027-01-06 | `shadow-boxing-comment-faire` | `reprendre-boxe-six-semaines-bases` |
| 2027-01-08 | `boxer-le-matin-ou-a-midi-geneve` | `reprendre-boxe-six-semaines-bases` |
| 2027-01-13 | `coups-de-base-boxe` | `reprendre-boxe-six-semaines-bases`, `shadow-boxing-comment-faire` |
| 2027-01-18 | `round-by-round-deroule-seance` | `reprendre-boxe-six-semaines-bases`, `boxe-sans-contact-pour-qui` |
| 2027-01-20 | `comment-mettre-bandes-de-boxe` | `coups-de-base-boxe`, `round-by-round-deroule-seance` |
| 2027-01-25 | `cours-boxe-prive-petit-groupe-collectif` | `reprendre-boxe-six-semaines-bases`, `boxer-le-matin-ou-a-midi-geneve`, `boxe-sans-contact-pour-qui`, `round-by-round-deroule-seance` |
| 2027-01-27 | `corde-a-sauter-boxe` | `shadow-boxing-comment-faire` |
| 2027-02-03 | `garde-et-deplacements-boxe` | `reprendre-boxe-six-semaines-bases`, `shadow-boxing-comment-faire`, `coups-de-base-boxe` |
| 2027-02-05 | `label-friendly-work-space-activite-physique` | `integration-nouveaux-collaborateurs-sport-geneve`, `stress-au-travail-suisse-chiffres-cles` |
| 2027-02-08 | `boxe-en-couple-geneve` | `offrir-cours-de-boxe-geneve` |
| 2027-02-12 | `boxe-et-mal-de-dos` | `boxe-certificat-medical-contre-indications` |
| 2027-02-15 | `cours-de-boxe-entre-amies-geneve` | `offrir-cours-de-boxe-geneve`, `boxe-en-couple-geneve` |
| 2027-02-17 | `muscles-sollicites-boxe` | `corde-a-sauter-boxe`, `boxe-ou-musculation`, `boxe-et-mal-de-dos` |
| 2027-02-24 | `cardio-boxe-ou-boxe-technique` | `corde-a-sauter-boxe`, `boxe-ou-musculation`, `quel-sport-pour-se-defouler` |
| 2027-02-26 | `boxe-ou-course-a-pied` | `corde-a-sauter-boxe`, `cardio-boxe-ou-boxe-technique` |
| 2027-03-03 | `combien-de-temps-pour-apprendre-la-boxe` | `reprendre-boxe-six-semaines-bases`, `boxe-ou-musculation` |
| 2027-03-05 | `salle-de-sport-ou-fitness-paye-employeur` | `sport-offert-employeur-fiscalite-suisse` |
| 2027-03-08 | `seance-boxe-femme-specificites` | `boxe-sans-contact-pour-qui`, `cours-de-boxe-entre-amies-geneve`, `tenue-boxe-femme-protections` |
| 2027-03-10 | `apprendre-la-boxe-seul` | `shadow-boxing-comment-faire`, `coups-de-base-boxe`, `garde-et-deplacements-boxe`, `combien-de-temps-pour-apprendre-la-boxe` |
| 2027-03-15 | `boxe-ou-pilates-se-tonifier` | `seance-boxe-femme-specificites` |
| 2027-03-17 | `qu-est-ce-que-la-boxe-anglaise` | `combien-de-temps-pour-apprendre-la-boxe` |
| 2027-03-19 | `assurance-accident-activite-sportive-entreprise` | `sport-offert-employeur-fiscalite-suisse` |
| 2027-03-22 | `boxe-menopause-os-equilibre` | `boxe-certificat-medical-contre-indications`, `boxe-ou-pilates-se-tonifier` |
| 2027-03-24 | `boxe-ou-crossfit-hyrox` | `boxe-ou-musculation`, `cardio-boxe-ou-boxe-technique`, `boxe-ou-course-a-pied` |
| 2027-03-26 | `programme-sport-entreprise-trois-mois` | `integration-nouveaux-collaborateurs-sport-geneve`, `stress-au-travail-suisse-chiffres-cles`, `label-friendly-work-space-activite-physique`, `sport-offert-employeur-fiscalite-suisse`, `salle-de-sport-ou-fitness-paye-employeur`, `assurance-accident-activite-sportive-entreprise` |
| 2027-03-29 | `reprendre-boxe-apres-grossesse` | `boxe-certificat-medical-contre-indications`, `seance-boxe-femme-specificites`, `boxe-ou-pilates-se-tonifier`, `boxe-menopause-os-equilibre` |
| 2027-03-31 | `sac-de-frappe-maison-debuter` | `shadow-boxing-comment-faire`, `coups-de-base-boxe`, `comment-mettre-bandes-de-boxe`, `quel-sport-pour-se-defouler`, `apprendre-la-boxe-seul` |
| 2027-04-02 | `mesurer-effet-programme-sport-entreprise` | `integration-nouveaux-collaborateurs-sport-geneve`, `stress-au-travail-suisse-chiffres-cles`, `label-friendly-work-space-activite-physique`, `salle-de-sport-ou-fitness-paye-employeur`, `programme-sport-entreprise-trois-mois` |

### 6.2 Liens entrants à poser dans l'existant à la publication

Pages déjà en ligne (hors pages en cours de fusion) qui reçoivent un lien vers l'article neuf le jour de sa publication, dans le même commit. Ancre proposée dans le brief de l'article. En janvier, vérifier d'abord que la page source n'a pas été fusionnée ou redirigée.

| Date | Article neuf | Pages qui reçoivent un lien |
|---|---|---|
| 2027-01-04 | `reprendre-boxe-six-semaines-bases` | `combien-seances-boxe-par-semaine-debutant`, `premier-cours-de-boxe-preparation`, `/cours-de-boxe-geneve` |
| 2027-01-06 | `shadow-boxing-comment-faire` | `premier-cours-de-boxe-preparation`, `/services/round-by-round` |
| 2027-01-08 | `boxer-le-matin-ou-a-midi-geneve` | `burn-out-prevention-sport-cadres-geneve`, `/services/round-by-round` |
| 2027-01-11 | `boxe-sans-contact-pour-qui` | `boxe-femme-geneve-guide-complet`, `la-boxe-est-elle-dangereuse-blessures-loisir`, `/services/boxe-femme` |
| 2027-01-13 | `coups-de-base-boxe` | `premier-cours-de-boxe-preparation`, `/cours-de-boxe-geneve` |
| 2027-01-15 | `integration-nouveaux-collaborateurs-sport-geneve` | `team-building-boxe-geneve-cohesion-equipe`, `activites-sportives-entreprise-geneve-comparatif` |
| 2027-01-18 | `round-by-round-deroule-seance` | `premier-cours-de-boxe-preparation`, `/services/round-by-round (FAQ ou section déroulé)`, `prix-cours-boxe-geneve-2026` |
| 2027-01-20 | `comment-mettre-bandes-de-boxe` | premier-cours-de-boxe-preparation (section matériel, absorbe equipement-boxe-debutant-geneve), `gants-de-boxe-femme-debutante` |
| 2027-01-22 | `stress-au-travail-suisse-chiffres-cles` | `burn-out-prevention-sport-cadres-geneve`, `activites-sportives-entreprise-geneve-comparatif`, `/services/corporate` |
| 2027-01-25 | `cours-boxe-prive-petit-groupe-collectif` | `prix-cours-boxe-geneve-2026`, `premier-cours-de-boxe-preparation`, `/services/coaching-prive` |
| 2027-01-27 | `corde-a-sauter-boxe` | `premier-cours-de-boxe-preparation` |
| 2027-01-29 | `boxe-certificat-medical-contre-indications` | `la-boxe-est-elle-dangereuse-blessures-loisir`, `a-quel-age-commencer-la-boxe`, `premier-cours-de-boxe-preparation` |
| 2027-02-01 | `offrir-cours-de-boxe-geneve` | `/offrir-un-cours (bas de page)`, `prix-cours-boxe-geneve-2026` |
| 2027-02-03 | `garde-et-deplacements-boxe` | `premier-cours-de-boxe-preparation`, `la-boxe-est-elle-dangereuse-blessures-loisir` |
| 2027-02-05 | `label-friendly-work-space-activite-physique` | `activites-sportives-entreprise-geneve-comparatif`, `burn-out-prevention-sport-cadres-geneve`, `/services/corporate` |
| 2027-02-08 | `boxe-en-couple-geneve` | `/services/coaching-duo-trio`, `prix-cours-boxe-geneve-2026` |
| 2027-02-10 | `boxe-ou-musculation` | `effet-boxe-corps-femme-geneve`, `combien-seances-boxe-par-semaine-debutant`, `/services/coaching-solo` |
| 2027-02-12 | `boxe-et-mal-de-dos` | `la-boxe-est-elle-dangereuse-blessures-loisir`, `premier-cours-de-boxe-preparation` |
| 2027-02-15 | `cours-de-boxe-entre-amies-geneve` | `/services/boxe-femme`, `/services/coaching-duo-trio`, `boxe-femme-geneve-guide-complet` |
| 2027-02-17 | `muscles-sollicites-boxe` | `effet-boxe-corps-femme-geneve`, `combien-seances-boxe-par-semaine-debutant` |
| 2027-02-19 | `sport-offert-employeur-fiscalite-suisse` | `activites-sportives-entreprise-geneve-comparatif`, `/services/corporate` |
| 2027-02-22 | `quel-sport-pour-se-defouler` | `boxe-confiance-en-soi-femme-geneve`, `burn-out-prevention-sport-cadres-geneve`, `/services/round-by-round` |
| 2027-02-24 | `cardio-boxe-ou-boxe-technique` | `quelle-boxe-choisir-femme-geneve`, `boxe-perte-de-poids-femme-geneve`, `/services/round-by-round` |
| 2027-02-26 | `boxe-ou-course-a-pied` | `boxe-perte-de-poids-femme-geneve`, `combien-seances-boxe-par-semaine-debutant` |
| 2027-03-01 | `tenue-boxe-femme-protections` | `gants-de-boxe-femme-debutante`, `premier-cours-de-boxe-preparation`, `boxe-femme-geneve-guide-complet`, `/services/boxe-femme` |
| 2027-03-03 | `combien-de-temps-pour-apprendre-la-boxe` | `combien-seances-boxe-par-semaine-debutant`, `premier-cours-de-boxe-preparation` |
| 2027-03-05 | `salle-de-sport-ou-fitness-paye-employeur` | `activites-sportives-entreprise-geneve-comparatif`, `/services/corporate` |
| 2027-03-08 | `seance-boxe-femme-specificites` | `boxe-femme-geneve-guide-complet`, `boxe-regles-cycle-menstruel`, `gants-de-boxe-femme-debutante`, `/services/boxe-femme` |
| 2027-03-10 | `apprendre-la-boxe-seul` | `premier-cours-de-boxe-preparation`, `/services/coaching-solo` |
| 2027-03-12 | `boxe-coordination-concentration` | `la-boxe-est-elle-dangereuse-blessures-loisir`, `boxe-confiance-en-soi-femme-geneve` |
| 2027-03-15 | `boxe-ou-pilates-se-tonifier` | `effet-boxe-corps-femme-geneve`, `boxe-perte-de-poids-femme-geneve`, `quelle-boxe-choisir-femme-geneve` |
| 2027-03-17 | `qu-est-ce-que-la-boxe-anglaise` | `quelle-boxe-choisir-femme-geneve`, `a-quel-age-commencer-la-boxe`, `/cours-de-boxe-geneve` |
| 2027-03-19 | `assurance-accident-activite-sportive-entreprise` | `team-building-boxe-geneve-cohesion-equipe`, `activites-sportives-entreprise-geneve-comparatif`, `/services/corporate` |
| 2027-03-22 | `boxe-menopause-os-equilibre` | `effet-boxe-corps-femme-geneve`, `a-quel-age-commencer-la-boxe`, `boxe-regles-cycle-menstruel` |
| 2027-03-24 | `boxe-ou-crossfit-hyrox` | `combien-seances-boxe-par-semaine-debutant`, `/cours-de-boxe-geneve` |
| 2027-03-26 | `programme-sport-entreprise-trois-mois` | `team-building-boxe-geneve-cohesion-equipe`, `/services/corporate (devis)` |
| 2027-03-29 | `reprendre-boxe-apres-grossesse` | `boxe-femme-geneve-guide-complet`, `effet-boxe-corps-femme-geneve`, `/services/boxe-femme (FAQ)` |
| 2027-03-31 | `sac-de-frappe-maison-debuter` | `premier-cours-de-boxe-preparation`, `/services/coaching-solo` |
| 2027-04-02 | `mesurer-effet-programme-sport-entreprise` | `activites-sportives-entreprise-geneve-comparatif`, `burn-out-prevention-sport-cadres-geneve` |

### 6.3 Sujets écartés ou changés

Aucun sujet écarté par le contrôle d'unicité : les 39 passent (le gatekeeper a été appliqué sur les volumes et pages de résultats de `docs/plans/acquisition-2027/research/sujets-articles.md`, sans nouvel appel DataForSEO). Passages « PASS limité » (fait propre au studio mince, un LLM répond seul) : `corde-a-sauter-boxe`, `boxe-certificat-medical-contre-indications`, `comment-mettre-bandes-de-boxe`, `sac-de-frappe-maison-debuter`.

Changements par rapport au calendrier : slug `offrir-cours-boxe-noel-geneve` devenu `offrir-cours-de-boxe-geneve` ; titres de travail ajustés à 60 caractères au plus ; requêtes principales inchangées, sauf `reprendre-boxe-six-semaines-bases` (brouillon visait « reprendre la boxe en janvier », calendrier « reprendre le sport », calendrier suivi) et `cardio-boxe-ou-boxe-technique` (« boxe cardio », calendrier suivi).

À corriger hors lot : `src/pages/services/corporate.astro` affiche encore une tuile « Séance découverte : Offerte » (retirée le 15 déc.) ; les lignes datées d'octobre du § 3 pour les brouillons repris (cardio, séance femme, Pilates, ménopause, CrossFit, Round by Round, cours privé) sont remplacées par ce § 6.
