"""Implementation de reference de l'indicateur « Institutional Order Flow Strength Classifier [LuxAlgo] ».

Outillage (regle 29) : ce script reproduit l'indicateur bougie par bougie pour verifier son exactitude.
Il ne calcule AUCUNE performance de trading (pas de taux de reussite des zones, pas de resultat d'entrees).

Deux modes :
- ``original`` : comportement EXACT du code du vendeur (tradingview/luxalgo_iofsc_original.pine), defauts
  compris (moyenne de volume qui inclut la bougie de zone, division par zero, distance negative, recherche
  sans limite, gestion memoire avec ``array.pop``, priorite a la recence, effacement a la meche) ;
- ``corrige`` : logique de tradingview/luxalgo_iofsc_corrige.pine, memes options que le Pine (C1-C6, E3, E4).
  Le mode « LuxAlgo d'origine » du Pine corrige (E7) correspond a ``corrige`` avec priorite="recence" et
  effacement="meche". E1 (dessin historique) et E2 (bougies closes) ne changent que l'affichage et le temps
  reel : sur des bougies closes, le calcul est le meme.

Conventions Pine reproduites (verifiees le 01/12/2026 sur EURONEXT:FCE1! en 1 minute, 21 253 bougies, par un
script sonde lance avec run-pine-indicator, sans rien enregistrer) :
- ``ta.pivothigh(n, n)`` : la bougie candidate doit avoir un haut >= aux n bougies PLUS ANCIENNES (egalite
  permise) et STRICTEMENT > aux n bougies plus recentes (0 ecart sur 1 580 pivots ; les variantes
  strict/strict, large/large et strict/large donnent 407, 580 et 803 ecarts). Idem en miroir pour
  ``ta.pivotlow`` (0 ecart).
- ``ta.crossover(a, b)`` : a > b sur la bougie, et a <= b sur la DERNIERE bougie precedente ou a et b
  n'etaient pas na (505 ecarts avec la formule naive a[1] <= b[1] sur une serie trouee de na). Les valeurs
  de b sont celles passees a l'appel (avant la remise a na apres une cassure).
- division : 1/0 = +infini (math.min(1/0, 1) = 1, et ``na()`` d'un infini vaut vrai), 0/0 = na.
- ``math.round(x, 1)`` : arrondi de 10 x x a l'entier, moitie loin de zero (45,25 -> 45,3 ; 0,15 -> 0,2) ;
  pas d'arrondi en deux etapes (verifie par les sommes de scores de la recette R6).
- historique 1 minute de TradingView pour le FCE1 au 01/12/2026 08h55 : premiere bougie le 26/10/2026 a
  08h00 (Paris), bar_index 21 253 ; le cache data/cache/FCE1_1m.csv a exactement le meme nombre de bougies
  sur cette periode. Le calcul part donc par defaut de cette date en 1 minute.

Usage :
  python3 scripts/luxalgo_iofsc.py --date 2026-11-30 [--tf 1m|15m] [--pivot 4] [--mode original|corrige]
         [--max-zones 8] [--tampon 8] [--priorite score|recence] [--effacement meche|cloture]
"""

import argparse
import math
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import List, Optional

import numpy as np
import pandas as pd

TZ = "Europe/Paris"
RACINE = Path(__file__).resolve().parent.parent
CACHE = {
    "1m": RACINE / "data" / "cache" / "FCE1_1m.csv",
    "15m": RACINE / "data" / "cache" / "FCE1_15m.csv",
}
# Debut de l'historique 1 minute de TradingView pour EURONEXT:FCE1! (mesure du 01/12/2026)
DEBUT_TV_1M = pd.Timestamp("2026-10-26 07:00:00", tz="UTC")
MEMOIRE_ACTIVES = (
    100  # mode corrige : nombre maximal de zones actives gardees (comme le Pine)
)


# ---------------------------------------------------------------------------------------------------------
# Primitives Pine
# ---------------------------------------------------------------------------------------------------------
def _nan(x) -> bool:
    return x is None or (isinstance(x, float) and math.isnan(x))


def pine_div(a: float, b: float) -> float:
    """Division Pine : flottants IEEE (1/0 = +inf, -1/0 = -inf, 0/0 = na)."""
    with np.errstate(divide="ignore", invalid="ignore"):
        return float(np.float64(a) / np.float64(b))


def pine_min(a: float, b: float) -> float:
    """math.min : na si un argument est na."""
    if _nan(a) or _nan(b):
        return math.nan
    return a if a <= b else b


def pine_round(x: float, precision: int = 1) -> float:
    """math.round(x, precision) de Pine : arrondi de x x 10^precision a l'entier, moitie loin de zero.

    Verifie sur TradingView (recette R6) : la somme des scores de 1 148 zones vaut 55 633,0 avec cette regle,
    55 637,3 avec un arrondi en deux etapes (2 x precision puis precision, convention de PineTS) : Pine
    n'arrondit PAS en deux etapes (48,0499999 donne 48,0).
    """
    if _nan(x) or math.isinf(x):
        return x
    scale = 10**precision
    return math.copysign(math.floor(abs(x) * scale + 0.5), x) / scale


def pivots(high: np.ndarray, low: np.ndarray, n: int):
    """ta.pivothigh(n, n) et ta.pivotlow(n, n), valeur placee sur la bougie de CONFIRMATION (n bougies apres).

    Haut pivot : >= aux n bougies plus anciennes, > strictement aux n bougies plus recentes (convention
    TradingView verifiee). Aucune lecture du futur : la valeur en t n'utilise que les bougies <= t.
    """
    N = len(high)
    ph = np.full(N, np.nan)
    pl = np.full(N, np.nan)
    w = 2 * n + 1
    if N >= w:
        hw = np.lib.stride_tricks.sliding_window_view(
            high, w
        )  # hw[k] = high[k .. k+2n], confirme en k+2n
        lw = np.lib.stride_tricks.sliding_window_view(low, w)
        ch, cl = hw[:, n], lw[:, n]
        okh = (ch >= hw[:, :n].max(axis=1)) & (ch > hw[:, n + 1 :].max(axis=1))
        okl = (cl <= lw[:, :n].min(axis=1)) & (cl < lw[:, n + 1 :].min(axis=1))
        ph[2 * n :][okh] = ch[okh]
        pl[2 * n :][okl] = cl[okl]
    return ph, pl


def sma(x: np.ndarray, n: int) -> np.ndarray:
    """ta.sma : na tant qu'il n'y a pas n valeurs."""
    return pd.Series(x, dtype=float).rolling(n, min_periods=n).mean().to_numpy()


# ---------------------------------------------------------------------------------------------------------
# Score
# ---------------------------------------------------------------------------------------------------------
def score_original(hauteur: float, distance: float, vol_rel: float) -> float:
    """calculateStrength du vendeur, sans garde (division par zero, distance negative, volume absent)."""
    disp = pine_min(pine_div(distance, hauteur * 5), 1.0)
    volf = pine_min(pine_div(vol_rel, 2.0), 1.0)
    return pine_round((disp * 0.6 + volf * 0.4) * 100, 1)


def score_corrige(
    hauteur: float, distance: float, vol_zone: float, moy_vol: float, tick: float
):
    """Score corrige. Renvoie (score, sans_volume).

    C2 : hauteur minimale d'un tick, distance negative ramenee a 0.
    C3 : sans volume (volume ou moyenne absente ou nulle) : eloignement seul, a 100 %.
    C1 : ``moy_vol`` doit etre la moyenne des 20 bougies PRECEDANT la bougie de zone (fait par l'appelant).
    """
    h = max(hauteur, tick)
    d = max(distance, 0.0)
    disp = min(d / (h * 5), 1.0)
    sans_vol = _nan(vol_zone) or _nan(moy_vol) or moy_vol <= 0
    if sans_vol:
        return pine_round(disp * 100, 1), True
    volf = min(vol_zone / moy_vol / 2.0, 1.0)
    return pine_round((disp * 0.6 + volf * 0.4) * 100, 1), False


# ---------------------------------------------------------------------------------------------------------
# Moteur bougie par bougie
# ---------------------------------------------------------------------------------------------------------
@dataclass
class Zone:
    id: int
    origine_idx: int
    creation_idx: int
    haut: float
    bas: float
    haussiere: bool
    score: float
    sans_volume: bool = False
    effacement_idx: Optional[int] = None
    retrait_idx: Optional[int] = (
        None  # retiree de la memoire alors qu'elle etait encore active
    )

    @property
    def active(self) -> bool:
        return self.effacement_idx is None and self.retrait_idx is None


@dataclass
class Resultat:
    index: pd.DatetimeIndex
    zones: List[Zone]
    reglages: dict
    barres: Optional[pd.DataFrame] = (
        None  # suivi bougie par bougie (export E6 et affichage)
    )
    affichees: Optional[list] = (
        None  # ids des zones affichees a chaque bougie (ordre d'affichage)
    )
    affichees_fin: tuple = ()  # ids des zones affichees a la derniere bougie
    forte_fin: Optional[int] = (
        None  # id de la zone « la plus forte » a la derniere bougie
    )

    def tableau(self) -> pd.DataFrame:
        return zones_en_tableau(self)


def _chevauche(z: Zone, a: Zone) -> bool:
    """Test de chevauchement du vendeur (bornes incluses)."""
    return (
        (z.haut <= a.haut and z.haut >= a.bas)
        or (z.bas <= a.haut and z.bas >= a.bas)
        or (z.haut >= a.haut and z.bas <= a.bas)
    )


def _selection(candidats: List[Zone], max_zones: int, masquer: bool) -> List[Zone]:
    affichees: List[Zone] = []
    for z in candidats:
        if len(affichees) >= max_zones:
            break
        if masquer and any(_chevauche(z, a) for a in affichees):
            continue
        affichees.append(z)
    return affichees


def calculer(
    df: pd.DataFrame,
    mode: str = "corrige",
    pivot: int = 5,
    max_zones: int = 5,
    tampon: int = 5,
    masquer_chevauchement: bool = True,
    priorite: str = "score",
    effacement: str = "meche",
    recherche_max: int = 300,
    tick: float = 0.5,
    suivi: bool = False,
) -> Resultat:
    """Calcule les zones sur ``df`` (index UTC, colonnes Open High Low Close Volume), bougie par bougie.

    ``suivi=True`` enregistre aussi, pour chaque bougie, les zones affichees, la plus forte et la zone creee
    (donnees de la fenetre de donnees du Pine, E6).
    """
    if mode not in ("original", "corrige"):
        raise ValueError("mode : original ou corrige")
    if priorite not in ("score", "recence") or effacement not in ("meche", "cloture"):
        raise ValueError("priorite : score|recence ; effacement : meche|cloture")
    orig = mode == "original"
    if orig:  # le code du vendeur n'a pas ces options
        priorite, effacement = "recence", "meche"
    par_score = priorite == "score"
    a_la_cloture = effacement == "cloture"

    o = df["Open"].to_numpy(float)
    h = df["High"].to_numpy(float)
    lo = df["Low"].to_numpy(float)
    c = df["Close"].to_numpy(float)
    v = df["Volume"].to_numpy(float) if "Volume" in df else np.full(len(df), np.nan)
    N = len(df)
    ph, pl = pivots(h, lo, pivot)
    vsma = sma(v, 20)

    last_hi = last_lo = math.nan
    last_hi_idx = last_lo_idx = -1
    # ta.crossover / crossunder : dernier couple (close, niveau) ou les deux n'etaient pas na
    prev_hi = prev_lo = None  # (close, niveau)

    toutes: List[Zone] = []
    liste: List[Zone] = []  # ordre du tableau Pine : index 0 = la plus recente
    lignes = [] if suivi else None
    affichees_par_barre = [] if suivi else None

    for t in range(N):
        if not math.isnan(ph[t]):
            last_hi, last_hi_idx = ph[t], t - pivot
        if not math.isnan(pl[t]):
            last_lo, last_lo_idx = pl[t], t - pivot

        bull = (
            (not math.isnan(last_hi))
            and c[t] > last_hi
            and prev_hi is not None
            and prev_hi[0] <= prev_hi[1]
        )
        bear = (
            (not math.isnan(last_lo))
            and c[t] < last_lo
            and prev_lo is not None
            and prev_lo[0] >= prev_lo[1]
        )
        if not math.isnan(last_hi):
            prev_hi = (c[t], last_hi)
        if not math.isnan(last_lo):
            prev_lo = (c[t], last_lo)

        cree: Optional[Zone] = None
        if bull or bear:
            longueur = t - (last_hi_idx if bull else last_lo_idx)
            if not orig:
                longueur = min(longueur, recherche_max)  # C4
            ob_idx = None
            extreme = math.nan
            for i in range(1, longueur + 1):
                j = t - i
                if bull:
                    if c[j] < o[j] and (ob_idx is None or lo[j] < extreme):
                        extreme, ob_idx = lo[j], i
                else:
                    if c[j] > o[j] and (ob_idx is None or h[j] > extreme):
                        extreme, ob_idx = h[j], i
            if bull:
                last_hi = math.nan
            else:
                last_lo = math.nan
            if ob_idx is not None:
                j = t - ob_idx
                haut, bas = h[j], lo[j]
                distance = (c[t] - haut) if bull else (bas - c[t])
                if orig:
                    moy = vsma[j]  # A3 : la moyenne inclut la bougie de zone
                    score = score_original(haut - bas, distance, pine_div(v[j], moy))
                    sans_vol = False
                else:
                    moy = (
                        vsma[j - 1] if j - 1 >= 0 else math.nan
                    )  # C1 : volSMA[obIdx + 1]
                    score, sans_vol = score_corrige(
                        haut - bas, distance, v[j], moy, tick
                    )
                cree = Zone(len(toutes), j, t, haut, bas, bool(bull), score, sans_vol)
                toutes.append(cree)
                liste.insert(0, cree)

        # Effacement (la zone creee sur la bougie est aussi testee, comme dans le Pine)
        nb_eff = 0
        for z in liste:
            if z.effacement_idx is None:
                if z.haussiere:
                    touche = (c[t] < z.bas) if a_la_cloture else (lo[t] < z.bas)
                else:
                    touche = (c[t] > z.haut) if a_la_cloture else (h[t] > z.haut)
                if touche:
                    z.effacement_idx = t
                    nb_eff += 1

        dernier = t == N - 1
        if orig:
            actives = [z for z in liste if z.effacement_idx is None]
            # affichage du vendeur : seulement a la derniere bougie (barstate.islast) ; calcule a chaque
            # bougie en suivi pour savoir ce que le vendeur montrerait si cette bougie etait la derniere
            affichees = (
                _selection(actives, max_zones, masquer_chevauchement)
                if (suivi or dernier)
                else None
            )
            fortes_cands = actives[:tampon]
        else:
            liste = [z for z in liste if z.effacement_idx is None]
            while len(liste) > MEMOIRE_ACTIVES:
                liste.pop().retrait_idx = t
            if suivi or dernier:
                cands = sorted(liste, key=lambda z: -z.score) if par_score else liste
                affichees = _selection(cands, max_zones, masquer_chevauchement)
                fortes_cands = affichees[:tampon]  # C6 : parmi les zones affichees

        if suivi or dernier:
            forte = None
            best = -1.0
            for z in fortes_cands:
                if z.score > best:  # strict, na exclu (comme le Pine)
                    best, forte = z.score, z
            if dernier:
                affichees_fin = tuple(z.id for z in affichees)
                forte_fin = forte.id if forte else None
        if suivi:
            lignes.append(
                (
                    cree.haut if cree else math.nan,
                    cree.bas if cree else math.nan,
                    cree.score if cree else math.nan,
                    (1 if cree.haussiere else -1) if cree else math.nan,
                    (t - cree.origine_idx) if cree else math.nan,
                    forte.haut if forte else math.nan,
                    forte.bas if forte else math.nan,
                    forte.score if forte else math.nan,
                    len(affichees),
                    nb_eff,
                )
            )
            affichees_par_barre.append(tuple(z.id for z in affichees))

        if orig:  # 4. gestion memoire du vendeur, reproduite telle quelle (A12)
            if len(liste) > 100:
                for i in range(len(liste) - 1, -1, -1):
                    if i >= len(liste):
                        raise IndexError(
                            "le code d'origine sortirait du tableau (erreur Pine)"
                        )
                    z = liste[i]
                    if z.effacement_idx is not None and len(liste) > 50:
                        del liste[i]
                    elif len(liste) > 100:
                        sortie = liste.pop()
                        if sortie.effacement_idx is None:
                            sortie.retrait_idx = t

    reglages = dict(
        mode=mode,
        pivot=pivot,
        max_zones=max_zones,
        tampon=tampon,
        masquer_chevauchement=masquer_chevauchement,
        priorite=priorite,
        effacement=effacement,
        recherche_max=None if orig else recherche_max,
        tick=tick,
    )
    barres = None
    if suivi:
        barres = pd.DataFrame(
            lignes,
            index=df.index,
            columns=[
                "cree_haut",
                "cree_bas",
                "cree_score",
                "cree_sens",
                "cree_recul",
                "forte_haut",
                "forte_bas",
                "forte_score",
                "nb_affichees",
                "nb_effacees",
            ],
        )
    if N == 0:
        affichees_fin, forte_fin = (), None
    return Resultat(
        df.index,
        toutes,
        reglages,
        barres,
        affichees_par_barre,
        affichees_fin,
        forte_fin,
    )


def zones_en_tableau(res: Resultat) -> pd.DataFrame:
    idx = res.index

    def heure(i):
        return idx[i] if i is not None else pd.NaT

    lignes = [
        dict(
            id=z.id,
            sens="haussiere" if z.haussiere else "baissiere",
            origine=heure(z.origine_idx),
            creation=heure(z.creation_idx),
            bas=z.bas,
            haut=z.haut,
            score=z.score,
            sans_volume=z.sans_volume,
            effacement=heure(z.effacement_idx),
            retrait=heure(z.retrait_idx),
            origine_idx=z.origine_idx,
            creation_idx=z.creation_idx,
            effacement_idx=z.effacement_idx,
            retrait_idx=z.retrait_idx,
        )
        for z in res.zones
    ]
    cols = [
        "id",
        "sens",
        "origine",
        "creation",
        "bas",
        "haut",
        "score",
        "sans_volume",
        "effacement",
        "retrait",
        "origine_idx",
        "creation_idx",
        "effacement_idx",
        "retrait_idx",
    ]
    return pd.DataFrame(lignes, columns=cols)


def zones_iofsc(df: pd.DataFrame, **options) -> pd.DataFrame:
    """Liste des zones : bougie d'origine, creation (cassure), haut, bas, sens, score, effacement (UTC)."""
    return zones_en_tableau(calculer(df, **options))


def actives_a(res: Resultat, t: int) -> List[Zone]:
    """Zones que le calcul declare actives a la bougie t (creees <= t, ni effacees ni retirees <= t)."""
    return [
        z
        for z in res.zones
        if z.creation_idx <= t
        and (z.effacement_idx is None or z.effacement_idx > t)
        and (z.retrait_idx is None or z.retrait_idx > t)
    ]


# ---------------------------------------------------------------------------------------------------------
# Donnees et ligne de commande
# ---------------------------------------------------------------------------------------------------------
def _lire(chemin: Path) -> pd.DataFrame:
    df = pd.read_csv(chemin, index_col=0)
    df.index = pd.to_datetime(df.index, utc=True)
    return df[~df.index.duplicated(keep="last")].sort_index()


def en_15m(df1: pd.DataFrame) -> pd.DataFrame:
    """Bougies 15 minutes (quarts d'heure ronds, comme TradingView) construites a partir des bougies 1 minute."""
    r = df1.resample("15min", label="left", closed="left")
    out = pd.DataFrame(
        {
            "Open": r["Open"].first(),
            "High": r["High"].max(),
            "Low": r["Low"].min(),
            "Close": r["Close"].last(),
            "Volume": r["Volume"].sum(),
        }
    )
    return out.dropna(subset=["Open"])


def charger(tf: str = "1m", depuis: Optional[str] = None) -> pd.DataFrame:
    """Cache du FCE1. En 15 minutes : cache 15m, complete (et remplace la ou il existe) par les bougies 1 minute
    regroupees, car le cache 15m peut s'arreter avant le cache 1 minute."""
    df = _lire(CACHE["1m"])
    if tf == "15m":
        d15 = en_15m(df)
        ancien = _lire(CACHE["15m"])
        df = pd.concat([ancien[ancien.index < d15.index[0]], d15])
    if depuis is None and tf == "1m":
        df = df[df.index >= DEBUT_TV_1M]
    elif depuis is not None:
        df = df[df.index >= pd.Timestamp(depuis, tz=TZ).tz_convert("UTC")]
    return df


def _fmt(ts) -> str:
    if ts is pd.NaT or pd.isna(ts):
        return "-"
    return ts.tz_convert(TZ).strftime("%d/%m %H:%M")


def main(argv=None):
    p = argparse.ArgumentParser(
        description="Zones IOFSC (d'apres LuxAlgo) d'une seance du FCE1, heures de Paris"
    )
    p.add_argument("--date", required=True, help="AAAA-MM-JJ")
    p.add_argument("--tf", default="1m", choices=["1m", "15m"])
    p.add_argument("--pivot", type=int, default=5)
    p.add_argument("--mode", default="corrige", choices=["original", "corrige"])
    p.add_argument("--max-zones", type=int, default=5)
    p.add_argument("--tampon", type=int, default=5)
    p.add_argument("--priorite", default="score", choices=["score", "recence"])
    p.add_argument("--effacement", default="meche", choices=["meche", "cloture"])
    p.add_argument("--recherche-max", type=int, default=300)
    p.add_argument(
        "--depuis",
        default=None,
        help="debut du calcul (AAAA-MM-JJ), defaut : debut TradingView 1m",
    )
    a = p.parse_args(argv)

    df = charger(a.tf, a.depuis)
    fin = pd.Timestamp(a.date, tz=TZ) + pd.Timedelta(days=1)
    df = df[df.index < fin.tz_convert("UTC")]
    debut = pd.Timestamp(a.date, tz=TZ).tz_convert("UTC")
    if not (df.index >= debut).any():
        print(f"Aucune bougie {a.tf} le {a.date} dans le cache.")
        return 1
    res = calculer(
        df,
        mode=a.mode,
        pivot=a.pivot,
        max_zones=a.max_zones,
        tampon=a.tampon,
        priorite=a.priorite,
        effacement=a.effacement,
        recherche_max=a.recherche_max,
        suivi=True,
    )
    tab = res.tableau()
    i0 = int(np.searchsorted(df.index.values, debut.to_datetime64()))
    seance = tab[tab.creation_idx >= i0]
    anciennes = tab[
        (tab.creation_idx < i0)
        & (tab.effacement_idx.isna() | (tab.effacement_idx >= i0))
        & (tab.retrait_idx.isna() | (tab.retrait_idx >= i0))
    ]
    r = res.reglages
    print(
        f"IOFSC {a.mode} {a.tf} le {a.date} : pivot {r['pivot']}, max zones {r['max_zones']}, tampon "
        f"{r['tampon']}, priorite {r['priorite']}, effacement {r['effacement']} "
        f"(calcul depuis {_fmt(df.index[0])}, {len(df)} bougies)"
    )
    print(
        "Heures : ouverture de la bougie (Paris). Une zone est connue a la CLOTURE de sa bougie de creation."
    )
    print(f"Zones plus anciennes encore actives a l'ouverture : {len(anciennes)}")
    entete = (
        f"{'id':>5} {'sens':<10} {'origine':<12} {'creation':<12} {'bas':>8} {'haut':>8} {'score':>7}  "
        f"{'effacement':<12} retrait"
    )

    def ligne(z):
        sv = " (sans volume)" if z.sans_volume else ""
        return (
            f"{z.id:>5} {z.sens:<10} {_fmt(z.origine):<12} {_fmt(z.creation):<12} {z.bas:>8.1f} "
            f"{z.haut:>8.1f} {z.score:>6.1f}%  {_fmt(z.effacement):<12} {_fmt(z.retrait)}{sv}"
        )

    print(f"Zones creees pendant la seance ({len(seance)}) :")
    print(entete)
    for _, z in seance.iterrows():
        print(ligne(z))
    der = res.affichees[-1]
    print(
        f"Zones affichees a la derniere bougie ({_fmt(df.index[-1])}), ordre d'affichage :"
    )
    print(entete)
    par_id = tab.set_index("id", drop=False)
    for i in der:
        print(ligne(par_id.loc[i]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
