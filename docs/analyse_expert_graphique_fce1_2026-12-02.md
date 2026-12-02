# Analyse graphique du FCE1, mercredi 02/12/2026, 12h21-17h34 (capture de 17h33)

Lecture après coup (règle 37). Ce n'est ni un signal ni un ordre. Heures de Paris. Équivalent cash ≈ FCE1 − 10,5.

- **Données** : `data/cache/FCE1_1m.csv` (574 minutes, 8h00-17h34) et le fichier du jour
  `fce1_1m_0212_full.json` : identiques minute par minute (0 écart sur O, H, B, C).
- **Double contrôle** `scripts/lecture_fce1_jour.py --date 2026-12-02` : **CONCORDE** (plus haut 8 389 à 17h07,
  plus bas 8 215,5 à 8h19, VWAP 8 320,4, 39 bougies 15m).
- **Rejeu** : `scripts/rejeu_fce1.py 2026-12-02` relancé sans `--suivi` (relecture, rien d'enregistré).
- **Règle 29** : aucune règle ni variante nouvelle calculée. Les idées de la partie 6 sont marquées « candidat
  pour le dimanche, non testé ». Aucun appel TradingView ni IBKR.
- **Règle 62** : les zones vertes numérotées 1, 4, 5, 6, 7 (LuxAlgo) sont ignorées. Leurs étiquettes de prix
  vertes (8 311 ; 8 311,3 ; 8 311,5) aussi.
- La barre de 17h34 est en formation. La bougie 15m de 17h30 n'a que 5 minutes sur 15.

## 1. Structure de tendance

### Jambes de la journée (pivots de 12 points ou plus)

| De | À | Points | Durée | Pente | Correction suivante |
|---|---|---|---|---|---|
| 8 215,5 (8h19) | 8 283 (9h02) | +67,5 | 43 min | +94/h | −22 en 4 min (33 %) |
| 8 261 (9h06) | 8 300,5 (10h18) | +39,5 | 72 min | +33/h | −18,5 en 35 min (47 %) |
| 8 282 (10h53) | 8 346,5 (15h01) | +64,5 | 4 h 08 | +16/h | −13 en 26 min (20 %) |
| 8 333,5 (15h27) | 8 381 (16h04) | +47,5 | 37 min | +77/h | −15,5 en 31 min (33 %) |
| 8 365,5 (16h35) | 8 389 (17h07) | +23,5 | 32 min | +44/h | −17 en 18 min (72 %) |

Bilan : 8 215,5 → 8 389, **+173,5 points** dans la séance. +149,5 sur la veille (8 227 à 22h00).

### Ce qui confirme la tendance haussière

- **Creux tous montants** : 8 215,5 → 8 261 → 8 272,5 → 8 282 → 8 308 (12h21) → 8 319 (13h27) → 8 327 (14h05)
  → 8 329,5 (14h28) → 8 333,5 (15h27) → 8 365,5 (16h35) → 8 372 (17h25).
- **Sommets tous montants** : 8 283 → 8 300,5 → 8 313 → 8 325,5 → 8 336,5 → 8 346,5 → 8 381 → 8 389.
- Prix au-dessus du VWAP toute la journée depuis 9h00. À 17h34 : 54 points au-dessus (VWAP 8 320,4).
- RSI 15m entre 74 et 87 depuis 9h15 : surachat prolongé, typique d'une journée de tendance.
- Corrections courtes (20 à 47 % de la jambe précédente) jusqu'à 16h35.

### Ce qui nuance

- La pente a changé trois fois : rapide (9h), lente (10h53-15h01, +16/h), rapide (15h27-16h04, +77/h).
- **Dernière jambe faible** : 16h35-17h07, +23,5 seulement, et son nouveau sommet dépasse 8 381 de 8 points.
- La correction de 17h07-17h25 efface 72 % de cette dernière jambe. Elle reste à 31 % de l'impulsion
  15h27-17h07.

## 2. Phase 14h00-15h27 : la résistance 8 331-8 343

| Heure | Mouvement | Volume moyen / min | Volume barres vertes / rouges | Lecture |
|---|---|---|---|---|
| 12h21-14h00 | 8 308 → 8 331,5 | 42 | 2 225 / 1 149 | montée lente en escalier, cible 8 331 touchée à 14h00 |
| 14h00-14h29 | 8 336,5 (14h09) puis 8 329,5 (14h28) | 39 | 127 / 452 (14h09-14h28) | vendeurs plus actifs, mais seulement −7 points |
| 14h30-14h35 | 8 330,5 → 8 340,5 | 34 à 83 | vert seul | impulsion, déséquilibre 5m 8 332-8 337,5 |
| 14h35-14h45 | 8 340,5 → 8 335,5 | 34 | 68 / 230 | repli mou |
| 14h45-15h01 | 8 335,5 → **8 346,5** | 45 | 473 / 53 | passage du haut de zone 8 343 à 14h59-15h00 (147 lots à 15h00) |
| 15h01-15h27 | 8 346,5 → **8 333,5** | 39 | 362 / 599 | repli de −13 en 26 min |

### Absorption ou distribution ?

Lecture : **absorption (réaccumulation) plutôt que distribution.** Les indices :

- Six clôtures 1 minute sous 8 331 seulement, toutes avant 14h30 (14h03-14h05, 14h27-14h29). Aucune ensuite.
- Le repli de 15h01-15h27 ne clôture jamais sous 8 334,5. Il reste dans la zone, au-dessus de son bas 8 331.
- Volume du repli (39 lots/min) inférieur à celui de la montée qui précède (45). Pas de vente forcée.
- **Volume qui sèche au creux** : 43, 38 puis 33 lots de 15h25 à 15h27. Le creux est fait sur le plus petit
  volume du repli. Pas de capitulation, pas de climax.
- Minute de 15h27 : plus bas 8 333,5, clôture 8 336,5 au plus haut de la minute. Rejet du bas.
- Creux montant : 8 327 (14h05), 8 329,5 (14h28), 8 333,5 (15h27).

Indices contraires, réels mais faibles :

- Avalement baissier 15m de 15h00 (corps 6, mèche haute 3,5) : volume normal (1,0 fois).
- Doji et étoile filante 15m de 15h15 : volume 1,0 fois.
- RSI 15m à 87 à 14h45 : marché tendu au moment de l'entrée.

Une distribution aurait montré du volume fort sur les barres rouges et des clôtures sous 8 331. Ce n'est pas le cas.

### Pourquoi le stop du call de 15h01 a été pris au plus bas exact

- Entrée 8 345 à 15h01. Signal « rebond sur 8 331-8 343 » : bougie glissante de 15 minutes, plus bas 8 335,5
  (14h45-14h46), clôture au-dessus de 8 343.
- Stop mécanique : 2 points sous ce plus bas, soit **8 333,5**.
- 8 335,5 était le **creux le plus visible** des 15 dernières minutes. Des stops d'acheteurs s'y placent juste
  dessous (déduit, non observé).
- Le repli est descendu **2 points sous ce creux, puis s'est arrêté**. Il a pris ce paquet de stops sans
  aller chercher les suivants : bas de zone 8 331, creux 8 329,5 (14h28), creux 8 327 (14h05).
- C'est un **balayage partiel** : le creux le plus proche est cassé, la structure (creux montants) reste intacte.
- Le stop était **à l'intérieur de la zone** 8 331-8 343, donc dans son bruit normal.
- L'égalité exacte (plus bas = stop) relève en partie du hasard. Le rejeu compte le stop touché dès que le plus
  bas l'atteint. En réel, avec 33 lots échangés sur la minute, l'exécution au contact n'est pas certaine.

Ce qui était **lisible à l'entrée** et ignoré :

- Entrée au plus haut du jour, **dans la zone de stops des vendeurs écrite la veille** (« au-dessus de 8 343 et
  de 8 350 »). On achetait là où les stops des vendeurs servent de contrepartie.
- RSI 15m à 87, prix 52 points au-dessus du VWAP.

### Stop « lisible à l'entrée » hors de la zone de stops

| Repère lisible à 15h01 | Niveau |
|---|---|
| Creux de la bougie glissante (stops probables juste dessous) | 8 335,5 |
| Bas du déséquilibre 5m de 14h30 | 8 332 |
| Bas de la zone 8 331-8 343 | 8 331 |
| Creux de 14h28 | 8 329,5 |
| Creux de 14h05 (plus bas depuis l'entrée dans la zone) | 8 327 |

Un stop hors de ces paquets se plaçait **sous 8 327, vers 8 325** : stop d'environ 20 points, cible 8 400 à
55 points, rapport ≈ 2,75. Ce jour-là, il n'a pas été touché (plus bas suivant 8 333,5). C'est la description
d'un seul trade, pas une règle. Aucun résultat n'est calculé (voir partie 6).

## 3. Phase 15h27-17h07 : l'accélération de l'ouverture américaine

### Déroulé

| Heure | Fait (données 1 minute) |
|---|---|
| 15h27 | creux 8 333,5, clôture au plus haut de la minute |
| 15h30-15h31 | ouverture américaine : 108 puis 88 lots/min (2 à 3 fois le rythme de 14h-15h) |
| 15h34 | clôture 8 343 : retour sur le haut de la zone |
| 15h37 | clôture 8 345 : au-dessus de la zone |
| 15h40 | nouveau plus haut du jour 8 347 (ancien 8 346,5) ; repli tenu à 8 342 dans la minute |
| 15h42-15h44 | **8 350 franchi** (zone de stops des vendeurs écrite la veille) : 80, 78, 121 lots |
| 15h43-15h49 | 8 350 → 8 365 en 6 minutes |
| 15h49-16h04 | 8 365 → **8 381** |
| 16h04-16h35 | range 8 365,5-8 381 (étoiles filantes 15m de 16h00 et 16h15, volume 1,6 fois) |
| 16h35-17h07 | reprise 8 365,5 → **8 389** |

### Mesures de l'impulsion 15h27-16h04

| Mesure | Valeur |
|---|---|
| Points / durée | +47,5 en 37 minutes (+77/h) |
| Volume moyen | 80 lots/min (39 à 42 entre 14h et 15h27) |
| Volume barres vertes / rouges | 2 073 / 334 (environ 6 pour 1) |
| Plus grand repli depuis le plus haut courant | **5 points** (15h36 et 15h40) |
| Plus grande bougie 1 minute | 5 points seulement |
| Bougies 5m de 15h40 à 16h00 | 5 sur 5 clôturent dans la moitié haute (64 à 100 % de leur amplitude) |
| Bougies 15m | 15h30 corps 19 (1,7 fois), 15h45 corps 18,5 (2,0 fois) |

**Trous de cotation** : sur la série 1 minute, il n'y en a pas. L'écart ouverture / clôture précédente ne
dépasse jamais 1 point entre 15h27 et 17h34. Les « trous » du script (8 340,5-8 354 et 8 355,5-8 370,5 en 15m)
sont des **déséquilibres à trois bougies** : des prix traversés vite et peu échangés, pas des sauts de cotation.

Nature de l'impulsion : **flux acheteur régulier et persistant**, pas un choc d'annonce. Aucune bougie violente,
aucun repli de plus de 5 points en 37 minutes. Cause non vérifiée.

### Ce qui était lisible en direct

Pour suivre :

- Creux 15h27 tenu dans la zone, au-dessus du bas 8 331 et des creux précédents.
- Retour au-dessus de 8 343 (15h34-15h37) avec un volume double.
- Nouveau plus haut du jour (15h40), puis passage de 8 350 (15h43), la zone de stops écrite la veille.
  Le carburant (stops des vendeurs) était connu d'avance.
- Absence totale de repli après 15h40.

Contre :

- Fenêtre 15h30-15h45 exclue par la règle 35 (call de 15h38 bloqué).
- **Aucun niveau fixé entre 8 343 et 8 400** : la méthode n'a rien à acheter après 15h45. C'est voulu (niveaux
  de la veille seulement), mais la phase la plus forte de la journée (+55,5 points) passe sans trade.
- RSI 15m à 87 dès 15h45 : un lecteur prudent hésite à acheter si haut.

## 4. Phase 17h07-17h34 : sommet 8 389, fixing, range

### Faits

| Heure | Fait |
|---|---|
| 17h03-17h11 | **5 touches à 8 388,5-8 389** (17h03, 17h06, 17h07, 17h08, 17h11) : sommet plat |
| 17h07-17h25 | 8 389 → **8 372** (−17 en 18 min), volume barres rouges 1 365 contre 302 vertes |
| 15m 17h15 | **avalement baissier**, volume 3,0 fois (gonflé par l'approche de la clôture du cash) |
| 17h25-17h34 | 2 831 lots en 10 minutes, amplitude 8 372-8 379,5 seulement |
| 17h29 | 473 lots, mèche haute 3 (8 379,5) |
| 15m 17h30 | doji / étoile filante **en formation** (5 minutes sur 15) : pas lisible à 17h34 |

Le 01/12, le prix de clôture du cash s'est fait sur la minute de 17h34 (2 055 lots, 16,5 points d'amplitude).
**Le fixing du 02/12 n'est peut-être pas encore complet** sur la capture et dans les données.

### Épuisement ou simple pause ?

| Indices d'épuisement | Indices de pause |
|---|---|
| Pente divisée par 3,5 : +77/h (15h27-16h04), +22/h (16h04-17h07) | Creux montants intacts : 8 333,5 → 8 365,5 → 8 372 |
| Nouveau sommet 8 389 à seulement +8 au-dessus de 8 381 | Correction de 31 % de l'impulsion 15h27-17h07 |
| Sommet plat touché 5 fois sans dépassement | Aucune clôture sous 8 372 ; bas du range 8 365,5 non retesté |
| RSI 15m : 87 (15h45) puis 85 (17h00) pour un prix plus haut, puis 77 | Prix au-dessus de la moyenne 15m (EMA20 8 350) et du VWAP |
| Bougies 5m de 17h00 à 17h34 : clôtures dans la moitié basse (5 sur 7) | **Fort volume sans baisse** 17h25-17h34 : les ventes sont absorbées vers 8 372-8 376 |
| Correction 17h07-17h25 : 72 % de la dernière jambe | La baisse tombe dans la fenêtre du fixing, où les flux sont mécaniques |

Lecture : **pause dans une tendance très tendue, avec des signes d'essoufflement.** Aucun signe de
retournement confirmé. Le range 8 365,5-8 389 tranche :

- Sous 8 365,5 : les creux montants de l'après-midi cassent. L'impulsion de 15h27 serait remise en cause.
- Au-dessus de 8 389 : le sommet plat cède et la zone 8 400-8 420 devient l'aimant.

## 5. Niveaux à surveiller (soirée et 03/12)

Observé = vu dans les données. Déduit = zone de stops probable, non observée.

| Niveau FCE1 | ≈ cash | Rôle | Observé | Zone de stops probable (déduite) |
|---|---|---|---|---|
| **8 388,5-8 391** | ≈ 8 378-8 380,5 | résistance | plus haut du jour 8 389 ; 5 touches de 17h03 à 17h11 | au-dessus de 8 391, stops des vendeurs à découvert du fixing |
| **8 400-8 420** | ≈ 8 389,5-8 409,5 | résistance majeure | zone de plusieurs mois déjà enregistrée ; cible du call de 15h01 ; non touchée | autour de 8 400 (chiffre rond) |
| **8 365,5-8 372** | ≈ 8 355-8 361,5 | support | bas du range (8 365,5 à 16h35) ; creux du fixing 8 372 (17h25) ; volume absorbé 17h25-17h34 | sous 8 365, stops des acheteurs de l'après-midi |
| **8 343-8 354** | ≈ 8 332,5-8 343,5 | support de bascule | haut de l'ancienne résistance 8 343 ; sommet 8 346,5 (15h01) ; déséquilibre 15m 8 340,5-8 354 jamais revisité | aucune propre |
| **8 327-8 333,5** | ≈ 8 316,5-8 323 | support de structure | creux 8 333,5 (15h27), bas de zone 8 331, creux 8 329,5 (14h28) et 8 327 (14h05) | sous 8 327 ; sous ce niveau, toute la structure de l'après-midi casse |

Repère mobile, hors liste : VWAP 8 320,4 à 17h34. Aucun de ces niveaux n'est enregistré dans
`data/niveaux_cles.csv` par ce rapport.

## 6. Ce que la méthode du rejeu a fait ce jour-là

Version présentée (minute + R1 + R4) : **3 trades, 2 gagnants, +75,5 net.**

### Bien fait

- **Call de 9h01 à 8 259 → 8 331 (+71)** : cassure de 8 240-8 244 tenue 5 heures. Stop 8 238 jamais menacé
  (plus bas suivant 8 261). La cible était le niveau suivant fixé la veille, touché à 14h00.
- **R1 a écarté les puts de 14h04 et 14h28** contre la hausse de la dernière heure. La version minute sans R1
  les prend et perd les deux (−5,5 et −7).
- La résistance 8 331-8 343 et sa zone de stops « au-dessus de 8 343 et de 8 350 » étaient justes : arrêt
  d'une heure dans la zone, puis accélération dès le passage de 8 350.

### Manqué

- **Call de 15h01 (−12,5)** : entrée au plus haut du jour, dans la zone de stops des vendeurs écrite la veille,
  stop à l'intérieur de la zone, 2 points sous le creux le plus visible.
- La **version d'information « zonestops »** (règle 65 B, déjà en suivi depuis le 02/12) a écarté ce call :
  2 trades, +88 net ce jour-là. Un seul jour : aucune conclusion (règle 63, sans verdict).
- La version d'information « lente » (règle 63) affiche 4 trades, +97 net. L'outil n'affiche pas le détail de
  ses trades ; non relu ici.
- **Rien après 15h45** : aucun niveau fixé entre 8 343 et 8 400. La version « bornes du jour » (règle 65 A)
  n'ajoute aucun trade aujourd'hui (+75,5).

### Pistes (candidats pour le dimanche, non testés)

Rappel règle 29 : le test de décembre reste à choisir le dimanche 6/12 (le test 16 a été décidé en novembre). Tout calcul d'une de ces pistes demande une levée
explicite de la limite par l'utilisateur.

1. **Stop au-delà de toute la zone et du dernier creux visible**, et non 2 points sous l'extrême de la bougie
   glissante quand cet extrême est à l'intérieur de la zone. Ici : sous 8 327 au lieu de 8 333,5.
   *Candidat pour le dimanche, non testé.*
2. **Suivi de tendance sur passage d'une zone de stops écrite la veille** (ici : nouveau plus haut du jour,
   puis 8 350 franchi à 15h43). *Candidat pour le dimanche, non testé.*
3. **Volume qui sèche au creux d'un repli dans une zone** (43 → 38 → 33 lots ici) comme confirmation d'un
   rebond, plutôt que l'entrée à la première clôture au-dessus du bord. *Candidat pour le dimanche, non testé.*
4. **Prudence au fixing après un sommet plat** : sommet touché plusieurs fois, puis avalement 15m sur volume de
   clôture. R4 ne bloque déjà aucune entrée de 17h15 à 17h45 ; la piste ne concerne que la lecture.
   *Candidat pour le dimanche, non testé.*

## 7. Écarts entre la capture et les données

| Élément de la capture | Données | Verdict |
|---|---|---|
| Dernier 8 376,5, « 00:01 » | clôture de la minute 17h33 : 8 376,5 ; minute 17h34 : 8 374,5 (en formation) | conforme |
| +149,5 (+1,82 %) | 8 376,5 − 8 227 (dernier cours du 01/12 à 22h00) = 149,5 ; 1,817 % | conforme ; référence = dernier cours, pas le règlement (≈ 8 229, soit +147,5) |
| « Haut » 8 389 | plus haut du jour 8 389 à 17h07 (et 17h08) | conforme |
| « Bas » 8 308 | plus bas **de la fenêtre affichée** : 8 308 à 12h21 ; plus bas du jour 8 215,5 à 8h19 | conforme, mais l'étiquette ne donne pas le plus bas du jour |
| Ligne bleue 8 333,5 | creux 8 333,5 à 15h27 | conforme |
| Ligne rouge 8 300,5 | sommet 8 300,5 à 10h18 | conforme |
| Étiquettes vertes 8 311 ; 8 311,3 ; 8 311,5 | attachées aux zones LuxAlgo 7 et 4 | ignorées (règle 62). 8 311,3 n'est pas un prix coté (pas de 0,5) : c'est une valeur calculée |
| Bande orange 8 389-8 391 | son bas = plus haut du jour ; absente de `data/niveaux_cles.csv` | origine non vérifiée |
| Rectangle rose (≈ 16h13 → maintenant, ≈ 8 365,5-8 391) | range 8 365,5 (16h35) - 8 389 (17h07) | conforme à 2 points près en haut ; origine non vérifiée |
| Rectangle bleu vide ≈ 8 363-8 365 | juste sous le bas du range 8 365,5 | origine non vérifiée |
| « Macro Delta Volume : 24.26 % », « Delta Vol −5.x » | les données n'ont que O, H, B, C et volume, sans acheteur / vendeur | non vérifiable ; aucun signal tiré |
| Zones vertes 1, 4, 5, 6, 7 | indicateur LuxAlgo | ignorées (règle 62) |
| Bord gauche du graphique | ≈ 12h21 (échelle : 13h00 à 17h00) | conforme au plus bas 8 308 de 12h21 |

Écarts avec les textes du jour (pas avec la capture) :

- Les « trous haussiers » de `docs/analyse_fce1_2026-12-02.md` sont des déséquilibres à trois bougies. La série
  1 minute n'a pas de saut de cotation.
- L'« étoile filante de 17h30 » est une bougie 15m inachevée à 17h34. Elle n'est pas encore lisible.
- Le fixing du cash n'est peut-être pas fini dans les données (comparaison avec la minute de 17h34 du 01/12).

## 8. Mise à jour à 18h08 (capture de la journée entière) et comparaison avec /analyse-fce1

Données 1 minute jusqu'à 18h08 (1 appel TradingView), double contrôle CONCORDE : plus haut 8 389 à 17h07,
plus bas 8 215,5 à 8h19, dernier 8 360,5, VWAP de la séance 8 324,3.

Capture contre données : 8 360,5 et +133 (référence 8 227,5) concordent. « Bas 8 213,5 » est le plus bas
de la fenêtre affichée, qui commence le 01/12 au soir (8 213,5 à 21h28 le 01/12), pas celui du jour. Les
lignes bleue 8 333,5 (creux 15h27), rouge 8 300,5 (sommet 10h18) et bleue vers 8 282 (creux 10h53)
correspondent aux données. Les pourcentages (75 %, 53 %, 29,5 %, 61,2 %…) et 8 387,8 (pas un prix coté)
viennent de LuxAlgo : ignorés (règle 62).

### Ce qui a changé depuis 17h34

| Heure | Fait (données) |
|---|---|
| 17h34-17h35 | fixing : 1 235 puis 981 lots, les deux plus gros volumes de la journée ; prix 8 368-8 378 |
| 17h30 (15m) | 4 220 lots (4,8 fois), clôture 8 369,5 sous l'ouverture ; trou baissier 8 370,5-8 372 |
| 17h48 | premier passage sous 8 365 (creux de 16h35 : 8 365,5) : le support 8 365,5-8 372 cède |
| 17h45 (15m) | grande bougie rouge, clôture 8 364 au plus bas, mais 0,4 fois le volume |
| 18h04 | plus bas 8 358,5, sur 21 lots par minute (séance « peu échangée » après 17h35, règle 35) |

- **Premier creux plus bas de l'après-midi** (8 358,5 sous 8 365,5) après le sommet plat 8 389 touché cinq
  fois : la structure courte (1 minute à 15 minutes) a changé de sens. La tendance du jour tient encore :
  prix au-dessus de la moyenne exponentielle 20 en 15 minutes (8 351,9), du creux de 15h27 (8 333,5) et loin
  au-dessus du VWAP (8 324,3). RSI 15m redescendu de 85 à 63 : la surchauffe se résorbe.
- La baisse remplit le déséquilibre haussier de 15h45 (8 355,5-8 370,5) : le prix est dedans, à 3 points
  de son bas. Sous 8 355,5 vient celui de 15h30 (8 340,5-8 354), puis la zone 8 343-8 354.
- Volume très faible pendant la baisse : pas de vendeurs pressés, plutôt des acheteurs absents. Une
  baisse sur volume faible confirme mal un retournement (constat, pas un signal).

Niveaux mis à jour pour la soirée et le 03/12 (observé / déduit) :

| Niveau FCE1 (≈ cash) | Rôle | Zone de stops probable (déduite) |
|---|---|---|
| 8 388,5-8 391 (≈ 8 378-8 380) | résistance, sommet plat touché 5 fois | au-dessus de 8 391 |
| 8 365-8 372 (≈ 8 355-8 362) | ancien support cassé à 17h48, devient résistance | au-dessus de 8 372 |
| 8 340,5-8 355,5 (≈ 8 330-8 345) | support : bas du déséquilibre 15h45 et déséquilibre 15h30 | sous 8 340 |
| 8 327-8 333,5 (≈ 8 317-8 323) | support : creux de 15h27, base de l'après-midi | sous 8 327 |

### Comparaison avec /analyse-fce1 (rejeu causal, version minute + R1 + R4)

Rejeu relancé à 18h08 : **aucun changement depuis 17h34**, 3 trades, +75,5 net, aucune position.

| Point | Lecture graphique | /analyse-fce1 (règle) | Écart |
|---|---|---|---|
| Matin (8h33, 9h01) | rebond sur le pivot, puis cassure 8 240-8 244 à l'ouverture | 2 calls, +17 et +71 | concordent |
| 14h00-15h27 | absorption dans 8 331-8 343 | puts 14h04 et 14h28 écartés (R1), call 15h01 | concordent sur le sens ; la règle achète à 8 345 dans la zone de stops des vendeurs |
| Call 15h01 | stop dans la zone, pris au plus bas exact | −12,5 | la lecture voyait le stop sous 8 327 ; la version « zone de stops » (info) l'évite : +88 |
| 15h43, passage de 8 350 | accélération lisible (+47,5 en 37 min) | rien : aucun niveau fixé au-dessus de 8 343 | manque principal du jour |
| 17h07-17h35 | sommet plat, fixing | rien (R4 jusqu'à 17h45) | concordent |
| 17h48, cassure de 8 365 | premier creux plus bas | rien : 8 365 est un niveau du jour, la règle n'utilise que ceux de la veille | la version « bornes du jour » (info) ne la prend pas non plus |

Classement des versions d'information (règles 55, 63, 65, sans verdict) : zonestops +88, lente +83,
présentée +75,5 (aimant, r1annonce, bornes, milieu identiques), versions R7 +4,5. Un seul jour : aucune
conclusion (règle 29).

## 9. Pourquoi des perdants et des trades non pris

Relecture des trades existants (règle 29) : aucune règle ni variante nouvelle calculée.

- **Rejeu** : `python3 -W ignore scripts/rejeu_fce1.py 2026-12-02` relancé sur les données jusqu'à 18h08
  (608 minutes), sans `--suivi`.
- **Détail des versions d'information** : le script les calcule sans afficher leurs trades. Je les ai lus en
  important le module tel quel depuis le scratchpad (`rejeu_detail.py`, appel de `simulate(..., verbose=True)`),
  sans rien modifier dans `scripts/`.
- **Numéros de ligne** : ceux de `scripts/rejeu_fce1.py`.
- **Niveaux du jour** (fixés le 01/12 à 22h22) : 8 171-8 178, 8 197-8 203, 8 213-8 221 (pivot), 8 240-8 244 et
  8 331-8 343. Zones de stops lues par la version B : 8 244-8 250, 8 184-8 192, 8 170-8 171,5 et 8 343-8 350.
  Zones de plusieurs mois (cibles seulement) : dont 8 400-8 420.

### 9.1 Le perdant : call de 15h01 à 8 345, stop 8 333,5 (−12,5 net)

**Ce qui s'est passé.** À la clôture de la minute 15h00 (affichée 15h01), le cours finit à 8 345. La bougie
glissante de 15 minutes (14h46-15h00) a un plus bas de 8 335,5 et s'ouvre à 8 336. La minute précédente avait
clôturé à 8 343.

**La condition qui a donné l'entrée (lignes 285-286, « rebond »).** Elle a quatre parties :

- plus bas de la fenêtre ≤ haut de zone : 8 335,5 ≤ 8 343 ;
- clôture > haut de zone : 8 345 > 8 343 ;
- clôture précédente ≤ haut de zone : 8 343 ≤ 8 343 (égalité) ;
- ouverture de la fenêtre ≥ bas de zone (règle 61) : 8 336 ≥ 8 331.

R1 laisse passer ce call (lignes 312-314) : le cours est au-dessus de sa clôture d'il y a 60 minutes
(8 345 contre 8 331), donc dans le sens de la dernière heure.

**Pourquoi « rebond » et pas « cassure ».** La cassure (ligne 287) demande une clôture ≥ haut + 3, soit 8 346.
Le cours a clôturé à 8 345 : **il manquait 0,5 point**. Le code ne regarde pas le rôle de la zone. Une
résistance de la veille sert donc de support de « rebond », alors que le prix sort par le haut d'une zone où il
était resté une heure.

**Pourquoi ce stop.** Un rebond met son stop 2 points sous le plus bas de la fenêtre (ligne 286, MARGIN = 2) :
8 335,5 − 2 = **8 333,5**, à l'intérieur de la zone. Une cassure l'aurait mis 2 points sous le bas de la zone
(ligne 288) : 8 331 − 2 = 8 329. Quand plusieurs signaux existent, le code garde le dernier de la liste
(ligne 384, `cands[-1]`), et la cassure est ajoutée après le rebond. Avec une clôture à 8 346, le stop aurait
donc été 8 329.

**La cible.** Aucune zone du jour au-dessus de 8 343. La cible est la première zone de plusieurs mois,
8 400 (lignes 411-414), à 55 points.

**La sortie.** Le plus bas de 15h27 vaut 8 333,5. Le stop est touché à l'égalité (ligne 229 : `Low <= stop`).

**Lisible à l'entrée** :

- entrée dans la zone de stops des vendeurs écrite la veille (8 343-8 350) ;
- entrée au plus haut du jour ;
- stop à l'intérieur de la zone, 2 points sous le creux le plus visible ;
- RSI 15m à 87.

**Su seulement après** : le repli s'arrête au point exact du stop, juste avant l'ouverture américaine.

**Ensuite** : 8 389 à 17h07 (+44 au-dessus de l'entrée, +55,5 au-dessus du stop), puis 8 360,5 à 18h08
(+15,5 au-dessus de l'entrée).

**Confirmation par une version déjà suivie.** La version « lente » (règle 63) prend à 15h02 un call de
« cassure lente » à 8 346 avec le stop de type cassure, 8 329. Il n'est pas touché (plus bas suivant 8 333,5).
Ce sont des résultats d'une version existante, pas d'un calcul nouveau.

### 9.2 Puts de 14h04 et 14h28 écartés par R1 : bonne exclusion ce jour-là

| Heure | Signal (lignes 283-284) | Clôture | Clôture 60 min avant | R1 (lignes 312-320) | Sans R1 (version minute) |
|---|---|---|---|---|---|
| 14h04 | rejet de 8 331-8 343, plus haut 8 332,5 | 8 330 | 8 316 (13h03) : +14 | bloqué, contre la dernière heure | put 8 330, stop 8 334,5, pris à 14h08 : **−5,5** |
| 14h28 | rejet de 8 331-8 343, plus haut 8 334,5 | 8 330,5 | 8 321,5 (13h27) : +9 | bloqué | put 8 330,5, stop 8 336,5, pris à 14h33 : **−7** |

- **Lisible à l'entrée** : oui. Le cours monte depuis 8h19 et les deux puts parient contre la tendance.
- **Ensuite** : 8 346,5 à 15h01, soit +16 au-dessus des entrées.
- **Bilan** : R1 évite 12,5 points de pertes. Même rôle pour le filtre F1 de la version filtrée (put de 14h30,
  clôture 8 330,5 à moins de 2 points du bord, ligne 391). La base, sans R1 ni F1, le prend et perd 7.
- **Limite** : R1 ne touche que les retournements (ligne 314, `cd[3] == "ret"`). La version « lente » prend à
  14h05 un **put de cassure lente** à 8 327,5 (stop 8 345), qui échappe à R1 et perd **18,5** à 15h00.

### 9.3 Call de 15h38 écarté (règle 35, correction D3)

- **Signal à la clôture de 15h37 (affichée 15h38)** : rebond sur 8 331-8 343. Plus bas de la fenêtre 8 333,5
  (creux de 15h27), clôture 8 345, clôture précédente 8 342,5, ouverture de la fenêtre 8 338,5. Stop prévu
  8 331,5, cible 8 400.
- **Blocage** : lignes 271-272 et 303-308, exclusion 15h30-15h45 (règle 35, appliquée au rejeu par la règle 64).
- **Lisible à l'entrée** : oui, c'est une règle horaire connue d'avance. L'ouverture américaine a été ordonnée
  ce jour-là : bougies 1 minute de 5 points au plus, mais volume double.
- **Ensuite** : stop jamais menacé (plus bas suivant 8 342 à 15h40). 8 389 à 17h07, soit +44. 8 360,5 à 18h08,
  soit +15,5. Cible 8 400 non atteinte.
- **Pourquoi aucune entrée plus tard** : un signal exige que la clôture de la minute **franchisse** le bord
  (lignes 285-289 : clôture précédente ≤ 8 343). Après 15h45, aucune clôture ne revient sous 8 343. Le signal
  bloqué ne réapparaît donc jamais.
- **Même cause en version base** : la cassure de la bougie 15m clôturée à 15h45 est bloquée par la même
  exclusion. La borne 15h45 est incluse (`<= "15:45"`, ligne 271).

### 9.4 Accélération de 15h43 (passage de 8 350) : rien

Cinq raisons se cumulent :

1. **Aucune zone entre 8 343 et 8 400.** Les zones sont les lignes « jour » de `data/niveaux_cles.csv` fixées
   avant 8h00 (lignes 127-131). La plus haute est 8 331-8 343.
2. **La zone de stops 8 343-8 350 ne sert jamais de signal.** Elle n'est lue que pour bloquer une entrée
   (version B, ligne 333).
3. **La zone 8 400-8 420 ne sert que de cible** (lignes 134 et 413-414), jamais de borne d'entrée.
4. **Pas de nouvelle cassure de 8 331-8 343.** Après 15h37, aucune clôture n'est ≤ 8 343 avant la minute de
   signal. La version « lente » n'y trouve rien non plus : il lui faut une clôture ≤ bord dans les 5 minutes
   précédentes.
5. **Pas de niveau découvert en séance** (règle 37). La version « bornes » (règle 65 A) ne voit aucun sommet ni
   creux égal à 2 points près : les sommets 15m sont 8 300,5, 8 381 et 8 389, les creux 8 282, 8 333,5 et
   8 365,5.

- **Lisible en direct** : nouveau plus haut du jour à 15h40, passage de la zone de stops écrite la veille à
  15h43.
- **Ensuite** : 8 352,5 (15h43) → 8 389 (17h07), soit +36,5.

### 9.5 Passage sous 8 365 à 17h48 et baisse à 8 358,5 : rien

- **Faits** : première clôture sous 8 365,5 à 17h48 (8 364,5, 17 lots). Plus bas 8 358,5 à 18h04
  (−6 depuis 8 364,5), sur 7 à 67 lots par minute (« peu échangé », règle 35).
- **Pourquoi rien** : 8 365,5 est le creux de 16h35, un niveau né pendant la séance. La version présentée n'en
  utilise jamais (règle 37 ; ligne 128 pour les niveaux enregistrés après 8h00).
- La version « bornes » ne le voit pas : 8 365,5 est un creux isolé, sans creux égal à 2 points près
  (`day_bornes` vide à 17h48).
- R4 (17h15-17h45) ne joue pas : 17h48 est en dehors.
- Un put de cassure aurait eu une cible : le haut de 8 331-8 343, soit 8 343.
- **Lisible** : oui, c'est la cassure du bas du range. Mais le volume était très faible.
- **Ensuite** : −6 seulement à 18h08. Mouvement mince.

### 9.6 Les écarts entre versions (trades identifiés)

| Version | Trades (entrée → sortie, net) | Total net | Ce qui la distingue |
|---|---|---|---|
| **Présentée** (minute + R1 + R4) | call 8h33 8 222 → 8 240 (+17) ; call 9h01 8 259 → 8 331 (+71) ; call 15h01 8 345 → 8 333,5 (−12,5) | **+75,5** | référence |
| Minute seule | les 3 ci-dessus + put 14h04 (−5,5) + put 14h28 (−7) | +63 | sans R1 : les deux puts contre la tendance |
| Minute + R1 | identique à la présentée | +75,5 | R4 sans effet ce jour-là (aucun signal 17h15-17h45) |
| Base (15m) | call 8h45 8 226 → 8 240 (+13) ; call 9h15 8 278 → 8 331 (+52, stop 40) ; put 14h30 8 330,5 → 8 336,5 (−7) | +58 | décision toutes les 15 min : entrées plus tardives, donc plus chères |
| Filtrée (15m + F1) | calls 8h45 (+13) et 9h15 (+52) ; put 14h30 bloqué par F1 | +65 | F1 évite le put |
| **R7, R7a, R7b, R7c** (avec ou sans R4) | call 8h33 (+17) ; call 15h01 (−12,5) | **+4,5** | la cassure de 9h01 est bloquée (lignes 362-379) |
| **lente** (règle 63) | 8h33 (+17) ; 9h01 (+71) ; **put 14h05** 8 327,5 → 8 345 (−18,5) ; **call 15h02** 8 346, stop 8 329, ouvert (+13,5 à 18h08) | **+83, provisoire** | un put et un call de plus (cassures lentes) ; le call de 15h01 n'existe pas, la position étant prise par le put |
| **zonestops** (règle 65 B) | 8h33 (+17) ; 9h01 (+71) | **+88** | calls de 15h01 et 15h07 bloqués (prix dans 8 343-8 350, ligne 333) ; 15h38 bloqué par la règle 35 |
| aimant, r1annonce, bornes, milieu | identiques à la présentée | +75,5 | aucune borne franchie 4 fois ; aucune annonce fournie ; aucun sommet ou creux égal ; aucune borne au milieu du range |

**Pourquoi R7 est si bas.** À 9h01, la cassure de 8 240-8 244 clôture à 8 259 :

- au-delà du plus haut du jour précédent la minute (« extrême du jour » : R7, R7a, R7c) ;
- sur une borne jamais franchie avant (« premier passage » : R7, R7b, R7c).

Toutes les variantes la bloquent. Aucune autre entrée n'est possible ensuite : le cours ne revient jamais sous
8 244 (plus bas suivant 8 261), donc la condition de franchissement (ligne 287) ne se représente pas. R7 retire
le meilleur trade du jour (+71). Ce jour-là, la règle visait exactement le type de cassure qui a fonctionné.

**Lente : de +97 à 17h34 à +83 à 18h08.** Son call de 15h02 est toujours ouvert. Le script le valorise au
dernier cours connu (lignes 437-442) : 8 374,5 à 17h34, 8 360,5 à 18h08. Le chiffre restera provisoire
jusqu'à 22h00. Il remplace le « +97, non relu » de la partie 6.

### 9.7 Autres occasions visibles et raison de l'absence de trade

| Moment | Ce qu'on voit | Raison dans le code |
|---|---|---|
| 9h06 creux 8 261 ; 10h18 sommet 8 300,5 ; 10h53 creux 8 282 ; 12h11 sommet 8 313 | pauses de la tendance | une position à la fois (ligne 265, `if pos`) : le call de 9h01 est ouvert jusqu'à 14h00 ; de plus, aucune zone du jour entre 8 244 et 8 331 (8 300 n'est pas enregistré) |
| 15h07 | nouveau rebond sur 8 331-8 343 | présentée : call de 15h01 encore ouvert ; zonestops : bloqué (prix dans 8 343-8 350) |
| 15h27 creux 8 333,5 dans la zone | le vrai creux du repli | le signal de rebond n'arrive qu'à 15h38 (première clôture au-dessus de 8 343 après le creux) : bloqué par la règle 35 |
| 16h04 sommet 8 381 ; 16h35 creux 8 365,5 | range 8 365,5-8 381 | aucune zone ; niveaux de séance exclus (règle 37) |
| 17h07 sommet plat 8 389 (5 touches) | possible rejet sous 8 400 | 8 400-8 420 sert seulement de cible ; aucune zone du jour ; R4 aurait bloqué de 17h15 à 17h45 |

### 9.8 Synthèse : causes classées, 02/12 seulement

Les « points manqués » mesurent le mouvement du marché, pas le résultat d'un trade : aucune variante n'est
calculée. Version présentée : +75,5 net.

| Rang | Cause | Cas | Effet ce jour-là |
|---|---|---|---|
| 1 | **Niveaux absents** au-dessus de 8 343 (niveaux de la veille seulement, règle 37 ; zone de plusieurs mois réduite au rôle de cible) | 15h43-17h07 ; 17h07 ; 17h48 | mouvement non joué : +36,5 (8 352,5 → 8 389) ; −6 à 17h48 |
| 2 | **Exclusion horaire** 15h30-15h45 (règle 35, D3), avec un signal qui exige un franchissement dans la minute même | call 15h38 | mouvement non joué : +44 au plus haut, +15,5 à 18h08 (cible 8 400 non atteinte) |
| 3 | **Stop placé dans la zone** : signal classé « rebond » au lieu de « cassure » pour 0,5 point (lignes 284-288 et 384) | call 15h01 | **−12,5 net réalisé** ; la cassure lente du même moment, stop 8 329, tient |
| 4 | **Entrée dans la zone de stops écrite la veille** (même trade) | call 15h01 | même −12,5 ; la version zonestops (déjà suivie) l'évite : +88 |
| 5 | **R1** (bonne exclusion) | puts 14h04 et 14h28 | **+12,5 évités** |
| 6 | **R7** (versions de comparaison) | cassure 9h01 bloquée | −71 par rapport à la présentée |
| 7 | **Cassure lente non filtrée par R1** (version d'information) | put 14h05 | −18,5 dans cette version |

Un seul jour, avec des trades liés entre eux (même zone 8 331-8 343) : **aucune conclusion statistique**
(règle 29).

### 9.9 Pistes

Rappel : chacune serait un nouveau test (règle 29). Le test de décembre reste à choisir le dimanche 6/12 ; une levée explicite
serait nécessaire.

1. **Sortie d'une zone par le côté opposé, venue de l'intérieur** : traiter le signal comme une cassure (stop
   sous le bas de la zone), et non comme un rebond, quand le prix est resté dans la zone toute la fenêtre.
   Aujourd'hui, 0,5 point a choisi le stop. *Candidat pour le dimanche, non testé.*
2. **Signal en attente après une exclusion horaire** : si la condition (clôture au-delà du bord) est toujours
   vraie à la première minute permise (15h46), entrer ou non selon une règle écrite d'avance. Aujourd'hui, le
   franchissement exigé dans la minute même efface le signal pour toute la séance. *Candidat pour le
   dimanche, non testé.*
3. **Zone de stops écrite la veille utilisée comme borne de cassure** (passage de 8 350 à 15h43), et pas
   seulement comme filtre. *Candidat pour le dimanche, non testé.*
4. **Zone de plusieurs mois utilisable comme borne** (rejet ou cassure) quand aucune zone du jour n'existe dans
   le sens du prix. *Candidat pour le dimanche, non testé.*
5. **R1 étendue aux cassures lentes** de la version « lente » (put de 14h05). La règle 51 a déjà rejeté R1 pour
   les cassures ordinaires : à ne reproposer qu'avec cette réserve. *Candidat pour le dimanche, non testé.*

La piste 1 rejoint l'idée du stop « hors zone » de la partie 6 (piste 1). La version zonestops (règle 65 B)
couvre déjà le cas 4 de la synthèse et reste en suivi, sans verdict.

## 10. Pistes mises en place (règle 66, décision de l'utilisateur du 02/12 au soir)

Limite levée : les sept pistes calculables sont des versions d'information du rejeu, suivies en avant dès le 03/12
(`minute_r1_r4_stopzone`, `cassestops`, `volsec`, `interieur`, `attente`, `plusieursmois`, `r1lente`) ; la prudence au
fixing reste une lecture (skill). Résultat du 02/12, **dans l'échantillon** (les pistes viennent de cette séance :
flatteur, non compté, non enregistré), données jusqu'à 18h08, positions ouvertes évaluées à 8 360,5 :

| Version | Trades | Net | Différence avec la présentée (+75,5) |
|---|---|---|---|
| stopzone | 3 | +102,5 | call 15h01 gardé (stop 8 329 au lieu de 8 333,5), ouvert, +14,5 |
| volsec | 2 | +88 | calls 15h01 et 15h07 bloqués (volume 47 et 50 contre 36 et 42 lots par minute) |
| interieur | 4 | +86,5 | put 14h28 pris (−15,5) car il n'est plus soumis à R1 ; call 15h07 gardé, ouvert, +14 |
| attente | 4 | +80 | même perte de 15h01, puis call 15h46 à 8 355 (signal de 15h38), ouvert, +4,5 |
| cassestops | 3 | +75,5 | même résultat : 8 350 est passé en deux minutes (clôtures 8 349,5 à 15h43, 8 352,5 à 15h44, 8 355 à 15h45), jamais de ≤ 8 350 à ≥ 8 353 en une minute, et dans la plage exclue 15h30-15h45 |
| r1lente | 3 | +75,5 | la cassure lente de 15h41 est bloquée par la règle 35 |
| plusieursmois | 4 | +73,5 | le call de 8h33 sort à 8 230 (zone 8 200-8 230) puis un second call jusqu'à 8 240 |
