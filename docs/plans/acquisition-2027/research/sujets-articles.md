---
ticket: tickets/01-sujets-articles.md
created_on: 2026-12-16
sources:
  - DataForSEO, volumes Google Ads, Suisse, français (et anglais pour 10 requêtes), relevés le 2026-12-16 ; moyenne mensuelle par paliers
  - DataForSEO Labs, suggestions de mots-clés pour « boxe », « team building », « sport entreprise » (Suisse, français), 2026-12-16
  - DataForSEO SERP, Google mobile depuis Genève, bloc « Autres questions » de 6 requêtes, 2026-12-16
  - Suggestions de recherche Google (hl=fr, gl=ch), 15 amorces, 2026-12-16
  - docs/seo/audit-articles-2026-12.md et docs/seo/plan-editorial-2027.md (base, non refaits), grep des 22 articles et des 7 brouillons de content/_drafts/blog/
---

# Sujets d'articles longue traîne : ce qui reste à couvrir

## Les 5 constats les plus importants

1. **Le cluster femmes est presque saturé.** Les questions de Google (« quel type de boxe pour une femme », « pourquoi faire de la boxe femme », « quel âge », « fait-elle maigrir », « effet sur le corps ») ont déjà toutes un article existant ou prévu. Les nouveaux sujets femmes trouvés (bras, ventre, endométriose, 50 ans, tenue, protections) sont des sections d'articles existants, pas des articles.
2. **Le cluster entreprise n'a presque pas de demande en Suisse.** « sport en entreprise » : 10 par mois ; « cohésion d'équipe » : 40 ; « bien-être au travail » : 40 ; « team building genève » : 70 à 110. Chaque requête neuve tombe sur un article existant (team building, comparatif, burn-out) ou prévu (chiffres du stress, Friendly Work Space, assurance, pause active). Un seul sujet neuf à risque faible : l'intégration des nouveaux collaborateurs.
3. **La demande locale va aux pages, pas aux articles.** « club boxe geneve » 1 000, « boxe geneve » 260, « boxe thai geneve » 210, « cours de boxe geneve » 110 (sans accent ; avec accent, 20 à 30). Ce sont des recherches de lieu : `/studio`, `/cours-de-boxe-geneve` et les pages services les servent. Un article par quartier (Eaux-Vives, Plainpalais, Carouge) serait une page satellite que Google écarte.
4. **Les sujets vraiment libres sont techniques et grand public** : shadow boxing (390), coups de base (jab 40, uppercut 40), bandes (50), corde à sauter, sac de frappe (320, résultats marchands), boxe ou musculation. Ils attirent surtout la France et des profils « pur boxe », ceux que Nicolas veut éviter. Ils servent la notoriété, peu les réservations (même constat que l'audit pour « dangereuse » et « combien de séances »).
5. **Les questions longues de type ChatGPT ne demandent pas plus d'articles.** Elles combinent un lieu, un profil, un prix et la peur du contact (« femme de 35 ans, jamais boxé, cours à Genève sans prendre de coups ? »). Elles se servent avec des pages qui donnent des faits nets : `/services/boxe-femme`, `/tarifs`, `/services/corporate`, le guide débutante. Leur volume n'est pas mesurable (n.m.).

## Nouveaux sujets candidats par cluster

Lecture : volume Google Ads Suisse en français, par mois, par paliers ; « n.m. » = non mesurable (sous le seuil ou absent). Risque de doublon : **faible** = aucun article existant ou prévu ne vise la même intention ; **moyen** = article possible seulement avec un angle net, sinon section ; **fort** = section d'un article existant ou prévu, pas d'article.

### Femmes

| Sujet | Requête principale | Volume CH | Intention | Page à servir | Article existant ou prévu le plus proche | Risque |
|---|---|---|---|---|---|---|
| Sport pour se défouler et évacuer la colère | quel sport pour se défouler | 10 (« évacuer la colère » 10) | Information | `/services/round-by-round`, `/services/boxe-femme` | `boxe-confiance-en-soi-femme-geneve` (corps), `burn-out` (travail) | faible, si l'angle reste l'émotion et pas le travail |
| Boxe pendant la grossesse | boxe femme enceinte | 10 (« sport enceinte » 10) | Information santé | aucune offre : article santé général | brief `reprendre-boxe-apres-grossesse` (S20) | moyen : à fusionner dans un seul article grossesse, relu par le physio |
| Protections : protège-poitrine, coquille, protège-dents | protège dents boxe | 40 (« coquille boxe femme » 10) | Information, mi-commerciale | `premier-cours` | tenue femme (S14), `gants-de-boxe-femme-debutante` | moyen : section de la tenue (contact léger seulement en privé) |
| Bras qui pendent, tonifier les bras | quel exercice pour les bras qui pendent | 10 | Information | `/services/boxe-femme` | `effet-boxe-corps-femme-geneve` (reçoit « la boxe muscle-t-elle les bras ») | fort |
| Quel sport donne le plus beau corps à une femme | (question Google) | n.m. | Comparaison | `/services/boxe-femme` | `effet`, brouillon `boxe-ou-pilates` | fort |
| Endométriose, règles douloureuses | sport endométriose | 10 | Information santé | `/services/boxe-femme` | `boxe-regles-cycle-menstruel` | fort |
| Boxe après 50 ans, femme | sport après 50 ans femme | n.m. | Information | pilier | section de `a-quel-age` (S4), brouillon ménopause | fort |
| Perdre du ventre, affiner les cuisses | quel sport pour perdre du ventre | n.m. | Information | `/services/boxe-femme` | H2 « ventre » de `perte-de-poids` (S3) | fort |
| Peur du regard, première fois | boxe intimidant, boxe timide | n.m. | Information | `/services/boxe-femme` | guide débutante | fort |
| Boxe pour fille ado | boxe ado | 10 | Commerciale | aucune | parent-enfant bloqué (assurance mineurs) | écarté |

### Cours de boxe à Genève et débutants

| Sujet | Requête principale | Volume CH | Intention | Page à servir | Article existant ou prévu le plus proche | Risque |
|---|---|---|---|---|---|---|
| Shadow boxing : c'est quoi, comment faire, est-ce efficace | shadow boxing | 390 (4 questions Google) | Information | `/services/round-by-round`, pilier | mots en passant dans `premier-cours` | faible |
| Les coups de base : jab, direct, crochet, uppercut | jab boxe | 40 (uppercut 40, crochet 10) | Information | pilier, `/services/coaching-solo` | aucun | faible |
| La garde et les déplacements | garde boxe | 10 | Information | pilier | aucun ; garder distinct des coups | faible |
| Mettre ses bandes de boxe | bande de boxe | 50 (« bandes » 20, « comment mettre » 10) | Information pratique | `premier-cours` | `equipement` fusionné dans `premier-cours` (liste, pas la méthode) | faible |
| Corde à sauter en boxe : pourquoi, comment | corde à sauter | 170 générique, 10 avec « boxe » | Information | pilier | aucun | faible |
| Un sac de frappe à la maison : utile pour débuter ? | sac de frappe | 320 (résultats surtout marchands) | Commerciale produit | `/services/coaching-solo` | aucun | faible (intention marchande, peu de chances de classer) |
| Boxe ou musculation | boxe ou musculation | n.m. | Comparaison | pilier, `/services/coaching-solo` | brouillons `boxe-ou-crossfit-hyrox`, `boxe-ou-pilates` | faible |
| Boxe sans contact : c'est quoi, pour qui | boxe sans contact | 10 | Information, mi-commerciale | `/services/round-by-round`, `/services/boxe-femme` | `la-boxe-est-elle-dangereuse`, guide débutante | moyen : la peur n° 1 citée par Nicolas, mais déjà la promesse du guide |
| La boxe anglaise : principe, règles, différences | qu'est-ce que la boxe anglaise | 10 (3 questions Google) | Information | pilier | `quelle-boxe-choisir-femme-geneve` ; comparatif non genré abandonné | moyen |
| Apprendre la boxe seul, à la maison | apprendre la boxe seul | 10 | Information | `/services/coaching-solo` | shadow boxing (ci-dessus) | moyen |
| Combien de temps pour apprendre la boxe | progresser en boxe | 10 | Information | pilier | `combien-seances-boxe-par-semaine-debutant` | moyen |
| Quels muscles la boxe fait travailler | boxe muscles sollicités | 10 | Information | pilier | `effet` (femme), section « massive » | moyen |
| Boxe et mal de dos, posture | est-ce que la boxe est bon pour le dos | n.m. | Information santé | physio partenaire | H2 blessures de `dangereuse`, pause active (S17) | moyen |
| Certificat médical, contre-indications | boxe contre indication | 10 | Information | pilier | `dangereuse` | moyen (règles suisses à vérifier) |
| Boxe ou course à pied | boxe ou course à pied | n.m. | Comparaison | pilier | brouillon `boxe-preparation-course-escalade` | moyen |
| Boxe, coordination et concentration | boxe concentration | n.m. | Information | pilier | `dangereuse` (cerveau, côté risque) | moyen |
| Améliorer son cardio par la boxe | boxe cardio | 10 | Information | `/services/round-by-round` | brouillon `cardio-boxe-ou-boxe-technique`, `perte-de-poids` | moyen |
| Reprendre le sport en janvier | reprendre le sport | 10 | Information, saisonnière | pilier | brief `reprendre-boxe-six-semaines` (reporté), sujet Meeeters du 7 janv. | moyen |
| Boxer à midi ou le matin à Genève | boxe le matin | 10 | Commerciale | `/services/round-by-round` | FAQ « midi » reprise dans `burn-out` | moyen |
| Boxe en couple | boxe couple | 10 | Commerciale | `/services/coaching-duo-trio` | offrir (S6), entre amies (S9) | moyen |
| Coach de boxe privé à Genève | coach boxe | 40 (162 impressions, 0 clic) | Commerciale | `/services/coaching-prive` | la page service elle-même | fort : retravailler la page, pas d'article |
| Boxe par quartier ou ville voisine | boxe nyon, boxe genève carouge | 90 et 10 (autres n.m.) | Locale | `/studio` | pilier | écarté (pages satellites) |
| Boxe thaï à Genève | boxe thai geneve | 210 | Commerciale | aucune | article Wildcat (S22) | écarté (offre absente) |
| Boxe enfant à Genève | cours de boxe enfant genève | n.m. (forte présence dans les suggestions) | Commerciale | aucune | parent-enfant bloqué | écarté |

### Entreprises et team building

| Sujet | Requête principale | Volume CH | Intention | Page à servir | Article existant ou prévu le plus proche | Risque |
|---|---|---|---|---|---|---|
| Une activité sportive pour intégrer les nouveaux collaborateurs | intégration nouveaux collaborateurs | 20 | Information | `/services/corporate` | `team-building` (un mot en passant) | faible |
| Sport offert par l'employeur : quel traitement fiscal en Suisse | sport en entreprise avantage fiscal | 10 (résultats français) | Information | `/services/corporate` | section fiscale reprise dans le comparatif (S2) | moyen |
| Salle de sport ou abonnement fitness payé par l'employeur | salle de sport entreprise | 10 | Comparaison | `/services/corporate` | comparatif des formats | moyen |
| Mesurer l'effet d'un programme sport | sport en entreprise chiffres | n.m. | Information | `/services/corporate` | chiffres du stress (S11), programme 3 mois (S19) | moyen |
| Cohésion d'équipe : quelles activités | cohésion d'équipe | 40 (« activité » 10) | Information | `/services/corporate` | `team-building-boxe-geneve-cohesion-equipe` | fort |
| Team building sportif, en intérieur, petit budget, 10 ou 20 personnes | team building sportif | 10 chacun (« en intérieur » 0) | Commerciale | `/services/corporate` | `team-building` (format, prix, logistique) | fort |
| Prix moyen d'un team building | (question Google) | n.m. | Commerciale | `/services/corporate` | section prix de `team-building` (S2) | fort |
| Idée de sortie d'entreprise, séminaire | idée sortie entreprise | 20 (« séminaire genève » 10) | Commerciale | `/services/corporate` | `team-building` | fort |
| Santé mentale, stress au travail | stress au travail | 20 (« santé mentale au travail » 20) | Information | `/services/corporate` | `burn-out`, chiffres du stress (S11) | fort |
| QVT, bien-être au travail | bien-être au travail | 40 (« qvt » 30, terme français) | Information | `/services/corporate` | comparatif, Friendly Work Space (S12) | fort |
| Sédentarité au bureau | sédentarité | 170 générique | Information | physio partenaire | pause active (S17) : à viser avec ce mot | fort |
| Boxe et leadership, management | boxe management | n.m. | Information | `/services/corporate` | `cadres` fusionné dans `burn-out` | fort |
| Challenge sportif, cadeau collaborateurs | challenge sportif entreprise | 10 | Commerciale | aucune | aucun | écarté (offre absente ; bon cadeau réservé aux particuliers) |
| Team building Nyon, Suisse romande | team building suisse romande | 20 (Nyon 10) | Locale | `/services/corporate` | `team-building` | écarté (pages satellites ; Lausanne hors rayon) |

Hors langue, pour mémoire : « personal trainer geneva » 170, « team building geneva » 70, « boxing geneva » 50 (anglais, Suisse). Le site est en français ; c'est une autre décision.

### Questions longues de type ChatGPT (non mesurables)

| Question type | Page qui y répond déjà |
|---|---|
| Je suis une femme de 35 ans, jamais boxé : où prendre un cours à Genève sans prendre de coups ? | `/services/boxe-femme`, guide débutante |
| Combien coûte une séance de boxe privée à Genève ? | `prix-cours-boxe-geneve-2026`, `/tarifs` |
| Une idée de team building sportif à Genève pour 12 personnes, avec un budget ? | `team-building` (après S2), `/services/corporate` |
| Boxe anglaise ou kickboxing pour débuter ? | `quelle-boxe-choisir-femme-geneve` ; candidat « boxe anglaise » (moyen) |
| Peut-on apprendre la boxe seul avec un sac ? | candidats shadow boxing et sac de frappe |
| La boxe est-elle bonne pour le dos ? | candidat « dos » (moyen, physio) |

## Combien de sujets distincts, et ce que ça implique

**Compte** : 9 sujets neufs à risque faible (1 femmes, 7 débutants et technique, 1 entreprise). Seuls 2 touchent vraiment les trois sujets demandés (se défouler, intégration des collaborateurs) ; les 7 autres sont des sujets techniques grand public, peu locaux. S'y ajoutent 18 sujets à risque moyen, publiables seulement avec un angle net ou à verser comme sections, et 21 sujets à risque fort ou écartés.

**Pour un rythme de 3 par semaine pendant 13 semaines (39 créneaux, environ 36 articles)** :

1. Le plan 2027 prévoit déjà 9 articles de S5 à S13, dont 3 attendent un relecteur santé, et 8 autres plus tard dans l'année qu'on peut avancer (tenue, assurance, pause active, programme 3 mois, cardio, CrossFit, Wildcat, manifeste), dont plusieurs attendent Nicolas, le physio ou un juriste.
2. Avec les 9 sujets faibles et 3 sujets moyens bien angulés (boxe sans contact, boxe anglaise, grossesse fusionnée avec le post-partum), on arrive à environ 29 articles neufs au plus, dont une douzaine conditionnels et une moitié hors des trois sujets.
3. 36 articles distincts en 13 semaines n'existent donc pas sans doublons. Les forcer reproduirait le problème de l'audit : 6 articles sur 22 déjà absents de Google, sur un site qui a peu d'autorité.
4. Rythme tenable : 1 article neuf par semaine dans les trois sujets, plus 1 article technique ou grand public par semaine au plus (la réserve de 7 dure 7 semaines). Le troisième créneau sert aux 19 travaux de l'audit (13 rafraîchissements, 6 fusions), qui comptent comme publications pour Google.
5. Après mars, le créneau « données » du plan (S24) reste la bonne source de sujets neufs : une requête qui apparaît dans Search Console sans page dédiée.
