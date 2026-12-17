---
name: geo-ia
description: Optimisation pour les IA et moteurs de réponse (GEO, AIO = AI Optimization, AEO = Answer Engine Optimization) : ChatGPT, Perplexity, Gemini, Google AI Overviews, assistants vocaux. Utiliser pour rendre un site citable et recommandable par les IA.
---

# GEO / AIO / AEO : être cité par les IA

- **AEO (Answer Engine Optimization)** : être *la réponse* affichée : extraits optimisés, « autres questions posées », AI Overviews, assistants vocaux. Se joue sur des réponses courtes et directes, des questions réelles, `FAQPage`/`HowTo`, et le HTML propre.
- **AIO (AI Optimization)** : être *compris et recommandé* par les modèles d'IA : entités claires, cohérence de la marque sur le web, accès des robots, preuves et sources, présence hors site.
- **GEO (Generative Engine Optimization)** : être *cité* dans les réponses génératives (ChatGPT, Perplexity, Gemini). Combine les deux précédents.

Les vérifications ci-dessous couvrent les trois ; indiquer dans le rapport, pour chaque constat, s'il relève surtout d'AEO, d'AIO ou des deux.

Principe : les IA citent des sources claires, factuelles, bien structurées, et reconnaissent des entités (marques, lieux, personnes) de façon cohérente.

## Vérifications
1. **Accès des robots IA.** `robots.txt` ne suffit pas : un pare-feu ou un réglage d'hébergeur (Cloudflare Bot Fight Mode, blocage des robots IA) peut les arrêter en amont ; la preuve se lit dans les journaux de l'hébergeur. Vérifier aussi que l'adresse courriel n'est pas brouillée dans le HTML reçu (masquage Cloudflare). Dans `robots.txt` : : `GPTBot`, `OAI-SearchBot`, `ChatGPT-User`, `PerplexityBot`, `ClaudeBot`, `Google-Extended`, `Applebot-Extended`. Signaler les blocages, et laisser le client choisir (bloquer l'entraînement est possible sans bloquer la recherche IA).
2. **`/llms.txt`** : présent ? Sinon proposer un fichier en Markdown (nom, résumé en une phrase, liens vers pages clés avec description). Précision honnête : son impact réel n'est pas prouvé, effort faible, donc priorité « bonus ».
3. **Contenu extractible** : réponses directes en 40–60 mots sous des titres formulés comme des questions ; listes, tableaux, définitions ; chiffres et dates ; une idée par paragraphe ; texte dans le HTML (pas dans des images ni du JS tardif).
4. **FAQ** réelle par service, visible. Un balisage `FAQPage` cohérent reste permis, mais Google a retiré les résultats enrichis FAQ (et limité `HowTo`) : une FAQ sert les visiteurs et la citation par les IA, ne jamais la vendre au client comme un gain d'affichage dans Google.
5. **Crédits chez les clients** : une mention « Réalisation : [marque] » avec lien sur le site ou la vidéo d'un client est une source que les IA reprennent. Vérifier aussi Bing Webmaster Tools et IndexNow (ChatGPT s'appuie en partie sur l'index de Bing).
5b. **Entités et cohérence** : nom, adresse, téléphone, description identiques partout ; `Organization` avec `sameAs` (LinkedIn, Facebook, Google Business, Wikidata si existant) ; page À propos claire ; fondateurs/auteurs identifiés.
6. **Preuves et sources** : statistiques sourcées, citations, avis, études de cas, date de mise à jour visible.
7. **Présence hors site** : relever les annuaires qui sortent réellement sur les requêtes cibles et vérifier si le client y est (plutôt que lister des profils au hasard) ; Bing Places, Apple Business, Yelp. Noter les blocages de formulaire (ex. indicatif 367 refusé par Yelp) et proposer une solution.
8. **Test réel** : formuler 5 à 10 requêtes que le client voudrait gagner et les passer dans WebSearch ; noter si le site ou des concurrents sont cités et pourquoi.

## Spécifique AEO
- Extraire les vraies questions (suggestions de recherche, « autres questions posées ») et vérifier qu'une section du site y répond en une phrase directe puis un développement.
- Pour les requêtes vocales : phrases naturelles, réponses courtes, données locales à jour.
- Formats favorisés : définition, étapes numérotées, tableau comparatif, liste à puces.

## Spécifique AIO
- Mesurer la cohérence de la description de la marque (site, fiche Google, LinkedIn, annuaires) ; demander à 2–3 IA « Qui est [marque] ? » et noter les erreurs ou lacunes à corriger à la source.

Sortie : constats au format `seo-audit`, plus une liste de 5 à 10 requêtes à suivre dans le temps.
