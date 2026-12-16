# Rejeu complet du FCE1 du 17/11 au 11/12/2026 (12/12/2026, information)

Demande : « Exécute sur ces trois mois ». Choix de l'utilisateur : rejeu complet, seulement les séances qui
ont des niveaux enregistrés la veille, limite de la règle 29 levée (12e levée de décembre, registre ligne 94).
Outil `scripts/rejeu_fce1.py` actuel, sans modification, avec `--pistes` (et `--annonces` pour 01-11/12).

## Échantillon

- Minutes du FCE1 en cache : 16/09-11/12 (63 séances). TradingView ne garde le 1 minute que depuis le 09/11.
- Rejouables (niveaux enregistrés avant 8h00) : **17 séances** : 17, 18, 20, 23, 25, 26, 27, 30/11 et 01-11/12.
- Non rejouables : 19/11 (niveaux fixés à 12h10), 24/11 (8h15) ; 16/09-14/11 : aucun niveau enregistré. Les
  niveaux ne sont pas reconstruits après coup.
- Annonces : fournies du 01 au 11/12 seulement ; en novembre l'exclusion autour des annonces n'est pas appliquée.
- Zones de stops de la veille : enregistrées seulement depuis le 30/11. Avant, **zonestops est identique à la
  présentée** et **V2 tourne sans son filtre de zones de stops** (seuls « gain ≥ risque » et la sortie par
  moitié s'appliquent).

## Résultats (net, 1 point de frais)

| Version | Trades | Net | 17-30/11 (8 séances) | 01-11/12 (9 séances) | Jours + / − | t par jour |
|---|---|---|---|---|---|---|
| **Minute + R1 + R4 (présentée)** | 147 | **+83** (+1,91R) | 75 / +61,5 | 72 / +21,5 | 7 / 10 | 0,63 |
| Base (15 min) | 159 | +120,8 | 78 / +75,8 | 81 / +45 | 10 / 7 | 0,66 |
| Minute + R1 (sans R4) | 153 | +117,5 | 79 / +120 | 74 / −2,5 | 10 / 7 | |
| V2 (règle 78, jugée) | 46 | +128,2 (+7,82R) | 32 / +42 (partielle) | 14 / +86,2 | 11 / 5 | 1,34 |
| zonestops (règle 82, jugée) | 30/11-11/12 : 51 | +136 | identique à la présentée | | | |
| Bougies (règle 80, info) | 81 | **+278** | **42 / +149** | 39 / +129 | 12 / 5 | 1,99 |
| Niveaux du jour (règle 79, info) | 220 | −17,5 | 119 / −50 | 101 / +32,5 | 8 / 9 | |
| Arbre (règle 81, info) | 1 | +29 | 0 | 1 / +29 | | |

Sans ses 3 meilleures séances : bougies +48,5 ; V2 −1,2 ; présentée −78 ; base −69,2.

## Par séance

| Séance | Base | Présentée | V2 | Bougies | Niveaux du jour | zonestops |
|---|---|---|---|---|---|---|
| 17/11 | 7 / +59 | 5 / +13,5 | 4 / −38 | 2 / +52 | 14 / −30,5 | = présentée |
| 18/11 | 9 / −67,5 | 8 / +4 | 6 / +2,5 | 4 / −14,5 | 14 / −42 | = présentée |
| 20/11 | 17 / +39,5 | 13 / −6 | 5 / +52 | 11 / +100 | 26 / +45 | = présentée |
| 23/11 | 10 / −22 | 17 / −10 | 4 / +7,25 | 8 / −17,5 | 22 / −6 | = présentée |
| 25/11 | 6 / +39,5 | 5 / +45,5 | 4 / +46,5 | 11 / +47,5 | 23 / +12 | = présentée |
| 26/11 | 14 / −56,5 | 13 / −9 | 4 / −14 | 2 / −19 | 10 / −26 | = présentée |
| 27/11 | 12 / +38,75 | 12 / +40 | 3 / +4,25 | 2 / −6,5 | 4 / −15,5 | = présentée |
| 30/11 | 3 / +45 | 2 / −16,5 | 2 / −18,5 | 2 / +7 | 6 / +13 | 0 / 0 |
| 01/12 | 9 / −37,5 | 6 / −4,5 | 4 / +1,75 | 1 / +4 | 8 / −28 | 5 / +10 |
| 02/12 | 3 / +58 | 3 / +75,5 | 1 / +19 | 4 / +77,5 | 5 / +59,5 | 2 / +88 |
| 03/12 | 13 / +73 | 6 / +34 | 2 / +13,5 | 5 / +10,5 | 15 / −17,5 | 6 / +34 |
| 04/12 | 9 / −38,5 | 9 / −39,5 | 0 | 5 / −11 | 7 / −25 | 4 / −8 |
| 07/12 | 13 / +5,5 | 11 / −13,5 | 1 / −14,5 | 9 / +1 | 18 / −25,5 | 7 / +7 |
| 08/12 | 12 / +5,5 | 12 / −2 | 2 / +24,75 | 3 / +23,5 | 11 / +15 | 8 / +1,5 |
| 09/12 | 12 / −23 | 13 / +35,5 | 1 / +17,25 | 5 / +5 | 10 / +22,5 | 12 / +45,5 |
| 10/12 | 7 / −26,5 | 8 / −46,5 | 2 / +31 | 5 / +9 | 14 / +24 | 4 / −20,5 |
| 11/12 | 3 / +28,5 | 4 / −17,5 | 1 / −6,5 | 2 / +9,5 | 13 / +7,5 | 3 / −21,5 |

Note : la présentée du 17 au 27/11 diffère du rejeu du 29/11 (`docs/rejeu_fce1_trois_semaines_2026-11-29.md`,
+245,75 sur 7 séances), car l'outil a reçu depuis la correction D1 (règle 61) et les exclusions D3 (règle 64).

## Constat (sans décision)

- La présentée reste faiblement positive (+83 sur 17 séances, t 0,63) et perd sur 10 séances sur 17. R4 coûte
  34,5 points par rapport à minute + R1 sur ces séances.
- **Bougies (règle 80)** : les 8 séances de novembre n'ont servi ni à écrire la règle ni à la tester (créée
  sur 01-11/12). Elle y gagne +149 sur 42 trades, contre +61,5 pour la présentée. C'est le seul résultat
  hors échantillon de cette demande. Mais le gain est concentré (20/11 : +100) et t = 1,99 reste sous 2 et
  très loin du seuil de Bonferroni (3,3). Elle reste une version d'information, suivie en avant à partir du 14/12.
- **V2** : +128,2, mais seulement +42 en novembre, où elle tourne sans son filtre principal.
- **Niveaux du jour (règle 79)** : −50 en novembre, −17,5 au total : pas d'avantage.
- **Arbre (règle 81)** : 1 trade en 17 séances, trop rare pour en dire quoi que ce soit.
- **zonestops** : rien de nouveau, faute de zones de stops enregistrées avant le 30/11.
- Aucune règle n'est changée ; le suivi en avant (test 16, V2, zonestops, versions d'information) continue tel quel.

## Complément : arbre (règle 81) sur les 63 séances du cache (16/09-11/12)

Demande de l'utilisateur (« Oui »), limite levée une 13e fois (registre ligne 95). L'arbre n'utilise pas les
niveaux de la veille : toutes les séances en cache sont rejouables. Règle inchangée (volume ≥ 1,5x, RSI,
MACD, objectif hauteur du triangle). Annonces fournies seulement du 01 au 11/12.

- **16 triangles détectés en 63 séances** (environ 1 tous les 4 jours).
- **2 trades** : 28/10 11h15 put à 7891,5, stop 7916 touché à 13h32 (−25,5 net, −1,04R) ; 10/12 16h15 put à
  8327,5, cible 8297,5 à 16h31 (+29 net, +0,67R). Total **+3,5 points, −0,37R**.
- 14 refusés : 13 par l'arbre, **le volume manquant dans les 13 cas** (souvent 0,2x à 0,7x), avec RSI ou MACD
  aussi contraires dans 6 cas ; 1 par R4 (16/09 17h15).
- Constat : la règle est trop rare pour être jugée ; sur trois mois, elle ne montre ni avantage ni perte nette.
  Sans le critère de volume, l'échantillon de 01-11/12 perdait déjà (registre ligne 93). Rien n'est changé ;
  suivi en avant à partir du 14/12.

## Complément : arbre assoupli (tous les triangles pris), 63 séances

Demande de l'utilisateur (« Assouplis les 14 rejets », choix « Tout, R4 compris »), limite levée une 14e fois
(registre ligne 96). Sans critère de volume, RSI, MACD ni R4 ; détection, stop, objectif, règle 35 et
8h15-21h30 inchangés.

| Version | Trades | Gagnants | Net | R |
|---|---|---|---|---|
| Règle 81 (actuelle) | 2 | 1 | +3,5 | −0,37 |
| Assouplie | 16 | 8 | **−44** | **−2,58** (t −0,57) |

Trades repris par l'assouplissement : 16/09 call +4 (pendant le fixing) ; 21/09 call −15 ; 29/09 call −24,5 ;
30/09 put +6 ; 01/10 call −37 ; 09/10 call −2 (fin de séance) ; 21/10 call +25 ; 22/10 call +15,5 ; 05/11 call
+3,5 ; 17/11 put +5,5 ; 01/12 put −19,5 ; 07/12 call −4,5 (fin de séance) ; 09/12 put −19 ; 10/12 21h15 put +14,5.

Constat : les gagnants sont petits (objectif = hauteur du triangle, souvent 4 à 7 points) et les perdants vont au
stop entier (15 à 37 points). Les filtres de la règle 81 évitent les 5 stops repris (−115) et 2 petites pertes en fin de séance (−6,5), mais aussi 7 gagnants (+74).
L'assouplissement perd ; la règle 81 n'est pas modifiée.

## Complément : arbre assoupli avec objectif à 2 fois la hauteur du triangle

Demande de l'utilisateur (« Ajuste les perdants », choix « Objectif plus loin »), limite levée une 15e fois
(registre ligne 97). L'objectif à la 1re zone de la veille n'est pas calculable avant le 17/11 (pas de niveaux).
Résultat flatteur par construction s'il avait gagné, puisque réglé sur les mêmes trades.

| Version (63 séances) | Trades | Gagnants | Net | R |
|---|---|---|---|---|
| Règle 81 | 2 | 1 | +3,5 | −0,37 |
| Assouplie, objectif 1 hauteur | 16 | 8 | −44 | −2,58 |
| Assouplie, objectif 2 hauteurs | 16 | 5 | **−106** | **−6,03** (t −1,06) |

Changements par rapport à l'objectif 1 hauteur : 16/09 +4 → −32 (stop à 20h57) ; 22/10 +15,5 → −23,5 (stop) ;
21/10 +25 → +3,5 (22h) ; 17/11 +5,5 → −10 (22h) ; gains : 30/09 +6 → +10, 05/11 +3,5 → +18, 10/12 16h15
+29 → +64,5, 10/12 21h15 +14,5 → +10,5. Les 6 trades allés au stop restent au stop ; 07/12 et 09/10 restent de petites pertes à 22h.

Constat : les perdants ne viennent pas d'un objectif trop proche ; un objectif plus loin transforme des petits
gains en stops. Rien n'est changé.

## Complément : open interest de la veille comme filtre de sens (17 séances)

Demande de l'utilisateur (« Ok test avec l'open interest de la veille »), limite levée une 16e fois (registre
ligne 98). Open interest journalier TradingView `EURONEXT:FCE1!_OI` (`data/backtests/fce1_open_interest_1d.csv`),
prix = dernière cotation 8h-22h du cache 1 minute. Lecture de la **veille** seulement (connue avant la séance) :

| Lecture de la veille | Condition |
|---|---|
| acheteurs ouvrent | prix en hausse, open interest +1 000 ou plus |
| vendeurs ouvrent | prix en baisse, open interest +1 000 ou plus |
| vendeurs rachètent / acheteurs sortent | open interest −1 000 ou moins, prix en hausse / en baisse |
| stable | variation de moins de 1 000 |
| échéance | variation de plus de 20 000 : pas de filtre (20 et 23/11) |

Forme A : bloquer le sens contraire (pas de put après « acheteurs ouvrent », pas de call après « vendeurs
ouvrent »). Forme B : seulement le même sens ces jours-là, aucun trade les jours de rachats, sorties ou stables.

| Version | Sans filtre | Forme A | Forme B |
|---|---|---|---|
| Présentée | 147 / +83 (+1,92R) | 112 / +88,5 (+2,78R) | 62 / +58 (+4,53R) |
| V2 | 46 / +128,2 (+7,82R) | 33 / +91,2 (+5,35R) | 17 / +19,8 (+3,94R) |
| zonestops | 124 / +214 (+14,14R) | 98 / +171 (+10,40R) | 58 / +109,5 (+8,87R) |

(zonestops est identique à la présentée avant le 30/11, faute de zones de stops enregistrées.)

Constat : le filtre retire autant de gagnants que de perdants. Seule la forme A sur la présentée fait à peine mieux
(+5,5 points, t 0,66 par jour), loin de tout seuil. Pour la V2 et zonestops, les deux formes font moins bien.
L'open interest de la veille n'apporte pas d'avantage mesurable sur ces 17 séances ; rien n'est changé.
