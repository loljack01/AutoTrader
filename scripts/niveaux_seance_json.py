"""Niveaux du FCE1 ecrits pour une seance (data/niveaux_cles.csv), en JSON {rows, meta} pour la page des resultats.

Lecture seule. Usage : python3 -W ignore scripts/niveaux_seance_json.py AAAA-MM-JJ SORTIE.json
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rejeu_fce1 as r  # noqa: E402

ECART_CASH = 11.1  # ecart future - cash mesure le 24/12/2026 (mediane 9h30-14h)


def main(day, out):
    zday, _, piv = r.zones_for(day)
    stops = r.stop_zones_for(day, with_dir=True)
    rows = []
    for a, b in sorted(zday, reverse=True):
        mid = (a + b) / 2
        st = [
            s
            for s in stops
            if (s[0] > b and s[2] == "haut") or (s[1] < a and s[2] == "bas")
        ]
        near = (
            min(st, key=lambda s: min(abs(s[0] - mid), abs(s[1] - mid))) if st else None
        )
        rows.append(
            dict(
                zone=f"{a:g}-{b:g}",
                bas=a,
                haut=b,
                cash=f"{a - ECART_CASH:.1f}-{b - ECART_CASH:.1f}",
                role="pivot" if (a, b) in piv else None,
                stops=f"{near[0]:g}-{near[1]:g}" if near else None,
                sens_stops=(
                    ("vendeurs" if near and near[2] == "haut" else "acheteurs")
                    if near
                    else None
                ),
            )
        )
    import csv

    lv = [
        x
        for x in csv.DictReader(open(r.ROOT / "data" / "niveaux_cles.csv"))
        if x["date_seance"] == day
        and x["symbole"] == "FCE1!"
        and x["horizon"] == "jour"
    ]
    for row in rows:
        for x in lv:
            if row["bas"] <= float(x["niveau"]) <= row["haut"]:
                row["role"] = row["role"] or x["role"]
                row["importance"] = x["importance"]
                row["fixe_le"] = x["fixe_le"]
    meta = [
        {
            "label": "niveaux_seance_json.py",
            "value": Path(__file__).read_text(),
            "type": "code",
            "lang": "python",
        },
        {"label": "Entrée", "value": "data/niveaux_cles.csv, séance " + day},
    ]
    json.dump(
        {"rows": rows, "meta": meta}, open(out, "w"), ensure_ascii=False, indent=1
    )
    for x in rows:
        print(x)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
