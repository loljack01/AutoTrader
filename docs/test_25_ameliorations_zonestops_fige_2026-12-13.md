# Test 25 (figé le 13/12/2026) : trois améliorations de zonestops proposées par l'analyste

Décision de l'utilisateur, dimanche 13/12/2026 : audit de zonestops par l'analyste, puis « Demande-lui de tester ses
améliorations », « Oui, je lève la limite » (règle 29 : **25e levée de décembre**, une seule pour l'ensemble),
« M1, I1, I2 » et « Passé en info + en avant ». Ce commit fige la fiche et l'outil avant tout calcul. zonestops (règle 82)
n'est pas modifiée : les trois versions sont suivies à côté. Définitions de l'analyste, sans changement de coefficient.

| Version (label du suivi) | Règle |
|---|---|
| **M1** zones de stops calculées (`minute_r1_r4_zsm1`) | zonestops, mais la zone de stops de chaque niveau manuel de la veille est calculée : niveau au-dessus de la dernière clôture de la veille → [haut + 0,5 ; haut + 0,04 × ATR14 journalier] ; au-dessous → [bas − 0,04 × ATR14 ; bas − 0,5] (au moins 0,5 point de large) ; plus ± 2 points autour de chaque multiple de 50 compris dans le niveau. ATR14 = moyenne des vrais ranges des 14 dernières séances (fonction `zones_stops_m1`) |
| **I1** stop et cible selon l'ATR (`minute_r1_r4_zsatr`) | zonestops (zones de la veille écrites à la main), mais marge du stop = max(2 points ; 0,25 × ATR14 des bougies 15 minutes closes) au-delà du point de référence ; pas de trade si la cible est à moins de 0,5 × ATR 15 minutes |
| **I2** écart à la VWAP (`minute_r1_r4_zsvwap`) | zonestops, mais un retournement n'est pris que si le prix est étiré du bon côté : call de rebond si (prix − VWAP de séance) ≤ −1 × ATR 15 minutes, put de rejet si ≥ +1 × ATR ; une cassure n'est prise que dans le sens de l'écart (call si prix > VWAP, put si prix < VWAP) |

Données : séances journalières du cache 1D, complétées par celles du cache 15 minutes quand le 1D n'a pas été mis à jour
(fonction `journalier_fce1`, outillage, aussi utilisée par le filtre de tendance du test 23) ; ATR 15 minutes calculé sur
le cache 15 minutes, bougies closes seulement. Contrôle : présentée, V2 et zonestops inchangées sur les 17 séances.

## Ce qui est calculé

1. Information (passé, sans verdict) : carte manuelle, 17 séances (17/11-11/12), à côté de zonestops et de la présentée.
   M1 rend mesurables les séances d'avant le 30/11 (zones de stops calculées alors qu'aucune n'était écrite).
2. Verdict uniquement en avant à partir du 14/12/2026, pour chaque version : à **100 trades clos**, total net > 0,
   **meilleure que zonestops sur les mêmes séances**, et t par trade ≥ **3,45** (seuil du registre avec ces 3 hypothèses) :
   **retenue** ; total > 0, meilleure que zonestops et 2 ≤ t < 3,45 : **prometteuse** ; sinon **rejetée**.

Hors test (affichage seulement, proposé par l'analyste, sans effet sur les entrées) : résultats en R, contexte à l'entrée
(ATR, écart à la VWAP, volume relatif), séparation 8h00-9h15 / reste de la séance.

## Garde-fous

Aucun argent réel (règle 70) ; aucune règle figée modifiée ; aucun réglage pendant le suivi.
