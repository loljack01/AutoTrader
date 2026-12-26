"""Tableau des resultats des strategies suivies (lecture seule des fichiers de suivi, aucun calcul de regle).

Ecrit un JSON {rows, meta} pour la page « Resultats des strategies FCE1 ».
Usage : python3 -W ignore scripts/resultats_strategies.py SORTIE.json
"""

import csv
import json
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
SEUIL = 2.0


def t_stat(x):
    x = np.asarray(x, float)
    if len(x) < 2 or x.std(ddof=1) == 0:
        return None
    return round(float(x.mean() / (x.std(ddof=1) / np.sqrt(len(x)))), 2)


def main(out):
    rows = []
    s = pd.read_csv(ROOT / "data" / "suivi_test16_filtres.csv")
    s = s[s.raison != "ouvert"]
    versions = [
        ("Bornes (présentée)", "minute_r1_r4_bornes", "2026-12-02", 100, "FCE1 jugée"),
        (
            "Zonestops (jugée)",
            "minute_r1_r4_zonestops",
            "2026-12-02",
            100,
            "FCE1 jugée",
        ),
        ("Base 15 minutes (référence)", "base", "2026-12-01", None, "Référence"),
        ("M1", "minute_r1_r4_zsm1", "2026-12-14", 100, "FCE1 jugée"),
        ("I1", "minute_r1_r4_zsatr", "2026-12-14", 100, "FCE1 jugée"),
        ("Sansexcl", "minute_r1_sansexcl", "2026-12-17", 100, "FCE1 jugée"),
        ("Test 29 ecartouv", "minute_r1_r4_ecartouv", "2026-12-23", 100, "FCE1 jugée"),
        (
            "Test 30 structure",
            "minute_r1_r4_structure",
            "2026-12-23",
            100,
            "FCE1 jugée",
        ),
    ]
    for name, lab, start, need, grp in versions:
        x = s[(s.version == lab) & (s.date >= start)]
        rows.append(
            dict(
                strategie=name,
                groupe=grp,
                trades=int(len(x)),
                net=round(float(x.net_1pt.sum()), 2),
                unite="points",
                t=t_stat(x.net_1pt),
                objectif=need,
                depuis=start,
            )
        )
    info = (
        ROOT / "data" / "backtests" / "test31_information_0112_2412.txt"
    ).read_text()
    n31, net31 = 0, 0.0
    for m in re.finditer(
        r"ZONESTOPS.*?: (\d+) trades, [+-]?[\d.]+ points bruts, ([+-]?[\d.]+) nets",
        info,
    ):
        n31 += int(m.group(1))
        net31 += float(m.group(2))
    rows.append(
        dict(
            strategie="Test 31 A : base 15 minutes + zonestops",
            groupe="Nouveau test",
            trades=n31,
            net=round(net31, 2),
            unite="points (information, 01/12-24/12, annonces appliquees)",
            t=t_stat(
                [
                    float(m.group(1))
                    for m in re.finditer(
                        r"\[base15\+zonestops\] .*VENTE .*?: [+-]?[\d.]+ brut, ([+-]?[\d.]+) net",
                        info,
                    )
                ]
            ),
            objectif=100,
            depuis="2026-12-28",
        )
    )
    p1 = pd.read_csv(ROOT / "data" / "backtests" / "test32_phase1_trades.csv")
    rows.append(
        dict(
            strategie="Test 32 B : niveaux automatiques de la veille",
            groupe="Nouveau test",
            trades=int(len(p1)),
            net=round(float(p1.R.sum()), 2),
            unite="R (phase 1, 17/09-24/12)",
            t=t_stat(p1.net),
            objectif=300,
            depuis="2026-09-17",
        )
    )
    t20 = pd.read_csv(ROOT / "data" / "suivi_test20.csv")
    for c, g in t20.groupby("candidate"):
        rows.append(
            dict(
                strategie=f"Test 20 candidate {c}",
                groupe="Test 20",
                trades=int(len(g)),
                net=round(float(g.net.sum()), 2),
                unite="points",
                t=t_stat(g.net),
                objectif=100,
                depuis="2026-12-14",
            )
        )
    gap = pd.read_csv(
        ROOT / "data" / "backtests" / "frozen_gap_continuation_trades.csv"
    )
    gap = gap[gap.net_r.notna()]
    dm = gap.entree_paris.str.slice(0, 5)
    mois = dm.str.slice(3, 5).astype(int)
    jour = dm.str.slice(0, 2).astype(int)
    p2 = gap[(mois == 12) | ((mois == 11) & (jour >= 30))]
    rows.append(
        dict(
            strategie="Écart continue (10 marchés)",
            groupe="Autres suivis",
            trades=int(len(p2)),
            net=round(float(p2.net_r.sum()), 2),
            unite="R (période 2)",
            t=t_stat(p2.net_r),
            objectif=100,
            depuis="2026-11-30",
        )
    )
    sw = pd.read_csv(ROOT / "data" / "backtests" / "frozen_swing_rsi2_trades.csv")
    sw = sw[
        (sw.entree >= "2026-11-05")
        & (sw.pris.astype(str) == "True")
        & sw.net_r_005.notna()
    ]
    rows.append(
        dict(
            strategie="Swing RSI(2) sans argent",
            groupe="Autres suivis",
            trades=int(len(sw)),
            net=round(float(sw.net_r_005.sum()), 2),
            unite="R",
            t=t_stat(sw.net_r_005),
            objectif=30,
            depuis="2026-11-05",
        )
    )
    meta = [
        {
            "label": "resultats_strategies.py",
            "value": Path(__file__).read_text(),
            "type": "code",
            "lang": "python",
        },
        {
            "label": "Entrées",
            "value": "suivi_test16_filtres.csv, suivi_test20.csv, test31_information_0112_2412.txt, "
            "test32_phase1_trades.csv, frozen_gap_continuation_trades.csv, frozen_swing_rsi2_trades.csv",
        },
    ]
    json.dump(
        {"rows": rows, "meta": meta}, open(out, "w"), ensure_ascii=False, indent=1
    )
    # Comparaison du test 31 sur les memes seances (02/12-24/12), information
    nets31 = [
        float(m.group(1))
        for m in re.finditer(
            r"\[base15\+zonestops\] .*VENTE .*?: [+-]?[\d.]+ brut, ([+-]?[\d.]+) net",
            info,
        )
    ]
    comp = [
        dict(
            version="A : base 15 minutes + zonestops",
            trades=len(nets31),
            net=round(sum(nets31), 2),
            gagnants=round(100 * float(np.mean(np.array(nets31) > 0)), 1),
            t=t_stat(nets31),
        ),
    ]
    for name, lab in (
        ("Base 15 minutes seule", "base"),
        ("Zonestops, version minute", "minute_r1_r4_zonestops"),
    ):
        x = s[(s.version == lab) & (s.date >= "2026-12-01") & (s.date <= "2026-12-24")]
        comp.append(
            dict(
                version=name,
                trades=int(len(x)),
                net=round(float(x.net_1pt.sum()), 2),
                gagnants=round(100 * float((x.net_1pt > 0).mean()), 1),
                t=t_stat(x.net_1pt),
            )
        )
    out2 = str(out).replace(".json", "_comparaison_a.json")
    json.dump(
        {"rows": comp, "meta": meta}, open(out2, "w"), ensure_ascii=False, indent=1
    )
    for r in comp:
        print(r)
    for r in rows:
        print(r["strategie"], r["trades"], r["net"], r["unite"], r["t"])


if __name__ == "__main__":
    main(sys.argv[1])
