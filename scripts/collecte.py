#!/usr/bin/env python3
"""Collecte mécanique pour /seo-audit. Sortie : JSON sur stdout.

Usage : python3 scripts/collecte.py https://exemple.com [--max-pages 15]

Variable d'environnement facultative : PSI_API_KEY (clé PageSpeed Insights).
Sans clé, la performance est marquée "non_mesure" : ne jamais la deviner.
Bibliothèque standard seulement.
"""
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from html.parser import HTMLParser

UA = "Mozilla/5.0 (compatible; seo-audit-plugin/0.2)"
BOTS_IA = ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "PerplexityBot", "ClaudeBot",
           "Google-Extended", "Applebot-Extended", "CCBot"]
HEBERGEURS = ("pages.dev", "netlify.app", "vercel.app", "github.io", "onrender.com")


def get(url, timeout=20, suivre=True, tete=False):
    class Pas(urllib.request.HTTPRedirectHandler):
        def redirect_request(self, *a, **k):
            return None
    opener = urllib.request.build_opener() if suivre else urllib.request.build_opener(Pas)
    req = urllib.request.Request(url, headers={"User-Agent": UA}, method="HEAD" if tete else "GET")
    try:
        with opener.open(req, timeout=timeout) as r:
            corps = b"" if tete else r.read(3_000_000)
            return {"statut": r.status, "url": r.geturl(), "entetes": dict(r.headers),
                    "corps": corps.decode("utf-8", "replace"), "octets": len(corps)}
    except urllib.error.HTTPError as e:
        corps = b"" if tete else e.read(200_000)
        return {"statut": e.code, "url": url, "entetes": dict(e.headers),
                "corps": corps.decode("utf-8", "replace"), "octets": len(corps)}
    except Exception as e:  # réseau, DNS, TLS
        return {"statut": None, "url": url, "erreur": str(e)[:200], "corps": "", "entetes": {}, "octets": 0}


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.d = {"title": "", "description": None, "robots": None, "canonique": None, "lang": None,
                  "hreflang": [], "h1": [], "h2": 0, "og_title": False, "og_image": False,
                  "images": [], "videos": [], "jsonld": [], "liens_internes": set()}
        self._in = None
        self._buf = ""

    def handle_starttag(self, tag, a):
        a = {k: (v or "") for k, v in a}
        d = self.d
        if tag == "html":
            d["lang"] = a.get("lang")
        elif tag in ("title", "h1"):
            self._in, self._buf = tag, ""
        elif tag == "h2":
            d["h2"] += 1
        elif tag == "meta":
            n = a.get("name", "").lower()
            p = a.get("property", "").lower()
            if n == "description":
                d["description"] = a.get("content", "")
            elif n == "robots":
                d["robots"] = a.get("content", "")
            elif p == "og:title":
                d["og_title"] = True
            elif p == "og:image":
                d["og_image"] = True
        elif tag == "link":
            rel = a.get("rel", "").lower()
            if rel == "canonical":
                d["canonique"] = a.get("href")
            elif rel == "alternate" and a.get("hreflang"):
                d["hreflang"].append(a["hreflang"])
        elif tag == "img":
            d["images"].append({"alt": a.get("alt"), "loading": a.get("loading"),
                                "width": bool(a.get("width")), "height": bool(a.get("height"))})
        elif tag == "video":
            d["videos"].append({"preload": a.get("preload"), "poster": bool(a.get("poster"))})
        elif tag == "script" and "ld+json" in a.get("type", ""):
            self._in, self._buf = "ld", ""
        elif tag == "a" and a.get("href"):
            d["liens_internes"].add(a["href"])

    def handle_data(self, data):
        if self._in:
            self._buf += data

    def handle_endtag(self, tag):
        if self._in == tag or (self._in == "ld" and tag == "script"):
            if self._in == "title":
                self.d["title"] = self._buf.strip()
            elif self._in == "h1":
                self.d["h1"].append(re.sub(r"\s+", " ", self._buf).strip()[:100])
            elif self._in == "ld":
                try:
                    self.d["jsonld"].append(json.loads(self._buf))
                except Exception:
                    self.d["jsonld"].append({"_invalide": True})
            self._in = None


def types_ld(blocs):
    out = set()

    def visite(x):
        if isinstance(x, dict):
            t = x.get("@type")
            for v in (t if isinstance(t, list) else [t]):
                if isinstance(v, str):
                    out.add(v)
            for v in x.values():
                visite(v)
        elif isinstance(x, list):
            for v in x:
                visite(v)
    visite(blocs)
    return sorted(out)


def analyse_page(url):
    r = get(url)
    p = Page()
    try:
        p.feed(r["corps"])
    except Exception:
        pass
    d = p.d
    imgs = d["images"]
    texte = re.sub(r"<(script|style).*?</\1>|<[^>]+>", " ", r["corps"], flags=re.S)
    return {
        "url": url, "statut": r["statut"], "url_finale": r["url"], "octets_html": r["octets"],
        "title": d["title"], "title_len": len(d["title"]),
        "description": d["description"], "description_len": len(d["description"] or ""),
        "meta_robots": d["robots"], "noindex": bool(d["robots"] and "noindex" in d["robots"].lower()),
        "canonique": d["canonique"], "lang": d["lang"], "hreflang": d["hreflang"],
        "h1": d["h1"], "nb_h1": len(d["h1"]), "nb_h2": d["h2"],
        "mots": len(re.sub(r"\s+", " ", texte).split()),
        "og_title": d["og_title"], "og_image": d["og_image"],
        "images": len(imgs), "images_sans_alt": sum(1 for i in imgs if not i["alt"]),
        "images_sans_dimensions": sum(1 for i in imgs if not (i["width"] and i["height"])),
        "images_lazy": sum(1 for i in imgs if i["loading"] == "lazy"),
        "videos": d["videos"], "videos_preload_auto": sum(1 for v in d["videos"] if v["preload"] in ("auto", "")),
        "jsonld_types": types_ld(d["jsonld"]),
        "jsonld_invalides": sum(1 for b in d["jsonld"] if isinstance(b, dict) and b.get("_invalide")),
        "sameas": '"sameAs"' in r["corps"],
        "courriel_brouille": "email-protection" in r["corps"] or "__cf_email__" in r["corps"],
    }


def robots(base):
    r = get(base + "/robots.txt")
    out = {"statut": r["statut"], "sitemaps": [], "bloque_tout": False, "bots_ia_bloques": []}
    if r["statut"] != 200:
        return out
    groupes, courant = {}, []
    for ligne in r["corps"].splitlines():
        ligne = ligne.split("#")[0].strip()
        if ":" not in ligne:
            continue
        k, v = [x.strip() for x in ligne.split(":", 1)]
        k = k.lower()
        if k == "user-agent":
            courant = [v] if not courant or groupes.get(courant[-1]) else courant + [v]
            groupes.setdefault(v, [])
        elif k == "sitemap":
            out["sitemaps"].append(v)
        elif k in ("disallow", "allow"):
            for ua in courant:
                groupes[ua].append((k, v))
    out["bloque_tout"] = ("Disallow", "/") in [(a.capitalize(), b) for a, b in groupes.get("*", [])]
    for bot in BOTS_IA:
        regles = groupes.get(bot, [])
        if ("Disallow", "/") in [(a.capitalize(), b) for a, b in regles]:
            out["bots_ia_bloques"].append(bot)
    return out


def sitemap(urls_sitemap, limite=300):
    urls, lastmods, erreurs = [], [], []
    a_lire = list(urls_sitemap)
    vus = 0
    while a_lire and vus < 10:
        s = a_lire.pop(0)
        vus += 1
        r = get(s)
        if r["statut"] != 200:
            erreurs.append({"sitemap": s, "statut": r["statut"]})
            continue
        if re.search(r"<!DOCTYPE|<!ENTITY", r["corps"], re.I):
            # protection XXE / billion laughs : un sitemap légitime n'en a pas
            erreurs.append({"sitemap": s, "erreur": "DOCTYPE/ENTITY refusé"})
            continue
        try:
            racine = ET.fromstring(r["corps"].encode("utf-8"))
        except ET.ParseError:
            erreurs.append({"sitemap": s, "erreur": "XML invalide"})
            continue
        for el in racine.iter():
            tag = el.tag.split("}")[-1]
            if tag == "loc" and el.text:
                u = el.text.strip()
                if u.endswith(".xml") or "sitemap" in u.split("/")[-1]:
                    a_lire.append(u)
                else:
                    urls.append(u)
            elif tag == "lastmod" and el.text:
                lastmods.append(el.text.strip()[:10])
    return {"urls": urls[:limite], "nb_urls": len(urls), "erreurs": erreurs,
            "avec_lastmod": len(lastmods), "lastmod_max": max(lastmods) if lastmods else None}


def llms(base):
    r = get(base + "/llms.txt")
    if r["statut"] != 200:
        return {"present": False, "statut": r["statut"]}
    t = r["corps"]
    return {"present": True, "octets": len(t),
            "h1": len(re.findall(r"^# [^#]", t, re.M)),
            "liens_markdown": len(re.findall(r"\[[^\]]+\]\(https?://[^)]+\)", t))}


def psi(url, strategie):
    cle = os.environ.get("PSI_API_KEY")
    if not cle:
        return {"statut": "non_mesure", "raison": "PSI_API_KEY absente"}
    q = urllib.parse.urlencode([("url", url), ("strategy", strategie), ("key", cle)] +
                               [("category", c) for c in ("performance", "seo", "accessibility", "best-practices")])
    r = get("https://www.googleapis.com/pagespeedonline/v5/runPagespeed?" + q, timeout=90)
    if r["statut"] != 200:
        return {"statut": "non_mesure", "raison": f"HTTP {r['statut']}"}
    j = json.loads(r["corps"])
    lh = j.get("lighthouseResult", {})
    cats = {k: round((v.get("score") or 0) * 100) for k, v in lh.get("categories", {}).items()}
    aud = lh.get("audits", {})
    g = lambda k: aud.get(k, {}).get("numericValue")
    return {"statut": "ok", "scores": cats, "lcp_ms": g("largest-contentful-paint"),
            "cls": g("cumulative-layout-shift"), "tbt_ms": g("total-blocking-time"),
            "poids_total_octets": g("total-byte-weight")}


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        sys.exit(__doc__)
    maxp = 15
    if "--max-pages" in sys.argv:
        maxp = int(sys.argv[sys.argv.index("--max-pages") + 1])
    entree = args[0] if "://" in args[0] else "https://" + args[0]
    hote = urllib.parse.urlparse(entree).netloc.replace("www.", "", 1)
    base = "https://" + hote

    variantes = {}
    for nom, u in {"http_nu": "http://" + hote + "/", "https_nu": "https://" + hote + "/",
                   "http_www": "http://www." + hote + "/", "https_www": "https://www." + hote + "/"}.items():
        r = get(u, suivre=False, tete=True)
        variantes[nom] = {"statut": r["statut"], "location": r["entetes"].get("Location") or r["entetes"].get("location")}

    rb = robots(base)
    sm_urls = rb["sitemaps"] or [base + "/sitemap.xml"]
    sm = sitemap(sm_urls)
    accueil = base + "/"
    echantillon = [accueil] + [u for u in sm["urls"] if u.rstrip("/") != base][: maxp - 1]
    pages = [analyse_page(u) for u in echantillon]

    faux404 = get(base + "/zz-page-inexistante-seo-audit")
    codes = {}
    for u in sm["urls"][:40]:
        s = get(u, tete=True, timeout=12)["statut"]
        codes[str(s)] = codes.get(str(s), 0) + 1

    sortie = {
        "domaine": hote,
        "variantes_domaine": variantes,
        "robots": rb,
        "sitemap": {k: v for k, v in sm.items() if k != "urls"},
        "sitemap_statuts_urls_echantillon": codes,
        "llms_txt": llms(base),
        "page_404": {"statut": faux404["statut"], "est_vraie_404": faux404["statut"] == 404},
        "nb_pages_indexables_sitemap": sm["nb_urls"],
        "petit_site": sm["nb_urls"] < 5,
        "pages": pages,
        "pagespeed": {"mobile": psi(accueil, "mobile"), "bureau": psi(accueil, "desktop")},
        "note": "Les points marqués verif=modele ou manuel de checklist.json restent à évaluer.",
    }
    print(json.dumps(sortie, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
