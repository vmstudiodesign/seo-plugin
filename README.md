# Plugin `seo` (v0.2.0)

> Un 100 chez Lighthouse ne veut pas dire qu'on vous trouve. Ce plugin regarde ce que PageSpeed ne voit pas : une page pour quatre services, aucune FAQ, aucun témoignage, aucune présence là où les clients et les IA cherchent.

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

## Scripts (Python, bibliothèque standard)
- `python3 scripts/collecte.py <url>` : collecte mécanique en JSON. Facultatif : `PSI_API_KEY` pour PageSpeed (sans clé, la performance est « non mesuré »).
- `python3 scripts/note.py checklist.json resultats.json [local|national|media]` : note /100 calculée à partir de `checklist.json`.

## Améliorer le plugin
Le retour détaillé d'un testeur est dans `docs/retour-v0.1-studio9.md`, avec la feuille de route v0.3 et v0.4. Voir `CHANGELOG.md`.

## Licence
MIT.
