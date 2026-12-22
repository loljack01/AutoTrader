# Test 16 figé le 29/11/2026 : filtres F1 à F4 sur le rejeu du FCE1, suivi EN AVANT

Décision de l'utilisateur du dimanche 29/11/2026 : « B » : les remarques tirées des trades perdants du
27/11 ne sont PAS testées sur le passé (elles en viennent) mais appliquées en avant, à partir de la séance
du lundi 30/11, dans chaque rejeu, à côté de la méthode de base. C'est le test de décembre (règle 29) ;
l'utilisateur confirme formellement le dimanche 6/12 (sinon le suivi s'arrête et rien n'est jugé).

## La règle (script `scripts/rejeu_fce1.py`, figé avant toute donnée en avant)

Méthode de base : celle du rejeu causal (règles 37, 41, 42 ; niveaux enregistrés la veille, entrée à la
clôture 15m, stop 2 points derrière, sortie à la première zone, 22h00 au plus tard, 1 point de frais).

Version filtrée = base + :
| Filtre | Règle |
|---|---|
| F1 | un retournement exige une clôture à au moins 2 points au-delà du bord de la zone (les cassures, déjà à 3 points, ne changent pas) |
| F2 | **supprimé avant le départ du suivi** (voir l'amendement ci-dessous) |
| F3 | **supprimé avant le départ du suivi** (amendement 3) |
| F4 | pas d'entrée dans les 15 minutes avant une annonce de forte importance (heures du calendrier du plan de 8h38, passées par `--annonces`) ; si les heures manquent, F4 n'est pas appliqué et la ligne le note |

La version filtrée a sa propre position, indépendante de la base. Les trades des deux versions sont
ajoutés chaque séance à `data/suivi_test16_filtres.csv` (`--suivi`, une fois par date, à partir du 30/11).

## Critère (fixé avant toute donnée en avant)

- Contrôle à 30 trades clos de la version filtrée : si son total net est ≤ 0 OU inférieur au total net de
  la base sur les mêmes séances : **rejetée** (arrêt du suivi). Sinon : **prometteuse**, le suivi continue.
- Verdict à 100 trades clos de la version filtrée : total net > 0, meilleur que la base sur les mêmes
  séances, et t ≥ 2 sur les trades filtrés : **retenue** pour la lecture des séances (pas d'argent réel
  sans décision écrite de l'utilisateur) ; sinon **rejetée**.
- Aucun réglage des filtres pendant le suivi (tout changement serait un nouveau test).

Contrôle de fonctionnement sur le 27/11 (séance d'origine des filtres, donc sans valeur de preuve) : base
13 trades +34,25 nets ; filtrée 7 trades +36,00 nets. Même sur le jour dont ils viennent, les filtres
n'améliorent presque rien (ils retirent aussi des gagnants) : la probabilité de succès est faible.

## Amendement avant le départ du suivi (dimanche 29/11/2026, avant toute donnée en avant)

Décision de l'utilisateur « Corrige le f2 » puis « 1 » : F2 (zone pivot) est supprimé ; la version filtrée
garde F1, F3 et F4. Raison : sur le 27/11, F2 retirait 3 des 4 gagnants bloqués (8h15, 10h15, 14h00). Cet
ajustement est fait sur la journée d'origine ; le verdict reste jugé uniquement sur les séances à partir du
30/11. Contrôle de fonctionnement sur le 27/11 (sans valeur de preuve) : base 13 trades +34,25 nets ;
version filtrée F1-F3-F4 : 9 trades +52,00 nets. Plus aucun changement de filtre jusqu'au verdict.

## Amendement 2 avant le départ du suivi (dimanche 29/11/2026) : version « minute »

Décision de l'utilisateur « On est en minutes par minutes. Corrige » : le rejeu suit le marché minute par
minute mais ne décidait qu'à la clôture des bougies de 15 minutes (règle 37), d'où par exemple l'entrée du
25/11 à 16h00, 32 points au-dessus de la zone cassée. Une troisième version est ajoutée au suivi en avant :

| Version minute | Règle |
|---|---|
| Décision | à la clôture de CHAQUE minute, de 8h15 à 21h30 |
| Bougie de référence | glissante : les 15 dernières minutes (plus haut, plus bas) et la clôture de la minute |
| Signal | mêmes règles que la base (rejet, rebond, cassure de 3 points), mais la clôture de la minute doit franchir le niveau (la minute précédente était de l'autre côté) |
| Stop, cible, frais | comme la base ; pas de nouvelle entrée dans la minute d'une sortie |

Critère, même modèle : contrôle à 30 trades clos de la version minute (rejetée si son total net est ≤ 0 ou
inférieur à la base sur les mêmes séances), verdict à 100 trades (total > 0, meilleur que la base, t ≥ 2).
Les versions 15 minutes ne changent pas (base du 27/11 toujours 13 trades, +34,25 nets). Aucun résultat de
la version minute n'est calculé ni montré sur les séances passées : elle est jugée uniquement en avant.

## Amendement 3 avant le départ du suivi (dimanche 29/11/2026) : R1 ajoutée, F3 retiré (règle 45)

Décision de l'utilisateur « option 1 avec R1, retirer F3 », après la relecture descriptive des 100 trades
de la semaine (`docs/rejeu_fce1_semaine_2026-11-23.md`) :
- **Version minute + R1** (quatrième version) : la version minute, sans aucun retournement (rejet ou
  rebond) contre le mouvement des 60 dernières minutes (clôture de la minute comparée à celle d'il y a 60
  minutes ; avant 9h00, à la première clôture de la séance) ; les cassures ne sont pas concernées.
- **F3 retiré** de la version filtrée (les trades « contre une compression » étaient plutôt gagnants) ; la
  version filtrée garde F1 et F4.

Critère de la version minute + R1, même modèle : contrôle à 30 trades clos (rejetée si son total net est ≤ 0
ou inférieur à la base sur les mêmes séances), verdict à 100 trades (total > 0, meilleur que la base, t ≥ 2).
Les quatre versions (base, filtrée F1-F4, minute, minute + R1) sont ajoutées chaque séance au suivi. Aucun
résultat de la version minute + R1 n'est calculé sur les séances passées. Plus aucun changement jusqu'au
verdict.

## Amendement 4 avant le départ du suivi (dimanche 29/11/2026) : version minute + R1 + R4 (règle 49)

Décision de l'utilisateur « On retient donc R1 + R4 pour la suite », puis « 1a, 2a », après les rejeux
d'information des règles 47 et 48 (semaine du 23 au 27/11 : R1 47 trades +154,25 ; R1 + R4 45 trades
+182,25 ; aucune autre règle n'ajoutait quelque chose). Elle remplace, pour ce seul ajout, le « plus aucun
changement » de l'amendement 3.
- **Version minute + R1 + R4** (cinquième version, en plus des quatre autres) : la version minute + R1, sans
  aucune entrée (retournement ou cassure) à la clôture d'une minute comprise entre 17h15 et 17h45 inclus
  (fixing) ; les sorties ne changent pas.
- C'est le **résultat présenté** dans les analyses de séance ; les quatre autres versions servent de
  comparaison.

Critère, même modèle : contrôle à 30 trades clos (rejetée si son total net est ≤ 0 ou inférieur à la base
sur les mêmes séances), verdict à 100 trades (total > 0, meilleur que la base, t ≥ 2). Pour information,
écart avec la version minute + R1 sur les mêmes séances (apport propre de R4, tiré d'une seule séance, le
25/11). Les cinq versions sont ajoutées chaque séance au suivi. Contrôle de l'outil : la semaine du 23 au
27/11 redonne 45 trades, +182,25 nets (résultat flatteur, séances d'origine). Plus aucun changement
jusqu'au verdict.

## Amendement 5 avant le départ du suivi (dimanche 29/11/2026) : version minute + R1 + R7c (règle 54)

Décision de l'utilisateur « Ajoute R1 + R7c au suivi du test 16 », après les rejeux d'information des règles
52 et 53 (R1 + R7c : meilleure version à risque constant sur les 7 séances rejouables, +29,2 R ; mais réglée
sur ces séances, et son avance sur les séances nouvelles tient à la matinée du 18/11). Elle remplace, pour ce
seul ajout, le « plus aucun changement » des amendements 3 et 4.
- **Version minute + R1 + R7c** (sixième version) : la version minute + R1, sans cassure qui soit À LA FOIS
  un premier passage (la borne cassée, haut de zone pour un call, bas pour un put, a été franchie 2 fois ou
  moins par les clôtures 1 minute de la séance avant cette minute) ET faite près de l'extrême du jour
  (clôture de la minute à 2 points ou moins du plus haut du jour pour un call, du plus bas pour un put, ou
  au-delà) ; retournements non concernés ; sans R4.
- Comparaison seulement : le résultat présenté reste minute + R1 + R4.

Critère, même modèle : contrôle à 30 trades clos (rejetée si son total net est ≤ 0 ou inférieur à la base
sur les mêmes séances), verdict à 100 trades (total > 0, meilleur que la base, t ≥ 2). Pour information,
écart avec minute + R1 et avec minute + R1 + R4 sur les mêmes séances. Les six versions sont ajoutées chaque
séance au suivi. Contrôle de l'outil : les 7 séances rejouables redonnent 65 trades, +279,75 nets (flatteur).
Plus aucun changement jusqu'au verdict.

## Amendement 6 avant le départ du suivi (dimanche 29/11/2026) : sept versions d'information (règle 55)

Décision de l'utilisateur « Et si on enregistre les 10 pour comparaisons », puis « a » : les sept autres
versions classées le 29/11 sont enregistrées chaque séance, **sans verdict**, pour comparaison :

| Version d'information | Rejeu des 7 séances (flatteur) |
|---|---|
| minute + R1 + R4 + R7c | 66 trades, +275,75 (+27,9 R) |
| minute + R1 + R4 + R7b | 67 trades, +267,25 (+26,9 R) |
| minute + R1 + R7a | 63 trades, +289,75 (+26 R) |
| minute + R1 + R7b | 68 trades, +258,25 (+26 R) |
| minute + R1 + R4 + R7a | 64 trades, +285,75 (+25,2 R) |
| minute + R1 + R7 | 61 trades, +252,25 (+19,7 R) |
| minute + R1 + R4 + R7 | 61 trades, +267,25 (+19,6 R) |

Le verdict reste réservé aux six versions jugées ; le résultat présenté reste minute + R1 + R4. Une version
d'information ne devient jugée que par décision écrite un dimanche, avec sa propre période en avant comptée
à partir de cette décision (on ne la juge pas sur les séances déjà vues). Plus aucun changement jusqu'au
verdict.

Aucun argent réel ; aucune stratégie figée modifiée.

## Amendement 7 (01/12/2026, règle 61) : correction D1 et nouveau départ du suivi

Décision de l'utilisateur du 01/12/2026 (« Correction à ») : l'outil de rejeu exige désormais qu'un retournement
arrive du bon côté de la zone (bougie de décision ouverte au plus au haut de la zone pour un put, au moins au bas
pour un call), comme le dit le texte de la règle. La correction s'applique à toutes les versions. **Le suivi en avant
repart le 01/12/2026** : `data/suivi_test16_filtres.csv` ne contient que des séances à partir du 01/12 ; la séance du
30/11 (ancienne détection) est archivée dans `data/suivi_test16_filtres_avant_d1.csv` et ne compte pas. Contrôle à
30 trades et verdict à 100 trades comptés depuis le 01/12, critères inchangés. `--avant-d1` reproduit l'ancienne
détection ; `--suivi` la refuse.

## Amendement 8 (01/12/2026, règle 63) : trois versions d'information de plus dès le 02/12

Sur décision de l'utilisateur (limite levée), trois versions d'information sans verdict sont ajoutées à minute + R1 +
R4 à partir de la séance du 02/12/2026 : `minute_r1_r4_aimant` (plus d'entrée après 4 franchissements d'une borne),
`minute_r1_r4_lente` (cassure en au plus 5 minutes) et `minute_r1_r4_r1annonce` (R1 levé dans les 60 minutes après une
annonce de forte importance). Les six versions jugées et leurs critères ne changent pas.

## Amendement 9 (01/12/2026, règle 64) : exclusions de la règle 35 appliquées par le rejeu

Sur décision de l'utilisateur, toutes les versions excluent les entrées à 15h30-15h45, 17h30-17h35 et 15 minutes avant
et après chaque annonce de forte importance (`--annonces`), la minute de 9h00 restant permise. Appliqué dès le départ
du suivi (01/12/2026), avant l'enregistrement de toute séance : le suivi n'est pas relancé. `--avant-d3` reproduit
l'ancien outil ; `--suivi` le refuse. Pour la version filtrée, F4 (15 minutes avant une annonce) est désormais inclus
dans cette exclusion plus large.

## Amendement 10 (02/12/2026, règle 65) : trois versions d'information de plus dès le 02/12

Sur décision de l'utilisateur (limite levée), `minute_r1_r4_bornes` (bornes du jour), `minute_r1_r4_zonestops` (pas
d'entrée en zone de stops écrite la veille) et `minute_r1_r4_milieu` (pas d'entrée au milieu du range du jour) sont
ajoutées aux versions d'information à partir du 02/12/2026. Les six versions jugées et leurs critères ne changent pas.

## Amendement 11 (02/12/2026, règle 66) : sept versions d'information de plus dès le 03/12

Sur décision de l'utilisateur (limite levée), `minute_r1_r4_stopzone`, `minute_r1_r4_cassestops`,
`minute_r1_r4_volsec`, `minute_r1_r4_interieur`, `minute_r1_r4_attente`, `minute_r1_r4_plusieursmois` et
`minute_r1_r4_r1lente` (pistes de l'analyste du 02/12) sont ajoutées aux versions d'information à partir du 03/12/2026.
La séance du 02/12, d'où viennent les pistes, n'est pas comptée (`--pistes` l'affiche à part). Les six versions jugées et
leurs critères ne changent pas.

## Amendement 12 (03/12/2026, règle 67) : huit versions d'information de plus dès le 04/12

Sur décision de l'utilisateur (limite levée), `minute_r1_r4_rapport1`, `origine`, `plafond`, `f1minute`, `pause`,
`r1premier`, `rebondmeche` et `remed` (remédiations de la revue des pertes du 03/12) sont ajoutées aux versions
d'information à partir du 04/12/2026. Le 03/12 n'est pas compté. Les six versions jugées et leurs critères ne changent pas.

**Confirmation formelle du 06/12/2026 (règle 69)** : l'utilisateur confirme le test 16 comme test de décembre. La version
minute a passé son contrôle à 30 trades (prometteuse : +114 contre +83,5 pour la base sur les mêmes séances) ; les autres
versions jugées n'y sont pas encore. Rien ne change jusqu'aux verdicts.

**Règle 71 (06/12/2026)** : arrêt, à partir du 07/12, des versions d'information minute + R1 + R7, R7a, R7b, minute + R1 +
R4 + R7, R7a, pause, rapport1, r1premier et f1minute ; règle de promotion d'une version d'information en version jugée à
son 30e trade (plus de 30 points de mieux que minute + R1 + R4 sur les mêmes séances et au moins 8 gagnants sur 10 gardés) ;
affichage enrichi du rejeu (zone de stops de la veille, structure 3h, minutes manquantes), sans effet sur les entrées.

**Règle 72 (07/12/2026, limite levée)** : versions d'information `minute_r1_r4_balayee` (pas d'entrée dans une zone de stops
de la veille déjà balayée) et `minute_r1_r4_reglement` (pas d'entrée si le stop est à moins de 2 points du règlement de la
veille), comptées dès le 07/12. Les six versions jugées et leurs critères ne changent pas.

**Règle 73 (07/12/2026 au soir, limite levée)** : versions d'information `minute_r1_r4_extreme`, `minute_r1_r4_balayage`,
`minute_r1_r4_sortie2` et `minute_r1_r4_deuxieme`, comptées à partir du 08/12 (le 07/12, séance d'origine, est montré à
part avec `--pistes`). Les six versions jugées et leurs critères ne changent pas.

**Règle 74 (08/12/2026 au soir, limite levée)** : version d'information `minute_r1_r4_creux15` (pas de call après un creux
15m cassé en clôture dans les 3 dernières heures et non repris, symétrique pour les puts), comptée à partir du 09/12 (les
séances du 01 au 08/12 sont montrées à part avec `--pistes`). Les six versions jugées et leurs critères ne changent pas.

**Règle 75 (09/12/2026, limite levée)** : version d'information `minute_r1_r4_principeA` (cible du jour obligatoire, pas
d'entrée à 1 point de l'extrême du jour, pas d'entrée contre la séance : VWAP et creux/sommet 15m cassé non repris), comptée
à partir du 10/12 (les séances du 01 au 09/12 sont montrées à part avec `--pistes`). Les six versions jugées et leurs
critères ne changent pas.

**Règle 76 (09/12/2026 au soir, limite levée)** : version d'information `minute_r1_r4_suiveuse` (au 1er bord, stop au prix
d'entrée et plus de cible, puis stop suiveur sous le plus bas de la dernière bougie 15m − 2 points), comptée à partir du 10/12
(les séances du 01 au 09/12 sont montrées à part avec `--pistes`). Les six versions jugées et leurs critères ne changent pas.

**Règle 77 (10/12/2026, limite levée)** : version d'information `limitestops`, indépendante des signaux (ordre limite au milieu
de chaque zone de stops de la veille, stop 3 points au-delà, sortie à la 1re zone touchée), comptée à partir du 11/12 (les
séances du 02 au 10/12 sont montrées à part avec `--pistes`). Les six versions jugées et leurs critères ne changent pas.

**Règle 78 (10/12/2026, limite levée)** : version jugée `v2` (zones de stops balayées et reprises, stop au-delà de toute la
poche, gain au moins égal au risque, taille à risque fixe, moitié à la 1re zone), suivie à partir du 11/12 à côté des six
versions jugées, jugée à son 30e trade en R contre minute + R1 + R4. Les six versions jugées et leurs critères ne changent
pas ; minute + R1 + R4 reste le résultat présenté.

**Règle 79 (11/12/2026, limite levée)** : version d'information `niveauxjour` (sommets et creux de la séance, confirmés
par un écart de 12 points, ajoutés aux niveaux d'entrée et aux cibles, zone de 2 points), comptée à partir du 14/12 (les
séances du 01 au 11/12 sont montrées à part avec `--pistes`). Les versions jugées et leurs critères ne changent pas.

**Règle 80 (12/12/2026, limite levée)** : version d'information `bougies` (niveauxjour avec confirmation par la figure de
la bougie glissante de 15 minutes : marteau, étoile, avalement, grande bougie), comptée à partir du 14/12 (les séances du 01
au 11/12 sont montrées à part avec `--pistes`). Les versions jugées et leurs critères ne changent pas.

**Règle 81 (12/12/2026, limite levée)** : version d'information `arbre` (cassure de triangle 15m confirmée par le volume,
le RSI et le MACD, objectif à la hauteur du triangle), indépendante des niveaux, comptée à partir du 14/12. Les versions
jugées et leurs critères ne changent pas.

## Contrôles à 30 trades atteints le 07/12/2026 (rejeu fait le 08/12 au matin, critères fixés le 29/11)

Méthode identique au contrôle de la version minute du 04/12 : total net des 30 premiers trades clos de la version, contre
le total net de la base sur la même période (trades de la base entrés au plus tard à l'heure d'entrée du 30e trade).

| Version | 30e trade | Total des 30 trades | Base même période | Contrôle |
|---|---|---|---|---|
| minute (rappel, 04/12) | 04/12 | +114 | +83,5 | prometteuse |
| filtrée F1-F4 | 07/12 10h30 | +59,5 | +37,5 | **prometteuse** |
| minute + R1 | 07/12 14h53 | +35 | +48 | **rejetée** (inférieure à la base) |
| minute + R1 + R4 (présentée) | 07/12 15h14 | +56,5 | +48 | **prometteuse** |
| minute + R1 + R7c | 07/12 16h12 | −44,5 | +54 | **rejetée** (total ≤ 0) |

Règle de promotion (règle 71), versions d'information arrivées à 30 trades : aucune promue (lente +22,5 contre la version
présentée, r1annonce +14, r1lente +22,5, plusieursmois −4,5, R7b et R7c avec R4 −75 ; seuil : plus de 30 points).
Le critère prévoit l'arrêt du suivi des versions rejetées ; le script les enregistre encore tant que l'utilisateur n'a
pas confirmé l'arrêt.

**Règle 82 (12/12/2026, application de la règle 71)** : la version `zonestops` (règle 65) a rempli les deux conditions de
promotion à son 30e trade (09/12 9h42 : +136,5 contre +68,5 pour minute + R1 + R4, 20 gagnants gardés sur 25). Elle devient
version jugée (contrôle à 30 trades passé ; verdict à 100 trades : total > 0, meilleur que la base, t ≥ 2). Le résultat
présenté reste minute + R1 + R4.

## Verdicts à 100 trades clos, constatés le 22/12/2026 (règle 99)

Lus en retard par l'audit du 22/12 (`scripts/verdicts_fce1.py`, partie « Jalons ») sur les trades enregistrés, critère
inchangé (total > 0, meilleur que la base sur la même période, t ≥ 2) :

| Version | 100e trade clos | Total des 100 trades | Base même période | t | Verdict |
|---|---|---|---|---|---|
| minute | 11/12 17h00 | +5,5 | +31,5 | 0,04 | **rejetée** |
| minute + R1 | 17/12 11h20 | −51 | +136 | −0,35 | **rejetée** (déjà rejetée au contrôle à 30) |
| minute + R1 + R4 (présentée) | 17/12 13h19 | −27,5 | +139 | −0,19 | **rejetée** |
| minute + R1 + R7c | 17/12 15h47 | −153 | +152,5 | −1,20 | **rejetée** (déjà rejetée au contrôle à 30) |
| filtrée F1-F4 | 99 trades clos au 22/12 | — | — | — | au prochain trade |
| zonestops (règle 82) | 77 trades clos au 22/12 | — | — | — | à 100 trades |

La version présentée reste minute + R1 + R4 jusqu'à une décision écrite de l'utilisateur.
