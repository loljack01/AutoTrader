# Analyse du FCE1, séance du jeudi 31/12/2026 (demi-séance ; lecture de 8h00 à 9h52)

Lecture après coup demandée à 9h51 sur capture (« et compare avec le graphique »). Pas un signal, pas un ordre (règle 29).
Aucune stratégie en argent réel (règle 70). Données FCE1! 1 minute (1 appel TradingView), double contrôle CONCORDE
(plus haut 8386,5 à 09:01, plus bas 8347 à 09:41, VWAP 8364,1). Capture : haut 8394 (plus haut visible, 30/12 à 21:37),
bas 8347, dernier 8355,5 (−55, −0,65 % contre le règlement 8410,5) : concorde (dernier des données 8356, minute en cours).
Équivalent cash : écart du jour non mesuré (1 point le 30/12 à 17:34, à vérifier).

## Journée réelle

| Heure | De → à | Points | Ce qui s'est passé |
|---|---|---|---|
| 08:00 | 8385,5 (22h veille) → 8379 | −6,5 | ouverture sous le support 8380-8388 (règlement 8410,5) ; 1re minute remonte à 8385,5 dans la zone puis repart |
| 08:00-08:21 | 8385,5 → 8359 | −26,5 | baisse dans le support moyen 8356,5-8366,5 |
| 08:21-09:01 | 8359 → 8386,5 | +27,5 | rebond ; bougie de 9h00 à 6,6x le volume, mèche haute de 17 points jusqu'à 8386,5 (2e sommet dans 8380-8388) |
| 09:01-09:41 | 8386,5 → 8347 | −39,5 | cassure de 8380-8388 vers le bas, puis du support 8356,5-8366,5 ; zone de stops 8350-8355 balayée (8347) |
| 09:41-09:52 | 8347 → 8356,5 | +9,5 | rebond, avalement haussier 15m de 09:45, retour au bord bas de 8356,5-8366,5 |

Contexte (titre seulement) : pétrole +4 % dans la nuit (Reuters vers 05h20 : article du New York Times sur de nouvelles
frappes envisagées contre l'Iran ; Houthis contre une station de pompage saoudienne) ; minutes de la Fed la veille
(« presque tous » voient d'autres hausses). Aucune heure ne concorde avec un mouvement du FCE1 (marché fermé la nuit).

## Rejeu causal (bornes fait foi)

| Heure | Sens | Entrée | Stop | Sortie | Net |
|---|---|---|---|---|---|
| 09:04-09:06 | PUT | 8377 | 8390 | 8366,5 (cible) | +9,5 |
| 09:28-09:34 | PUT | 8356 | 8365 | 8350,5 (cible) | +4,5 |

Calls de 08:31 et 08:43 sur 8356,5-8366,5 bloqués par R1 (le rebond est monté à 8374, puis 8386,5). zonestops : seulement
le put de 09:28 (+4,5 ; le put de 09:04 est dans la zone de stops 8374-8379). base_zonestops : put 08:15 à 8365, +7,5.
ecartouv : put 08:15 (écart d'ouverture à travers 8380-8388) +7,5 puis put 09:28 +4,5, total +12. Aucun perdant.
