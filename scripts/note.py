#!/usr/bin/env python3
"""Calcule la note /100 d'un audit à partir de checklist.json et des résultats.

Usage : python3 scripts/note.py checklist.json resultats.json [profil]

resultats.json : liste d'objets {"id", "statut", "preuve"}
statut : "ok" | "echec" | "non_mesure"
profil (facultatif) : local | national | media (poids dans checklist.json)
"""
import json
import sys


def calcul(points, resultats, poids):
    par_id = {p["id"]: p for p in points}
    cumul = {}
    non_mesures = []
    inconnus = []
    for r in resultats:
        p = par_id.get(r["id"])
        if p is None:
            inconnus.append(r["id"])
            continue
        if r["statut"] == "non_mesure":
            non_mesures.append(r["id"])
            continue
        w = 2 if p["critique"] else 1
        ok, tot = cumul.get(p["categorie"], (0, 0))
        cumul[p["categorie"]] = (ok + (w if r["statut"] == "ok" else 0), tot + w)
    notes = {c: round(100 * ok / tot) for c, (ok, tot) in cumul.items()
             if tot and poids.get(c, 0) > 0}
    w_total = sum(poids[c] for c in notes)
    globale = round(sum(notes[c] * poids[c] for c in notes) / w_total) if w_total else None
    absents = [p["id"] for p in points if p["id"] not in {r["id"] for r in resultats}]
    return {
        "categories": notes,
        "globale": globale,
        "provisoire": bool(non_mesures or absents),
        "non_mesures": non_mesures,
        "points_non_evalues": absents,
        "ids_inconnus": inconnus,
    }


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    cl = json.load(open(sys.argv[1], encoding="utf-8"))
    res = json.load(open(sys.argv[2], encoding="utf-8"))
    profil = sys.argv[3] if len(sys.argv) > 3 else None
    poids = cl["profils"][profil] if profil else cl["poids_defaut"]
    sortie = calcul(cl["points"], res, poids)
    sortie["profil"] = profil or "defaut"
    print(json.dumps(sortie, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
