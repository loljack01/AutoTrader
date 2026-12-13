# Test 23 (figé le 13/12/2026) : zonestops + filtre de tendance de la principale, sur le FCE1

Décision de l'utilisateur, dimanche 13/12/2026 : « Combine zonestops et la principale sur le FCE1 », puis « Oui, je lève
la limite » (règle 29 : **23e levée de décembre**) et « zonestops + tendance ». Ce commit fige la fiche et l'outil avant
tout calcul de la combinaison.

## La règle (version `zstendance` de `scripts/rejeu_fce1.py`)

zonestops inchangée (présentée minute + R1 + R4 sans entrée dans une zone de stops écrite la veille), plus le filtre de
tendance de la principale : **un call n'est permis que si la clôture journalière de la veille du FCE1! est au-dessus de
sa moyenne des 20 dernières clôtures** ; les puts sont toujours permis. Une position à la fois ; les signaux de call
bloqués ne prennent pas de place. Fonction `tendance_haussiere(day)`, vérifiée identique au filtre de la principale
(`ma_grid_test.trend_up`, SMA 20) sur 74 séances (0 différence). Contrôle de l'outil : présentée, V2 et zonestops donnent
les mêmes trades qu'avant l'ajout sur les 17 séances rejouables.

## Ce qui est calculé

1. **Information (passé, sans verdict)** : carte manuelle (17 séances ; zones de stops seulement depuis le 30/11) et
   carte automatique du test 18 (61 séances), à côté de zonestops et de la présentée sur les mêmes séances.
2. **Verdict : uniquement en avant**, carte manuelle, à partir de la séance du 14/12/2026 (label `minute_r1_r4_zstendance`
   dans le suivi). À **100 trades clos** : total net > 0, **meilleur que zonestops sur les mêmes séances**, et t par trade
   ≥ **3,44** : **retenue** ; total > 0, meilleure que zonestops et 2 ≤ t < 3,44 : **prometteuse**, décision de
   l'utilisateur un dimanche ; sinon **rejetée**. Aucun réglage pendant le suivi.

## Garde-fous

Aucun argent réel (règle 70) ; aucune règle figée modifiée sans décision écrite ; zonestops et la principale continuent
leur propre suivi sans changement. Le passé est donné pour information seulement.

## Information sur le passé (13/12/2026, après le figement ; sans verdict)

Trades dans `data/backtests/test23_zstendance_passe.json`. Net à 1 point de frais. Séances à tendance haussière (calls
permis) : 10 sur 17 (carte manuelle), 27 sur 61 (carte automatique).

| Échantillon | Présentée | zonestops | **zonestops + tendance** |
|---|---|---|---|
| Carte manuelle, 30/11-11/12 | 74 / +5 | 51 / **+136** (t 1,26) | 51 / +106,5 (t 0,99) |
| Carte manuelle, 17 séances | 147 / +83 | 124 / **+214** (t 1,20) | 92 / +92 (t 0,63) |
| Carte automatique, 61 séances | 638 / −923,5 | 320 / −299,5 (t −1,22) | 232 / **+55,5** (t 0,22) |

Par sens :

| Échantillon | zonestops calls | zonestops puts | + tendance calls | + tendance puts |
|---|---|---|---|---|
| Carte manuelle, 17 séances | 67 / +125 | 57 / +89 | 30 / +26 | 62 / +66 |
| Carte automatique, 61 séances | 159 / −275 | 161 / −24,5 | 67 / −5,5 | 165 / +61 |

Lecture :
- **Résultat contradictoire.** Avec la carte manuelle (17 séances, peu de tendance baissière), le filtre coûte : il
  bloque des calls gagnants (+125 → +26). Avec la carte automatique (61 séances, dont septembre-octobre en baisse), il
  transforme −299,5 en **+55,5** : les calls pris contre la tendance journalière y perdaient −275, le filtre les ramène à −5,5.
- C'est la première fois qu'une version reste positive avec la carte automatique sur 61 séances, mais t = 0,22 : très
  loin d'une preuve. Le filtre de tendance a été conçu sur l'historique de mai à octobre, qui recoupe en partie ces 61
  séances.
- Le verdict reste celui de la fiche : uniquement en avant à partir du 14/12, à 100 trades, meilleure que zonestops et t ≥ 3,44.

## Correction de données (13/12/2026, avant le premier jour en avant)

Le cache journalier du FCE1 s'arrêtait au 09/12 (bilan du soir incomplet les 10 et 11/12). La clôture de la veille et la
moyenne 20 jours sont désormais prises dans le cache 1D complété par les séances du cache 15 minutes manquantes
(`journalier_fce1`). La règle ne change pas ; l'information sur le passé des 10 et 11/12 pouvait s'appuyer sur la clôture
du 09/12 (impact limité à ces deux séances).
