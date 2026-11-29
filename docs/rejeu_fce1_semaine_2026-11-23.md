# Rejeu « comme en direct » de la semaine du 23 au 27/11/2026 (FCE1)

Fait le 29/11/2026 à la demande de l'utilisateur (« Rejoue sur la semaine passée »), avec
`scripts/rejeu_fce1.py` : méthode de base de la règle 37 (niveaux connus avant la séance, entrée à la
clôture 15m, stop 2 points derrière, sortie à la première zone, 22h00 au plus tard, 1 point de frais). Lecture,
pas un test. La version filtrée du test 16 n'est PAS montrée : elle est jugée uniquement en avant, à partir du
30/11.

Corrections de l'outil faites avant ces résultats (contre la triche et les erreurs de lecture) :
- un niveau enregistré après 8h00 le jour de la séance (colonne fixe_le) est ignoré : le 24/11 et le 25/11,
  beaucoup de niveaux avaient été ajoutés pendant la séance ;
- une plage « A-B » de plus de 30 points n'est pas une zone (le 23/11, « retracement de la hausse
  7678,5-8408,5 » englobait tout).

| Séance | Niveaux connus avant 8h00 | Trades | Brut | Net (1 pt) |
|---|---|---|---|---|
| Lun. 23/11 | 15 (fixés le 20/11) | 11 | −4,5 | **−15,5** |
| Mar. 24/11 | aucun (tous ajoutés pendant la séance) | — | — | non rejouable |
| Mer. 25/11 | 2 seulement (8000-8004, 8026-8037) | 5 | +23 | **+18** |
| Jeu. 26/11 | 7 (fixés le 25/11) | 16 | −25 | **−41** |
| Ven. 27/11 | 11 (fixés le 26/11) | 13 | +47,25 | **+34,25** |
| **Semaine** | | **45** | **+40,75** | **−4,25** |

Constats :
- Sur quatre séances, la méthode est à l'équilibre avant frais par trade (+0,9 point) et légèrement négative
  après 1 point de frais : le 27/11 (+34,25) était la meilleure séance de la semaine, pas une séance type.
- Le 26/11 perd surtout par des allers-retours autour de 8116,5 et de 8129-8138 (8 stops sur 16 trades), dont
  un call à 17h45 gardé jusqu'au stop à 21h59 (−19) et un call de 10h30 (−22,5).
- Le 25/11 gagne sur un seul trade (call de 18h15 sur la cassure de 8026-8037, +72 jusqu'à 22h00) avec
  seulement deux zones connues : résultat fragile.
- Cohérent avec les tests 12 et 13 (famille « réaction aux niveaux » rejetée) : la lecture des bornes décrit
  bien une séance, mais appliquée mécaniquement elle ne gagne pas de façon régulière.

## Analyse du 23/11 et du 26/11 (29/11)

**Lundi 23/11 : journée de tendance haussière.** Règlement du 20/11 7934,5 (après la chute à 7866,5) ;
ouverture 7944, plus bas 7942 à 8h00, plus haut 8079 à 19h25, règlement 8050,5 (+1,5 %), volume normal
(53 898). La hausse se fait par paliers : range 7953-8004 jusqu'à 14h50, cassure à 14h55 (volume 801),
puis 8031, 8051,5, 8060, 8066,5, 8079. Cause de la hausse non vérifiée. Le rejeu perd −15,5 : ses 3 puts
vont contre la tendance du jour (−55,5 à eux trois, dont 10h30 gardé 4h25 après avoir manqué sa cible d'un
point, et 9h15 avec un stop de 23,5 points) ; les calls dans le sens de la hausse gagnent (+40).

**Jeudi 26/11 : jour férié américain (Thanksgiving), marché étroit.** Ouverture 8119,5 en écart de +132
sur le règlement du 25/11 (7987,5) ; plus bas 8096 à 8h59 (faux passage sous 8100), plus haut 8151 à 11h00,
puis range 8106-8137,5 tout l'après-midi ; volume 23 584, la moitié d'un jour normal. Le rejeu perd −41 :
16 trades et 8 stops, presque tous au milieu du range (allers-retours sur 8116,5 et 8129-8138), deux puts
contre la remontée du matin, un call acheté à 5 points du plus haut (−22,5, cible manquée de 3,5 points) et
un call gardé le soir sans volume jusqu'au stop de 21h59 (−19).

**Causes récurrentes (12 perdants ajoutés à `data/journal_perdants_fce1.csv`)** :
- trades contre la tendance du jour (23/11 : 3 puts ; 26/11 : 2 puts contre le rebond du matin) ;
- allers-retours au milieu d'un range ou sur un pivot traversé plusieurs fois (26/11) ;
- cibles manquées de peu (1 point le 23/11, 3,5 points le 26/11) puis position gardée jusqu'au stop ;
- stops très larges (21 à 26 points) ou très serrés (3 points) ;
- séances anormales : ouverture hachée 8h-9h, jour férié américain, soirée sans volume.

Constat, pas une règle : chaque filtre tiré de ces causes serait un nouveau test (règle 29).

## Analyse approfondie des trades perdants (29/11, relecture des 45 trades du rejeu, sans filtre calculé)

19 perdants (−259,5) contre 26 gagnants (+255,25). Mesures à l'entrée, perdants contre gagnants :

| Mesure | Perdants | Gagnants |
|---|---|---|
| Distance de la clôture au bord de la zone (médiane) | 2,5 points | 5,25 points |
| Stop (médiane) | 9 points (mais 5 stops de 18 à 45 points) | 14,75 points |
| Cible / risque (médiane) | 1,6 | 0,63 |
| Durée (médiane) | 27 minutes | 8 minutes |
| Part des cassures | 11 % | 38 % |
| Meilleur mouvement en leur faveur (médiane) | 3 points | — |

- **Mauvaises entrées plutôt que mauvaises sorties** : 12 perdants sur 19 n'ont jamais été à plus de 3 points
  de gain ; un seul a touché 70 % de sa cible avant le stop.
- **Clôture à 1,5 point ou moins du bord** : 11 trades, 9 perdants, −51,75 ; les autres : 34 trades, +47,5.
  C'est aussi vrai hors du 27/11 (23/11 16h15, 25/11 17h30, 26/11 9h30, 10h15, 13h15, 14h15). C'est
  exactement le filtre F1 du test 16 (2 points), qui sera jugé en avant.
- **Type de signal** : cassures 12 trades, +79 ; rebonds 15 trades, −49,5 ; rejets 18 trades, −33,75.
- **Zones touchées 10 fois ou plus dans la journée** : 10 trades, −21,25.
- **Heures** : 9h-12h la pire tranche (−29,75), 15h-18h la meilleure (+26) ; deux perdants pris au fixing de
  17h15-17h30 (25/11).
- **Plus gros perdant de la semaine** : 25/11 16h00, call de cassure pris 32 points au-dessus de la zone
  cassée, stop à 45 points (−46).
- Tendance : contre le prix moyen pondéré du jour, −20,5 sur 23 trades ; avec, +16,25 sur 22. Le sens de la
  séance depuis l'ouverture ne départage pas (résultat inverse, petit échantillon).

Les 3 perdants du 25/11 sont ajoutés au journal (19 perdants au total). Quatre séances seulement : rien de
tout cela n'est une règle ; chaque filtre serait un nouveau test (règle 29), sauf F1, déjà figé dans le
test 16 et jugé sur les séances à venir.

## Version minute sur la semaine (29/11, règles 43 et 44, information)

| Séance | Base 15 min : trades / net | Version minute : trades / net |
|---|---|---|
| 23/11 | 11 / −15,5 | 15 / +2,5 |
| 24/11 | non rejouable | non rejouable |
| 25/11 | 5 / +18 | 8 / +9,5 |
| 26/11 | 16 / −41 | 18 / −20,5 |
| 27/11 | 13 / +34,25 | 14 / +49,75 |
| **Semaine** | **45 / −4,25** | **55 / +41,25** (brut +96,25) |

- Les entrées se font plus près des bornes : le call de cassure du 25/11 passe de −46 (entrée 8069 à 16h00)
  à −18,5 (entrée 8041,5 à 15h48) ; les puts du 27/11 sur 8150-8154,5 entrent vers 8149 au lieu de 8144.
- Revers : plus de faux départs (25/11 : six trades perdants entre 15h48 et 18h02 autour de 8000-8037) et un
  manque : le 27/11, la version minute était dans le put de 15h57 au moment de la cassure de 16h00 et ne
  reprend pas la hausse jusqu'à 8189,5 (−18,5 de moins que la base sur ce trade).
- Limites : quatre séances ; la version minute a été conçue aujourd'hui en regardant le 25/11 et le 27/11,
  donc ce résultat n'est pas indépendant. Seul le suivi en avant du test 16, à partir du 30/11, jugera.

## Contre quelle tendance ? (29/11, relecture des trades des deux versions, sans filtre simulé)

Chaque trade classé « avec » ou « contre » cinq tendances mesurées au moment de l'entrée (net en points) :

| Tendance | 15 min : avec / contre | Minute : avec / contre |
|---|---|---|
| Jour (cours contre l'ouverture) | −31,2 / +27,0 | +13,2 / +8,0 |
| Prix moyen pondéré du jour | +16,2 / −20,5 | −25,8 / +67,0 |
| **Dernière heure (cours contre 60 min avant)** | **+87,8 (19) / −99,0 (18)** | **+106,2 (20) / −102,5 (25)** |
| Pente de la moyenne exponentielle 20 en 15 min | +31,2 / −35,5 | +51,8 / −10,5 |
| Structure (sommets et creux de 12 points) | −39,0 / +30,2 | −14,0 / +35,2 |

- Seule la **tendance de la dernière heure** sépare nettement gagnants et perdants, dans les deux versions ;
  la tendance du jour, le prix moyen pondéré et la structure ne départagent pas, ou se contredisent d'une
  version à l'autre.
- L'effet passe surtout par les cassures : dans le sens de la dernière heure, +132,5 (7 trades, 15 min) et
  +87,5 (7, minute) ; contre, −63 (3) et −50,5 (6). Et par les rejets (puts après une heure de hausse, calls
  après une heure de baisse) dans la version minute : −47,5 sur 12 trades.
- Quatre séances, environ 50 trades par version, découpage choisi après coup : piste pour un test (« pas de
  trade contre le mouvement de la dernière heure »), à décider un dimanche et à figer avant calcul ; rien
  n'est modifié dans le test 16.

## Points communs des perdants, analyse approfondie (29/11, 100 trades des deux versions, sans filtre simulé)

40 perdants sur 100 trades (versions 15 min et minute ensemble ; environ 12 situations sont communes aux
deux versions, donc les trades ne sont pas indépendants). Taux de perdants et net par critère :

| Critère | Côté perdant | Côté gagnant |
|---|---|---|
| Sens des 60 dernières minutes | contre : 43 trades, 56 % perdants, −201,5 | avec : 39 trades, 33 %, +194 |
| (30 min / 15 min) | 30 min contre : −54 ; 15 min : aucun écart | |
| Type de signal | rejets : 38, 45 %, −76,5 | cassures : 27, 30 %, +122 |
| Place dans le range du jour | milieu : 43, 51 %, −72 | près de l'extrême dans le sens du trade : 32, 25 %, +91,5 |
| Stop | plus de 20 points : 12, 58 %, −152,5 (et 6 points ou moins : 59 % perdants) | 12 à 20 points : 35, 29 %, +161,5 |
| Heure | fixing 17h15-17h45 : 8, 75 %, −71,5 ; 9h-12h : −74 | 8h-9h : 16, 12 %, +51 |
| Zone déjà travaillée | zone où le cours a déjà passé du temps : 18, 56 %, −54,5 ; reprise d'une zone qui vient de faire perdre : 29, 48 %, −55 | zone peu touchée : 82, 37 %, +91,5 |
| Entrée moins de 15 min après un stop | pas d'effet (+132,5) | |

Combinaisons les plus perdantes (au moins 8 trades) : contre l'heure ET heure agitée (13 trades, 69 %,
−155,5) ; contre l'heure ET 15h-17h15 (18, 67 %, −126,5) ; cassure contre l'heure (9, 67 %, −113,5).

**Profil du perdant type** : un retournement (rejet ou rebond) contre le mouvement de la dernière heure, au
milieu du range du jour, sur une zone déjà travaillée, entre 15h et 17h45 (ouverture de New York, fixing),
avec un stop très large ou très serré. **Profil du gagnant type** : dans le sens de la dernière heure, une
cassure ou une entrée près de l'extrême du jour dans le sens du mouvement, stop de 12 à 20 points.

Prudence : quatre séances, trades en partie doublés entre les versions, une douzaine de critères et des
dizaines de combinaisons regardés : plusieurs écarts peuvent être dus au hasard. Le critère le plus solide
(le même dans les deux versions, le plus grand écart) est le sens des 60 dernières minutes. Pistes de tests
à décider un dimanche, à figer avant calcul ; rien n'est changé dans le test 16.

## Indicateurs, bougies, figures, Fibonacci, niveaux et SMC : chez les gagnants ou chez les perdants ? (29/11)

25 critères mesurés à l'entrée des 100 trades (deux versions ; 40 % de perdants en moyenne). Taux de perdants
quand le critère est présent / absent, et net quand il est présent :

**Plus fréquents chez les perdants**
| Critère | Trades | Perdants présent / absent | Net |
|---|---|---|---|
| RSI 15m en survente (call) ou surachat (put) | 9 | 67 % / 37 % | −51,5 |
| Contre le mouvement des 60 dernières minutes | 43 | 56 % / 28 % | −201,5 |
| Stochastique 15m extrême dans le sens du retournement | 23 | 57 % / 35 % | −102 |
| Balayage de liquidité (extrême du jour dépassé puis repris) | 15 | 53 % / 38 % | −118,5 |
| Jour avec écart d'ouverture de plus de 30 points | 34 | 47 % / 36 % | −61,5 |

**Plus fréquents chez les gagnants**
| Critère | Trades | Perdants présent / absent | Net |
|---|---|---|---|
| Niveau de la veille (règlement, plus haut, plus bas) à moins de 3 points | 8 | 12 % / 42 % | +140 |
| « Compression contre le trade » (creux montants pour un put, sommets descendants pour un call) | 23 | 17 % / 47 % | +240 |
| Trou de cotation 15m dans le sens du trade | 19 | 26 % / 43 % | +112,5 |
| Bande de Bollinger touchée dans le sens (achat bande haute, vente bande basse) | 25 | 28 % / 44 % | +76 |
| Cassure ; grande bougie pleine dans le sens | 27 ; 20 | 30 % / 44 % ; 30 % / 42 % | +122 ; +124 |
| Cours du bon côté des moyennes 20 et 50 (15m), pente dans le sens | 45 à 48 | 33-34 % / 45-46 % | +62 à +83 |

**Communs aux deux (écart de 5 points ou moins)** : Fibonacci 38,2/50/61,8 % (33 trades, 36 % / 42 %),
marteau ou étoile filante, avalement, doji, chiffre rond, MACD 15m, Bollinger touchée à contre-sens, RSI en
surachat pour un call.

Lecture : ce qui accompagne les gagnants relève du suivi de tendance et de l'élan (cassure, grande bougie,
moyennes dans le sens, Bollinger touchée dans le sens, trou de cotation) ; ce qui accompagne les perdants
relève du retour à la moyenne (RSI et stochastique extrêmes, balayage de liquidité, contre la dernière heure).
Cohérent avec le rejet des tests 12 et 13.

Point de vigilance : la « compression contre le trade » est associée aux GAGNANTS, à l'inverse de l'idée du
filtre F3 du test 16 (tiré du seul put de 16h00 le 27/11). F3 reste figé et sera jugé en avant.

Prudence : 25 critères sur 100 trades non indépendants et quatre séances : plusieurs écarts sont dus au
hasard, et certains critères sont rares (moins de 10 trades). Pistes pour des tests à décider un dimanche.

## Les quatre versions du test 16 sur la semaine (29/11, règle 46, information, résultat flatteur)

| Séance | Base 15 min | Filtrée (F1, F4*) | Minute | Minute + R1 |
|---|---|---|---|---|
| 23/11 | 11 / −15,5 | 10 / −20 | 15 / +2,5 | 13 / **+51,5** |
| 25/11 | 5 / +18 | 6 / +39,5 | 8 / +9,5 | 7 / +17,5 |
| 26/11 | 16 / −41 | 13 / −18,5 | 18 / −20,5 | 12 / **+27** |
| 27/11 | 13 / +34,25 | 9 / +52 | 14 / +49,75 | 15 / +58,25 |
| **Semaine (trades / net)** | **45 / −4,25** | **38 / +53** | **55 / +41,25** | **47 / +154,25** |

\* F4 inactif : heures d'annonces non fournies pour ces séances.

R1 bloque 37 retournements contre la dernière heure sur la semaine : la plupart des perdants (puts du 23/11,
allers-retours du 26/11, put de 15h57 le 27/11) mais aussi des gagnants (puts de 8h37, 9h07 et 11h49 le
27/11 sous 8150-8154,5). Ce résultat est mesuré sur les séances mêmes d'où R1 a été tirée : il montre
l'ajustement, pas la valeur réelle. Seul le suivi en avant à partir du 30/11 jugera.

## R2 à R6 ajoutées une à une à la version minute + R1 (29/11, règle 47, information, résultat flatteur)

Contrôle : la copie de la version minute + R1 redonne exactement les 47 trades de l'outil figé.

| Variante | 23/11 | 25/11 | 26/11 | 27/11 | Semaine (trades / net) | Écart / R1 | Gagnants perdus | Perdants évités | Nouveaux trades |
|---|---|---|---|---|---|---|---|---|---|
| R1 seule | 13 / +51,5 | 7 / +17,5 | 12 / +27 | 15 / +58,25 | **47 / +154,25** | — | — | — | — |
| R1 + R2 (RSI ou stochastique extrême) | 13 / +52,5 | 7 / +17,5 | 12 / +27 | 15 / +58,25 | 47 / +155,25 | +1 | 0 | 1 (+14) | 1 (−13) |
| R1 + R3 (stop > 20 points) | 12 / +35,5 | 7 / +17,5 | 12 / +27 | 15 / +58,25 | 46 / +138,25 | −16 | 2 (−29) | 0 | 1 (+13) |
| R1 + R4 (fixing 17h15-17h45) | 13 / +51,5 | 5 / +45,5 | 12 / +27 | 15 / +58,25 | 45 / **+182,25** | **+28** | 0 | 3 (+38,5) | 1 (−10,5) |
| R1 + R5 (clôture ≥ 2 points au-delà du bord) | 14 / +9,5 | 7 / +17,5 | 8 / +9 | 7 / +11 | 36 / +47 | −107,25 | 14 (−121,75) | 4 (+43) | 7 (−28,5) |
| R1 + R6 (pas de retour sur une zone perdante) | 12 / +65,5 | 2 / −28,5 | 7 / +10 | 14 / +55,75 | 35 / +102,75 | −51,5 | 7 (−127) | 5 (+75,5) | 0 |

Lecture :
- R4 est la seule règle qui ajoute nettement (+28) : elle évite les trois perdants du fixing du 25/11, mais
  le trade pris à la place perd 10,5 ; tout vient d'une seule séance.
- R2 est neutre : un perdant évité (+14), remplacé par un autre (−13).
- R3 coûte 16 : les gros stops de la semaine ont surtout gagné.
- R5 (le filtre F1 de la version filtrée) coûte 107 en version minute : en décidant à la minute, l'entrée se
  fait juste au franchissement, et exiger 2 points de plus retire 14 gagnants. F1 reste figé dans la version
  filtrée 15 minutes du test 16 ; ce résultat n'en dit rien pour la version 15 minutes.
- R6 coûte 51,5 : 5 perdants évités, mais 7 gagnants perdus (le 25/11 tombe à −28,5).

Prudence : quatre séances, trades non indépendants, règles tirées de ces mêmes séances. Rien n'est adopté ; le
test 16 continue tel quel à partir du 30/11.

## R2, R3, R5 et R6 ajoutées une à une à R1 + R4 (29/11, règle 48, information, résultat flatteur)

| Variante | 23/11 | 25/11 | 26/11 | 27/11 | Semaine (trades / gagnants / net) | Écart / R1 + R4 |
|---|---|---|---|---|---|---|
| R1 + R4 | 13 / +51,5 | 5 / +45,5 | 12 / +27 | 15 / +58,25 | **45 / 34 / +182,25** | — |
| + R2 | 13 / +52,5 | 5 / +45,5 | 12 / +27 | 15 / +58,25 | 45 / 34 / +183,25 | +1 |
| + R3 | 12 / +35,5 | 5 / +45,5 | 12 / +27 | 15 / +58,25 | 44 / 33 / +166,25 | −16 |
| + R5 | 14 / +9,5 | 5 / +45,5 | 8 / +9 | 7 / +11 | 34 / 23 / +75 | −107,25 |
| + R6 | 12 / +65,5 | 2 / −29 | 7 / +10 | 14 / +55,75 | 35 / 27 / +102,25 | −80 |

- R2 : remplace le put perdant de 9h18 le 23/11 (−14) par un put de 9h20 qui perd aussi (−13).
- R3 : retire deux calls gagnants du 23/11 (9h53 +11, 16h19 +18), en ajoute un (16h51 +13).
- R5 : 14 gagnants perdus (−121,75), 4 perdants évités (+43), 7 nouveaux trades (−28,5).
- R6 : coûte plus qu'avec R1 seule (−80 contre −51,5), car elle retire au 25/11 le put de 17h00 (+18) et le
  call de 18h09 (+73,5) après les perdants sur 8026-8037 ; 3 perdants évités, 7 gagnants perdus.

Aucune règle n'ajoute quelque chose de net à R1 + R4. Rien n'est adopté ; le test 16 continue tel quel.
