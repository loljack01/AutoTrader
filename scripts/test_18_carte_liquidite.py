"""Test 18 (fige le 12/12/2026, docs/test_18_carte_liquidite_fige_2026-12-12.md).

Carte de liquidite automatique du FCE1! (niveaux et zones de stops) calculee avec les seules seances J-1 et J-2,
puis rejeu de zonestops (mesure principale), de la presentee (minute + R1 + R4) et de la V2 avec cette carte, par
l'outil scripts/rejeu_fce1.py inchange (seules les fonctions qui lisent les niveaux sont remplacees).

Usage :
  python3 -W ignore scripts/test_18_carte_liquidite.py --verifier            # controle sur barres fictives
  python3 -W ignore scripts/test_18_carte_liquidite.py DEBUT FIN [--json f]  # rejeu des seances DEBUT..FIN
"""

import io
import json
import sys
import contextlib
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT))

EGAL = 2.0  # point 3 : sommets (creux) egaux a 2 points ou moins
FUSION = 3.0  # point 5
BORD = 1.0  # point 6 : zone du niveau +/- 1 point
ROND = 100  # point 4
ROND_MARGE = 0.01  # point 4 : +/- 1 % autour des extremes de J-2/J-1
GARDE = 0.015  # point 7 : niveaux a +/- 1,5 % de la derniere cotation
STOP_PRES, STOP_LOIN = 0.5, 5.0  # point 8
ROND_STOP = 2.0  # point 8
SECOURS_N = 20  # point 10
ECHEANCES = ("2026-09-18", "2026-10-16", "2026-11-20")


def sessions(m):
    s = m[(m.index.hour >= 8) & (m.index.hour < 22)]
    return s, sorted({d for d in s.index.date})


def pivots15(b):
    """Sommets et creux 15m confirmes par 2 bougies finies de chaque cote, dans une meme seance."""
    hs, ls = [], []
    for _, g in b.groupby(b.index.date):
        H, L = g.High.to_numpy(), g.Low.to_numpy()
        for j in range(2, len(g) - 2):
            if H[j] >= max(H[j - 2], H[j - 1], H[j + 1], H[j + 2]):
                hs.append(float(H[j]))
            if L[j] <= min(L[j - 2], L[j - 1], L[j + 1], L[j + 2]):
                ls.append(float(L[j]))
    return hs, ls


def groupes_egaux(vals):
    out, g = [], []
    for v in sorted(vals):
        if g and v - g[0] > EGAL:
            if len(g) >= 2:
                out.append(g)
            g = []
        g.append(v)
    if len(g) >= 2:
        out.append(g)
    return out


def carte(s, jours, day):
    """Carte pour la seance `day` (str AAAA-MM-JJ) a partir des seances anterieures seulement."""
    d = pd.Timestamp(day).date()
    prev = [x for x in jours if x < d]
    if len(prev) < 2:
        return None
    j2, j1 = prev[-2], prev[-1]
    past = s[(s.index.date == j1) | (s.index.date == j2)]
    b = (
        past.resample("15min")
        .agg({"Open": "first", "High": "max", "Low": "min", "Close": "last"})
        .dropna()
    )
    last = float(s[s.index.date == j1].Close.iloc[-1])
    items = []  # (lo, hi, sorte) sorte : 'haut' (sommet), 'bas' (creux), 'rond'
    for dd in (j1, j2):
        g = s[s.index.date == dd]
        items.append((float(g.High.max()) - BORD, float(g.High.max()) + BORD, "haut"))
        items.append((float(g.Low.min()) - BORD, float(g.Low.min()) + BORD, "bas"))
    hs, ls = pivots15(b)
    for grp in groupes_egaux(hs):
        items.append((min(grp) - BORD, max(grp) + BORD, "haut"))
    for grp in groupes_egaux(ls):
        items.append((min(grp) - BORD, max(grp) + BORD, "bas"))
    lo_all, hi_all = float(past.Low.min()) * (1 - ROND_MARGE), float(
        past.High.max()
    ) * (1 + ROND_MARGE)
    for n in range(int(np.ceil(lo_all / ROND)) * ROND, int(hi_all) + 1, ROND):
        items.append((n - BORD, n + BORD, "rond"))
    # point 5 : fusion des niveaux dont les centres sont a 3 points ou moins
    items.sort(key=lambda z: (z[0] + z[1]) / 2)
    fus = []
    for lo, hi, k in items:
        c = (lo + hi) / 2
        if fus and c - fus[-1]["c"] <= FUSION:
            f = fus[-1]
            f["lo"], f["hi"], f["k"] = min(f["lo"], lo), max(f["hi"], hi), f["k"] | {k}
            f["c"] = (f["lo"] + f["hi"]) / 2
        else:
            fus.append({"lo": lo, "hi": hi, "k": {k}, "c": c})
    zones, stops = [], []
    for f in fus:
        if abs(f["c"] - last) > GARDE * last:
            continue
        zones.append((round(f["lo"], 2), round(f["hi"], 2)))
        res = f["c"] > last
        if f["k"] & {"haut", "bas"}:
            if res:
                stops.append(
                    (
                        round(f["hi"] + STOP_PRES, 2),
                        round(f["hi"] + STOP_LOIN, 2),
                        "haut",
                    )
                )
            else:
                stops.append(
                    (
                        round(f["lo"] - STOP_LOIN, 2),
                        round(f["lo"] - STOP_PRES, 2),
                        "bas",
                    )
                )
        if "rond" in f["k"]:
            n = round(f["c"] / ROND) * ROND
            stops.append((n - ROND_STOP, n + ROND_STOP, "haut" if res else "bas"))
    old = [x for x in jours if x < d][-SECOURS_N:]
    o = s[s.index.date >= old[0]]
    o = o[o.index.date < d]
    multi = [
        (float(o.High.max()) - BORD, float(o.High.max()) + BORD),
        (float(o.Low.min()) - BORD, float(o.Low.min()) + BORD),
    ]
    ech = any(
        str(j2) <= e < day for e in ECHEANCES
    )  # une echeance tombe sur J-2 ou J-1 : carte a cheval
    return dict(
        jour=day,
        j1=str(j1),
        j2=str(j2),
        derniere=last,
        zones=sorted(set(zones)),
        stops=stops,
        multi=multi,
        echeance=ech,
    )


def rejouer(m, day, c, annonces):
    import rejeu_fce1 as R

    R.zones_for = lambda dd: (c["zones"], c["multi"], [])
    R.stop_zones_for = lambda dd, with_dir=False: [
        (a, b, k) if with_dir else (a, b) for a, b, k in c["stops"]
    ]
    d = m[
        (m.index.date == pd.Timestamp(day).date())
        & (m.index.hour >= 8)
        & (m.index.hour < 22)
    ]
    zday, zmulti, piv = R.zones_for(day)
    sz, sd = R.stop_zones_for(day), R.stop_zones_for(day, with_dir=True)
    out = {}
    with contextlib.redirect_stdout(io.StringIO()):
        out["presentee"] = R.simulate(
            d, zday, zmulti, piv, False, annonces, False, minute=True, r1=True, r4=True
        )[0]
        out["zonestops"] = R.simulate(
            d,
            zday,
            zmulti,
            piv,
            False,
            annonces,
            False,
            minute=True,
            r1=True,
            r4=True,
            cand="zonestops",
            szones=sz,
        )[0]
        out["v2"] = R.simulate(
            d,
            zday,
            zmulti,
            piv,
            False,
            annonces,
            False,
            minute=True,
            r1=True,
            r4=True,
            cand="v2",
            szones=sz,
            sdir=sd,
        )[0]
    return out


def verifier():
    """Controle sur deux seances fictives : extremes, sommets egaux, chiffres ronds et zones de stops attendus."""
    idx = pd.date_range(
        "2030-01-07 08:00", "2030-01-07 21:59", freq="1min", tz="Europe/Paris"
    )
    idx = idx.append(
        pd.date_range(
            "2030-01-08 08:00", "2030-01-08 21:59", freq="1min", tz="Europe/Paris"
        )
    )
    idx = idx.append(
        pd.date_range(
            "2030-01-09 08:00", "2030-01-09 21:59", freq="1min", tz="Europe/Paris"
        )
    )
    n = len(idx)
    base = np.full(n, 8050.0)
    df = pd.DataFrame(
        {"Open": base, "High": base + 1, "Low": base - 1, "Close": base, "Volume": 1.0},
        index=idx,
    )
    # deux sommets egaux (8070 et 8071) le 07 a 10h et le 08 a 14h ; plus bas 8000 le 08 a 16h
    for t, h in (("2030-01-07 10:07", 8070.0), ("2030-01-08 14:07", 8071.0)):
        df.loc[pd.Timestamp(t, tz="Europe/Paris"), "High"] = h
    df.loc[pd.Timestamp("2030-01-08 16:07", tz="Europe/Paris"), "Low"] = 8000.0
    s, jours = sessions(df)
    c = carte(s, jours, "2030-01-09")
    zc = [((a + b) / 2) for a, b in c["zones"]]
    assert any(abs(z - 8070.5) < 0.01 for z in zc), c[
        "zones"
    ]  # sommets egaux 8070/8071 et plus hauts fusionnes (8069-8072)
    assert any(abs(z - 8000) < 0.01 for z in zc), c[
        "zones"
    ]  # plus bas + chiffre rond 8000 fusionnes
    assert any(
        a == 8072 + STOP_PRES and b == 8072 + STOP_LOIN and k == "haut"
        for a, b, k in c["stops"]
    ), c[
        "stops"
    ]  # zone 8069-8072
    assert any(k == "bas" and b == 7999 - STOP_PRES for a, b, k in c["stops"]), c[
        "stops"
    ]
    assert any((a, b) == (7998.0, 8002.0) for a, b, k in c["stops"]), c["stops"]
    assert (
        c["derniere"] == 8050.0 and c["j1"] == "2030-01-08" and c["j2"] == "2030-01-07"
    )
    print("Verification sur barres fictives : OK")
    print(
        json.dumps({k: v for k, v in c.items() if k in ("zones", "stops")}, default=str)
    )


def main():
    args = sys.argv[1:]
    if "--verifier" in args:
        verifier()
        return
    from data import cache

    m = cache.load("FCE1!", "1m")
    m.index = m.index.tz_convert("Europe/Paris")
    s, jours = sessions(m)
    debut, fin = args[0], args[1]
    ann = {}
    if "--annonces" in args:
        ann = json.load(open(args[args.index("--annonces") + 1]))
    res = []
    for d in jours:
        day = str(d)
        if not (debut <= day <= fin):
            continue
        c = carte(s, jours, day)
        if c is None:
            continue
        t = rejouer(m, day, c, ann.get(day, []))
        res.append(
            dict(
                carte=c,
                trades={
                    k: [
                        {
                            kk: (float(vv) if hasattr(vv, "item") else vv)
                            for kk, vv in x.items()
                        }
                        for x in v
                    ]
                    for k, v in t.items()
                },
            )
        )
        line = " | ".join(
            f"{k} {len(v)}/{sum(x['brut'] - 1 for x in v):+.1f}" for k, v in t.items()
        )
        print(
            f"{day} niveaux {len(c['zones'])} zones de stops {len(c['stops'])}{' ECHEANCE' if c['echeance'] else ''} | {line}"
        )
    if "--json" in args:
        json.dump(res, open(args[args.index("--json") + 1], "w"), default=str)


if __name__ == "__main__":
    main()
