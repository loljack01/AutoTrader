# Test 21 (figé le 13/12/2026) : union de zonestops et de la V2, une position à la fois

Décision de l'utilisateur, dimanche 13/12/2026 : « Combine zonestops et la V2 et teste », puis « Oui, je lève la limite »
(règle 29 : **21e levée de décembre**), « Union, une position » et « Passé en info + jugement en avant ».
Ce commit fige la fiche (et l'outil, vérifié sans changement sur les versions existantes) avant tout calcul de l'union.

## La règle (version `union` de `scripts/rejeu_fce1.py`)

Mêmes signaux que la présentée (minute + R1 + R4 : rebond, rejet ou cassure d'une zone de la veille, décision à la
minute, pas de retournement contre la dernière heure, aucune entrée 17h15-17h45 ni autour des annonces). Pour chaque
signal, une seule position à la fois :

| Cas | Décision |
|---|---|
| Prix d'entrée dans une zone de stops de la veille **non balayée et reprise** | refusé (zonestops et V2 le refusent toutes deux) |
| Prix d'entrée dans une zone de stops **balayée puis reprise** | pris **en V2** si le gain jusqu'à la 1re zone couvre le risque (stop au-delà de la poche) ; sinon refusé |
| Prix d'entrée **hors de toute zone de stops** | pris **en V2** si le gain couvre le risque avec le stop de la V2 ; sinon pris **comme la présentée** (stop 2 points derrière l'extrême, sortie à la 1re zone) |

Gestion en V2 (règle 78) : stop au-delà de la poche, moitié vendue à la 1re zone, stop du reste au prix d'entrée, reste
visé sur la zone de stops opposée ou 22h00. Gestion « présentée » : sortie entière à la 1re zone, au stop ou à 22h00.
1 point de frais par trade. Contrôle de l'outil avant calcul : présentée, V2 et zonestops donnent exactement les mêmes
trades qu'avant l'ajout sur les 17 séances rejouables.

## Ce qui est calculé

1. **Information (passé, sans verdict)** :
   - carte manuelle, séances avec zones de stops (30/11-11/12), et les 17 séances rejouables (avant le 30/11, aucune zone
     de stops : l'union y vaut la présentée « gain ≥ risque en V2 sinon présentée ») ;
   - carte automatique du test 18, 61 séances (18/09-11/12) ;
   - toujours à côté de zonestops, de la V2 et de la présentée sur les mêmes séances.
2. **Verdict : uniquement en avant**, carte manuelle, à partir de la séance du 14/12/2026, enregistré par la tâche du soir
   avec les autres versions (`--suivi`, label `minute_r1_r4_union`).
   - À **100 trades clos** : total net > 0, **meilleur que zonestops et que la V2 sur les mêmes séances**, et t par trade
     ≥ **3,44** (seuil de Bonferroni du registre) : **retenue** ; total > 0, meilleure que les deux et 2 ≤ t < 3,44 :
     **prometteuse**, décision de l'utilisateur un dimanche ; sinon **rejetée**.
   - Aucun réglage pendant le suivi.

## Garde-fous

- Aucun argent réel (règle 70) ; aucune règle figée modifiée sans décision écrite ; zonestops et la V2 continuent leur
  propre suivi sans changement.
- Le résultat sur le passé est donné pour information : la V2 et zonestops sont nées en partie de ces séances.

## Information sur le passé (13/12/2026, après le figement ; sans verdict)

Trades dans `data/backtests/test21_union_passe.json`. Net à 1 point de frais.

| Échantillon | Présentée | zonestops | V2 | **Union** | dont trades en V2 | dont trades « présentée » |
|---|---|---|---|---|---|---|
| Carte manuelle, 30/11-11/12 (10 séances avec zones de stops) | 74 / +5 | 51 / **+136** | 16 / +67,8 | 48 / **+51,2** (t 0,64) | 15 / +74,2 | 33 / −23 |
| Carte manuelle, 17 séances | 147 / +83 | 124 / **+214** | 46 / +128,2 | 108 / **+138,5** (t 0,86) | 41 / +134,5 | 67 / +4 |
| Carte automatique, 61 séances | 638 / −923,5 | 320 / −299,5 | 198 / **−18,2** | 331 / **−174,2** (t −0,58) | 189 / +33,2 | 142 / −207,5 |

Lecture :
- **L'union ne fait mieux que ses deux composantes sur aucun échantillon** : avec la carte manuelle, zonestops seule fait
  mieux ; avec la carte automatique, la V2 seule fait mieux.
- La partie « en V2 » de l'union est positive sur les trois échantillons (+74,2 ; +134,5 ; +33,2) ; la partie « présentée »
  est nulle ou perdante (−23 ; +4 ; −207,5). C'est la gestion de la V2 (stop au-delà de la poche, gain au moins égal au
  risque, moitié à la 1re zone) qui porte le résultat ; ajouter les trades « présentée » hors zones de stops le dilue.
- Le verdict reste celui de la fiche : uniquement en avant, à partir du 14/12, à 100 trades (meilleure que zonestops et
  que la V2 sur les mêmes séances, t ≥ 3,44). Vu le passé, un rejet est probable.
