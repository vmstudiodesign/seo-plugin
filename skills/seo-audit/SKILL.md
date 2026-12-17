---
name: seo-audit
description: Audit complet de visibilité web (SEO, GEO/AIO, SXO, local) à partir d'une URL publique. Utiliser quand on donne l'adresse d'un site et qu'on demande quoi changer, ajouter ou retirer pour qu'il soit plus facile à trouver.
---

# /seo-audit <url>

Point d'entrée du plugin. Tous les termes (SEO, GEO, EIO, AIO, SXO) sont traités dans un seul rapport : l'utilisateur n'a pas à choisir.

## Étapes

1. **Collecte (lecture seule, aucune modification).** À partir de l'URL publique, récupérer : la page d'accueil, `/robots.txt`, `/sitemap.xml`, `/llms.txt`, 3 à 5 pages clés (services, à propos, contact, une page de contenu) et leur code source HTML. Noter le type de site (statique, framework, WordPress, etc.) d'après le code.
2. **Passer les skills spécialisés** : `seo-technique`, `seo-contenu`, `geo-ia` (couvre GEO, AIO et AEO), `seo-local` (si l'entreprise sert une zone géographique), `sxo`. Chacun renvoie une liste de constats avec preuve (extrait de code ou URL).
3. **Rapport priorisé**, en français, dans ce format :
   - Résumé en 5 lignes : état général, 3 plus gros gains.
   - **Critique** (bloque l'indexation ou la compréhension), **Important**, **Bonus**.
   - Pour chaque point : constat, preuve, pourquoi ça compte, correctif concret, effort (faible/moyen/élevé), changement automatisable oui/non.
   - Section **À retirer** (pages doublons, balises contradictoires, scripts lourds inutiles, contenu mince).
   - Section **À ajouter** (pages, données structurées, FAQ, llms.txt).
4. **Tableau de bord final avec note /100** (toujours inclus, tout à la fin du rapport, avant la question).

   Chaque catégorie reçoit une note de 0 à 100 = pourcentage de points de contrôle réussis (un point de contrôle critique manqué compte double ; un point non mesurable est exclu du calcul et signalé « non mesuré »).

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

## Règles

- Ne rien affirmer sans l'avoir vérifié dans le code ou la réponse HTTP. Marquer « non vérifié » sinon.
- Ne jamais inventer de chiffres de trafic ou de position. Sans accès à Search Console/Analytics, le dire et recommander de les connecter.
- Pas de promesse de classement. Parler de probabilité et d'effet attendu.
- Proposer le rapport sous forme de document que l'utilisateur peut montrer à son client.
