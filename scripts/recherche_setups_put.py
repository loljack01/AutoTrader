"""Test 36 (regle 108) : recherche exploratoire des 3 meilleurs setups de PUT intraday sur le FCE1.

Fiche figee avant ce code : docs/test_36_recherche_setups_put_fige_2027-01-02.md.
Lecture seule des caches ; aucun ordre ; aucun argent reel (regle 70).

Usage :
    python3 -W ignore scripts/recherche_setups_put.py [--json sortie.json]

Le miroir CALL applique exactement le meme code aux prix inverses (ouverture, cloture -> -x ; plus haut <- -plus bas).
"""

import argparse
import json
import math
import random
from datetime import time as dtime

import numpy as np
import pandas as pd

TZ = "Europe/Paris"
HALF_DAYS = {"2026-12-24", "2026-12-31"}
FEES = 1.0
RISK_MIN, RISK_MAX = 4.0, 30.0
MAX_PER_DAY = 2
ENTRY_FIRST, ENTRY_LAST = dtime(8, 15), dtime(21, 0)
R4 = (dtime(17, 15), dtime(17, 45))
DEFAULT_BARS = 16
START_15 = "2026-05-26"
START_1M = "2026-09-18"
END = "2026-12-31"
SEED = 36
N_PLACEBO = 500


# ----------------------------------------------------------------------------------------------------------- donnees
def load(path):
    d = pd.read_csv(path)
    d.index = pd.to_datetime(d.iloc[:, 0], utc=True).dt.tz_convert(TZ)
    d = d[["Open", "High", "Low", "Close", "Volume"]]
    d.columns = ["o", "h", "l", "c", "v"]
    return d.sort_index()


def session_filter(d):
    day = d.index.strftime("%Y-%m-%d")
    t = d.index.time
    end = np.where(np.isin(day, list(HALF_DAYS)), "14:00", "22:00")
    tt = np.array([x.strftime("%H:%M") for x in t])
    keep = (tt >= "08:00") & (tt < end)
    return d[keep]


def third_friday(ts):
    return ts.weekday() == 4 and 15 <= ts.day <= 21


def resample15(m):
    r = m.resample("15min", label="left", closed="left").agg(
        {"o": "first", "h": "max", "l": "min", "c": "last", "v": "sum"}
    )
    return r.dropna(subset=["o"])


def mirror(d):
    m = d.copy()
    m["o"], m["c"] = -d["o"], -d["c"]
    m["h"], m["l"] = -d["l"], -d["h"]
    return m


def indicators(d):
    d = d.copy()
    d["ema20"] = d.c.ewm(span=20, adjust=False).mean()
    d["ema50"] = d.c.ewm(span=50, adjust=False).mean()
    delta = d.c.diff()
    up = delta.clip(lower=0).ewm(alpha=1 / 14, adjust=False).mean()
    dn = (-delta.clip(upper=0)).ewm(alpha=1 / 14, adjust=False).mean()
    d["rsi"] = 100 - 100 / (1 + up / dn.replace(0, np.nan))
    ma = d.c.rolling(20).mean()
    d["bbup"] = ma + 2 * d.c.rolling(20).std(ddof=0)
    return d


def levels_for(sign):
    """Niveaux forts de niveaux_cles.csv : resistances (PUT) ; supports inverses pour le miroir."""
    n = pd.read_csv("data/niveaux_cles.csv")
    n = n[(n.symbole == "FCE1!") & n.importance.isin(["forte", "tres forte"])]
    role_put = "resistance" if sign > 0 else "support"
    role_obst = "support" if sign > 0 else "resistance"
    res, obst = {}, {}
    for _, r in n.iterrows():
        v = float(r.niveau) * sign
        if r.role == role_put:
            res.setdefault(r.date_seance, []).append(v)
        elif r.role == role_obst:
            obst.setdefault(r.date_seance, []).append(v)
    return res, obst


def build_sessions(d15, start, end, sign):
    """Liste de seances : barres 15m + contexte (veille, volume median par creneau, niveaux)."""
    d15 = indicators(session_filter(d15))
    res, obst = levels_for(sign)
    days = sorted(set(d15.index.strftime("%Y-%m-%d")))
    out, prev, slot_hist = [], None, {}
    for day in days:
        b = d15[d15.index.strftime("%Y-%m-%d") == day]
        if len(b) < 8:
            prev = b
            continue
        slots = [x.strftime("%H:%M") for x in b.index.time]
        med = []
        for s in slots:
            h = slot_hist.get(s, [])[-10:]
            med.append(float(np.median(h)) if len(h) >= 5 else np.nan)
        ts = pd.Timestamp(day)
        if prev is not None and start <= day <= end and not third_friday(ts):
            pc = prev[[x.strftime("%H:%M") == "17:15" for x in prev.index.time]]
            out.append(
                {
                    "day": day,
                    "b": b,
                    "pdh": float(prev.h.max()),
                    "pdl": float(prev.l.min()),
                    "pcash": float(pc.c.iloc[0]) if len(pc) else float(prev.c.iloc[-1]),
                    "slotmed": med,
                    "res": res.get(day, []),
                    "obst": obst.get(day, []),
                }
            )
        for s, v in zip(slots, b.v):
            slot_hist.setdefault(s, []).append(float(v))
        prev = b
    return out


# ----------------------------------------------------------------------------------------------------------- outils
def zigzag(h, l, thr=12.0):
    """Points confirmes causalement : liste (indice_confirmation, 'H'|'L', prix)."""
    pts, mode = [], 0
    hi, lo = h[0], l[0]
    for i in range(1, len(h)):
        if mode >= 0:
            hi = max(hi, h[i])
        if mode <= 0:
            lo = min(lo, l[i])
        if mode >= 0 and l[i] <= hi - thr:
            pts.append((i, "H", hi))
            mode, lo = -1, l[i]
            continue
        if mode <= 0 and h[i] >= lo + thr:
            pts.append((i, "L", lo))
            mode, hi = 1, h[i]
    return pts


def zz_state(pts, i):
    hs = [p[2] for p in pts if p[0] <= i and p[1] == "H"]
    ls = [p[2] for p in pts if p[0] <= i and p[1] == "L"]
    return hs, ls


def bearish(pts, i):
    hs, ls = zz_state(pts, i)
    return len(hs) >= 2 and len(ls) >= 2 and hs[-1] < hs[-2] and ls[-1] < ls[-2]


def hm(t):
    return t.strftime("%H:%M")


def default_stop(s, i):
    return max(s["h"][i], s["h"][i - 1] if i > 0 else s["h"][i]) + 2


def sig(i, stop, target=None, bars=DEFAULT_BARS, inval=None, tmax=None):
    return {"i": i, "stop": stop, "target": target, "bars": bars, "inval": inval, "tmax": tmax}


# ----------------------------------------------------------------------------------------------------------- setups
def X1(s):
    h, l, c, v, t = s["h"], s["l"], s["c"], s["v"], s["t"]
    pdh = s["pdh"]
    if s["o"][0] >= pdh:
        return
    for i in range(len(c)):
        if not ("08:00" <= hm(t[i]) <= "16:30"):
            continue
        med = s["slotmed"][i]
        if not (h[i] > pdh + 1 and h[i] >= s["sh"][i] and c[i] < pdh and c[i] <= l[i] + 0.5 * (h[i] - l[i])):
            continue
        if math.isnan(med) or v[i] < med or i == 0:
            continue
        for k in range(i + 1, min(i + 5, len(c))):
            if h[k] > h[i]:
                break
            if c[k] < l[i]:
                stop, tgt = h[i] + 2, min(l[max(0, i - 8) : i])
                r = stop - c[k]
                if 8 <= r <= 25 and c[k] - tgt >= 1.5 * r:
                    yield sig(k, stop, tgt, 16)
                    return
                break


def X2(s):
    h, l, c, t = s["h"], s["l"], s["c"], s["t"]
    for n in s["res"]:
        if s["o"][0] >= n:
            continue
        brk = None
        for i in range(len(c)):
            if brk is None:
                if h[i] >= n + 1 and h[i] >= s["sh"][i]:
                    brk = i
                    continue
                if c[i] > n + 3:
                    break
            if brk is not None:
                break
        if brk is None:
            continue
        e = h[brk]
        for m in range(brk, min(brk + 2, len(c))):
            e = max(e, h[m])
            if m > brk and c[m - 1] > n + 3:
                break
            rng = h[m] - l[m]
            if not ("08:15" <= hm(t[m] + pd.Timedelta(minutes=15)) <= "16:30"):
                continue
            if c[m] < n and rng > 0 and (c[m] - l[m]) / rng <= 1 / 3 and h[m] >= e and not bearish(s["zz"], m):
                stop = e + 2
                r = stop - c[m]
                if r < 12:
                    stop, r = c[m] + 12, 12.0
                if r > 25:
                    break
                if any(c[m] - r <= x < c[m] for x in s["obst"]):
                    break
                yield sig(m, stop, c[m] - 1.5 * r, 6, tmax="17:15")
                break


def X3(s):
    h, l, c, t = s["h"], s["l"], s["c"], s["t"]
    pdh = s["pdh"]
    if c[0] > pdh:
        return
    X = xi = rej = None
    for i in range(1, len(c)):
        if X is None:
            if "08:15" <= hm(t[i]) <= "16:30" and h[i] >= pdh + 1 and h[i] > max(h[:i]) + 2 and not bearish(s["zz"], i):
                X, xi = h[i], i
            else:
                continue
        if h[i] > X:
            X, xi, rej = h[i], i, None
        if rej is None:
            rng = h[i] - l[i]
            if h[i] >= pdh + 1 and c[i] < pdh and rng > 0 and (h[i] - max(c[i], s["o"][i])) >= 0.5 * rng:
                rej = i
            continue
        if c[i] > pdh + 1:
            return
        if i - rej > 4:
            return
        seg = l[xi:i]
        if len(seg) == 0:
            continue
        jl = xi + int(np.argmin(seg))
        L1 = l[jl]
        if jl + 1 > i - 1:
            continue
        H2 = max(h[jl + 1 : i])
        if c[i] < L1 - 0.5 and X - L1 >= 8 and H2 < X - 1:
            stop = X + 2
            r = stop - c[i]
            tg = H2 - 1.618 * (X - L1)
            if 10 <= r <= 30 and c[i] - tg >= r:
                yield sig(i, stop, tg, 8)
            return


def X4(s):
    h, l, c, t = s["h"], s["l"], s["c"], s["t"]
    L = s["pdh"]
    if s["o"][0] >= L:
        return
    for i in range(1, len(c)):
        if not (h[i] >= L + 1 and h[i - 1] < L + 1):
            continue
        for trg in (i, i + 1):
            if trg >= len(c):
                break
            if l[i] > L or (trg > i and l[trg] > L):
                break
            if c[trg] < L - 1:
                hb = max(h[i : trg + 1])
                if not ("08:15" <= hm(t[trg] + pd.Timedelta(minutes=15)) <= "17:14"):
                    break
                if hb - L > 15 or hb < s["sh"][trg] or bearish(s["zz"], trg):
                    break
                C = c[trg]
                stop = max(hb + 2, C + 8)
                tg = min(l[:i])
                if stop - C > 20 or C - tg < 10:
                    break
                yield sig(trg, stop, tg, 6, inval=L + 1, tmax="17:15")
                return


def X5(s):
    h, l, c, t = s["h"], s["l"], s["c"], s["t"]
    N = s["pdh"]
    if s["o"][0] >= N:
        return
    tp = next((i for i in range(len(c)) if h[i] >= N + 0.5), None)
    if tp is None or tp < 1:
        return
    cross = sum(1 for j in range(1, tp) if (c[j] - N) * (c[j - 1] - N) < 0)
    if cross > 1:
        return
    X = h[tp]
    for m in (tp, tp + 1):
        if m >= len(c):
            return
        X = max(X, h[m])
        if X - N > 8:
            return
        rng = h[m] - l[m]
        if c[m] < N - 1 and rng >= 4 and (c[m] - l[m]) <= 0.4 * rng:
            if bearish(s["zz"], m):
                return
            prior = [h[j] for j in range(m) if X < h[j] <= X + 6]
            if any(abs(a - b) <= 2 for a_i, a in enumerate(prior) for b in prior[a_i + 1 :]):
                return
            stop = X + 2
            if stop - c[m] > 12:
                return
            stop = max(stop, c[m] + 4)
            tg = min(l[max(0, tp - 4) : tp])
            if c[m] - tg < 1.2 * (stop - c[m]):
                return
            yield sig(m, stop, tg, 6, inval=N)
            return


def C1(s):
    c, p = s["c"], s["pdl"]
    for i in range(1, len(c)):
        if c[i] < p - 1 and c[i - 1] >= p - 1:
            yield sig(i, default_stop(s, i))


def C2(s):
    h, l, c, t = s["h"], s["l"], s["c"], s["t"]
    orb = [i for i in range(len(c)) if hm(t[i]) in ("09:00", "09:15")]
    if len(orb) < 2:
        return
    orl = min(l[j] for j in orb)
    for i in range(orb[-1] + 1, len(c)):
        if hm(t[i]) >= "11:45":
            return
        if c[i] < orl - 1 and c[i - 1] >= orl - 1:
            yield sig(i, default_stop(s, i))
            return


def C3(s):
    l, c, t = s["l"], s["c"], s["t"]
    for i in range(1, len(c)):
        if hm(t[i]) >= "10:00" and c[i] < min(l[:i]) - 1:
            yield sig(i, default_stop(s, i))


def C4(s):
    h, l, c, vw = s["h"], s["l"], s["c"], s["vwap"]
    for i in range(1, len(c)):
        if c[i] < vw[i] <= h[i] and c[i] <= l[i] + 0.5 * (h[i] - l[i]) and c[i - 1] < vw[i - 1]:
            yield sig(i, default_stop(s, i))


def C5(s):
    h, c, o, e20, e50 = s["h"], s["c"], s["o"], s["ema20"], s["ema50"]
    for i in range(1, len(c)):
        if e20[i] < e50[i] and h[i] >= e20[i] > c[i] and c[i] < o[i]:
            yield sig(i, default_stop(s, i))


def C6(s):
    h, l, c = s["h"], s["l"], s["c"]
    used = set()
    for i in range(1, len(c)):
        hp = [p for p in s["zzx"] if p[0] <= i and p[1] == "H"]
        if len(hp) < 2:
            continue
        a, b = hp[-2], hp[-1]
        if abs(a[2] - b[2]) > 3 or (a[3], b[3]) in used:
            continue
        neck = min(l[a[3] : b[3] + 1])
        top = max(a[2], b[2])
        if max(h[b[3] : i + 1]) > top:
            continue
        if c[i] < neck - 1 and c[i - 1] >= neck - 1:
            used.add((a[3], b[3]))
            yield sig(i, top + 2)


def C7(s):
    h, o, c = s["h"], s["o"], s["c"]
    for i in range(1, len(c)):
        if (
            max(h[i], h[i - 1]) >= s["sh"][i]
            and c[i - 1] > o[i - 1]
            and c[i] < o[i]
            and o[i] >= c[i - 1]
            and c[i] <= o[i - 1]
        ):
            yield sig(i, default_stop(s, i))


def C8(s):
    h, l, o, c = s["h"], s["l"], s["o"], s["c"]
    for i in range(1, len(c)):
        rng = h[i] - l[i]
        if h[i] >= s["sh"][i] and rng >= 4 and h[i] - max(o[i], c[i]) >= 0.6 * rng and c[i] <= l[i] + rng / 3:
            yield sig(i, default_stop(s, i))


def C9(s):
    r, c = s["rsi"], s["c"]
    for i in range(1, len(c)):
        if r[i - 1] >= 70 > r[i]:
            yield sig(i, default_stop(s, i))


def C10(s):
    c, t, o = s["c"], s["t"], s["o"]
    i9 = next((i for i in range(len(c)) if hm(t[i]) == "09:00"), None)
    if i9 is None or o[i9] - s["pcash"] < 10:
        return
    for i in range(i9, len(c)):
        if hm(t[i]) >= "10:45":
            return
        if c[i] < o[i9]:
            tg = s["pcash"]
            if c[i] - tg >= 4:
                yield sig(i, s["sh"][i] + 2, tg)
            return


def C11(s):
    c = s["c"]
    for i in range(1, len(c)):
        hs, ls = zz_state(s["zz"], i)
        if len(hs) >= 2 and len(ls) >= 2 and hs[-1] < hs[-2] and ls[-1] < ls[-2]:
            if c[i] < ls[-1] - 1 and c[i - 1] >= ls[-1] - 1:
                yield sig(i, hs[-1] + 2)


def C12(s):
    h, c, t = s["h"], s["c"], s["t"]
    i = 1
    while i < len(c):
        if hm(t[i]) >= "10:00":
            h0 = max(h[:i])
            if h[i] >= h0 + 1:
                top = h[i]
                for k in range(i, min(i + 3, len(c))):
                    top = max(top, h[k])
                    if c[k] < h0 - 1:
                        yield sig(k, top + 2)
                        i = k
                        break
        i += 1


def C13(s):
    h, l, c = s["h"], s["l"], s["c"]
    for i in range(16, len(c)):
        lo, hi = min(l[i - 16 : i]), max(h[i - 16 : i])
        if hi - lo <= 20 and c[i] < lo - 1:
            yield sig(i, default_stop(s, i))


def C14(s):
    h, l, o, c, t = s["h"], s["l"], s["o"], s["c"], s["t"]
    for i in range(len(c)):
        if hm(t[i]) == "15:30":
            rng = h[i] - l[i]
            if rng >= 10 and c[i] < o[i] and c[i] <= l[i] + rng / 3:
                yield sig(i, default_stop(s, i))
            return


def C15(s):
    h, l, o, c = s["h"], s["l"], s["o"], s["c"]
    for i in range(2, len(c)):
        if h[i - 1] < h[i - 2] and l[i - 1] > l[i - 2] and c[i] < l[i - 1] - 0.5 and c[i] < o[i]:
            yield sig(i, default_stop(s, i))


def C16(s):
    h, o, c = s["h"], s["o"], s["c"]
    for i in range(3, len(c)):
        if all(c[k] < o[k] for k in (i - 2, i - 1, i)) and c[i] < c[i - 1] < c[i - 2]:
            j = int(np.argmax(h[: i + 1]))
            if i - 4 <= j <= i - 2:
                yield sig(i, max(h[j : i + 1]) + 2)


def C17(s):
    h, l, o, c, up = s["h"], s["l"], s["o"], s["c"], s["bbup"]
    for i in range(1, len(c)):
        if h[i - 1] >= up[i - 1] and c[i] < up[i] and c[i] < o[i] and c[i] < l[i - 1]:
            yield sig(i, default_stop(s, i))


def C18(s):
    h, l, c = s["h"], s["l"], s["c"]
    p = s["pdh"]
    if s["o"][0] >= p - 3:
        return
    for i in range(1, len(c)):
        if h[i] >= p + 0.5:
            return
        rng = h[i] - l[i]
        if h[i] >= p - 3 and c[i] <= h[i] - 5 and c[i] <= l[i] + rng / 3:
            yield sig(i, default_stop(s, i))
            return


def C19(s):
    c, p = s["c"], s["pdl"]
    below = back = False
    for i in range(1, len(c)):
        if not below:
            below = c[i] < p
            continue
        if not back:
            back = c[i] > p
            continue
        if c[i] < p - 1 and c[i - 1] >= p - 1:
            yield sig(i, default_stop(s, i))
            return


SETUPS = {
    "X1 piege au-dessus du plus haut de la veille (Wyckoff)": X1,
    "X2 faux passage d'une resistance forte (Dow)": X2,
    "X3 vagues 1-2 apres faux passage (Elliott)": X3,
    "X4 balayage du plus haut de la veille (smart money)": X4,
    "X5 faux passage rejete (graphique pur)": X5,
    "C1 cassure du plus bas de la veille": C1,
    "C2 cassure du range 9h00-9h30": C2,
    "C3 nouveau plus bas du jour apres 10h": C3,
    "C4 rejet de la VWAP": C4,
    "C5 repli sur la moyenne 20 en tendance baissiere": C5,
    "C6 double sommet": C6,
    "C7 avalement baissier au plus haut du jour": C7,
    "C8 etoile filante au plus haut du jour": C8,
    "C9 RSI qui repasse sous 70": C9,
    "C10 ecart d'ouverture haussier referme": C10,
    "C11 continuation d'une structure baissiere": C11,
    "C12 faux nouveau plus haut du jour": C12,
    "C13 cassure d'un range serre": C13,
    "C14 bougie baissiere forte de 15h30": C14,
    "C15 cassure d'une bougie interieure": C15,
    "C16 trois clotures baissieres apres le plus haut": C16,
    "C17 rejet de la bande de Bollinger haute": C17,
    "C18 rejet sous le plus haut de la veille": C18,
    "C19 echec du retour au-dessus du plus bas de la veille": C19,
}


# ----------------------------------------------------------------------------------------------------------- moteur
def prep(sess):
    b = sess["b"]
    s = dict(sess)
    for k in ("o", "h", "l", "c", "v", "ema20", "ema50", "rsi", "bbup"):
        s[k] = b[k].to_numpy(dtype=float)
    s["t"] = list(b.index)
    s["sh"] = np.maximum.accumulate(s["h"])
    tp = (s["h"] + s["l"] + s["c"]) / 3
    v = np.where(s["v"] > 0, s["v"], 1e-9)
    s["vwap"] = np.cumsum(tp * v) / np.cumsum(v)
    s["zz"] = zigzag(s["h"], s["l"])
    # zigzag avec l'indice de l'extreme (pour le double sommet)
    zx, mode, hi, lo, hii, loi = [], 0, s["h"][0], s["l"][0], 0, 0
    for i in range(1, len(s["h"])):
        if mode >= 0 and s["h"][i] > hi:
            hi, hii = s["h"][i], i
        if mode <= 0 and s["l"][i] < lo:
            lo, loi = s["l"][i], i
        if mode >= 0 and s["l"][i] <= hi - 12:
            zx.append((i, "H", hi, hii))
            mode, lo, loi = -1, s["l"][i], i
            continue
        if mode <= 0 and s["h"][i] >= lo + 12:
            zx.append((i, "L", lo, loi))
            mode, hi, hii = 1, s["h"][i], i
    s["zzx"] = zx
    return s


def session_end(day):
    return "14:00" if day in HALF_DAYS else "22:00"


def exit_15(s, i, entry, stop, tgt, bars, inval, tmax):
    h, l, c, t = s["h"], s["l"], s["c"], s["t"]
    last = len(c) - 1
    for j in range(i + 1, len(c)):
        if h[j] >= stop:
            return j, stop, "stop"
        if l[j] <= tgt:
            return j, tgt, "cible"
        tclose = hm(t[j] + pd.Timedelta(minutes=15))
        if inval is not None and c[j] > inval:
            return j, c[j], "invalidation"
        if j - i >= bars or j == last or (tmax and tclose >= tmax):
            return j, c[j], "temps"
    return i, entry, "aucune"


def exit_1m(mins, t_entry_close, entry, stop, tgt, bars, inval, tmax, day):
    tlim = t_entry_close + pd.Timedelta(minutes=15 * bars)
    m = mins[mins.index >= t_entry_close]
    endt = session_end(day)
    for ts, r in m.iterrows():
        tclose = ts + pd.Timedelta(minutes=1)
        if r.h >= stop:
            return tclose, stop, "stop"
        if r.l <= tgt:
            return tclose, tgt, "cible"
        is15 = tclose.minute % 15 == 0
        if inval is not None and is15 and r.c > inval:
            return tclose, r.c, "invalidation"
        if tclose >= tlim or hm(tclose) >= endt or (tmax and hm(tclose) >= tmax):
            return tclose, r.c, "temps"
    if len(m):
        return m.index[-1] + pd.Timedelta(minutes=1), float(m.c.iloc[-1]), "temps"
    return t_entry_close, entry, "aucune"


def run_setup(fn, sessions, minutes=None):
    trades = []
    for sess in sessions:
        s = sess["_p"]
        busy_until, n = None, 0
        for g in fn(s):
            i = g["i"]
            tclose = s["t"][i] + pd.Timedelta(minutes=15)
            tc = tclose.time()
            if not (ENTRY_FIRST <= tc <= ENTRY_LAST) or (R4[0] <= tc <= R4[1]):
                continue
            if hm(tclose) >= session_end(s["day"]):
                continue
            if busy_until is not None and tclose <= busy_until:
                continue
            if n >= MAX_PER_DAY:
                break
            entry = s["c"][i]
            r = g["stop"] - entry
            if not (RISK_MIN <= r <= RISK_MAX):
                continue
            tgt = g["target"] if g["target"] is not None else entry - 1.5 * r
            if tgt >= entry:
                continue
            if minutes is None:
                j, px, why = exit_15(s, i, entry, g["stop"], tgt, g["bars"], g["inval"], g["tmax"])
                tout = s["t"][j] + pd.Timedelta(minutes=15)
            else:
                mins = minutes.get(s["day"])
                if mins is None:
                    continue
                tout, px, why = exit_1m(mins, tclose, entry, g["stop"], tgt, g["bars"], g["inval"], g["tmax"], s["day"])
            busy_until, n = tout, n + 1
            net = entry - px - FEES
            trades.append(
                {
                    "day": s["day"],
                    "entree_h": hm(tclose),
                    "sortie_h": hm(tout),
                    "entree": entry,
                    "stop": g["stop"],
                    "cible": round(tgt, 2),
                    "sortie": round(px, 2),
                    "raison": why,
                    "net": round(net, 2),
                    "R": round(net / r, 3),
                    "risque": r,
                    "bars": g["bars"],
                    "idx": i,
                }
            )
    return trades


def stats(trades, days):
    dj = {d: 0.0 for d in days}
    for tr in trades:
        dj[tr["day"]] += tr["net"]
    x = np.array([dj[d] for d in days])
    n = len(x)
    sd = x.std(ddof=1) if n > 1 else 0
    tt = float(x.mean() / (sd / math.sqrt(n))) if sd > 0 else 0.0
    half = n // 2
    nt = len(trades)
    return {
        "trades": nt,
        "par_semaine": round(nt / (n / 5), 2),
        "net": round(float(x.sum()), 1),
        "par_trade": round(float(x.sum()) / nt, 2) if nt else 0,
        "gagnants_pct": round(100 * sum(tr["net"] > 0 for tr in trades) / nt, 1) if nt else 0,
        "R_moyen": round(float(np.mean([tr["R"] for tr in trades])), 3) if nt else 0,
        "t": round(tt, 2),
        "moitie1": round(float(x[:half].sum()), 1),
        "moitie2": round(float(x[half:].sum()), 1),
        "seances": n,
    }


def placebo(trades, sessions, rng):
    """Memes heures d'entree, meme risque et meme distance de cible, seances tirees au hasard ; sans invalidation."""
    by_slot = {}
    for sess in sessions:
        s = sess["_p"]
        for i, ts in enumerate(s["t"]):
            by_slot.setdefault(hm(ts), []).append((s, i))
    means = []
    for _ in range(N_PLACEBO):
        tot, cnt = 0.0, 0
        for tr in trades:
            key = (pd.Timestamp("2000-01-01 " + tr["entree_h"]) - pd.Timedelta(minutes=15)).strftime("%H:%M")
            cands = by_slot.get(key)
            if not cands:
                continue
            s, i = cands[rng.randrange(len(cands))]
            entry = s["c"][i]
            stop = entry + tr["risque"]
            tgt = entry - (tr["entree"] - tr["cible"])
            j, px, why = exit_15(s, i, entry, stop, tgt, tr["bars"], None, None)
            tot += entry - px - FEES
            cnt += 1
        means.append(tot / cnt if cnt else 0.0)
    return means


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--json")
    a = ap.parse_args()

    d15 = load("data/cache/FCE1_15m.csv")
    d1 = session_filter(load("data/cache/FCE1_1m.csv"))
    r15 = resample15(d1)

    out = {"setups": {}}
    universes = {}
    for sign, tag in ((1, "put"), (-1, "miroir")):
        base = d15 if sign > 0 else mirror(d15)
        ss = build_sessions(base, START_15, END, sign)
        for x in ss:
            x["_p"] = prep(x)
        b1 = r15 if sign > 0 else mirror(r15)
        s1 = build_sessions(b1, START_1M, END, sign)
        for x in s1:
            x["_p"] = prep(x)
        dm = d1 if sign > 0 else mirror(d1)
        mins = {day: g for day, g in dm.groupby(dm.index.strftime("%Y-%m-%d"))}
        universes[tag] = (ss, s1, mins)

    ss, s1, mins = universes["put"]
    days15 = [x["day"] for x in ss]
    days1 = [x["day"] for x in s1]
    drift = np.mean([x["_p"]["c"][-1] - x["_p"]["o"][0] for x in ss])
    out["periode"] = {
        "debut": days15[0],
        "fin": days15[-1],
        "seances": len(days15),
        "derive_moy_seance": round(float(drift), 2),
    }
    out["periode_1m"] = {"debut": days1[0], "fin": days1[-1], "seances": len(days1)}

    allres = {}
    for name, fn in SETUPS.items():
        tr = run_setup(fn, ss)
        st = stats(tr, days15)
        trm = run_setup(fn, universes["miroir"][0])
        st["miroir_call_t"] = stats(trm, [x["day"] for x in universes["miroir"][0]])["t"]
        st["miroir_call_net"] = stats(trm, [x["day"] for x in universes["miroir"][0]])["net"]
        allres[name] = (st, tr)
        out["setups"][name] = st

    elig = [(n, v[0]) for n, v in allres.items() if v[0]["par_semaine"] >= 2]
    top = sorted(elig, key=lambda z: -z[1]["t"])[:3]
    rng = random.Random(SEED)
    out["top3"] = []
    for name, st in top:
        tr = allres[name][1]
        pm = placebo(tr, ss, rng)
        pct = 100 * sum(m >= st["par_trade"] for m in pm) / len(pm)
        tr1 = run_setup(SETUPS[name], s1, minutes=mins)
        st1 = stats(tr1, days1)
        out["top3"].append(
            {
                "setup": name,
                "15m": st,
                "placebo_moy_par_trade": round(float(np.mean(pm)), 2),
                "placebo_pct_superieur": round(pct, 1),
                "controle_1m": st1,
                "trades_15m": [{k: v for k, v in t.items() if k not in ("idx",)} for t in tr],
                "trades_1m": [{k: v for k, v in t.items() if k not in ("idx",)} for t in tr1],
            }
        )

    rows = sorted(out["setups"].items(), key=lambda z: -z[1]["t"])
    print(f"Periode {out['periode']}")
    print(
        f"{'setup':58s} {'trades':>6s} {'/sem':>5s} {'net':>7s} {'/tr':>6s} {'%g':>5s} {'R':>6s} {'t':>6s} {'m1':>7s} {'m2':>7s} {'CALL t':>6s}"
    )
    for n, st in rows:
        print(
            f"{n[:58]:58s} {st['trades']:6d} {st['par_semaine']:5.2f} {st['net']:7.1f} {st['par_trade']:6.2f} "
            f"{st['gagnants_pct']:5.1f} {st['R_moyen']:6.3f} {st['t']:6.2f} {st['moitie1']:7.1f} {st['moitie2']:7.1f} {st['miroir_call_t']:6.2f}"
        )
    print("\nTop 3 eligibles (>= 2 trades par semaine) :")
    for x in out["top3"]:
        c1 = x["controle_1m"]
        print(
            f"- {x['setup']} : t {x['15m']['t']}, placebo {x['placebo_moy_par_trade']} par trade "
            f"({x['placebo_pct_superieur']} % des tirages font mieux) ; 1 min : {c1['trades']} trades, net {c1['net']}, t {c1['t']}"
        )
    if a.json:
        with open(a.json, "w") as f:
            json.dump(out, f, ensure_ascii=False, indent=1, default=str)


if __name__ == "__main__":
    main()
