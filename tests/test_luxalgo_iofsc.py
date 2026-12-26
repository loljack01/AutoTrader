"""Recette de l'implementation de reference de l'indicateur IOFSC (d'apres LuxAlgo), criteres R1 a R4.

Outillage (regle 29) : exactitude de l'indicateur seulement, aucune performance de trading.
Audit : docs/audit_indicateur_luxalgo_iofsc_2026-12-01.md.
"""

import math
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import luxalgo_iofsc as L  # noqa: E402


# ---------------------------------------------------------------------------------------------------------
# Series construites a la main
# ---------------------------------------------------------------------------------------------------------
def _df(barres):
    idx = pd.date_range("2026-01-05 08:00", periods=len(barres), freq="min", tz="UTC")
    return pd.DataFrame(
        barres, columns=["Open", "High", "Low", "Close", "Volume"], index=idx
    )


PLAT = (
    100.0,
    100.5,
    99.5,
    100.0,
    10.0,
)  # doji : ni rouge ni vert, aucun pivot (hauts et bas egaux)
MOTIF = [
    (100.0, 101.0, 99.0, 100.5, 10.0),  # 30 vert
    (100.5, 103.0, 100.0, 102.5, 10.0),  # 31 vert
    (
        102.5,
        105.0,
        102.0,
        104.0,
        10.0,
    ),  # 32 vert, sommet pivot (confirme en 34 avec pivot 2)
    (104.0, 104.5, 101.0, 101.5, 10.0),  # 33 rouge
    (101.5, 102.0, 99.0, 99.5, 15.0),  # 34 rouge au plus bas creux : bougie de zone
    (99.5, 100.5, 98.5, 100.0, 10.0),  # 35 vert
    (100.0, 104.0, 99.8, 103.8, 10.0),  # 36 vert
    (
        103.8,
        107.0,
        103.5,
        106.5,
        10.0,
    ),  # 37 vert, cloture 106,5 > 105 : cassure haussiere
]


def _scenario(suite=()):
    return _df([PLAT] * 30 + MOTIF + list(suite))


def _zone_34(res):
    zs = [z for z in res.zones if z.origine_idx == 34]
    assert len(zs) == 1
    return zs[0]


# ---------------------------------------------------------------------------------------------------------
# R1 : fidelite au Pine (conventions et scenario de base, deux modes)
# ---------------------------------------------------------------------------------------------------------
def test_r1_pivot_egalites_convention_tradingview():
    # haut 105 en 2 ; a gauche un haut egal (permis), a droite un haut egal (interdit)
    high = np.array([105.0, 104.0, 105.0, 104.0, 103.0, 102.0, 101.0])
    low = high - 1
    ph, _ = L.pivots(high, low, 2)
    assert (
        ph[4] == 105.0
    )  # candidat 2 : gauche 105 (egal, permis), droite 104 et 103 (strictement plus bas)
    assert np.isnan(ph[2])  # candidat 0 n'a pas 2 bougies a gauche
    high2 = np.array([100.0, 101.0, 105.0, 105.0, 103.0, 102.0, 101.0])
    ph2, _ = L.pivots(high2, high2 - 1, 2)
    assert np.isnan(ph2[4])  # candidat 2 : egal a droite -> pas pivot
    assert ph2[5] == 105.0  # candidat 3 : egal a gauche -> pivot
    # aucune lecture du futur : ajouter des bougies ne change pas les pivots deja confirmes
    ph3, _ = L.pivots(np.r_[high2, 200.0, 50.0], np.r_[high2, 200.0, 50.0] - 1, 2)
    assert np.array_equal(np.isnan(ph3[:7]), np.isnan(ph2)) and ph3[5] == 105.0


@pytest.mark.parametrize("mode,score", [("original", 47.3), ("corrige", 48.0)])
def test_r1_scenario_cassure_haussiere(mode, score):
    res = L.calculer(_scenario(), mode=mode, pivot=2)
    z = _zone_34(res)
    assert (z.creation_idx, z.haut, z.bas, z.haussiere) == (37, 102.0, 99.0, True)
    assert z.score == score
    assert z.effacement_idx is None and not z.sans_volume
    tab = L.zones_iofsc(_scenario(), mode=mode, pivot=2)
    ligne = tab[tab.origine_idx == 34].iloc[0]
    assert (
        ligne.origine == _scenario().index[34]
        and ligne.creation == _scenario().index[37]
    )


def test_r1_une_seule_cassure_par_pivot():
    # apres la cassure, le sommet est remis a na : une seconde cloture au-dessus ne cree rien
    suite = [(106.5, 106.8, 105.5, 105.8, 10.0), (105.8, 107.2, 105.6, 107.0, 10.0)]
    res = L.calculer(_scenario(suite), mode="original", pivot=2)
    assert [z.creation_idx for z in res.zones if z.haussiere] == [37]


def test_r1_nouveau_sommet_apres_cassure():
    # Pine : ta.crossover compare a la derniere bougie ou les deux series n'etaient pas na. Apres la cassure
    # de 37, le sommet est na ; le nouveau sommet 108 (bougie 38) est confirme en 40 (cloture 107,1, sous
    # 108 : une cloture ne peut pas depasser un sommet plus haut que la bougie). La cassure vient en 41.
    suite = [
        (106.5, 108.0, 106.0, 107.5, 10.0),
        (107.5, 107.5, 106.2, 106.4, 10.0),
        (106.4, 107.2, 106.3, 107.1, 10.0),
        (107.1, 108.8, 107.0, 108.5, 10.0),
    ]
    res = L.calculer(_scenario(suite), mode="original", pivot=2)
    hauss = [(z.origine_idx, z.creation_idx) for z in res.zones if z.haussiere]
    assert hauss == [
        (34, 37),
        (39, 41),
    ]  # 39 : seule bougie rouge entre le sommet 38 et la cassure


# ---------------------------------------------------------------------------------------------------------
# R2 : formule du score
# ---------------------------------------------------------------------------------------------------------
def test_r2_arrondi_pine():
    assert L.pine_round(45.25, 1) == 45.3
    assert (
        L.pine_round(0.15, 1) == 0.2
    )  # 0,15 binaire = 0,1499... ; TradingView donne 0,2 (verifie)
    assert L.pine_round(47.268, 1) == 47.3
    assert L.pine_round(-6.25, 1) == -6.3
    # pas d'arrondi en deux etapes (verifie sur TradingView par les sommes de scores, recette R6)
    assert L.pine_round(48.049999999, 1) == 48.0


def test_r2_nominal():
    # hauteur 3, distance 4,5 -> eloignement 0,3 ; volume 15 / moyenne 10 = 1,5 -> 0,75
    assert L.score_corrige(3.0, 4.5, 15.0, 10.0, 0.5) == (48.0, False)
    assert L.score_original(3.0, 4.5, 1.5) == 48.0


def test_r2_plafonds():
    assert L.score_corrige(1.0, 50.0, 100.0, 10.0, 0.5) == (100.0, False)
    assert L.score_original(1.0, 50.0, 10.0) == 100.0
    assert L.score_corrige(1.0, 2.5, 100.0, 10.0, 0.5) == (70.0, False)  # 0,5 x 60 + 40


def test_r2_hauteur_nulle():
    # origine : 2/0 = +infini -> eloignement plafonne a 1 ; 0/0 = na -> score na (A4)
    assert L.score_original(0.0, 2.0, 1.0) == 80.0
    assert math.isnan(L.score_original(0.0, 0.0, 1.0))
    # corrige : hauteur minimale d'un tick (0,5) -> 2 / 2,5 = 0,8
    assert L.score_corrige(0.0, 2.0, 10.0, 10.0, 0.5) == (68.0, False)
    assert L.score_corrige(0.0, 0.0, 10.0, 10.0, 0.5) == (20.0, False)


def test_r2_distance_negative():
    assert L.score_original(3.0, -1.5, 1.0) == 14.0  # -0,1 x 60 + 20 (A5)
    assert L.score_corrige(3.0, -1.5, 10.0, 10.0, 0.5) == (20.0, False)


def test_r2_sans_volume():
    assert L.score_corrige(3.0, 4.5, math.nan, math.nan, 0.5) == (30.0, True)
    assert L.score_corrige(3.0, 4.5, 0.0, 0.0, 0.5) == (30.0, True)
    assert math.isnan(L.score_original(3.0, 4.5, math.nan))  # A6
    df = _scenario().assign(Volume=np.nan)
    z = _zone_34(L.calculer(df, mode="corrige", pivot=2))
    assert z.sans_volume and z.score == 30.0
    assert math.isnan(_zone_34(L.calculer(df, mode="original", pivot=2)).score)


def test_r2_moyenne_de_volume_hors_bougie_de_zone():
    # bougie de zone a 5 fois la moyenne des 19 autres (volume 50 contre 10)
    barres = [PLAT] * 30 + [
        b if i != 4 else b[:4] + (50.0,) for i, b in enumerate(MOTIF)
    ]
    df = _df(barres)
    # origine (A3) : moyenne des 20 bougies DONT la zone = (19 x 10 + 50) / 20 = 12 -> 50/12 = 4,17 fois
    # corrige (C1) : moyenne des 20 bougies precedentes = 10 -> 5 fois
    vs = L.sma(df.Volume.to_numpy(float), 20)
    assert vs[34] == 12.0 and vs[33] == 10.0
    # avec un volume 25 : origine 25/10,75 = 2,33 -> plafonne ; corrige 2,5 -> plafonne. On prend 18 :
    barres = [PLAT] * 30 + [
        b if i != 4 else b[:4] + (18.0,) for i, b in enumerate(MOTIF)
    ]
    df = _df(barres)
    zo = _zone_34(L.calculer(df, mode="original", pivot=2))
    zc = _zone_34(L.calculer(df, mode="corrige", pivot=2))
    assert (
        zo.score
        == L.pine_round((0.3 * 0.6 + min(18 / 10.4 / 2, 1) * 0.4) * 100, 1)
        == 52.6
    )
    assert zc.score == L.pine_round((0.3 * 0.6 + 18 / 10 / 2 * 0.4) * 100, 1) == 54.0


def test_r2_recherche_limitee():
    # C4 : la bougie de zone est cherchee sur au plus recherche_max bougies avant la cassure (37)
    df = _scenario()
    assert not [
        z
        for z in L.calculer(df, mode="corrige", pivot=2, recherche_max=2).zones
        if z.creation_idx == 37
    ]
    z = [
        z
        for z in L.calculer(df, mode="corrige", pivot=2, recherche_max=4).zones
        if z.creation_idx == 37
    ]
    assert [x.origine_idx for x in z] == [
        34
    ]  # 36 a 33 lues : rouges 33 et 34, plus bas creux en 34
    z = [
        z
        for z in L.calculer(df, mode="corrige", pivot=2, recherche_max=3).zones
        if z.creation_idx == 37
    ]
    assert [x.origine_idx for x in z] == [34]


# ---------------------------------------------------------------------------------------------------------
# R4 : effacement, priorite, chevauchement
# ---------------------------------------------------------------------------------------------------------
SUITE_EFFACEMENT = [
    (106.0, 106.2, 101.0, 101.5, 10.0),  # 38
    (101.5, 101.8, 98.8, 100.0, 10.0),  # 39 meche sous 99, cloture au-dessus
    (100.0, 100.4, 99.2, 99.6, 10.0),  # 40
    (99.6, 99.9, 98.6, 98.9, 10.0),  # 41 cloture sous 99
]


def test_r4_effacement_meche_et_cloture():
    df = _scenario(SUITE_EFFACEMENT)
    assert _zone_34(L.calculer(df, mode="original", pivot=2)).effacement_idx == 39
    assert (
        _zone_34(
            L.calculer(df, mode="corrige", pivot=2, effacement="meche")
        ).effacement_idx
        == 39
    )
    assert (
        _zone_34(
            L.calculer(df, mode="corrige", pivot=2, effacement="cloture")
        ).effacement_idx
        == 41
    )


def _z(i, haut, bas, score, haussiere=True):
    return L.Zone(i, 0, i, haut, bas, haussiere, score)


def test_r4_priorite_et_chevauchement():
    a = _z(0, 102.0, 100.0, 90.0)  # ancienne et forte
    b = _z(1, 103.0, 101.0, 20.0)  # recente et faible, chevauche a
    c = _z(2, 111.0, 110.0, 50.0)  # recente, isolee
    recence = [c, b, a]  # ordre du tableau Pine : la plus recente d'abord
    par_score = sorted(recence, key=lambda z: -z.score)
    ids = lambda zs: [z.id for z in zs]  # noqa: E731
    assert ids(L._selection(recence, 5, True)) == [2, 1]  # a masquee par b (A8)
    assert ids(L._selection(par_score, 5, True)) == [0, 2]  # b masquee par a (E3)
    assert ids(L._selection(recence, 5, False)) == [2, 1, 0]
    assert ids(L._selection(recence, 1, True)) == [2]
    assert ids(L._selection(par_score, 1, True)) == [0]
    # bornes incluses : une zone qui touche une autre est masquee (comme le vendeur)
    d = _z(3, 100.0, 99.0, 10.0)
    assert ids(L._selection([a, d], 5, True)) == [0]


def _donnees_reelles(depuis="2026-11-26"):
    if not L.CACHE["1m"].exists():
        pytest.skip("cache 1 minute absent")
    df = L.charger("1m", depuis)
    fin = pd.Timestamp("2026-12-02", tz=L.TZ).tz_convert("UTC")
    return df[df.index < fin]


@pytest.mark.parametrize("priorite", ["score", "recence"])
def test_r4_invariants_affichage_donnees_reelles(priorite):
    df = _donnees_reelles()
    res = L.calculer(
        df,
        mode="corrige",
        pivot=4,
        max_zones=8,
        tampon=8,
        priorite=priorite,
        suivi=True,
    )
    par_id = {z.id: z for z in res.zones}
    for t, ids in enumerate(res.affichees):
        zs = [par_id[i] for i in ids]
        assert len(zs) <= 8
        assert all(
            (z.effacement_idx is None or z.effacement_idx > t)
            and (z.retrait_idx is None or z.retrait_idx > t)
            for z in zs
        )
        assert all(z.creation_idx <= t for z in zs)
        for i, z in enumerate(zs):
            assert not any(L._chevauche(z, y) for y in zs[:i])
        cle = (
            [-z.score for z in zs]
            if priorite == "score"
            else [-z.creation_idx for z in zs]
        )
        assert cle == sorted(cle)
        # C6 : la plus forte est choisie parmi les zones affichees
        fs = res.barres.forte_score.iloc[t]
        if zs:
            assert fs == max(z.score for z in zs[:8])
        else:
            assert np.isnan(fs)


# ---------------------------------------------------------------------------------------------------------
# R3 : aucune lecture du futur, seances du 30/11 et du 01/12, pivot 4, chaque minute
# ---------------------------------------------------------------------------------------------------------
def _cle(z):
    return (
        z.origine_idx,
        z.creation_idx,
        z.haut,
        z.bas,
        z.haussiere,
        z.score,
        z.sans_volume,
    )


@pytest.mark.parametrize("mode", ["original", "corrige"])
def test_r3_aucune_lecture_du_futur(mode):
    df = _donnees_reelles()
    opts = dict(mode=mode, pivot=4, max_zones=8, tampon=8)
    complet = L.calculer(df, suivi=True, **opts)
    par_id = {z.id: z for z in complet.zones}
    seances = (df.index >= pd.Timestamp("2026-11-30", tz=L.TZ)).nonzero()[0]
    assert len(seances) > 800  # 30/11 complet (837 minutes) + 01/12 disponible
    verifiees = 0
    for k in seances:  # chaque minute, sans echantillonnage
        tronque = L.calculer(df.iloc[: k + 1], **opts)
        actives_t = sorted(_cle(z) for z in tronque.zones if z.active)
        actives_c = sorted(_cle(z) for z in L.actives_a(complet, k))
        assert actives_t == actives_c, f"zones actives differentes a {df.index[k]}"
        aff_t = [
            _cle(z)
            for z in (
                next(x for x in tronque.zones if x.id == i)
                for i in tronque.affichees_fin
            )
        ]
        aff_c = [_cle(par_id[i]) for i in complet.affichees[k]]
        assert aff_t == aff_c, f"zones affichees differentes a {df.index[k]}"
        ligne = complet.barres.iloc[k]
        if tronque.forte_fin is None:
            assert np.isnan(ligne.forte_score)
        else:
            f = next(x for x in tronque.zones if x.id == tronque.forte_fin)
            assert (f.haut, f.bas, f.score) == (
                ligne.forte_haut,
                ligne.forte_bas,
                ligne.forte_score,
            )
        verifiees += 1
    assert verifiees == len(seances)


def test_r7_zone_du_30_11():
    df = _donnees_reelles("2026-10-26")
    for mode, score in [("original", 97.4), ("corrige", 98.2)]:
        tab = L.zones_iofsc(df, mode=mode, pivot=4, max_zones=8, tampon=8)
        z = tab[
            (tab.bas == 8158.0)
            & (tab.haut == 8159.5)
            & (tab.origine == pd.Timestamp("2026-11-30 11:01", tz=L.TZ))
        ]
        assert len(z) == 1
        z = z.iloc[0]
        assert z.sens == "haussiere" and z.creation == pd.Timestamp(
            "2026-11-30 11:11", tz=L.TZ
        )
        assert z.score == score
