# Test 26 figé : cible avant le premier obstacle (remède A de l'analyste), sur zonestops

Décision de l'utilisateur, lundi 14/12/2026 vers 12h30 : « Demande à l'expert analyste pour remédier à ce défaut », puis
« Oui je lève la limite, seuil 2 ». 26e levée de la limite de décembre (règle 29). Fiche écrite et commitée AVANT tout
calcul de la règle.

## Origine

Séance du 14/12 : le put de 9h19 (cassure vers le bas de 8253-8267,5 à 8250, cible 8235) a été stoppé après un plus bas à
8236,5, juste au-dessus de la poche de stops 8236-8239 écrite la veille, qui se trouvait entre l'entrée et la cible.
Défaut relevé par l'analyste : la cible visait au-delà d'une poche défendue. Une seule séance est à l'origine de l'idée :
le risque de sur-ajustement est réel, d'où le suivi en avant seulement.

## Règle (paramètres fixés ici, jamais modifiés)

Version **zscible** = zonestops (règles 65 et 82 : minute + R1 + R4, pas d'entrée dans une zone de stops écrite la veille)
avec une seule différence, la cible :

1. Cible de départ : celle de zonestops (bord de la première zone du jour dans le sens du trade, sinon zone de plusieurs
   mois).
2. Obstacles, connus à la minute d'entrée :
   - les zones du jour écrites la veille (`zones_for`) ;
   - les zones de stops écrites la veille (`stop_zones_for`) ;
   - les trous de cotation 15 minutes de la séance (définition de `lecture_fce1_jour.py` : haussier si le plus bas de la
     bougie k dépasse le plus haut de la bougie k−2, baissier symétrique), de hauteur au moins **2 points**, connus
     seulement à la clôture de la 3e bougie, et pas entièrement comblés depuis (la partie comblée est retirée).
3. Un obstacle compte s'il est situé entièrement du côté de la cible et que son bord proche est strictement entre
   l'entrée et la cible de départ.
4. Nouvelle cible = bord proche du premier obstacle (le plus proche de l'entrée) **moins 1 point** (call : bord bas − 1 ;
   put : bord haut + 1), si elle est plus proche que la cible de départ.
5. Pas de trade si la nouvelle cible est à 3 points ou moins de l'entrée (règle existante MIN_TGT).
6. Entrées, stops, sortie au stop ou à la cible, fin à 22h00, 1 point de frais : identiques à zonestops.

## Comparaison et verdict

- zscible contre zonestops, mêmes séances, suivi **en avant seulement** à partir du **15/12/2026** (la séance du 14/12,
  qui a inspiré l'idée, est exclue). Aucun rejeu du passé n'est présenté comme preuve.
- Seuil (décision de l'utilisateur du 14/12, d'abord « seuil 2 », puis « Et à 3.45 ? » → « Deux paliers », avant toute
  donnée collectée) : deux paliers, comme les tests 21 à 25.
- Verdict à **100 trades** de zscible, avec total net positif et meilleur que zonestops sur les mêmes séances, selon le
  t de la différence journalière (zscible − zonestops) : **t ≥ 3,45 (Bonferroni) : RÉUSSI (retenu)** ;
  **2 ≤ t < 3,45 : PROMETTEUR** (suivi prolongé, pas de changement de règle) ; sinon REJETÉ.
- Enregistrement chaque soir par le rejeu de 22h20 (`--suivi`, version `minute_r1_r4_zscible`). zonestops n'est pas
  modifiée. Aucun argent réel (règle 70).

## Information : séance du 14/12 jusqu'à 19h29 (exclue du verdict)

Demande de l'utilisateur du 14/12 au soir (« fais le test sur le fce1 d'aujourd'hui »). Séance qui a inspiré l'idée :
résultat d'information seulement, jamais compté dans le verdict.

| Trade | zonestops | zscible |
|---|---|---|
| 9h02 call 8245,5 | +6,5 | +6,5 (aucun obstacle) |
| 9h19 put 8250 | −20,5 (stop) | +9,0 (cible 8240 avant la zone de stops 8236-8239, touchée 9h29) |
| 11h18 put 8252,5 | +16,5 | +11,5 (cible 8240, touchée 11h26) |
| 13h03 put 8249,5 | +13,5 (cible 8235 à 15h40) | — : reste de trou 15m 8248,5-8249 juste sous l'entrée, cible 8250 à 0,5 pt |
| 13h46 put 8252,5 | — (déjà en position) | +11,5 (cible 8240, touchée 14h02) |
| 19h11 put 8198,5 | −8,5 (stop) | — : zone de stops 8195-8198 juste sous l'entrée |
| 19h30 call 8210 (ouvert) | −1,0 à 8210 | −1,0 à 8210 (cible 8220,5 avant le trou 8221,5-8231) |
| **Total à 19h29** | **6 trades, +6,5** | **5 trades, +37,5** |

Point faible vu ce jour : un reste de trou de 0,5 point suffit à bloquer un trade (13h03, gagnant pour zonestops). La règle
est figée et n'est pas modifiée (règle 92).
