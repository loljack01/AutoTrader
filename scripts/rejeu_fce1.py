"""Rejeu « comme en direct » d'une seance du FCE1, minute par minute, sans regarder la suite (outillage).

Applique mecaniquement la methode des tableaux apres coup (regle 37, frais regle 41) avec SEULEMENT les
niveaux enregistres avant la seance dans data/niveaux_cles.csv. A chaque minute, le programme ne connait que
les barres deja passees : les decisions sont prises a la cloture de chaque bougie 15m (8h15 a 21h30), le stop
et la cible sont surveilles minute par minute ensuite. Ce n'est ni un signal ni un test (une seule seance).

Regles codees (celles des tableaux) :
- Zones : lignes « jour » de la seance (plage « A-B » de la raison qui CONTIENT le niveau, sinon le niveau
  seul ; un niveau contenu dans une autre zone est fusionne avec elle) ; les zones de
  plusieurs mois servent seulement de cible quand aucune zone du jour n'existe dans le sens du trade.
- Put sur retournement : la bougie 15m monte jusqu'a une zone (plus haut >= bas de zone) et cloture SOUS
  la zone. Call sur retournement : le plus bas descend jusqu'a une zone (plus bas <= haut de zone) et cloture
  AU-DESSUS. Stop 2 points au-dela de l'extreme de la bougie.
- Call sur cassure : cloture precedente <= haut de zone et cloture >= haut de zone + 3 ; stop 2 points sous le
  bas de la zone (put : symetrique).
- Cible : la premiere zone dans le sens du trade (son bord le plus proche ; depuis l'interieur d'une zone, son
  bord oppose) ; pas de trade si la cible est a 3 points ou moins. Sortie au plus tard a 22h00.
- Une position a la fois ; stop et cible dans la meme minute : stop d'abord ; frais 1 point.

Usage : python3 -W ignore scripts/rejeu_fce1.py 2026-11-27 [--json fichier.json]
"""

import csv
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd

from data import cache

TZ = "Europe/Paris"
COST, MARGIN, BREAK, MIN_TGT = 1.0, 2.0, 3.0, 3.0
ROOT = Path(__file__).resolve().parent.parent


def zones_for(day):
    day_z, multi = [], []
    for r in csv.DictReader(open(ROOT / "data" / "niveaux_cles.csv")):
        if r["symbole"] != "FCE1!":
            continue
        lv = float(r["niveau"])
        z = (lv, lv)
        for a, b in re.findall(r"(\d{4}(?:\.\d+)?)-(\d{4}(?:\.\d+)?)", r["raison"]):
            a, b = float(a), float(b)
            if a <= lv <= b:  # only a range that contains the level itself
                z = (a, b)
                break
        if r["date_seance"] == day and r["horizon"] == "jour":
            day_z.append(z)
        elif r["horizon"] == "plusieurs mois" and r["date_seance"] < day:
            multi.append(z)
    def clean(zs):
        zs = sorted(set(zs))
        return [z for z in zs if not any(o != z and o[0] <= z[0] and z[1] <= o[1] for o in zs)]  # drop contained
    return clean(day_z), clean(multi)


def target(side, entry, zones):
    if side == "call":
        cands = []
        for lo, hi in zones:
            if lo <= entry < hi:
                cands.append(hi)
            elif lo > entry:
                cands.append(lo)
        return min(cands) if cands else None
    cands = []
    for lo, hi in zones:
        if lo < entry <= hi:
            cands.append(lo)
        elif hi < entry:
            cands.append(hi)
    return max(cands) if cands else None


def main():
    day = sys.argv[1] if len(sys.argv) > 1 else "2026-11-27"
    zday, zmulti = zones_for(day)
    m = cache.load("FCE1!", "1m")
    m.index = m.index.tz_convert(TZ)
    d = m[(m.index.date == pd.Timestamp(day).date()) & (m.index.hour >= 8) & (m.index.hour < 22)]
    print(f"Rejeu FCE1! {day}, {len(d)} minutes. Zones connues avant la seance : "
          + ", ".join(f"{lo:g}" if lo == hi else f"{lo:g}-{hi:g}" for lo, hi in zday)
          + " | cibles de secours (plusieurs mois) : " + ", ".join(f"{lo:g}-{hi:g}" for lo, hi in zmulti))
    pos, trades, prev_close, bar, events = None, [], None, [], []
    for ts, r in d.iterrows():
        # 1) open position: watch stop / target on this minute (the minute is now known)
        if pos:
            side, entry, stop, tgt, t_in = pos
            hit_s = r.Low <= stop if side == "call" else r.High >= stop
            hit_t = tgt is not None and (r.High >= tgt if side == "call" else r.Low <= tgt)
            if hit_s or hit_t:
                px = stop if hit_s else tgt
                pts = (px - entry) if side == "call" else (entry - px)
                trades.append((t_in, f"{ts:%H:%M}", side, entry, stop, tgt, px, "stop" if hit_s else "cible", pts))
                print(f"  {ts:%H:%M}  VENTE {side.upper()} a {px:g} ({'stop' if hit_s else 'cible'}) : "
                      f"{pts:+.2f} brut, {pts - COST:+.2f} net")
                events.append(dict(t=f"{ts:%H:%M}", kind="sortie", side=side, px=px, why="stop" if hit_s else "cible",
                                   net=round(pts - COST, 2)))
                pos = None
        bar.append(r)
        # 2) at each 15m close (minute 14, 29, 44, 59), decide with the finished bar only
        if ts.minute % 15 != 14:
            continue
        b = pd.DataFrame(bar)
        o, h, l, c = b.Open.iloc[0], b.High.max(), b.Low.min(), b.Close.iloc[-1]
        bar = []
        close_hm = (ts + pd.Timedelta(minutes=1)).strftime("%H:%M")
        pc, prev_close = prev_close, c
        if pos or not ("08:15" <= close_hm <= "21:30"):
            continue
        sig = None
        for lo, hi in zday:
            if h >= lo and c < lo:
                sig = ("put", h + MARGIN, f"rejet de {lo:g}-{hi:g} (plus haut {h:g})")
            if l <= hi and c > hi:
                sig = ("call", l - MARGIN, f"rebond sur {lo:g}-{hi:g} (plus bas {l:g})")
            if pc is not None and pc <= hi and c >= hi + BREAK:
                sig = ("call", lo - MARGIN, f"cassure de {lo:g}-{hi:g}")
            if pc is not None and pc >= lo and c <= lo - BREAK:
                sig = ("put", hi + MARGIN, f"cassure de {lo:g}-{hi:g} vers le bas")
        if not sig:
            continue
        side, stop, why = sig
        tgt = target(side, c, zday)
        src = "jour"
        if tgt is None:
            tgt, src = target(side, c, zmulti), "plusieurs mois"
        if tgt is not None and abs(tgt - c) <= MIN_TGT:
            print(f"  {close_hm}  ({why}) {side} IGNORE : cible {tgt:g} a {abs(tgt - c):.1f} point(s)")
            events.append(dict(t=close_hm, kind="ignore", side=side, px=c, why=f"{why} ; cible {tgt:g} a {abs(tgt - c):.1f} pt"))
            continue
        pos = (side, c, stop, tgt, close_hm)
        print(f"  {close_hm}  ACHAT {side.upper()} a {c:g}, stop {stop:g}, cible "
              f"{'aucune (sortie 22h)' if tgt is None else f'{tgt:g} ({src})'} -- {why}")
        events.append(dict(t=close_hm, kind="entree", side=side, px=c, stop=stop, tgt=tgt, why=why))
    if pos:
        side, entry, stop, tgt, t_in = pos
        px = d.Close.iloc[-1]
        pts = (px - entry) if side == "call" else (entry - px)
        trades.append((t_in, "22:00", side, entry, stop, tgt, px, "fin 22h", pts))
        print(f"  22:00  VENTE {side.upper()} a {px:g} (fin de seance) : {pts:+.2f} brut, {pts - COST:+.2f} net")
        events.append(dict(t=f"{d.index[-1]:%H:%M}", kind="sortie", side=side, px=px, why="fin 22h", net=round(pts - COST, 2)))
    tot = sum(t[-1] for t in trades)
    print(f"Bilan : {len(trades)} trades, {tot:+.2f} points bruts, {tot - COST * len(trades):+.2f} nets (1 point par trade)")
    if "--json" in sys.argv:
        import json
        out = sys.argv[sys.argv.index("--json") + 1]
        bars = [[f"{t:%H:%M}", r.Open, r.High, r.Low, r.Close, int(r.Volume)] for t, r in d.iterrows()]
        json.dump(dict(day=day, zones=zday, multi=zmulti, bars=bars, events=events), open(out, "w"))
        print("JSON ecrit :", out)


if __name__ == "__main__":
    main()
