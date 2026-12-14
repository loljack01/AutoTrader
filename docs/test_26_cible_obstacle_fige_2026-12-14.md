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
