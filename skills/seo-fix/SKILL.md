---
name: seo-fix
description: Appliquer les correctifs SEO/GEO d'un rapport seo-audit sur le code du site (dépôt, Hostinger, Framer, WordPress). Utiliser dès que l'utilisateur dit « fais-le », « applique », « vas-y » ou « corrige » après un audit, ou tape /seo-fix.
---

# /seo-fix

Se déclenche après `/seo-audit`, que l'utilisateur tape la commande ou dise simplement « fais-le ». Le oui de l'utilisateur à l'audit vaut validation de la liste (ou de la partie qu'il a limitée) : ne pas redemander la liste, seulement l'accès manquant et la confirmation avant mise en production.

## Étapes

1. **Identifier la plateforme et l'accès.** Demander si inconnu : dépôt local ou GitHub, hébergement Hostinger, Framer, WordPress, autre. Sans accès au code : s'arrêter et fournir les correctifs sous forme de fichiers/extraits prêts à coller.
2. **Sélectionner** les points marqués « automatisable » du rapport, par ordre de priorité. **Avant d'écrire quoi que ce soit, afficher un tableau « fichier, changement, point de contrôle » et attendre un oui sur ce tableau** (un « ok » lâché en lisant le résumé ne suffit pas). Si l'utilisateur a limité la portée (« seulement les critiques »), le tableau ne contient que cela.
3. **Travailler sur une branche** (si un dépôt git existe ; sinon voir « Dossier statique sans dépôt ») (`seo/optimisation-AAAA-MM-JJ`), jamais directement sur la production. Un commit par type de changement.
4. **Appliquer** selon la plateforme :
   - **Code statique / framework (HTML, Astro, Next, Vite)** : balises title/meta/OG, JSON-LD, `robots.txt`, `sitemap.xml`, `llms.txt`, canoniques, alt, `lang`, liens internes, redirections, images optimisées.
   - **Hostinger** : changements dans le dépôt puis déploiement via le skill `hostinger:deploy-to-hosting` ; redirections et en-têtes via `.htaccess` ; SSL/HTTPS via `hostinger:connect-domain`.
   - **Framer** : via le connecteur Framer (métadonnées de page, textes, alt).
   - **Dossier statique sans dépôt (Cloudflare Pages, Netlify, Vercel par glisser-déposer)** :
     1. Copier le dossier en `<nom>-seo-AAAA-MM-JJ` et ne travailler que sur la copie.
     2. Redirections et en-têtes : `_redirects` et `_headers` à la racine (pas `.htaccess`).
     3. Montrer le diff fichier par fichier, puis laisser le client déployer lui-même.
     4. Après le déploiement, revérifier en ligne : statuts, balises, sitemap, redirections.
   - **Si un skill d'hébergeur n'est pas installé** (`hostinger:*`) : ne pas l'appeler. Fournir les fichiers modifiés et la marche à suivre manuelle.
   - **WordPress** : réglages via le skill `hostinger:maintain-wordpress` pour les mises à jour ; modifications de contenu seulement si accès fourni.
5. **Vérifier** : relire le diff, valider le JSON-LD, tester localement, puis contrôler l'URL en ligne après déploiement (statuts HTTP, balises, sitemap).
6. **Rendre compte** : liste de ce qui a changé, ce qui reste manuel (fiche Google, avis, citations, contenu à rédiger), et quoi re-mesurer dans 4 à 8 semaines.

## Règles

- Refuser le texte caché « pour l'IA » (c'est du cloaking) ; proposer à la place le JSON-LD et `llms.txt`.
- Ne pas mettre `loading="lazy"` sur une image du premier écran ni sur une image masquée par une animation de dévoilement (elle ne se chargerait jamais).
- Ne pas rediriger toutes les 404 vers l'accueil (Google y voit de fausses 404) : une redirection 301 par ancienne URL.
- Cacher la copie technique de l'hébergeur (`*.pages.dev`, `*.netlify.app`) des moteurs.

- Demander confirmation avant tout déploiement en production, suppression de page ou redirection de masse.
- Ne pas réécrire le contenu éditorial du client sans accord ; proposer en suggestion.
- Ne jamais ajouter de données structurées qui contredisent le contenu visible.
- Garder les changements réversibles (commits propres).
