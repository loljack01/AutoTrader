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
