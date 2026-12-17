# Plugin `seo`

Skills pour optimiser la visibilité web d'un site client (SEO, GEO/AIO, SXO, local).

| Commande | Rôle |
|---|---|
| `/seo-audit <url>` | Audit complet + rapport priorisé (point d'entrée) |
| `/seo-technique` | Indexation, balises, données structurées, vitesse |
| `/seo-contenu` | Mots-clés, intention, maillage, plan éditorial |
| `/geo-ia` | GEO + AIO (AI Optimization) + AEO (Answer Engine Optimization) : être cité et recommandé par ChatGPT, Perplexity, Gemini, AI Overviews |
| `/seo-local` | Fiche Google, NAP, pages villes, avis |
| `/sxo` | Intention, parcours, conversion |
| `/seo-fix` | Applique les correctifs sur le code, sur une branche |

## Flux de travail
1. `/seo-audit https://client.com` : rapport « changer / ajouter / enlever », terminé par un tableau de bord avec une note globale sur 100 et une note par catégorie.
2. Tu réponds simplement « fais-le » (ou « fais juste les critiques »). Pas besoin de taper `/seo-fix`.
3. Il te demande seulement l'accès manquant (où est le code) et confirme avant toute mise en production.

## Installation
Copier le dossier dans un dépôt GitHub (ou le zipper) puis l'ajouter comme plugin dans Claude / Claude Code.
