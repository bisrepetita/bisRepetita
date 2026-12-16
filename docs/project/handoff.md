# Reprise : Bis Repetita (site)
Mise à jour : 2026-12-16

## Où on en est
- Refonte en production ; on travaille sur `refonte-2026` et on pousse en avance rapide sur `main` pour chaque mise en ligne.
- Le projet a son contrat de harnais : `harness.toml` (taille M, profil `site` noté mais pas appliqué, pour garder carousel, native-repurposing et offer-design), `AGENTS.md`, `docs/project/architecture.md`, `tools/doc-check.py`, hook de push et CI `docs`.
- **Chantier : plan d'acquisition janvier à mars 2027**, carte `docs/plans/acquisition-2027/map.md`, 4 tickets résolus sur 13. Résolu aujourd'hui : « Rythme et calendrier du blog » (3 articles neufs par semaine dès le 4 janvier, calendrier dans `docs/seo/plan-editorial-2027.md` § 5).
- **Blog** : les 39 articles du calendrier (4 janvier au 2 avril) sont produits et à `needs_owner_review` dans `content/_drafts/blog/` (liste machine : `_lot-2027-q1.json`). Maillage prévu : `docs/seo/maillage.md` § 6 (68 liens différés, posés à la publication de leur cible). Rien n'est publié.

## Prochaine action
Préparer la proposition à Nicolas (calendrier éditorial, réels, carrousels, ambassadeurs…) : ticket « Proposition à Nicolas » de la carte. Il attend encore 6 tickets ouverts ; le premier à traiter est « Ligne éditoriale Instagram » (débloqué, il fixe compte, piliers et rythme des carrousels et réels), puis « Format du programme ambassadeur » et « Lien avec le site du club ». Si Jon veut la proposition avant, la monter avec ces sections en « à décider » et le dire.

## Vérifications (16 déc.)
- `python3 tools/doc-check.py --check` : 0 écart (aussi sans la transcription privée, comme en CI).
- CI GitHub `docs` sur `refonte-2026` : ok (run 49771609239).
- Lot d'articles : 39 journaux de production à `needs_owner_review` ; aucun article ne cite Zenamu, séance offerte ou essai gratuit ; `pubDate` de 2027-01-04 à 2027-04-02.
- Non fait sur les articles : `brief-critic`, `seo-lint` officiel, `fr-typography` (scripts maison du producteur), couvertures ; gatekeeper appliqué à la main sur la recherche du 16 déc. ; `npm run build` non lancé (articles hors `src/content/blog/`).
- Article stress au travail : chiffres repris de la page officielle Friendly Work Space (édition 2022, dernière parue ; résultats 2026 annoncés au premier trimestre 2027). Les fiches PDF 2025 de Promotion Santé Suisse n'ont pas été lues (site anti-robot).

## État non commité
Rien. Branche `refonte-2026` poussée (`origin/refonte-2026`), en avance sur `main`. Non versionné exprès : la transcription privée de la réunion du 15 déc. (fichier local dans le dossier des recherches, jamais poussé), source de la carte.

## Bloquants et actions du propriétaire
- Jon : relire titre, meta description et résumé de chaque article avant publication ; demander à Nicolas le Drive (vidéos brutes, photos), l'accès Instagram et Meta Business Suite, les chiffres de son test de publicités, et s'il veut que Jon gère le site du club.
- Jon a écarté le juriste (fiscalité, assurance accident) et valide pour l'instant les gestes techniques et repères de coach non sourcés.
- Lien de parrainage de l'application : il offre une séance gratuite au parrainé, contraire à la décision du 15 déc. ; à trancher (ticket « Format du programme ambassadeur »).
- CGV : « paiement exigible à la réservation » tient mal avec les espèces ; coordonnées des CGV (`.com` / 078) différentes du site (`.ch` / 076), à ne pas fusionner sans Nicolas.
- `PRODUCT.md` parle encore de réservation Zenamu (l'application de Nicolas l'a remplacé).
- Nicolas : grille Small Group ; assurance RC des mineurs (parent-enfant bloqué) ; séance collective femme privatisable (prix, conditions).
- Adresses des sites Wildcat et physio (articles d'avril à juin) ; clé OpenAI expirée.

## En production
https://bisrepetita.ch = `main` (`d52cc92`), vérifié par `curl` le 16 déc. Rien de cette session n'est en production.
