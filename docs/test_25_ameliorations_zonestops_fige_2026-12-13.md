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

## Information sur le passé (13/12/2026, après le figement ; sans verdict)

Carte manuelle ; trades dans `data/backtests/test25_ameliorations_passe.json` ; net à 1 point ; R = net / risque initial.

| Version | 17 séances | t | R | 30/11-11/12 (zones écrites) | 17-27/11 (aucune zone écrite) |
|---|---|---|---|---|---|
| Présentée | 147 / +83 | 0,45 | +1,92 | 74 / +5 | 73 / +78 |
| zonestops | 124 / +214 | 1,20 | +14,14 | 51 / +136 | 73 / +78 (= présentée) |
| **M1** zones de stops calculées | 80 / +155 | 1,04 | +7,83 | 46 / +122,5 | 34 / +32,5 |
| **I1** stop et cible ATR | 96 / **+320,4** | **1,80** | **+19,95** | 44 / **+149,8** | 52 / **+170,5** |
| **I2** écart à la VWAP | 65 / +145 | 1,04 | +3,94 | 23 / +120,5 | 42 / +24,5 |

Lecture :
- **I1 est la seule amélioration qui fait mieux que zonestops sur les deux périodes** (+149,8 contre +136 en décembre ;
  +170,5 contre +78 en novembre), en points comme en R, et dans les deux sens (calls +163,5, puts +156,9). Son stop plus
  large (au moins 0,25 ATR 15 minutes) et le refus des cibles trop proches (moins de 0,5 ATR) vont dans le sens de
  plafond et de la V2, déjà positives.
- **M1 fait moins bien que zonestops** : les zones calculées (environ 4 à 5 points) bloquent moins bien que les zones
  écrites en décembre, et en novembre elles retirent des trades gagnants (+32,5 contre +78). L'avantage de zonestops tient
  donc aussi à la façon dont j'écris les zones, pas seulement à la règle.
- **I2 est mitigée** : bonne en décembre sur peu de trades (23), faible en novembre, puts presque nuls.
- Prudence : 17 séances, déjà vues ; le seuil du verdict est 3,45 ; I1 a t = 1,80. Seul le suivi en avant compte.
