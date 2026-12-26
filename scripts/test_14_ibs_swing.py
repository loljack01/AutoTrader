"""Test 14 (B1, fiche validee par l'utilisateur le 29/11/2026 : « Cas 2 et OK ») : swing « force de la
bougie » (IBS) en calls sur les 10 indices cash. Fiche : docs/test_14_ibs_swing_fige_2026-11-29.md.

FIGE AVANT TOUT CALCUL (regle 39 : hors limite de novembre, comme les tests 12 et 13).

Regle :
- Donnees : barres journalieres des 10 indices cash du swing en cache (depuis 2011), signaux des que la
  SMA200 existe, jusqu'au vendredi 27/11/2026 inclus.
- Signal a la cloture du jour i : cloture > SMA200 ET IBS = (cloture - plus bas) / (plus haut - plus bas)
  < 0,2 (journee sans amplitude : pas de signal).
- Entree a la cloture du jour i.
- Stop : 2,5 x ATR(14) journalier (Wilder, comme le swing) sous l'entree, teste sur le plus bas de chaque
  jour suivant ; une ouverture sous le stop fait sortir a l'ouverture.
- Sortie : premiere cloture j > plus haut du jour j-1, ou au plus tard a la cloture du 5e jour (j = i + 5).
  Le stop est teste avant la sortie de cloture le meme jour.
- Positions : une par indice ; 5 au plus en tout ; si plus de signaux que de places, priorite a l'IBS le
  plus bas. Une place se libere a la cloture du jour de sortie (une nouvelle entree peut s'y faire).
- R = distance du stop. Frais aller-retour : 0,05 % du prix d'entree (base du verdict) et 0,10 % (info).
Verdict : < 30 trades non concluant ; total > 0 et t >= 3,25 retenue pour un suivi en avant sans argent ;
total > 0 et 2 <= t < 3,25 prometteuse (decision de l'utilisateur un dimanche) ; sinon rejetee.
Informations : 0,10 %, par indice, deux moities (coupure 2019), 12 derniers mois, recouvrement avec le
signal RSI(2) < 10 du swing. Aucun argent reel.

Usage : python3 -W ignore scripts/test_14_ibs_swing.py
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

IBS_MAX = 0.2
STOP_ATR = 2.5
MAX_DAYS = 5
MAX_POS = 5
COSTS = (0.0005, 0.0010)
LAST_DAY = pd.Timestamp("2026-11-27").date()
SPLIT = pd.Timestamp("2019-01-01", tz="UTC")
THRESH = 3.25
OUT = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "backtests"
    / "test_14_ibs_swing_trades.csv"
)


def prepare(d):
    d = d.copy()
    rng = d.High - d.Low
    d["ibs"] = np.where(rng > 0, (d.Close - d.Low) / rng.replace(0, np.nan), np.nan)
    d["sig"] = (d.Close > d.sma200) & (d.ibs < IBS_MAX)
    return d


def exit_trade(d, i):
    o, h, l, c, atr = (d[k].to_numpy() for k in ("Open", "High", "Low", "Close", "atr"))
    entry, risk = c[i], STOP_ATR * atr[i]
    stop = entry - risk
    last = i + MAX_DAYS
    if last > len(c) - 1:
        return None, None, risk, None
    for j in range(i + 1, last + 1):
        if l[j] <= stop:
            return j, (o[j] if o[j] <= stop else stop), risk, "stop"
        if c[j] > h[j - 1]:
            return j, c[j], risk, "cloture > plus haut veille"
    return last, c[last], risk, "5e jour"


def simulate(data, names):
    days = sorted(set().union(*[set(d.index) for d in data.values()]))
    open_until, rows = {}, []
    for day in days:
        if day.date() > LAST_DAY:
            break
        for s in [s for s, ex in open_until.items() if ex <= day]:
            del open_until[s]
        cands = []
        for s, d in data.items():
            if s in open_until or day not in d.index:
                continue
            i = d.index.get_loc(day)
            if bool(d.sig.iloc[i]):
                cands.append((d.ibs.iloc[i], s, i))
        for ibs, s, i in sorted(cands)[: max(0, MAX_POS - len(open_until))]:
            d = data[s]
            j, px, risk, why = exit_trade(d, i)
            if j is None or not risk > 0:
                continue
            if d.index[j].date() > LAST_DAY:
                continue  # trade not closed within the judged period
            open_until[s] = d.index[j]
            rows.append(
                {
                    "indice": names[s],
                    "entree": d.index[i].date(),
                    "sortie": d.index[j].date(),
                    "prix_entree": d.Close.iloc[i],
                    "prix_sortie": px,
                    "ibs": round(ibs, 3),
                    "rsi2": round(d.rsi2.iloc[i], 1),
                    "raison": why,
                    "move_r": (px - d.Close.iloc[i]) / risk,
                    "cost_frac": d.Close.iloc[i] / risk,
                }
            )
    return pd.DataFrame(rows)


def main():
    from test_swing_rsi2 import INDICES, load

    data = {s: prepare(load(s)) for s in INDICES}
    t = simulate(data, INDICES)
    for k, c in (("r_005", COSTS[0]), ("r_010", COSTS[1])):
        t[k] = t.move_r - c * t.cost_frac
    t.to_csv(OUT, index=False)
    r = t.r_005.to_numpy()
    n = len(r)
    t_stat = r.mean() / r.std(ddof=1) * np.sqrt(n) if n > 1 else float("nan")
    cum = np.cumsum(r)
    dd = (cum - np.maximum.accumulate(cum)).min() if n else 0
    print(
        f"Test 14 (IBS < {IBS_MAX}), 10 indices cash, {t.entree.min()} au {t.sortie.max()} : {n} trades, "
        f"{(r > 0).mean():.0%} gagnants, net {r.sum():+.2f}R a 0,05 % ({r.mean():+.3f}R/trade), "
        f"{t.r_010.sum():+.2f}R a 0,10 %, t {t_stat:.2f}, pire ecart {dd:+.2f}R"
    )
    ent = pd.to_datetime(t.entree)
    print(
        f"  moities : avant 2019 {t.r_005[ent < '2019-01-01'].sum():+.2f}R | depuis {t.r_005[ent >= '2019-01-01'].sum():+.2f}R"
        f" | 12 derniers mois {t.r_005[ent >= pd.Timestamp(LAST_DAY) - pd.Timedelta(days=365)].sum():+.2f}R "
        f"({(ent >= pd.Timestamp(LAST_DAY) - pd.Timedelta(days=365)).sum()} trades)"
    )
    for name, g in t.groupby("indice"):
        print(f"  {name:14s} {len(g):4d} trades, net {g.r_005.sum():+7.2f}R")
    ov = (t.rsi2 < 10).sum()
    print(
        f"  recouvrement avec le swing RSI(2) < 10 le meme jour : {ov} trades ({ov / n:.0%}), "
        f"net {t.r_005[t.rsi2 < 10].sum():+.2f}R ; sans recouvrement : {t.r_005[t.rsi2 >= 10].sum():+.2f}R"
    )
    print(
        "  sorties : "
        + ", ".join(f"{k} {v}" for k, v in t.raison.value_counts().items())
    )
    if n < 30:
        verdict = "NON CONCLUANT (moins de 30 trades)"
    elif r.sum() > 0 and t_stat >= THRESH:
        verdict = "RETENUE pour un suivi en avant sans argent"
    elif r.sum() > 0 and t_stat >= 2.0:
        verdict = "PROMETTEUSE, NON PROUVEE (t entre 2 et 3,25) : decision de l'utilisateur un dimanche"
    else:
        verdict = "REJETEE"
    print(f"VERDICT (fixe avant calcul) : {verdict}")


if __name__ == "__main__":
    main()
