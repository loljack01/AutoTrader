"""Suivi des scenarios de l'analyste graphique (regle 102, decision de l'utilisateur du 22/12/2026, « Oui »).

Constat seulement (pas un test, regle 29) : chaque scenario donne par l'analyste est enregistre avec ses declencheurs
chiffres AVANT la suite de la seance, puis evalue le soir sur les barres 1 minute du FCE1!, a la cloture de la minute
(regle 43). Fichier : data/suivi_scenarios_analyste.csv.

Types :
- range   : reussi si aucune cloture de minute hors de [bas, haut] entre l'heure de l'avis et l'heure limite ;
- hausse  : declenche a la 1re cloture > declencheur (strict) ; objectifs atteints (plus haut des minutes suivantes)
            avant une cloture < invalidation ;
- baisse  : symetrique (cloture < declencheur ; objectifs atteints par le plus bas ; invalidation par cloture >).
Usage : python3 -W ignore scripts/scenarios_analyste.py --evaluer AAAA-MM-JJ   (ecrit les colonnes de resultat)
        python3 -W ignore scripts/scenarios_analyste.py --bilan                (taux par type et par avis qualitatif)
"""
import csv
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from data import cache  # noqa: E402

FICHIER = ROOT / "data" / "suivi_scenarios_analyste.csv"
COLS = ["date", "heure_avis", "scenario", "type", "bas", "haut", "declencheur", "objectifs", "invalidation",
        "heure_limite", "avis_qualitatif", "texte", "declenche", "heure_declenchement", "objectifs_atteints",
        "invalide", "resultat", "evalue_le"]


def barres(day):
    m = cache.load("FCE1!", "1m")
    m.index = m.index.tz_convert("Europe/Paris")
    return m[(m.index.date == pd.Timestamp(day).date()) & (m.index.hour >= 8) & (m.index.hour < 22)]


def evaluer_ligne(r, d):
    t0 = pd.Timestamp(f"{r['date']} {r['heure_avis']}", tz="Europe/Paris")
    fin = pd.Timestamp(f"{r['date']} {r['heure_limite'] or '22:00'}", tz="Europe/Paris")
    x = d[(d.index >= t0) & (d.index < fin)]
    if x.empty:
        return dict(resultat="pas de donnees")
    if r["type"] == "range":
        bas, haut = float(r["bas"]), float(r["haut"])
        dehors = x[(x.Close < bas) | (x.Close > haut)]
        if dehors.empty:
            return dict(declenche="-", heure_declenchement="-", objectifs_atteints="-", invalide="non",
                        resultat=f"reussi (range tenu jusqu'a {x.index[-1]:%H:%M})" if x.index[-1] >= fin - pd.Timedelta(minutes=2)
                        else f"en cours (tenu jusqu'a {x.index[-1]:%H:%M})")
        t = dehors.index[0]
        return dict(declenche="-", heure_declenchement=f"{t:%H:%M}", objectifs_atteints="-", invalide="oui",
                    resultat=f"rate (cloture {dehors.Close.iloc[0]:g} hors du range a {t:%H:%M})")
    haus = r["type"] == "hausse"
    dec, inv = float(r["declencheur"]), float(r["invalidation"])
    objs = [float(v) for v in str(r["objectifs"]).split("/") if v.strip()]
    trig = x[x.Close > dec] if haus else x[x.Close < dec]  # « au-dessus de » / « sous » : stricts
    if trig.empty:
        return dict(declenche="non", heure_declenchement="-", objectifs_atteints="0", invalide="-",
                    resultat="non declenche")
    t = trig.index[0]
    y = x[x.index > t]
    atteints, invalide, h_inv = [], "non", None
    for ts, b in y.iterrows():
        if (haus and b.Close < inv) or (not haus and b.Close > inv):
            invalide, h_inv = "oui", ts
            break
        for o in objs:
            if o not in atteints and ((haus and b.High >= o) or (not haus and b.Low <= o)):
                atteints.append(o)
    n = len(atteints)
    res = (f"{n}/{len(objs)} objectifs" + (f" puis invalide a {h_inv:%H:%M}" if invalide == "oui" else ""))
    return dict(declenche="oui", heure_declenchement=f"{t:%H:%M}",
                objectifs_atteints=f"{n} ({'/'.join(f'{o:g}' for o in atteints) or 'aucun'})", invalide=invalide,
                resultat=res)


def lire():
    return list(csv.DictReader(open(FICHIER))) if FICHIER.exists() else []


def ecrire(rows):
    with open(FICHIER, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=COLS, lineterminator="\n")
        w.writeheader()
        for r in rows:
            w.writerow({c: r.get(c, "") for c in COLS})


def main():
    a = sys.argv[1:]
    rows = lire()
    if "--evaluer" in a:
        day = a[a.index("--evaluer") + 1]
        d = barres(day)
        for r in rows:
            if r["date"] == day:
                r.update(evaluer_ligne(r, d))
                r["evalue_le"] = f"{d.index[-1]:%Y-%m-%d %H:%M}" if len(d) else ""
                print(f"{r['date']} {r['heure_avis']} {r['scenario']:3} {r['type']:6} avis {r['avis_qualitatif']:22} -> {r['resultat']}"
                      + (f" (declenche a {r['heure_declenchement']})" if r.get("declenche") == "oui" else ""))
        ecrire(rows)
    if "--bilan" in a:
        df = pd.DataFrame(rows)
        if df.empty:
            print("aucun scenario enregistre")
            return
        df = df[df.resultat.fillna("").str.len() > 0]
        for (ty, av), g in df.groupby(["type", "avis_qualitatif"]):
            ok = g.resultat.str.startswith("reussi") | (g.objectifs_atteints.fillna("").str[:1].isin(list("123456789")))
            print(f"{ty:6} avis {av:24} : {len(g)} scenarios, {int(ok.sum())} realises")


if __name__ == "__main__":
    main()
