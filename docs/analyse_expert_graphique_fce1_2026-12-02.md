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
