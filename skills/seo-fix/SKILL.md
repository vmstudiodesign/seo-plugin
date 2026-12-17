---
name: seo-fix
description: Appliquer les correctifs SEO/GEO d'un rapport seo-audit sur le code du site (dépôt, Hostinger, Framer, WordPress). Utiliser dès que l'utilisateur dit « fais-le », « applique », « vas-y » ou « corrige » après un audit, ou tape /seo-fix.
---

# /seo-fix

Se déclenche après `/seo-audit`, que l'utilisateur tape la commande ou dise simplement « fais-le ». Le oui de l'utilisateur à l'audit vaut validation de la liste (ou de la partie qu'il a limitée) : ne pas redemander la liste, seulement l'accès manquant et la confirmation avant mise en production.

## Étapes

1. **Identifier la plateforme et l'accès.** Demander si inconnu : dépôt local ou GitHub, hébergement Hostinger, Framer, WordPress, autre. Sans accès au code : s'arrêter et fournir les correctifs sous forme de fichiers/extraits prêts à coller.
2. **Sélectionner** les points marqués « automatisable » du rapport, par ordre de priorité. Rappeler la liste en une ligne ; si l'utilisateur vient de dire oui à l'audit, continuer sans autre confirmation.
3. **Travailler sur une branche** (`seo/optimisation-AAAA-MM-JJ`), jamais directement sur la production. Un commit par type de changement.
4. **Appliquer** selon la plateforme :
   - **Code statique / framework (HTML, Astro, Next, Vite)** : balises title/meta/OG, JSON-LD, `robots.txt`, `sitemap.xml`, `llms.txt`, canoniques, alt, `lang`, liens internes, redirections, images optimisées.
   - **Hostinger** : changements dans le dépôt puis déploiement via le skill `hostinger:deploy-to-hosting` ; redirections et en-têtes via `.htaccess` ; SSL/HTTPS via `hostinger:connect-domain`.
   - **Framer** : via le connecteur Framer (métadonnées de page, textes, alt).
   - **WordPress** : réglages via le skill `hostinger:maintain-wordpress` pour les mises à jour ; modifications de contenu seulement si accès fourni.
5. **Vérifier** : relire le diff, valider le JSON-LD, tester localement, puis contrôler l'URL en ligne après déploiement (statuts HTTP, balises, sitemap).
6. **Rendre compte** : liste de ce qui a changé, ce qui reste manuel (fiche Google, avis, citations, contenu à rédiger), et quoi re-mesurer dans 4 à 8 semaines.

## Règles

- Demander confirmation avant tout déploiement en production, suppression de page ou redirection de masse.
- Ne pas réécrire le contenu éditorial du client sans accord ; proposer en suggestion.
- Ne jamais ajouter de données structurées qui contredisent le contenu visible.
- Garder les changements réversibles (commits propres).
