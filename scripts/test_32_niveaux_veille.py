"""Test 32 (regle 106, fige le 26/12/2026) : faux passage du plus haut / plus bas de la veille du FCE1!.

Fiche : docs/test_32_niveaux_veille_automatiques_fige_2026-12-26.md. Niveaux automatiques (aucun choix manuel) :
H et B = plus haut et plus bas de la seance precedente (8h00 -> fin de seance) sur les barres 1 minute du cache.
PUT : un plus haut atteint H + 1 ouvre le depassement ; signal a la premiere cloture de minute strictement sous H
(la minute du depassement comprise) si elle commence entre 8h15 et 10h59 ; entree a l'ouverture de la minute
suivante ; stop = extreme du depassement + 2 ; cible 1R ; stop prioritaire dans une meme minute ; sortie forcee a la
cloture de la minute 11h59. CALL symetrique sous B. Un trade par niveau et par jour, une position a la fois, 2 points
de frais. Pas de trade le jour d'echeance (3e vendredi) ni si la seance precedente manque (plus de 5 jours).
t par jour : sur tous les jours eligibles (jours sans trade comptes a 0).

Usage :
  python3 -W ignore scripts/test_32_niveaux_veille.py --phase1      # historique 1 minute jusqu'au 24/12/2026
  python3 -W ignore scripts/test_32_niveaux_veille.py --suivi JOUR  # phase 2, en avant a partir du 28/12/2026
  python3 -W ignore scripts/test_32_niveaux_veille.py --bilan       # phase 1 + phase 2
"""

import csv
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from data import cache  # noqa: E402

TZ = "Europe/Paris"
COST = 2.0
OVER = 1.0
STOP_MARGIN = 2.0
WIN_START, WIN_END, EXIT_HM = "08:15", "10:59", "11:59"
PHASE1_END = "2026-12-24"
PHASE2_START = "2026-12-28"
HALF_DAYS = frozenset({"2026-12-24", "2026-12-31"})
PHASE1_OUT = ROOT / "data" / "backtests" / "test32_phase1_trades.csv"
SUIVI = ROOT / "data" / "suivi_test32.csv"
JOURS = ROOT / "data" / "suivi_test32_jours.csv"
FIELDS = [
    "date",
    "niveau",
    "sens",
    "niveau_prix",
    "signal",
    "entree_h",
    "entree",
    "stop",
    "cible",
    "sortie_h",
    "sortie",
    "raison",
    "brut",
    "net",
    "R",
]
SEUIL = 3.463
NEED = 300


def is_expiry(day):
    d = pd.Timestamp(day)
    if d.weekday() != 4:
        return False
    return 15 <= d.day <= 21


def session_end_hm(day):
    return "14:00" if day in HALF_DAYS else "22:00"


def sessions():
    m = cache.load("FCE1!", "1m")
    m.index = m.index.tz_convert(TZ)
    m = m[(m.index.strftime("%H:%M") >= "08:00")]
    out = {}
    for day, g in m.groupby(m.index.strftime("%Y-%m-%d")):
        g = g[g.index.strftime("%H:%M") < session_end_hm(day)]
        if len(g):
            out[day] = g
    return out


def run_day(day, prev, bars):
    H, B = float(prev.High.max()), float(prev.Low.min())
    lv = {
        "H": dict(px=H, armed=False, ext=None, done=False),
        "B": dict(px=B, armed=False, ext=None, done=False),
    }
    trades, pos, pend = [], None, None
    for t, r in bars.iterrows():
        hm = t.strftime("%H:%M")
        if pend is not None:
            e = float(r.Open)
            risk = abs(pend["stop"] - e)
            if risk <= 0:
                pend = None
            else:
                tgt = e - risk if pend["sens"] == "put" else e + risk
                pos = dict(pend, entree_h=hm, entree=e, cible=tgt)
                pend = None
        if pos is not None:
            put = pos["sens"] == "put"
            hit_s = r.High >= pos["stop"] if put else r.Low <= pos["stop"]
            hit_t = r.Low <= pos["cible"] if put else r.High >= pos["cible"]
            out = None
            if hit_s:
                px = (
                    max(pos["stop"], float(r.Open))
                    if put
                    else min(pos["stop"], float(r.Open))
                )
                out = (px, "stop")
            elif hit_t:
                out = (pos["cible"], "cible")
            elif hm >= EXIT_HM:
                out = (float(r.Close), "12h00")
            if out:
                brut = (pos["entree"] - out[0]) if put else (out[0] - pos["entree"])
                net = brut - COST
                trades.append(
                    dict(
                        date=day,
                        niveau=pos["niveau"],
                        sens=pos["sens"],
                        niveau_prix=pos["niveau_prix"],
                        signal=pos["signal"],
                        entree_h=pos["entree_h"],
                        entree=pos["entree"],
                        stop=pos["stop"],
                        cible=round(pos["cible"], 2),
                        sortie_h=hm,
                        sortie=round(out[0], 2),
                        raison=out[1],
                        brut=round(brut, 2),
                        net=round(net, 2),
                        R=round(net / abs(pos["entree"] - pos["stop"]), 3),
                    )
                )
                pos = None
        for k, s in lv.items():
            if s["done"]:
                continue
            up = k == "H"
            if not s["armed"] and (
                (r.High >= s["px"] + OVER) if up else (r.Low <= s["px"] - OVER)
            ):
                s["armed"], s["ext"] = True, float(r.High if up else r.Low)
            if not s["armed"]:
                continue
            s["ext"] = (
                max(s["ext"], float(r.High)) if up else min(s["ext"], float(r.Low))
            )
            back = (r.Close < s["px"]) if up else (r.Close > s["px"])
            if back:
                s["done"] = True
                if WIN_START <= hm <= WIN_END and pos is None and pend is None:
                    stop = s["ext"] + STOP_MARGIN if up else s["ext"] - STOP_MARGIN
                    pend = dict(
                        niveau=k,
                        sens="put" if up else "call",
                        niveau_prix=s["px"],
                        signal=hm,
                        stop=stop,
                    )
        if hm >= EXIT_HM and pos is None:
            break
    return trades


def all_trades(first=None, last=None):
    ss = sessions()
    days = sorted(ss)
    res, eligible = [], []
    for i, day in enumerate(days):
        if (first and day < first) or (last and day > last) or i == 0:
            continue
        prev = days[i - 1]
        if (pd.Timestamp(day) - pd.Timestamp(prev)).days > 5 or is_expiry(day):
            continue
        eligible.append(day)
        res += run_day(day, ss[prev], ss[day])
    return res, eligible


def stats(tr, eligible, label):
    n = len(tr)
    print(f"{label} : {n} trades sur {len(eligible)} jours eligibles")
    if not n:
        return
    net = np.array([x["net"] for x in tr])
    R = np.array([x["R"] for x in tr])
    per_day = pd.Series(0.0, index=eligible)
    for x in tr:
        per_day[x["date"]] += x["net"]
    tday = (
        per_day.mean() / (per_day.std(ddof=1) / np.sqrt(len(per_day)))
        if per_day.std(ddof=1) > 0
        else float("nan")
    )
    half = n // 2
    a, b = net[:half].sum(), net[half:].sum()
    calls = sum(x["net"] for x in tr if x["sens"] == "call")
    puts = sum(x["net"] for x in tr if x["sens"] == "put")
    print(
        f"  gagnants {int((net > 0).sum())} ({100 * (net > 0).mean():.0f} %) | net {net.sum():+.1f} pts "
        f"({net.mean():+.2f} par trade) | {R.sum():+.2f} R ({R.mean():+.3f} R par trade)"
    )
    print(
        f"  t par jour {tday:.2f} (seuils 2 et {SEUIL}) | moities chronologiques {a:+.1f} / {b:+.1f} | "
        f"CALL {calls:+.1f} ({sum(1 for x in tr if x['sens'] == 'call')}) | PUT {puts:+.1f} "
        f"({sum(1 for x in tr if x['sens'] == 'put')})"
    )
    raisons = pd.Series([x["raison"] for x in tr]).value_counts().to_dict()
    print(f"  sorties : {raisons}")
    return dict(n=n, mean=net.mean(), tday=tday, a=a, b=b, calls=calls, puts=puts)


def write(path, tr, mode="w"):
    new = mode == "w" or not path.exists()
    with open(path, mode, newline="") as f:
        w = csv.DictWriter(f, FIELDS, lineterminator="\n")
        if new:
            w.writeheader()
        w.writerows(tr)


def main():
    a = sys.argv[1:]
    if "--phase1" in a:
        tr, el = all_trades(last=PHASE1_END)
        write(PHASE1_OUT, tr)
        st = stats(tr, el, f"Phase 1 (historique 1 minute jusqu'au {PHASE1_END})")
        if st:
            if st["mean"] < 0 and st["tday"] <= -2:
                print(
                    "Phase 1 : echec net (esperance negative et t par jour <= -2) -> test 32 REJETE"
                )
            else:
                print(
                    f"Phase 1 : etape sans verdict ; suivi en avant a partir du {PHASE2_START} jusqu'a {NEED} trades"
                )
        for x in tr:
            print(
                f"    {x['date']} {x['niveau']} {x['sens']:4} signal {x['signal']} entree {x['entree_h']} {x['entree']:g} "
                f"stop {x['stop']:g} cible {x['cible']:g} -> {x['sortie_h']} {x['sortie']:g} ({x['raison']}) "
                f"net {x['net']:+.1f} ({x['R']:+.2f} R)"
            )
    elif "--suivi" in a:
        day = a[a.index("--suivi") + 1]
        if day < PHASE2_START:
            sys.exit(f"--suivi refuse : la phase 2 commence le {PHASE2_START}.")
        if SUIVI.exists() and any(
            r["date"] == day for r in csv.DictReader(open(SUIVI))
        ):
            sys.exit(f"--suivi : {day} deja dans {SUIVI.name}.")
        tr, el = all_trades(first=day, last=day)
        if day not in el:
            print(
                f"{day} : jour non eligible (echeance, donnees manquantes ou pas de seance)"
            )
            return
        write(SUIVI, tr, "a")
        with open(JOURS, "a", newline="") as f:
            f.write(day + "\n")
        print(f"{day} : {len(tr)} trades enregistres dans {SUIVI.name}")
        for x in tr:
            print(
                f"    {x['niveau']} {x['sens']} entree {x['entree_h']} {x['entree']:g} stop {x['stop']:g} "
                f"cible {x['cible']:g} -> {x['sortie_h']} {x['sortie']:g} ({x['raison']}) net {x['net']:+.1f}"
            )
    elif "--bilan" in a:
        tr1 = list(csv.DictReader(open(PHASE1_OUT))) if PHASE1_OUT.exists() else []
        tr2 = list(csv.DictReader(open(SUIVI))) if SUIVI.exists() else []
        tr = [dict(x, net=float(x["net"]), R=float(x["R"])) for x in tr1 + tr2]
        _, el1 = all_trades(last=PHASE1_END)
        days2 = sorted(set(open(JOURS).read().split())) if JOURS.exists() else []
        st = stats(tr, el1 + days2, "Test 32, phases 1 et 2")
        if st and st["n"] >= NEED:
            ok = (
                st["mean"] > 0
                and st["a"] > 0
                and st["b"] > 0
                and st["calls"] >= 0
                and st["puts"] >= 0
            )
            v = (
                "REUSSI"
                if ok and st["tday"] >= SEUIL
                else ("PROMETTEUR" if st["mean"] > 0 and st["tday"] >= 2 else "REJETE")
            )
            print(f"Verdict a {NEED} trades : {v}")
        elif st:
            print(f"Pas de verdict avant {NEED} trades (encore {NEED - st['n']})")
    else:
        print(__doc__)


if __name__ == "__main__":
    main()
