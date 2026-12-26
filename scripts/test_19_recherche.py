"""Test 19 (fige le 13/12/2026, docs/test_19_recherche_automatique_fige_2026-12-13.md).

Recherche automatique encadree sur le FCE1! en 15 minutes : regression logistique L2 (numpy), 8 configurations
(horizon H 4 ou 8 bougies, seuil S 0,55 ou 0,60, avec ou sans marches voisins), validation glissante mensuelle
(aout a decembre 2026), test de White (reality check) par reechantillonnage par blocs de seances.

Usage :
  python3 -W ignore scripts/test_19_recherche.py --verifier     # controle sur donnees fabriquees
  python3 -W ignore scripts/test_19_recherche.py --recherche [--json f]
"""

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
TZ = "Europe/Paris"
VOISINS = ("FDAX1!", "FESX1!", "ES1!", "NQ1!")
MOIS = ("2026-08", "2026-09", "2026-10", "2026-11", "2026-12")
FIN = "2026-12-11"
CONFIGS = [(h, s, v) for h in (4, 8) for s in (0.55, 0.60) for v in (False, True)]
C_L2 = 1.0
STOP_ATR = 1.5
MIN_APPR = 1000  # amendement avant calcul : un mois n'est predit que si l'apprentissage a au moins 1000 lignes
N_BOOT, BLOC = 1000, 5


# ---------------------------------------------------------------- donnees et variables
def charger():
    from data import cache

    out = {}
    for s in ("FCE1!",) + VOISINS:
        b = cache.load(s, "15m")
        b.index = b.index.tz_convert(TZ)
        out[s] = b[b.index.date <= pd.Timestamp(FIN).date()]
    return out


def troisieme_vendredi(d):
    d = pd.Timestamp(d)
    return d.weekday() == 4 and 15 <= d.day <= 21


def variables(f, voisins):
    """f : bougies 15m du FCE1 (index = debut de bougie, heure de Paris). Retourne (X_base, X_voisins, info)."""
    f = f[(f.index.hour >= 8) & (f.index.hour < 22)].copy()
    f["jour"] = f.index.date
    n_j = f.groupby("jour").Close.transform("size")
    f = f[
        (n_j >= 50) & ~pd.Series([troisieme_vendredi(d) for d in f.jour], index=f.index)
    ]
    rng = f.High - f.Low
    atr = rng.rolling(14).mean()
    j = f.groupby("jour")
    # veille (seance complete precedente)
    jours = sorted(f.jour.unique())
    ag = j.agg(
        h=("High", "max"), l=("Low", "min"), c=("Close", "last"), o=("Open", "first")
    )
    ag["rng"] = ag.h - ag.l
    prev = ag.shift(1)
    prev["rng_moy"] = ag.rng.rolling(20).mean().shift(1)
    P = prev.reindex(f.jour.values)
    P.index = f.index
    atr_j = (
        atr.groupby(f.jour).mean().rolling(20).mean().shift(1).reindex(f.jour.values)
    )
    atr_j.index = f.index
    minutes = (f.index.hour - 8) * 60 + f.index.minute + 15
    X = pd.DataFrame(index=f.index)
    X["t_sin"], X["t_cos"] = np.sin(2 * np.pi * minutes / 840), np.cos(
        2 * np.pi * minutes / 840
    )
    X["avant9"] = (f.index.hour < 9).astype(float)
    X["us_ouv"] = ((f.index.hour == 15) & (f.index.minute >= 30)).astype(float)
    for k in range(5):
        X[f"jour{k}"] = (f.index.weekday == k).astype(float)
    # semaine d'echeance : la semaine (lundi-vendredi) qui contient le troisieme vendredi du mois
    X["sem_ech"] = [
        float(
            15
            <= (pd.Timestamp(d) + pd.Timedelta(days=4 - pd.Timestamp(d).weekday())).day
            <= 21
        )
        for d in f.jour
    ]
    for n in (1, 4, 16):
        X[f"ret{n}"] = (f.Close - f.Close.shift(n)) / atr
    X["gap"] = (j.Open.transform("first") - P.c) / atr
    hi, lo = j.High.cummax(), j.Low.cummin()
    X["place"] = ((f.Close - lo) / (hi - lo).replace(0, np.nan)).fillna(0.5)
    tp = (f.High + f.Low + f.Close) / 3
    vw = (tp * f.Volume).groupby(f.jour).cumsum() / f.Volume.groupby(
        f.jour
    ).cumsum().replace(0, np.nan)
    X["vwap"] = (f.Close - vw) / atr
    X["d_hveille"], X["d_lveille"], X["d_cveille"] = (
        (f.Close - P.h) / atr,
        (f.Close - P.l) / atr,
        (f.Close - P.c) / atr,
    )
    X["vol_regime"] = atr / atr_j
    X["rng_veille"] = P.rng / P.rng_moy
    X["volume"] = f.Volume / f.Volume.rolling(20).mean().shift(1)
    d = f.Close.diff()
    up, dn = (
        d.clip(lower=0).ewm(alpha=1 / 14, adjust=False).mean(),
        (-d.clip(upper=0)).ewm(alpha=1 / 14, adjust=False).mean(),
    )
    X["rsi"] = 100 - 100 / (1 + up / dn)
    macd = (
        f.Close.ewm(span=12, adjust=False).mean()
        - f.Close.ewm(span=26, adjust=False).mean()
    )
    X["macd_h"] = (macd - macd.ewm(span=9, adjust=False).mean()) / atr
    V = pd.DataFrame(index=f.index)
    for s, b in voisins.items():
        c = b.Close.reindex(
            f.index
        )  # meme heure de debut de bougie ; manquant si absent (pas de remplissage)
        V[f"{s}_r1"] = c.pct_change(1, fill_method=None) * 1e4
        V[f"{s}_r4"] = c.pct_change(4, fill_method=None) * 1e4
    if "FESX1!" in voisins:
        V["ecart_fesx4"] = f.Close.pct_change(4) * 1e4 - V["FESX1!_r4"]
    X = X.replace([np.inf, -np.inf], np.nan)
    V = V.replace([np.inf, -np.inf], np.nan)
    return f, X, V, atr


# ---------------------------------------------------------------- modele
def logistique(Xa, y, C=C_L2, it=50):
    """Regression logistique L2 par Newton (IRLS). Xa sans constante ; retourne (w, b)."""
    n, k = Xa.shape
    A = np.hstack([Xa, np.ones((n, 1))])
    w = np.zeros(k + 1)
    reg = np.eye(k + 1) / C
    reg[-1, -1] = 0.0
    for _ in range(it):
        p = 1 / (1 + np.exp(-np.clip(A @ w, -30, 30)))
        g = A.T @ (p - y) + reg @ w
        H = (A * (p * (1 - p))[:, None]).T @ A + reg
        step = np.linalg.solve(H, g)
        w -= step
        if np.abs(step).max() < 1e-8:
            break
    return w[:-1], w[-1]


def cible(f, H):
    """Mouvement de l'ouverture de la bougie suivante a la cloture H bougies plus loin, dans la meme seance."""
    o1 = f.Open.groupby(f.jour).shift(-1)
    cH = f.Close.groupby(f.jour).shift(-H)
    mv = cH - o1
    y = pd.Series(np.where(mv > 1, 1.0, np.where(mv < -1, 0.0, np.nan)), index=f.index)
    return y, f.index.to_series().groupby(f.jour).shift(-H)


# ---------------------------------------------------------------- trades
def trader(f, atr, proba, H, S):
    trades, libre = [], None
    idx = list(f.index)
    pos = {t: i for i, t in enumerate(idx)}
    for t, p in proba.items():
        if np.isnan(p):
            continue
        i = pos[t]
        if i + 1 >= len(idx) or f.jour.iloc[i + 1] != f.jour.iloc[i]:
            continue
        t1 = idx[i + 1]
        if libre is not None and t1 <= libre:
            continue
        hm = f"{t1:%H:%M}"
        if "15:30" <= hm < "15:45" or "17:15" <= hm < "17:45":
            continue
        sens = "call" if p >= S else "put" if p <= 1 - S else None
        if sens is None:
            continue
        e = f.Open.iloc[i + 1]
        st = (
            e - STOP_ATR * atr.iloc[i] if sens == "call" else e + STOP_ATR * atr.iloc[i]
        )
        sortie, raison, t_out = None, None, None
        for k in range(i + 1, min(i + 1 + H, len(idx))):
            if f.jour.iloc[k] != f.jour.iloc[i]:
                break
            if (sens == "call" and f.Low.iloc[k] <= st) or (
                sens == "put" and f.High.iloc[k] >= st
            ):
                sortie, raison, t_out = st, "stop", idx[k]
                break
            sortie, raison, t_out = (
                f.Close.iloc[k],
                "horizon" if k == i + H else "fin de seance",
                idx[k],
            )
        if sortie is None:
            continue
        pts = sortie - e if sens == "call" else e - sortie
        frais = 2.0 if t1.hour < 9 else 1.0
        trades.append(
            dict(
                jour=str(f.jour.iloc[i]),
                entree=hm,
                sens=sens,
                prix=float(e),
                sortie=float(sortie),
                raison=raison,
                net=float(pts - frais),
                proba=float(p),
            )
        )
        libre = t_out
    return trades


def glissante(f, X, V, atr, cfg, mois=MOIS):
    H, S, avec_v = cfg
    Z = pd.concat([X, V], axis=1) if avec_v else X
    y, t_fin = cible(f, H)
    tous = []
    for m in mois:
        debut = pd.Timestamp(m + "-01", tz=TZ)
        fin_m = debut + pd.offsets.MonthBegin(1)
        appr = Z.index < debut
        appr &= (
            (t_fin < debut).fillna(False).to_numpy()
        )  # cible connue avant le mois predit
        ok = Z.notna().all(axis=1) & y.notna()
        A = Z[appr & ok]
        if len(A) < MIN_APPR:
            continue
        mu, sd = A.mean(), A.std().replace(0, 1)
        w, b = logistique(((A - mu) / sd).to_numpy(), y[A.index].to_numpy())
        Pm = Z[(Z.index >= debut) & (Z.index < fin_m) & Z.notna().all(axis=1)]
        if Pm.empty:
            continue
        p = pd.Series(
            1 / (1 + np.exp(-(((Pm - mu) / sd).to_numpy() @ w + b))), index=Pm.index
        )
        fm = f[(f.index >= debut) & (f.index < fin_m)]
        tous += trader(fm, atr[fm.index], p, H, S)
    return tous


# ---------------------------------------------------------------- statistiques
def t_trade(v):
    v = np.asarray(v, float)
    return (
        float(v.mean() / (v.std(ddof=1) / np.sqrt(len(v))))
        if len(v) > 2 and v.std(ddof=1) > 0
        else float("nan")
    )


def white(series_par_config, jours, n_boot=N_BOOT, bloc=BLOC, graine=19):
    """Reality check de White : series = matrice jours x configs (net par jour, 0 sans trade)."""
    D = np.array([[s.get(j, 0.0) for s in series_par_config] for j in jours])
    n = len(D)
    moy = D.mean(axis=0)
    V = np.sqrt(n) * moy.max()
    rng = np.random.default_rng(graine)
    cpt = 0
    for _ in range(n_boot):
        idx = []
        while len(idx) < n:
            s = rng.integers(0, n)
            idx += [(s + k) % n for k in range(bloc)]
        Db = D[idx[:n]]
        Vb = np.sqrt(n) * (Db.mean(axis=0) - moy).max()
        cpt += Vb >= V
    return cpt / n_boot


def resume(trades):
    v = [x["net"] for x in trades]
    par_mois = {}
    for x in trades:
        par_mois.setdefault(x["jour"][:7], 0.0)
        par_mois[x["jour"][:7]] += x["net"]
    return dict(
        trades=len(v),
        gagnants=sum(1 for a in v if a > 0),
        net=round(sum(v), 2),
        t=round(t_trade(v), 2),
        par_mois={k: round(a, 2) for k, a in sorted(par_mois.items())},
    )


def recherche(data, mois=MOIS):
    f, X, V, atr = variables(data["FCE1!"], {s: data[s] for s in VOISINS if s in data})
    res = []
    for cfg in CONFIGS:
        tr = glissante(f, X, V, atr, cfg, mois)
        res.append(
            dict(
                config=dict(H=cfg[0], S=cfg[1], voisins=cfg[2]),
                resume=resume(tr),
                trades=tr,
            )
        )
    jours = sorted({str(d) for d in f.jour.unique() if str(d)[:7] in mois})
    series = []
    for r in res:
        s = {}
        for x in r["trades"]:
            s[x["jour"]] = s.get(x["jour"], 0.0) + x["net"]
        series.append(s)
    p = white(series, jours)
    best = max(res, key=lambda r: r["resume"]["net"])
    rb = best["resume"]
    mois_pos = sum(1 for m in mois if rb["par_mois"].get(m, 0) > 0)
    ok = (
        rb["trades"] >= 100
        and rb["net"] > 0
        and rb["t"] >= 2
        and p < 0.05
        and mois_pos >= 3
    )
    return dict(
        resultats=res,
        meilleure=best["config"],
        p_white=p,
        mois_positifs=mois_pos,
        phase1="REUSSIE" if ok else "REJETE",
        jours=len(jours),
    )


# ---------------------------------------------------------------- verification sur donnees fabriquees
def fabriquer(effet, graine=1):
    rng = np.random.default_rng(graine)
    jours = pd.bdate_range("2026-05-25", "2026-12-11")
    idx = []
    for d in jours:
        idx += list(
            pd.date_range(
                f"{d:%Y-%m-%d} 08:00", f"{d:%Y-%m-%d} 21:45", freq="15min", tz=TZ
            )
        )
    idx = pd.DatetimeIndex(idx)
    n = len(idx)
    dax = rng.normal(0, 8, n)  # rendement du DAX par bougie (points)
    bruit = rng.normal(0, 8, n)
    r = bruit + (
        effet * np.roll(dax, 1) if effet else 0
    )  # effet : le FCE suit le DAX de la bougie precedente
    c = 8000 + np.cumsum(r)
    o = np.r_[8000, c[:-1]]
    hi, lo = np.maximum(o, c) + rng.uniform(0, 3, n), np.minimum(o, c) - rng.uniform(
        0, 3, n
    )
    fce = pd.DataFrame(
        {
            "Open": o,
            "High": hi,
            "Low": lo,
            "Close": c,
            "Volume": rng.uniform(500, 1500, n),
        },
        index=idx,
    )
    dc = 24000 + np.cumsum(dax)
    out = {"FCE1!": fce}
    for s in VOISINS:
        out[s] = pd.DataFrame(
            {"Open": dc, "High": dc + 1, "Low": dc - 1, "Close": dc, "Volume": 1.0},
            index=idx,
        )
    return out


def verifier():
    # 1. sans effet : la phase de recherche ne doit pas reussir
    r0 = recherche(fabriquer(0.0))
    b0 = max(r0["resultats"], key=lambda r: r["resume"]["net"])
    print(
        "Hasard      :",
        r0["phase1"],
        "| p White",
        r0["p_white"],
        "| meilleure",
        b0["config"],
        b0["resume"]["net"],
        "t",
        b0["resume"]["t"],
    )
    # 2. avec un effet fort (le FCE suit le DAX de la bougie precedente) : les configurations avec voisins doivent gagner
    r1 = recherche(fabriquer(0.9))
    av = [r for r in r1["resultats"] if r["config"]["voisins"]]
    sv = [r for r in r1["resultats"] if not r["config"]["voisins"]]
    print(
        "Effet connu :",
        r1["phase1"],
        "| p White",
        r1["p_white"],
        "| avec voisins",
        [r["resume"]["net"] for r in av],
        "| sans voisins",
        [r["resume"]["net"] for r in sv],
    )
    assert r0["phase1"] == "REJETE", "le hasard ne doit pas passer"
    assert (
        r1["phase1"] == "REUSSIE" and r1["meilleure"]["voisins"]
    ), "l'effet connu doit etre retrouve"
    assert min(r["resume"]["net"] for r in av) > max(r["resume"]["net"] for r in sv)
    print("Verification sur donnees fabriquees : OK")


def main():
    a = sys.argv[1:]
    if "--verifier" in a:
        verifier()
        return
    if "--recherche" in a:
        r = recherche(charger())
        for x in r["resultats"]:
            print(x["config"], x["resume"])
        print(
            "meilleure",
            r["meilleure"],
            "| p White",
            r["p_white"],
            "| mois positifs",
            r["mois_positifs"],
            "| seances",
            r["jours"],
            "| PHASE 1 :",
            r["phase1"],
        )
        if "--json" in a:
            json.dump(r, open(a[a.index("--json") + 1], "w"), default=str)


if __name__ == "__main__":
    main()
