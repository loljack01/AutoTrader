# Analyse FCE1 du 04/12/2026 (vendredi)

Lecture après coup (règle 37) : pas un signal, pas un ordre. Seul le swing est joué en argent réel.
Équivalent cash : écart FCE1 - cash du dernier jour connu, −10,5 points.

## Contexte de la nuit (vérifié, Stocktwits 04/12 7h51 Paris et titres Reuters du 03/12)

- Future Nasdaq-100 −1,7 % à 5h26 Paris, −2,2 % à 8h38 ; S&P 500 −0,85 %, Dow −0,35 %. Le CAC future tient (+0,13 % à 8h38).
- Cause : avertissement de la NSA (jeudi 03/12) sur des « découvertes récentes » menaçant les systèmes de chiffrement (ordinateurs quantiques), puis appel commun d'Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI et Oracle à passer plus vite aux normes post-quantiques du NIST. Vente massive des cryptomonnaies (bitcoin au plus bas depuis deux ans ; Strategy, Coinbase en forte baisse), valeurs de cybersécurité +13 % (Zscaler, CrowdStrike, Palo Alto).
- S'y ajoutent l'audition de Jensen Huang (Nvidia) au Sénat et l'attente des emplois US de 14h30 ; la Fed est attendue en hausse de taux la semaine prochaine.
- Bloomberg (03/12, titres et extraits via la recherche) : bitcoin jusqu'à −14 % jeudi, sous 52 000 $ ; Treasuries et Bund
  recherchés (valeurs refuges) ; SOX +3,9 % emmené par Lattice Semiconductor +18 % (puces de chiffrement anti-quantique) ;
  baisse du matin aussi liée à un article sur OpenAI en retard sur ses objectifs de revenus internes. Le Nasdaq-100 a
  pourtant clôturé en hausse de 0,9 % ; la baisse des futures est venue la nuit.
- L'écart future - cash du Nasdaq (−570 points le matin) vient de cette baisse de nuit, pas d'une erreur de données.

## Niveaux du jour (fixés le 03/12 à 22h26, règle 37)

| Zone FCE1 | ≈ cash | Rôle | Zone de stops probable |
|---|---|---|---|
| 8 387-8 399 | 8 376,5-8 388,5 | résistance forte (plafond) | 8 400-8 402 (au-dessus) |
| 8 376-8 384 | 8 365,5-8 373,5 | pivot | pas de zone de stops |
| 8 364,5-8 370,5 | 8 354-8 360 | support fort | 8 360-8 364 (en dessous) |
| 8 352,5-8 356,5 | 8 342-8 346 | support | 8 350-8 352 (en dessous) |

## Suivi en direct minute par minute, 8h00-8h34

Demande de l'utilisateur à 8h04 : « Exécute /analyse-fce1 minute par minute pendant 30 minutes »
(choix « En direct chaque minute »), puis « Indique aussi le tableau des achats puts et calls ».
Une mise à jour toutes les 1 à 2 minutes, chacune avec 1 appel TradingView de 5 barres 1m ingérées
dans le cache, puis le rejeu causal `scripts/rejeu_fce1.py` sur les barres closes.

### La séance réelle

- Ouverture 8 369, plus bas **8 360,5 à 8h00** : la première minute perce le support 8 364,5-8 370,5
  et entre dans sa zone de stops (8 360-8 364), puis clôture à 8 370,5, dans le support (gros volume, 311).
- Montée de 8h01 à 8h08 : traversée du pivot, plus haut **8 391,5 à 8h08** dans le plafond 8 387-8 399.
- Rejet du plafond : retour dans le pivot dès 8h10, creux à 8 376,5 (8h14), 8 376 (8h22) puis 8 378,5 (8h31),
  tous sur le bas du pivot ; sommets à 8 386 (8h20 et 8h26) sous le plafond.
- De 8h10 à 8h34, le cours reste entre 8 376 et 8 386 : une boucle de 10 points dans le pivot, volume faible
  (6 à 30 contrats par minute sauf 8h14, 8h18 et 8h23). Dernier cours 8 385,5 à 8h34.

### Journal minute par minute

| Minute | Ouv. | Haut | Bas | Clôt. | Vol. | Clôture par rapport aux niveaux |
|---|---|---|---|---|---|---|
| 08h00 | 8 369 | 8 374 | 8 360,5 | 8 370,5 | 311 | support 8 364,5-8 370,5 |
| 08h01 | 8 371 | 8 376,5 | 8 369,5 | 8 376,5 | 111 | pivot 8 376-8 384 |
| 08h02 | 8 376,5 | 8 376,5 | 8 373 | 8 375,5 | 65 | entre support et pivot |
| 08h03 | 8 374,5 | 8 377 | 8 374,5 | 8 376 | 53 | pivot 8 376-8 384 |
| 08h04 | 8 376 | 8 381,5 | 8 376 | 8 381,5 | 56 | pivot 8 376-8 384 |
| 08h05 | 8 380 | 8 381 | 8 375 | 8 378 | 47 | pivot 8 376-8 384 |
| 08h06 | 8 379 | 8 385,5 | 8 378,5 | 8 385,5 | 33 | entre pivot et plafond |
| 08h07 | 8 386 | 8 386,5 | 8 384,5 | 8 386,5 | 44 | entre pivot et plafond |
| 08h08 | 8 387 | 8 391,5 | 8 387 | 8 390,5 | 32 | plafond 8 387-8 399 |
| 08h09 | 8 389,5 | 8 391 | 8 387,5 | 8 387,5 | 16 | plafond 8 387-8 399 |
| 08h10 | 8 388 | 8 389,5 | 8 382 | 8 383 | 34 | pivot 8 376-8 384 |
| 08h11 | 8 383,5 | 8 386 | 8 383,5 | 8 385 | 26 | entre pivot et plafond |
| 08h12 | 8 385 | 8 385 | 8 383,5 | 8 384 | 28 | pivot 8 376-8 384 |
| 08h13 | 8 383 | 8 383 | 8 380 | 8 381 | 24 | pivot 8 376-8 384 |
| 08h14 | 8 379,5 | 8 380,5 | 8 376,5 | 8 378,5 | 107 | pivot 8 376-8 384 |
| 08h15 | 8 380 | 8 383,5 | 8 380 | 8 382,5 | 21 | pivot 8 376-8 384 |
| 08h16 | 8 382 | 8 382 | 8 381,5 | 8 382 | 11 | pivot 8 376-8 384 |
| 08h17 | 8 381,5 | 8 383,5 | 8 381 | 8 381,5 | 14 | pivot 8 376-8 384 |
| 08h18 | 8 381,5 | 8 381,5 | 8 378,5 | 8 380 | 74 | pivot 8 376-8 384 |
| 08h19 | 8 381 | 8 384 | 8 381 | 8 382,5 | 17 | pivot 8 376-8 384 |
| 08h20 | 8 383,5 | 8 386 | 8 382,5 | 8 382,5 | 26 | pivot 8 376-8 384 |
| 08h21 | 8 383,5 | 8 383,5 | 8 380 | 8 380,5 | 27 | pivot 8 376-8 384 |
| 08h22 | 8 380,5 | 8 380,5 | 8 376 | 8 376,5 | 21 | pivot 8 376-8 384 |
| 08h23 | 8 378 | 8 380 | 8 378 | 8 380 | 61 | pivot 8 376-8 384 |
| 08h24 | 8 381,5 | 8 381,5 | 8 381 | 8 381 | 8 | pivot 8 376-8 384 |
| 08h25 | 8 381 | 8 383,5 | 8 380 | 8 380 | 17 | pivot 8 376-8 384 |
| 08h26 | 8 381,5 | 8 386 | 8 381 | 8 386 | 30 | entre pivot et plafond |
| 08h27 | 8 385 | 8 385 | 8 384,5 | 8 385 | 7 | entre pivot et plafond |
| 08h28 | 8 386,5 | 8 386,5 | 8 383,5 | 8 383,5 | 15 | pivot 8 376-8 384 |
| 08h29 | 8 383 | 8 383 | 8 381,5 | 8 381,5 | 8 | pivot 8 376-8 384 |
| 08h30 | 8 381,5 | 8 382 | 8 380,5 | 8 380,5 | 20 | pivot 8 376-8 384 |
| 08h31 | 8 381,5 | 8 381,5 | 8 378,5 | 8 380 | 6 | pivot 8 376-8 384 |
| 08h32 | 8 380 | 8 382,5 | 8 380 | 8 382,5 | 6 | pivot 8 376-8 384 |
| 08h33 | 8 382 | 8 382,5 | 8 382 | 8 382,5 | 9 | pivot 8 376-8 384 |
| 08h34 | 8 383 | 8 385,5 | 8 383 | 8 385,5 | 19 | entre pivot et plafond |

### Tableau des achats et ventes, 8h00-8h34

| Heure | Ordre | CALL | PUT | Niveau FCE1 (≈ cash, −10,5) | Raison | Résultat |
|---|---|---|---|---|---|---|
| | | | | | *Aucune entrée dans aucune version* | |
| *8h15* | *Vente (base, filtrée)* | | *put* | *8 387-8 399 (≈ 8 376,5-8 388,5)* | *Rejet du plafond, plus haut 8 391,5* | *Écartée : cible 8 376 à 2,5 points (3 au minimum). Le marché est bien descendu à 8 376 à 8h22* |
| *8h27* | *Achat (minute + R1 + R4)* | *call* | | *8 376-8 384 (≈ 8 365,5-8 373,5)* | *Rebond sur le bas du pivot, plus bas 8 376* | *Écartée : cible 8 387 à 1 point. Le marché a plafonné à 8 386 puis 8 386,5 (8h35)* |

Hors fenêtre : à 8h35, sur une barre encore en formation, le rejeu signalait le même call de rebond sur
le pivot, écarté lui aussi (cible 8 387 à 1,5 point).

### Bilan des 30 minutes

- Base 0 trade, filtrée 0 trade, **minute + R1 + R4 (version présentée) 0 trade** : 0 point.
- Les deux occasions venaient d'un même défaut de place : le pivot 8 376-8 384 est collé au plafond
  (3 points d'écart) et à 5,5 points du support. Entre ces zones, aucune cible ne dépassait 3 points,
  donc la règle « pas de trade si la cible est à 3 points ou moins » a tout écarté. C'est un constat, pas un filtre nouveau (règle 29).
- Ce qui reste à voir : une sortie du pivot par le haut (clôture minute au-dessus de 8 399, cible suivante
  la zone 8 400-8 420) ou par le bas (sous 8 364,5, cible 8 352,5-8 356,5).
- Coût : environ 16 appels TradingView depuis le début de la journée (1 par mise à jour du suivi).

## Mise à jour de 9h10 (/analyse-fce1)

Données : 1 appel 1m (69 minutes, 8h00-9h09, la dernière barre peut être en formation), double contrôle **CONCORDE**
(plus haut 8 392,5 à 9h00, plus bas 8 356,5 à 9h09, VWAP 8 376,8). Équivalent cash : −10,5 (FCE1 8 376 à 17h34-17h35
le 03/12 contre la clôture du CAC 8 365,59).

### Actualités (règle 68)

| Heure de Paris | Source | Information | Statut |
|---|---|---|---|
| jeudi 03/12 | Bloomberg | Bitcoin jusqu'à −14 % (sous 52 000 $) sur la crainte d'une IA qui casse le chiffrement ; obligations refuges ; SOX +3,9 % | titres et extraits |
| 05h26 → 08h38 | Stocktwits | Future Nasdaq-100 −1,7 % puis −2,2 % (alerte NSA sur le chiffrement, audition de J. Huang) | vérifiée |
| jeudi 03/12 | Stocktwits (propos de Trump) | Trump dit que K. Warsh (Fed) lui annonce de « fortes » créations d'emplois ; hausse de taux de la Fed attendue la semaine prochaine | vérifiée |
| 08h04 | AFP | « La Bourse de Paris attendue sans élan à l'ouverture » | titre seulement |
| 09h04 | AFP | « Les Bourses européennes ouvrent sans élan : Paris +0,13 %, Francfort −0,35 %, Londres +0,23 % » | titre seulement |
| 14h30 / 16h00 | calendrier | Emplois US (prévision 90 k, précédent 165 k), chômage 4,1 % ; Michigan 53 | à venir |

La chute de 9h00-9h09 commence avec l'ouverture du marché au comptant (Francfort en baisse) ; aucune dépêche précise à
9h00 : **cause non vérifiée**.

### La journée réelle (8h00-9h09)

| Heure | De → à | Points | Ce qui s'est passé |
|---|---|---|---|
| 8h00 | 8 369 → 8 360,5 | −8,5 | perce le support 8 364,5-8 370,5 et sa zone de stops, reprise immédiate (311 lots) |
| 8h01-8h08 | 8 360,5 → 8 391,5 | +31 | traverse le pivot, sommet dans le plafond 8 387-8 399 |
| 8h10-8h58 | 8 372,5 - 8 387 | 14,5 | boucle dans le pivot 8 376-8 384, volume faible |
| 8h59-9h00 | 8 369,5 → 8 392,5 | +23 | touche le haut du support (8 370,5) puis pointe à 8 392,5 à 9h00 (984 lots) : 1 point au-dessus du sommet de 8h08 |
| 9h00-9h09 | 8 392,5 → 8 356,5 | −36 | rejet du plafond, cassure du pivot (9h02) et du support 8 364,5-8 370,5 (9h05-9h06), arrivée sur le support 8 352,5-8 356,5 |

### Figures et structure

- **Double sommet** 8 391,5 (8h08) / 8 392,5 (9h00) dans le plafond : le second passe le premier de 1 point,
  **balayage de liquidité** au-dessus du sommet de 8h08 sans atteindre la zone de stops 8 400-8 402, puis retournement.
- Bougie 15m de 9h00 : O 8 382,5, C 8 358, corps 24,5 points, volume **11,7 fois** la moyenne, RSI 34 : impulsion
  baissière franche ; trou de cotation 5m baissier à 8h45 (8 380,5-8 385).
- Le support 8 364,5-8 370,5, touché à 8h00 et 8h59 (creux montants 8 360,5 puis 8 369,5), a cédé au 3e passage.
- Prix à 8 358 dans le support 8 352,5-8 356,5 ; zone de stops juste dessous (8 350-8 352) puis la zone de plusieurs
  mois 8 343-8 349 (creux des 12 et 13/11, R1 Fibonacci mensuel 8 349,9).

### Tableau (après coup) et rejeu (fait foi)

| Heure | Ordre | CALL | PUT | Niveau FCE1 (≈ cash) | Bougie 15m | Indicateurs | Support / résistance, figure | Lecture smart money | Résultat |
|---|---|---|---|---|---|---|---|---|---|
| 9h03 | ACHAT | | put | 8 374,5 (≈ 8 364) | 9h00 en cours, baissière | sous le VWAP 8 379,7, volume 2x | rejet de 8 376-8 384 (plus haut 8 392,5), stop 8 394,5, cible 8 370,5 | balayage du sommet de 8h08 puis retour | |
| 9h05 | VENTE | | put | 8 370,5 (≈ 8 360) | | | haut du support | | **+4 brut, +3 net** |
| 9h07 | ACHAT | | put | 8 361,5 (≈ 8 351) | 9h00 en cours | RSI 15m 34 | cassure de 8 364,5-8 370,5 vers le bas, stop 8 372,5, cible 8 356,5 | support cédé au 3e passage | |
| 9h09 | VENTE | | put | 8 356,5 (≈ 8 346) | | | haut du support 8 352,5-8 356,5 | | **+5 brut, +4 net** |
| *8h59* | *Achat écarté* | | *put* | *8 376 (≈ 8 365,5)* | | | *cassure du pivot vers le bas* | | *cible 8 370,5 à 2 points* |
| *9h00* | *Base : achat écarté* | *call* | | *8 369,5 (≈ 8 359)* | | | *rebond sur le support* | | *cible 8 384 à 2,5 points ; le marché a ensuite cassé le support* |

- **Rejeu minute + R1 + R4 (résultat présenté) : 2 trades, +9 brut, +7 net**, aucun perdant (rien à ajouter au journal
  des perdants). Minute, minute + R1 : identiques ; minute + R1 + R7c : 1 trade, +3 net ; base et filtrée : 0 trade.
- Lisible à l'entrée du put de 9h03 : stop 20 points pour une cible de 4 (rapport 0,20) ; trade gagnant mais
  très déséquilibré (les versions d'information rapport1 et remed ne l'auraient pas pris).
- Écart avec le tableau après coup : aucun trade oublié.
