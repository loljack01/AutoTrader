"""Etat des versions jugees du FCE1 avec les deux seuils de t (regle 99, decision du 22/12/2026, affichage seulement).

Pour chaque version jugee : trades clos, cumul net (1 point de frais), t par trade, et t de la difference journaliere
avec sa reference sur les memes seances, compares a t >= 2 et au seuil du registre (derniere ligne de
docs/registre_tests.csv, Bonferroni a 5 %). Les criteres figes de chaque regle ne changent pas : la colonne « seuil
du registre » est donnee a cote, et un passage en argent reel l'exigerait.
Usage : python3 -W ignore scripts/verdicts_fce1.py
"""

import csv
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]

# version, debut du suivi, reference, regle, taille du verdict
VERSIONS = [
    ("base", "2026-12-01", None, "16", 100),
    ("filtree", "2026-12-01", "base", "16", 100),
    ("minute", "2026-12-01", "base", "16", 100),
    ("minute_r1", "2026-12-01", "base", "16 (45)", 100),
    ("minute_r1_r4", "2026-12-01", "base", "16 (49, reference)", 100),
    ("minute_r1_r7c", "2026-12-01", "base", "16 (54)", 100),
    ("minute_r1_r4_zonestops", "2026-12-02", "base", "82", 100),
    ("v2", "2026-12-11", "minute_r1_r4", "78 (jugement a 30, en R)", 30),
    ("minute_r1_r4_union", "2026-12-14", "v2", "86", 100),
    ("minute_r1_r4_zstendance", "2026-12-14", "minute_r1_r4_zonestops", "89", 100),
    ("minute_r1_r4_capitulation", "2026-12-14", "minute_r1_r4", "90", 100),
    ("minute_r1_r4_zsm1", "2026-12-14", "minute_r1_r4_zonestops", "91 (M1)", 100),
    ("minute_r1_r4_zsatr", "2026-12-14", "minute_r1_r4_zonestops", "91 (I1)", 100),
    ("minute_r1_r4_zsvwap", "2026-12-14", "minute_r1_r4_zonestops", "91 (I2)", 100),
    ("minute_r1_r4_zscible", "2026-12-15", "minute_r1_r4_zonestops", "92", 100),
    ("minute_r1_sansexcl", "2026-12-17", "minute_r1_r4", "94", 100),
    ("minute_r1_r4_lentetv", "2026-12-17", "minute_r1_r4", "95", 100),
    ("minute_r1_r4_bornes", "2026-12-02", "minute_r1_r4", "65 / 101 (presentee)", 100),
    (
        "minute_r1_r4_ecartouv",
        "2026-12-23",
        "minute_r1_r4_bornes",
        "101 (test 29)",
        100,
    ),
    (
        "minute_r1_r4_structure",
        "2026-12-23",
        "minute_r1_r4_bornes",
        "104 (test 30)",
        100,
    ),
    ("base_zonestops", "2026-12-28", "base", "106 (test 31)", 100),
]


# Regle 105 (decision de l'utilisateur du 26/12/2026) : versions arretees, affichees a part avec leur cumul final.
ARRETEES_105 = {
    "filtree",
    "minute",
    "minute_r1",
    "minute_r1_r7c",
    "v2",
    "minute_r1_r4_union",
    "minute_r1_r4_zstendance",
    "minute_r1_r4_capitulation",
    "minute_r1_r4_zsvwap",
    "minute_r1_r4_zscible",
    "minute_r1_r4_lentetv",
}


def seuil_registre():
    rows = list(csv.DictReader(open(ROOT / "docs" / "registre_tests.csv")))
    return float(rows[-1]["seuil_t_bonferroni_5pct"]), rows[-1]["decisions_cumulees"]


def t_stat(x):
    x = np.asarray(x, float)
    if len(x) < 2 or x.std(ddof=1) == 0:
        return float("nan")
    return x.mean() / (x.std(ddof=1) / np.sqrt(len(x)))


def main():
    d = pd.read_csv(ROOT / "data" / "suivi_test16_filtres.csv")
    d = d[d.version != "version"]
    d["net_1pt"] = d.net_1pt.astype(float)
    d["R"] = d.net_1pt / (d.prix_entree.astype(float) - d.stop.astype(float)).abs()
    clos = d[d.raison != "ouvert"]
    seuil, ndec = seuil_registre()
    print(
        f"Seuils : t >= 2 (criteres figes) et t >= {seuil:g} (registre, {ndec} decisions) ; affichage seulement (regle 99)"
    )
    print(
        f"{'version':27} {'regle':24} {'trades':>9} {'cumul':>8} {'t trade':>8} {'ref, memes seances':>20} {'t diff':>7}  t>=2 / t>=seuil"
    )
    for v, start, ref, regle, taille in sorted(
        VERSIONS, key=lambda r: r[0] in ARRETEES_105
    ):
        if v in ARRETEES_105 and v == next(
            r[0] for r in VERSIONS if r[0] in ARRETEES_105
        ):
            print(
                "-- arretees par la regle 105 le 26/12/2026 (cumul final, plus de suivi) --"
            )
        x = clos[(clos.version == v) & (clos.date >= start)]
        col = "R" if v == "v2" else "net_1pt"
        tt = t_stat(x[col])
        days = sorted(d[d.date >= start].date.unique())
        refcum, td = "", float("nan")
        if ref:
            a = (
                clos[clos.version == v]
                .groupby("date")[col]
                .sum()
                .reindex(days, fill_value=0)
            )
            b = (
                clos[clos.version == ref]
                .groupby("date")[col]
                .sum()
                .reindex(days, fill_value=0)
            )
            refcum = f"{ref[:14]} {b.sum():+.1f}"
            td = t_stat(a - b)
        unit = "R" if col == "R" else ""
        tref = td if ref else tt
        f2 = "oui" if tref >= 2 else "non"
        fs = "oui" if tref >= seuil else "non"
        print(
            f"{v:27} {regle:24} {len(x):>4}/{taille:<4} {x[col].sum():+7.1f}{unit:1} {tt:8.2f} {refcum:>20} {td:7.2f}  {f2} / {fs}"
        )
    print(
        "t trade : moyenne / ecart-type par trade ; t diff : difference journaliere avec la reference (t >= 2 / seuil "
        "lus sur t diff quand il y a une reference, sinon sur t trade). Aucun verdict avant la taille indiquee."
    )


def jalons():
    """Test 16 et zonestops (regles 16, 49, 54, 82) : controle a 30 trades clos et verdict a 100 trades clos, lus une
    seule fois au trade qui atteint le seuil, contre la base sur la meme periode (trades de la base sortis au plus tard
    a la sortie de ce trade). Criteres de la fiche docs/test_16_filtres_en_avant_fige_2026-11-29.md.
    """
    d = pd.read_csv(ROOT / "data" / "suivi_test16_filtres.csv")
    d = d[d.version != "version"]
    d["net_1pt"] = d.net_1pt.astype(float)
    c = d[d.raison != "ouvert"]
    seuil, _ = seuil_registre()
    print(
        "\nJalons du test 16 et de zonestops (criteres figes ; t au seuil du registre en information) :"
    )
    for v, st in (
        ("filtree", "2026-12-01"),
        ("minute", "2026-12-01"),
        ("minute_r1", "2026-12-01"),
        ("minute_r1_r4", "2026-12-01"),
        ("minute_r1_r7c", "2026-12-01"),
        ("minute_r1_r4_zonestops", "2026-12-02"),
    ):
        x = c[(c.version == v) & (c.date >= st)].sort_values(
            ["date", "sortie", "entree"]
        )
        out = []
        for n in (30, 100):
            if len(x) < n:
                out.append(f"{n} trades : pas atteint ({len(x)})")
                continue
            xn = x.iloc[:n]
            D, H = xn.iloc[-1].date, xn.iloc[-1].sortie
            b = c[
                (c.version == "base")
                & (c.date >= st)
                & ((c.date < D) | ((c.date == D) & (c.sortie <= H)))
            ]
            tot, bt = xn.net_1pt.sum(), b.net_1pt.sum()
            if n == 30:
                res = "prometteuse" if tot > 0 and tot >= bt else "REJETEE"
                out.append(
                    f"30e le {D} {H} : {tot:+.1f} contre base {bt:+.1f} -> {res}"
                )
            else:
                t = t_stat(xn.net_1pt)
                res = "RETENUE" if tot > 0 and tot > bt and t >= 2 else "REJETEE"
                out.append(
                    f"100e le {D} {H} : {tot:+.1f} contre base {bt:+.1f}, t {t:.2f} -> {res}"
                    f" (au seuil {seuil:g} : {'retenue' if res == 'RETENUE' and t >= seuil else 'non'})"
                )
        print(f"  {v:24} " + " | ".join(out))


if __name__ == "__main__":
    main()
    jalons()
