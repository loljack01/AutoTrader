# Analyse du FCE1, séance du mercredi 30/12/2026 (lecture de 8h00 à 13h22)

Lecture après coup, demandée à 13h20 sur capture. Pas un signal, pas un ordre (règle 29). Aucune stratégie en argent
réel (règle 70). Données : FCE1! 1 minute (1 appel TradingView), double contrôle `lecture_fce1_jour.py` : CONCORDE
(plus haut 8431,5 à 08:41, plus bas 8397 à 13:20, VWAP 8414,8). La capture (haut 8431,5, bas 8397, dernier 8398)
concorde. Équivalent cash : écart du 29/12 à 17h34, 8,4 points (pas de mesure du jour).

## Actualités (règle 68)

| Heure de Paris | Fait | Source | Statut |
|---|---|---|---|
| vers 10h40 | CAC cash au plus haut depuis 3 mois en séance (8 420,75), Kering −3,4 % | Idéal Investisseur | titre seulement |
| début d'après-midi | CAC cash 8 398 (+0,02 %), séance atone avant les minutes de la Fed | BFM Bourse | titre seulement |
| 20h00 (habituel) | Minutes de la Fed attendues ; absentes du calendrier TradingView du matin | BFM Bourse, ABC Bourse | titre seulement |
| aujourd'hui | Dernière séance de Xetra (DAX) jusqu'à 14h00 | Boursorama | titre seulement |

Aucune actualité reliée à un mouvement : aucune heure ne concorde.

## La journée réelle (8h00-13h22)

Règlement de la veille 8406,5. Ouverture 8420,5 (écart haussier de 14 points). Plus haut 8431,5 à 08:41, plus bas
8397 à 13:20, dernier 8397,5.

| Heure | De → à | Points | Ce qui s'est passé |
|---|---|---|---|
| 08:00-08:41 | 8417,5 → 8431,5 | +14 | montée à 0,4x le volume, entre de 0,5 point dans la zone de stops des vendeurs 8431-8436 |
| 08:41-09:00 | 8431,5 → 8414 | −17,5 | bougie de 9h00 à 6x le volume, mèche basse, clôture 8423,5 |
| 09:04-09:46 | 8428,5 → 8406 | −22,5 | deux grandes bougies rouges 15m (09:15, 09:30) |
| 09:46-10:31 | 8406 → 8425 | +19 | rebond jusqu'à la résistance 8423-8430, étoiles filantes 10:30 et 10:45 |
| 10:31-12:04 | 8425 → 8398,5 | −26,5 | grande bougie rouge de 11:00 (corps 11,5), trou baissier 8410,5-8418 |
| 12:04-12:51 | 8398,5 → 8411,5 | +13 | rebond sous la VWAP, étoile filante 12:45 |
| 12:51-13:20 | 8411,5 → 8397 | −14,5 | trou baissier 15m de 13:00 (8400,5-8405), pivot 8402-8408 cassé |

## Figures et structure

- Faux passage du plafond pour la 2e séance de suite : 8430 le 29/12, 8431,5 le 30/12, chaque fois rejeté.
- Sommets descendants 8431,5 → 8428,5 → 8425 → 8411,5 et creux descendants 8414 → 8406 → 8398,5 → 8397 : structure
  baissière en séance ; prix sous la VWAP depuis 11:00.
- Le prix arrive sur le support fort 8395-8399,5 (creux 8395 des 28 et 29/12) ; zone de stops des acheteurs
  8389-8394 juste dessous (déduite).
- Volumes faibles hors de 9h00 (fin d'année).

## Rejeu causal, version bornes (fait foi, règles 43, 49, 101)

| Heure | Sens | Entrée | Stop | Sortie | Net | Cause |
|---|---|---|---|---|---|---|
| 08:42-08:55 | CALL | 8430,5 | 8423 | 8423 | −8,5 | achat sous la zone de stops des vendeurs, cible jamais approchée |
| 09:15-09:31 | CALL | 8423,5 | 8411,5 | 8411,5 | −13 | stop 12 pour une cible 6,5 |
| 10:00-10:02 | PUT | 8412,5 | 8416,5 | 8416,5 | −5 | vente contre le rebond du creux 8406 |
| 10:45-10:55 | CALL | 8419 | 8414,5 | 8423 | +3 | |
| 12:46-13:11 | CALL | 8408,5 | 8400 | 8400 | −9,5 | call dans une structure descendante, sous la VWAP |

Total : 5 trades, −28 bruts, −33 nets. Les 4 perdants sont ajoutés au journal (règle 42).

Occasions écartées : puts sur le rejet de 8423-8430 de 10:35 à 10:57 (bloqués par R1) avant la baisse à 8398,5 ;
puts de 09:01, 09:11, 12:03 et 12:25 ignorés (cible à 2 points ou moins) ; calls de 13:13 et 13:15 sur 8395-8399,5
bloqués par R1.

| Version | Trades | Net |
|---|---|---|
| bornes (présentée) | 5 | −33 |
| zonestops | 4 | −36 |
| base_zonestops (test 31) | 6 | −15,5 |
| M1 | 3 | −27,5 |
| I1 | 4 | −36 |

Constat : les entrées du matin ont acheté le plafond et les rebonds dans une structure de sommets descendants ; les
ventes du rejet de 10:35-10:57 étaient bloquées par R1. Constat seulement : en tirer un filtre serait un test (règle 29).
La séance n'est pas finie : le rejeu de 22h20 fait foi pour la journée complète.
