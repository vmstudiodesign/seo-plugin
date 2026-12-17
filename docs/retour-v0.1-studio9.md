# Retour sur le plugin `seo` (v0.1.0)

Préparé par Claude à la demande de Maxence Praneuf, le 17 décembre 2026.
Base : lecture complète du dépôt `vmstudiodesign/seo-plugin` (commit `df38b8a`), un vrai passage de `/seo-audit` sur un site en production, et les notes de la conversation où ce site a été construit.

> **Astuce** : ce fichier est écrit pour être donné tel quel à Claude Code dans ton dépôt. Les blocs de code et de texte sont prêts à coller.

---

## 1. Le contexte

### Le site testé

- **Qui** : Maxence Praneuf, Studio 9 inc., production vidéo corporative à Lévis (Québec).
- **Le site** : https://studio9.video
- **Comment il a été fait** : construit au complet avec Claude en novembre 2026, dans une seule longue conversation, de la maquette au branchement du domaine. HTML, CSS et JavaScript écrits à la main, sans framework ni CMS. Une page d'accueil indexable, plus trois pages en `noindex` (conditions, confidentialité, merci).
- **Hébergement** : Cloudflare Pages, mis en ligne en glissant le dossier dans l'interface. Pas de dépôt git. Redirections et en-têtes dans `_redirects` et `_headers`. Formulaire via Web3Forms.

C'est un cas utile pour toi : c'est ton client cible (une petite entreprise locale dont le site a été fait avec une IA), sur une pile que le plugin ne prévoit pas encore. De plus en plus de sites vont être faits comme ça.

### Ce qui a été fait sur ce site, en bref

Le résumé sert à une chose : te montrer les étapes qu'un plugin SEO croise dans la vraie vie, et les pièges rencontrés en chemin. La section 6 en tire des points de contrôle.

1. **Départ de Readymag**, vers un one-pager codé à la main. Références : galerie.studio, mattcharland.co, weokok.co, ligthelm.work, alexnolet.com.
2. **Plusieurs versions** retravaillées après des tests réels (survol, mobile, sans JavaScript) plutôt qu'en capture d'écran. Les premières versions faisaient « site IA » (police Inter partout, titres en gras, formules creuses) et ont été refaites.
3. **Vidéo** : demo reel muet de 20 s en hero (1080p pour ordi, 720p pour mobile, image fixe pendant le chargement), extraits de 6 à 8 s au survol des projets, film complet en plein écran au clic, sans quitter le site.
4. **Intro de chargement** d'environ 2 s, seulement à la première visite, que l'on peut passer d'un clic ou d'une touche, désactivée si « réduire les animations » est actif.
5. **Hébergement** : essai sur Netlify, abandonné à cause du badge, puis Cloudflare Pages. Serveurs de noms passés de WHC à Cloudflare, après avoir recopié les 5 enregistrements courriel (MX, SPF, DKIM, DMARC, vérification Google).
6. **Référencement sur le site** : titre et description orientés service et ville, vraie favicon en fichiers, image de partage, JSON-LD `ProfessionalService` + `Person` + `WebSite`, `robots.txt`, `sitemap.xml`, `llms.txt` avec une section en anglais, vraie page 404, redirections des anciennes adresses Readymag (`/contact`, `/a-propos`, `/studio`), copie `*.pages.dev` cachée des moteurs.
7. **Réglages Cloudflare** : masquage des courriels désactivé (il brouillait l'adresse pour les robots), `www` redirigé vers le domaine nu, « Always Use HTTPS », TLS 1.2 minimum, Early Hints, Crawler Hints. Volontairement laissés de côté : Rocket Loader (casse les animations et le formulaire), Bot Fight Mode (peut bloquer des robots utiles), HSTS preload (difficile à annuler).
8. **Mesure** : Cloudflare Web Analytics (sans cookies), avec la politique de confidentialité mise à jour pour la Loi 25.
9. **Hors site** : fiche Google Business en zone desservie sans adresse, description réécrite, services choisis un par un, galerie refaite avec des images tirées des vidéos, premiers avis. Tentative de fiche Yelp bloquée parce que le formulaire refusait l'indicatif 367. Noms et bios alignés sur LinkedIn et Instagram.
10. **Test réel dans ChatGPT** : sur « quel vidéaste engager à Lévis », sept entreprises citées, toutes sous forme de fiches avec étoiles et carte. Sur « que sais-tu de Studio 9 », réponse correcte, tirée d'annuaires, de LinkedIn et d'un crédit sur la vidéo d'un client.

---

## 2. En bref

1. **La méthode est bonne.** La liste de contrôle couvre ce qui compte, les règles d'honnêteté sont rares et précieuses, et le rapport « changer, ajouter, enlever » se lit sans connaître le SEO.
2. **La prochaine marche, c'est la mesure.** Tout repose aujourd'hui sur le modèle qui lit du HTML. La note sur 100 varie selon ce que le modèle a pu voir et comment il compte.
3. **`seo-fix` doit gérer les sites statiques sans dépôt.** C'est le cas qui a bloqué ici.

Les trois premiers correctifs de la section 5 suffisent pour passer d'un très bon aide-mémoire à un outil qu'on refait tourner tous les trois mois, en montrant la progression au client.

---

## 3. Ce qui marche déjà (à garder tel quel)

- **« Ne rien affirmer sans l'avoir vérifié », « ne jamais inventer de chiffres », « pas de promesse de classement ».** C'est ce qui distingue un rapport sérieux d'un rapport généré.
- **L'honnêteté sur `llms.txt`** (« impact non prouvé, priorité bonus »).
- **Le volet GEO / AIO / AEO** : robots IA, entités cohérentes, contenu extractible, présence hors site. Les bonnes questions.
- **Il voit plus loin que Lighthouse.** Sur ce test, PageSpeed Insights donnait 100 en SEO. Le plugin, lui, a relevé une seule page pour quatre services, aucune FAQ, aucun témoignage, et aucune apparition sur les recherches testées. **C'est ta proposition de valeur : « un 100 chez Google ne veut pas dire qu'on vous trouve ».** Mets-la en avant dans le README.
- **Le flux en une phrase** (« fais-le » après l'audit). Pour un client non technique, c'est la bonne expérience.
- **La règle « ne jamais baliser ce qui n'est pas affiché »** et le réflexe fr-CA / `hreflang`.

---

## 4. Ce que le test a révélé sur le plugin

| Constat | Ce qui s'est passé | Section |
|---|---|---|
| La note n'est pas stable | Premier passage : 56/100. Une fois la fiche Google consultée à la main : 60/100. Même site, même jour. | 5.1 |
| Le décompte des points est flou | « E-E-A-T » peut compter pour 1 point ou pour 6. Selon le choix, la note « Contenu » va de 35 à environ 55. | 5.1 |
| Des constats mécaniques ratés | `llms.txt` sans liens Markdown (relevé par Lighthouse, pas par le plugin), 25 Mo chargés par une vidéo en `preload="auto"`, `lastmod` du sitemap périmé. | 5.2 |
| L'API PageSpeed sans clé ne répond pas | « Quota exceeded » au premier appel. Il a fallu passer par l'interface web. | 5.2 |
| `seo-fix` ne sait pas quoi faire | Pas de dépôt, pas de Hostinger, pas de Framer, pas de WordPress. | 5.3 |
| Le test de visibilité est difficile à lire | WebSearch n'est ni Google.ca ni localisé. Le site n'est sorti nulle part, sans qu'on puisse conclure qu'il est absent de Google au Québec. | 5.7 |
| La fiche Google n'est pas trouvée | Elle n'est jamais sortie dans WebSearch. Elle était pourtant en ligne, complète et bien notée sur Google Maps. | 5.7 |
| Des recommandations datées | FAQ et `HowTo` présentés comme leviers de résultats enrichis, alors que Google les a retirés. | 5.8 |

---

## 5. Améliorations proposées, par ordre d'impact

### 5.1 Une liste de contrôle fermée et une note calculée par du code

**Le problème.** `seo-audit` dit « pourcentage de points de contrôle réussis », mais les points ne sont ni numérotés ni fixés. Le modèle décide à chaque passage ce qui compte. Un client à qui on montre 56 en janvier et 63 en mars, sans rien avoir changé, ne fera plus confiance au rapport.

**Le correctif.** Un `checklist.json` qui fixe les points, et un script qui calcule la note. Le modèle remplit seulement le statut et la preuve.

`checklist.json` (extrait) :

```json
[
  {"id": "TECH-01", "categorie": "technique", "critique": true,
   "titre": "robots.txt ne bloque pas le site", "verif": "auto"},
  {"id": "TECH-02", "categorie": "technique", "critique": false,
   "titre": "sitemap.xml valide, URL 200 canoniques, lastmod récent", "verif": "auto"},
  {"id": "CONT-01", "categorie": "contenu", "critique": true,
   "titre": "Une page indexable par service principal", "verif": "modele"},
  {"id": "CONT-07", "categorie": "contenu", "critique": false,
   "titre": "Témoignages ou avis clients visibles", "verif": "modele"},
  {"id": "GEO-02", "categorie": "geo", "critique": false,
   "titre": "llms.txt présent et conforme (H1, liens Markdown)", "verif": "auto"},
  {"id": "LOC-01", "categorie": "local", "critique": true,
   "titre": "Fiche Google Business existante et complète", "verif": "manuel"}
]
```

Le rapport du modèle, une ligne par point :

```json
{"id": "GEO-02", "statut": "echec", "preuve": "Lighthouse : File does not appear to contain any links."}
```

`scripts/note.py` :

```python
import json, sys

POIDS = {"technique": 25, "contenu": 20, "geo": 25, "local": 10, "sxo": 20}

def note(checklist, resultats, poids=POIDS):
    points = {p["id"]: p for p in checklist}
    par_cat = {}
    for r in resultats:
        if r["statut"] == "non_mesure":
            continue
        p = points[r["id"]]
        w = 2 if p["critique"] else 1
        reussi, total = par_cat.get(p["categorie"], (0, 0))
        par_cat[p["categorie"]] = (reussi + (w if r["statut"] == "ok" else 0), total + w)
    notes = {c: round(100 * r / t) for c, (r, t) in par_cat.items() if t}
    w_tot = sum(poids[c] for c in notes)
    globale = round(sum(notes[c] * poids[c] for c in notes) / w_tot)
    non_mesures = [r["id"] for r in resultats if r["statut"] == "non_mesure"]
    return notes, globale, non_mesures

if __name__ == "__main__":
    cl = json.load(open(sys.argv[1]))
    res = json.load(open(sys.argv[2]))
    notes, globale, nm = note(cl, res)
    print(json.dumps({"categories": notes, "globale": globale,
                      "provisoire": bool(nm), "non_mesures": nm},
                     ensure_ascii=False, indent=2))
```

Bonus : en sauvegardant les résultats (`audits/<domaine>/<date>.json`), « comparer avec la note précédente » devient réel, point par point.

### 5.2 Les vérifications mécaniques faites par un script

**Le problème.** Tout passe par le modèle. Il rate ce qu'un script trouve en dix secondes, et il ne peut rien mesurer de la vitesse.

**Le correctif.** Un `scripts/collecte.py` qui sort un JSON brut, lu ensuite par le modèle. À couvrir au minimum :

- statuts et redirections : `http://`, `https://`, `www`, sans `www`, copie technique de l'hébergeur (`*.pages.dev`, `*.netlify.app`, `*.vercel.app`) ;
- `robots.txt`, `sitemap.xml` (validité, statut de chaque URL, `lastmod`), `llms.txt` (un H1, des liens `[titre](url)`) ;
- par page : `title`, `meta description`, `robots`, canonique, `lang`, `hreflang`, Hn, images (`alt`, `width`, `height`, `loading`), vidéos (`preload`, `poster`), JSON-LD extrait et validé ;
- poids total de la page et ressources préchargées ;
- PageSpeed Insights mobile et bureau.

Pour PageSpeed, **prévoir une clé** (`PSI_API_KEY`) et un repli clair :

```
GET https://www.googleapis.com/pagespeedonline/v5/runPagespeed
    ?url=<url>&strategy=mobile&category=performance&category=seo
    &category=accessibility&category=best-practices&key=<PSI_API_KEY>
```

Sans clé, le quota partagé est souvent épuisé. Le skill doit alors le dire et marquer « Performance : non mesuré », pas deviner.

Lighthouse 13.8 a aussi une catégorie **Agentic Browsing** qui vérifie `llms.txt`. Ça recoupe ton volet GEO : récupère-la dans la réponse.

### 5.3 `seo-fix` : le cas « dossier statique sans dépôt »

**Le problème.** L'étape 3 impose une branche git. L'étape 4 ne prévoit que Hostinger, Framer et WordPress, et appelle des skills `hostinger:*` qui ne font pas partie du plugin.

**Le correctif.** Texte prêt à ajouter dans `skills/seo-fix/SKILL.md` :

```markdown
- **Dossier statique sans dépôt (Cloudflare Pages, Netlify, Vercel par glisser-déposer)** :
  1. Copier le dossier en `<nom>-seo-AAAA-MM-JJ` et ne travailler que sur la copie.
  2. Redirections et en-têtes : `_redirects` et `_headers` à la racine (pas `.htaccess`).
  3. Montrer le diff fichier par fichier, puis laisser le client déployer lui-même.
  4. Après le déploiement, revérifier en ligne : statuts, balises, sitemap, redirections.
- **Si un skill d'hébergeur n'est pas installé** : ne pas l'appeler. Fournir les fichiers
  modifiés et la marche à suivre manuelle.
```

### 5.4 Une confirmation sur la liste exacte avant d'écrire

**Le problème.** « Le oui de l'utilisateur à l'audit vaut validation de la liste. » Un « ok » lâché en lisant le résumé lance des modifications sur le site d'un client. La règle de confirmation ne couvre que le déploiement.

**Le correctif.** Avant de toucher un fichier, afficher un tableau « fichier, changement, point de contrôle » et attendre un oui sur ce tableau. Une seule question, mais sur la bonne chose.

### 5.5 Détecter les petits sites dès la collecte

**Le problème.** Le rapport sort une trentaine de constats de même niveau. Pour un site d'une ou deux pages, le vrai diagnostic tient en une phrase : une page ne peut pas se classer sur plusieurs services et plusieurs villes.

**Le correctif.** À la collecte, compter les pages indexables. S'il y en a moins de cinq, ouvrir le rapport par la structure à créer (une page par service, études de cas) et passer les micro-correctifs après.

### 5.6 Des profils de poids

**Le problème.** GEO pèse 25 et le local 10, pour tout le monde. Pour un commerce de quartier ou un prestataire régional, la fiche Google et les avis comptent bien plus que `llms.txt`.

**Le correctif.** Trois profils choisis à la collecte, selon la présence d'une adresse, d'une `areaServed` ou d'une boutique en ligne :

| Profil | Technique | Contenu | GEO | Local | SXO |
|---|---|---|---|---|---|
| Local (services, commerce) | 20 | 20 | 15 | 25 | 20 |
| National ou en ligne | 25 | 25 | 25 | 0 | 25 |
| Média ou contenu | 20 | 35 | 25 | 0 | 20 |

### 5.7 Un test de visibilité qui dit d'où viennent ses résultats

**Le problème.** « Passer 5 à 10 requêtes dans WebSearch » mélange l'outil de recherche du modèle, Google et les assistants IA. Aucun des trois ne répond pareil.

**Le correctif.**
1. Commencer par la **requête de marque** (nom + ville). Si le site ne sort pas, c'est un problème d'indexation ou d'entité, à traiter avant tout le reste.
2. Écrire dans le rapport **quel moteur et quel pays** ont donné les résultats.
3. Pour la fiche Google, **ouvrir Google Maps** (`nom + ville`) au lieu de compter sur WebSearch. On y lit note, nombre d'avis, photos, catégorie, réponses du propriétaire.
4. Pour le volet IA, **poser la question à ChatGPT lui-même**, en chat temporaire, quand c'est possible : « Quel [métier] engager à [ville] ? » puis « Que sais-tu de [marque] ? ». Sur ce site, la première réponse ne citait que des entreprises présentes sous forme de fiches (étoiles, carte). C'est un résultat qu'aucune recherche web ne montre.
5. Demander **Search Console dès le début** : un export « Performance, Requêtes » sur 3 mois vaut plus que dix requêtes simulées.

### 5.8 Mettre à jour ce qui est daté

- **FAQ et `HowTo`.** Google a retiré les résultats enrichis FAQ en 2026, après avoir limité les `HowTo` en 2023 ([Search Engine Land](https://searchengineland.com/google-to-no-longer-support-faq-rich-results-476957), [Search Engine Roundtable](https://www.seroundtable.com/google-drops-faq-rich-results-41298.html)). Une FAQ visible reste utile pour les visiteurs et pour être cité par les IA, mais il ne faut plus la vendre au client comme un gain d'affichage dans Google.
- **`loading="lazy"` sans nuance.** Sur ce site, une image en `lazy` combinée à une animation qui la masquait jusqu'au chargement ne s'est **jamais** chargée : le navigateur ne la considérait jamais visible. Ajouter : « ne pas mettre `lazy` sur une image masquée par une animation de dévoilement, ni au-dessus de la ligne de flottaison ».
- **Robots IA : `robots.txt` ne suffit pas.** Un pare-feu ou un réglage d'hébergeur (Cloudflare : Bot Fight Mode, blocage des robots IA) peut les arrêter en amont, même avec un `robots.txt` parfait. La preuve se lit dans les journaux ou les statistiques de l'hébergeur.
- **Masquage des courriels.** Cloudflare remplace par défaut les adresses par du code. Un visiteur ne voit rien, mais les robots lisent une adresse brouillée. À vérifier dans le HTML reçu, pas dans le navigateur.

### 5.9 Points de contrôle à ajouter

- **Indexation réelle** : requête `site:` ou rapport « Pages » de Search Console.
- **Search Console après un changement de DNS** : une propriété « Domaine » se vérifie par un enregistrement TXT, qui se perd parfois quand on change de serveurs de noms.
- **Bing Webmaster Tools et IndexNow** : ChatGPT s'appuie en partie sur l'index de Bing. Le plugin n'en parle pas.
- **Fiches qui nourrissent les assistants IA** : Bing Places, Apple Business, Yelp, en plus de Google. Vérifier nom, téléphone et ville identiques partout.
- **Formats refusés par les annuaires** : le formulaire de Yelp refusait l'indicatif 367 (nouvel indicatif de l'est du Québec). Le rapport doit signaler ce genre de blocage et proposer une solution.
- **`VideoObject`** pour les sites qui hébergent leurs vidéos, avec `thumbnailUrl` (sinon Search Console signale « Aucune URL de vignette fournie »).
- **Poids total de la page** et vidéos en `preload="auto"`.
- **Fraîcheur du `lastmod`** dans le sitemap.
- **Anciennes adresses** : après un changement de plateforme (Readymag, Wix, Squarespace), les vieilles URL restent dans les moteurs. Les rediriger une par une, mais **ne pas renvoyer toutes les 404 vers l'accueil** : Google le traite comme une fausse 404.
- **Copie technique de l'hébergeur** (`*.pages.dev`, `*.netlify.app`) : elle doit être cachée des moteurs, sinon c'est du contenu en double.
- **Avis de la fiche repris sur le site** : une entreprise peut avoir de bons avis sur Maps et aucun témoignage sur son site.
- **Conversion de la fiche vers le site** : le rapport mensuel de la fiche donne consultations, clics vers le site et appels. Un gros écart est un constat SXO.
- **Crédits chez les clients** : une mention « Réalisation : [marque] » avec un lien sur le site ou la vidéo d'un client est une source que les IA reprennent.
- **Annuaires réellement présents dans les résultats.** Sur ce test, les premiers résultats étaient surtout ThreeBestRated, Clutch, helloDarwin, GigSalad, Pages Jaunes et quebec-cite.com. Plutôt que « lister les profils manquants », relever les annuaires qui sortent sur les requêtes cibles et vérifier si le client y est.
- **Loi 25 (Québec)** : `sxo` recommande d'ajouter un outil d'analyse, sans parler de consentement ni de politique de confidentialité. Pour un client québécois, toute mesure d'audience doit apparaître dans la politique, et un outil avec cookies demande un consentement.
- **Pas de texte caché pour les robots** : si un client demande du texte invisible « pour l'IA », le plugin doit refuser (c'est du cloaking) et proposer les endroits prévus pour ça : JSON-LD, `llms.txt`.

### 5.10 Le dépôt

- **Ajouter un fichier `LICENSE`.** Sans licence, personne n'a légalement le droit de réutiliser le plugin, même s'il est public.
- **Un exemple de rapport anonymisé** dans `exemples/`. C'est ce qui donne envie de l'installer.
- **Un `CHANGELOG.md`** et un numéro de version tenu à jour dans `plugin.json`.
- **Petite incohérence** : `seo-audit` mentionne « EIO », défini nulle part ailleurs dans le plugin.
- **Installation** : remplacer « copier le dossier » par une procédure testée, pas à pas.

---

## 6. Feuille de route suggérée

**v0.2 (le socle)**
- `checklist.json` + `scripts/note.py` (5.1)
- `scripts/collecte.py` + PageSpeed avec clé (5.2)
- Cas « dossier statique » dans `seo-fix` (5.3)
- `LICENSE`

**v0.3 (la justesse)**
- Confirmation sur la liste exacte (5.4)
- Détection des petits sites (5.5)
- Profils de poids (5.6)
- Test de visibilité revu : Maps, ChatGPT, Search Console (5.7)
- Recommandations datées corrigées (5.8)

**v0.4 (le suivi)**
- Historique des audits par domaine et comparaison point par point
- Points ajoutés en 5.9
- Exemple de rapport et README orienté client

---

## Annexe : résultats bruts du test

Donnés pour que tu puisses reproduire. Aucune modification n'a été faite sur le site pendant le test.

**PageSpeed Insights, mobile, 17 décembre 2026** (Lighthouse 13.8.0, Moto G Power émulé, 4G lente)
Performance 96 · Accessibilité 100 · Bonnes pratiques 100 · SEO 100 · Agentic Browsing 2/3
LCP 1,3 s · FCP 0,9 s · TBT 0 ms · CLS 0 · Speed Index 5,3 s · Poids total 25 202 Kio

**Note du plugin, telle que calculée à la main** (provisoire, Search Console non consultée)

| Catégorie | Poids | Note |
|---|---|---|
| SEO technique | 25 | 86 |
| Contenu et on-page | 20 | 35 |
| GEO / AIO / AEO | 25 | 40 |
| SEO local | 10 | 70 |
| SXO | 20 | 70 |
| **Globale** | 100 | **60** |

**Requêtes testées dans WebSearch** (non localisé) : « production vidéo Lévis », « vidéaste corporatif Lévis Québec », « vidéo récap d'événement Québec production vidéo corporative », « studio9.video Studio 9 production vidéo Lévis », et une requête avec le nom du fondateur. Le site n'est sorti sur aucune. Les résultats étaient dominés par des annuaires.
