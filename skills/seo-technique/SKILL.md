---
name: seo-technique
description: Audit technique SEO d'un site : indexation, robots.txt, sitemap, canoniques, redirections, HTTPS, vitesse, mobile, données structurées, balises. Utiliser pour vérifier que le site peut être exploré et indexé.
---

# SEO technique

Vérifier, avec preuve, chaque point :

## Exploration et indexation
- `robots.txt` existe, ne bloque pas le site entier ni CSS/JS, référence le sitemap.
- `sitemap.xml` valide, uniquement des URL 200 canoniques, à jour.
- Balise `meta robots` / en-tête `X-Robots-Tag` : aucun `noindex` accidentel.
- Une seule version du domaine (http→https, www vs non-www) via redirection 301.
- Canoniques : auto-référencées, cohérentes avec le sitemap.
- Pas de chaînes de redirections ni de 404/soft 404 internes. Page 404 propre.
- Contenu rendu côté serveur ou statique : le texte important est dans le HTML initial, pas seulement injecté par JavaScript.

## Balises et structure
- `<title>` unique par page (≈50–60 car.), `meta description` unique (≈140–160 car.), `<html lang>` correct, `hreflang` si multilingue.
- Un seul `<h1>`, hiérarchie H2/H3 logique.
- Open Graph et Twitter cards, favicon.
- URLs courtes, lisibles, en minuscules, sans paramètres inutiles.

## Données structurées (JSON-LD)
- `Organization`/`LocalBusiness`, `WebSite`, `BreadcrumbList`, `Service`/`Product`, `FAQPage`, `Article` selon la page. Valider la syntaxe et la cohérence avec le contenu visible. Ne jamais baliser ce qui n'est pas affiché.

## Performance et mobile
- Core Web Vitals : LCP < 2,5 s, INP < 200 ms, CLS < 0,1 (utiliser PageSpeed Insights / CrUX si accessible, sinon indiquer « non mesuré »).
- Images : formats modernes (WebP/AVIF), `width`/`height`, `loading="lazy"` seulement sous la ligne de flottaison et jamais sur une image masquée par une animation, `alt` pertinent. Vidéos : pas de `preload="auto"` sur de gros fichiers (relever le poids total de la page), `poster` présent ; `VideoObject` avec `thumbnailUrl` si les vidéos sont hébergées sur le site.
- Polices, scripts tiers, CSS bloquant ; cache et compression (gzip/brotli) ; viewport mobile.

## Migration et hébergement
- Après changement de plateforme, anciennes URL redirigées une par une (pas toutes vers l'accueil).
- Copie technique de l'hébergeur cachée des moteurs.
- Indexation réelle : requête `site:` ou rapport « Pages » de Search Console ; après un changement de DNS, vérifier que la propriété « Domaine » (TXT) est toujours valide.

## Sécurité utile au SEO
- HTTPS valide, pas de contenu mixte, en-têtes de base.

Sortie : liste de constats au format défini dans `seo-audit`.
