# Reprise : Bis Repetita (site)
Mise à jour : 2026-12-16

## Où on en est
- Refonte en production ; on travaille sur `refonte-2026` et on pousse en fast-forward sur `main` pour chaque mise en ligne.
- **Chantier en cours : plan d'acquisition janvier à mars 2027** (blog, Instagram, Shorts YouTube, ambassadeurs, publicités, lien avec le site du club). Carte : `docs/plans/acquisition-2027/map.md`, 13 tickets, 3 résolus (sujets d'articles, formats sans face caméra, cadre de l'affiliation). Mots : `docs/project/glossary.md`.
- Constats des recherches : 3 articles neufs par semaine intenable (environ 29 sujets neufs au plus, femmes presque saturé, entreprise sans demande) ; suivi des ambassadeurs possible par le lien `/parrainage/<CODE>` de l'application de Nicolas ; mention commerciale obligatoire dès la séance offerte.
- Fait aujourd'hui : séance offerte retirée du site et des articles (décision du 15 déc.) ; CGV et confidentialité citent l'application de réservation de Nicolas (`app.bisrepetita.ch`) au lieu de Zenamu.
- Livrables SEO toujours à appliquer : `docs/seo/audit-articles-2026-12.md` (fusions, indexation) et `docs/seo/plan-editorial-2027.md` (semaine du 5 janv. : fusion massive → effet, liens des piliers). Le rythme du blog sera revu par le ticket « Rythme et calendrier du blog ».

## Prochaine action
Ticket « Rythme et calendrier du blog » (`docs/plans/acquisition-2027/tickets/04-rythme-calendrier-blog.md`), en conversation avec Jon (méthode `wayfinder`, « Work through the map »). Autres tickets prêts : format ambassadeur, accès aux médias, ligne Instagram, lien avec le site du club, résultats du test de publicités.

## Vérifications (16 déc.)
- `npm run build` : 139 pages, ok (après chaque changement de la session).
- `grep` sur `dist` : plus aucune « séance offerte / gratuite en Round by Round ».
- Prod (`curl`) : `/tarifs`, `/services/round-by-round`, `/studio`, `/blog/prix-cours-boxe-geneve-2026` sans mention de séance offerte ; FAQ tarifs « Il n'y a pas d'essai gratuit » ; `/cgv` et `/politique-de-confidentialite` sans « Zenamu ».
- Pas relancé cette session : lint, typecheck, liens internes (changements de texte seulement).
- Non vérifié : prestataire de paiement de l'application (aucun dans son code public) ; envoi réel du formulaire de contact.

## État non commité
Branche `refonte-2026` = `main` (`d52cc92`) avant ce handoff. Non versionné exprès : la transcription privée de la réunion du 15 déc. (fichier local dans le dossier des recherches, jamais poussé), source de la carte.

## Bloquants et actions du propriétaire
- Jon : demander à Nicolas le Drive (vidéos brutes, photos), l'accès Instagram et Meta Business Suite, les chiffres de son test de publicités ; lui demander s'il veut que Jon gère le site du club.
- Lien de parrainage de l'application : il offre une séance gratuite au parrainé, ce qui contredit la décision du 15 déc. ; à trancher avec Nicolas (ticket « Format du programme ambassadeur »).
- CGV : « paiement exigible à la réservation » tient mal avec les espèces ; CGV et confidentialité jamais relues par un juriste ; coordonnées des CGV (`.com` / 078) différentes du site (`.ch` / 076), à ne pas fusionner sans Nicolas.
- Nicolas : grille Small Group ; post-partum ; assurance RC des mineurs (parent-enfant bloqué) ; accords des coachs pour signer ; avis Pilates et cardio-boxe.
- Adresses des sites Wildcat et physio pour les articles croisés ; clé OpenAI expirée.

## En production
https://bisrepetita.ch = `main` (`d52cc92`), vérifié par `curl` le 16 déc.
