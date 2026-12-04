# Revue des pertes du FCE1, matinée du 03/12/2026 (8h00-11h54)

Lecture après coup (règle 37). Ce n'est ni un signal ni un ordre. Heures de Paris. Équivalent cash ≈ FCE1 − 10,5.

- **Données** : `data/cache/FCE1_1m.csv` jusqu'à 11h54 (233 minutes). VWAP de la séance 8 379,1.
- **Rejeu** : `python3 -W ignore scripts/rejeu_fce1.py 2026-12-03 --annonces 16:00 --pistes --detail`, en lecture
  seule, sans `--suivi`.
  - Détail des versions des règles 63 et 65 (lente, milieu, zonestops, aimant, bornes) : lu en important le module
    tel quel depuis le scratchpad (`detail0312.py`).
  - Lecture avec la carte de 1 an : `carte_1an.py`, hors suivi, car les niveaux ont été fixés après 8h00.
- **Règle 29** : aucune règle ni variante nouvelle calculée. Les remédiations nouvelles sont marquées « candidat
  pour le dimanche, non testé ». Elles viennent de cette séance : les juger sur elle serait dans l'échantillon.
- **Versions de la règle 66** : le 03/12 est leur première séance comptée en avant. La séance n'est pas finie :
  résultats provisoires, aucune conclusion.
- **Règle 62** : LuxAlgo ignoré. Aucun appel TradingView ni IBKR. Rien n'est modifié dans `scripts/`, les règles ou
  le registre.
- Les numéros de ligne renvoient à `scripts/rejeu_fce1.py` dans son état actuel (632 lignes).

## 1. Le décor : une résistance épaisse de 8 387 à 8 400

Niveaux fixés la veille à 22h29 :

| Zone | Rôle | ≈ cash | Zone de stops écrite la veille |
|---|---|---|---|
| 8 387-8 393,5 | résistance forte (triple sommet) | ≈ 8 376,5-8 383 | **au-dessus de 8 393,5 et de 8 400** (stops des vendeurs) |
| 8 359-8 371 | pivot (range du soir) | ≈ 8 348,5-8 360,5 | aucune |
| 8 353,5-8 356,5 | support | ≈ 8 343-8 346 | sous 8 353 et 8 350 |
| 8 340,5-8 349 | support fort | ≈ 8 330-8 338,5 | sous 8 340 et 8 337 |
| 8 327-8 333,5 | support fort | ≈ 8 316,5-8 323 | sous 8 327 et 8 319 |

Au-dessus : la zone de plusieurs mois 8 400-8 420, qui sert de cible seulement (lignes 156-157 et 501-502).

**Résultat : de 8 387 à 8 400, il y a 13 points de plafond.** Le bas est la zone du jour, puis viennent la zone
de stops des vendeurs, puis le chiffre rond et la zone de plusieurs mois.

| Heure | De → à | Fait |
|---|---|---|
| 8h00-8h59 | 8 371,5 → 8 352,5 → 8 373,5 | balayage sous 8 353 à 8h06, remontée lente, peu échangé |
| 9h00-9h25 | 8 352,5 → 8 390 | ouverture du cash (bougie 15m à 3 585 lots), sortie du pivot par le haut |
| 9h25-9h50 | 8 390 → 8 370 | **1er contact** du triple sommet : rejet jusqu'au haut du pivot |
| 9h50-10h11 | 8 370 → 8 391,5 | **2e contact** |
| 10h11-10h36 | 8 382,5 → **8 397** | creux montant 8 382,5 (10h22), puis passage au-dessus de 8 393,5 (10h32-10h38) |
| 10h36-11h01 | 8 397 → 8 368 | échec du passage, retour au haut du pivot |
| 11h01-11h30 | 8 368 → **8 399** | **plus haut du jour**, 1 point sous 8 400 |
| 11h30-11h54 | 8 399 → 8 375 | avalement baissier 15m de 11h30 |

Le prix a fait un **range de 31 points (8 368-8 399) autour d'une seule zone**, avec de faux passages des deux
côtés. À 11h37, la zone 8 387-8 393,5 avait été franchie 4 fois par les clôtures 1 minute, et 50 clôtures étaient
dans la zone.

## 2. Les quatre pertes

### 2.1 Présentée : put de 10h20 à 8 383, stop 8 395,5, pris à 10h32 (−13,5)

**Faits.** À la clôture de 10h19, le cours finit à 8 383. La minute précédente avait clôturé à 8 387. La fenêtre de
15 minutes (10h05-10h19) s'ouvre à 8 383,5, avec un plus haut à 8 391,5 et un plus bas à 8 381,5.

**Code.** Deux signaux naissent à la même minute :

- **Rejet** (lignes 317-318) : plus haut 8 391,5 ≥ 8 387, clôture 8 383 < 8 387, clôture précédente ≥ 8 387,
  fenêtre ouverte sous 8 393,5. Stop prévu : plus haut + 2 = 8 393,5.
- **Cassure vers le bas** (lignes 323-324) : clôture précédente 8 387 ≥ bas de zone, et clôture 8 383 ≤ 8 387 − 3.
  Stop : haut de zone + 2 = **8 395,5**.

R1 (lignes 379-389) retire le rejet. La clôture est 3 points au-dessus de celle d'il y a 60 minutes (8 380 à 9h19) :
un put serait contre la dernière heure. **R1 ne touche pas les cassures** (ligne 381 : seulement `ret`), donc la
cassure passe.

La cible est le haut du pivot, 8 371 (ligne 499), soit 12 points pour un stop de 12,5 : rapport 0,96.

**Lisible à l'entrée** :

- Le prix **vient du bas de la zone** : la fenêtre s'ouvre à 8 383,5, sous 8 387 (affichage D4, ligne 515). Une
  « cassure vers le bas » d'une résistance où le prix n'était entré que par le bas, c'est un rejet sous un autre
  nom. Le même mouvement est bloqué par R1 comme rejet et accepté comme cassure.
- Le passage sous le bord n'est que de 4 points, après 11 minutes de clôtures dans la zone.
- Creux montants : 8 352,5 → 8 370 (9h50) → 8 381,5. La tendance du jour monte.
- Le stop 8 395,5 est **dans la zone de stops des vendeurs** écrite la veille (8 393,5-8 400). C'est la zone que le
  marché vient chercher.
- Rapport 0,96.

**Su seulement après** :

- Plus bas 8 382,5 à 10h22 (+0,5 en faveur du put au mieux).
- Montée à 8 395,5 à 10h32 (stop, touché à l'égalité, ligne 260), puis **8 397 à 10h36**.

**Ensuite** : **8 370 à 10h58**. La cible 8 371 est touchée 26 minutes après le stop. Entre l'entrée et 10h58, le
plus haut est 8 397, soit 5 points sous 8 402 (2 points au-dessus de la zone de stops).

### 2.2 Présentée : put de 11h16 à 8 386, stop 8 391, pris à 11h19 (−6)

**Faits.** À la clôture de 11h15, le cours finit à 8 386 ; la minute précédente avait clôturé à 8 388. La fenêtre
(11h01-11h15) s'ouvre à 8 371, avec un plus haut à 8 389 (11h14) et un plus bas à 8 368 (11h01).

**Code.** C'est un rejet (lignes 317-318). Le stop est le plus haut de la fenêtre + 2 = **8 391** : 5 points, à
l'intérieur de la zone (sous 8 393,5). La cible est 8 371 (15 points, rapport 3).

R1 ne bloque pas. La référence est 8 388 à 10h15. Sur l'heure, le cours a baissé de 2 points, donc le put est
« dans le sens de l'heure ».

**Lisible à l'entrée** :

- Clôture à **1 point** sous le bord. Le filtre F1 de la version filtrée exige 2 points (ligne 475), mais il
  n'existe pas en version minute.
- **Remontée en V** de 8 368 (11h01) à 8 389 (11h14), soit +21 en 13 minutes. R1 ne la voit pas : il compare à
  il y a 60 minutes, et cette heure contient le sommet de 10h36 et le creux de 11h01.
- 3e contact de la zone en 2 heures. Borne franchie 2 fois avant (D4). Volume très bas : 23 à 27 lots par minute.
- Le stop est dans la zone même, 2 points au-dessus d'un plus haut d'une minute.
- C'est la 2e entrée vendeuse sur cette zone, 44 minutes après le stop de 10h32.

**Su seulement après** : 8 392 à 11h19 (stop), puis **8 399 à 11h30**.

**Ensuite** : 8 375 à 11h51. La cible 8 371 n'est pas touchée à 11h54. Le plus haut après l'entrée (8 399) est
resté 3 points sous 8 402.

### 2.3 Base et filtrée : call de 11h30 à 8 396,5, stop 8 385, pris à 11h39 (−12,5)

**Faits.** La bougie 15m de 11h15 : ouverture 8 387,5, plus haut 8 398, plus bas 8 385,5, clôture 8 396,5. La
bougie précédente avait clôturé à 8 388.

**Code.** Cassure (lignes 321-322) : clôture précédente 8 388 ≤ 8 393,5, clôture 8 396,5 ≥ 8 393,5 + 3, au point
près. Stop : bas de zone − 2 = 8 385. Aucune zone du jour au-dessus : la cible est **8 400**, zone de plusieurs mois
(lignes 499-502), à **3,5 points**. La limite des 3 points (ligne 503, MIN_TGT = 3) laisse passer. F1 ne vise pas
les cassures.

**Lisible à l'entrée** :

- **Rapport 0,30** : 3,5 points de cible pour 11,5 de stop.
- Entrée **dans la zone de stops des vendeurs** (8 393,5-8 400).
- Achat au plus haut du jour, juste sous un sommet presque égal (8 397 à 10h36). Le chiffre rond 8 400 est au-dessus.

**Ensuite** : plus haut 8 399 à 11h30. **La cible est manquée de 1 point.** Stop à 11h39 (plus bas 8 384,5), puis
8 375 à 11h51.

Les versions minute ne voient pas cette cassure ordinaire : pas de clôture ≤ 8 393,5 juste avant une clôture ≥ 8 396,5.
La même entrée apparaît dans les versions « lente » et « r1lente » à 11h30 (cassure lente, −12,5). Elle y est
précédée d'une jumelle à 10h37 (8 396,5 → 8 385, −12,5).

### 2.4 Lecture avec la carte de 1 an (plusieursmois) : call de 10h33 à 8 394, stop 8 380,5, pris à 10h54 (−14,5)

**Faits.** À la clôture de 10h32, le cours finit à 8 394 ; la minute précédente avait clôturé à 8 392. La fenêtre
(10h18-10h32) s'ouvre à 8 388, avec un plus bas à 8 382,5.

**Code.** Rebond sur 8 387-8 393,5 (lignes 319-320). Stop : plus bas + 2 = 8 380,5 (13,5 points). Cible : 8 400,
qui devient une zone d'entrée et de cible dans cette lecture (ligne 315), à 6 points. Rapport 0,44.

R1 laisse passer : 8 394 contre 8 382,5 à 9h32, donc dans le sens de l'heure.

**Pourquoi seulement dans cette lecture.** Dans la présentée, le put de 10h20 est stoppé sur la minute de 10h32.
Le code n'entre pas sur une minute de sortie (ligne 297, `minute and exited`). Dans la lecture avec la carte, le
put de 10h20 n'existait pas : sa cible, 8 380, était à 3 points (ligne 503).

**Lisible à l'entrée** :

- Entrée dans la **zone de stops des vendeurs** (8 394 dans 8 393,5-8 400).
- Rapport 0,44.
- Prix **venu de l'intérieur de la zone** : la fenêtre s'ouvre à 8 388. C'est le même schéma que le call perdant
  du 02/12 à 15h01, une sortie de zone lue comme un « rebond ».

**Ensuite** : 8 397 à 10h36 (+3 au mieux). Stop à 10h54 (plus bas 8 379,5), puis 8 368 à 11h01.

## 3. Les gains manqués

### 3.1 Puts de 9h23, 9h26 et 9h43 écartés par R1

| Heure | Signal | Clôture | Clôture ≈ 60 min avant | R1 |
|---|---|---|---|---|
| 9h23 | rejet de 8 387-8 393,5, plus haut 8 388,5 | 8 386,5 | 8 357,5 (8h20) : +29 | bloqué (lignes 379-389) |
| 9h26 | rejet, plus haut 8 390 | 8 386 | 8 359 : +27 | bloqué |
| 9h43 | rejet, plus haut 8 389 | 8 386,5 | 8 364 : +22,5 | bloqué |

- La référence de 9h23 est 8h20 et non 8h22 : il manque deux minutes peu échangées dans les données.
- **Sans R1** (version minute), le put de 9h23 à 8 386,5 (stop 8 390,5) sort à la cible 8 371 à 9h50 : **+14,5**.
- La base vend sur la bougie 15m : put de 9h30 à 8 379,5, cible à 9h50, **+7,5**.
- **Lisible** : premier contact d'une zone notée « forte » la veille (triple sommet), avec le prix 30 points
  au-dessus de l'heure précédente. R1 ne connaît pas la force du niveau.
- **Bilan du jour pour R1** : la version minute fait +17 et la présentée +2,5. **R1 coûte 14,5 points aujourd'hui.**
  Le 02/12, il en avait évité 12,5.

### 3.2 Pourquoi la présentée fait +2,5 contre +31 pour la base et la filtrée

| Trade de la base | Net | Ce qu'a fait la présentée | Cause dans le code |
|---|---|---|---|
| call 8h30 8 362 → 8 371 | +8 | rien : rebonds de 8h19 et 8h21 bloqués par R1, et cibles à 1,5-2 points | la décision à la minute arrive à la 1re clôture au-dessus du bord, donc trop près de la cible (ligne 503) |
| call 9h15 8 379,5 → 8 387 | +6,5 | call 9h07 8 372 → 8 387, **+14** | la minute est meilleure |
| put 9h30 8 379,5 → 8 371 | +7,5 | rien (R1) | R1, partie 3.1 |
| call 10h00 8 374,5 → 8 387 | **+11,5** | rien | **pas de franchissement** : de 9h45 à 9h52, aucune clôture ≤ 8 371 (plus basse 8 371,5) ; la minute exige une clôture précédente dans la zone (ligne 319), la bougie 15m non |
| call 11h15 8 388 → 8 393,5 | **+4,5** | rien | même cause : de 10h58 à 11h01, plus basse clôture 8 372, au-dessus de 8 371 |
| call 11h30 8 396,5 → 8 385 | −12,5 | rien | partie 2.3 |
| put 11h45 8 384 → ouvert | +5,5 | put 11h38 8 386,5 → ouvert, +8 | |
| *aucun* | | put 10h20 **−13,5** ; put 11h16 **−6** | la bougie 15m lisse ces passages : la bougie de 10h15 clôture à 8 392,5, celle de 11h00 à 8 388, sans signal |

Les deux colonnes s'expliquent ainsi :

- **Base +31** : 8 + 6,5 + 7,5 + 11,5 + 4,5 − 12,5 + 5,5.
- **Présentée +2,5** : 14 − 13,5 − 6 + 8. Les +8 sont un put ouvert, valorisé au dernier cours (lignes 525-533).
- **Écart de 28,5 points**. Il se décompose ainsi :
  - gains pris par la base seule : 8h30 (+8), 9h30 (+7,5), 10h00 (+11,5), 11h15 (+4,5), soit +31,5 ;
  - perdants pris par la présentée seule : 10h20 et 11h16, soit −19,5 ;
  - en sens inverse, le call de 11h30 perdu par la base seule (−12,5) ;
  - et de meilleures entrées de la présentée à 9h07 (+7,5 de plus) et 11h38 (+2,5 de plus).
  31,5 + 19,5 − 12,5 − 7,5 − 2,5 = 28,5.

## 4. Les causes du jour

| Cause | Pertes concernées | Points |
|---|---|---|
| **Stop ou entrée dans la zone de stops des vendeurs** (8 393,5-8 400) | put 10h20 (stop 8 395,5), call 11h30 (entrée 8 396,5), call 10h33 (entrée 8 394) | −13,5 ; −12,5 ; −14,5 |
| **Rapport cible/stop faible** (≤ 1) | put 10h20 (0,96), call 11h30 (0,30), call 10h33 (0,44) | mêmes trades |
| **Fausse cassure venue du mauvais côté** : contourne R1 | put 10h20 | −13,5 |
| **Clôture à peine au-delà du bord, stop court dans la zone** | put 11h16 (1 point, stop 5) | −6 |
| **R1 aveugle au V des 15 dernières minutes** | put 11h16 | −6 |
| **Retour sur une zone qui vient de perdre** | put 11h16 (2e put, 44 min après le stop) | −6 |
| **Sortie de zone lue comme un rebond** | call 10h33 | −14,5 |
| R1 contre un premier contact de zone forte | puts 9h23, 9h26, 9h43 | manque : +14,5 (minute) |
| Franchissement exigé à la minute | rebonds du pivot à 9h50 et 11h01 | manque : +16 (base) |

Fil commun : **les quatre pertes sont toutes sur la zone 8 387-8 393,5**. Le plafond réel s'étendait
jusqu'à 8 400. La méthode traite la zone de stops et la zone de plusieurs mois comme des objets séparés, alors que
le marché les a traitées comme un seul plafond.

## 5. Remédiations, par priorité

### Fréquence des causes dans le journal (constat)

Le journal contient 55 perdants (−759). La version présentée en compte 33 (−445), dont les deux du jour. Je les ai
regroupés d'après la colonne `type_de_cause`. Les catégories sont écrites à la main et se recoupent : c'est un
ordre de grandeur, pas une statistique.

| Famille (types du journal) | Trades | Points |
|---|---|---|
| Fausse cassure (« fausse cassure », « fausse cassure, stop court », « … contre la tendance du jour », « cassure d'une borne aimant, stop court ») | **11** | −92,5 |
| Retournement raté ou stop court (« rejet ou rebond raté », « clôture à peine au-delà du bord, stop court », « rejet d'une borne aimant, stop court », « stop au ras du creux ») | **6** | −55 |
| Stop large, cible plus proche que le stop | **5** | **−111,5** |
| Retour sur une zone qui vient de perdre | **5** | −90 |
| Cassure contre la dernière heure | **4** | −70 |
| Achat dans la zone de stops | 1 | −14,5 |
| Contre la veille et la moyenne 50 | 1 | −11,5 |

### Priorité 1 : fausses cassures (11 perdants ; aujourd'hui le put de 10h20, et le call de 11h30 en base)

| Remédiation | Condition précise | Statut | Aujourd'hui |
|---|---|---|---|
| **1a. Provenance exigée aussi pour une cassure** (règle 61 étendue) | cassure vers le bas seulement si la fenêtre a ouvert au moins au bas de la zone (`o_ >= lo`) ; vers le haut, si elle a ouvert au plus au haut (`o_ <= hi`). Sinon le signal est un retournement, soumis à R1 | **candidat pour le dimanche, non testé** | le put de 10h20 était dans le champ de la condition : D4 affichait « prix venu du bas de la zone » |
| 1b. R1 appliquée aux cassures | pas de cassure contre la clôture d'il y a 60 minutes | déjà calculée pour information (règle 51) : retirait les perdants visés **et** des cassures gagnantes | non suivie |
| 1c. Cassure lente soumise à R1 | règle 63 + R1 | **r1lente**, suivie (règle 66) | **−25,5**, 6 trades : ses cassures lentes vers le haut (10h37 et 11h30) perdent 12,5 chacune |
| 1d. Pas de cassure près de l'extrême du jour | R7, R7a, R7b, R7c | suivies (règles 54-55) | identiques à la présentée (+2,5) : la cassure de 10h20 n'est pas près du plus bas du jour |
| 1e. Cassure lente | règle 63 | **lente**, suivie | +4,5, 9 trades : gains 8h23 (+10,5), 9h07 (+14), 9h29 (+10,5), 10h55 (+9), 11h41 (+5, ouvert) ; pertes 10h20 (−13,5), 10h37 (−12,5), 11h16 (−6), 11h30 (−12,5) |

### Priorité 2 : retournements ratés et stops courts (6 perdants ; aujourd'hui le put de 11h16)

| Remédiation | Condition précise | Statut | Aujourd'hui |
|---|---|---|---|
| **2a. F1 en version minute** | rejet seulement si clôture ≤ bas de zone − 2 (rebond : ≥ haut + 2), comme la ligne 475 de la version filtrée | **candidat pour le dimanche, non testé** (F1 existe seulement sur bougie 15m) | le put de 11h16 clôturait 1 point sous le bord |
| **2b. R1 aussi sur 15 minutes** | pas de rejet si la clôture est au-dessus de celle d'il y a 15 minutes de plus d'un seuil fixé d'avance (rebond : symétrique) | **candidat pour le dimanche, non testé** | à 11h16, +14 en 15 minutes (8 372 à 11h00 → 8 386 ; creux 8 368 à 11h01) quand l'heure faisait −2 |
| 2c. Stop au-delà de toute la zone | règle 66 | **stopzone**, suivie | **−2** : le put de 11h16 sort à 8 395,5 à 11h29, −10,5 au lieu de −6 (le prix monte à 8 399) |
| 2d. Volume qui sèche | règle 66 | **volsec**, suivie | **−5,5**, 2 trades : évite le put de 11h16 (49 contre 50 lots) **mais aussi** le call gagnant de 9h07 (289 contre 47 lots à l'ouverture du cash) |
| 2e. Sortie de zone venue de l'intérieur = cassure | règle 66 | **interieur**, suivie | +2,5 : le call de 9h07 devient une cassure (stop 8 357), le put de 11h38 aussi (stop 8 395,5) ; la carte de 1 an n'y est pas combinée |

### Priorité 3 : stop large, cible plus proche que le stop (5 perdants, la famille la plus chère)

| Remédiation | Condition précise | Statut | Aujourd'hui |
|---|---|---|---|
| **3a. Rapport cible/stop minimum** | pas d'entrée si (cible − entrée) < (entrée − stop), en plus des 3 points de la ligne 503 | **candidat pour le dimanche, non testé** | rapports lus à l'entrée : 10h20 0,96, 11h30 0,30 (base), 10h33 0,44 (carte). **Attention** : le call gagnant de 9h07 avait 0,70 |
| 3b. Cible minimale proportionnelle au stop (par exemple 0,5 fois le stop) | variante plus douce de 3a | **candidat pour le dimanche, non testé** | vise surtout le call de 11h30 (3,5 pour 11,5) |

### Priorité 4 : retour sur une zone qui vient de perdre (5 perdants ; aujourd'hui le put de 11h16)

| Remédiation | Condition précise | Statut | Aujourd'hui |
|---|---|---|---|
| 4a. Deux entrées au plus par zone et par jour | | déjà calculée pour information (règle 51) : retirait surtout des gagnants | sur la zone 8 387-8 393,5, les trades se suivent ainsi : perdant, perdant, gagnant |
| **4b. Pause après un stop** | après un stop sur une zone, pas de nouvelle entrée **dans le même sens** sur cette zone avant un délai fixé d'avance, hors de cette séance | **candidat pour le dimanche, non testé** | le put de 11h16 venait 44 minutes après le stop de 10h32 |
| 4c. Borne aimant | règle 63, 4 franchissements | **aimant**, suivie | +2,5, identique : 2 franchissements seulement à 11h16 |

### Priorité 5 : cassure contre la dernière heure (4 perdants)

Couverte par 1a et 1b. Le put de 10h20 était 3 points contre l'heure.

### Priorité 6 : zone de stops écrite la veille (1 perdant au journal ; aujourd'hui 3 des 4 pertes)

| Remédiation | Condition précise | Statut | Aujourd'hui |
|---|---|---|---|
| 6a. Pas d'entrée dans une zone de stops | règle 65 B | **zonestops**, suivie (sur la présentée seulement) | +2,5, identique : aucune entrée de la présentée n'était dans 8 393,5-8 400. Elle aurait visé les calls de 11h30 (base) et 10h33 (carte), qui ne sont pas dans sa version |
| **6b. Stop au-delà de la zone de stops** | stop 2 points au-delà du bord lointain de la zone de stops écrite la veille quand celle-ci touche la zone tradée (ici 8 402) ; puis appliquer 3a, ou ne pas entrer si le rapport tombe sous 1 | **candidat pour le dimanche, non testé** | stops du put de 10h20 (8 395,5) et du put de 11h16 (8 391) sous 8 402 ; plus haut avant 10h58 : 8 397 ; avant 11h54 : 8 399 |
| 6c. Zone du jour, zone de stops et zone de plusieurs mois contiguës traitées comme **un seul plafond** (8 387-8 400 ici) pour les cibles et les stops | | **candidat pour le dimanche, non testé** | la cible 8 400 du call de 11h30 était le haut du même plafond |
| 6d. Cassure d'une zone de stops dans le sens des stops | règle 66 | **cassestops**, suivie | +2,5, identique : aucune clôture ≥ 8 403 |

### Gains manqués

| Remédiation | Statut | Aujourd'hui |
|---|---|---|
| **R1 levée au premier contact d'une zone notée « forte » la veille** | **candidat pour le dimanche, non testé** | puts de 9h23, 9h26 et 9h43 ; la minute sans R1 fait +14,5 sur le premier |
| **Rebond sans franchissement de clôture** : plus bas de la fenêtre dans la zone et clôture au-delà, sans exiger la clôture précédente dans la zone, une fois par contact (comme la bougie 15m) | **candidat pour le dimanche, non testé** | rebonds du pivot de 9h50 et 11h01, pris par la base (+11,5 et +4,5) |
| Signal bloqué par la règle 35 mis en attente | **attente**, suivie (règle 66) | identique (+2,5) : aucune exclusion ce matin |
| Zones de plusieurs mois comme niveaux d'entrée | **plusieursmois**, suivie (règle 66) | officielle : identique (+2,5). Avec la carte de 1 an (hors suivi) : 6 trades, 0 net. La carte dense donne des cibles à 5-8 points et des rapports de 0,22 à 0,71 |

### Les versions d'information ce matin (toutes provisoires, séance en cours)

| Version | Trades | Net |
|---|---|---|
| Présentée, R1, R7 (toutes), aimant, r1annonce, bornes, zonestops, cassestops, interieur, attente, plusieursmois | 4 | +2,5 |
| lente | 9 | +4,5 |
| stopzone | 4 | −2 |
| volsec | 2 | −5,5 |
| milieu | 3 | −11,5 (bloque le call gagnant de 9h07, « borne au milieu du range 8 352,5-8 373,5 ») |
| r1lente | 6 | −25,5 |
| Minute (sans R1) | 5 | +17 |
| Base, filtrée | 7 | +31 |

## 6. Ordre conseillé pour le dimanche

À proposer, pas à décider. Une seule séance ne prouve rien. Le test de décembre est le test 16 : chaque calcul
demande une levée explicite de la limite (règle 29).

1. **3a, rapport cible/stop minimum** : vise la famille la plus chère du journal (−111,5) et 3 des 4 pertes du jour.
   Elle touche aussi des gagnants à faible rapport, comme le call de 9h07.
2. **1a, provenance exigée pour les cassures** : vise la famille la plus nombreuse (11). Elle ferme la porte par
   laquelle un rejet bloqué par R1 revient comme cassure.
3. **6b et 6c, stop au-delà de la zone de stops et plafond unique** : cause commune de 3 pertes ce matin et du
   perdant du 02/12 à 15h01.
4. **2a, F1 en version minute**, et **4b, pause après un stop**.
5. **Gains manqués** (R1 sur zone forte, rebond sans franchissement) : seulement après les précédentes, car elles
   ajoutent des entrées.

Les versions déjà suivies (stopzone, volsec, interieur, zonestops, lente, r1lente…) continuent sans changement
jusqu'à leur bilan.
