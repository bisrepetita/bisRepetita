# Décisions

## 2026-10-16 — Refonte de test sur Astro, branche `refonte-2026`
On garde Astro 5 + Tailwind v4 + GSAP : l'archi SEO (routes, Seo.astro, Schema JSON-LD, sitemap, collection blog, redirects) y vit et doit rester identique. Seule la couche visuelle est refaite. Choix de Jon. Vérif : diff title/H1/canonical de `dist/` avant/après.

## 2026-10-16 — « Offrir un cours » sur une nouvelle URL
`/offrir-un-cours` est créée (prix et format en attente). `/cours-gratuit` reste en ligne avec ses title/H1, restylée, retirée des CTA principaux. Les CTA « Réserver » pointent vers le planning. Parent-enfant et abonnement : absents tant que non décidés.

## 2026-10-16 — Typo : Inter Display, options sur `/styleguide-test`
Inter (Display pour les titres), tracking serré, petits corps. Les variantes (autres titrages) sont présentées sur `/styleguide-test` (noindex) pour arbitrage de Jon.

## 2026-10-16 — Navbar : panneau « Cours »
Méga-menu blanc deux colonnes : Cours privé (Solo, Duo/Trio, Small Group, Domicile) · Cours collectif (Round by Round) ; ligne secondaire Corporate · Boxe femme · Offrir un cours ; photo N&B au survol.

## 2026-10-16 — Preview Vercel
La branche `refonte-2026` est poussée (jamais `main`) ; le site est déployé par Vercel, la PR brouillon #1 donne la preview.

## 2026-10-16 — Polices hors système tolérées sur `/styleguide-test`
Bodoni Moda (option C) est exclue du détecteur impeccable (`.impeccable/config.json`) car c'est une page de comparaison noindex, pas une police du site. Si Jon retient C : l'inscrire dans `DESIGN.md` et retirer l'exception.

## 2026-10-17 — Refresh des 22 articles : plus d'essai gratuit, faits alignés
Corps et meta descriptions ne promettent plus d'essai gratuit (14 meta réécrites, title/slug/H1 intacts ; 3 doubles H1 retirés). Faits alignés sur `PRODUCT.md` : Round by Round 1 coach, 50 min, 8 max ; Small Group 4 à 8 ; « un ring » ; Lionel/Jeremy/Eliza nommés par leur rôle seulement. Chaque comparatif porte un bloc `> **Notre avis :**`. Rejeté : réécrire les meta « figées » sans motif. Trace par article : `content/_history/{slug}.json` (dont `needs_validation`). Rouvrir si Nicolas refuse un avis ou un fait.

## 2026-10-17 — `updatedDate` dans la collection blog
Champ optionnel, affiché « Mis à jour le » et exposé en `dateModified` (JSON-LD). Requis par le refresh SEO.

## 2026-10-17 — Cycle : 4 phases comme repère, ressenti d'abord
L'article cycle et la page femmes présentent les phases comme un repère ; le ressenti du jour décide. Raison : la recherche (McNulty 2020, UEFA 2025) ne soutient pas une programmation par phase pour toutes. Rejeté : « cycle syncing » prescriptif.

## 2026-10-17 — `docs/seo/context.md` seul contexte SEO
Ancien doublon seo-context.md (racine de docs/) supprimé ; CTA « essai gratuit », palmarès de Lionel et « ring complet » retirés du contexte lu par les skills.

## 2026-10-17 — Fin de l'essai gratuit sur le site
- Choix : « Essai gratuit / séance offerte » retiré des meta de 8 pages (accueil, tarifs, services) et de la séance découverte corporate (« Sur devis ») ; `/cours-gratuit` supprimée, redirection 301 vers `/offrir-un-cours` dans `vercel.json` (premier fichier de redirections actif sur Vercel).
- Écarté : garder `/cours-gratuit` en page de réservation payante (URL et contenu trompeurs).
- Pourquoi : décision d'octobre (« Offrir un cours » remplace l'essai) ; les meta promettaient une offre inexistante.
- À rouvrir : si un essai revient, ou si la plateforme de réservation continue d'offrir la première séance à la première connexion.

## 2026-10-17 — Maillage : un seul document pour les liens entrants
- Choix : les liens sortants restent dans chaque brief ; `docs/seo/maillage.md` porte les liens retour datés (posés le jour de publication de la cible) et les trous de l'existant.
- Écarté : une matrice complète sortants + entrants (doublon des briefs).
- À rouvrir : si les briefs cessent de porter leur section maillage.

## 2026-10-17 — Questions à Nicolas sur une page claude.ai avec base de données
- Choix : un artefact privé, réponses enregistrées dans sa base (lisibles par Claude), copie de secours par presse-papiers.
- Écarté : document commenté (réponses dispersées), formulaire sur le site (hors périmètre).
- À rouvrir : si Nicolas ne peut pas écrire (hors organisation).

## 2026-10-17 — Pas de nouvel article corporate
- Choix : « Team building de fin d'année » abandonné comme article ; une section décembre s'ajoute à `team-building-boxe-geneve-cohesion-equipe`.
- Pourquoi : rapport GSC (17 clics pour 7 articles corporate, deux pages non indexées ou sans clic).
- À rouvrir : après regroupement du cluster, si une requête saisonnière apparaît dans GSC.

## 2026-10-17 — Titres réécrits d'après GSC
- Choix : title (= H1) et meta réécrits pour perte de poids, confiance, dangers, fréquence, premier cours ; meta football retirée (études sur la compétition).
- Écarté : changer les slugs (perte d'historique).
- À rouvrir : mesure dans GSC 4 à 6 semaines après la mise en prod.

## 2026-10-17 — Redirections dans `vercel.json`
- Choix : `/about`, `/nicolas-de-boccard`, `/blog/cours-de-boxe-geneve-guide-debutant` portées depuis `netlify.toml`, `trailingSlash: false`. Sur la refonte seulement, pas de report sur `main` pour l'instant (choix de Jon).
- À rouvrir : au merge de la refonte, ou si la 404 du guide coûte trop avant.

## 2026-10-19 — Round by Round sans prérequis, essai gratuit seulement en Round by Round
- Choix (Nicolas) : un débutant peut commencer directement en Round by Round ; la première séance y est offerte ; la première séance privée se paie.
- Conséquence : les textes qui présentaient le privé comme passage obligé sont réécrits ; 4 avis validés qui le conseillent encore sont soumis à Nicolas (`rv_prive_dabord`).
- À rouvrir : si la réponse de Nicolas demande d'aligner ces 4 avis.

## 2026-10-19 — Contact seulement en séance privée
- Choix (Nicolas) : sparring et contact léger uniquement en privé, proposés par le coach ; jamais en Round by Round ni Small Group.
- À rouvrir : réponse sur l'option « Boxe avec contact » des entreprises (`p_corpo_contact`).

## 2026-10-19 — Tarif entreprise publié
- Choix : fourchette CHF 220–600 la séance affichée, au lieu de « sur devis » ; découverte gratuite pour 6 personnes ; paiement avant la séance.
- Écarté : facturation à 30 jours, rapport trimestriel, demi-journée avec conférence (non confirmés).

## 2026-10-19 — En-têtes de sécurité dans `vercel.json`, `netlify.toml` supprimé
- Choix : en-têtes portés tels quels, sauf HSTS sans `includeSubDomains` (sous-domaines non vérifiés) ; `/cours-gratuit` → `/services/round-by-round`.
- À rouvrir : ajouter `includeSubDomains` une fois tous les sous-domaines vérifiés en HTTPS.

## 2026-10-19 — seo-lint réglable par projet
- Choix : `project.yaml` `content.lint` (composant TLDR, intitulés FAQ / conclusion / sources, motif du CTA final) ; le linter partagé garde ses défauts.
- Écarté : renommer les intitulés des articles (« Sources et références » est la bonne typographie).

## 2026-12-16 — Small Group « sur demande », pack Round by Round CHF 300
- Choix (Nicolas, 1er déc.) : le prix Small Group dépend du nombre de personnes ; sans grille reçue, aucun montant affiché et le pack CHF 1'800 retiré. Round by Round : pack 10 séances CHF 300, plus de mention « abonnements ».
- À rouvrir : dès que Nicolas envoie la grille Small Group.

## 2026-12-16 — Boxe anglaise seulement, sans la présenter comme meilleur départ
- Choix (Nicolas) : le studio n'enseigne que la boxe anglaise, mais aucune raison de commencer par elle plutôt que le thaï ou le kick ; l'article « quelle boxe choisir » est réécrit dans ce sens.

## 2026-12-16 — Refonte mise en production
- Choix (Jon : « fais tout en autonome », étapes 1 à 4) : PR n°1 fusionnée dans `main` après build, lint, liens internes et captures.
- Ajouts avant prod : page `/politique-de-confidentialite` (faits du code), règle ESLint `no-irregular-whitespace` coupée (insécables voulues), aperçu au survol masqué sur mobile.

## 2026-12-16 — Rythme du blog : 3 articles neufs par semaine, santé relue après publication
- Choix (Jon) : publier trois fois par semaine dès janvier sans attendre la fin des réparations, avec tous les articles produits d'avance ; aucun article n'attend un relecteur, les articles santé sont relus après publication. Remplace le « 1 article par semaine, le mardi » et la règle « santé seulement avec relecteur » du plan 2027.
- Écarté : 1 par semaine (plan 2027) et 2 neufs par semaine (recherche du 16 déc.) ; janvier réservé aux réparations.
- Ce qui prouverait que c'est faux : au bilan d'avril, une part des articles neufs absente de Google comparable à l'audit (6 sur 22), ou des requêtes qui se concurrencent entre articles.
- Détail : le ticket du même nom dans la carte acquisition 2027 ; calendrier : `docs/seo/plan-editorial-2027.md` § 5.

## 2026-12-16 — Images du blog : N&B éditorial sans texte
- Choix (Jon) : fin du procédé photo + titre en surimpression ; images générées sans aucun texte, en noir et blanc, cohérentes avec `DESIGN.md`. Gemini retenu (OpenAI : clé expirée). Schémas et infographies hors IA.
- Écarté : presets sombres `service-portrait`, `category-hero`, `scene-wide`, `blog-cover-text`, retirés de `visual/presets.yaml`.

## 2026-12-16 — Meeeters branché
- Choix (Jon) : connecteur MCP `meeeters` pour bisrepetita.ch (backlinks organiques suisses), un article par mois quand un lien est à poser. Jamais de publication sans oui explicite de Jon.

## 2026-12-15 — Séance offerte retirée du site, gratuité réservée aux ambassadeurs
- Choix (Nicolas et Jon, réunion du 15 déc.) : plus de première séance offerte en Round by Round, sur le site comme dans les articles. Une séance gratuite ne s'accorde plus qu'aux ambassadeurs (contrat et lien d'affiliation) ou en privé, au cas par cas, par Nicolas.
- Pourquoi : l'offre attirait des personnes venues pour la gratuité, pas des clients.
- Hors de ce choix (Jon, 16 déc.) : la séance découverte corporate offerte (6 personnes) reste, c'est une offre B2B.

