"""Rejeu « comme en direct » d'une seance du FCE1, minute par minute, sans regarder la suite (outillage),
avec la version filtree du test 16 (suivi en avant, docs/test_16_filtres_en_avant_fige_2026-11-29.md).

Applique mecaniquement la methode des tableaux apres coup (regle 37, frais regle 41) avec SEULEMENT les
niveaux enregistres avant la seance dans data/niveaux_cles.csv (colonne fixe_le avant 8h00 le jour meme ;
un niveau ajoute pendant la seance est ignore). A chaque minute, le programme ne connait que
les barres deja passees : les decisions sont prises a la cloture de chaque bougie 15m (8h15 a 21h30), le stop
et la cible sont surveilles minute par minute ensuite.

Methode de base (celle des tableaux) :
- Zones : lignes « jour » de la seance (plage « A-B » de la raison qui CONTIENT le niveau, sinon le niveau
  seul ; un niveau contenu dans une autre zone est fusionne avec elle) ; les zones de plusieurs mois servent
  seulement de cible quand aucune zone du jour n'existe dans le sens du trade.
- Put sur retournement : la bougie 15m monte jusqu'a une zone (plus haut >= bas de zone) et cloture SOUS
  la zone. Call sur retournement : le plus bas descend jusqu'a une zone (plus bas <= haut de zone) et cloture
  AU-DESSUS. Stop 2 points au-dela de l'extreme de la bougie.
  Regle 61 (correction D1, 01/12/2026) : le prix doit ARRIVER du bon cote : la bougie (15m, ou glissante de
  15 minutes en version minute) a ouvert au plus au haut de la zone pour un put, au moins au bas de la zone pour
  un call. Une traversee venue de l'autre cote n'est plus un retournement (elle reste une cassure si elle
  franchit le bord de 3 points). Option --avant-d1 : ancienne detection, pour reproduire les resultats passes.
- Call sur cassure : cloture precedente <= haut de zone et cloture >= haut de zone + 3 ; stop 2 points sous le
  bas de la zone (put : symetrique).
- Cible : la premiere zone dans le sens du trade (son bord le plus proche ; depuis l'interieur d'une zone, son
  bord oppose) ; pas de trade si la cible est a 3 points ou moins. Sortie au plus tard a 22h00.
- Une position a la fois ; stop et cible dans la meme minute : stop d'abord ; frais 1 point.

Version filtree (test 16, figee le 29/11/2026 avant toute donnee en avant) = base + 2 filtres (F1, F4) :
- F1 : un retournement exige une cloture a au moins 2 points au-dela du bord (put : cloture <= bas - 2 ;
  call : cloture >= haut + 2). Les cassures (deja 3 points) ne changent pas.
- F2 : SUPPRIME avant le depart du suivi (decision de l'utilisateur du 29/11/2026, « 1 ») : plus de filtre
  « zone pivot » (les zones pivots restent affichees pour information).
- F3 : SUPPRIME avant le depart du suivi (decision du 29/11/2026, « retirer F3 ») : la relecture des trades
  de la semaine montrait l'inverse de son idee.
- F4 : pas d'entree sur une cloture situee dans les 15 minutes avant une annonce de forte importance
  (heures donnees par --annonces HH:MM,HH:MM ; sans cette option, F4 n'est pas applique et c'est affiche).
La version filtree a sa propre position (une a la fois), independante de la base.

Version minute (test 16, ajoutee le 29/11/2026 avant toute donnee en avant, decision « On est en minutes par
minutes. Corrige ») : memes regles que la base, mais la decision se prend a la cloture de CHAQUE minute (8h15
a 21h30) sur une bougie glissante faite des 15 dernieres minutes (plus haut, plus bas, cloture de la minute) ;
un signal exige que la cloture de la minute franchisse le niveau (la minute precedente etait de l'autre cote) ;
stops et cibles comme la base. Sa propre position, independante des deux autres.

Version minute + R1 (test 16, ajoutee le 29/11/2026 avant toute donnee en avant, decision « option 1 avec R1,
retirer F3 ») : la version minute, sans aucun retournement (rejet ou rebond) contre le mouvement des 60
dernieres minutes (cloture de la minute comparee a celle d'il y a 60 minutes, ou a la premiere cloture de la
seance avant 9h00) ; les cassures ne sont pas concernees. Sa propre position.

Version minute + R1 + R4 (test 16, ajoutee le 29/11/2026 avant toute donnee en avant, decision « 1a, 2a »,
regle 49) : la version minute + R1, sans aucune entree (retournement ou cassure) a la cloture d'une minute
comprise entre 17h15 et 17h45 inclus (fixing) ; sorties inchangees. Sa propre position. C'est le resultat
presente dans les analyses de seance ; les autres versions servent de comparaison.

Version minute + R1 + R7c (test 16, ajoutee le 29/11/2026 avant toute donnee en avant, decision « Ajoute R1 +
R7c au suivi du test 16 », regle 54) : la version minute + R1, sans cassure qui soit A LA FOIS un premier
passage (la borne cassee, haut de zone pour un call, bas pour un put, a ete franchie 2 fois ou moins par les
clotures 1 minute de la seance avant cette minute) ET faite pres de l'extreme du jour (cloture de la minute a
2 points ou moins du plus haut du jour pour un call, du plus bas pour un put, ou au-dela) ; retournements non
concernes ; pas de R4. Sa propre position. Comparaison seulement.

Versions d'information (test 16, ajoutees le 29/11/2026 avant toute donnee en avant, decision « a », regle 55) :
sept autres versions sont calculees et enregistrees, SANS verdict : minute + R1 + R4 + R7c, minute + R1 + R4 +
R7b, minute + R1 + R4 + R7a, minute + R1 + R7a, minute + R1 + R7b, minute + R1 + R7 et minute + R1 + R4 + R7.
R7 : cassure bloquee si la borne a ete franchie 2 fois ou moins avant OU si la minute clot a 2 points ou moins
de l'extreme du jour ; R7a : seulement la condition de l'extreme du jour ; R7b : seulement si la borne n'a
jamais ete franchie avant ; R7c : les deux conditions de R7 a la fois. Les faire passer en version jugee
demande une decision ecrite un dimanche et leur propre periode en avant.

Versions d'information de la regle 66 (decision de l'utilisateur du 02/12/2026, limite levee ; comptees des le 03/12/2026) :
sept pistes de l'analyste du 02/12, ajoutees a minute + R1 + R4, sans verdict : stopzone (stop d'un rebond ou d'un rejet
au-dela de toute la zone), cassestops (cassure d'une zone de stops ecrite la veille, dans le sens des stops), volsec
(rebond ou rejet seulement si le volume des 5 minutes d'avant est sous 0,8 fois celui des 30 minutes precedentes),
interieur (rebond ou rejet venu de l'interieur de la zone traite comme une cassure), attente (signal bloque par la regle
35 pris a la premiere minute permise, au plus 15 minutes apres, si le prix est encore du bon cote), plusieursmois (zones
de plusieurs mois aussi niveaux d'entree), r1lente (cassure lente de la regle 63 soumise a R1). --pistes les affiche
pour une seance anterieure (dans l'echantillon, non enregistrees) ; --detail affiche leurs trades.

Versions d'information de la regle 67 (decision du 03/12/2026, limite levee ; comptees des le 04/12/2026) : rapport1,
origine, plafond, f1minute, pause, r1premier, rebondmeche et remed (voir PISTES67 et docs/regles_execution.md, regle 67).

Regle 71 (decision du 06/12/2026) : versions d'information R1+R7, R1+R7a, R1+R7b, R1+R4+R7, R1+R4+R7a, pause, rapport1,
r1premier et f1minute arretees a partir du 07/12 (STOPPED71) ; affichage seulement : zone de stops de la veille et structure
3h dans la ligne « lisible a l'entree », minutes manquantes de la seance ; --detail couvre aussi R7 et les regles 63/65.

Regle 72 (decision du 07/12/2026, limite levee ; comptees des le 07/12) : versions d'information balayee (pas d'entree dans
une zone de stops de la veille deja balayee dans la seance) et reglement (pas d'entree si le stop est a moins de 2 points
du reglement de la veille).

Usage : python3 -W ignore scripts/rejeu_fce1.py 2026-11-27 [--annonces 08:45,14:30] [--json f.json] [--suivi] [--avant-d1] [--avant-d3] [--pistes] [--detail]
  --suivi : ajoute les trades de la seance (les six versions jugees et les sept d'information, plus les trois
  versions d'information de la regle 63 a partir du 02/12/2026 : aimant, lente, r1annonce) a data/suivi_test16_filtres.csv (une seule fois
  par date ; refuse les seances anterieures au 01/12/2026, nouveau depart du suivi apres la correction D1,
  regle 61 ; les trades du 30/11 avec l'ancienne detection sont archives dans data/suivi_test16_filtres_avant_d1.csv).
"""

import csv
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd

from data import cache

TZ = "Europe/Paris"
# FCE central order book, Euronext 2026 calendar and derivatives schedule:
# https://live.euronext.com/en/resources/trading-hours-holidays
# https://live.euronext.com/sites/default/files/documentation/product/euronext-derivatives-trading-hours-20261019.pdf
# Explicit dates only: do not infer a holiday from a truncated market feed.
HALF_DAYS = frozenset({"2026-12-24", "2026-12-31"})


def session_end(day):
    hour = "14:00" if str(day) in HALF_DAYS else "22:00"
    return pd.Timestamp(f"{day} {hour}", tz=TZ)


def session_minutes(day):
    return pd.date_range(
        pd.Timestamp(f"{day} 08:00", tz=TZ),
        session_end(day),
        freq="1min",
        inclusive="left",
    )


def session_exit(d, *, now=None):
    """A minute is labelled by its start; only the scheduled final bar closes a trade."""
    last = d.index[-1].tz_convert(TZ)
    end = session_end(last.strftime("%Y-%m-%d"))
    now = pd.Timestamp.now(tz=TZ) if now is None else now
    if last == end - pd.Timedelta(minutes=1) and now >= end:
        return f"fin {end.hour}h", f"{end:%H:%M}"
    return "ouvert", f"{last:%H:%M}"


COST, MARGIN, BREAK, MIN_TGT = 1.0, 2.0, 3.0, 3.0
F1_DIST, F4_MIN = 2.0, 15
FIRST_FORWARD = "2026-12-01"  # regle 61 : le suivi du test 16 repart le 01/12/2026 avec la correction D1
# Correction D1 (regle 61, decision de l'utilisateur du 01/12/2026) : un retournement exige que le prix arrive du bon
# cote de la zone (bougie glissante de 15 minutes, ou bougie 15m, OUVERTE au plus au haut de la zone pour un put,
# au moins au bas de la zone pour un call). --avant-d1 rejoue l'ancienne detection, pour reproduire les resultats
# anterieurs au 01/12/2026.
D1 = "--avant-d1" not in sys.argv
# Correction D3 (regle 64, decision de l'utilisateur du 01/12/2026) : le rejeu applique les exclusions d'entree de la
# regle 35 a toutes les versions : 15h30-15h45, 17h30-17h35 et 15 minutes avant et apres chaque annonce de forte
# importance (--annonces) ; la minute de 9h00 reste permise et signalee (regle 37). --avant-d3 rejoue sans ces
# exclusions, pour reproduire les resultats anterieurs.
D3 = "--avant-d3" not in sys.argv
D3_MIN = 15
# Regle 63 (decision de l'utilisateur du 01/12/2026, limite levee) : trois versions d'information de plus, sans
# verdict, ajoutees a minute + R1 + R4 et calculees seulement pour les seances a partir du 02/12/2026 :
# aimant (D1), lente (D2) et r1annonce (D3). Parametres fixes le 01/12 avant toute donnee en avant.
CAND_START, AIMANT_N, LENTE_MIN, ANNONCE_MIN = "2026-12-02", 4, 5, 60
# Regle 65 (decision de l'utilisateur du 02/12/2026, « Leve », limite levee) : trois versions d'information de plus,
# ajoutees a minute + R1 + R4, des la seance du 02/12/2026 : bornes (A : sommets et creux egaux a EGAL_PTS pres formes
# depuis 8h00, pivots 15m confirmes), zonestops (B : pas d'entree dans une zone de stops ecrite la veille) et milieu
# (C : pas d'entree sur une borne situee dans la bande centrale de MILIEU_FRAC du range du jour, range >= MILIEU_MIN).
EGAL_PTS, MILIEU_FRAC, MILIEU_MIN = 2.0, 0.30, 20.0
# Regle 66 (decision de l'utilisateur du 02/12/2026, « Leve la regle et mets a jour toutes les pistes », puis « Info en
# suivi » et « Des le 03/12 ») : sept versions d'information de plus, ajoutees a minute + R1 + R4, sans verdict, comptees
# a partir de la seance du 03/12/2026 (les pistes viennent de la seance du 02/12 : --pistes les montre pour une seance
# anterieure, « dans l'echantillon », sans les enregistrer) : stopzone, cassestops, volsec, interieur, attente,
# plusieursmois, r1lente. Parametres fixes le 02/12 au soir avant toute donnee en avant.
CAND2_START, VOLSEC_N, VOLSEC_REF, VOLSEC_RATIO, ATTENTE_MAX = (
    "2026-12-03",
    5,
    30,
    0.8,
    15,
)
PISTES = (
    ("stopzone", "stop au-dela de toute la zone, regle 66"),
    ("cassestops", "cassure d'une zone de stops de la veille, regle 66"),
    ("volsec", "rebond ou rejet seulement si le volume seche, regle 66"),
    ("interieur", "sortie de zone venue de l'interieur = cassure, regle 66"),
    ("attente", "signal bloque par la regle 35 mis en attente, regle 66"),
    ("plusieursmois", "zones de plusieurs mois comme niveaux d'entree, regle 66"),
    ("r1lente", "cassure lente avec R1, regle 66"),
)
# Regle 67 (decision de l'utilisateur du 03/12/2026, limite levee, « Leve : jour + suivi », remediations 1 a 5 de la revue
# des pertes du 03/12) : huit versions d'information de plus, ajoutees a minute + R1 + R4, sans verdict, comptees a partir de
# la seance du 04/12/2026 (--pistes les montre pour une seance anterieure, dans l'echantillon). Parametres fixes le 03/12
# a midi avant toute donnee en avant.
CAND3_START, F1M_DIST, PAUSE_MIN, FUSE_GAP, REB_MIN = "2026-12-04", 2.0, 60, 2.0, 3
# Regle 71 (decision du 06/12/2026) : versions d'information arretees a partir du 07/12 (clairement en perte au 04/12).
STOP71_START = "2026-12-07"
# Regle 72 (decision du 07/12/2026, limite levee) : deux versions d'information comptees des le 07/12.
CAND4_START, REGL_DIST = "2026-12-07", 2.0
PISTES72 = (
    (
        "balayee",
        "pas d'entree dans une zone de stops de la veille deja balayee dans la seance, regle 72",
    ),
    (
        "reglement",
        "pas d'entree si le stop est a moins de 2 points du reglement de la veille, regle 72",
    ),
)
# Regle 73 (decision du 07/12/2026 au soir, limite levee, « Information des ce soir ») : quatre versions d'information de
# plus, ajoutees a minute + R1 + R4, sans verdict, comptees a partir de la seance du 08/12/2026 (les idees viennent de la
# seance du 07/12 : --pistes la montre a part, dans l'echantillon). Parametres fixes le 07/12 au soir avant toute donnee
# en avant.
CAND5_START, EXT_DIST, EXT_VWAP, BAL_MAX, DEUX_MIN, DEUX_CORPS = (
    "2026-12-08",
    2.0,
    15.0,
    3.0,
    60,
    10.0,
)
PISTES73 = (
    (
        "extreme",
        "pas de rebond ni de rejet a 2 points de l'extreme du jour et a plus de 15 points de la VWAP, regle 73",
    ),
    (
        "balayage",
        "retournement apres le balayage d'un extreme ou d'une zone de stops (3 points au plus), R1 leve, regle 73",
    ),
    (
        "sortie2",
        "sortie au 2e bord, stop au point d'entree quand le 1er bord est touche, regle 73",
    ),
    (
        "deuxieme",
        "pas de 2e tentative de meme sens sur la zone 60 min apres un gain ou un depassement refuse, regle 73",
    ),
)
# Regle 74 (decision du 08/12/2026, limite de la regle 29 levee) : version d'information creux15, ajoutee a minute + R1 + R4,
# sans verdict, comptee a partir de la seance du 09/12/2026 (idee tiree des seances du 01 au 08/12 : --pistes la montre a
# part). Pas de call tant qu'un creux 15m confirme (2 bougies de chaque cote, plus bas strict) a ete casse par une CLOTURE
# 15m dans les 3 dernieres heures (12 bougies) sans cloture 15m revenue au-dessus ; symetrique pour les puts avec un sommet
# 15m. Une meche seule ne compte pas. S'applique a toutes les entrees (rebond, rejet, cassure). Parametres fixes le 08/12.
CAND6_START, CR15_BARS = "2026-12-09", 12
PISTES74 = (
    (
        "creux15",
        "pas de call apres un creux 15m casse en cloture, pas de put apres un sommet 15m casse, 3 h, regle 74",
    ),
)
# Regle 75 (decision du 09/12/2026, limite de la regle 29 levee : « Leve la limite pour tester le principe A ») : version
# d'information principeA, ajoutee a minute + R1 + R4, sans verdict, comptee a partir de la seance du 10/12/2026 (idee tiree
# des seances du 01 au 08/12 et de la lecture de l'expert du 09/12 : --pistes la montre a part). Trois interdictions,
# entree, stop et cible inchanges : (1) pas de trade si la premiere cible n'est qu'un niveau « plusieurs mois » (aucune zone
# du jour devant) ; (2) pas d'achat a A_EXT point ou moins du plus haut du jour, pas de vente a A_EXT point ou moins du plus
# bas ; (3) sens de la seance : pas de call si la derniere cloture 15m est sous la VWAP ET qu'un creux 15m confirme a ete
# casse en cloture dans les 3 dernieres heures sans etre repris (creux15_state) ; symetrique pour les puts. Parametres fixes
# le 09/12.
CAND7_START, A_EXT = "2026-12-10", 1.0
# Regle 76 (decision du 09/12/2026 vers 18h30, limite de la regle 29 levee : « Leve la limite pour tester la sortie
# suiveuse », choix « Creux 15m ») : version d'information suiveuse, ajoutee a minute + R1 + R4, sans verdict, comptee a
# partir de la seance du 10/12/2026 (--pistes montre les seances d'avant a part). Entree, stop initial et 1er bord
# inchanges ; quand le 1er bord est touche (sans que le stop le soit dans la meme minute), le stop passe au prix d'entree et
# la cible est supprimee ; ensuite, a chaque cloture 15m, le stop monte sous le plus bas de la derniere bougie 15m close
# moins SUIV_MARGE points (call) ou descend au-dessus de son plus haut plus SUIV_MARGE (put), sans jamais reculer ; sortie
# au stop ou a 22h00. Parametres fixes le 09/12.
CAND8_START, SUIV_MARGE = "2026-12-10", 2.0
PISTES76 = (
    (
        "suiveuse",
        "au 1er bord stop a l'entree puis stop suiveur sous le plus bas de la derniere bougie 15m - 2 pts, sans cible, regle 76",
    ),
)
PISTES75 = (
    (
        "principeA",
        "cible du jour obligatoire, pas d'entree a 1 pt de l'extreme, pas contre la seance (VWAP + creux 15m casse), regle 75",
    ),
)
# Regle 77 (decision du 10/12/2026 vers 9h40, limite de la regle 29 levee : « Leve la limite pour tester l'ordre limite en
# zone de stops », choix : milieu de zone, stop 3 pts au-dela, sortie a la 1re zone touchee, passe + suivi) : version
# d'information limitestops, independante des signaux, sans verdict, comptee a partir de la seance du 11/12/2026
# (--pistes montre les seances d'avant a part). Pour chaque zone de stops ecrite la veille avec un sens lisible
# (stop_zones_for, with_dir) : un ordre limite d'achat (zone « bas », stops des acheteurs) ou de vente (zone « haut »,
# stops des vendeurs) au milieu de la zone, arme des qu'une minute cloture du bon cote de la zone (au-dessus pour un
# achat, au-dessous pour une vente), rempli quand le prix atteint le milieu (a l'ouverture de la minute si elle s'ouvre
# deja au-dela) ; stop LIM_STOP points au-dela de la zone ; cible = 1re zone touchee, la zone de stops etant fusionnee a
# la zone du jour qu'elle touche (fuse_zones, regle 67 ; sinon la cible serait a 1 ou 2 points) : depuis l'interieur de
# la zone fusionnee, son bord oppose ; cibles de plusieurs mois en secours ; pas d'ordre si la cible est a MIN_TGT points
# ou moins. Remplissage seulement de 8h15 a 21h30, hors exclusions de la regle 35 et hors fixing 17h15-17h45 (R4) ; une
# position a la fois ; un seul remplissage par zone et par seance ; stop prioritaire si stop et cible tombent dans la meme
# minute (y compris la minute du remplissage) ; ordre annule si une minute autorisee s'ouvre deja au-dela de la zone
# (zone traversee pendant que l'ordre ne travaillait pas) ; sortie au plus tard a 22h00. Parametres fixes le 10/12.
CAND9_START, LIM_STOP = "2026-12-11", 3.0
# Regle 78 (decision du 10/12/2026 vers 12h30, limite de la regle 29 levee : « Met a jour pour que cela n'arrive plus » sur
# les trois priorites de l'analyste graphique ; choix : nouvelle version jugee, poche = zone fusionnee + egaux, risque fixe
# et sortie moitie/moitie) : version jugee v2, suivie sans argent a partir du 11/12/2026 a cote de minute + R1 + R4
# (inchangee), resultats en points ET en R (taille calculee pour risquer le meme montant). Base minute + R1 + R4, plus :
# (1) pas d'entree dans une zone de stops ecrite la veille tant qu'elle n'a pas ete balayee (prix au-dela de son bord
# lointain) puis reprise (cloture de retour au-dela de son bord proche) ; zone sans sens lisible : toujours bloquee ;
# (2) stop MARGIN points au-dela de toute la poche : le plus loin entre l'extreme du retournement (ou la borne cassee), le
# bord de la zone du jour fusionnee a ses zones de stops (fuse_zones) et les creux (sommets) 15m egaux a V2_EGAL point
# pres de la seance situes a V2_POCHE points au plus derriere l'extreme ; puis gain au moins egal au risque (1re zone
# touchee a au moins la distance du stop), sinon pas de trade ; (3) moitie de la position vendue a la 1re zone touchee,
# stop du reste au prix d'entree, reste vise sur le bord proche de la zone de stops opposee de la veille au-dela de la 1re
# zone (sinon 22h00). Trade = moyenne des deux moities, 1 point de frais par trade ; R = net / risque initial.
# Jugee a son 30e trade clos, sur les memes seances, en R : v2 remplace la version presentee si son total net en R est
# positif et superieur a celui de minute + R1 + R4 (R calcule avec le stop de chaque trade). Parametres fixes le 10/12.
CAND10_START, V2_POCHE, V2_EGAL = "2026-12-11", 8.0, 1.0
CAND14_START = "2026-12-14"
CAND15_START = "2026-12-14"
CAND17_START, M1_ATR, I1_STOP, I1_CIBLE, I2_ECART = (
    "2026-12-14",
    0.04,
    0.25,
    0.5,
    1.0,
)  # regle 91 (test 25)
CAND18_START, ZC_TROU, ZC_MARGE = (
    "2026-12-15",
    2.0,
    1.0,
)  # regle 92 (test 26) : cible avant le premier obstacle
CAND19_START = "2026-12-17"  # regle 94 (test 27) : sansexcl, minute + R1 sans exclusions horaires ni R4
REG_FEN, REG_SEUILS = 30, (
    0.30,
    0.20,
)  # regle 96 : regime intraday en lecture seule, deux seuils compares
CAND21_START = "2026-12-23"  # regle 101 (test 29) : ecartouv, cassure d'une zone par l'ecart d'ouverture, en avant
CAND23_START = "2026-12-28"  # regle 106 (test 31) : base 15 min + zonestops, en avant
CAND22_START = "2026-12-23"  # regle 104 (test 30) : structure, cassure du dernier sommet apres un creux plus haut, en avant
PRESENTEE_BORNES = "2026-12-22"  # regle 101 : la version presentee devient bornes (regle 65) a partir de cette seance
CAND20_START = "2026-12-17"  # regle 95 (test 28) : lentetv, presentee + cassure lente dans le sens tendance et VWAP
CAND16_START, CAP_VOL, CAP_MECHE, CAP_ZONE, CAP_FEN = (
    "2026-12-14",
    3.0,
    0.5,
    3.0,
    15,
)  # regle 90 (test 24) : capitulation  # regle 89 (test 23) : zonestops + tendance de la principale, jugee en avant  # regle 86 (test 21) : union zonestops + V2, jugee en avant a partir de cette seance
# Regle 79 (decision de l'utilisateur du 11/12/2026 vers 17h05, limite de la regle 29 levee explicitement, 8e levee de
# decembre ; « Il faut absolument recuperer les niveaux support et resistances ») : version d'information niveauxjour =
# minute + R1 + R4 avec, en plus des zones de la veille, les sommets et creux formes pendant la seance : un sommet (creux)
# devient un niveau des que le prix s'en est eloigne de ZZ_SEUIL points (zigzag 1m, meme methode que
# lecture_fce1_jour.py), a la cloture de la minute qui le confirme ; zone de ZZ_ZONE points de chaque cote du niveau.
# Ces zones servent aux entrees (rebond, rejet, cassure) et aux cibles. Echantillon 01-11/12 (connu), suivi en avant a
# partir du 14/12/2026, sans verdict (regle 55), promotion possible selon la regle 71. Parametres fixes le 11/12.
CAND11_START, ZZ_SEUIL, ZZ_ZONE = "2026-12-14", 12.0, 2.0
PISTES79 = (
    (
        "niveauxjour",
        "sommets et creux du jour (zigzag 12 pts) comme niveaux d'entree, zone de 2 pts, regle 79",
    ),
)
# Regle 80 (decision de l'utilisateur du 12/12/2026, limite de la regle 29 levee explicitement, 9e levee de decembre ;
# article sur les chandeliers japonais ; choix : confirmation sur nos niveaux, bougies de 15 minutes, niveaux de la veille
# + niveaux du jour) : version d'information bougies = niveauxjour (regle 79) avec confirmation par la bougie glissante de
# 15 minutes W (la meme que celle qui juge le signal) : un rebond (call) exige un marteau, un avalement haussier (W contre
# les 15 minutes precedentes P) ou une etoile du matin (E, P, W sur 45 minutes) ; un rejet (put) exige une etoile filante,
# un avalement baissier ou une etoile du soir ; une cassure exige une grande bougie dans son sens (corps >= 70 % de
# l'amplitude) et son stop passe 2 points derriere la meche de W. Definitions des figures : celles de
# lecture_fce1_jour.py. Echantillon 01-11/12, suivi en avant a partir du 14/12/2026, sans verdict (regle 55).
CAND12_START = "2026-12-14"
PISTES80 = (
    (
        "bougies",
        "niveaux du jour + confirmation par figure de bougie 15m (marteau, etoile, avalement, grande bougie), regle 80",
    ),
)


def bougie_fig(o, h, l, c, p=None, e=None):
    """Regle 80 : figures d'une bougie (o, h, l, c), avec la precedente p et l'avant-precedente e (tuples o, h, l, c)."""
    rng, body = h - l, abs(c - o)
    uw, lw = h - max(o, c), min(o, c) - l
    f = set()
    if rng and lw >= 2 * body and lw >= 0.5 * rng:
        f.add("marteau")
    if rng and uw >= 2 * body and uw >= 0.5 * rng:
        f.add("etoile filante")
    if rng and body / rng >= 0.7:
        f.add("grande verte" if c > o else "grande rouge")
    if p:
        po, ph, pl, pc = p
        if c > o and pc < po and c >= po and o <= pc:
            f.add("avalement haussier")
        if c < o and pc > po and c <= po and o >= pc:
            f.add("avalement baissier")
        if e:
            eo, eh, el, ec = e
            eb, erng, pb = abs(ec - eo), eh - el, abs(pc - po)
            if erng and eb / erng >= 0.5 and pb <= 0.5 * eb:
                if ec < eo and c > o and c >= (eo + ec) / 2:
                    f.add("etoile du matin")
                if ec > eo and c < o and c <= (eo + ec) / 2:
                    f.add("etoile du soir")
    return f


# Regle 81 (decision de l'utilisateur du 12/12/2026, limite de la regle 29 levee explicitement, 10e levee de decembre ;
# arbre de decision « cassure de triangle ascendant confirmee par le volume, le RSI et le MACD » ; choix : triangles seuls
# dans les deux sens, seuils standard, sortie a la hauteur du triangle) : version d'information arbre, independante des
# niveaux. Bougies 15m de la seance (8h-22h), indicateurs sur la serie 15m continue (jours precedents compris). Triangle
# ascendant a la cloture de la bougie k : les deux derniers sommets 15m confirmes (2 bougies de chaque cote, finies avant k)
# des 4 dernieres heures de la seance sont egaux a ARB_EGAL points pres (plafond = le plus haut des deux), les deux
# derniers creux confirmes montent d'au moins ARB_MONTE points, le dernier creux est posterieur au premier sommet ; call
# a la premiere cloture 15m au-dessus du plafond si volume >= ARB_VOL x moyenne des 20 bougies precedentes, RSI(14) entre
# 50 et 70 et MACD(12, 26, 9) au-dessus de sa ligne de signal avec un histogramme en hausse. Triangle descendant :
# symetrique (put, RSI entre 30 et 50, MACD sous le signal, histogramme en baisse). Stop 2 points au-dela du dernier creux
# (sommet) ; objectif = hauteur (plafond - dernier creux) reportee au-dela du plafond ; sortie a 22h au plus tard ; pas de
# trade si l'objectif est a 3 points ou moins de l'entree ; entrees 8h15-21h30 hors regle 35 et 17h15-17h45 ; une position
# a la fois ; 1 point de frais. Echantillon 01-11/12, suivi en avant a partir du 14/12/2026, sans verdict (regle 55).
CAND13_START, ARB_EGAL, ARB_MONTE, ARB_VOL, ARB_FEN = "2026-12-14", 3.0, 3.0, 1.5, 16
PISTES81 = (
    (
        "arbre",
        "cassure de triangle confirmee par volume >= 1,5x, RSI 50-70 (30-50) et MACD, objectif hauteur du triangle, regle 81",
    ),
)


def simulate_arbre(m, day, annonces, verbose, vol_min=None):
    """Regle 81 (arbre) : cassures de triangles 15m confirmees par volume, RSI et MACD (voir CAND13_START)."""
    tag = "[arbre] "
    end = session_end(day)
    s = m[(m.index.hour >= 8) & (m.index.hour < 22) & (m.index < end)]
    b = (
        s.resample("15min")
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
    dl = b.Close.diff()
    up = dl.clip(lower=0).ewm(alpha=1 / 14, adjust=False).mean()
    dn = (-dl.clip(upper=0)).ewm(alpha=1 / 14, adjust=False).mean()
    rsi = 100 - 100 / (1 + up / dn)
    macd = (
        b.Close.ewm(span=12, adjust=False).mean()
        - b.Close.ewm(span=26, adjust=False).mean()
    )
    sig = macd.ewm(span=9, adjust=False).mean()
    hist_ = macd - sig
    vavg = b.Volume.rolling(20).mean().shift()
    idx = [i for i, t in enumerate(b.index) if t.date() == pd.Timestamp(day).date()]
    if not idx:
        return []
    i0 = idx[0]
    H, L, C = b.High.to_numpy(), b.Low.to_numpy(), b.Close.to_numpy()
    d1 = s[s.index.date == pd.Timestamp(day).date()]
    trades, busy_until = [], None
    for k in idx:
        close_t = b.index[k] + pd.Timedelta(minutes=15)
        hm = f"{close_t:%H:%M}"
        if close_t >= end or close_t > d1.index[-1] + pd.Timedelta(minutes=1):
            continue  # no new position at market close or on an unfinished 15m bar
        if busy_until is not None and close_t <= busy_until:
            continue
        lo_w = max(i0, k - ARB_FEN + 1)
        sh = [
            j
            for j in range(lo_w + 2, k - 1)
            if j - 2 >= i0
            and H[j] >= max(H[j - 1], H[j - 2])
            and H[j] >= max(H[j + 1], H[j + 2])
        ]
        sl = [
            j
            for j in range(lo_w + 2, k - 1)
            if j - 2 >= i0
            and L[j] <= min(L[j - 1], L[j - 2])
            and L[j] <= min(L[j + 1], L[j + 2])
        ]
        sig_ = None
        if len(sh) >= 2 and len(sl) >= 2:
            h1, h2, l1, l2 = sh[-2], sh[-1], sl[-2], sl[-1]
            top = max(H[h1], H[h2])
            if (
                abs(H[h2] - H[h1]) <= ARB_EGAL
                and L[l2] - L[l1] >= ARB_MONTE
                and l2 > h1
                and C[k] > top
                and C[k - 1] <= top
            ):
                sig_ = (
                    "call",
                    top,
                    L[l2],
                    f"triangle ascendant (sommets {H[h1]:g}/{H[h2]:g}, creux {L[l1]:g}/{L[l2]:g})",
                )
            bot = min(L[l1], L[l2])
            if (
                abs(L[l2] - L[l1]) <= ARB_EGAL
                and H[h1] - H[h2] >= ARB_MONTE
                and h2 > l1
                and C[k] < bot
                and C[k - 1] >= bot
            ):
                sig_ = (
                    "put",
                    bot,
                    H[h2],
                    f"triangle descendant (creux {L[l1]:g}/{L[l2]:g}, sommets {H[h1]:g}/{H[h2]:g})",
                )
        if sig_ is None:
            continue
        side, edge, last, why = sig_
        vr = b.Volume.iloc[k] / vavg.iloc[k] if vavg.iloc[k] else 0
        r_, mc, sg, hs, hp = (
            rsi.iloc[k],
            macd.iloc[k],
            sig.iloc[k],
            hist_.iloc[k],
            hist_.iloc[k - 1],
        )
        okv = vr >= (ARB_VOL if vol_min is None else vol_min)
        okr = 50 <= r_ <= 70 if side == "call" else 30 <= r_ <= 50
        okm = (mc > sg and hs > hp) if side == "call" else (mc < sg and hs < hp)
        lisible = f"volume {vr:.1f}x, RSI {r_:.0f}, MACD {mc:+.1f} / signal {sg:+.1f}, histogramme {hp:+.1f} -> {hs:+.1f}"
        excl = None
        cm = close_t.hour * 60 + close_t.minute
        if not ("08:15" <= hm <= "21:30"):
            excl = "hors 8h15-21h30"
        elif "17:15" <= hm <= "17:45":
            excl = "R4 fixing 17h15-17h45"
        elif D3 and (
            "15:30" <= hm <= "15:45"
            or "17:30" <= hm <= "17:35"
            or any(abs(cm - (int(a[:2]) * 60 + int(a[3:]))) <= D3_MIN for a in annonces)
        ):
            excl = "regle 35"
        if not (okv and okr and okm) or excl:
            if verbose:
                miss = [
                    n
                    for n, ok in (("volume", okv), ("RSI", okr), ("MACD", okm))
                    if not ok
                ]
                print(
                    f"  {tag}{hm}  ({why}) {side} NON PRIS : {excl or 'arbre non valide (' + ', '.join(miss) + ')'} ; {lisible}"
                )
            continue
        entry = C[k]
        stop = last - MARGIN if side == "call" else last + MARGIN
        ht = edge - last if side == "call" else last - edge
        tgt = edge + ht if side == "call" else edge - ht
        if (
            abs(tgt - entry) <= MIN_TGT
            or (side == "call" and tgt <= entry)
            or (side == "put" and tgt >= entry)
        ):
            if verbose:
                print(
                    f"  {tag}{hm}  ({why}) {side} IGNORE : objectif {tgt:g} trop proche de l'entree {entry:g}"
                )
            continue
        if verbose:
            print(
                f"  {tag}{hm}  ACHAT {side.upper()} a {entry:g}, stop {stop:g}, cible {tgt:g} -- {why}"
            )
            print(f"  {' ' * len(tag)}      arbre : {lisible}")
        px, lab, t_out = None, None, None
        for ts, r in d1[d1.index >= close_t].iterrows():
            hit_s = r.Low <= stop if side == "call" else r.High >= stop
            hit_t = r.High >= tgt if side == "call" else r.Low <= tgt
            if hit_s or hit_t:
                px, lab, t_out = (stop, "stop", ts) if hit_s else (tgt, "cible", ts)
                break
        if px is None:
            lab, hm_out = session_exit(d1)
            px, t_out = d1.Close.iloc[-1], pd.Timestamp(f"{day} {hm_out}", tz=TZ)
        pts = (px - entry) if side == "call" else (entry - px)
        trades.append(
            dict(
                entree=hm,
                sortie=f"{t_out:%H:%M}",
                sens=side,
                prix_entree=entry,
                stop=stop,
                cible=tgt,
                prix_sortie=px,
                raison=lab,
                brut=pts,
            )
        )
        if verbose:
            print(
                f"  {tag}{t_out:%H:%M}  {'EN COURS' if lab == 'ouvert' else 'VENTE'} {side.upper()} a {px:g} ({lab}) : {pts:+.2f} brut, {pts - COST:+.2f} net"
            )
        busy_until = t_out
    return trades


PISTES77 = (
    (
        "limitestops",
        "ordre limite au milieu de la zone de stops de la veille, stop 3 pts au-dela, sortie a la 1re zone touchee, regle 77",
    ),
)


def creux15_state(b15):
    """Regle 74 : {'call': raison, 'put': raison} pour les creux (sommets) 15m casses en cloture et non repris."""
    n, out = len(b15), {"call": None, "put": None}
    for j in range(2, n - 2):
        lo, hi = b15[j][2], b15[j][1]
        is_low = lo < min(b15[j - 1][2], b15[j - 2][2]) and lo < min(
            b15[j + 1][2], b15[j + 2][2]
        )
        is_high = hi > max(b15[j - 1][1], b15[j - 2][1]) and hi > max(
            b15[j + 1][1], b15[j + 2][1]
        )
        for ok, side, lvl, brk, back, lab in (
            (is_low, "call", lo, lambda c, v: c < v, lambda c, v: c > v, "creux"),
            (is_high, "put", hi, lambda c, v: c > v, lambda c, v: c < v, "sommet"),
        ):
            if not ok:
                continue
            k = next((m for m in range(j + 3, n) if brk(b15[m][3], lvl)), None)
            if (
                k is None
                or k < n - CR15_BARS
                or any(back(b15[m][3], lvl) for m in range(k + 1, n))
            ):
                continue
            out[side] = (
                f"{lab} 15m {lvl:g} casse en cloture il y a {(n - 1 - k) * 15 + 15} min, non repris"
            )
    return out


def settlement_before(day):
    """Regle 72 (reglement) : cloture journaliere du FCE1! (reglement) de la seance precedant `day`, connue avant 8h00."""
    dd = cache.load("FCE1!", "1D")
    if dd.empty:
        return None
    dd.index = pd.to_datetime(dd.index, utc=True)
    prev = dd[dd.index.tz_convert(TZ).date < pd.Timestamp(day).date()]
    return float(prev.Close.iloc[-1]) if len(prev) else None


STOPPED71 = {
    "minute_r1_r7",
    "minute_r1_r7a",
    "minute_r1_r7b",
    "minute_r1_r4_r7",
    "minute_r1_r4_r7a",
    "minute_r1_r4_pause",
    "minute_r1_r4_rapport1",
    "minute_r1_r4_r1premier",
    "minute_r1_r4_f1minute",
}
# Regle 105 (decision de l'utilisateur du samedi 26/12/2026 : « Elimine tout ce qui ne fonctionne pas et garde tout ce qui
# peut etre ameliore ») : a partir de la seance du 28/12/2026, ces versions ne sont plus affichees ni enregistrees (elles
# restent calculees quand une autre version en depend ; les seances anterieures sont rejouees a l'identique).
STOP105_START = "2026-12-28"
STOPPED105 = {
    # test 16 : versions rejetees ou en echec a leur jalon
    "filtree",
    "minute",
    "minute_r1",
    "minute_r1_r7c",
    # versions jugees arretees avant leur verdict (cumul negatif)
    "v2",
    "minute_r1_r4_union",
    "minute_r1_r4_zstendance",
    "minute_r1_r4_capitulation",
    "minute_r1_r4_zsvwap",
    "minute_r1_r4_zscible",
    "minute_r1_r4_lentetv",
    # versions d'information a cumul negatif
    "minute_r1_r4_balayage",
    "minute_r1_r4_suiveuse",
    "minute_r1_r4_interieur",
    "minute_r1_r4_origine",
    "minute_r1_r4_cassestops",
    "minute_r1_r4_principeA",
    "minute_r1_r4_lente",
    "minute_r1_r4_r7c",
    "minute_r1_r4_r7b",
    "minute_r1_r4_stopzone",
    "minute_r1_r4_sortie2",
    "minute_r1_r4_r1lente",
    "minute_r1_r4_reglement",
    "minute_r1_r4_niveauxjour",
    "minute_r1_r4_deuxieme",
    "minute_r1_r4_attente",
    "minute_r1_r4_extreme",
    "minute_r1_r4_volsec",
    "minute_r1_r4_creux15",
    "minute_r1_r4_bougies",
    "minute_r1_r4_remed",
}


def arretee105(day, lab):
    """Vrai si la version lab n'est plus affichee ni enregistree a la date day (regle 105)."""
    return day >= STOP105_START and lab in STOPPED105


PISTES67 = (
    ("rapport1", "cible au moins egale au stop, regle 67"),
    ("origine", "cassure seulement si le prix vient du bon cote, regle 67"),
    ("plafond", "zone fusionnee avec sa zone de stops, stop au-dela, regle 67"),
    ("f1minute", "retournement a 2 points au-dela du bord, regle 67"),
    ("pause", "pas de nouvelle entree 60 min apres un stop sur la zone, regle 67"),
    ("r1premier", "R1 leve au premier contact d'une zone forte, regle 67"),
    ("rebondmeche", "rebond ou rejet sur meche sans cloture dans la zone, regle 67"),
    ("remed", "rapport1 + origine + plafond + f1minute + pause, regle 67"),
)
ROOT = Path(__file__).resolve().parent.parent
SUIVI = ROOT / "data" / "suivi_test16_filtres.csv"


def level_rows():
    with (ROOT / "data" / "niveaux_cles.csv").open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def zones_for(day):
    day_z, multi, piv = [], [], []
    rows = level_rows()
    # regle 97 : un « JEU COMPLET » de niveaux plusieurs mois remplace toutes les lignes plusieurs mois plus anciennes
    # (revision apres un changement de contrat) ; seules les revisions connues avant la seance comptent
    rev = max(
        (
            r["date_seance"]
            for r in rows
            if r["symbole"] == "FCE1!"
            and r["horizon"] == "plusieurs mois"
            and r["raison"].startswith("JEU COMPLET")
            and r["date_seance"] <= day
            and not (r.get("fixe_le", "").replace("h", ":") >= f"{day} 08:00")
        ),
        default="",
    )
    for r in rows:
        if rev and r["horizon"] == "plusieurs mois" and r["date_seance"] < rev:
            continue
        if r["symbole"] != "FCE1!":
            continue
        lv = float(r["niveau"])
        z = (lv, lv)
        for a, b in re.findall(r"(\d{4}(?:\.\d+)?)-(\d{4}(?:\.\d+)?)", r["raison"]):
            a, b = float(a), float(b)
            if (
                a <= lv <= b and b - a <= 30
            ):  # a range containing the level, at most 30 points wide (wider = a range description)
                z = (a, b)
                break
        fixe = r.get("fixe_le", "").replace("h", ":")
        if fixe and fixe >= f"{day} 08:00":
            continue  # level recorded after the session opened: never used (no look-ahead)
        if r["date_seance"] == day and r["horizon"] == "jour":
            day_z.append(z)
            if r["role"] == "pivot" or "ne pas trader au milieu" in r["raison"]:
                piv.append(z)
        elif r["horizon"] == "plusieurs mois" and r["date_seance"] < day:
            multi.append(z)

    def clean(zs):
        zs = sorted(set(zs))
        return [
            z
            for z in zs
            if not any(o != z and o[0] <= z[0] and z[1] <= o[1] for o in zs)
        ]  # drop contained

    zday = clean(day_z)
    pivots = [z for z in zday if any(p[0] >= z[0] and p[1] <= z[1] for p in piv)]
    return zday, clean(multi), pivots


def stop_zones_for(day, with_dir=False):
    """Regle 65 (B) : zones de stops probables ecrites la veille pour la seance (texte apres « ZONE DE STOPS »).
    with_dir (regle 66, cassestops) : ajoute le sens, « haut » (stops des vendeurs, au-dessus) ou « bas » (stops des
    acheteurs, au-dessous) ; zone sans sens lisible ignoree."""
    out = []
    for r in level_rows():
        if r["symbole"] != "FCE1!" or r["date_seance"] != day or r["horizon"] != "jour":
            continue
        fixe = r.get("fixe_le", "").replace("h", ":")
        if fixe and fixe >= f"{day} 08:00":
            continue
        txt = r["raison"]
        k = txt.find("ZONE DE STOPS")
        if k < 0:
            continue
        part = txt[k:].split("stops des")[0]
        nums = [
            float(x.replace(",", ".")) for x in re.findall(r"(\d{4}(?:[.,]\d+)?)", part)
        ]
        if not nums:
            continue
        lo_, hi_ = min(nums), max(nums)
        if lo_ == hi_:
            lo_, hi_ = (lo_ - 3, lo_) if "sous" in part else (lo_, lo_ + 3)
        if with_dir:
            rest = txt[k:]
            dir_ = (
                "haut"
                if "stops des vendeurs" in rest
                else "bas" if "stops des acheteurs" in rest else None
            )
            if dir_:
                out.append((lo_, hi_, dir_))
            continue
        out.append((lo_, hi_))
    return out


def strong_zones_for(day):
    """Regle 67 (r1premier) : zones du jour d'importance forte ou tres forte, fixees avant la seance."""
    out = []
    for r in level_rows():
        if r["symbole"] != "FCE1!" or r["date_seance"] != day or r["horizon"] != "jour":
            continue
        fixe = r.get("fixe_le", "").replace("h", ":")
        if fixe and fixe >= f"{day} 08:00":
            continue
        if r["importance"] not in ("forte", "tres forte"):
            continue
        lv = float(r["niveau"])
        z = (lv, lv)
        for a, b in re.findall(r"(\d{4}(?:\.\d+)?)-(\d{4}(?:\.\d+)?)", r["raison"]):
            a, b = float(a), float(b)
            if a <= lv <= b and b - a <= 30:
                z = (a, b)
                break
        out.append(z)
    return out


def fuse_zones(zday, szones):
    """Regle 67 (plafond) : chaque zone du jour est elargie aux zones de stops de la veille qui la touchent (ecart <=
    FUSE_GAP points), jusqu'a stabilite."""
    out = []
    for lo, hi in zday:
        changed = True
        while changed:
            changed = False
            for a, b in szones:
                if a <= hi + FUSE_GAP and b >= lo - FUSE_GAP and (a < lo or b > hi):
                    lo, hi, changed = min(lo, a), max(hi, b), True
        out.append((lo, hi))
    return sorted(set(out))


def day_bornes(b15):
    """Regle 65 (A) : sommets et creux egaux (a EGAL_PTS pres) des pivots 15m confirmes de la seance (2 bougies
    finies de chaque cote, egalite permise avec les voisines) ; zones (min, max) de chaque paire.
    """
    lows, highs = [], []
    for j in range(2, len(b15) - 2):
        l, h = b15[j][2], b15[j][1]
        if l <= min(b15[j - 1][2], b15[j - 2][2]) and l <= min(
            b15[j + 1][2], b15[j + 2][2]
        ):
            lows.append(l)
        if h >= max(b15[j - 1][1], b15[j - 2][1]) and h >= max(
            b15[j + 1][1], b15[j + 2][1]
        ):
            highs.append(h)
    zs = set()
    for pts in (lows, highs):
        for a in range(len(pts)):
            for b in range(a + 1, len(pts)):
                if abs(pts[a] - pts[b]) <= EGAL_PTS:
                    zs.add((min(pts[a], pts[b]), max(pts[a], pts[b])))
    return sorted(zs)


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


def swings(b15):
    """Isolated 15m lows / highs of the bars already finished (2 bars on each side)."""
    lows, highs = [], []
    for j in range(2, len(b15) - 2):
        l, h = b15[j][2], b15[j][1]
        if l < min(b15[j - 1][2], b15[j - 2][2]) and l < min(
            b15[j + 1][2], b15[j + 2][2]
        ):
            lows.append(l)
        if h > max(b15[j - 1][1], b15[j - 2][1]) and h > max(
            b15[j + 1][1], b15[j + 2][1]
        ):
            highs.append(h)
    return lows, highs


def journalier_fce1(day):
    """Seances journalieres du FCE1! anterieures a `day` (High, Low, Close = reglement) : cache 1D, complete par les seances
    du cache 15m (8h00-22h00) absentes du 1D (cache 1D non mis a jour un soir), cloture prise a 17h30 comme le reglement.
    Outillage, regles 89 et 91."""
    dd = cache.load("FCE1!", "1D")
    dd = (
        dd.assign(jour=pd.to_datetime(dd.index, utc=True).date)
        .groupby("jour")[["High", "Low", "Close"]]
        .last()
    )
    b = cache.load("FCE1!", "15m")
    b.index = b.index.tz_convert(TZ)
    b = b[(b.index.hour >= 8) & (b.index.hour < 22)]
    g = b.groupby(b.index.date).agg(
        High=("High", "max"), Low=("Low", "min"), Close=("Close", "last")
    )
    # le cache 1D donne le reglement (vers 17h30) : pour une seance absente du 1D, cloture de la bougie 15m de 17h15
    b17 = b[(b.index.hour == 17) & (b.index.minute == 15)]
    g.loc[g.index.isin(b17.index.date), "Close"] = b17.groupby(
        b17.index.date
    ).Close.last()
    out = pd.concat([dd, g[~g.index.isin(dd.index)]]).sort_index()
    return out[out.index < pd.Timestamp(day).date()]


def atr15_serie():
    """Regle 91 (test 25) : ATR 14 des bougies 15 minutes du FCE1! (moyenne du vrai range), indexee par l'heure de
    CLOTURE de la bougie (heure de Paris) : a la minute t, seule une bougie close a t ou avant est utilisee.
    """
    b = cache.load("FCE1!", "15m")
    b.index = b.index.tz_convert(TZ)
    pc = b.Close.shift()
    tr = pd.concat(
        [b.High - b.Low, (b.High - pc).abs(), (b.Low - pc).abs()], axis=1
    ).max(axis=1)
    a = tr.rolling(14).mean()
    a.index = a.index + pd.Timedelta(minutes=15)
    return a.dropna()


def zones_stops_m1(day, zday):
    """Regle 91 (test 25, M1) : zones de stops calculees sur les niveaux manuels de la veille. Niveau au-dessus de la
    derniere cloture de la veille : [haut + 0,5 ; haut + M1_ATR x ATR14 journalier] (stops des vendeurs) ; au-dessous :
    [bas - M1_ATR x ATR14 ; bas - 0,5] (stops des acheteurs) ; plus +/- 2 points autour des multiples de 50 compris dans
    le niveau. ATR14 journalier (vrai range) et cloture de la veille pris dans le cache 1D, seances anterieures seulement.
    """
    dd = journalier_fce1(day)
    if len(dd) < 15:
        return [], []
    pc = dd.Close.shift()
    tr = pd.concat(
        [dd.High - dd.Low, (dd.High - pc).abs(), (dd.Low - pc).abs()], axis=1
    ).max(axis=1)
    atr, last = float(tr.iloc[-14:].mean()), float(dd.Close.iloc[-1])
    w = M1_ATR * atr
    out = []
    for lo, hi in zday:
        if (lo + hi) / 2 > last:
            out.append((round(hi + 0.5, 2), round(hi + max(w, 0.5), 2), "haut"))
        else:
            out.append((round(lo - max(w, 0.5), 2), round(lo - 0.5, 2), "bas"))
        for n in range(int(-(-lo // 50)) * 50, int(hi) + 1, 50):
            out.append((n - 2.0, n + 2.0, "haut" if n > last else "bas"))
    return [(a, b) for a, b, _ in out], out


def regime_30(closes, n=REG_FEN, seuils=REG_SEUILS):
    """Regle 96 (lecture seule) : efficacite du mouvement sur les n dernieres minutes de la seance.
    |c[-1] - c[-1-n]| / somme des |variations minute| ; >= seuil : tendance, sinon range (deux seuils affiches).
    """
    if len(closes) < n + 1:
        return "indetermine (moins de 30 min de seance)"
    w = closes[-1 - n :]
    path = sum(abs(y - x) for x, y in zip(w, w[1:]))
    net = w[-1] - w[0]
    er = abs(net) / path if path else 0.0
    sens = "haussiere" if net > 0 else "baissiere"
    labs = " / ".join(
        f"{f'tendance {sens}' if er >= s_ else 'range'} a {s_:.2f}" for s_ in seuils
    )
    return f"{labs} (efficacite {er:.2f}, {net:+g} pts)"


def tendance_note(day):
    """Regle 99 : texte a afficher quand la tendance ajustee au changement de contrat differe de la brute (ou est inconnue)."""
    b, a, inc = tendance_ajustee(day)
    if b is None:
        return ""
    if inc:
        return " ; tendance ajustee au changement de contrat : ecart inconnu"
    return (
        ""
        if a == b
        else f" ; ATTENTION tendance ajustee au changement de contrat : {'haussiere' if a else 'non haussiere'} (regle 99, affichage seulement)"
    )


def tendance_haussiere(day):
    """Regle 89 (test 23) : cloture journaliere de la veille du FCE1! au-dessus de sa moyenne 20 jours (filtre de la
    principale, ma_grid_test.trend_up) ; False si l'historique manque."""
    c = journalier_fce1(day).Close
    return bool(len(c) >= 20 and c.iloc[-1] > c.iloc[-20:].mean())


# regle 99 (affichage seulement) : ecarts entre contrats au changement de contrat du FCE1 (contrat suivant - contrat
# sortant, au reglement de la veille de l'echeance), pour une tendance 20 jours AJUSTEE affichee a cote de la tendance
# brute ; aucune version ne l'utilise. Les ecarts mesures plus tard par l'etape 5 bis de la tache de 22h20 sont relus
# dans data/niveaux_cles.csv (lignes « JEU COMPLET decale de ... »).
ECARTS_CONTRAT = {"2026-11-20": 7.5, "2026-12-18": 12.0}


def ecarts_contrat():
    out = dict(ECARTS_CONTRAT)
    for r in level_rows():
        m = re.match(
            r"JEU COMPLET decale de ([+-]?\d+(?:\.\d+)?) le (\d{4}-\d{2}-\d{2})",
            r["raison"],
        )
        if (
            m
        ):  # ecart mesure la veille de l'echeance : l'echeance est le jour ouvre suivant
            veille = pd.Timestamp(m.group(2))
            out[(veille + pd.offsets.BDay(1)).strftime("%Y-%m-%d")] = float(m.group(1))
    return out


def tendance_ajustee(day):
    """Regle 99 : (brute, ajustee, ecart_inconnu). Ajustee = les clotures anterieures a un changement de contrat des 20
    dernieres seances recoivent l'ecart de ce changement. ecart_inconnu = True si un changement tombe dans la fenetre sans
    ecart connu (3e vendredi sans valeur)."""
    c = journalier_fce1(day).Close
    if len(c) < 20:
        return None, None, False
    w = c.iloc[-20:].copy()
    brute = bool(c.iloc[-1] > w.mean())
    ec, inconnu = ecarts_contrat(), False
    for jour in w.index:
        j = pd.Timestamp(jour)
        if (
            j.weekday() == 4 and 15 <= j.day <= 21
        ):  # 3e vendredi : premier jour sur le contrat suivant
            e = ec.get(j.strftime("%Y-%m-%d"))
            if e is None:
                inconnu = True
                continue
            w[w.index < jour] += e
    return brute, bool(c.iloc[-1] > w.mean()), inconnu


def cible_obstacle(side, c, tgt, zday, szones, b15, b15_n, day_highs, day_lows):
    """Regle 92 (test 26) : cible ramenee au bord proche du premier obstacle moins ZC_MARGE.
    Obstacles : zones du jour, zones de stops de la veille, trous de cotation 15m (>= ZC_TROU a la formation,
    connus a la cloture de la 3e bougie, partie comblee retiree, ignores si entierement combles).
    Renvoie (nouvelle cible, description de l'obstacle) ou (tgt, None) si aucun obstacle entre l'entree et la cible.
    """
    obs = [(lo, hi, "zone du jour") for lo, hi in zday] + [
        (lo, hi, "zone de stops") for lo, hi in szones
    ]
    for k in range(2, len(b15)):
        b0, b2, n = b15[k - 2], b15[k], b15_n[k]
        if b2[2] - b0[1] >= ZC_TROU:  # trou haussier [haut k-2 ; bas k]
            lo, hi = b0[1], b2[2]
            m = min(day_lows[n:], default=float("inf"))
            if m > lo:
                obs.append((lo, min(hi, m), "trou 15m"))
        if b0[2] - b2[1] >= ZC_TROU:  # trou baissier [haut k ; bas k-2]
            lo, hi = b2[1], b0[2]
            mx = max(day_highs[n:], default=float("-inf"))
            if mx < hi:
                obs.append((max(lo, mx), hi, "trou 15m"))
    if tgt is None:
        return tgt, None
    if side == "call":
        cand_ = [(lo, hi, k) for lo, hi, k in obs if c < lo < tgt]
        if not cand_:
            return tgt, None
        lo, hi, k = min(cand_)
        return lo - ZC_MARGE, f"{k} {lo:g}-{hi:g}"
    cand_ = [(hi, lo, k) for lo, hi, k in obs if tgt < hi < c]
    if not cand_:
        return tgt, None
    hi, lo, k = max(cand_)
    return hi + ZC_MARGE, f"{k} {lo:g}-{hi:g}"


def simulate(
    d,
    zday,
    zmulti,
    pivots,
    filtered,
    annonces,
    verbose,
    minute=False,
    r1=False,
    r4=False,
    r7=None,
    cand=None,
    szones=(),
    sdir=(),
    fortes=(),
    regl=None,
    etiquette=None,
    bloque=None,
):
    pos, trades, prev_close, bar, events, b15, win, closes = (
        None,
        [],
        None,
        [],
        [],
        [],
        [],
        [],
    )
    b15_n = (
        []
    )  # regle 92 : nombre de minutes de la seance a la cloture de chaque bougie 15m
    vols, pend = (
        [],
        None,
    )  # regle 66 : volumes 1 minute (volsec) ; signal en attente (attente)
    c67 = {"remed": {"rapport1", "origine", "plafond", "f1minute", "pause"}}.get(
        cand, {cand}
    )  # regle 67
    pos_zone, stopped = (
        None,
        {},
    )  # regle 67 (pause) : zone de la position, minute du dernier stop par zone
    v2_sz = (
        {z: [False, False] for z in sdir} if cand in ("v2", "union") else {}
    )  # regle 78 : zone de stops -> [balayee, reprise]
    v2_fused = fuse_zones(zday, szones) if cand in ("v2", "union") else []
    a15 = atr15_serie() if cand in ("zsatr", "zsvwap") else None
    zs_up = (
        tendance_haussiere(f"{d.index[0]:%Y-%m-%d}")
        if (cand == "zstendance" and len(d))
        else True
    )
    lt_up = None  # regle 95 (test 28) : tendance journaliere de la veille (None si moins de 20 jours d'historique)
    if cand == "lentetv" and len(d):
        cj_ = journalier_fce1(f"{d.index[0]:%Y-%m-%d}").Close
        lt_up = bool(cj_.iloc[-1] > cj_.iloc[-20:].mean()) if len(cj_) >= 20 else None
    umode, u_force = (
        None,
        False,
    )  # regle 86 (union) : gestion du trade en cours ("v2" ou "pres") ; signal dans une zone balayee
    v2_leg1, v2_stop0 = (
        None,
        None,
    )  # regle 78 : resultat de la 1re moitie ; stop initial
    zz = {
        "mode": None,
        "hi": None,
        "lo": None,
        "lv": [],
    }  # regle 79 : zigzag de la seance, niveaux confirmes
    hist = (
        []
    )  # regle 80 : toutes les minutes de la seance (bougies glissantes precedentes)
    phase2 = False  # regle 73 (sortie2) : 1er bord deja touche, stop au point d'entree, cible au 2e bord
    won, refused = (
        {},
        {},
    )  # regle 73 (deuxieme) : (zone, sens) -> minute du dernier gain / du dernier depassement refuse
    cr15 = {
        "call": None,
        "put": None,
    }  # regle 74 (creux15) : raison de blocage par sens, mise a jour a chaque cloture 15m
    sweeps = (
        {}
    )  # regle 73 (balayage) : (sens, reference) -> [reference, extreme atteint, index de la minute du balayage]
    edges = sorted(
        {e for z in zday for e in z}
    )  # regle 73 (sortie2) : bords des zones du jour
    fused = fuse_zones(zday, szones) if "plafond" in c67 else None
    pv, vv = 0.0, 0.0  # VWAP since 8h00 (affichage D4 seulement, aucune decision)
    # Regle 71 (outillage, affichage seulement, aucune decision) : zones de stops ecrites la veille et structure 3h
    disp_sz = stop_zones_for(f"{d.index[0]:%Y-%m-%d}") if len(d) else []
    day_highs, day_lows = [], []
    # etiquette : nom affiche quand deux versions partagent la meme logique (M1 = zonestops avec zones calculees)
    tag = (
        "[base15+zonestops] "
        if etiquette == "base_zonestops"
        else (
            f"[minute+R1{'+R4' if r4 else ''}+{etiquette or cand}] "
            if cand
            else (
                f"[minute+R1{'+R4' if r4 else ''}+{r7}] "
                if r7
                else (
                    "[minute+R1+R4] "
                    if r4
                    else (
                        "[minute+R1] "
                        if r1
                        else "[minute] " if minute else "[filtre] " if filtered else ""
                    )
                )
            )
        )
    )
    end_hm = (
        f"{session_end(d.index[0].strftime('%Y-%m-%d')):%H:%M}" if len(d) else "22:00"
    )
    for ts, r in d.iterrows():
        exited = False
        if pos:
            side, entry, stop, tgt, t_in = pos
            hit_s = r.Low <= stop if side == "call" else r.High >= stop
            hit_t = tgt is not None and (
                r.High >= tgt if side == "call" else r.Low <= tgt
            )
            if cand == "sortie2" and hit_t and not hit_s and not phase2:
                # regle 73 : 1er bord touche -> stop au point d'entree, cible au bord suivant (s'il existe)
                nxt = (
                    [e for e in edges if e > tgt]
                    if side == "call"
                    else [e for e in edges if e < tgt]
                )
                if nxt:
                    t2 = min(nxt) if side == "call" else max(nxt)
                    pos = (side, entry, entry, t2, t_in)
                    phase2, hit_t = True, False
                    if verbose:
                        print(
                            f"  {tag}{ts:%H:%M}  1er bord {tgt:g} touche : stop au point d'entree {entry:g}, cible {t2:g}"
                        )
            if (cand == "v2" or umode == "v2") and hit_t and not hit_s and not phase2:
                # regle 78 : moitie vendue a la 1re zone, stop du reste a l'entree, reste vise sur la zone de stops opposee
                v2_leg1 = (tgt - entry) if side == "call" else (entry - tgt)
                if side == "call":
                    nxt = [a for a, b, dr in sdir if dr == "haut" and a > tgt]
                    t2 = min(nxt) if nxt else None
                else:
                    nxt = [b for a, b, dr in sdir if dr == "bas" and b < tgt]
                    t2 = max(nxt) if nxt else None
                pos = (side, entry, entry, t2, t_in)
                phase2, hit_t = True, False
                if verbose:
                    print(
                        f"  {tag}{ts:%H:%M}  1re zone {tgt:g} touchee : moitie sortie ({v2_leg1:+.2f}), stop du reste a "
                        f"l'entree {entry:g}, cible {'22h' if t2 is None else f'{t2:g}'}"
                    )
            if cand == "suiveuse" and hit_t and not hit_s and not phase2:
                # regle 76 : 1er bord touche -> stop au prix d'entree, plus de cible ; le stop suit ensuite les bougies 15m
                pos = (side, entry, entry, None, t_in)
                phase2, hit_t = True, False
                if verbose:
                    print(
                        f"  {tag}{ts:%H:%M}  1er bord {tgt:g} touche : stop au point d'entree {entry:g}, sortie suiveuse"
                    )
            if hit_s or hit_t:
                px = stop if hit_s else tgt
                pts = (px - entry) if side == "call" else (entry - px)
                lab_s = (
                    "suiveur"
                    if (cand == "suiveuse" and phase2 and hit_s)
                    else ("stop" if hit_s else "cible")
                )
                if cand == "v2" or umode == "v2":
                    if phase2:
                        lab_s = "1re zone + " + ("stop entree" if hit_s else "cible 2")
                        pts = 0.5 * v2_leg1 + 0.5 * pts
                    stop = v2_stop0
                trades.append(
                    dict(
                        entree=t_in,
                        sortie=f"{ts:%H:%M}",
                        sens=side,
                        prix_entree=entry,
                        stop=stop,
                        cible=tgt,
                        prix_sortie=px,
                        raison=lab_s,
                        brut=pts,
                    )
                )
                if cand == "union":
                    trades[-1]["mode"] = umode
                if verbose:
                    print(
                        f"  {tag}{ts:%H:%M}  VENTE {side.upper()} a {px:g} ({lab_s}) : "
                        f"{pts:+.2f} brut, {pts - COST:+.2f} net"
                    )
                events.append(
                    dict(
                        t=f"{ts:%H:%M}",
                        kind="sortie",
                        side=side,
                        px=px,
                        why="stop" if hit_s else "cible",
                        net=round(pts - COST, 2),
                    )
                )
                if hit_s and pos_zone is not None:
                    stopped[pos_zone] = ts.hour * 60 + ts.minute
                if hit_t and pos_zone is not None:
                    won[(pos_zone, side)] = (
                        ts.hour * 60 + ts.minute
                    )  # regle 73 (deuxieme)
                pos = None
                phase2 = False
                exited = True
        bar.append(r)
        closes.append(r.Close)
        vols.append(r.Volume)
        pv += (r.High + r.Low + r.Close) / 3 * r.Volume
        vv += r.Volume
        day_highs.append(r.High)
        day_lows.append(r.Low)
        hist.append(r)
        if cand in ("niveauxjour", "bougies"):
            # regle 79 : zigzag causal (seuil ZZ_SEUIL) ; un extreme ne se confirme que par une minute posterieure
            i_z = len(day_lows) - 1
            if zz["hi"] is None:
                zz["hi"], zz["lo"] = (r.High, i_z), (r.Low, i_z)
            if r.High > zz["hi"][0]:
                zz["hi"] = (r.High, i_z)
            if r.Low < zz["lo"][0]:
                zz["lo"] = (r.Low, i_z)
            if (
                zz["mode"] in (None, "up")
                and zz["hi"][0] - r.Low >= ZZ_SEUIL
                and zz["hi"][1] < i_z
            ):
                zz["lv"].append(zz["hi"][0])
                zz["mode"], zz["lo"] = "down", (r.Low, i_z)
                if verbose:
                    print(
                        f"  {tag}{ts:%H:%M}  nouveau niveau du jour : sommet {zz['lv'][-1]:g}"
                    )
            elif (
                zz["mode"] in (None, "down")
                and r.High - zz["lo"][0] >= ZZ_SEUIL
                and zz["lo"][1] < i_z
            ):
                zz["lv"].append(zz["lo"][0])
                zz["mode"], zz["hi"] = "up", (r.High, i_z)
                if verbose:
                    print(
                        f"  {tag}{ts:%H:%M}  nouveau niveau du jour : creux {zz['lv'][-1]:g}"
                    )
        win = (win + [r])[-15:]
        for (
            a_,
            b_,
            dr_,
        ), st_v2 in (
            v2_sz.items()
        ):  # regle 78 : balayage puis reprise des zones de stops de la veille
            if dr_ == "bas":
                st_v2[0] = st_v2[0] or r.Low < a_
                st_v2[1] = st_v2[1] or (st_v2[0] and r.Close > b_)
            else:
                st_v2[0] = st_v2[0] or r.High > b_
                st_v2[1] = st_v2[1] or (st_v2[0] and r.Close < a_)
        if cand == "balayage" and len(day_lows) > 1:
            # regle 73 : balayage = depassement d'au plus BAL_MAX points d'un extreme de la seance deja installe (forme il y a
            # plus de 15 minutes) ou d'une zone de stops de la veille ; un depassement plus grand annule le balayage
            i_ = len(day_lows) - 1
            refs = (
                [("call", min(day_lows[:-15])), ("put", max(day_highs[:-15]))]
                if len(day_lows) > 15
                else []
            )
            refs += [("call", b_) for a_, b_, dr in sdir if dr == "bas"] + [
                ("put", a_) for a_, b_, dr in sdir if dr == "haut"
            ]
            for sd, ref in refs:
                key = (sd, ref)
                if sd == "call" and r.Low < ref:
                    sw = sweeps.get(key)
                    if r.Low >= ref - BAL_MAX:
                        sweeps[key] = [ref, min(r.Low, sw[1]) if sw else r.Low, i_]
                    else:
                        sweeps.pop(key, None)
                if sd == "put" and r.High > ref:
                    sw = sweeps.get(key)
                    if r.High <= ref + BAL_MAX:
                        sweeps[key] = [ref, max(r.High, sw[1]) if sw else r.High, i_]
                    else:
                        sweeps.pop(key, None)
            sweeps = {k: v for k, v in sweeps.items() if i_ - v[2] < 15}
        if ts.minute % 15 == 14:
            b = pd.DataFrame(bar)
            b15.append((b.Open.iloc[0], b.High.max(), b.Low.min(), b.Close.iloc[-1]))
            b15_n.append(len(day_highs))
            bar = []
            if cand == "suiveuse" and phase2 and pos:
                # regle 76 : a chaque cloture 15m, le stop suit le plus bas (plus haut) de la bougie 15m close, sans reculer
                s_side, s_entry, s_stop, s_tgt, s_tin = pos
                nst = (
                    max(s_stop, b15[-1][2] - SUIV_MARGE)
                    if s_side == "call"
                    else min(s_stop, b15[-1][1] + SUIV_MARGE)
                )
                if nst != s_stop:
                    pos = (s_side, s_entry, nst, s_tgt, s_tin)
                    if verbose:
                        print(f"  {tag}{ts:%H:%M}  stop suiveur {s_stop:g} -> {nst:g}")
            if cand == "creux15":
                cr15 = creux15_state(b15)
            if cand == "deuxieme":
                # regle 73 : depassement refuse = bougie 15m qui depasse la zone puis cloture de retour, corps >= DEUX_CORPS
                o5, h5, l5, c5 = b15[-1]
                for z_ in zday:
                    if h5 > z_[1] and c5 <= z_[1] and o5 - c5 >= DEUX_CORPS:
                        refused[(z_, "call")] = ts.hour * 60 + ts.minute + 1
                    if l5 < z_[0] and c5 >= z_[0] and c5 - o5 >= DEUX_CORPS:
                        refused[(z_, "put")] = ts.hour * 60 + ts.minute + 1
        elif not minute:
            continue
        if minute:
            # decision at every 1-minute close, on a sliding 15-minute window; signals need a crossing on this minute
            h, l, c = max(x.High for x in win), min(x.Low for x in win), r.Close
            o_ = win[0].Open
        else:
            o, h, l, c = b15[-1]
            o_ = o
        close_hm = (ts + pd.Timedelta(minutes=1)).strftime("%H:%M")
        pc, prev_close = prev_close, c
        if (
            pos
            or (minute and exited)
            or close_hm >= end_hm
            or not ("08:15" <= close_hm <= "21:30")
            or (bloque and close_hm <= bloque)
        ):
            continue
        cands = []
        excl = None
        if (
            D3 and cand != "sansexcl"
        ):  # regle 94 (test 27) : sansexcl n'applique pas la regle 35
            cm3 = int(close_hm[:2]) * 60 + int(close_hm[3:])
            if "15:30" <= close_hm <= "15:45":
                excl = "regle 35 (ouverture americaine 15h30-15h45)"
            elif "17:30" <= close_hm <= "17:35":
                excl = "regle 35 (fixing 17h30-17h35)"
            else:
                for a in annonces:
                    if abs(cm3 - (int(a[:2]) * 60 + int(a[3:]))) <= D3_MIN:
                        excl = f"regle 35 (annonce a {a}, 15 minutes avant et apres)"
        zuse = zday
        if fused is not None:
            zuse = fused  # regle 67 (plafond)
        if cand == "bornes":
            zuse = sorted(set(zday) | set(day_bornes(b15)))
        if cand == "plusieursmois":
            zuse = sorted(
                set(zday) | set(zmulti)
            )  # regle 66 : zones de plusieurs mois aussi niveaux d'entree
        if cand in ("niveauxjour", "bougies"):
            zuse = sorted(
                set(zday) | {(v - ZZ_ZONE, v + ZZ_ZONE) for v in zz["lv"]}
            )  # regles 79 et 80
        for lo, hi in zuse:
            if (
                h >= lo
                and c < lo
                and (not minute or (pc is not None and pc >= lo))
                and (not D1 or o_ <= hi)
            ):
                cands.append(
                    (
                        "put",
                        h + MARGIN,
                        f"rejet de {lo:g}-{hi:g} (plus haut {h:g})",
                        "ret",
                        (lo, hi),
                    )
                )
            if (
                l <= hi
                and c > hi
                and (not minute or (pc is not None and pc <= hi))
                and (not D1 or o_ >= lo)
            ):
                cands.append(
                    (
                        "call",
                        l - MARGIN,
                        f"rebond sur {lo:g}-{hi:g} (plus bas {l:g})",
                        "ret",
                        (lo, hi),
                    )
                )
            if pc is not None and pc <= hi and c >= hi + BREAK:
                cands.append(
                    ("call", lo - MARGIN, f"cassure de {lo:g}-{hi:g}", "cas", (lo, hi))
                )
            if pc is not None and pc >= lo and c <= lo - BREAK:
                cands.append(
                    (
                        "put",
                        hi + MARGIN,
                        f"cassure de {lo:g}-{hi:g} vers le bas",
                        "cas",
                        (lo, hi),
                    )
                )
            if (
                "rebondmeche" in c67
                and minute
                and pc is not None
                and len(win) >= REB_MIN
            ):
                # regle 67 : la meche des REB_MIN dernieres minutes a touche la zone, la cloture est restee de l'autre cote
                rl, rh = min(x.Low for x in win[-REB_MIN:]), max(
                    x.High for x in win[-REB_MIN:]
                )
                if rl <= hi and c > hi and pc > hi and c > pc and (not D1 or o_ >= lo):
                    cands.append(
                        (
                            "call",
                            rl - MARGIN,
                            f"rebond sur meche {lo:g}-{hi:g} (plus bas {rl:g})",
                            "ret",
                            (lo, hi),
                        )
                    )
                if rh >= lo and c < lo and pc < lo and c < pc and (not D1 or o_ <= hi):
                    cands.append(
                        (
                            "put",
                            rh + MARGIN,
                            f"rejet sur meche {lo:g}-{hi:g} (plus haut {rh:g})",
                            "ret",
                            (lo, hi),
                        )
                    )
            if cand in ("lente", "r1lente", "lentetv") and minute and len(closes) > 1:
                # regle 95 (test 28) : lentetv, cassure lente seulement dans le sens de la tendance et de la VWAP
                vw_lt = pv / vv if vv else c
                lt_call = cand != "lentetv" or (lt_up is True and c > vw_lt)
                lt_put = cand != "lentetv" or (lt_up is False and c < vw_lt)
                # regle 63, D2 : la cloture passe de <= bord a >= bord + 3 en au plus LENTE_MIN minutes, premier
                # passage a bord + 3 depuis la derniere cloture <= bord
                prev = closes[-1 - LENTE_MIN : -1]
                if c >= hi + BREAK and not (pc is not None and pc <= hi):
                    idx = [k for k, x in enumerate(prev) if x <= hi]
                    if (
                        idx
                        and all(x < hi + BREAK for x in prev[idx[-1] + 1 :])
                        and lt_call
                    ):
                        cands.append(
                            (
                                "call",
                                lo - MARGIN,
                                f"cassure lente de {lo:g}-{hi:g}",
                                "cas",
                                (lo, hi),
                            )
                        )
                if c <= lo - BREAK and not (pc is not None and pc >= lo):
                    idx = [k for k, x in enumerate(prev) if x >= lo]
                    if (
                        idx
                        and all(x > lo - BREAK for x in prev[idx[-1] + 1 :])
                        and lt_put
                    ):
                        cands.append(
                            (
                                "put",
                                hi + MARGIN,
                                f"cassure lente de {lo:g}-{hi:g} vers le bas",
                                "cas",
                                (lo, hi),
                            )
                        )
        if cand == "balayage" and minute and pc is not None:
            # regle 73 : retour de l'autre cote de la reference apres un balayage de BAL_MAX points au plus ; stop 2 points
            # derriere l'extreme balaye ; type "bal" : R1 ne s'applique pas
            for (sd, ref), (ref_, ext, i0) in list(sweeps.items()):
                back = (
                    (c > ref and (pc <= ref or i0 == len(day_lows) - 1))
                    if sd == "call"
                    else (c < ref and (pc >= ref or i0 == len(day_lows) - 1))
                )
                if back:
                    cands.append(
                        (
                            sd,
                            ext - MARGIN if sd == "call" else ext + MARGIN,
                            f"balayage de {ref:g} ({'plus bas' if sd == 'call' else 'plus haut'} {ext:g})",
                            "bal",
                            (ref, ref),
                        )
                    )
                    sweeps.pop((sd, ref), None)
        if cand == "cassestops":
            # regle 66 : cassure d'une zone de stops ecrite la veille, dans le sens des stops (vendeurs : vers le haut ;
            # acheteurs : vers le bas) ; meme mecanique qu'une cassure de zone (3 points, stop 2 points de l'autre cote)
            for a_, b_, dir_ in sdir:
                if dir_ == "haut" and pc is not None and pc <= b_ and c >= b_ + BREAK:
                    cands.append(
                        (
                            "call",
                            a_ - MARGIN,
                            f"cassure de la zone de stops {a_:g}-{b_:g}",
                            "cas",
                            (a_, b_),
                        )
                    )
                if dir_ == "bas" and pc is not None and pc >= a_ and c <= a_ - BREAK:
                    cands.append(
                        (
                            "put",
                            b_ + MARGIN,
                            f"cassure de la zone de stops {a_:g}-{b_:g} vers le bas",
                            "cas",
                            (a_, b_),
                        )
                    )
        if cand == "interieur" and cands:
            # regle 66 : un rebond ou un rejet dont la fenetre a ouvert DANS la zone est une sortie de zone : traite comme
            # une cassure (stop 2 points de l'autre cote de la zone ; R1 ne s'applique plus, comme pour les cassures)
            new_ = []
            for cd in cands:
                lo_, hi_ = cd[4]
                if cd[3] == "ret" and lo_ <= o_ <= hi_:
                    cd = (
                        cd[0],
                        lo_ - MARGIN if cd[0] == "call" else hi_ + MARGIN,
                        f"sortie de {lo_:g}-{hi_:g} venue de l'interieur",
                        "cas",
                        cd[4],
                    )
                new_.append(cd)
            cands = new_
        if cand == "attente":
            # regle 66 : un signal bloque par la regle 35 reste en attente ; a la premiere minute permise (au plus
            # ATTENTE_MAX minutes apres le dernier blocage), il est pris si le prix est encore du bon cote de la zone
            # et du stop ; sinon il est abandonne
            cm_a = int(close_hm[:2]) * 60 + int(close_hm[3:])
            if pend and not excl:
                pcd, pt = pend
                lo_, hi_ = pcd[4]
                ok_ = (
                    (c > hi_ and c > pcd[1])
                    if pcd[0] == "call"
                    else (c < lo_ and c < pcd[1])
                )
                if not cands and cm_a - pt <= ATTENTE_MAX and ok_:
                    cands = [
                        (
                            pcd[0],
                            pcd[1],
                            f"{pcd[2]} (signal en attente de {pt // 60:02d}h{pt % 60:02d})",
                            pcd[3],
                            pcd[4],
                        )
                    ]
                pend = None
            if excl and cands:
                pend = (cands[-1], cm_a)
        if excl and cands:
            cd = cands[-1]
            if verbose:
                print(f"  {tag}{close_hm}  ({cd[2]}) {cd[0]} BLOQUE : {excl}")
            events.append(
                dict(
                    t=close_hm,
                    kind="ignore",
                    side=cd[0],
                    px=c,
                    why=f"{cd[2]} ; bloque par {excl}",
                )
            )
            continue
        cm_ = int(close_hm[:2]) * 60 + int(close_hm[3:])
        ann_recent = cand == "r1annonce" and any(
            0 <= cm_ - (int(a[:2]) * 60 + int(a[3:])) <= ANNONCE_MIN for a in annonces
        )  # regle 63, D3
        if cands and c67 & {"origine", "f1minute", "pause"}:
            # regle 67 : origine (une cassure exige que la fenetre ait ouvert du bon cote : au plus au haut de la zone pour
            # un call, au moins au bas pour un put) ; f1minute (retournement a F1M_DIST points au-dela du bord) ; pause (pas
            # d'entree sur une zone moins de PAUSE_MIN minutes apres un stop sur cette zone)
            kept = []
            for cd in cands:
                lo_, hi_ = cd[4]
                why_ = None
                if (
                    "origine" in c67
                    and cd[3] == "cas"
                    and (
                        (cd[0] == "call" and o_ > hi_) or (cd[0] == "put" and o_ < lo_)
                    )
                ):
                    why_ = "origine (cassure venue de l'autre cote)"
                if (
                    "f1minute" in c67
                    and cd[3] == "ret"
                    and (
                        (cd[0] == "put" and c > lo_ - F1M_DIST)
                        or (cd[0] == "call" and c < hi_ + F1M_DIST)
                    )
                ):
                    why_ = "F1 minute (cloture a moins de 2 points du bord)"
                if (
                    "pause" in c67
                    and cd[4] in stopped
                    and cm_ - stopped[cd[4]] < PAUSE_MIN
                ):
                    why_ = f"pause apres le stop de {stopped[cd[4]] // 60:02d}h{stopped[cd[4]] % 60:02d}"
                if why_:
                    if verbose:
                        print(f"  {tag}{close_hm}  ({cd[2]}) {cd[0]} BLOQUE : {why_}")
                    events.append(
                        dict(
                            t=close_hm,
                            kind="ignore",
                            side=cd[0],
                            px=c,
                            why=f"{cd[2]} ; bloque : {why_}",
                        )
                    )
                    continue
                kept.append(cd)
            cands = kept
        if r1 and cands and not ann_recent:
            ref = closes[
                max(0, len(closes) - 61)
            ]  # close 60 minutes ago (or the first close of the session)

            def premier_(
                cd,
            ):  # regle 67 (r1premier) : zone forte jamais touchee avant la fenetre de 15 minutes
                if "r1premier" not in c67 or cd[4] not in fortes:
                    return False
                lo_, hi_ = cd[4]
                n0 = len(day_highs) - len(win)
                return not any(
                    day_highs[k] >= lo_ and day_lows[k] <= hi_
                    for k in range(max(0, n0))
                )

            def capit_(
                cd,
            ):  # regle 90 (test 24) : R1 leve apres une bougie 1 minute de capitulation sur la zone
                if cand != "capitulation" or cd[3] != "ret":
                    return False
                lo_, hi_ = cd[4]
                for j in range(max(0, len(hist) - CAP_FEN), len(hist)):
                    bj = hist[j]
                    hmj = f"{bj.name:%H:%M}"
                    if (
                        "09:00" <= hmj <= "09:05"
                        or "15:30" <= hmj <= "15:45"
                        or j < CAP_FEN
                    ):
                        continue
                    ref_v = vols[max(0, j - 60) : j]
                    rng_ = bj.High - bj.Low
                    if (
                        rng_ <= 0
                        or not ref_v
                        or bj.Volume < CAP_VOL * (sum(ref_v) / len(ref_v))
                    ):
                        continue
                    if (
                        cd[0] == "call"
                        and min(bj.Open, bj.Close) - bj.Low >= CAP_MECHE * rng_
                        and lo_ - CAP_ZONE <= bj.Low <= hi_ + CAP_ZONE
                        and c > bj.Low
                    ):
                        return True
                    if (
                        cd[0] == "put"
                        and bj.High - max(bj.Open, bj.Close) >= CAP_MECHE * rng_
                        and lo_ - CAP_ZONE <= bj.High <= hi_ + CAP_ZONE
                        and c < bj.High
                    ):
                        return True
                return False

            kept = [
                cd
                for cd in cands
                if premier_(cd)
                or capit_(cd)
                or not (
                    (
                        cd[3] == "ret"
                        or (cand == "r1lente" and cd[2].startswith("cassure lente"))
                    )
                    and (1 if cd[0] == "call" else -1) * (c - ref) < 0
                )
            ]
            if not kept:
                cd = cands[-1]
                if verbose:
                    print(
                        f"  {tag}{close_hm}  ({cd[2]}) {cd[0]} BLOQUE : R1 retournement contre la derniere heure"
                    )
                events.append(
                    dict(
                        t=close_hm,
                        kind="ignore",
                        side=cd[0],
                        px=c,
                        why=f"{cd[2]} ; bloque par R1 (contre la derniere heure)",
                    )
                )
                continue
            cands = kept
        if r4 and cands and "17:15" <= close_hm <= "17:45":
            cd = cands[-1]
            if verbose:
                print(
                    f"  {tag}{close_hm}  ({cd[2]}) {cd[0]} BLOQUE : R4 fixing 17h15-17h45"
                )
            events.append(
                dict(
                    t=close_hm,
                    kind="ignore",
                    side=cd[0],
                    px=c,
                    why=f"{cd[2]} ; bloque par R4 (fixing 17h15-17h45)",
                )
            )
            continue
        if cand == "bougies" and cands:
            # regle 80 : confirmation par la figure de la bougie glissante de 15 minutes W (P et E : les 15 et 30 minutes d'avant)
            def bar15_(xs):
                return (
                    xs[0].Open,
                    max(x.High for x in xs),
                    min(x.Low for x in xs),
                    xs[-1].Close,
                )

            P_ = bar15_(hist[-30:-15]) if len(hist) >= 30 else None
            E_ = bar15_(hist[-45:-30]) if len(hist) >= 45 else None
            figs = bougie_fig(o_, h, l, c, P_, E_)
            kept = []
            for cd in cands:
                if cd[3] == "cas":
                    ok_ = (
                        "grande verte" if cd[0] == "call" else "grande rouge"
                    ) in figs
                    if ok_:
                        cd = (
                            cd[0],
                            l - MARGIN if cd[0] == "call" else h + MARGIN,
                            cd[2],
                            cd[3],
                            cd[4],
                        )
                else:
                    want = (
                        {"marteau", "avalement haussier", "etoile du matin"}
                        if cd[0] == "call"
                        else {"etoile filante", "avalement baissier", "etoile du soir"}
                    )
                    ok_ = bool(figs & want)
                if not ok_:
                    if verbose:
                        print(
                            f"  {tag}{close_hm}  ({cd[2]}) {cd[0]} BLOQUE : pas de figure de bougie dans le sens "
                            f"(bougie 15m : {', '.join(sorted(figs)) or 'aucune figure'})"
                        )
                    events.append(
                        dict(
                            t=close_hm,
                            kind="ignore",
                            side=cd[0],
                            px=c,
                            why=f"{cd[2]} ; pas de figure de bougie",
                        )
                    )
                    continue
                if verbose:
                    print(
                        f"  {tag}{close_hm}  ({cd[2]}) {cd[0]} confirme par : {', '.join(sorted(figs))}"
                    )
                kept.append(cd)
            cands = kept
        if cand in ("extreme", "deuxieme") and cands:
            kept = []
            vw_ = pv / vv if vv else c
            for cd in cands:
                why_ = None
                if cand == "extreme" and cd[3] == "ret":
                    if (
                        cd[0] == "call"
                        and max(day_highs) - c <= EXT_DIST
                        and c - vw_ > EXT_VWAP
                    ):
                        why_ = f"achat a {max(day_highs) - c:g} pt du plus haut du jour, {c - vw_:.1f} pts au-dessus de la VWAP"
                    if (
                        cd[0] == "put"
                        and c - min(day_lows) <= EXT_DIST
                        and vw_ - c > EXT_VWAP
                    ):
                        why_ = f"vente a {c - min(day_lows):g} pt du plus bas du jour, {vw_ - c:.1f} pts sous la VWAP"
                if cand == "deuxieme":
                    for src_, lab_ in (
                        (won, "un gain"),
                        (refused, "un depassement refuse"),
                    ):
                        t0 = src_.get((cd[4], cd[0]))
                        if t0 is not None and 0 <= cm_ - t0 < DEUX_MIN:
                            why_ = f"2e tentative {cm_ - t0} min apres {lab_} sur {cd[4][0]:g}-{cd[4][1]:g}"
                if why_:
                    if verbose:
                        print(f"  {tag}{close_hm}  ({cd[2]}) {cd[0]} BLOQUE : {why_}")
                    events.append(
                        dict(
                            t=close_hm,
                            kind="ignore",
                            side=cd[0],
                            px=c,
                            why=f"{cd[2]} ; bloque : {why_}",
                        )
                    )
                    continue
                kept.append(cd)
            cands = kept
        if cand == "creux15" and cands:
            kept = []
            for cd in cands:
                if cr15.get(cd[0]):
                    if verbose:
                        print(
                            f"  {tag}{close_hm}  ({cd[2]}) {cd[0]} BLOQUE : {cr15[cd[0]]}"
                        )
                    events.append(
                        dict(
                            t=close_hm,
                            kind="ignore",
                            side=cd[0],
                            px=c,
                            why=f"{cd[2]} ; bloque : {cr15[cd[0]]}",
                        )
                    )
                    continue
                kept.append(cd)
            cands = kept
        u_force = False
        if cand in ("v2", "union") and cands and szones:
            inz = [(a, b) for a, b in szones if a <= c <= b]
            u_force = bool(
                inz
            )  # regle 86 : entree dans une zone de stops -> seulement en V2 (balayee et reprise)
            bad = [
                z
                for z in inz
                if not any(k[:2] == z and v[0] and v[1] for k, v in v2_sz.items())
            ]
            if bad:
                for cd in cands:
                    if verbose:
                        print(
                            f"  {tag}{close_hm}  ({cd[2]}) {cd[0]} BLOQUE : zone de stops {bad[0][0]:g}-{bad[0][1]:g} non balayee et reprise"
                        )
                    events.append(
                        dict(
                            t=close_hm,
                            kind="ignore",
                            side=cd[0],
                            px=c,
                            why=f"{cd[2]} ; zone de stops non balayee et reprise",
                        )
                    )
                cands = []
        atr_now = None
        if a15 is not None:
            prev_a = a15[a15.index <= ts]
            atr_now = float(prev_a.iloc[-1]) if len(prev_a) else None
        if cand == "zsvwap" and cands:
            # regle 91 (I2) : retournement seulement si le prix est etire (|prix - VWAP| >= I2_ECART x ATR 15m, du bon
            # cote) ; cassure seulement dans le sens de l'ecart a la VWAP de seance
            vw_ = pv / vv if vv else c
            e_ = (c - vw_) / atr_now if atr_now else 0.0
            kept = []
            for cd in cands:
                ok_ = (
                    cd[3] == "ret"
                    and (
                        (cd[0] == "call" and e_ <= -I2_ECART)
                        or (cd[0] == "put" and e_ >= I2_ECART)
                    )
                ) or (
                    cd[3] == "cas"
                    and ((cd[0] == "call" and e_ > 0) or (cd[0] == "put" and e_ < 0))
                )
                if not ok_:
                    if verbose:
                        print(
                            f"  {tag}{close_hm}  ({cd[2]}) {cd[0]} BLOQUE : ecart a la VWAP {e_:+.2f} ATR"
                        )
                    events.append(
                        dict(
                            t=close_hm,
                            kind="ignore",
                            side=cd[0],
                            px=c,
                            why=f"{cd[2]} ; bloque : ecart VWAP",
                        )
                    )
                    continue
                kept.append(cd)
            cands = kept
        if cand == "zstendance" and cands and not zs_up:
            # regle 89 : calls seulement si la cloture de la veille est au-dessus de sa moyenne 20 jours ; puts toujours
            for cd in [x for x in cands if x[0] == "call"]:
                if verbose:
                    print(
                        f"  {tag}{close_hm}  ({cd[2]}) call BLOQUE : cloture de la veille sous sa moyenne 20 jours"
                    )
                events.append(
                    dict(
                        t=close_hm,
                        kind="ignore",
                        side="call",
                        px=c,
                        why=f"{cd[2]} ; bloque : tendance journaliere",
                    )
                )
            cands = [x for x in cands if x[0] != "call"]
        if (
            cand in ("zonestops", "milieu", "zstendance", "zsatr", "zsvwap", "zscible")
            and cands
        ):
            kept = []
            for cd in cands:
                lo_, hi_ = cd[4]
                why_ = None
                if cand in (
                    "zonestops",
                    "zstendance",
                    "zsatr",
                    "zsvwap",
                    "zscible",
                ) and any(a <= c <= b for a, b in szones):
                    why_ = (
                        "entree dans une zone de stops calculee (M1)"
                        if etiquette == "zsm1"
                        else "entree dans une zone de stops ecrite la veille"
                    )
                if cand == "milieu" and len(day_highs) > 1:
                    H, L = max(day_highs[:-1]), min(day_lows[:-1])
                    if H - L >= MILIEU_MIN and abs(
                        (lo_ + hi_) / 2 - (H + L) / 2
                    ) <= MILIEU_FRAC / 2 * (H - L):
                        why_ = f"borne au milieu du range du jour ({L:g}-{H:g})"
                if why_:
                    if verbose:
                        print(f"  {tag}{close_hm}  ({cd[2]}) {cd[0]} BLOQUE : {why_}")
                    events.append(
                        dict(
                            t=close_hm,
                            kind="ignore",
                            side=cd[0],
                            px=c,
                            why=f"{cd[2]} ; bloque : {why_}",
                        )
                    )
                    continue
                kept.append(cd)
            cands = kept
        if cand == "volsec" and cands and len(vols) > VOLSEC_N + 10:
            # regle 66 : un rebond ou un rejet exige que le volume seche : moyenne des VOLSEC_N minutes avant la minute
            # du signal < VOLSEC_RATIO x moyenne des VOLSEC_REF minutes d'avant (au moins 10) ; cassures non concernees
            rec = vols[-1 - VOLSEC_N : -1]
            ref_ = vols[max(0, len(vols) - 1 - VOLSEC_N - VOLSEC_REF) : -1 - VOLSEC_N]
            mr, mf = sum(rec) / len(rec), sum(ref_) / len(ref_)
            kept = []
            for cd in cands:
                if cd[3] == "ret" and not (mf > 0 and mr < VOLSEC_RATIO * mf):
                    why_ = f"volume qui ne seche pas ({mr:.0f} contre {mf:.0f} lots par minute)"
                    if verbose:
                        print(f"  {tag}{close_hm}  ({cd[2]}) {cd[0]} BLOQUE : {why_}")
                    events.append(
                        dict(
                            t=close_hm,
                            kind="ignore",
                            side=cd[0],
                            px=c,
                            why=f"{cd[2]} ; bloque : {why_}",
                        )
                    )
                    continue
                kept.append(cd)
            cands = kept
        if cand == "aimant" and cands:
            # regle 63, D1 : plus d'entree sur une borne deja franchie AIMANT_N fois dans la seance (clotures
            # passees d'un cote a l'autre de la zone, les clotures dans la zone ne comptent pas)
            kept = []
            for cd in cands:
                lo_, hi_ = cd[4]
                sides = [
                    1 if x > hi_ else -1 for x in closes[:-1] if x > hi_ or x < lo_
                ]
                n_ = sum(1 for a, b in zip(sides, sides[1:]) if a != b)
                if n_ >= AIMANT_N:
                    if verbose:
                        print(
                            f"  {tag}{close_hm}  ({cd[2]}) {cd[0]} BLOQUE : borne aimant ({n_} franchissements)"
                        )
                    events.append(
                        dict(
                            t=close_hm,
                            kind="ignore",
                            side=cd[0],
                            px=c,
                            why=f"{cd[2]} ; bloque : borne aimant ({n_} franchissements)",
                        )
                    )
                    continue
                kept.append(cd)
            cands = kept
        if r7 and cands:
            kept = []
            for cd in cands:
                if cd[3] == "cas" and len(closes) > 1:
                    lo_, hi_ = cd[4]
                    s_ = 1 if cd[0] == "call" else -1
                    edge = hi_ if s_ == 1 else lo_
                    sg = [int(x > edge) - int(x < edge) for x in closes[:-1]]
                    crosses = sum(1 for a, b in zip(sg, sg[1:]) if a != b)
                    dext = (
                        (max(day_highs[:-1]) - c)
                        if s_ == 1
                        else (c - min(day_lows[:-1]))
                    )
                    first, near = crosses <= 2, dext <= 2
                    block = {
                        "R7": first or near,
                        "R7a": near,
                        "R7b": crosses == 0,
                        "R7c": first and near,
                    }[r7]
                    if block:
                        if verbose:
                            print(
                                f"  {tag}{close_hm}  ({cd[2]}) {cd[0]} BLOQUE : {r7} (premier passage / extreme du jour)"
                            )
                        events.append(
                            dict(
                                t=close_hm,
                                kind="ignore",
                                side=cd[0],
                                px=c,
                                why=f"{cd[2]} ; bloque par {r7} (premier passage / extreme du jour)",
                            )
                        )
                        continue
                kept.append(cd)
            cands = kept
        if not cands:
            continue
        sig, blocked = cands[-1], None
        if filtered:
            lows, highs = swings(b15)
            ok = []
            for cd in cands:
                side, stop, why, kind, (lo, hi) = cd
                reason = None
                if kind == "ret" and (
                    (side == "put" and c > lo - F1_DIST)
                    or (side == "call" and c < hi + F1_DIST)
                ):
                    reason = "F1 cloture a moins de 2 points du bord"
                elif annonces:
                    cm = int(close_hm[:2]) * 60 + int(close_hm[3:])
                    for a in annonces:
                        am = int(a[:2]) * 60 + int(a[3:])
                        if am - F4_MIN <= cm < am:
                            reason = f"F4 annonce a {a}"
                if reason:
                    blocked = (cd, reason)
                else:
                    ok.append(cd)
            if not ok:
                cd, reason = blocked
                if verbose:
                    print(f"  {tag}{close_hm}  ({cd[2]}) {cd[0]} BLOQUE : {reason}")
                events.append(
                    dict(
                        t=close_hm,
                        kind="ignore",
                        side=cd[0],
                        px=c,
                        why=f"{cd[2]} ; bloque par {reason}",
                    )
                )
                continue
            sig = ok[-1]
        side, stop, why, kind, _ = sig
        if cand == "zsatr" and atr_now:
            # regle 91 (I1) : marge du stop = max(2 points ; I1_STOP x ATR 15m) au-dela du point de reference
            extra = max(MARGIN, I1_STOP * atr_now) - MARGIN
            stop = stop - extra if side == "call" else stop + extra
        if "plafond" in c67 and kind == "ret":
            # regle 67 : stop 2 points au-dela de la zone fusionnee (zone de stops comprise)
            lo_, hi_ = sig[4]
            stop = (
                min(stop, lo_ - MARGIN) if side == "call" else max(stop, hi_ + MARGIN)
            )
        if cand == "stopzone" and kind == "ret":
            # regle 66 : stop 2 points au-dela de toute la zone (et de l'extreme de la fenetre s'il est plus loin)
            lo_, hi_ = sig[4]
            stop = (
                min(stop, lo_ - MARGIN) if side == "call" else max(stop, hi_ + MARGIN)
            )
        stop_p = stop  # regle 86 (union) : stop de la version presentee
        if cand in ("v2", "union"):
            # regle 78 : stop MARGIN points au-dela de toute la poche (extreme, zone fusionnee, creux/sommets 15m egaux)
            ref = stop + MARGIN if side == "call" else stop - MARGIN
            lo_, hi_ = sig[4]
            fz = [z for z in v2_fused if z[0] <= lo_ and z[1] >= hi_]
            pts15 = [x[2] for x in b15] if side == "call" else [x[1] for x in b15]
            eq = [
                v
                for i_, v in enumerate(pts15)
                if any(abs(v - w) <= V2_EGAL for j_, w in enumerate(pts15) if j_ != i_)
            ]
            if side == "call":
                poche = min(
                    [ref]
                    + [z[0] for z in fz]
                    + [v for v in eq if ref - V2_POCHE <= v <= ref]
                )
                stop = min(stop, poche - MARGIN)
            else:
                poche = max(
                    [ref]
                    + [z[1] for z in fz]
                    + [v for v in eq if ref <= v <= ref + V2_POCHE]
                )
                stop = max(stop, poche + MARGIN)
        tgt = target(side, c, zuse)
        src = "jour"
        if tgt is None:
            tgt, src = target(side, c, zmulti), "plusieurs mois"
        if cand == "zscible":
            tgt0 = tgt
            tgt, ob_ = cible_obstacle(
                side, c, tgt, zday, szones, b15, b15_n, day_highs, day_lows
            )
            if ob_:
                src = f"{src}, ramenee de {tgt0:g} avant {ob_}"
        if cand == "union":
            # regle 86 : V2 si le gain couvre le risque (stop au-dela de la poche) ; sinon presentee hors zone de stops
            if tgt is not None and abs(tgt - c) >= abs(c - stop):
                umode = "v2"
            elif not u_force:
                umode, stop = "pres", stop_p
            else:
                if verbose:
                    print(
                        f"  {tag}{close_hm}  ({why}) {side} BLOQUE : zone de stops balayee mais gain inferieur au risque"
                    )
                events.append(
                    dict(
                        t=close_hm,
                        kind="ignore",
                        side=side,
                        px=c,
                        why=f"{why} ; zone de stops, gain inferieur au risque",
                    )
                )
                continue
        if (
            cand == "zsatr"
            and atr_now
            and tgt is not None
            and abs(tgt - c) < I1_CIBLE * atr_now
        ):
            if verbose:
                print(
                    f"  {tag}{close_hm}  ({why}) {side} IGNORE : cible a {abs(tgt - c):g} pts, moins de 0,5 ATR 15m ({atr_now:.1f})"
                )
            events.append(
                dict(
                    t=close_hm,
                    kind="ignore",
                    side=side,
                    px=c,
                    why=f"{why} ; cible < 0,5 ATR",
                )
            )
            continue
        if cand == "v2" and (tgt is None or abs(tgt - c) < abs(c - stop)):
            if verbose:
                print(
                    f"  {tag}{close_hm}  ({why}) {side} IGNORE : gain {'-' if tgt is None else f'{abs(tgt - c):g}'} pts "
                    f"inferieur au risque {abs(c - stop):g} pts (stop {stop:g} au-dela de la poche)"
                )
            events.append(
                dict(
                    t=close_hm,
                    kind="ignore",
                    side=side,
                    px=c,
                    why=f"{why} ; gain inferieur au risque",
                )
            )
            continue
        if cand == "principeA":
            why_ = None
            if src != "jour" or tgt is None:
                why_ = "cible sur un niveau plusieurs mois (aucune zone du jour devant)"
            elif side == "call" and max(day_highs) - c <= A_EXT:
                why_ = f"achat a {max(day_highs) - c:g} pt du plus haut du jour"
            elif side == "put" and c - min(day_lows) <= A_EXT:
                why_ = f"vente a {c - min(day_lows):g} pt du plus bas du jour"
            elif b15:
                vw_a, last15 = (pv / vv if vv else c), b15[-1][3]
                st_ = creux15_state(b15)
                if side == "call" and last15 < vw_a and st_["call"]:
                    why_ = f"seance baissiere : cloture 15m {last15:g} sous la VWAP {vw_a:.1f} et {st_['call']}"
                if side == "put" and last15 > vw_a and st_["put"]:
                    why_ = f"seance haussiere : cloture 15m {last15:g} au-dessus de la VWAP {vw_a:.1f} et {st_['put']}"
            if why_:
                if verbose:
                    print(f"  {tag}{close_hm}  ({why}) {side} BLOQUE : {why_}")
                events.append(
                    dict(
                        t=close_hm,
                        kind="ignore",
                        side=side,
                        px=c,
                        why=f"{why} ; bloque : {why_}",
                    )
                )
                continue
        # regle 72 (versions d'information) : zone de stops de la veille deja balayee ; stop colle au reglement
        if cand == "balayee" and sdir:
            prev_lo, prev_hi = min(day_lows[:-1], default=c), max(
                day_highs[:-1], default=c
            )
            swept = [
                (a, b)
                for a, b, dr in sdir
                if a - 0.001 <= c <= b + 0.001
                and ((dr == "bas" and prev_lo <= a) or (dr == "haut" and prev_hi >= b))
            ]
            if swept:
                if verbose:
                    print(
                        f"  {tag}{close_hm}  ({why}) {side} BLOQUE : zone de stops {swept[0][0]:g}-{swept[0][1]:g} deja balayee"
                    )
                events.append(
                    dict(
                        t=close_hm,
                        kind="ignore",
                        side=side,
                        px=c,
                        why=f"{why} ; zone de stops deja balayee",
                    )
                )
                continue
        if cand == "reglement" and regl is not None and abs(stop - regl) < REGL_DIST:
            if verbose:
                print(
                    f"  {tag}{close_hm}  ({why}) {side} BLOQUE : stop {stop:g} a {abs(stop - regl):.1f} pt du reglement {regl:g}"
                )
            events.append(
                dict(
                    t=close_hm,
                    kind="ignore",
                    side=side,
                    px=c,
                    why=f"{why} ; stop colle au reglement",
                )
            )
            continue
        if "rapport1" in c67 and tgt is not None and abs(tgt - c) < abs(c - stop):
            if verbose:
                print(
                    f"  {tag}{close_hm}  ({why}) {side} IGNORE : rapport {abs(tgt - c) / abs(c - stop):.2f} (cible plus proche que le stop)"
                )
            events.append(
                dict(
                    t=close_hm,
                    kind="ignore",
                    side=side,
                    px=c,
                    why=f"{why} ; rapport cible/stop < 1",
                )
            )
            continue
        if tgt is not None and abs(tgt - c) <= MIN_TGT:
            if verbose:
                print(
                    f"  {tag}{close_hm}  ({why}) {side} IGNORE : cible {tgt:g} a {abs(tgt - c):.1f} point(s)"
                )
            events.append(
                dict(
                    t=close_hm,
                    kind="ignore",
                    side=side,
                    px=c,
                    why=f"{why} ; cible {tgt:g} a {abs(tgt - c):.1f} pt",
                )
            )
            continue
        pos = (side, c, stop, tgt, close_hm)
        v2_stop0, v2_leg1 = stop, None
        pos_zone = sig[4]
        phase2 = False
        # D4 (regle 64) : affichage de ce qui est lisible a l'entree ; aucune decision n'en depend
        lo_, hi_ = sig[4]
        sides_ = [1 if x > hi_ else -1 for x in closes[:-1] if x > hi_ or x < lo_]
        nfr = sum(1 for a, b in zip(sides_, sides_[1:]) if a != b)
        vwap = pv / vv if vv else c
        o_in = win[0].Open if minute else o
        cote = "du bas" if o_in < lo_ else "du haut" if o_in > hi_ else "de l'interieur"
        dstop, dtgt = abs(c - stop), (abs(tgt - c) if tgt is not None else None)
        lisible = (
            f"stop {dstop:g} pts, cible {'-' if dtgt is None else f'{dtgt:g} pts'}"
            f"{'' if not dtgt else f', rapport {dtgt / dstop:.2f}'} ; borne franchie {nfr} fois avant ; "
            f"VWAP {vwap:.1f} (borne a {min(abs(vwap - lo_), abs(vwap - hi_)):.1f} pts) ; prix venu {cote} de la zone"
        )
        # regle 71 (affichage seulement) : entree dans une zone de stops de la veille ; structure des 3 dernieres heures
        in_sz = [f"{a:g}-{b:g}" for a, b in disp_sz if a - 0.001 <= c <= b + 0.001]
        if len(day_lows) >= 180:
            lows3 = [
                min(day_lows[-180 + 60 * k : len(day_lows) - 120 + 60 * k])
                for k in range(3)
            ]
            highs3 = [
                max(day_highs[-180 + 60 * k : len(day_highs) - 120 + 60 * k])
                for k in range(3)
            ]
            st_ = (
                "creux descendants"
                if lows3[0] > lows3[1] > lows3[2]
                else (
                    "creux montants"
                    if lows3[0] < lows3[1] < lows3[2]
                    else "creux mixtes"
                )
            )
            st_ += (
                ", sommets descendants"
                if highs3[0] > highs3[1] > highs3[2]
                else (
                    ", sommets montants"
                    if highs3[0] < highs3[1] < highs3[2]
                    else ", sommets mixtes"
                )
            )
        else:
            st_ = "moins de 3h de seance"
        lisible += f" ; zone de stops de la veille : {', '.join(in_sz) if in_sz else 'non'} ; structure 3h (par heure) : {st_}"
        lisible += f" ; regime 30 min : {regime_30(closes)}"  # regle 96 : lecture seule, aucune decision
        if verbose:
            print(
                f"  {tag}{close_hm}  ACHAT {side.upper()} a {c:g}, stop {stop:g}, cible "
                f"{'aucune (sortie 22h)' if tgt is None else f'{tgt:g} ({src})'} -- {why}"
            )
            print(f"  {' ' * len(tag)}       lisible a l'entree : {lisible}")
        events.append(
            dict(
                t=close_hm,
                kind="entree",
                side=side,
                px=c,
                stop=stop,
                tgt=tgt,
                why=why,
                lisible=lisible,
            )
        )
    if pos:
        side, entry, stop, tgt, t_in = pos
        px = d.Close.iloc[-1]
        pts = (px - entry) if side == "call" else (entry - px)
        lab_f, hm_out = session_exit(d)
        terminal_reason = lab_f
        if cand == "v2" or umode == "v2":
            if phase2:
                pts = 0.5 * v2_leg1 + 0.5 * pts
                if lab_f != "ouvert":
                    lab_f = f"1re zone + {lab_f}"
            stop = v2_stop0
        trades.append(
            dict(
                entree=t_in,
                sortie=hm_out,
                sens=side,
                prix_entree=entry,
                stop=stop,
                cible=tgt,
                prix_sortie=px,
                raison=lab_f,
                brut=pts,
            )
        )
        if cand == "union":
            trades[-1]["mode"] = umode
        if verbose:
            print(
                f"  {tag}{hm_out}  {'EN COURS' if terminal_reason == 'ouvert' else 'VENTE'} {side.upper()} a {px:g} ({'ouvert' if terminal_reason == 'ouvert' else 'fin de seance'}) : {pts:+.2f} brut, {pts - COST:+.2f} net"
            )
        events.append(
            dict(
                t=f"{d.index[-1]:%H:%M}",
                kind="valorisation" if terminal_reason == "ouvert" else "sortie",
                side=side,
                px=px,
                why=terminal_reason,
                net=round(pts - COST, 2),
            )
        )
    return trades, events


def simulate_limite(d, zday, zmulti, sdir, annonces, verbose):
    """Regle 77 (limitestops) : ordres limites au milieu des zones de stops de la veille (voir CAND9_START)."""
    tag = "[limitestops] "
    fused = fuse_zones(zday, [(a, b) for a, b, _ in sdir])
    orders = []
    for lo, hi, dir_ in sdir:
        side = "call" if dir_ == "bas" else "put"
        mid = (lo + hi) / 2
        stop = lo - LIM_STOP if side == "call" else hi + LIM_STOP
        tgt = target(side, mid, fused)
        if tgt is None:
            tgt = target(side, mid, zmulti)
        if tgt is None or abs(tgt - mid) <= MIN_TGT:
            if verbose:
                print(
                    f"  {tag}zone {lo:g}-{hi:g} ({dir_}) : pas d'ordre, cible {'aucune' if tgt is None else f'{tgt:g}'} trop proche"
                )
            continue
        orders.append(
            dict(
                zone=(lo, hi),
                side=side,
                px=mid,
                stop=stop,
                tgt=tgt,
                armed=False,
                used=False,
            )
        )
    if verbose:
        for o in orders:
            print(
                f"  {tag}ordre {'ACHAT CALL' if o['side'] == 'call' else 'ACHAT PUT'} limite {o['px']:g} (zone de stops "
                f"{o['zone'][0]:g}-{o['zone'][1]:g}), stop {o['stop']:g}, cible {o['tgt']:g}"
            )
    pos, trades = None, []
    for ts, r in d.iterrows():
        hm = f"{ts:%H:%M}"
        if pos is None:
            ok = "08:15" <= hm <= "21:30" and not ("17:15" <= hm <= "17:45")
            if ok and D3:
                cm = ts.hour * 60 + ts.minute
                if (
                    "15:30" <= hm <= "15:45"
                    or "17:30" <= hm <= "17:35"
                    or any(
                        abs(cm - (int(a[:2]) * 60 + int(a[3:]))) <= D3_MIN
                        for a in annonces
                    )
                ):
                    ok = False
            if ok:
                for o in orders:
                    if o["used"] or not o["armed"]:
                        continue
                    if (o["side"] == "call" and r.Open < o["zone"][0]) or (
                        o["side"] == "put" and r.Open > o["zone"][1]
                    ):
                        # la zone a ete traversee pendant que l'ordre ne travaillait pas (avant 8h15, exclusion, fixing) :
                        # ordre annule pour la seance
                        o["used"] = True
                        if verbose:
                            print(
                                f"  {tag}{hm}  ordre {o['px']:g} annule : ouverture {r.Open:g} deja au-dela de la zone"
                            )
                        continue
                    if o["side"] == "call" and r.Low <= o["px"]:
                        entry = min(r.Open, o["px"])
                    elif o["side"] == "put" and r.High >= o["px"]:
                        entry = max(r.Open, o["px"])
                    else:
                        continue
                    o["used"] = True
                    pos = (o["side"], entry, o["stop"], o["tgt"], hm)
                    if verbose:
                        print(
                            f"  {tag}{hm}  ACHAT {o['side'].upper()} a {entry:g} (ordre limite, zone de stops "
                            f"{o['zone'][0]:g}-{o['zone'][1]:g}), stop {o['stop']:g}, cible {o['tgt']:g}"
                        )
                    break
        if pos:
            side, entry, stop, tgt, t_in = pos
            hit_s = r.Low <= stop if side == "call" else r.High >= stop
            hit_t = r.High >= tgt if side == "call" else r.Low <= tgt
            if hit_t and t_in == hm and not hit_s:
                # minute du remplissage : la cible ne compte que si la minute cloture deja au-dela (ordre inconnu)
                hit_t = r.Close >= tgt if side == "call" else r.Close <= tgt
            if hit_s or hit_t:
                px = stop if hit_s else tgt
                pts = (px - entry) if side == "call" else (entry - px)
                lab = "stop" if hit_s else "cible"
                trades.append(
                    dict(
                        entree=t_in,
                        sortie=hm,
                        sens=side,
                        prix_entree=entry,
                        stop=stop,
                        cible=tgt,
                        prix_sortie=px,
                        raison=lab,
                        brut=pts,
                    )
                )
                if verbose:
                    print(
                        f"  {tag}{hm}  VENTE {side.upper()} a {px:g} ({lab}) : {pts:+.2f} brut, {pts - COST:+.2f} net"
                    )
                pos = None
        for (
            o
        ) in orders:  # armement a la cloture de la minute, pour les minutes suivantes
            if not o["used"]:
                lo, hi = o["zone"]
                if o["side"] == "call":
                    o["armed"] = o["armed"] or r.Close > hi
                else:
                    o["armed"] = o["armed"] or r.Close < lo
    if pos:
        side, entry, stop, tgt, t_in = pos
        px = d.Close.iloc[-1]
        pts = (px - entry) if side == "call" else (entry - px)
        lab, hm_out = session_exit(d)
        trades.append(
            dict(
                entree=t_in,
                sortie=hm_out,
                sens=side,
                prix_entree=entry,
                stop=stop,
                cible=tgt,
                prix_sortie=px,
                raison=lab,
                brut=pts,
            )
        )
        if verbose:
            print(
                f"  {tag}{hm_out}  {'EN COURS' if lab == 'ouvert' else 'VENTE'} {side.upper()} a {px:g} ({'ouvert' if lab == 'ouvert' else 'fin de seance'}) : {pts:+.2f} brut, {pts - COST:+.2f} net"
            )
    return trades


def trade_ecart(day, d, m, zday, zmulti, verbose):
    """Regle 101 (test 29, ecartouv) : cassure d'une zone de la veille par l'ecart d'ouverture. Entree a la cloture de
    la minute 8h14 si le prix est encore au-dela du bord franchi de BREAK points ; stop MARGIN points de l'autre cote de
    la zone ; cible = 1re zone touchee (zones du jour, sinon plusieurs mois) ; stop prioritaire ; sortie au plus tard a
    22h00. Renvoie (trade ou None, texte)."""
    tag = "[ecartouv] "
    avant = m[m.index < pd.Timestamp(f"{day} 08:00", tz=TZ)]
    if avant.empty or d.empty or d.index[0].strftime("%H:%M") != "08:00":
        return None, "pas de cloture precedente ou pas de barre de 8h00"
    pc, op = avant.Close.iloc[-1], d.Open.iloc[0]
    hausse = [(lo, hi) for lo, hi in zday if pc <= hi < op]
    baisse = [(lo, hi) for lo, hi in zday if op < lo <= pc]
    if not hausse and not baisse:
        return (
            None,
            f"aucune zone traversee par l'ecart (cloture precedente {pc:g}, ouverture {op:g})",
        )
    side, (lo, hi) = (
        ("call", max(hausse, key=lambda z: z[1]))
        if hausse
        else ("put", min(baisse, key=lambda z: z[0]))
    )
    b814 = d[d.index.strftime("%H:%M") == "08:14"]
    if b814.empty:
        return None, "barre de 8h14 absente"
    c = b814.Close.iloc[0]
    if (side == "call" and c < hi + BREAK) or (side == "put" and c > lo - BREAK):
        return (
            None,
            f"ecart {side} a travers {lo:g}-{hi:g}, mais cloture de 8h14 {c:g} pas au-dela du bord de {BREAK:g} points",
        )
    stop = lo - MARGIN if side == "call" else hi + MARGIN
    tgt = target(side, c, zday)
    if tgt is None:
        tgt = target(side, c, zmulti)
    if tgt is None or abs(tgt - c) <= MIN_TGT:
        return (
            None,
            f"ecart {side} a travers {lo:g}-{hi:g} : cible absente ou a {MIN_TGT:g} points ou moins",
        )
    if verbose:
        print(
            f"  {tag}08:15  ACHAT {side.upper()} a {c:g}, stop {stop:g}, cible {tgt:g} -- ecart d'ouverture a travers "
            f"{lo:g}-{hi:g} (cloture precedente {pc:g}, ouverture {op:g})"
        )
    for ts, r in d[d.index >= pd.Timestamp(f"{day} 08:15", tz=TZ)].iterrows():
        hit_s = r.Low <= stop if side == "call" else r.High >= stop
        hit_t = r.High >= tgt if side == "call" else r.Low <= tgt
        if hit_s or hit_t:
            px, lab = (stop, "stop") if hit_s else (tgt, "cible")
            hm = (ts + pd.Timedelta(minutes=1)).strftime("%H:%M")
            break
    else:
        px = d.Close.iloc[-1]
        lab, hm = session_exit(d)
    pts = (px - c) if side == "call" else (c - px)
    if verbose:
        print(
            f"  {tag}{hm}  {'EN COURS' if lab == 'ouvert' else 'VENTE'} {side.upper()} a {px:g} ({lab}) : {pts:+.2f} brut, {pts - COST:+.2f} net"
        )
    return (
        dict(
            entree="08:15",
            sortie=hm,
            sens=side,
            prix_entree=c,
            stop=stop,
            cible=tgt,
            prix_sortie=px,
            raison=lab,
            brut=pts,
        ),
        f"ecart {side} a travers {lo:g}-{hi:g}",
    )


def trades_structure(
    d, zday, zmulti, annonces, start="08:14", verbose=False, tag="[structure] "
):
    """Regle 104 (test 30) : zigzag causal de ZZ_SEUIL points (celui de la regle 79). Montage haussier : creux L1,
    sommet H, creux L2 > L1 (les trois derniers points confirmes) ; CALL a la 1re cloture > H a partir de la minute qui
    confirme L2 ; annule par un nouveau point confirme ou une cloture < L2. Symetrique pour un PUT. Stop MARGIN points
    au-dela de L2 (H2) ; cible = 1er niveau connu (zones de la veille, de plusieurs mois et points confirmes de la seance
    a ZZ_ZONE points) a plus de MIN_TGT points ; stop prioritaire ; sortie au plus tard a 22h00. Entrees de 8h15 a 21h30,
    hors R4 (17h15-17h45) et hors regle 35 ; R1 ne s'applique pas. Seules les entrees dont la cloture est apres `start`
    sont prises. Renvoie la liste des trades (une position a la fois)."""
    zz = {"mode": None, "hi": None, "lo": None}
    pts_, used, pos, trades, i_z = [], set(), None, [], -1
    end_hm = (
        f"{session_end(d.index[0].strftime('%Y-%m-%d')):%H:%M}" if len(d) else "22:00"
    )
    for ts, r in d.iterrows():
        i_z += 1
        if pos:
            side, entry, stop, tgt, t_in = pos
            hit_s = r.Low <= stop if side == "call" else r.High >= stop
            hit_t = r.High >= tgt if side == "call" else r.Low <= tgt
            if hit_s or hit_t:
                px, lab = (stop, "stop") if hit_s else (tgt, "cible")
                pts = (px - entry) if side == "call" else (entry - px)
                trades.append(
                    dict(
                        entree=t_in,
                        sortie=f"{ts:%H:%M}",
                        sens=side,
                        prix_entree=entry,
                        stop=stop,
                        cible=tgt,
                        prix_sortie=px,
                        raison=lab,
                        brut=pts,
                    )
                )
                if verbose:
                    print(
                        f"  {tag}{ts:%H:%M}  VENTE {side.upper()} a {px:g} ({lab}) : {pts:+.2f} brut, {pts - COST:+.2f} net"
                    )
                pos = None
                continue  # pas de nouvelle entree a la minute de sortie (comme la version presentee)
        # zigzag de la regle 79, a l'identique
        if zz["hi"] is None:
            zz["hi"], zz["lo"] = (r.High, i_z), (r.Low, i_z)
        if r.High > zz["hi"][0]:
            zz["hi"] = (r.High, i_z)
        if r.Low < zz["lo"][0]:
            zz["lo"] = (r.Low, i_z)
        if (
            zz["mode"] in (None, "up")
            and zz["hi"][0] - r.Low >= ZZ_SEUIL
            and zz["hi"][1] < i_z
        ):
            pts_.append(("S", zz["hi"][0], i_z))
            zz["mode"], zz["lo"] = "down", (r.Low, i_z)
        elif (
            zz["mode"] in (None, "down")
            and r.High - zz["lo"][0] >= ZZ_SEUIL
            and zz["lo"][1] < i_z
        ):
            pts_.append(("C", zz["lo"][0], i_z))
            zz["mode"], zz["hi"] = "up", (r.High, i_z)
        if len(pts_) < 3:
            continue
        (k1, v1, _), (k2, v2, _), (k3, v3, i3) = pts_[-3:]
        if (k1, k2, k3) == ("C", "S", "C") and v3 > v1:
            side, niveau, garde = "call", v2, v3
        elif (k1, k2, k3) == ("S", "C", "S") and v3 < v1:
            side, niveau, garde = "put", v2, v3
        else:
            continue
        if i3 in used:
            continue
        c = r.Close
        if (side == "call" and c < garde) or (side == "put" and c > garde):
            used.add(
                i3
            )  # montage annule : cloture au-dela du creux plus haut (sommet plus bas)
            continue
        if not ((side == "call" and c > niveau) or (side == "put" and c < niveau)):
            continue
        close_hm = (ts + pd.Timedelta(minutes=1)).strftime("%H:%M")
        if pos or close_hm <= start or close_hm >= end_hm:
            used.add(
                i3
            )  # cassure arrivee pendant une position (ou avant start) : montage consomme, sans entree
            if verbose and pos:
                print(
                    f"  {tag}{close_hm}  (cassure de {niveau:g}) {side} non pris : position deja ouverte"
                )
            continue
        excl = None
        cm3 = int(close_hm[:2]) * 60 + int(close_hm[3:])
        if not ("08:15" <= close_hm <= "21:30"):
            excl = "hors 8h15-21h30"
        elif "17:15" <= close_hm <= "17:45":
            excl = "R4 fixing 17h15-17h45"
        elif D3 and (
            "15:30" <= close_hm <= "15:45"
            or "17:30" <= close_hm <= "17:35"
            or any(
                abs(cm3 - (int(a[:2]) * 60 + int(a[3:]))) <= D3_MIN for a in annonces
            )
        ):
            excl = "regle 35"
        why = (
            f"cassure du sommet {niveau:g} apres le creux plus haut {garde:g} (creux precedent {v1:g})"
            if side == "call"
            else f"cassure du creux {niveau:g} apres le sommet plus bas {garde:g} (sommet precedent {v1:g})"
        )
        used.add(i3)
        if excl:
            if verbose:
                print(f"  {tag}{close_hm}  ({why}) {side} BLOQUE : {excl}")
            continue
        zs = sorted(
            set(zday) | set(zmulti) | {(v - ZZ_ZONE, v + ZZ_ZONE) for _, v, _ in pts_}
        )
        tgt = target(side, c, zs)
        if tgt is None or abs(tgt - c) <= MIN_TGT:
            if verbose:
                print(
                    f"  {tag}{close_hm}  ({why}) {side} IGNORE : cible {'absente' if tgt is None else f'{tgt:g} a {abs(tgt - c):g} point(s)'}"
                )
            continue
        stop = garde - MARGIN if side == "call" else garde + MARGIN
        pos = (side, c, stop, tgt, close_hm)
        if verbose:
            print(
                f"  {tag}{close_hm}  ACHAT {side.upper()} a {c:g}, stop {stop:g}, cible {tgt:g} -- {why}"
            )
    if pos:
        side, entry, stop, tgt, t_in = pos
        lab, hm_out = session_exit(d)
        px = d.Close.iloc[-1]
        pts = (px - entry) if side == "call" else (entry - px)
        trades.append(
            dict(
                entree=t_in,
                sortie=hm_out,
                sens=side,
                prix_entree=entry,
                stop=stop,
                cible=tgt,
                prix_sortie=px,
                raison=lab,
                brut=pts,
            )
        )
        if verbose:
            print(
                f"  {tag}{trades[-1]['sortie']}  {'EN COURS' if lab == 'ouvert' else 'VENTE'} {side.upper()} a {px:g} ({lab}) : "
                f"{pts:+.2f} brut, {pts - COST:+.2f} net"
            )
    return trades


def version_structure(day, d, zday, zmulti, pivots, annonces):
    """Regle 104 (test 30) : version complete = presentee (bornes, inchangee) + trades de structure, une position a la
    fois ; la presentee passe en premier a la meme minute. Renvoie la liste des trades, chacun marque par sa source.
    """
    out, t = [], "08:14"
    szones = stop_zones_for(day)
    while True:
        tb, _ = simulate(
            d,
            zday,
            zmulti,
            pivots,
            False,
            annonces,
            False,
            minute=True,
            r1=True,
            r4=True,
            cand="bornes",
            szones=szones,
            bloque=t,
        )
        tsx = trades_structure(d, zday, zmulti, annonces, start=t)
        b, s_ = (tb[0] if tb else None), (tsx[0] if tsx else None)
        if not b and not s_:
            break
        pick = (
            dict(b, source="bornes")
            if (b and (not s_ or b["entree"] <= s_["entree"]))
            else dict(s_, source="structure")
        )
        out.append(pick)
        last_minute = session_end(day) - pd.Timedelta(minutes=1)
        if pick["raison"] == "ouvert" or pick["sortie"] >= f"{last_minute:%H:%M}":
            break
        t = (
            pd.Timestamp(f"{day} {pick['sortie']}") + pd.Timedelta(minutes=1)
        ).strftime("%H:%M")
    return out


def main():
    args = sys.argv[1:]
    day = args[0] if args and not args[0].startswith("--") else "2026-11-27"
    annonces = (
        args[args.index("--annonces") + 1].split(",") if "--annonces" in args else []
    )
    zday, zmulti, pivots = zones_for(day)
    m = cache.load("FCE1!", "1m")
    m.index = m.index.tz_convert(TZ)
    full = session_minutes(day)
    d = m[(m.index >= full[0]) & (m.index < session_end(day))]
    if d.empty or not zday:
        sys.exit(
            f"Rien a rejouer le {day} : barres 1m ({len(d)}) ou niveaux du jour ({len(zday)}) absents."
        )
    if "--suivi" in args and session_exit(d)[0] == "ouvert":
        sys.exit("--suivi refuse : seance non terminee ou derniere minute absente.")
    print(
        f"Rejeu FCE1! {day}, {len(d)} minutes. Zones connues avant la seance : "
        + ", ".join(f"{lo:g}" if lo == hi else f"{lo:g}-{hi:g}" for lo, hi in zday)
        + " | pivots : "
        + (", ".join(f"{lo:g}-{hi:g}" for lo, hi in pivots) or "aucun")
        + " | cibles de secours (plusieurs mois) : "
        + ", ".join(f"{lo:g}-{hi:g}" for lo, hi in zmulti)
    )
    print(
        "Exclusions de la regle 35 : "
        + (
            "appliquees (D3, regle 64 : 15h30-15h45, 17h30-17h35, 15 min autour des annonces "
            + (",".join(annonces) if annonces else "NON FOURNIES")
            + " ; 9h00 permise et signalee)"
            if D3
            else "NON appliquees (--avant-d3)"
        )
    )
    miss = full.difference(d.index)
    if len(miss):
        runs, start = [], miss[0]
        for a, b in zip(miss, miss[1:]):
            if b - a != pd.Timedelta(minutes=1):
                runs.append((start, a))
                start = b
        runs.append((start, miss[-1]))
        print(
            f"Minutes manquantes (regle 71, controle des donnees) : {len(miss)} sur {len(full)} : "
            + ", ".join(
                f"{a:%H:%M}" if a == b else f"{a:%H:%M}-{b:%H:%M}" for a, b in runs[:12]
            )
            + (" ..." if len(runs) > 12 else "")
        )
    else:
        print(
            f"Minutes manquantes (regle 71, controle des donnees) : 0 sur {len(full)}"
        )
    print(
        "Detection des retournements : "
        + (
            "corrigee D1 (regle 61, le prix doit arriver du bon cote de la zone)"
            if D1
            else "ANCIENNE (--avant-d1, avant la regle 61)"
        )
    )
    print("METHODE DE BASE")
    tb, eb = simulate(d, zday, zmulti, pivots, False, annonces, True)
    v105 = day < STOP105_START
    if v105:
        print(
            f"VERSION FILTREE (test 16 ; F4 {'avec annonces ' + ','.join(annonces) if annonces else 'NON APPLIQUE : annonces non fournies'})"
        )
    tf, ef = simulate(d, zday, zmulti, pivots, True, annonces, v105)
    if v105:
        print(
            "VERSION MINUTE (test 16 : regles de base evaluees a chaque minute sur une bougie glissante de 15 minutes)"
        )
    tm, em = simulate(d, zday, zmulti, pivots, False, annonces, v105, minute=True)
    if v105:
        print(
            "VERSION MINUTE + R1 (test 16 : version minute sans retournement contre le mouvement de la derniere heure)"
        )
    tr1, er1 = simulate(
        d, zday, zmulti, pivots, False, annonces, v105, minute=True, r1=True
    )
    print(
        "VERSION MINUTE + R1 + R4 (test 16, resultat presente : minute + R1 sans entree pendant le fixing 17h15-17h45)"
    )
    tr4, er4 = simulate(
        d, zday, zmulti, pivots, False, annonces, True, minute=True, r1=True, r4=True
    )
    if v105:
        print(
            "VERSION MINUTE + R1 + R7c (test 16 : minute + R1 sans cassure au premier passage pres de l'extreme du jour)"
        )
    tr7, er7 = simulate(
        d, zday, zmulti, pivots, False, annonces, v105, minute=True, r1=True, r7="R7c"
    )
    if not v105:
        print(
            "Regle 105 (depuis le "
            + STOP105_START
            + ") : filtree, minute, minute + R1, minute + R1 + R7c, V2, union, "
            "zonestops + tendance, capitulation, I2, zscible, lentetv et les versions d'information en perte ne sont plus suivies"
        )
    for lab, t in tuple(
        x
        for x in (
            ("Base", tb),
            ("Filtree", tf),
            ("Minute", tm),
            ("Minute+R1", tr1),
            ("Minute+R1+R4", tr4),
            ("Minute+R1+R7c", tr7),
        )
        if v105 or x[0] in ("Base", "Minute+R1+R4")
    ):
        tot = sum(x["brut"] for x in t)
        print(
            f"{lab} : {len(t)} trades, {tot:+.2f} points bruts, {tot - COST * len(t):+.2f} nets (1 point par trade)"
        )
    tv2 = []
    if (day >= CAND10_START or "--pistes" in args) and not arretee105(day, "v2"):
        print(
            "VERSION V2 (regle 78, jugee a partir du "
            + CAND10_START
            + " : zones de stops balayees et reprises, stop au-dela de la poche, "
            "gain >= risque, moitie a la 1re zone)"
            + (
                ""
                if day >= CAND10_START
                else " -- seance de l'echantillon, non comptee"
            )
        )
        tv2, _ = simulate(
            d,
            zday,
            zmulti,
            pivots,
            False,
            annonces,
            True,
            minute=True,
            r1=True,
            r4=True,
            cand="v2",
            szones=stop_zones_for(day),
            sdir=stop_zones_for(day, with_dir=True),
        )
        for lab, t in (("Minute+R1+R4", tr4), ("V2", tv2)):
            tot = sum(x["brut"] for x in t)
            rr = sum(
                (x["brut"] - COST) / abs(x["prix_entree"] - x["stop"])
                for x in t
                if x["prix_entree"] != x["stop"]
            )
            print(
                f"{lab} : {len(t)} trades, {tot:+.2f} points bruts, {tot - COST * len(t):+.2f} nets, {rr:+.2f} R nets"
            )
    tun = []
    if (day >= CAND14_START or "--pistes" in args) and not arretee105(
        day, "minute_r1_r4_union"
    ):
        print(
            "VERSION UNION (regle 86, test 21, jugee a partir du "
            + CAND14_START
            + " : V2 si le gain couvre le risque, sinon "
            "presentee hors des zones de stops ; zone de stops seulement balayee et reprise, en V2)"
            + ("" if day >= CAND14_START else " -- seance anterieure, information")
        )
        tun, _ = simulate(
            d,
            zday,
            zmulti,
            pivots,
            False,
            annonces,
            True,
            minute=True,
            r1=True,
            r4=True,
            cand="union",
            szones=stop_zones_for(day),
            sdir=stop_zones_for(day, with_dir=True),
        )
        tot = sum(x["brut"] for x in tun)
        rr = sum(
            (x["brut"] - COST) / abs(x["prix_entree"] - x["stop"])
            for x in tun
            if x["prix_entree"] != x["stop"]
        )
        print(
            f"Union : {len(tun)} trades ({sum(1 for x in tun if x.get('mode') == 'v2')} en V2), {tot:+.2f} points bruts, "
            f"{tot - COST * len(tun):+.2f} nets, {rr:+.2f} R nets"
        )
    tzt = []
    if (day >= CAND15_START or "--pistes" in args) and not arretee105(
        day, "minute_r1_r4_zstendance"
    ):
        tzt, _ = simulate(
            d,
            zday,
            zmulti,
            pivots,
            False,
            annonces,
            "--detail" in args,
            minute=True,
            r1=True,
            r4=True,
            cand="zstendance",
            szones=stop_zones_for(day),
        )
        tot = sum(x["brut"] for x in tzt)
        print(
            f"VERSION ZONESTOPS + TENDANCE (regle 89, test 23, jugee a partir du {CAND15_START} ; tendance journaliere "
            f"{'haussiere' if tendance_haussiere(day) else 'non haussiere : calls bloques'}{tendance_note(day)}) : {len(tzt)} trades, "
            f"{tot:+.2f} points bruts, {tot - COST * len(tzt):+.2f} nets"
        )
    tcap = []
    if (day >= CAND16_START or "--pistes" in args) and not arretee105(
        day, "minute_r1_r4_capitulation"
    ):
        tcap, _ = simulate(
            d,
            zday,
            zmulti,
            pivots,
            False,
            annonces,
            "--detail" in args,
            minute=True,
            r1=True,
            r4=True,
            cand="capitulation",
        )
        tot = sum(x["brut"] for x in tcap)
        print(
            f"VERSION CAPITULATION (regle 90, test 24, jugee a partir du {CAND16_START} : R1 leve apres une bougie 1 minute "
            f"de capitulation sur la zone) : {len(tcap)} trades, {tot:+.2f} points bruts, {tot - COST * len(tcap):+.2f} nets"
        )
    tm1, tat, tvw = [], [], []
    if day >= CAND17_START or "--pistes" in args:
        sz_m1, _ = zones_stops_m1(day, zday)
        tm1, _ = simulate(
            d,
            zday,
            zmulti,
            pivots,
            False,
            annonces,
            "--detail" in args,
            minute=True,
            r1=True,
            r4=True,
            cand="zonestops",
            szones=sz_m1,
            etiquette="zsm1",
        )
        tat, _ = simulate(
            d,
            zday,
            zmulti,
            pivots,
            False,
            annonces,
            "--detail" in args,
            minute=True,
            r1=True,
            r4=True,
            cand="zsatr",
            szones=stop_zones_for(day),
        )
        tvw, _ = simulate(
            d,
            zday,
            zmulti,
            pivots,
            False,
            annonces,
            "--detail" in args,
            minute=True,
            r1=True,
            r4=True,
            cand="zsvwap",
            szones=stop_zones_for(day),
        )
        for lab_, t_ in tuple(
            x
            for x in (
                ("M1 zones de stops calculees", tm1),
                ("I1 stop et cible ATR", tat),
                ("I2 ecart VWAP", tvw),
            )
            if not (x[0].startswith("I2") and arretee105(day, "minute_r1_r4_zsvwap"))
        ):
            tot = sum(x["brut"] for x in t_)
            print(
                f"VERSION {lab_} (regle 91, test 25, jugee a partir du {CAND17_START}) : {len(t_)} trades, "
                f"{tot:+.2f} points bruts, {tot - COST * len(t_):+.2f} nets"
            )
    tzc = []
    if (day >= CAND18_START or "--pistes" in args) and not arretee105(
        day, "minute_r1_r4_zscible"
    ):
        tzc, _ = simulate(
            d,
            zday,
            zmulti,
            pivots,
            False,
            annonces,
            "--detail" in args,
            minute=True,
            r1=True,
            r4=True,
            cand="zscible",
            szones=stop_zones_for(day),
        )
        tot = sum(x["brut"] for x in tzc)
        print(
            f"VERSION ZSCIBLE cible avant le premier obstacle (regle 92, test 26, jugee a partir du {CAND18_START}) : "
            f"{len(tzc)} trades, {tot:+.2f} points bruts, {tot - COST * len(tzc):+.2f} nets"
        )
    tse = []
    if day >= CAND19_START or "--pistes" in args:
        tse, _ = simulate(
            d,
            zday,
            zmulti,
            pivots,
            False,
            annonces,
            "--detail" in args,
            minute=True,
            r1=True,
            r4=False,
            cand="sansexcl",
        )
        tot = sum(x["brut"] for x in tse)
        print(
            f"VERSION SANSEXCL minute + R1 sans exclusions horaires ni R4 (regle 94, test 27, jugee a partir du "
            f"{CAND19_START}) : {len(tse)} trades, {tot:+.2f} points bruts, {tot - COST * len(tse):+.2f} nets"
        )
    tlt = []
    if (day >= CAND20_START or "--pistes" in args) and not arretee105(
        day, "minute_r1_r4_lentetv"
    ):
        tlt, _ = simulate(
            d,
            zday,
            zmulti,
            pivots,
            False,
            annonces,
            "--detail" in args,
            minute=True,
            r1=True,
            r4=True,
            cand="lentetv",
        )
        tot = sum(x["brut"] for x in tlt)
        print(
            f"VERSION LENTETV presentee + cassure lente dans le sens tendance et VWAP (regle 95, test 28, jugee a partir "
            f"du {CAND20_START}) : {len(tlt)} trades, {tot:+.2f} points bruts, {tot - COST * len(tlt):+.2f} nets"
        )
    if day >= PRESENTEE_BORNES:
        print(
            "RESULTAT PRESENTE A PARTIR DU "
            + PRESENTEE_BORNES
            + " (regle 101) : version bornes (regle 65), affichee dans les "
            "versions d'information sous le label minute_r1_r4_bornes ; minute + R1 + R4 reste suivie (test 16, rejetee a 100 trades)"
        )
    tec = []
    if day >= PRESENTEE_BORNES or "--pistes" in args:
        te, why_e = trade_ecart(day, d, m, zday, zmulti, "--detail" in args)
        tbo, _ = simulate(
            d,
            zday,
            zmulti,
            pivots,
            False,
            annonces,
            "--detail" in args,
            minute=True,
            r1=True,
            r4=True,
            cand="bornes",
            szones=stop_zones_for(day),
            bloque=te["sortie"] if te else None,
        )
        tec = ([te] if te else []) + tbo
        tot = sum(x["brut"] for x in tec)
        print(
            f"VERSION ECARTOUV presentee (bornes) + cassure d'une zone par l'ecart d'ouverture (regle 101, test 29, jugee a "
            f"partir du {CAND21_START}{'' if day >= CAND21_START else ' ; seance hors suivi, non enregistree'}) : {why_e} ; "
            f"{len(tec)} trades, {tot:+.2f} points bruts, {tot - COST * len(tec):+.2f} nets"
        )
    tst = []
    if day >= PRESENTEE_BORNES or "--pistes" in args:
        if "--detail" in args:
            trades_structure(d, zday, zmulti, annonces, verbose=True)
        tst = version_structure(day, d, zday, zmulti, pivots, annonces)
        tot = sum(x["brut"] for x in tst)
        ns = sum(1 for x in tst if x["source"] == "structure")
        print(
            f"VERSION STRUCTURE presentee (bornes) + cassure apres creux plus haut / sommet plus bas (regle 104, test 30, "
            f"jugee a partir du {CAND22_START}{'' if day >= CAND22_START else ' ; seance hors suivi, non enregistree'}) : "
            f"{len(tst)} trades dont {ns} de structure, {tot:+.2f} points bruts, {tot - COST * len(tst):+.2f} nets"
        )
        if "--detail" in args:
            for x in tst:
                print(
                    f"  [structure complete] {x['entree']}-{x['sortie']} {x['source']:9} {x['sens'].upper()} {x['prix_entree']:g} -> "
                    f"{x['prix_sortie']:g} ({x['raison']}) {x['brut'] - COST:+.2f} net"
                )
    tbz = []
    if day >= CAND23_START or "--pistes" in args or "--test31" in args:
        tbz, _ = simulate(
            d,
            zday,
            zmulti,
            pivots,
            False,
            annonces,
            "--detail" in args,
            cand="zonestops",
            szones=stop_zones_for(day),
            etiquette="base_zonestops",
        )
        tot = sum(x["brut"] for x in tbz)
        print(
            f"VERSION BASE + ZONESTOPS base 15 min sans entree en zone de stops de la veille (regle 106, test 31, jugee a "
            f"partir du {CAND23_START}{'' if day >= CAND23_START else ' ; seance hors suivi, information'}) : "
            f"{len(tbz)} trades, {tot:+.2f} points bruts, {tot - COST * len(tbz):+.2f} nets"
        )
    info = []
    for r4_, r7_ in (
        (True, "R7c"),
        (True, "R7b"),
        (True, "R7a"),
        (False, "R7a"),
        (False, "R7b"),
        (False, "R7"),
        (True, "R7"),
    ):
        if (
            day >= STOP71_START
            and f"minute_r1{'_r4' if r4_ else ''}_{r7_.lower()}" in STOPPED71
        ):
            continue
        t, _ = simulate(
            d,
            zday,
            zmulti,
            pivots,
            False,
            annonces,
            "--detail" in args,
            minute=True,
            r1=True,
            r4=r4_,
            r7=r7_,
        )
        info.append(
            (
                f"minute_r1{'_r4' if r4_ else ''}_{r7_.lower()}",
                f"Minute+R1{'+R4' if r4_ else ''}+{r7_}",
                t,
            )
        )
    if day >= CAND_START:
        szones = stop_zones_for(day)
        for cd_, lab_ in (
            ("aimant", "borne aimant, D1, regle 63"),
            ("lente", "cassure lente, D2, regle 63"),
            ("r1annonce", "R1 leve apres annonce, D3, regle 63"),
            ("bornes", "bornes du jour, A, regle 65"),
            (
                "zonestops",
                "pas d'entree en zone de stops, B, regle 65 ; JUGEE depuis le 09/12, regle 82",
            ),
            ("milieu", "pas d'entree au milieu du range, C, regle 65"),
        ):
            t, _ = simulate(
                d,
                zday,
                zmulti,
                pivots,
                False,
                annonces,
                "--detail" in args,
                minute=True,
                r1=True,
                r4=True,
                cand=cd_,
                szones=szones,
            )
            info.append((f"minute_r1_r4_{cd_}", f"Minute+R1+R4+{cd_} ({lab_})", t))
    pistes = []
    if day >= CAND2_START or "--pistes" in args:
        sdir = stop_zones_for(day, with_dir=True)
        szones = stop_zones_for(day)
        for cd_, lab_ in PISTES:
            t, _ = simulate(
                d,
                zday,
                zmulti,
                pivots,
                False,
                annonces,
                "--detail" in args,
                minute=True,
                r1=True,
                r4=True,
                cand=cd_,
                szones=szones,
                sdir=sdir,
            )
            pistes.append((f"minute_r1_r4_{cd_}", f"Minute+R1+R4+{cd_} ({lab_})", t))
        if day >= CAND2_START:
            info += pistes
    pistes67 = []
    if day >= CAND3_START or "--pistes" in args:
        sdir = stop_zones_for(day, with_dir=True)
        szones = stop_zones_for(day)
        fortes = strong_zones_for(day)
        for cd_, lab_ in PISTES67:
            if day >= STOP71_START and f"minute_r1_r4_{cd_}" in STOPPED71:
                continue
            t, _ = simulate(
                d,
                zday,
                zmulti,
                pivots,
                False,
                annonces,
                "--detail" in args,
                minute=True,
                r1=True,
                r4=True,
                cand=cd_,
                szones=szones,
                sdir=sdir,
                fortes=fortes,
            )
            pistes67.append((f"minute_r1_r4_{cd_}", f"Minute+R1+R4+{cd_} ({lab_})", t))
        if day >= CAND3_START:
            info += pistes67
    pistes72 = []
    if day >= CAND4_START or "--pistes" in args:
        sdir = stop_zones_for(day, with_dir=True)
        regl = settlement_before(day)
        for cd_, lab_ in PISTES72:
            t, _ = simulate(
                d,
                zday,
                zmulti,
                pivots,
                False,
                annonces,
                "--detail" in args,
                minute=True,
                r1=True,
                r4=True,
                cand=cd_,
                sdir=sdir,
                regl=regl,
            )
            pistes72.append((f"minute_r1_r4_{cd_}", f"Minute+R1+R4+{cd_} ({lab_})", t))
        if day >= CAND4_START:
            info += pistes72
    pistes73 = []
    if day >= CAND5_START or "--pistes" in args:
        sdir = stop_zones_for(day, with_dir=True)
        for cd_, lab_ in PISTES73:
            t, _ = simulate(
                d,
                zday,
                zmulti,
                pivots,
                False,
                annonces,
                "--detail" in args,
                minute=True,
                r1=True,
                r4=True,
                cand=cd_,
                sdir=sdir,
            )
            pistes73.append((f"minute_r1_r4_{cd_}", f"Minute+R1+R4+{cd_} ({lab_})", t))
        if day >= CAND5_START:
            info += pistes73
    pistes74 = []
    if day >= CAND6_START or "--pistes" in args:
        for cd_, lab_ in PISTES74:
            t, _ = simulate(
                d,
                zday,
                zmulti,
                pivots,
                False,
                annonces,
                "--detail" in args,
                minute=True,
                r1=True,
                r4=True,
                cand=cd_,
            )
            pistes74.append((f"minute_r1_r4_{cd_}", f"Minute+R1+R4+{cd_} ({lab_})", t))
        if day >= CAND6_START:
            info += pistes74
    pistes75 = []
    if day >= CAND7_START or "--pistes" in args:
        for cd_, lab_ in PISTES75:
            t, _ = simulate(
                d,
                zday,
                zmulti,
                pivots,
                False,
                annonces,
                "--detail" in args,
                minute=True,
                r1=True,
                r4=True,
                cand=cd_,
            )
            pistes75.append((f"minute_r1_r4_{cd_}", f"Minute+R1+R4+{cd_} ({lab_})", t))
        if day >= CAND7_START:
            info += pistes75
    pistes76 = []
    if day >= CAND8_START or "--pistes" in args:
        for cd_, lab_ in PISTES76:
            t, _ = simulate(
                d,
                zday,
                zmulti,
                pivots,
                False,
                annonces,
                "--detail" in args,
                minute=True,
                r1=True,
                r4=True,
                cand=cd_,
            )
            pistes76.append((f"minute_r1_r4_{cd_}", f"Minute+R1+R4+{cd_} ({lab_})", t))
        if day >= CAND8_START:
            info += pistes76
    pistes77 = []
    if day >= CAND9_START or "--pistes" in args:
        sdir = stop_zones_for(day, with_dir=True)
        for cd_, lab_ in PISTES77:
            t = simulate_limite(d, zday, zmulti, sdir, annonces, "--detail" in args)
            pistes77.append((cd_, f"Limitestops ({lab_})", t))
        if day >= CAND9_START:
            info += pistes77
    pistes79 = []
    if day >= CAND11_START or "--pistes" in args:
        for cd_, lab_ in PISTES79:
            t, _ = simulate(
                d,
                zday,
                zmulti,
                pivots,
                False,
                annonces,
                "--detail" in args,
                minute=True,
                r1=True,
                r4=True,
                cand=cd_,
            )
            pistes79.append((f"minute_r1_r4_{cd_}", f"Minute+R1+R4+{cd_} ({lab_})", t))
        if day >= CAND11_START:
            info += pistes79
    pistes80 = []
    if day >= CAND12_START or "--pistes" in args:
        for cd_, lab_ in PISTES80:
            t, _ = simulate(
                d,
                zday,
                zmulti,
                pivots,
                False,
                annonces,
                "--detail" in args,
                minute=True,
                r1=True,
                r4=True,
                cand=cd_,
            )
            pistes80.append((f"minute_r1_r4_{cd_}", f"Minute+R1+R4+{cd_} ({lab_})", t))
        if day >= CAND12_START:
            info += pistes80
    pistes81 = []
    if day >= CAND13_START or "--pistes" in args:
        for cd_, lab_ in PISTES81:
            t = simulate_arbre(m, day, annonces, "--detail" in args)
            pistes81.append((f"minute_r1_r4_{cd_}", f"Arbre ({lab_})", t))
        if day >= CAND13_START:
            info += pistes81
    print(
        "VERSIONS D'INFORMATION (regles 55, 63, 65, 66, 67, 72, 73, 74, 75, 76, 77, 79, 80 et 81, sans verdict)"
    )
    if day >= STOP71_START:
        print(
            "  (regle 71 : "
            + ", ".join(sorted(STOPPED71))
            + " ne sont plus suivies depuis le "
            + STOP71_START
            + ")"
        )
    for k_, lab, t in info:
        if arretee105(day, k_):
            continue
        tot = sum(x["brut"] for x in t)
        print(
            f"  {lab} : {len(t)} trades, {tot:+.2f} points bruts, {tot - COST * len(t):+.2f} nets (1 point par trade)"
        )
    if pistes81 and day < CAND13_START:
        print(
            f"PISTES DE LA REGLE 81 DANS L'ECHANTILLON (seance anterieure au {CAND13_START} : non comptees, non enregistrees)"
        )
        for _, lab, t in pistes81:
            tot = sum(x["brut"] for x in t)
            print(
                f"  {lab} : {len(t)} trades, {tot:+.2f} points bruts, {tot - COST * len(t):+.2f} nets (1 point par trade)"
            )
    if pistes80 and day < CAND12_START:
        print(
            f"PISTES DE LA REGLE 80 DANS L'ECHANTILLON (seance anterieure au {CAND12_START} : non comptees, non enregistrees)"
        )
        for _, lab, t in pistes80:
            tot = sum(x["brut"] for x in t)
            print(
                f"  {lab} : {len(t)} trades, {tot:+.2f} points bruts, {tot - COST * len(t):+.2f} nets (1 point par trade)"
            )
    if pistes79 and day < CAND11_START:
        print(
            f"PISTES DE LA REGLE 79 DANS L'ECHANTILLON (seance anterieure au {CAND11_START} : non comptees, non enregistrees)"
        )
        for _, lab, t in pistes79:
            tot = sum(x["brut"] for x in t)
            print(
                f"  {lab} : {len(t)} trades, {tot:+.2f} points bruts, {tot - COST * len(t):+.2f} nets (1 point par trade)"
            )
    if pistes77 and day < CAND9_START:
        print(
            f"PISTES DE LA REGLE 77 DANS L'ECHANTILLON (seance anterieure au {CAND9_START} : non comptees, non enregistrees)"
        )
        for _, lab, t in pistes77:
            tot = sum(x["brut"] for x in t)
            print(
                f"  {lab} : {len(t)} trades, {tot:+.2f} points bruts, {tot - COST * len(t):+.2f} nets (1 point par trade)"
            )
    if pistes76 and day < CAND8_START:
        print(
            f"PISTES DE LA REGLE 76 DANS L'ECHANTILLON (seance anterieure au {CAND8_START} : non comptees, non enregistrees)"
        )
        for _, lab, t in pistes76:
            tot = sum(x["brut"] for x in t)
            print(
                f"  {lab} : {len(t)} trades, {tot:+.2f} points bruts, {tot - COST * len(t):+.2f} nets (1 point par trade)"
            )
    if pistes75 and day < CAND7_START:
        print(
            f"PISTES DE LA REGLE 75 DANS L'ECHANTILLON (seance anterieure au {CAND7_START} : non comptees, non enregistrees)"
        )
        for _, lab, t in pistes75:
            tot = sum(x["brut"] for x in t)
            print(
                f"  {lab} : {len(t)} trades, {tot:+.2f} points bruts, {tot - COST * len(t):+.2f} nets (1 point par trade)"
            )
    if pistes74 and day < CAND6_START:
        print(
            f"PISTES DE LA REGLE 74 DANS L'ECHANTILLON (seance anterieure au {CAND6_START} : non comptees, non enregistrees)"
        )
        for _, lab, t in pistes74:
            tot = sum(x["brut"] for x in t)
            print(
                f"  {lab} : {len(t)} trades, {tot:+.2f} points bruts, {tot - COST * len(t):+.2f} nets (1 point par trade)"
            )
    if pistes73 and day < CAND5_START:
        print(
            f"PISTES DE LA REGLE 73 DANS L'ECHANTILLON (seance anterieure au {CAND5_START} : non comptees, non enregistrees)"
        )
        for _, lab, t in pistes73:
            tot = sum(x["brut"] for x in t)
            print(
                f"  {lab} : {len(t)} trades, {tot:+.2f} points bruts, {tot - COST * len(t):+.2f} nets (1 point par trade)"
            )
    if pistes72 and day < CAND4_START:
        print(
            f"PISTES DE LA REGLE 72 DANS L'ECHANTILLON (seance anterieure au {CAND4_START} : non comptees, non enregistrees)"
        )
        for _, lab, t in pistes72:
            tot = sum(x["brut"] for x in t)
            print(
                f"  {lab} : {len(t)} trades, {tot:+.2f} points bruts, {tot - COST * len(t):+.2f} nets (1 point par trade)"
            )
    if pistes67 and day < CAND3_START:
        print(
            f"PISTES DE LA REGLE 67 DANS L'ECHANTILLON (seance anterieure au {CAND3_START} : non comptees, non enregistrees)"
        )
        for _, lab, t in pistes67:
            tot = sum(x["brut"] for x in t)
            print(
                f"  {lab} : {len(t)} trades, {tot:+.2f} points bruts, {tot - COST * len(t):+.2f} nets (1 point par trade)"
            )
    if pistes and day < CAND2_START:
        print(
            f"PISTES DE LA REGLE 66 DANS L'ECHANTILLON (seance anterieure au {CAND2_START} : non comptees, non enregistrees)"
        )
        for _, lab, t in pistes:
            tot = sum(x["brut"] for x in t)
            print(
                f"  {lab} : {len(t)} trades, {tot:+.2f} points bruts, {tot - COST * len(t):+.2f} nets (1 point par trade)"
            )
    if "--json" in args:
        import json

        out = args[args.index("--json") + 1]
        bars = [
            [f"{t:%H:%M}", r.Open, r.High, r.Low, r.Close, int(r.Volume)]
            for t, r in d.iterrows()
        ]
        json.dump(
            dict(
                day=day,
                zones=zday,
                multi=zmulti,
                bars=bars,
                events=eb,
                events_filtre=ef,
                events_minute=em,
                events_minute_r1=er1,
                events_minute_r1_r4=er4,
                events_minute_r1_r7c=er7,
            ),
            open(out, "w"),
        )
        print("JSON ecrit :", out)
    if "--suivi" in args:
        if not D3:
            sys.exit(
                "--suivi refuse avec --avant-d3 : le suivi applique la regle 35 (regle 64)."
            )
        if not D1:
            sys.exit(
                "--suivi refuse avec --avant-d1 : le suivi utilise la detection corrigee (regle 61)."
            )
        if day < FIRST_FORWARD:
            sys.exit(f"--suivi refuse : le suivi en avant commence le {FIRST_FORWARD}.")
        done = set()
        if SUIVI.exists():
            with SUIVI.open(encoding="utf-8") as f:
                done = {row["date"] for row in csv.DictReader(f)}
        if day in done:
            sys.exit(f"--suivi : la seance du {day} est deja dans {SUIVI.name}.")
        if len(miss) > 15:
            print(
                f"ATTENTION --suivi : {len(miss)} minutes manquent dans la seance du {day} (donnees incompletes ?)."
            )
        new = not SUIVI.exists()
        with open(SUIVI, "a", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            if new:
                w.writerow(
                    [
                        "date",
                        "version",
                        "entree",
                        "sortie",
                        "sens",
                        "prix_entree",
                        "stop",
                        "cible",
                        "prix_sortie",
                        "raison",
                        "brut",
                        "net_1pt",
                        "f4_applique",
                    ]
                )
            for lab, t in (
                (
                    ("base", tb),
                    ("filtree", tf),
                    ("minute", tm),
                    ("minute_r1", tr1),
                    ("minute_r1_r4", tr4),
                    ("minute_r1_r7c", tr7),
                )
                + ((("v2", tv2),) if day >= CAND10_START else ())
                + ((("minute_r1_r4_union", tun),) if day >= CAND14_START else ())
                + ((("minute_r1_r4_zstendance", tzt),) if day >= CAND15_START else ())
                + (
                    (("minute_r1_r4_capitulation", tcap),)
                    if day >= CAND16_START
                    else ()
                )
                + (
                    (
                        ("minute_r1_r4_zsm1", tm1),
                        ("minute_r1_r4_zsatr", tat),
                        ("minute_r1_r4_zsvwap", tvw),
                    )
                    if day >= CAND17_START
                    else ()
                )
                + ((("minute_r1_r4_zscible", tzc),) if day >= CAND18_START else ())
                + ((("minute_r1_sansexcl", tse),) if day >= CAND19_START else ())
                + ((("minute_r1_r4_lentetv", tlt),) if day >= CAND20_START else ())
                + ((("minute_r1_r4_ecartouv", tec),) if day >= CAND21_START else ())
                + (
                    (
                        (
                            "minute_r1_r4_structure",
                            [
                                {k: v for k, v in x.items() if k != "source"}
                                for x in tst
                            ],
                        ),
                    )
                    if day >= CAND22_START
                    else ()
                )
                + ((("base_zonestops", tbz),) if day >= CAND23_START else ())
                + tuple((k, t) for k, _, t in info)
            ):
                if arretee105(day, lab):
                    continue
                for x in t:
                    w.writerow(
                        [
                            day,
                            lab,
                            x["entree"],
                            x["sortie"],
                            x["sens"],
                            x["prix_entree"],
                            x["stop"],
                            x["cible"],
                            x["prix_sortie"],
                            x["raison"],
                            round(x["brut"], 2),
                            round(x["brut"] - COST, 2),
                            "oui" if annonces else "non",
                        ]
                    )
        print(f"Suivi : seance du {day} ajoutee a {SUIVI.name}.")


if __name__ == "__main__":
    main()
