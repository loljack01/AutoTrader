# Rejeu du FCE1 sur les trois dernières semaines (29/11/2026, règle 50, information)

Outil figé `scripts/rejeu_fce1.py` (cinq versions, règle 49), sans aucune modification. Limite de recherche
levée par l'utilisateur pour ce calcul (« Je lève la limite »).

## Séances rejouables (9 au 27/11)

Il faut les barres 1 minute ET des niveaux enregistrés avant 8h00 le jour même. Rejouables : 17, 18, 20, 23,
25, 26 et 27/11. Non rejouables : 9 au 13/11 et 16/11 (aucun niveau enregistré), 19/11 (niveaux fixés à
12h10) et 24/11 (niveaux fixés à 8h15). Les niveaux manquants ne sont pas reconstruits après coup (ce serait
regarder la suite).

## Résultats (trades / net, 1 point de frais)

| Séance | Base 15 min | Filtrée (F1, F4*) | Minute | Minute + R1 | **Minute + R1 + R4** |
|---|---|---|---|---|---|
| 17/11 | 8 / +63,5 | 8 / +63,5 | 4 / −19 | 5 / +55 | **5 / +55** |
| 18/11 | 11 / −35 | 10 / −62,5 | 9 / −30,5 | 7 / −16,5 | **7 / −16,5** |
| 20/11 | 17 / −22,5 | 14 / +30,5 | 14 / +56 | 10 / +44 | **11 / +25** |
| **3 séances nouvelles** | **36 / +6** | **32 / +31,5** | **27 / +6,5** | **22 / +82,5** | **23 / +63,5** |
| 23/11 | 11 / −15,5 | 10 / −20 | 15 / +2,5 | 13 / +51,5 | 13 / +51,5 |
| 25/11 | 5 / +18 | 6 / +39,5 | 8 / +9,5 | 7 / +17,5 | 5 / +45,5 |
| 26/11 | 16 / −41 | 13 / −18,5 | 18 / −20,5 | 12 / +27 | 12 / +27 |
| 27/11 | 13 / +34,25 | 9 / +52 | 14 / +49,75 | 15 / +58,25 | 15 / +58,25 |
| 4 séances d'origine (flatteur) | 45 / −4,25 | 38 / +53 | 55 / +41,25 | 47 / +154,25 | 45 / +182,25 |
| **7 séances** | **81 / +1,75** | **70 / +84,5** | **82 / +47,75** | **69 / +236,75** | **68 / +245,75** |

\* F4 inactif : heures d'annonces non fournies pour ces séances.

## Lecture

- Sur les 3 séances qui n'ont servi à tirer ni R1 ni R4, R1 reste nettement devant la version minute
  (+82,5 contre +6,5) et la base (+6). Seule la version R1 gagne sur deux séances sur trois.
- R4 coûte 19 points le 20/11 : elle bloque bien le call de 17h40 (cassure de 7910-7929,5, −25,5 dans R1),
  mais la séance continue autrement : put de 18h23 (−27,5), call de 20h01 (−15,5), put de 20h26 (+28,5),
  contre le seul put de 20h45 (+30) dans R1. Sur les séances nouvelles, R4 n'apporte donc rien (−19) ;
  son gain reste celui du seul 25/11.
- 18/11 : journée perdante pour toutes les versions (cassures ratées de 8214,5 dès 8h16, rejets avec un stop
  de 18 points).

Prudence : 3 séances nouvelles seulement ; trades non indépendants. Rien n'est changé dans le test 16, qui
reste jugé en avant à partir du 30/11.

## Trades de minute + R1 + R4 sur les séances nouvelles

| Séance | Entrée | Sens | Prix | Signal | Sortie | Net |
|---|---|---|---|---|---|---|
| 17/11 | 09:06 | put | 8307,5 | rejet de 8310 | 09:55 cible 8302,5 | +4 |
| 17/11 | 10:01 | put | 8300 | rejet de 8302,5 | 10:19 cible 8280,5 | +18,5 |
| 17/11 | 10:23 | put | 8276 | cassure de 8280,5 | 11:28 stop 8282,5 | −7,5 |
| 17/11 | 11:33 | call | 8283,5 | cassure de 8280,5 | 13:36 stop 8278,5 | −6 |
| 17/11 | 13:47 | put | 8279,5 | rejet de 8280,5 | 22:00 à 8232,5 | +46 |
| 18/11 | 08:16 | put | 8210,5 | cassure de 8214,5 | 08:20 stop 8216,5 | −7 |
| 18/11 | 08:23 | put | 8211,5 | cassure de 8214,5 | 08:44 stop 8216,5 | −6 |
| 18/11 | 08:59 | call | 8237,5 | rebond sur 8236 | 09:20 stop 8213 | −25,5 |
| 18/11 | 09:32 | put | 8211 | cassure de 8214,5 | 09:35 stop 8216,5 | −6,5 |
| 18/11 | 09:58 | put | 8214 | rejet de 8214,5 | 10:51 stop 8232 | −19 |
| 18/11 | 12:11 | put | 8212,5 | rejet de 8214,5 | 13:37 cible 8200 | +11,5 |
| 18/11 | 13:42 | put | 8195,5 | rejet de 8197 | 22:00 à 8158,5 | +36 |
| 20/11 | 08:42 | put | 8025 | cassure de 8028-8043,5 | 08:59 stop 8045,5 | −21,5 |
| 20/11 | 09:05 | put | 8020,5 | cassure de 8028-8043,5 | 10:03 cible 8004,5 | +15 |
| 20/11 | 10:06 | put | 7998,5 | rejet de 8000-8004,5 | 10:56 cible 7957 | +40,5 |
| 20/11 | 10:58 | call | 7960 | cassure de 7957 | 11:32 cible 8000 | +39 |
| 20/11 | 11:37 | call | 8008,5 | cassure de 8000-8004,5 | 11:55 stop 7998 | −11,5 |
| 20/11 | 13:42 | put | 7955,5 | rejet de 7957 | 15:16 stop 7977 | −22,5 |
| 20/11 | 15:57 | call | 8007 | rebond sur 8000-8004,5 | 16:17 stop 7982,5 | −25,5 |
| 20/11 | 16:25 | put | 7956,5 | rejet de 7957 | 17:37 cible 7929,5 | +26 |
| 20/11 | 18:23 | put | 7909 | rejet de 7910-7929,5 | 19:55 stop 7935,5 | −27,5 |
| 20/11 | 20:01 | call | 7930 | rebond sur 7910-7929,5 | 20:12 stop 7915,5 | −15,5 |
| 20/11 | 20:26 | put | 7904,5 | cassure de 7910-7929,5 | 22:00 à 7875 | +28,5 |

## Pistes de la partie C rejouées (29/11, règle 51, information, résultat flatteur)

Ajoutées à minute + R1 + R4. Les pistes viennent de l'analyse de ces mêmes 7 séances : même les séances
« nouvelles » ne sont plus indépendantes pour elles. Contrôle : copie identique à l'outil figé.

| Version | 17/11 | 18/11 | 20/11 | 23/11 | 25/11 | 26/11 | 27/11 | 3 nouvelles | 4 d'origine | 7 séances | En R (risque constant) | Facteur de profit |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| minute + R1 | 5 / +55 | 7 / −16,5 | 10 / +44 | 13 / +51,5 | 7 / +17,5 | 12 / +27 | 15 / +58,25 | 22 / +82,5 | 47 / +154,25 | 69 / +236,75 | +23,4 R | 1,65 |
| **minute + R1 + R4** | 5 / +55 | 7 / −16,5 | 11 / +25 | 13 / +51,5 | 5 / +45,5 | 12 / +27 | 15 / +58,25 | 23 / +63,5 | 45 / +182,25 | **68 / +245,75** | **+24,3 R** | 1,70 |
| + R1 aux cassures | 5 / +55 | 7 / −15,5 | 9 / −31,5 | 12 / +84,5 | 3 / +83,5 | 10 / 0 | 13 / +52,75 | 21 / +8 | 38 / +220,75 | 59 / +228,75 | +15,3 R | 1,76 |
| + 2 entrées max par zone | 4 / +9 | 4 / −2,5 | 8 / −4 | 8 / +55,5 | 3 / −46 | 5 / −17 | 9 / +46 | 16 / +2,5 | 25 / +38,5 | 41 / +41 | +6,5 R | 1,16 |
| + les deux | 4 / +9 | 4 / −2,5 | 6 / −60,5 | 8 / +55,5 | 3 / +83,5 | 4 / −17 | 7 / +39 | 14 / −54 | 22 / +161 | 36 / +107 | +3,3 R | 1,49 |

Lecture :
- R1 aux cassures retire bien les perdants visés (20/11 8h42, 23/11 9h03, 25/11 15h48 et 16h31), mais
  aussi des cassures gagnantes (20/11 9h05 +15 et 10h58 +39, 25/11 17h00 +18) et le 20/11 tombe à −31,5 ;
  sur les séances nouvelles, +8 contre +63,5. Rejetée.
- Deux entrées au plus par zone : retire surtout des gagnants (17/11 13h47 +46, 25/11 18h09 +73,5, 20/11
  16h25 et 20h26) ; −204,75 sur les 7 séances. Rejetée.
- Les deux ensemble : −54 sur les séances nouvelles. Rejetée.
- Risque constant : il ne change pas les trades ; en R, minute + R1 + R4 fait +24,3 R (0,36 R par trade) et
  minute + R1 +23,4 R ; l'ordre des versions ne change pas, les gros stops ne pèsent pas sur le résultat.
  Sur les séances nouvelles, minute + R1 reste devant (+9,9 R contre +8,7 R).

Conclusion : aucune piste ne fait mieux que minute + R1 + R4, alors même qu'elles sont tirées de ces séances.
Le test 16 continue tel quel.

## R7 avec R1 et avec R1 + R4 (29/11, règle 52, information, résultat flatteur)

R7 : pas de cassure si la borne cassée a été franchie 2 fois ou moins avant dans la séance, ni si la minute de
cassure clôture à 2 points ou moins de l'extrême du jour (ou au-delà).

| Version | 17/11 | 18/11 | 20/11 | 23/11 | 25/11 | 26/11 | 27/11 | 3 nouvelles | 4 d'origine | 7 séances | Facteur de profit |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | 5 / +55 | 7 / −16,5 | 10 / +44 | 13 / +51,5 | 7 / +17,5 | 12 / +27 | 15 / +58,25 | **22 / +82,5 (+9,9 R)** | 47 / +154,25 (+13,4 R) | 69 / +236,75 (+23,4 R) | 1,65 |
| R1 + R4 | 5 / +55 | 7 / −16,5 | 11 / +25 | 13 / +51,5 | 5 / +45,5 | 12 / +27 | 15 / +58,25 | 23 / +63,5 (+8,7 R) | 45 / +182,25 (+15,6 R) | 68 / +245,75 (**+24,3 R**) | 1,70 |
| R1 + R7 | 3 / +65 | 6 / +5 | 10 / −16,5 | 12 / +84,5 | 5 / +23 | 11 / +35,5 | 14 / +55,75 | 19 / +53,5 (+1,1 R) | 42 / +198,75 (+18,6 R) | 61 / +252,25 (+19,7 R) | 1,80 |
| R1 + R4 + R7 | 3 / +65 | 6 / +5 | 10 / −16,5 | 12 / +84,5 | 5 / +38 | 11 / +35,5 | 14 / +55,75 | 19 / +53,5 (+1,1 R) | 42 / **+213,75** (+18,5 R) | 61 / **+267,25** (+19,6 R) | 1,89 |

Lecture :
- En points, R1 + R4 + R7 est la meilleure sur les 7 séances (+267,25), mais tout le gain vient des séances
  d'origine. Sur les 3 séances nouvelles, les deux versions avec R7 font +53,5, moins que R1 (+82,5) et que
  R1 + R4 (+63,5) ; en R, +1,1 R contre +9,9 R et +8,7 R.
- Quand R7 bloque une cassure, le rejet de la même borne à la même minute est souvent pris à la place, avec
  un stop derrière l'extrême des 15 minutes, bien plus large : 17/11 10h23 (+42,5 au lieu de −7,5), mais
  25/11 17h18 (−25,5 au lieu de −10). Le résultat en R baisse partout (19,6 à 19,7 R contre 23,4 à 24,3 R).
- 20/11 : R7 bloque le call de 10h58 (premier passage de 7957, +39) ; la séance tombe à −16,5.

Conclusion : R7 n'améliore pas les séances qui ne l'ont pas fait naître, et elle dégrade le résultat à risque
constant. Non retenue. Le test 16 continue tel quel.

## R7 assouplie : R7a, R7b, R7c (29/11, règle 53, information, résultat flatteur)

Une cassure est bloquée : **R7a** si la minute de cassure clôture à 2 points ou moins de l'extrême du jour
(ou au-delà) ; **R7b** si la borne n'a jamais été franchie avant dans la séance ; **R7c** si les deux
conditions de R7 sont réunies à la fois (2 franchissements ou moins avant ET près de l'extrême du jour).

| Version | 17/11 | 18/11 | 20/11 | 23/11 | 25/11 | 26/11 | 27/11 | 3 nouvelles | 4 d'origine | 7 séances | Facteur de profit |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | 5 / +55 | 7 / −16,5 | 10 / +44 | 13 / +51,5 | 7 / +17,5 | 12 / +27 | 15 / +58,25 | 22 / +82,5 (+9,9 R) | 47 / +154,25 (+13,4 R) | 69 / +236,75 (+23,4 R) | 1,65 |
| R1 + R4 | 5 / +55 | 7 / −16,5 | 11 / +25 | 13 / +51,5 | 5 / +45,5 | 12 / +27 | 15 / +58,25 | 23 / +63,5 (+8,7 R) | 45 / +182,25 (+15,6 R) | 68 / +245,75 (+24,3 R) | 1,70 |
| R1 + R7 (règle 52) | 3 / +65 | 6 / +5 | 10 / −16,5 | 12 / +84,5 | 5 / +23 | 11 / +35,5 | 14 / +55,75 | 19 / +53,5 (+1,1 R) | 42 / +198,75 (+18,6 R) | 61 / +252,25 (+19,7 R) | 1,80 |
| R1 + R7a | 3 / +65 | 6 / +5 | 10 / +44 | 13 / +51,5 | 5 / +30,5 | 11 / +35,5 | 15 / +58,25 | 19 / **+114** (+9,6 R) | 44 / +175,75 (+16,4 R) | 63 / **+289,75** (+26 R) | 1,92 |
| R1 + R7b | 5 / +55 | 6 / +5 | 10 / +44 | 13 / +51,5 | 7 / +17,5 | 12 / +27 | 15 / +58,25 | 21 / +104 (**+12,8 R**) | 47 / +154,25 (+13,1 R) | 68 / +258,25 (+26 R) | 1,74 |
| **R1 + R7c** | 5 / +55 | 6 / +5 | 10 / +44 | 13 / +51,5 | 5 / +30,5 | 11 / +35,5 | 15 / +58,25 | 21 / +104 (**+12,8 R**) | 44 / +175,75 (+16,4 R) | 65 / +279,75 (**+29,2 R**) | 1,86 |
| R1 + R4 + R7a | 3 / +65 | 6 / +5 | 11 / +25 | 13 / +51,5 | 5 / +45,5 | 11 / +35,5 | 15 / +58,25 | 20 / +95 (+8,9 R) | 44 / +190,75 (+16,3 R) | 64 / +285,75 (+25,2 R) | 1,90 |
| R1 + R4 + R7b | 5 / +55 | 6 / +5 | 11 / +25 | 13 / +51,5 | 5 / +45,5 | 12 / +27 | 15 / +58,25 | 22 / +85 (+11,6 R) | 45 / +182,25 (+15,3 R) | 67 / +267,25 (+26,9 R) | 1,79 |
| R1 + R4 + R7c | 5 / +55 | 6 / +5 | 11 / +25 | 13 / +51,5 | 5 / +45,5 | 11 / +35,5 | 15 / +58,25 | 22 / +85 (+11,6 R) | 44 / +190,75 (+16,3 R) | 66 / +275,75 (+27,9 R) | 1,84 |

Lecture :
- Les trois versions assouplies font mieux que R1 et R1 + R4 sur les 7 séances et sur les séances nouvelles.
  R1 + R7c est la meilleure à risque constant (+29,2 R) ; R7b et R7c font +12,8 R sur les séances nouvelles
  contre +9,9 R pour R1.
- Mais sur les séances nouvelles, R7b et R7c ne changent qu'un seul épisode : la matinée du 18/11 (cassure de
  8214,5 au plus bas du jour à 8h16 : put −7, put −6 et call −25,5 remplacés par un rejet −25 et une cassure
  +8, soit +21,5). R7a change aussi le 17/11 (+10). Sur les séances d'origine, le gain vient du 26/11 (9h54)
  et du fixing du 25/11 (sans R4).
- Quand R7 bloque une cassure, le rejet de la même borne à la même minute est pris à la place (stop plus
  large) : les trades « cassure » deviennent des « rejet » avec le même résultat (23/11 8h17 et 15h00,
  20/11 20h26) ou un résultat différent (17/11 10h23 +42,5, 18/11 8h16 −25, 26/11 9h54 −22,5).

Prudence : versions choisies après l'échec de R7 sur les mêmes séances ; le gain sur les séances nouvelles
repose sur un seul épisode. Rien n'est adopté ; R7c pourrait être un candidat de janvier, suivi en avant, sur
décision écrite un dimanche.
