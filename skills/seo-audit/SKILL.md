---
name: seo-audit
description: Audit complet de visibilité web (SEO, GEO/AIO, SXO, local) à partir d'une URL publique. Utiliser quand on donne l'adresse d'un site et qu'on demande quoi changer, ajouter ou retirer pour qu'il soit plus facile à trouver.
---

# /seo-audit <url>

Point d'entrée du plugin. Tous les termes (SEO, GEO, AIO, AEO, SXO) sont traités dans un seul rapport : l'utilisateur n'a pas à choisir.

## Étapes

0. **Collecte mécanique d'abord.** Lancer `python3 scripts/collecte.py <url>` (clé facultative `PSI_API_KEY` pour PageSpeed ; sans clé, la performance est « non mesuré », jamais devinée). Lire le JSON : statuts et redirections du domaine, robots, sitemap, `llms.txt`, 404, et par page balises, H1, images, JSON-LD, vidéos. Si `petit_site` est vrai (moins de 5 pages indexables), ouvrir le rapport par la structure à créer (une page par service et par ville visée, études de cas), puis passer aux micro-correctifs : une page ne peut pas se classer sur plusieurs services.
1. **Collecte complémentaire (lecture seule, aucune modification).** À partir de l'URL publique, récupérer : la page d'accueil, `/robots.txt`, `/sitemap.xml`, `/llms.txt`, 3 à 5 pages clés (services, à propos, contact, une page de contenu) et leur code source HTML. Noter le type de site (statique, framework, WordPress, etc.) d'après le code.
2. **Passer les skills spécialisés** : `seo-technique`, `seo-contenu`, `geo-ia` (couvre GEO, AIO et AEO), `seo-local` (si l'entreprise sert une zone géographique), `sxo`. Chacun renvoie une liste de constats avec preuve (extrait de code ou URL).
3. **Rapport priorisé**, en français, dans ce format :
   - Résumé en 5 lignes : état général, 3 plus gros gains.
   - **Critique** (bloque l'indexation ou la compréhension), **Important**, **Bonus**.
   - Pour chaque point : constat, preuve, pourquoi ça compte, correctif concret, effort (faible/moyen/élevé), changement automatisable oui/non.
   - Section **À retirer** (pages doublons, balises contradictoires, scripts lourds inutiles, contenu mince).
   - Section **À ajouter** (pages, données structurées, FAQ, llms.txt).
4. **Tableau de bord final avec note /100** (toujours inclus, tout à la fin du rapport, avant la question).

   **La note est calculée par du code, jamais à la main.** La liste des points est fixée dans `checklist.json` (identifiants `TECH-01`, `GEO-02`…). Pour chaque point, produire `{"id","statut","preuve"}` avec statut `ok`, `echec` ou `non_mesure`, puis lancer `python3 scripts/note.py checklist.json resultats.json <profil>`. Un point critique compte double ; un point `non_mesure` est exclu et rend la note « provisoire ». Choisir le profil selon le site : `local` (adresse ou zone desservie), `national` (en ligne), `media` (contenu). Enregistrer les résultats dans `audits/<domaine>/<AAAA-MM-JJ>.json` pour comparer à l'audit précédent point par point.

   | Catégorie | Poids | Note /100 | Constats critiques | Constats importants |
   |---|---|---|---|---|
   | SEO technique | 25 | | | |
   | Contenu et on-page | 20 | | | |
   | GEO / AIO / AEO (IA) | 25 | | | |
   | SEO local | 10 | | | |
   | SXO (expérience, conversion) | 20 | | | |
   | **Note globale** | 100 | **/100** | | |

   - Note globale = moyenne pondérée des notes. Si une catégorie ne s'applique pas (ex. local pour une activité 100 % en ligne), la retirer et répartir son poids au prorata.
   - Interprétation : 0–49 faible, 50–69 moyen, 70–84 bon, 85–100 excellent.
   - Afficher « provisoire » à côté de la note si des mesures manquent (vitesse, Search Console).
   - Ajouter « Gain potentiel » : la note estimée si les points critiques et importants sont corrigés.
   - À chaque nouvel audit du même site, comparer avec la note précédente si elle est connue.

5. **Terminer le rapport par une seule question** : « Veux-tu que j'applique les changements ? Si oui, où est le site (dépôt, GitHub, Hostinger, Framer, WordPress) ? » Si l'utilisateur répond « oui », « fais-le », « vas-y », « applique », ou toute formule équivalente, **suivre directement la procédure du skill `seo-fix`** sans qu'il ait à taper de commande. Il peut aussi limiter : « fais juste les critiques ».

## Usage attendu (aussi simple que possible)

- L'utilisateur tape `/seo-audit` puis colle l'URL (ou dit « audit SEO de https://… ») : rien d'autre à fournir.
- Si la plateforme du site se déduit du code (Framer, WordPress, Hostinger…), ne pas la redemander ; ne demander que l'accès manquant.
- Après le rapport, une phrase comme « fais-le » suffit à lancer les correctifs.

## Test de visibilité (dire d'où viennent les résultats)

1. Commencer par la **requête de marque** (nom + ville). Si le site n'en sort pas, c'est un problème d'indexation ou d'entité, à traiter avant le reste.
2. Écrire dans le rapport **quel moteur et quel pays** ont donné les résultats. WebSearch n'est ni Google.ca ni localisé : ne jamais conclure à une absence de Google avec lui seul.
3. Pour la fiche Google, ouvrir **Google Maps** (nom + ville) : note, nombre d'avis, photos, catégorie.
4. Pour les IA, poser la question à l'assistant lui-même quand c'est possible (« Quel [métier] engager à [ville] ? », puis « Que sais-tu de [marque] ? »).
5. Demander **Search Console** dès le début : un export « Performance, Requêtes » sur 3 mois vaut plus que dix requêtes simulées.

## Règles

- Ne rien affirmer sans l'avoir vérifié dans le code ou la réponse HTTP. Marquer « non vérifié » sinon.
- Ne jamais inventer de chiffres de trafic ou de position. Sans accès à Search Console/Analytics, le dire et recommander de les connecter.
- Pas de promesse de classement. Parler de probabilité et d'effet attendu.
- Un score élevé chez Google (Lighthouse SEO 100) ne veut pas dire qu'on trouve le site : le dire au client.
- Proposer le rapport sous forme de document que l'utilisateur peut montrer à son client.
