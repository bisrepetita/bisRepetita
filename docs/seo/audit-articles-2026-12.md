---
status: audit livré le 2026-12-16, à exécuter selon le calendrier de docs/seo/plan-editorial-2027.md
created_on: 2026-12-16
period: 2026-09-15 → 2026-12-14 (90 jours), comparé au 2026-06-16 → 2026-09-14
sources:
  - API Search Console (sc-domain:bisrepetita.ch), extraction du 2026-12-16 par page, par requête × page et par pays
  - URL Inspection API, 26 URL inspectées le 2026-12-16
  - .seo-data/meeeters-gsc-90j-2026-12-16.json et meeeters-gsc-28j-2026-12-16.json (quick wins, cannibalisation)
  - DataForSEO, volumes Google Ads Suisse en français, 2026-12-16
  - docs/_research/2026-10-17-bisrepetita-rapport-gsc-3-mois.md (rapport d'octobre)
---

# Audit des articles du blog : décembre 2026

## Les 5 décisions les plus importantes

1. **Fusionner 6 articles faibles dans 6 articles plus forts, avec une redirection 301 chacun** : la page « massive » rejoint « effet sur le corps », trois articles entreprise rejoignent les trois autres, « équipement » rejoint « premier cours », « studio privé vs salle » rejoint le comparatif des formats. Aucune suppression sèche.
2. **Régler l'indexation avant d'écrire du neuf** : 6 articles sur 22 sont absents de Google (3 jamais vus, 3 vus puis écartés). Les 3 jamais vus sont des articles femmes utiles (règles, quelle boxe, âge) : il leur faut des liens depuis les pages piliers et une demande d'indexation.
3. **Ramener le cluster entreprise de 6 articles à 3** : 12 clics en 90 jours pour 6 articles. On garde un guide (comparatif), une page « organiser un team building » (avec le prix public) et la page burn-out.
4. **Traiter les quick wins femmes en premier** : « cours de boxe pour femme débutant » (122 impressions, position 10,8), « gants de boxe femme » (79 impressions, position 14,9), « est-ce que la boxe fait maigrir » (53 impressions, position 6,7, 0 clic).
5. **Garder les articles grand public qui attirent la France, sans y investir** : « dangereuse », « combien de séances » et « perte de poids » font 6 900 impressions, surtout françaises. Ils servent la notoriété, pas les réservations.

## 1. Vue d'ensemble

| Indicateur (site entier) | 90 jours (15 sept.–14 déc.) | 28 derniers jours | 28 jours précédents |
|---|---|---|---|
| Clics | 421 | 102 | 134 |
| Impressions | 16 502 | 4 840 | 5 241 |
| Position moyenne | 7,5 | 8,4 | non mesuré |

- Les clics hebdomadaires baissent : environ 40 par semaine en septembre et octobre, 18 à 25 en décembre. Une partie est saisonnière (décembre), une partie vient des articles qui reculent (burn-out, prix, team building).
- **Pays** : la Suisse fait 251 clics pour 6 015 impressions, la France 128 clics pour 6 683 impressions. La France a plus d'impressions que la Suisse.
- **Blog** : 152 clics pour 13 092 impressions (CTR 1,2 %). Les pages services font 109 clics pour 2 351 impressions (CTR 4,6 %). Le blog apporte la visibilité, les pages services apportent les clics utiles.
- **Femmes** : les 7 articles femmes indexés font 66 clics et 6 750 impressions ; la page `/services/boxe-femme` est la première page du site (81 clics, position 6,4, contre 27 clics les 90 jours d'avant).
- **Entreprises** : les 6 articles entreprise font 12 clics et 936 impressions ; `/services/corporate` fait 3 clics.

**Constat sur la mise en ligne.** Le site en production sert déjà la refonte : police Inter, redirections de `vercel.json` actives (308), titres réécrits en octobre visibles dans Google. Le handoff dit encore « rien n'est en prod » : à corriger par Jon.

## 2. Indexation (URL Inspection, 16 déc. 2026)

| Article | Statut Google | Dernière exploration | Liens entrants (blog) |
|---|---|---|---|
| `a-quel-age-commencer-la-boxe` | Google ne reconnaît pas l'URL | jamais | 2 |
| `boxe-regles-cycle-menstruel` | Google ne reconnaît pas l'URL | jamais | 6 + `/services/boxe-femme` |
| `quelle-boxe-choisir-femme-geneve` | Google ne reconnaît pas l'URL | jamais | 2 |
| `bienfaits-boxe-cadres-managers-geneve` | Explorée, actuellement non indexée | 14 oct. | 5 |
| `equipement-boxe-debutant-geneve` | Explorée, actuellement non indexée | 21 mai | 2 |
| `studio-boxe-prive-vs-salle-classique-geneve` | Explorée, actuellement non indexée | 4 juil. | 4 + pilier |

Les 16 autres articles et les 4 pages piliers (`/services/boxe-femme`, `/cours-de-boxe-geneve`, `/services/corporate`, `/studio`) sont « Envoyée et indexée ».

- Les 6 URL répondent en 200, ont la bonne balise canonique, pas de `noindex`, et sont dans le sitemap.
- « Explorée, non indexée » : Google juge la page trop proche d'une autre. Les trois cas ont un double évident (voir verdicts) : on fusionne.
- « Ne reconnaît pas l'URL » : Google ne l'a jamais découverte malgré le sitemap. Le site a peu d'autorité, Google n'explore pas tout. Il faut des liens depuis les pages qu'il visite souvent (piliers, accueil) et une demande d'indexation manuelle dans Search Console.
- Les pages piliers ne lient presque aucun article : `/services/boxe-femme` en lie 1, `/cours-de-boxe-geneve` 2, `/services/corporate` 0 (bloc d'articles liés présent, mais pas de lien choisi à la main).

## 3. Tableau des 22 articles

Lecture : clics / impressions / position sur 90 jours. « Avant » = les 90 jours précédents. « 28 j » = 16 nov.–14 déc., comparé aux 28 jours d'avant. Les requêtes viennent du croisement requête × page ; Google masque les requêtes rares, donc la somme des requêtes est inférieure au total.

### Cluster femmes

| Article | 90 j | Avant | 28 j (vs préc.) | Requêtes principales (impr., position) | Verdict |
|---|---|---|---|---|---|
| `boxe-femme-geneve-guide-complet` | 13 / 1 153 / 10,0 | 15 / 531 / 9,4 | 1 / 183 (8 / 419) ↘ | cours de boxe pour femme débutant (122, 10,8) ; boxe femme (36, 10,1) ; boxe femme geneve (34, 13,9) ; cours de boxe débutant femme (29, 10,1) | **Rafraîchir** |
| `effet-boxe-corps-femme-geneve` | 8 / 852 / 5,1 | 3 / 55 / 6,3 | 2 / 233 (2 / 332) → | effet de la boxe sur le corps femme (49, 4,6, 0 clic) ; boxe avant après corps femme (13, 6,0) ; boxe feminine (5, 2,4) | **Rafraîchir** (reçoit la fusion) |
| `boxe-femme-massive-epaules-geneve` | 11 / 932 / 6,1 | 11 / 566 / 5,7 | 3 / 335 (4 / 264) → | effet de la boxe sur le corps femme (51, 5,5, 5 clics) ; corps boxe femme (6, 11) ; est ce que la boxe muscle (2, 7,5) | **Fusionner** dans `effet-boxe-corps-femme-geneve` |
| `boxe-perte-de-poids-femme-geneve` | 7 / 2 192 / 7,5 | 12 / 1 541 / 7,1 | 1 / 560 (3 / 829) ↘ | est ce que la boxe fait maigrir (53, 6,7) ; la boxe fait elle maigrir (19, 6,3) ; est ce que la boxe fait perdre du poids (15, 8,3) ; boxe perte de poids (13, 15,2) | **Rafraîchir** |
| `gants-de-boxe-femme-debutante` | 10 / 886 / 9,5 | 4 / 294 / 8,4 | 2 / 272 (1 / 337) → | gant de boxe femme débutant (80, 7,0) ; gants de boxe femme (79, 14,9) ; gants de boxe pour femmes (40, 12,0) ; taille gants de boxe femme (24, 16,7) | **Rafraîchir** |
| `boxe-confiance-en-soi-femme-geneve` | 13 / 348 / 7,7 | 5 / 385 / 7,9 | 2 / 91 (4 / 102) ↘ | reprendre confiance en son corps genève (77, 12,2, 0 clic) ; reprendre le sport après 50 ans genève (8, 6,4) | **Rafraîchir** |
| `boxe-self-defense-femme-geneve` | 4 / 387 / 6,8 | 0 / 56 / 6,5 | 1 / 90 (0 / 104) ↗ | défense boxe (4, 11,8) ; boxe self defense (3, 24,7) | **Rafraîchir** |
| `boxe-regles-cycle-menstruel` | 0 / 0 | 0 / 0 | 0 | aucune (non découverte) | **Rafraîchir** (indexation) |
| `quelle-boxe-choisir-femme-geneve` | 0 / 0 | 0 / 0 | 0 | aucune (non découverte) | **Rafraîchir** (indexation) |

### Cluster entreprises

| Article | 90 j | Avant | 28 j (vs préc.) | Requêtes principales | Verdict |
|---|---|---|---|---|---|
| `activites-sportives-entreprise-geneve-comparatif` | 2 / 154 / 11,1 | 1 / 70 / 10,4 | 1 / 53 (0 / 69) → | coach sportif pour entreprise (17, 23,7) ; sport corporate (3, 36) | **Rafraîchir** (reçoit la fusion du guide DRH) |
| `sport-en-entreprise-geneve-guide-drh` | 0 / 13 / 13,6 | 0 / 27 / 9,9 | 0 / 1 ↘ | sport corporate (1, 7) | **Fusionner** dans le comparatif |
| `prix-programme-sport-entreprise-geneve` | 4 / 144 / 14,6 | 1 / 201 / 12,6 | 1 / 37, position 30,1 ↘ | prix événement entreprise genève (9, 59,9) ; prix team building genève (4, 29,5) | **Fusionner** dans `team-building-boxe-geneve-cohesion-equipe` |
| `team-building-boxe-geneve-cohesion-equipe` | 0 / 88 / 14,4 | 2 / 96 / 8,9 | 0 / 13 ↘ | team building genève (6, 15) ; team building geneve (5, 20,8) | **Rafraîchir** (nouvel angle, reçoit la fusion prix) |
| `burn-out-prevention-sport-cadres-geneve` | 6 / 515 / 13,9 | 11 / 367 / 7,6 | 1 / 151 (2 / 185) ↘ | burn out sportif (60, 53,5, mauvaise intention) ; burn out et sport (10, 8,4) ; programmes de sport en entreprise pour réduire le stress… (18, 1,8) | **Rafraîchir** (reçoit la fusion cadres) |
| `bienfaits-boxe-cadres-managers-geneve` | 0 / 22 / 13,9 | 0 / 6 / 9,5 | 0 / 3 | aucune utile | **Fusionner** dans le burn-out |

### Débutants et grand public (hors des deux clusters)

| Article | 90 j | Avant | 28 j (vs préc.) | Requêtes principales | Verdict |
|---|---|---|---|---|---|
| `la-boxe-est-elle-dangereuse-blessures-loisir` | 45 / 2 344 / 7,0 | 27 / 1 606 / 7,5 | 19 / 851 (13 / 742) ↗ | blessure boxe (48, 31,1) ; boxe la plus dangereuse (13, 10,3) ; boxe sans coup a la tete (6, 9,5) | **Garder** |
| `combien-seances-boxe-par-semaine-debutant` | 25 / 2 366 / 5,8 | 18 / 1 465 / 5,9 | 6 / 632 (5 / 720) → | requêtes surtout masquées ; boxe combien de fois par semaine (4, 5,8) | **Garder** |
| `prix-cours-boxe-geneve-2026` | 6 / 349 / 8,3 | 6 / 537 / 6,2 | 1 / 97 (3 / 108) ↘ | requêtes locales dispersées (cours de boxe genève, boxe anglaise genève, pos. 24 à 41) | **Garder** (mis à jour le 16 déc.) |
| `premier-cours-de-boxe-preparation` | 0 / 295 / 7,2 | 3 / 271 / 6,5 | 0 / 86 (0 / 73) → | cours de boxe débutant (2, 25) ; initiation boxe (1, 12) | **Rafraîchir** (reçoit la fusion équipement) |
| `equipement-boxe-debutant-geneve` | 0 / 0 | 2 / 43 / 11,7 | 0 | aucune (non indexée) | **Fusionner** dans `premier-cours-de-boxe-preparation` |
| `a-quel-age-commencer-la-boxe` | 0 / 5 / 24,4 | 0 / 0 | 0 | aucune (non découverte) | **Rafraîchir** (indexation + section femmes 40 ans et plus) |
| `studio-boxe-prive-vs-salle-classique-geneve` | 0 / 0 | 0 / 5 / 7,0 | 0 | aucune (non indexée) | **Fusionner** dans le brouillon `cours-boxe-prive-petit-groupe-collectif` |

**Bilan** : 3 à garder, 13 à rafraîchir, 6 à fusionner, 0 à supprimer.

**Part de la France** (échantillon page × pays, indicatif car Google en masque une partie) : perte de poids 73 %, effet sur le corps 78 %, massive 79 %, combien de séances 85 %, dangereuse 60 %, burn-out 63 %. À l'inverse, prix (94 % Suisse), premier cours (90 %) et le guide femme (52 %) touchent surtout la Suisse.

## 4. Verdicts argumentés

### Fusions (6 redirections 301 à poser dans `vercel.json`)

| Ancienne URL | Nouvelle URL | Pourquoi | Ce qu'on reprend avant de rediriger | Liens internes à repointer |
|---|---|---|---|---|
| `/blog/boxe-femme-massive-epaules-geneve` | `/blog/effet-boxe-corps-femme-geneve` | Les deux pages se disputent « effet de la boxe sur le corps femme » (51 et 49 impressions, positions 5,5 et 4,6). Signalé par Meeeters (« boxe feminine », « boxe femme ») et par le rapport d'octobre. L'URL « effet » correspond mot pour mot à la requête. | Le H2 « Pourquoi une femme ne gonfle pas comme un homme » et la FAQ « Est-ce que la boxe fait grossir les bras ? » deviennent une section « La boxe rend-elle massive ? » dans l'article effet. | perte de poids, confiance, effet, brouillon séance femme |
| `/blog/sport-en-entreprise-geneve-guide-drh` | `/blog/activites-sportives-entreprise-geneve-comparatif` | 13 impressions en 90 jours. Le comparatif fait 10 fois plus et traite les mêmes questions DRH. | Sections fiscalité suisse, logistique studio ou locaux, étapes de mise en place. Le titre du comparatif devient « Sport en entreprise à Genève : formats, budget, mise en place ». | prix programme (fusionné aussi), comparatif, burn-out |
| `/blog/prix-programme-sport-entreprise-geneve` | `/blog/team-building-boxe-geneve-cohesion-equipe` | Position en chute (14,6, puis 30,1 sur 28 jours). Le prix corporate est maintenant public sur `/services/corporate` (CHF 220 à 600 la séance). Ses requêtes parlent du prix d'un événement ou d'un team building. | Une section « Combien coûte un team building boxe à Genève » avec la fourchette publique et les 4 paramètres (taille, lieu, fréquence, format). La partie fiscale va dans le comparatif. | guide DRH (fusionné), comparatif |
| `/blog/bienfaits-boxe-cadres-managers-geneve` | `/blog/burn-out-prevention-sport-cadres-geneve` | Explorée et non indexée depuis octobre : Google la juge en double du burn-out. | La section « Un coaching adapté aux agendas chargés » et la FAQ « Peut-on venir entre midi et deux ? », en fin d'article burn-out, avec un lien vers `/services/coaching-prive`. | confiance (lien à retirer : intention B2C femme vers B2B), team building, comparatif, burn-out, studio vs salle (fusionné) |
| `/blog/equipement-boxe-debutant-geneve` | `/blog/premier-cours-de-boxe-preparation` | Non indexée depuis mai. « Premier cours : quoi porter » répond déjà à la moitié de la question ; « gants femme » répond à l'autre. | La liste minimale, ce que le studio prête (gants 12 et 14 oz, sous-gants), le budget en CHF, ce qu'il ne faut pas acheter. | premier cours, gants femme, brouillons cardio-boxe et CrossFit |
| `/blog/studio-boxe-prive-vs-salle-classique-geneve` | `/blog/cours-boxe-prive-petit-groupe-collectif` (le jour de sa publication) | Non indexée depuis juillet. Elle double `/studio` et le futur comparatif des formats. | La section « Quand un club classique est le meilleur choix » (honnêteté, sans club nommé). | pilier `/cours-de-boxe-geneve` (lien « studio privé »), guide femme, premier cours, prix |

Chaque fusion se fait dans un seul commit : contenu repris, ancien `.mdx` retiré, redirection ajoutée, liens internes repointés, `updatedDate` mis à jour sur la page qui reçoit.

### Rafraîchissements (quoi exactement)

**Femmes**

- `boxe-femme-geneve-guide-complet` : la requête « cours de boxe pour femme débutant » est en position 10,8 avec 122 impressions. Le guide perd sur « boxe femme geneve » face à `/services/boxe-femme` (4,9 contre 13,9) : c'est normal, le service doit gagner. Action : recentrer le titre et le H1 sur « débutante » sans « Genève », mettre la réponse dans la première phrase de chaque H2 (format CRISP), ajouter les liens vers les articles règles, quelle boxe, gants, self-défense, et un lien vers `/services/boxe-femme` avec l'ancre « cours de boxe femme à Genève ».
- `effet-boxe-corps-femme-geneve` : reçoit la section « massive ». Position 4,6 et 0 clic sur sa requête principale : réécrire la meta pour annoncer la réponse (« posture, tonicité, endurance : ce qui change en 3 mois »). Répondre au bloc « Autres questions » de Google : « Quels sont les effets de la boxe sur le corps des femmes ? ».
- `boxe-perte-de-poids-femme-geneve` : 2 192 impressions pour 7 clics (CTR 0,3 %). Le titre d'octobre est déjà en ligne. Action : une réponse de 40 à 50 mots en tête de la section « Est-ce que la boxe fait vraiment maigrir ? », et un H2 « Est-ce que la boxe fait perdre du ventre ? » (question vue dans le bloc « Autres questions » de Google). Raccourcir le H2 « massive » en un renvoi vers l'article effet.
- `gants-de-boxe-femme-debutante` : la page progresse (886 impressions contre 294). Action : un tableau taille en onces selon le gabarit en haut de page, le titre « Gants de boxe femme : quelle taille choisir pour débuter », un H2 « Existe-t-il des gants spécial femme ? ».
- `boxe-confiance-en-soi-femme-geneve` : « reprendre confiance en son corps genève » reste en position 12,2 malgré le nouveau titre. Action : un H2 qui reprend la requête mot pour mot, retirer le lien vers l'article cadres (B2B), ajouter le lien vers self-défense (posé en octobre dans le plan, pas encore fait).
- `boxe-self-defense-femme-geneve` : en hausse (387 impressions contre 56). La recherche locale « self défense femme genève » montre surtout des stages d'autodéfense féministe et du krav maga. Action : assumer l'angle informationnel « la boxe est-elle une bonne self-défense pour une femme ? », dire que des stages d'autodéfense existent à Genève (sans nommer de structure), garder les limites. Mise à jour avant le 8 mars.
- `boxe-regles-cycle-menstruel` et `quelle-boxe-choisir-femme-geneve` : contenu correct, jamais découvert. Action : liens depuis `/services/boxe-femme` (bloc « à lire ») et depuis le guide, puis « Demander l'indexation » dans Search Console. `quelle-boxe` répond aussi à la question Google « Quel type de boxe pour une femme ? ».
- `a-quel-age-commencer-la-boxe` : jamais découvert. Action : liens depuis le pilier `/cours-de-boxe-geneve` et `combien-seances`, demande d'indexation, et une section « Commencer à 40 ou 50 ans quand on est une femme » (la requête « reprendre le sport après 50 ans genève » apparaît sur l'article confiance, position 6,4), avec un lien vers l'article ménopause quand il sort.

**Entreprises**

- `activites-sportives-entreprise-geneve-comparatif` : devient le guide unique du sport en entreprise (reçoit le guide DRH). La recherche « sport en entreprise genève » ne montre que des annuaires et des coachs : la place est libre pour un vrai guide.
- `team-building-boxe-geneve-cohesion-equipe` : nouvel angle « organiser un team building sportif à Genève ». La recherche « team building genève » ne montre que des listes d'idées et des agences : on répond avec des formats (pas des enseignes), le prix public, la logistique (30 m² suffisent, jusqu'à 30 km autour du canton, pas en France), et une section décembre (reprend le brief de fin d'année abandonné). La page commerciale reste `/services/corporate`.
- `burn-out-prevention-sport-cadres-geneve` : la position tombe (7,6 à 13,9) et la grosse requête « burn out sportif » (60 impressions, position 53) parle du burn-out de l'athlète, pas du salarié. Action : titre « Burn-out et sport : prévenir l'épuisement au travail », un chiffre suisse sourcé (Job Stress Index de Promotion Santé Suisse), reprise de la section cadres.

**Débutants**

- `premier-cours-de-boxe-preparation` : 295 impressions, 0 clic, 90 % Suisse. Reçoit l'équipement. Titre et meta à retravailler une fois la fusion faite.

### Gardés sans travail de fond

- `la-boxe-est-elle-dangereuse-blessures-loisir` : meilleure page du blog (45 clics, en hausse). Seul ajout possible plus tard : un H2 « Les blessures les plus fréquentes en boxe » (« blessure boxe », 48 impressions, position 31), idéalement avec la relecture du physio partenaire (voir le plan, § liens et partenaires).
- `combien-seances-boxe-par-semaine-debutant` : stable, position 5,8, public surtout français. Ne rien changer.
- `prix-cours-boxe-geneve-2026` : mis à jour le 16 déc. En janvier, passer le titre en « 2027 » sans changer l'URL (l'historique compte plus que l'année dans l'adresse).

## 5. Cannibalisation

| Requête | Pages en concurrence | Décision |
|---|---|---|
| effet de la boxe sur le corps femme (≈100 impr.) | `effet-boxe-corps` (4,6) et `massive-epaules` (5,5) | Fusion dans `effet` |
| boxe femme / boxe feminine / boxe femme geneve | `/services/boxe-femme`, `guide-complet`, `effet`, `massive` | Le service garde « boxe femme genève » ; le guide vise « débutante » ; `effet` vise le corps |
| cours de boxe genève femme (150 impr.) | `/services/boxe-femme` (5,3) et `guide-complet` (16,2) | Le service garde ; le guide lui renvoie avec l'ancre exacte |
| corporate (sport en entreprise, prix, team building, stress) | 6 articles entre les positions 11 et 15 | Regroupement à 3 articles |
| boxe geneve / cours de boxe geneve | `/studio` (8,2) et `/cours-de-boxe-geneve` (14,0) | Hors périmètre de cet audit ; Meeeters recommande `/studio` comme page cible |
| coach boxe (162 impr., 0 clic) | accueil, `/services/coaching-prive`, `/services/coaching-solo`, `/blog` | Hors périmètre ; piste : une page « coach de boxe privé à Genève » |

## 6. Quick wins (position 5 à 15, impressions suffisantes)

| Requête | Page | Impr. 90 j | Position | Action |
|---|---|---|---|---|
| cours de boxe genève femme | `/services/boxe-femme` | 146 | 5,3 (3,5 sur 28 j) | Garder ; liens du guide vers le service avec cette ancre |
| cours de boxe pour femme débutant | `guide-complet` | 122 | 10,8 | Titre, H1 et H2 en réponse directe (S3) |
| gant de boxe femme débutant | `gants-de-boxe-femme-debutante` | 80 | 7,0 | Tableau des tailles en tête (S3) |
| gants de boxe femme | `gants-de-boxe-femme-debutante` | 79 | 14,9 | Idem |
| reprendre confiance en son corps genève | `boxe-confiance-en-soi-femme-geneve` | 77 | 12,2 | H2 qui reprend la requête (S3) |
| boxe geneve | `/studio` | 57 | 8,2 | Hors périmètre |
| est ce que la boxe fait maigrir | `boxe-perte-de-poids-femme-geneve` | 53 | 6,7 | Réponse courte en tête de section (S3) |
| effet de la boxe sur le corps femme | `massive` puis `effet` | 51 + 49 | 5,5 / 4,6 | Fusion (S1) |
| boxe la plus dangereuse | `la-boxe-est-elle-dangereuse` | 13 | 10,3 | Plus tard |

## 7. Brouillons (7) et briefs restants

Faits à reporter dans tous les brouillons avant publication : Small Group au prix « selon le nombre de personnes » ; pack Round by Round de 10 séances à CHF 300 ; boxe anglaise uniquement ; contact léger seulement en séance privée ; pas de séance femme dédiée, mais une séance collective femme privatisable ; aucune affirmation sur le post-partum au studio. Le fichier `docs/tarifs-reference.md` date de mars (Small Group à CHF 200) : il doit être aligné avant de servir de source.

| Brouillon | État | Verdict | Créneau |
|---|---|---|---|
| `cours-boxe-prive-petit-groupe-collectif` | Prêt ; Small Group déjà « selon le nombre de personnes » ; avis à revalider par Nicolas | **Publier après retouches** : pack Round by Round CHF 300, intégrer la section reprise de `studio-vs-salle`, date | S5 (2 févr.) |
| `seance-boxe-femme-specificites` | Relecture santé manquante ; l'avis conseille encore le privé d'abord ; passage post-partum | **Réécrire en partie** : retirer toute affirmation post-partum liée au studio, aligner l'avis (Round by Round sans prérequis), ajouter « séance collective femme privatisable », relecture santé | S7 (16 févr.), si relecteur trouvé |
| `boxe-ou-pilates-se-tonifier` | Relecture santé (H3 reprise) ; avis à valider | **Publier après relecture** | S10 (9 mars) |
| `boxe-menopause-os-equilibre` | Relecture santé bloquante | **Publier après relecture** (le physio partenaire peut relire) | S13 (30 mars), conditionnel |
| `cardio-boxe-ou-boxe-technique` | Prêt, avis à valider ; hors clusters | **Publier tel quel** après validation de l'avis, en créneau de réserve | S21 (25 mai) |
| `boxe-ou-crossfit-hyrox` | Sources à revérifier ; hors clusters | **Publier après vérification des sources**, en créneau de réserve | S23 (8 juin) |
| `boxe-preparation-course-escalade` | Course passée (5–6 déc. 2026) | **Réécrire** pour l'édition 2027 (dates à vérifier sur escalade.ch) | Hors fenêtre : début novembre 2027 |

| Brief sans article | Verdict | Raison |
|---|---|---|
| `round-by-round-deroule-seance` | **Rédiger** | Faits disponibles (8 max, 1 coach, 50 min, musique, première séance offerte, pack CHF 300) ; priorité commerciale n° 2 de Nicolas. S8 (23 févr.) |
| `offrir-cours-boxe-noel-geneve` | **Réécrire** en article cadeau toute l'année | Noël passé ; faits de `/offrir-un-cours` (PDF nominatif, tous formats aux prix de la grille, dès 8 ans, non remboursable, particuliers seulement). Saint-Valentin S6 (9 févr.), mise à jour fête des mères S18 (4 mai) |
| `reprendre-boxe-apres-grossesse` | **Réécrire**, conditionnel | Réponse de Nicolas ambiguë : article santé général, aucune promesse sur le studio, relecture physio obligatoire. S20 (18 mai) si relecteur |
| `ce-que-nous-refusons-studio-boxe` | **Garder en attente** | Exige un entretien de 15 min avec Nicolas. S26 (29 juin) si l'entretien a lieu |
| `boxe-parent-enfant-seance` | **Bloqué** | Assurance mineurs non vérifiée. Ne pas planifier |
| `coaching-boxe-domicile-ou-studio` | **Garder en attente** | Faits domicile (D1 à D3) non tranchés ; hors clusters |
| `reprendre-boxe-six-semaines-bases` | **Reporter** à la rentrée de septembre 2027 | Sujet de janvier ; le plan n'est pas validé par Nicolas et les fusions passent avant |
| `choisir-boxe-anglaise-thai-kickboxing` | **Abandonner** | Cannibaliserait `quelle-boxe-choisir-femme-geneve` ; le studio ne fait que de la boxe anglaise ; volumes non mesurables |
| `cours-sport-rembourses-assurance-complementaire` | **Abandonné** (déjà décidé) | Pas de label vérifié |
| `team-building-fin-annee-geneve-boxe` | **Abandonné comme article** (déjà décidé) | Devient la section décembre de `team-building-boxe-geneve-cohesion-equipe` |

## 8. Limites des données

- Search Console masque les requêtes rares : pour « combien de séances », les requêtes visibles ne couvrent qu'une petite part des 2 366 impressions.
- La part par pays vient d'un échantillon (Google en masque une partie quand on croise page et pays) : à lire comme une tendance.
- Les volumes DataForSEO (Google Ads, Suisse, français) sont arrondis par paliers et souvent sous 10 : « boxe femme » 50, « cours de boxe genève femme » 40, « self défense femme » 90, « team building genève » 70. Les impressions Search Console sont souvent plus fiables que ces volumes pour un marché aussi petit.
- Les pages de résultats Google ont été relevées par DataForSEO depuis Genève, sur ordinateur. Elles diffèrent du mobile et des résultats personnalisés : Search Console donne `/services/boxe-femme` en position 4,9 sur « boxe femme geneve », alors que le relevé ne la montre pas dans les 9 premiers.
- La date exacte de mise en ligne de la refonte n'est pas connue : on ne peut pas encore mesurer l'effet des titres d'octobre.
