---
status: calendrier validé par Jon le 2026-12-16 (ticket Rythme et calendrier du blog) ; remplace la partie calendrier de docs/seo/plan-editorial-2026-10-11.md
created_on: 2026-12-16
period: 2027-01-04 → 2027-07-02 (26 semaines)
sources:
  - docs/seo/audit-articles-2026-12.md (données GSC 90 jours, indexation, verdicts)
  - DataForSEO, volumes Google Ads Suisse en français et pages de résultats relevées depuis Genève, 2026-12-16
  - docs/_research/2026-10-17-concurrence-serp.md (concurrence d'octobre)
  - docs/topical-map-boxe-femme-geneve.md, docs/seo/context.md, docs/seo/maillage.md
  - faits du studio : src/pages/, docs/business/profile.md, réponses de Nicolas (19 oct. et 1er déc.)
---

# Plan éditorial 2027 : femmes et entreprises

## Les 5 décisions les plus importantes

1. **Janvier répare en même temps qu'il publie** : fusions, indexation et quick wins de l'audit tournent en parallèle des premiers articles neufs, qui ne pointent jamais vers une page en cours de fusion.
2. **Trois articles neufs par semaine dès janvier** (lundi, mercredi, vendredi), en parallèle des réparations, plus un rafraîchissement par semaine dès février et un article Meeeters le premier jeudi du mois. Aucun article n'attend de relecteur : les articles santé sortent à leur date, relus après coup (§ 5).
3. **Femmes : approfondir ce qui marche** (silhouette, débutante, équipement, cycle, âge) et ouvrir trois sujets neufs : venir entre amies, la tenue, offrir un cours. Pas de nouvel article qui double un article existant.
4. **Entreprises : un guide, une page « organiser », une page burn-out, puis des sujets suisses que personne à Genève ne traite** : chiffres du stress au travail, label Friendly Work Space, assurance accident, pause active. On écarte « afterwork Genève » (Google n'y montre que des bars).
5. **Chaque section d'article suit la méthode CRISP** : une question en H2, la réponse dès la première phrase, puis la raison, un fait du studio confirmé, un chiffre sourcé et une phrase qui amène la question suivante.

## 1. Ce qui ne bouge pas

- Les règles de marque, de signature, de santé et de production du plan d'octobre restent valables (`docs/seo/plan-editorial-2026-10-11.md`, § 1 et § 6) : vouvoiement, aucune promesse de résultat ou de santé, aucun club nommé dans un article, bloc « Notre avis » dans les comparatifs, signature « Équipe Bis Repetita » tant que Nicolas n'a pas validé le texte.
- Faits du studio à jour au 15 déc. : boxe anglaise uniquement ; studio depuis février 2024 ; Small Group au prix « selon le nombre de personnes » ; Round by Round 8 personnes au plus, 1 coach, 50 min, pas de séance offerte (retirée le 15 déc.), pack de 10 séances à CHF 300 ; contact léger seulement en séance privée ; pas de séance femme dédiée, mais une séance collective femme privatisable ; bon cadeau dès 8 ans, réservé aux particuliers ; pas de fermeture à Noël pour le privé ; entreprises : CHF 220 à 600 la séance, devis sous 48 h, jusqu'à 30 km autour du canton (pas en France).
- Ne rien affirmer sur le post-partum au studio ; parent-enfant bloqué.
- Liens entrants datés : `docs/seo/maillage.md`, à compléter à chaque publication.

## 2. Cluster femmes

**Page commerciale (conversion)** : `/services/boxe-femme`. **Hub informationnel** : `/blog/boxe-femme-geneve-guide-complet`. **Pilier racine** : `/cours-de-boxe-geneve`.

Volumes : DataForSEO, Google Ads, Suisse, français, moyenne mensuelle par paliers (« n.m. » = non mesurable, sous le seuil). Impressions : Search Console, 90 jours. Pour un marché aussi petit, les impressions Search Console sont souvent plus parlantes que les volumes.

| Article | Statut | Requête principale | Longue traîne | Intention | Volume / impressions | Lien vers |
|---|---|---|---|---|---|---|
| `/services/boxe-femme` | Page service | boxe femme genève | cours de boxe genève femme (40), cours de boxe femme (30), boxe femme (50) | Commerciale | n.m. ; 90 impr., pos. 4,8 | Réservation `/#planning` |
| `boxe-femme-geneve-guide-complet` | À rafraîchir (S3) | cours de boxe pour femme débutante | boxe débutant femme, faut-il être sportive, première séance | Information | n.m. ; 122 impr., pos. 10,8 | `/services/boxe-femme` |
| `effet-boxe-corps-femme-geneve` | Reçoit `massive` (S1) | effet de la boxe sur le corps femme | boxe avant après femme, la boxe rend-elle massive, est-ce que la boxe muscle les bras | Information | 10 ; ≈100 impr. (2 pages) | hub, `/services/boxe-femme` |
| `boxe-perte-de-poids-femme-geneve` | À rafraîchir (S3) | est-ce que la boxe fait maigrir | la boxe fait-elle perdre du ventre, boxe calories (10), 1 h de boxe calories | Information | 10 ; 53 + 19 + 15 impr. | `effet`, hub |
| `gants-de-boxe-femme-debutante` | À rafraîchir (S3) | gants de boxe femme | taille gants de boxe femme (10), gant de boxe femme débutant | Information, mi-commerciale | 20 ; 80 + 79 + 40 impr. | `premier-cours`, hub |
| Tenue de boxe pour femme | Nouveau (1er mars) | tenue boxe femme | brassière pour boxer, chaussures, cheveux, bijoux | Information | 10 ; impressions sur `massive` et `effet` | `gants`, `premier-cours` |
| `boxe-confiance-en-soi-femme-geneve` | À rafraîchir (S3) | reprendre confiance en son corps | confiance en soi femme (10), se sentir bien dans son corps | Information | 10 ; 77 impr., pos. 12,2 | `self-defense`, `/services/boxe-femme` |
| `boxe-self-defense-femme-geneve` | À rafraîchir (S4) | la boxe pour se défendre (femme) | self défense femme (90), cours self défense femme (30) | Information | 90 ; 387 impr. | `confiance`, `/services/boxe-femme` |
| `boxe-regles-cycle-menstruel` | Indexation (S1) | boxe pendant les règles | sport pendant les règles (10), sport et cycle menstruel (10) | Information | n.m. ; jamais découvert | `seance-femme`, `/services/boxe-femme` |
| `quelle-boxe-choisir-femme-geneve` | Indexation (S1) | quel sport de combat pour une femme | kickboxing femme (30), boxe anglaise femme (10) | Comparaison | 10 ; jamais découvert | hub, `/services/boxe-femme` |
| `seance-boxe-femme-specificites` | Brouillon (8 mars) | séance de boxe femme | programme boxe femme, brassière et sauts, cycle au ressenti | Information | n.m. | `/services/boxe-femme` |
| `boxe-ou-pilates-se-tonifier` | Brouillon (15 mars) | boxe ou pilates | quel sport pour se tonifier | Comparaison | n.m. (« pilates genève » 140 vise des studios de Pilates) | `effet`, `/services/boxe-femme` |
| `boxe-menopause-os-equilibre` | Brouillon (22 mars) | sport ménopause | quel sport pour perdre du ventre à la ménopause, os et impacts | Information santé | 10 | `a-quel-age`, `/services/boxe-femme` |
| `reprendre-boxe-apres-grossesse` | Brief (29 mars) | reprise du sport après accouchement | sport post partum (10), quel sport pour muscler le périnée | Information santé | 10 | `seance-femme`, physio partenaire |
| `a-quel-age-commencer-la-boxe` | Section « femmes 40 ans et plus » (S4) | commencer la boxe à 40 ou 50 ans | reprendre le sport après 50 ans | Information | n.m. ; 8 impr. sur `confiance` | `menopause`, pilier |
| Cours de boxe entre amies à Genève | Nouveau (15 févr.) | cours de boxe entre amies | duo entre amies, séance collective femme privatisable, enterrement de vie de jeune fille (evjf genève : 10) | Commerciale | n.m. | `/services/coaching-duo-trio`, `/services/boxe-femme` |
| Offrir un cours de boxe | Brief réécrit (1er févr., mise à jour S18) | offrir un cours de boxe | idée cadeau sport (20), cadeau Saint-Valentin, fête des mères | Commerciale | 20 | `/offrir-un-cours` |

Chaque article femme lie le hub en haut, `/services/boxe-femme` en bas, et deux articles frères. La page `/services/boxe-femme` reçoit un bloc de 4 liens choisis à la main : guide, effet, règles, quelle boxe (S1).

## 3. Cluster entreprises

**Page commerciale** : `/services/corporate`. **Hub informationnel** : `/blog/activites-sportives-entreprise-geneve-comparatif`, retitré « Sport en entreprise à Genève : formats, budget, mise en place » (reçoit le guide DRH).

| Article | Statut | Requête principale | Longue traîne | Intention | Volume | Lien vers |
|---|---|---|---|---|---|---|
| `/services/corporate` | Page service | team building boxe genève | boxe en entreprise, cours de boxe entreprise | Commerciale | n.m. | devis |
| `activites-sportives-entreprise-geneve-comparatif` | Reçoit le guide DRH (S2) | sport en entreprise | activité sportive entreprise (10), coach sportif entreprise (10), bien-être au travail (40) | Information | 10 à 40 | `/services/corporate` |
| `team-building-boxe-geneve-cohesion-equipe` | Nouvel angle, reçoit le prix (S2) | team building genève | idée team building (20), idée sortie entreprise (20), activité team building genève (10), prix team building genève | Commerciale | 70 (CPC CHF 9,6) | `/services/corporate` |
| `burn-out-prevention-sport-cadres-geneve` | Reçoit l'article cadres (S2) | burn-out et sport | prévention burn out (20), santé mentale au travail (20), gestion du stress au travail (10) | Information | 20 | hub, `/services/corporate` |
| Stress au travail en Suisse : les chiffres clés | Nouveau (22 janv.), page de chiffres | job stress index | santé au travail (90), risques psychosociaux (90) | Information | 140 | `burn-out`, hub |
| Label Friendly Work Space : la place de l'activité physique | Nouveau (5 févr.) | friendly work space | promotion santé suisse (320), santé en entreprise (10) | Information | 140 | hub, `/services/corporate` |
| Activité sportive d'entreprise : qui est assuré en cas d'accident ? | Nouveau (19 mars), relecture juridique après coup | assurance accident activité sportive entreprise | accident non professionnel, sortie d'entreprise | Information | n.m. ; question récurrente des RH (`docs/seo/context.md`) | `team-building`, `/services/corporate` |
| Pause active au bureau, avec un physio | Nouveau (avril), co-écrit | pause active au travail | sédentarité au travail (10), mal de dos bureau (10) | Information | 10 | hub, physio partenaire |
| Un programme sport en entreprise sur 3 mois | Nouveau (26 mars) | programme bien-être entreprise | formule trimestrielle, séances hebdomadaires sur site | Commerciale | 10 | `/services/corporate` |

**Écartés, avec la raison** :
- « afterwork genève » (110) : la page de résultats ne montre que des bars ; une ligne dans l'article team building suffit.
- « team building lausanne » (110) : Lausanne sort du rayon d'intervention (30 km autour du canton).
- « bike to work » (9 900) : marque d'une campagne vélo, aucun lien avec l'offre.
- Un nouvel article « team building de fin d'année » : déjà abandonné ; devient une section de l'article team building en octobre 2027.

## 4. Pages de résultats et concurrents (relevé DataForSEO depuis Genève, 16 déc. 2026)

| Requête | Qui sort | Angle dominant | Ce qu'ils ratent | Notre angle |
|---|---|---|---|---|
| boxe femme genève | Résultats faibles et mal ciblés : un club de Gênes (Italie), un coach personnel suisse, des pages de boxe femme en allemand (Zurich), un club de quartier, des cours de kickboxing | Créneaux et prix, peu de contenu | Aucune page ne répond aux peurs (contact, regard, silhouette) ni ne dit « sans contact » | Le service et le guide répondent ; garder la promesse « aucun contact imposé » |
| cours de boxe femme débutante | Coach personnel suisse, cours de kickboxing réservés aux femmes, salles de fitness ; bloc « Autres questions » : quel type de boxe pour une femme, à quel âge commencer, effets sur le corps, quelle boxe pour débuter | Offres de cours | Les réponses aux 4 questions du bloc existent déjà chez nous (`quelle-boxe`, `a-quel-age`, `effet`) | Rendre ces 3 pages visibles (indexation, liens) |
| self défense femme genève | Pack local krav maga ; stages d'autodéfense féministe d'associations | Stages ponctuels, militants ou associatifs | Personne n'explique ce qu'un sport de frappe apporte ou non | Informationnel honnête : réflexes, distance, confiance, limites ; sans nommer de structure |
| la boxe fait-elle maigrir | Pages en anglais, crossboxing, électroboxing, conseils de régime ; bloc « Autres questions » : est-ce que la boxe fait perdre du ventre | Générique, peu sourcé | Pas de chiffre sourcé, pas de délai réaliste | Réponse courte en tête, chiffre Harvard, H2 « ventre » |
| reprendre le sport après accouchement | Sites français (fitness, programmes, centre de santé) ; bloc « Autres questions » : règle 5-5-5, quel sport pour le périnée | Programmes génériques | Rien de suisse, rien sur un sport de frappe | Article santé relu par le physio, aucune promesse studio |
| sport ménopause | Sites français et une page athlètes ; bloc « Autres questions » : meilleur sport, ventre | Liste de sports | Les impacts et la charge pour l'os, souvent évités | Le brouillon ménopause traite déjà cet angle |
| team building genève | Office du tourisme (rubrique réunions), agences, listes d'idées, escape games, Tripadvisor | Listes d'idées originales | Aucun prestataire boxe, peu de prix, peu de logistique | Formats + prix public + logistique concrète |
| sport en entreprise genève | Registre du commerce, annuaires, coachs indépendants, une société de sport corporate | Annuaire | Aucun guide pour les RH genevois | Le comparatif devient ce guide |
| bien-être au travail genève | Site santé au travail, consultants, Fédération des entreprises romandes (FER) | Institutionnel, conseil | Le sport n'y est qu'une ligne | Chiffres suisses (Job Stress Index), Friendly Work Space |

Concurrents éditoriaux locaux (rappel d'octobre) : seul Le Carré Boxing Club publie régulièrement (environ 3 billets par mois, sans auteur ni source). Les plateformes (coachs-sportifs.ch, Superprof) tiennent les requêtes de prix. Notre avantage reste un auteur identifié, des prix publics, un cadre sans contact assumé et des articles sourcés.

## 5. Calendrier

Décidé le 16 déc. 2026 (ticket [Rythme et calendrier du blog](../plans/acquisition-2027/tickets/04-rythme-calendrier-blog.md)) : 3 articles neufs par semaine dès le 4 janvier (lundi, mercredi, vendredi), en parallèle des réparations de janvier ; 1 rafraîchissement par semaine dès février ; Meeeters le premier jeudi du mois (§ 7). Tous les articles sont produits d'avance, en lot, pour poser le maillage complet avant la première publication. Aucun article n'attend un relecteur : il sort à sa date et la relecture se fait après coup.

Règles du calendrier :
- Une requête principale par article ; aucune ne figure deux fois ni ne recoupe celle d'un article existant. `seo-gatekeeper` la contrôle au brief ; title, H1 et structure se règlent en production.
- Un sujet à risque fort (voir la recherche [sujets d'articles](../plans/acquisition-2027/research/sujets-articles.md)) n'est jamais un article : il devient une section d'un article existant, ajoutée pendant un rafraîchissement.
- En janvier, un article neuf ne pointe jamais vers une page fusionnée : ses liens visent la page qui reste.
- Chaque article neuf donne au moins un carrousel la même semaine ; un article technique donne aussi un réel s'il existe une vidéo de Nicolas qui montre le geste (rythme et compte Instagram : ticket « Ligne éditoriale Instagram »).
- Lundi : femmes et cours à Genève. Mercredi : technique et comparatifs. Vendredi : entreprises et pratique. Dans chaque groupe, les sujets de saison d'abord, puis par volume.

### Réparations de janvier (en parallèle des articles neufs)

| Semaine | Contenu | Cluster |
|---|---|---|
| S1 (4 janv.) | Fusion `massive` → `effet` (301) ; liens vers `regles`, `quelle-boxe`, `a-quel-age` depuis `/services/boxe-femme`, le guide et le pilier ; demande d'indexation des 3 URL dans Search Console (Jon) | Femmes |
| S2 (11 janv.) | Fusions entreprise : guide DRH → comparatif, prix → team building, cadres → burn-out (3 redirections) ; nouvel angle team building avec le prix public ; liens choisis à la main sur `/services/corporate` | Entreprises |
| S3 (18 janv.) | Quick wins femmes : guide débutante, gants (tableau des tailles), perte de poids (réponse courte, H2 « ventre »), confiance (H2 « reprendre confiance en son corps ») | Femmes |
| S4 (25 janv.) | Fusion `equipement` → `premier-cours` ; self-défense réangulée ; `a-quel-age` + section femmes 40 ans et plus | Femmes, débutants |

Dès février : 1 rafraîchissement par semaine, pris dans les verdicts « rafraîchir » de `docs/seo/audit-articles-2026-12.md`, en commençant par les pages qui ont le plus d'impressions ; chaque rafraîchissement absorbe les sujets à risque fort qui le concernent.

### Articles neufs, janvier à mars (39)

Source : brouillon ou brief existant dans `content/_drafts/blog/`, sinon nouveau. « Lien vers » : la page commerciale ou le pilier que l'article sert.

| Date | Article | Requête principale | Source | Lien vers |
|---|---|---|---|---|
| lun. 4 janv. | Reprendre le sport en janvier : six semaines pour poser les bases | reprendre le sport | brouillon `reprendre-boxe-six-semaines-bases` | `/cours-de-boxe-geneve` |
| mer. 6 janv. | Shadow boxing : c'est quoi, comment faire, est-ce efficace | shadow boxing | nouveau | `/services/round-by-round` |
| ven. 8 janv. | Boxer le matin ou à midi à Genève | boxe le matin | nouveau | `/services/round-by-round` |
| lun. 11 janv. | Boxe sans contact : c'est quoi, pour qui | boxe sans contact | nouveau | `/services/boxe-femme` |
| mer. 13 janv. | Les coups de base : jab, direct, crochet, uppercut | jab boxe | nouveau | `/cours-de-boxe-geneve` |
| ven. 15 janv. | Une activité sportive pour intégrer les nouveaux collaborateurs | intégration nouveaux collaborateurs | nouveau | `/services/corporate` |
| lun. 18 janv. | Comment se passe un cours Round by Round | cours de boxe collectif | brief `round-by-round-deroule-seance` | `/services/round-by-round` |
| mer. 20 janv. | Comment mettre ses bandes de boxe | bande de boxe | nouveau | `/blog/premier-cours-de-boxe-preparation` |
| ven. 22 janv. | Stress au travail en Suisse : les chiffres clés | job stress index | nouveau (page de chiffres) | `/services/corporate` |
| lun. 25 janv. | Cours privé, petit groupe ou collectif : lequel choisir (fusion `studio-vs-salle` le même jour, 301) | cours de boxe privé ou collectif | brouillon `cours-boxe-prive-petit-groupe-collectif` | `/services/coaching-prive` |
| mer. 27 janv. | La corde à sauter en boxe : pourquoi, comment | corde à sauter boxe | nouveau | `/cours-de-boxe-geneve` |
| ven. 29 janv. | Certificat médical et contre-indications à la boxe | boxe contre indication | nouveau | `/cours-de-boxe-geneve` |
| lun. 1er févr. | Offrir un cours de boxe | offrir un cours de boxe | brouillon `offrir-cours-boxe-noel-geneve`, réécrit toute l'année | `/offrir-un-cours` |
| mer. 3 févr. | La garde et les déplacements en boxe | garde boxe | nouveau | `/cours-de-boxe-geneve` |
| ven. 5 févr. | Label Friendly Work Space : la place de l'activité physique | friendly work space | nouveau | `/services/corporate` |
| lun. 8 févr. | La boxe en couple | boxe couple | nouveau | `/services/coaching-duo-trio` |
| mer. 10 févr. | Boxe ou musculation | boxe ou musculation | nouveau | `/services/coaching-solo` |
| ven. 12 févr. | La boxe est-elle bonne pour le dos ? | boxe mal de dos | nouveau | `/blog/la-boxe-est-elle-dangereuse-blessures-loisir` |
| lun. 15 févr. | Cours de boxe entre amies à Genève | cours de boxe entre amies | nouveau | `/services/coaching-duo-trio` |
| mer. 17 févr. | Quels muscles la boxe fait travailler | boxe muscles sollicités | nouveau | `/cours-de-boxe-geneve` |
| ven. 19 févr. | Sport offert par l'employeur : quel traitement fiscal en Suisse | sport en entreprise avantage fiscal | nouveau | `/services/corporate` |
| lun. 22 févr. | Quel sport pour se défouler et évacuer la colère | quel sport pour se défouler | nouveau | `/services/round-by-round` |
| mer. 24 févr. | Cardio-boxe ou boxe technique | boxe cardio | brouillon `cardio-boxe-ou-boxe-technique` | `/services/round-by-round` |
| ven. 26 févr. | Boxe ou course à pied | boxe ou course à pied | nouveau | `/cours-de-boxe-geneve` |
| lun. 1er mars | Tenue de boxe pour femme (avec les protections) | tenue boxe femme | nouveau | `/services/boxe-femme` |
| mer. 3 mars | Combien de temps pour apprendre la boxe | combien de temps pour apprendre la boxe | nouveau | `/cours-de-boxe-geneve` |
| ven. 5 mars | Salle de sport ou abonnement fitness payé par l'employeur | salle de sport entreprise | nouveau | `/services/corporate` |
| lun. 8 mars | Comment se passe une séance de boxe pour femme | séance de boxe femme | brouillon `seance-boxe-femme-specificites` | `/services/boxe-femme` |
| mer. 10 mars | Peut-on apprendre la boxe seul ? (angle : limites, coaching) | apprendre la boxe seul | nouveau | `/services/coaching-solo` |
| ven. 12 mars | Boxe, coordination et concentration | boxe concentration | nouveau | `/cours-de-boxe-geneve` |
| lun. 15 mars | Boxe ou Pilates pour se tonifier | boxe ou pilates | brouillon `boxe-ou-pilates-se-tonifier` | `/services/boxe-femme` |
| mer. 17 mars | La boxe anglaise : principe, règles, ce qui la distingue | qu'est-ce que la boxe anglaise | nouveau | `/cours-de-boxe-geneve` |
| ven. 19 mars | Activité sportive d'entreprise : qui est assuré en cas d'accident ? | assurance accident activité sportive entreprise | nouveau | `/services/corporate` |
| lun. 22 mars | Sport à la ménopause : os, équilibre, impacts | sport ménopause | brouillon `boxe-menopause-os-equilibre` | `/services/boxe-femme` |
| mer. 24 mars | Boxe ou CrossFit et Hyrox | boxe ou crossfit | brouillon `boxe-ou-crossfit-hyrox` | `/cours-de-boxe-geneve` |
| ven. 26 mars | Un programme sport en entreprise sur 3 mois | programme bien-être entreprise | nouveau | `/services/corporate` |
| lun. 29 mars | Reprendre le sport après une grossesse (grossesse comprise) | sport post partum | brief `reprendre-boxe-apres-grossesse` | `/services/boxe-femme` |
| mer. 31 mars | Un sac de frappe à la maison : utile pour débuter ? | sac de frappe | nouveau | `/services/coaching-solo` |
| ven. 2 avr. | Mesurer l'effet d'un programme sport en entreprise | sport en entreprise chiffres | nouveau | `/services/corporate` |

Angle à tenir au brief (voisins proches) : apprendre seul / shadow boxing ; combien de temps / `combien-seances-boxe-par-semaine-debutant` ; boxe anglaise / `quelle-boxe-choisir-femme-geneve` ; mesurer l'effet / programme 3 mois ; couple / entre amies / offrir.

### Avril à juin (à revoir au bilan d'avril)

| Semaine | Contenu | Condition |
|---|---|---|
| S15 (12 avr.) | Bilan Search Console à 3 mois des fusions ; rafraîchir les pages qui ont le plus bougé | aucune |
| dès parution | Rafraîchir « Stress au travail en Suisse : les chiffres clés » avec les résultats 2026 du Job Stress Index (nouvelle série, annoncée au premier trimestre 2027) | parution sur friendlyworkspace.ch |
| avril | Pause active au bureau, co-écrit avec le physio | accord du physio |
| S18 (3 mai) | Article cadeau : section fête des mères (dimanche 9 mai) | aucune |
| juin | Préparer un camp de Muay Thai en Thaïlande depuis Genève | domaine Wildcat connu |
| S24 (14 juin) | Créneau données : requête apparue dans Search Console sans page dédiée | aucune |
| S25 (21 juin) | Bilan semestriel, mise à jour de ce plan pour juillet–décembre | aucune |
| juin | `ce-que-nous-refusons-studio-boxe` (manifeste) | entretien de 15 min avec Nicolas |

Hors fenêtre : Escalade 2027 (début novembre), section décembre du team building (octobre). Abandonnés ou bloqués : `choisir-boxe-anglaise-thai-kickboxing`, `cours-sport-rembourses-assurance-complementaire`, `team-building-fin-annee-geneve-boxe`, `boxe-parent-enfant-seance` (assurance des mineurs), `coaching-boxe-domicile-ou-studio` (faits domicile non tranchés).

## 6. Format des sections : la méthode CRISP

Source : la méthode a été donnée par Jon (lawrencehitches.com). La page qui la définit n'a pas été retrouvée sur ce site le 16 déc. 2026 ; la page « What gets cited in AI search » du même site confirme le principe central : chaque section s'ouvre sur une affirmation claire. Les définitions ci-dessous sont donc celles de Jon.

**Règle** : chaque H2 est une question, posée avec les mots du lecteur (reprendre une requête Search Console ou une question du bloc « Autres questions » de Google). La section répond dans cet ordre :

| Lettre | Rôle | Règle d'écriture |
|---|---|---|
| **C**laim | La réponse | Première phrase, 25 mots au plus, lisible seule. Oui, non, un chiffre ou une recommandation. |
| **R**eason | Pourquoi | 1 à 3 phrases : le mécanisme, sans jargon. |
| **I**nstance | Un exemple vécu au studio | Seulement un fait confirmé (pages du site, `docs/business/profile.md`, réponses de Nicolas). Aucune anecdote, citation ou élève inventés. Sans fait confirmé, la lettre I saute. |
| **S**tat | Un chiffre sourcé | Source citée en lien, avec son année. Statut de preuve pour la santé : consensus, débattu ou mythe. Sans chiffre fiable, pas de chiffre. |
| **P**ass on | Le passage | Dernière phrase : elle annonce la question du H2 suivant. |

Longueur : 120 à 250 mots par section. Le résumé (`Tldr`), la FAQ, le bloc « Notre avis » et les sources restent comme dans les articles actuels.

**Exemple avec des faits vérifiés** (H2 de l'article perte de poids) :

> **Est-ce que la boxe fait maigrir ?**
> *(C)* Oui, la boxe peut aider à perdre du poids, parce qu'elle dépense beaucoup d'énergie en peu de temps. *(R)* Les rounds alternent effort intense et récupération, et ils sollicitent les bras, le tronc et les jambes en même temps. *(I)* Au studio, un cours Round by Round dure 50 minutes, avec 8 personnes au plus et un coach qui ajuste l'intensité. *(S)* Selon Harvard Health Publishing, 30 minutes de boxe brûlent environ 324 calories (chiffre déjà vérifié dans l'article). *(P)* Reste une question plus importante : au bout de combien de temps voit-on une différence ?

Contrôle avant publication : lire seulement la première phrase de chaque H2 ; à elles seules, elles doivent répondre à l'article.

## 7. Liens et partenaires

### Meeeters (réseau suisse de liens organiques)

- **Créneau** : un article par mois, le premier jeudi, en plus de l'article du mardi. La rédaction Meeeters rouvre le 17 déc. : l'article de janvier peut s'écrire avant les fêtes.
- **Règles** : un seul lien vers Bis Repetita par article, vers une page pilier ou un article de cluster ; ancre descriptive et différente à chaque fois, jamais la même ancre exacte deux fois de suite ; sujet utile pour le site hôte, pas une publicité.

| Date | Sujet proposé | Page cible | Exemple d'ancre |
|---|---|---|---|
| jeu. 7 janv. | Reprendre le sport en janvier sans abandonner en février | `/cours-de-boxe-geneve` | « des cours de boxe pour débutants à Genève » |
| jeu. 4 févr. | Offrir une expérience sportive plutôt qu'un objet | `/offrir-un-cours` | « offrir un cours de boxe » |
| jeu. 4 mars | Femmes et sports de combat : ce qui freine, ce qui aide | `/services/boxe-femme` | « un cours de boxe femme sans contact imposé » |
| jeu. 1er avr. | Stress au travail en Suisse : ce que disent les chiffres | article chiffres (22 janv.) | « les chiffres du stress au travail en Suisse » |
| jeu. 6 mai | Fête des mères : idées de cadeaux qui se vivent | `/offrir-un-cours` | « un bon pour une séance de boxe » |
| jeu. 3 juin | Une activité d'équipe avant l'été, sans compétition entre collègues | `/services/corporate` | « une séance de boxe pour votre équipe » |

### Sites partenaires du réseau de Jon

Domaines encore inconnus : `{{WILDCAT_DOMAIN}}` (Muay Thai en Thaïlande) et `{{PHYSIO_DOMAIN}}` (physiothérapie). Règles : un lien seulement s'il sert le lecteur ; un lien par article dans chaque sens au plus ; pas de lien en pied de page ni d'échange systématique (Google pénalise les échanges de liens excessifs) ; le partenariat est dit dans le texte quand il existe ; aucune promesse médicale.

**Wildcat (Muay Thai en Thaïlande)**

| Sens | Sujet | Lien |
|---|---|---|
| Bis Repetita → Wildcat | Préparer un camp de Muay Thai en Thaïlande depuis Genève : 8 semaines de boxe anglaise pour arriver avec une garde, des poings propres et le souffle des rounds (juin). Dire clairement que le studio enseigne la boxe anglaise, pas le Muay Thai. | `{{WILDCAT_DOMAIN}}` (page camp ou séjour) |
| Wildcat → Bis Repetita | Rentrer d'un camp : continuer à s'entraîner en Suisse romande sans perdre ses acquis | `/cours-de-boxe-geneve` ou `/services/round-by-round` |
| Wildcat → Bis Repetita | Partir en camp de Muay Thai quand on est une femme : préparer son séjour | `/blog/quelle-boxe-choisir-femme-geneve` |

Volumes Suisse : « muay thai phuket » 170, « muay thai thaïlande » 10, « camp muay thai thaïlande » 10.

**Physio**

| Sens | Sujet | Lien |
|---|---|---|
| Bis Repetita → physio | Pause active au bureau, co-écrite (avril) | `{{PHYSIO_DOMAIN}}` (page du cabinet ou article) |
| Bis Repetita → physio | Relecture santé nommée (avec son accord) des articles ménopause (22 mars) et post-partum (29 mars), après publication, lien dans l'encadré « relu par » | `{{PHYSIO_DOMAIN}}` |
| Bis Repetita → physio | H2 « Les blessures les plus fréquentes en boxe » dans `la-boxe-est-elle-dangereuse` (« blessure boxe » : 48 impressions, position 31) ; plus tard, « douleur au poignet en boxe : bandes, gants, quand consulter » | `{{PHYSIO_DOMAIN}}` |
| Physio → Bis Repetita | Reprendre un sport après une blessure : pourquoi une boxe technique et sans contact peut convenir | `/blog/la-boxe-est-elle-dangereuse-blessures-loisir` |
| Physio → Bis Repetita | Plancher pelvien et sports à impact après un accouchement | article post-partum (29 mars), une fois publié |

Volumes Suisse : « physio sport » 480, « physiothérapeute genève » 210, « physio genève » 90.

## 8. Questions ouvertes (Jon et Nicolas)

- Séance collective femme privatisable : prix, nombre de personnes, créneaux (pour S9).
- Relecteurs : santé (séance femme, Pilates, ménopause), physio (post-partum), juridique ou assureur (19 mars), tous après publication.
- Domaines exacts de Wildcat et du site physio, et accord des deux pour les articles croisés.
- Format attendu par Meeeters (longueur, liens autorisés, validation).
- Cohérence « studio depuis février 2024 » et « 5 ans à la tête du studio » dans les articles et les pages.
- `docs/tarifs-reference.md` à aligner (Small Group, pack Round by Round CHF 300) avant de servir de source.
- Handoff à corriger : la refonte est déjà en production.
