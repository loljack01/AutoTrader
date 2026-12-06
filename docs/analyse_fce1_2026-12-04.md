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

## Mise à jour de 13h32 (/analyse-fce1, avec la capture PX1 1m de 13h30)

Données : 1 appel 1m (331 minutes, 8h00-13h32, dernière barre en formation), double contrôle **CONCORDE** (plus haut
8 402 à 12h54, plus bas 8 356,5 à 9h09, VWAP 8 377,8, 23 bougies 15m).

**Capture contre données** : la capture est le CAC **cash** (PX1), pas le FCE1. Cash : haut 8 393,50, bas 8 349,75,
dernier 8 385,79 (+20,20, +0,24 %) ; clôture de la veille 8 365,59 (cohérente avec BFM). FCE1 au même moment : haut 8 402,
bas 8 356,5, dernier 8 391,5. **Écart FCE1 - cash du jour ≈ +8 (±1,5)** : correction de l'expert, vérifiée dans les
données (FCE1 8 395,5 à 13h30 contre cash 8 385,79 = +9,7 ; mon premier calcul comparait le cash de 13h30 au FCE1 de
13h32). Les −10,5 du matin venaient du fixing de clôture de la veille (8 365,59, alors que le FCE1 cotait 8 383,5 à 17h29) :
pour aujourd'hui, cash ≈ FCE1 − 8.

### Actualités (règle 68)

| Heure de Paris | Source | Information | Statut |
|---|---|---|---|
| vendredi matin (Singapour 11h30) | Bloomberg | Bitcoin jusqu'à −3,7 % à 51 667 $, près de son plus bas de deux ans, après −14 % jeudi (crainte IA et ordinateurs quantiques) | titre et extrait |
| vendredi matin | Bloomberg (blog en direct) | Les actions reculent sur un article du Wall Street Journal : la croissance des revenus d'OpenAI cale ; future S&P 500 −0,8 % | titre et extrait |
| vers midi | Zonebourse | CAC 40 +0,11 % à l'approche de la mi-séance, Europe en timide hausse ; Thales +6 % | extrait |
| 09h04 | AFP | Ouverture sans élan : Paris +0,13 %, Francfort −0,35 % | titre seulement |
| 14h30 / 16h00 | calendrier | Emplois US (prévision 90 k, précédent 165 k), chômage 4,1 % ; Michigan 53 | à venir |

Aucune déclaration de Trump trouvée ce matin. La remontée de 12h00-12h54 (+18 points à faible volume) n'a **pas de
cause vérifiée**.

### La journée réelle (8h00-13h32)

| Heure | De → à | Points | Ce qui s'est passé |
|---|---|---|---|
| 8h00-8h08 | 8 369 → 8 360,5 → 8 391,5 | −8,5 / +31 | perce le support puis monte dans le plafond |
| 9h00-9h09 | 8 392,5 → 8 356,5 | −36 | balayage du sommet de 8h08, chute sous le pivot et le support, arrivée sur 8 352,5-8 356,5 |
| 9h09-9h53 | 8 356,5 - 8 376,5 | 20 | **triple creux** 8 356,5 (9h09) / 8 358 (9h25) / 8 358,5 (9h53) au-dessus du support 8 352,5-8 356,5 |
| 9h53-10h24 | 8 358,5 → 8 382,5 | +24 | remontée, retour dans le pivot 8 376-8 384 |
| 10h24-12h00 | 8 374,5 - 8 384,5 | 10 | range dans le pivot, volume moyen |
| 12h00-12h54 | 8 383,5 → 8 402 | +18,5 | cassure du pivot, traversée du plafond 8 387-8 399, sommet dans la zone de stops 8 400-8 402 ; volume faible (0,5-0,7x) |
| 12h54-13h32 | 8 402 → 8 391,5 | −10,5 | avalement baissier 15m à 13h00, retour dans le plafond |

### Figures et structure

- Plafond 8 387-8 399 touché à 8h08, 9h00 et 12h00-13h00 ; sa zone de stops 8 400-8 402 atteinte une seule fois
  (8 402 à 12h54) puis rejet : **balayage de liquidité** au-dessus du plafond.
- Triple creux 9h09-9h53 au-dessus du support 8 352,5-8 356,5 (le cash marque son plus bas 8 349,75 sur la même
  séquence) : le support a tenu.
- Trous de cotation 15m haussiers : 10h00 (8 370,5-8 372,5), 12h00 (8 384-8 391), 12h30 (8 395-8 396,5), non comblés à 13h32
  sauf le dernier en partie.
- La hausse de midi s'est faite à volume faible (bougies 15m à 0,5-0,7 fois la moyenne) : peu de conviction avant les
  emplois US de 14h30.

### Rejeu minute + R1 + R4 (fait foi) : 5 trades, −1 brut, **−6 net**

| Heure | Ordre | CALL | PUT | Niveau FCE1 (≈ cash, −8) | Raison | Résultat |
|---|---|---|---|---|---|---|
| 9h03 | ACHAT | | put | 8 374,5 (≈ 8 366,5) | rejet du pivot après le double sommet, stop 8 394,5 | |
| 9h05 | VENTE | | put | 8 370,5 (≈ 8 362,5) | cible | +3 net |
| 9h07 | ACHAT | | put | 8 361,5 (≈ 8 353,5) | cassure du support 8 364,5-8 370,5, stop 8 372,5 | |
| 9h09 | VENTE | | put | 8 356,5 (≈ 8 348,5) | cible | +4 net |
| 9h23 | ACHAT | | put | 8 360 (≈ 8 352) | nouvelle cassure du support, cible 8 356,5 à 3,5 pts, stop 12,5 | |
| 10h07 | VENTE | | put | 8 372,5 (≈ 8 364,5) | **stop** (triple creux puis remontée) | **−13,5 net** |
| *9h17* | *écarté* | *call* | | *8 364,5-8 370,5* | *R1 : retournement contre la dernière heure* | *le marché est remonté à 8 382,5* |
| *10h16-11h03* | *écartés (4)* | | *put* | *8 376-8 384* | *R1* | *range, puis hausse de midi* |
| 12h02 | ACHAT | call | | 8 388 (≈ 8 380) | cassure du pivot vers le haut, stop 8 374 | |
| 12h49 | VENTE | call | | 8 399 (≈ 8 391) | cible : haut du plafond | **+10 net** |
| 12h53 | ACHAT | call | | 8 400 (≈ 8 392) | rebond sur le plafond, cible 8 419,5 (plusieurs mois), stop 8 391,5 | |
| 13h32 | VENTE | call | | 8 391,5 (≈ 8 383,5) | **stop** (balayage de 8 400-8 402 puis retour) | **−9,5 net** |

Comparaison test 16 : base 3 trades −17 ; filtrée 2 trades −10 ; minute 8 trades −19 ; minute + R1 5 trades −6 ;
minute + R1 + R7c 4 trades −10. Versions d'information (sans verdict, règle 55) en tête : plafond +20, zonestops +13,
remed +13 ; en queue : interieur −27,5, plusieursmois −18,5, rapport1 −17.

Perdants ajoutés au journal (règle 60) : put 9h23 « vente juste au-dessus d'un support, cible plus proche que le stop »
et call 12h53 « achat dans la zone de stops au-dessus d'une resistance ».

## Indicateurs TradingView de 13h35 (captures « Données techniques ») et trades du jour

**Vérification** : les valeurs des captures sont celles du FCE1 en **journalier** (bougie du jour en cours). Recalculées
avec le cache 1D + la bougie du jour (dernier 8 391,5 à 13h32) : **toutes concordent** (écarts de 0 à 1,5, dus aux
3 minutes d'écart) : RSI 64,3 (64,2), Stoch %K 94,9 (94,8), CCI 97,1 (96,8), ADX 18,7, AO 175,8, Momentum 457 (455,5),
MACD 62,3 (62,1), Stoch RSI 87,3, Williams −2,0 (−2,2), Bull Bear 306,7 (307,1), Ultime 59,3 (59,1), EMA10 8 247,4,
SMA20 8 211,4, SMA50 8 042,1, SMA200 8 193,4, Ichimoku 8 137,5, VWMA20 8 202,1 (8 203,1), Hull 8 426,5 (8 426,0).
Pivots : les mêmes pivots mensuels (novembre) que ce matin. Votes : identiques à TradingView sauf AO (Buy chez nous,
Neutre chez TradingView, qui exige une figure « soucoupe » ou un passage de zéro).

**Journalier contre les trades** : tout le journalier est acheteur ou neutre (seule la Hull 9 est vendeuse). Il va donc
dans le sens des deux calls (+10 et −9,5) et contre les trois puts (+3, +4, −13,5) : **il ne sépare pas les gagnants
des perdants**.

**Mêmes indicateurs en 15 minutes, à la minute d'entrée** (bougies 15m reconstruites depuis le 1m jusqu'à l'entrée,
votes selon les règles publiques de TradingView, approximation) :

| Indicateur (15m) | Put 9h03 +3 | Put 9h07 +4 | Put 9h23 −13,5 | Call 12h02 +10 | Call 12h53 −9,5 | Bilan |
|---|---|---|---|---|---|---|
| Moyennes 10 à 50 (EMA/SMA), VWMA20, Hull 9 | avec | avec | avec | avec | avec | toujours avec : ne trient pas |
| MACD | avec | avec | avec | avec | avec | toujours avec : ne trie pas |
| Momentum (10) | avec | avec | **contre** | avec | **contre** | avec les 3 gagnants, contre les 2 perdants |
| AO | contre | avec | avec | avec | avec | avec les 2 perdants |
| EMA100, EMA200, SMA200 | contre | contre | contre | avec | avec | sens du fond (haussier) |
| ADX | – | – | avec | – | – | |
| Ultime (UO) | – | – | – | – | avec | |
| RSI, Stoch, CCI, Stoch RSI, Williams, Bull Bear | neutres | neutres | neutres | neutres | neutres | jamais en zone extrême à l'entrée |

Constat (5 trades, une seule séance : **aucune conclusion, aucun filtre**, règle 29) : les moyennes et le MACD
confirment le sens de chaque entrée, y compris les perdantes ; seul le Momentum (10) en 15m était contre les deux
perdants : à 9h23 la baisse ralentissait déjà (triple creux), à 12h53 la hausse s'essoufflait (volume faible, sommet
dans la zone de stops 8 400-8 402).

## Défaillances des deux perdants (constat, règle 29 : aucun filtre nouveau)

**Put 9h23 (−13,5)** : (1) rapport risque/gain de 0,28 (stop 12,5, cible 3,5) : la méthode n'exige qu'une cible > 3 points,
sans regarder le stop ; (2) vente à 3,5 points d'un support déjà touché à 9h09 (cash posé sur 8 350) ; (3) deuxième
entrée sur la même cassure, déjà gagnée à 9h07, après −36 points en 9 minutes ; (4) R1 a bloqué le call de rebond de
9h17 et laissé passer le put, dans le sens d'un mouvement déjà épuisé ; (5) Momentum (10) 15m contre. Versions
d'information qui ne l'ont pas pris : rapport1 (rapport < 1), plafond (support fusionné avec sa zone de stops
8 360-8 370,5 : pas de cassure).

**Call 12h53 (−9,5)** : (1) entrée dans la zone de stops 8 400-8 402 au-dessus du plafond, plus haut 8 402 une minute
après (balayage) ; (2) « rebond » sans vrai repli (plus bas 8 393,5 dans le plafond ; sur le cash, aucun rebond :
achat au sommet, constat de l'expert) ; (3) nouvelle entrée 4 minutes après la sortie gagnante de 12h49, plus haut ;
(4) hausse à faible volume (0,5-0,7x), volume qui ne sèche pas au repli, Momentum (10) 15m contre ; (5) cible 8 419,5
à 19,5 points sans niveau intermédiaire : la ligne cash 8 404,66 (≈ 8 412-8 414 FCE1) manquait à la carte ; (6) 1h30
avant les emplois US. Versions d'information qui ne l'ont pas pris : volsec (volume qui ne sèche pas), plafond
(premier call gardé jusqu'à 8 402, +13), remed, zonestops.

Points communs : entrée en bout de mouvement près d'un extrême, deuxième entrée dans le même sens juste après un gain,
Momentum 15m contre. Ces versions d'information sont déjà suivies sans verdict ; rien n'est conclu avant les contrôles
(dimanche 6/12 : confirmation du test 16).

## Mise à jour de 18h46 (/analyse-fce1)

Données : 1 appel 1m (643 minutes, 8h00-18h46), double contrôle **CONCORDE** (plus haut 8 412 à 14h43, plus bas 8 351 à
17h33, VWAP 8 378,9, 44 bougies 15m). Équivalent cash du jour : FCE1 8 356 à 17h34 contre clôture du CAC 8 347,4 :
**cash ≈ FCE1 − 8,5**.

### Actualités (règle 68)

| Heure de Paris | Source | Information | Statut |
|---|---|---|---|
| 14h30 | BLS via CNBC, Morningstar, Babypips | Emplois US : **−6 000** (prévision 80-90 k), révisions −78 000 sur sept.-oct. ; chômage 4,0 % (population active en baisse) ; salaires +0,2 % | vérifiée |
| après 14h30 | Reuters (via Investing.com), Bloomberg | Taux US en baisse (10 ans ≈ 5,04 %, 2 ans ≈ 4,81 %) ; la hausse de la Fed des 8-9/12 reste attendue (≈ 97 %), moins de hausses en 2027 | extraits |
| 15h30 | Reuters (via nglobenews) | Ouverture de Wall Street : Nasdaq −1,3 %, S&P 500 −0,7 % | extrait |
| journée | Reuters (MarketScreener) | Europe hésitante, tech pénalisée (OpenAI) : ASML −2,3 %, Infineon −3,4 % | extrait |
| 17h35 | TradingView | CAC 40 clôture 8 347,4 (−0,22 %) | vérifiée |

Le pic de 14h30-14h43 (+10 à +12 points) concorde avec la publication des emplois ; la baisse de 16h45-17h33 n'a
**pas de cause vérifiée** (ouverture négative de Wall Street une heure avant, puis fixing).

### La journée réelle (suite)

| Heure | De → à | Points | Ce qui s'est passé |
|---|---|---|---|
| 13h00-14h15 | 8 402 → 8 386,5 → 8 403 | −15,5 / +16,5 | retour dans le plafond, creux 8 386,5 à 13h37, remontée avant l'annonce |
| 14h30-14h43 | 8 399,5 → 8 412 | +12,5 | emplois US : pic au-dessus du plafond et de sa zone de stops (plus haut du jour) |
| 14h45-14h59 | 8 412 → 8 394 | −18 | grande bougie 15m rouge (corps 14,5, 1,8x) : le dépassement échoue |
| 15h00-15h50 | 8 407,5 → 8 379 | −28,5 | nouvel essai à 8 407,5 (15h07), puis baisse à l'ouverture de Wall Street |
| 15h50-16h45 | 8 379 - 8 396 | 17 | range ; sommets plats 8 394,5-8 396 (16h02, 16h12, 16h19) sous le plafond |
| 16h45-17h33 | 8 388,5 → 8 351 | −37,5 | cassure du pivot puis du support, plus bas du jour au fixing (bougie 15m 17h15 : 2,9x, 17h30 : 4,1x) |
| 17h35-18h46 | 8 351 → 8 372,5 → 8 354,5 | +21,5 / −18 | rebond sous le support perdu puis rechute, séance peu échangée (0,2-0,5x) |

**Figures** : faux dépassement du plafond après l'annonce (8 412 puis 8 407,5, sommets descendants) ; sommets plats
8 394,5-8 396 avant le fixing, suivis de la grande bougie rouge de 16h45 et des bougies à fort volume de 17h15-17h30
(règle 66, lecture seulement : R4 bloquait déjà les entrées) ; plus bas du jour 8 351 sous le support 8 352,5-8 356,5,
dans sa zone de stops (8 350-8 352) ; trous de cotation baissiers 16h45, 17h00, 18h15, 18h30 non comblés.

### Rejeu minute + R1 + R4 (fait foi) : 9 trades, −30,5 brut, **−39,5 net**

| Heure | Ordre | CALL | PUT | Niveau FCE1 (≈ cash, −8,5) | Raison | Résultat |
|---|---|---|---|---|---|---|
| 9h03 → 9h05 | achat → vente | | put | 8 374,5 → 8 370,5 | rejet du pivot | +3 |
| 9h07 → 9h09 | achat → vente | | put | 8 361,5 → 8 356,5 | cassure du support | +4 |
| 9h23 → 10h07 | achat → vente | | put | 8 360 → 8 372,5 | 2e cassure, cible 3,5 / stop 12,5 | **−13,5** |
| 12h02 → 12h49 | achat → vente | call | | 8 388 → 8 399 | cassure du pivot | +10 |
| 12h53 → 13h32 | achat → vente | call | | 8 400 → 8 391,5 | « rebond » dans la zone de stops | **−9,5** |
| *14h28, 14h33* | *bloqués* | *call* | | *plafond* | *règle 35 (emplois US)* | *pic à 8 412 puis rejet* |
| 15h01 → 15h47 | achat → vente | call | | 8 402 (≈ 8 393,5) → 8 385 (≈ 8 376,5) | 2e cassure du plafond après l'échec de 14h45, stop 17 | **−18** |
| *15h49-16h15* | *bloqués (6)* | *call/put* | | *pivot et plafond* | *règle 35 (Michigan 16h00)* | |
| 16h17 → 16h59 | achat → vente | call | | 8 387,5 (≈ 8 379) → 8 374 (≈ 8 365,5) | cassure du pivot franchi 5 fois | **−14,5** |
| *17h36, 17h56* | *bloqués* | *call* | | *supports* | *R1 (contre la dernière heure)* | |
| *17h43* | *bloqué* | | *put* | *8 364,5-8 370,5* | *R4 (fixing)* | |
| 18h11 → 18h15 | achat → vente | call | | 8 371 (≈ 8 362,5) → 8 365,5 (≈ 8 357) | rebond sur un support franchi 6 fois, après 17h35 | **−6,5** |
| 18h17 → 18h38 | achat → vente | | put | 8 363 (≈ 8 354,5) → 8 356,5 (≈ 8 348) | rejet du support perdu | +5,5 |

Comparaison test 16 : base 8 trades −22,5 ; filtrée 4 trades −15,5 ; minute 15 trades −59 ; minute + R1 10 trades −52 ;
minute + R1 + R7c 9 trades −56. Versions d'information (sans verdict, règle 55) en tête : remed +13 (1 trade),
zonestops −8, rebondmeche −9, origine −10,5 ; en queue : pause −45, interieur −54, R1+R7 −62.

Perdants ajoutés au journal (règle 60) : call 15h01 « deuxième cassure après un faux dépassement, stop large », call
16h17 « cassure d'une borne déjà franchie plusieurs fois (range) », call 18h11 « rebond sur une borne usée en séance
peu échangée ». Ce soir, le rejeu de 22h20 enregistrera la séance au suivi (avec `--suivi`) et les niveaux du lundi 07/12.

## Indicateurs à l'entrée de tous les trades (séance complète, et suivi depuis le 01/12)

Indicateurs du tableau TradingView recalculés en **15 minutes** à la minute d'entrée (bougies reconstruites depuis le
1m jusqu'à l'entrée ; votes selon les règles publiques de TradingView, approximation ; « avec » = dans le sens du trade).
Constat seulement (règle 29) : aucun filtre, aucune conclusion.

| Trade 04/12 | Résultat | Moyennes 10-50, VWMA, Hull | MACD | Momentum 10 | AO | Moyennes 100-200 | ADX | Autres |
|---|---|---|---|---|---|---|---|---|
| put 9h03 | +3 | avec | avec | avec | contre | contre | – | neutres |
| put 9h07 | +4 | avec | avec | avec | avec | contre | – | neutres |
| put 9h23 | −13,5 | avec | avec | **contre** | avec | contre | avec | neutres |
| call 12h02 | +10 | avec | avec | avec | avec | avec | – | neutres |
| call 12h53 | −9,5 | avec | avec | **contre** | avec | avec | – | UO avec |
| call 15h01 | −18 | avec | avec | **contre** | avec | avec | – | neutres |
| call 16h17 | −14,5 | **contre** | **contre** | avec | – | avec | – | Stoch RSI avec |
| call 18h11 | −6,5 | **contre** | **contre** | avec | contre | avec | contre | neutres |
| put 18h17 | +5,5 | avec | avec | avec | avec | – | avec | neutres |

Le 04/12 : chacun des 5 perdants avait soit le Momentum 15m contre (9h23, 12h53, 15h01), soit les moyennes 10-50 et le
MACD contre (16h17, 18h11) ; les 4 gagnants avaient les deux avec lui.

Sur les 24 trades de la version présentée depuis le 01/12 (12 gagnants, 12 perdants), le tri est beaucoup plus faible :
Momentum 10 avec 10 gagnants sur 12 mais aussi 7 perdants sur 12 ; moyennes 10-50 avec 7 gagnants et 8 perdants ; MACD
avec 6 gagnants et 8 perdants ; RSI, Stochastique et CCI presque toujours neutres à l'entrée. Le journalier (tout acheteur)
ne trie rien. 24 trades ne suffisent pas : en tirer une règle serait un nouveau test (règle 29).
