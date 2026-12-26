"""Test 20 (fige le 13/12/2026, docs/test_20_recherche_libre_fige_2026-12-13.md).

Recherche libre sur le passe (3 888 configurations, outil du test 19 reutilise sans changement), choix de 3 candidates
selon la regle figee, reapprentissage final jusqu'au 11/12 et enregistrement des candidates figees ; puis, chaque soir,
application en avant des candidates aux seances a partir du 14/12 (--avant).

Usage :
  python3 -W ignore scripts/test_20_recherche_libre.py --recherche
  python3 -W ignore scripts/test_20_recherche_libre.py --avant AAAA-MM-JJ     # une seance en avant (cache 1 minute)
"""

import csv
import itertools
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT))
import test_19_recherche as T  # noqa: E402

CANDIDATES = ROOT / "data" / "test20_candidates.json"
SUIVI = ROOT / "data" / "suivi_test20.csv"
DEBUT_AVANT = "2026-12-14"

TEMPS = [
    "t_sin",
    "t_cos",
    "avant9",
    "us_ouv",
    "jour0",
    "jour1",
    "jour2",
    "jour3",
    "jour4",
    "sem_ech",
]
MOUV = [
    "ret1",
    "ret4",
    "ret16",
    "gap",
    "place",
    "vwap",
    "d_hveille",
    "d_lveille",
    "d_cveille",
]
VOLI = ["vol_regime", "rng_veille", "volume", "rsi", "macd_h"]
GRILLE = dict(
    C=(0.1, 1.0, 10.0),
    H=(2, 4, 8, 16),
    S=(0.55, 0.60, 0.65),
    var=(
        "sauf_voisins",
        "toutes",
        "temps",
        "mouv_position",
        "vol_indic",
        "voisins_heure",
    ),
    stop=(1.0, 1.5, 2.5),
    sens=("deux", "calls", "puts"),
    avant9=("permis", "exclu"),
)


def colonnes(nom, X, V):
    if nom == "sauf_voisins":
        return list(X.columns)
    if nom == "toutes":
        return list(X.columns) + list(V.columns)
    if nom == "temps":
        return TEMPS
    if nom == "mouv_position":
        return MOUV
    if nom == "vol_indic":
        return VOLI
    return TEMPS + list(V.columns)


def predictions(f, Z, H, C):
    """Validation glissante mensuelle (meme logique que T.glissante) : probabilites des mois aout a decembre."""
    y, t_fin = T.cible(f, H)
    out = []
    for m in T.MOIS:
        debut = pd.Timestamp(m + "-01", tz=T.TZ)
        fin_m = debut + pd.offsets.MonthBegin(1)
        appr = (Z.index < debut) & (t_fin < debut).fillna(False).to_numpy()
        ok = Z.notna().all(axis=1) & y.notna()
        A = Z[appr & ok]
        if len(A) < T.MIN_APPR:
            continue
        mu, sd = A.mean(), A.std().replace(0, 1)
        w, b = T.logistique(((A - mu) / sd).to_numpy(), y[A.index].to_numpy(), C=C)
        Pm = Z[(Z.index >= debut) & (Z.index < fin_m) & Z.notna().all(axis=1)]
        if len(Pm):
            out.append(
                pd.Series(
                    1 / (1 + np.exp(-(((Pm - mu) / sd).to_numpy() @ w + b))),
                    index=Pm.index,
                )
            )
    return pd.concat(out) if out else pd.Series(dtype=float)


def filtrer(p, S, sens, avant9):
    p = p.copy()
    if sens == "calls":
        p[p <= 1 - S] = 0.5
    elif sens == "puts":
        p[p >= S] = 0.5
    if avant9 == "exclu":
        p[[(t + pd.Timedelta(minutes=15)).hour < 9 for t in p.index]] = np.nan
    return p


def trades_config(f, atr, p, H, S, stop, sens, avant9):
    T.STOP_ATR = stop
    pp = filtrer(p, S, sens, avant9)
    fm = f[(f.index >= pp.index.min())] if len(pp) else f.iloc[:0]
    return T.trader(fm, atr[fm.index], pp, H, S) if len(pp) else []


def recherche():
    data = T.charger()
    f, X, V, atr = T.variables(data["FCE1!"], {s: data[s] for s in T.VOISINS})
    res = []
    for C, H, var in itertools.product(GRILLE["C"], GRILLE["H"], GRILLE["var"]):
        Z = pd.concat([X, V], axis=1)[colonnes(var, X, V)]
        p = predictions(f, Z, H, C)
        for S, stop, sens, av in itertools.product(
            GRILLE["S"], GRILLE["stop"], GRILLE["sens"], GRILLE["avant9"]
        ):
            tr = trades_config(f, atr, p, H, S, stop, sens, av)
            v = [x["net"] for x in tr]
            mois = {}
            for x in tr:
                mois[x["jour"][:7]] = mois.get(x["jour"][:7], 0.0) + x["net"]
            res.append(
                dict(
                    C=C,
                    H=H,
                    var=var,
                    S=S,
                    stop=stop,
                    sens=sens,
                    avant9=av,
                    trades=len(v),
                    net=round(sum(v), 2),
                    t=round(T.t_trade(v), 2) if len(v) > 2 else None,
                    mois={k: round(a, 1) for k, a in sorted(mois.items())},
                )
            )
        print(f"C={C} H={H} {var} : fait", flush=True)
    return f, X, V, atr, data, res


def choisir(res):
    ok = sorted([r for r in res if r["trades"] >= 100], key=lambda r: -r["net"])
    note = ""
    if not any(r["net"] > 0 for r in ok):
        note = "aucune configuration avec 100 trades et un total positif : les 3 meilleures sont retenues quand meme"
    choix = []
    for r in ok:
        if all(r["H"] != c["H"] or r["var"] != c["var"] for c in choix):
            choix.append(r)
        if len(choix) == 3:
            break
    return choix, note


def figer(f, X, V, choix):
    out = []
    for r in choix:
        Z = pd.concat([X, V], axis=1)[colonnes(r["var"], X, V)]
        y, t_fin = T.cible(f, r["H"])
        fin = pd.Timestamp(T.FIN, tz=T.TZ) + pd.Timedelta(days=1)
        A = Z[
            (Z.index < fin)
            & (t_fin < fin).fillna(False).to_numpy()
            & Z.notna().all(axis=1)
            & y.notna()
        ]
        mu, sd = A.mean(), A.std().replace(0, 1)
        w, b = T.logistique(((A - mu) / sd).to_numpy(), y[A.index].to_numpy(), C=r["C"])
        out.append(
            dict(
                config={
                    k: r[k] for k in ("C", "H", "var", "S", "stop", "sens", "avant9")
                },
                recherche={k: r[k] for k in ("trades", "net", "t", "mois")},
                colonnes=list(Z.columns),
                moyennes=mu.tolist(),
                ecarts=sd.tolist(),
                poids=w.tolist(),
                constante=float(b),
                lignes_apprentissage=len(A),
            )
        )
    return out


def avant(jour):
    """Applique les candidates figees a une seance en avant (cache 15m du bilan de 22h15, complete par le 1 minute)."""
    from data import cache

    cand = json.load(open(CANDIDATES))["candidates"]
    data = {}
    for s in ("FCE1!",) + T.VOISINS:
        m = cache.load(s, "1m")
        m.index = m.index.tz_convert(T.TZ)
        m = m[m.index.date <= pd.Timestamp(jour).date()]
        b15 = cache.load(s, "15m")
        b15.index = b15.index.tz_convert(T.TZ)
        b15 = b15[b15.index.date <= pd.Timestamp(jour).date()]
        # cache 15m (mis a jour chaque soir par le bilan de 22h15) ; le 1 minute ne sert qu'a completer apres sa fin
        r = m[m.index > b15.index.max() + pd.Timedelta(minutes=14)]
        r = (
            r.resample("15min")
            .agg(
                {
                    "Open": "first",
                    "High": "max",
                    "Low": "min",
                    "Close": "last",
                    "Volume": "sum",
                }
            )
            .dropna()
        )
        data[s] = pd.concat([b15, r]) if len(r) else b15
    f, X, V, atr = T.variables(data["FCE1!"], {s: data[s] for s in T.VOISINS})
    lignes = []
    for i, c in enumerate(cand, 1):
        cf = c["config"]
        Z = pd.concat([X, V], axis=1)[c["colonnes"]]
        Zj = Z[(Z.index.date == pd.Timestamp(jour).date()) & Z.notna().all(axis=1)]
        if Zj.empty:
            continue
        mu, sd = pd.Series(c["moyennes"], index=c["colonnes"]), pd.Series(
            c["ecarts"], index=c["colonnes"]
        )
        p = pd.Series(
            1
            / (
                1
                + np.exp(
                    -(
                        ((Zj - mu) / sd).to_numpy() @ np.array(c["poids"])
                        + c["constante"]
                    )
                )
            ),
            index=Zj.index,
        )
        fj = f[f.index.date == pd.Timestamp(jour).date()]
        for x in trades_config(
            fj, atr[fj.index], p, cf["H"], cf["S"], cf["stop"], cf["sens"], cf["avant9"]
        ):
            lignes.append(
                dict(
                    date=jour,
                    candidate=i,
                    **{
                        k: x[k]
                        for k in ("entree", "sens", "prix", "sortie", "raison", "net")
                    },
                )
            )
    deja = set()
    if SUIVI.exists():
        deja = {r["date"] for r in csv.DictReader(open(SUIVI))}
    if jour in deja:
        sys.exit(f"{jour} deja enregistre dans {SUIVI.name}")
    neuf = not SUIVI.exists()
    with open(SUIVI, "a", newline="") as fh:
        w = csv.DictWriter(
            fh,
            fieldnames=[
                "date",
                "candidate",
                "entree",
                "sens",
                "prix",
                "sortie",
                "raison",
                "net",
            ],
            lineterminator="\n",
        )
        if neuf:
            w.writeheader()
        for l in lignes:
            w.writerow(l)
    print(
        f"{jour} : {len(lignes)} trades enregistres ;",
        ", ".join(
            f"candidate {i} {sum(l['net'] for l in lignes if l['candidate'] == i):+.1f}"
            for i in range(1, len(cand) + 1)
        ),
    )


def main():
    a = sys.argv[1:]
    if "--recherche" in a:
        f, X, V, atr, data, res = recherche()
        choix, note = choisir(res)
        cand = figer(f, X, V, choix)
        json.dump(
            dict(fige_le="2026-12-13", note=note, candidates=cand),
            open(CANDIDATES, "w"),
            indent=1,
        )
        json.dump(
            res, open(ROOT / "data" / "backtests" / "test20_recherche_toutes.json", "w")
        )
        pos = sum(1 for r in res if r["trades"] >= 100 and r["net"] > 0)
        print(
            f"configurations : {len(res)} ; avec 100 trades : {sum(1 for r in res if r['trades'] >= 100)} ; "
            f"dont positives : {pos}"
        )
        for c in cand:
            print("CANDIDATE", c["config"], c["recherche"])
        if note:
            print(note)
    elif "--avant" in a:
        avant(a[a.index("--avant") + 1])


if __name__ == "__main__":
    main()
