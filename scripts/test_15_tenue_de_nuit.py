"""Test 15 (B2, fiche validee par l'utilisateur le 29/11/2026 : « Cas 2, OK, pas de courtage ») : tenue de
nuit (cloture -> ouverture suivante) sur les 10 indices cash. Fiche : docs/test_15_tenue_de_nuit_fige_2026-11-29.md.

FIGE AVANT TOUT CALCUL (regle 40 : hors limite de novembre, comme les tests 12 a 14).

Regle :
- Donnees : barres journalieres des 10 indices cash du swing en cache (depuis 2011), jusqu'a l'ouverture
  du vendredi 27/11/2026 inclus (derniere nuit : 26/11 -> 27/11).
- Chaque soir ou la cloture est au-dessus de la SMA200 : achat a la cloture, revente a l'ouverture de la
  seance suivante (week-ends et jours feries compris dans la nuit).
- Rendement d'une nuit = ouverture suivante / cloture - 1 ; frais 0,02 % par nuit (base du verdict, ecart
  achat-vente de 0,01 EUR par turbo + financement, pas de courtage), 0,05 % pour information.
- Une position par indice ; tous les indices eligibles sont tenus ensemble.
- Mesure : rendement en % de l'indice. Les nuits des differents indices sont correlees : le t est calcule
  sur la serie quotidienne du rendement net MOYEN des indices tenus chaque nuit (portefeuille a parts
  egales), pas sur les nuits mises bout a bout.
Verdict : moins de 30 nuits de portefeuille : non concluant ; moyenne nette > 0 et t >= 3,25 : retenue pour
un suivi en avant sans argent ; moyenne > 0 et 2 <= t < 3,25 : prometteuse (decision de l'utilisateur un
dimanche) ; sinon rejetee. Informations : 0,05 %, par indice, deux moities (coupure 2019), 12 derniers mois,
t sur les nuits mises bout a bout. Aucun argent reel.

Usage : python3 -W ignore scripts/test_15_tenue_de_nuit.py
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

COSTS = (0.0002, 0.0005)
LAST_OPEN = pd.Timestamp("2026-11-27").date()
THRESH = 3.25
OUT = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "backtests"
    / "test_15_tenue_de_nuit_nuits.csv"
)


def nights(d):
    """One row per eligible night of one index: entry close date, next open date, gross return."""
    d = d[d.index.date <= LAST_OPEN]
    nxt_open = d.Open.shift(-1)
    nxt_day = pd.Series(d.index, index=d.index).shift(-1)
    ok = (d.Close > d.sma200) & nxt_open.notna() & d.sma200.notna()
    out = pd.DataFrame(
        {
            "soir": d.index[ok].date,
            "matin": [x.date() for x in nxt_day[ok]],
            "brut": (nxt_open[ok] / d.Close[ok] - 1).to_numpy(),
        }
    )
    return out


def tstat(x):
    x = np.asarray(x, dtype=float)
    return x.mean() / x.std(ddof=1) * np.sqrt(len(x)) if len(x) > 1 else float("nan")


def main():
    from test_swing_rsi2 import INDICES, load

    rows = []
    for s, name in INDICES.items():
        rows.append(nights(load(s)).assign(indice=name))
    t = pd.concat(rows, ignore_index=True)
    for k, c in (("net_002", COSTS[0]), ("net_005", COSTS[1])):
        t[k] = t.brut - c
    t.to_csv(OUT, index=False)
    port = t.groupby("soir")[["brut", "net_002", "net_005"]].mean()
    p = port.net_002.to_numpy()
    n = len(p)
    ts = tstat(p)
    cum = np.cumsum(p)
    dd = (cum - np.maximum.accumulate(cum)).min()
    print(
        f"Test 15 tenue de nuit, 10 indices cash au-dessus de la SMA200, {port.index.min()} au {t.matin.max()} : "
        f"{n} nuits de portefeuille ({len(t)} nuits d'indice)"
    )
    print(
        f"  portefeuille : moyenne nette {p.mean() * 100:+.4f} %/nuit a 0,02 % (brut {port.brut.mean() * 100:+.4f} %, "
        f"a 0,05 % {port.net_005.mean() * 100:+.4f} %), somme {p.sum() * 100:+.1f} %, t {ts:.2f}, pire ecart "
        f"{dd * 100:+.1f} %, nuits positives {(p > 0).mean():.0%}"
    )
    idx = pd.to_datetime(pd.Series(port.index))
    a, b = p[(idx < "2019-01-01").to_numpy()], p[(idx >= "2019-01-01").to_numpy()]
    last = p[(idx >= pd.Timestamp(LAST_OPEN) - pd.Timedelta(days=365)).to_numpy()]
    print(
        f"  moities : avant 2019 {a.mean() * 100:+.4f} %/nuit (t {tstat(a):.2f}) | depuis {b.mean() * 100:+.4f} %/nuit "
        f"(t {tstat(b):.2f}) | 12 derniers mois {last.mean() * 100:+.4f} %/nuit ({len(last)} nuits)"
    )
    print(
        f"  (information) t sur les {len(t)} nuits d'indice mises bout a bout : {tstat(t.net_002):.2f}"
    )
    for name, g in t.groupby("indice"):
        print(
            f"  {name:14s} {len(g):5d} nuits, brut {g.brut.mean() * 100:+.4f} %/nuit, net 0,02 % "
            f"{g.net_002.mean() * 100:+.4f} %, t {tstat(g.net_002):.2f}"
        )
    if n < 30:
        verdict = "NON CONCLUANT (moins de 30 nuits)"
    elif p.mean() > 0 and ts >= THRESH:
        verdict = "RETENUE pour un suivi en avant sans argent"
    elif p.mean() > 0 and ts >= 2.0:
        verdict = "PROMETTEUSE, NON PROUVEE (t entre 2 et 3,25) : decision de l'utilisateur un dimanche"
    else:
        verdict = "REJETEE"
    print(f"VERDICT (fixe avant calcul) : {verdict}")


if __name__ == "__main__":
    main()
