# Test 24 (figé le 13/12/2026) : R1 levé après une capitulation, sur le FCE1

Décision de l'utilisateur, dimanche 13/12/2026 : « R1 est trop restrictif », avis de l'analyste (R1 a un apport modeste
mais constant ; seul cas légitime non couvert : la capitulation), puis « Teste l'assouplissement capitulation sur le
FCE1 », « Oui, je lève la limite » (règle 29 : **24e levée de décembre**) et « Passé en info + en avant ». Ce commit fige
la fiche et l'outil avant tout calcul.

## La règle (version `capitulation` de `scripts/rejeu_fce1.py`, définition de l'analyste)

Présentée (minute + R1 + R4) inchangée, sauf : R1 est **levé pour un retournement** (rebond pour un call, rejet pour un
put ; les cassures ne sont pas concernées) si, parmi les 15 dernières minutes (minute du signal comprise), une bougie
1 minute réunit :
- volume ≥ **3 fois** la moyenne par minute des 60 minutes qui la précèdent (moins au début de séance ; jamais les
  15 premières minutes de la séance) ;
- pour un call : **mèche basse ≥ 50 %** de son amplitude, **plus bas dans la zone de la veille ou à 3 points au plus**,
  et clôture du signal au-dessus de ce plus bas ; pour un put : symétrique (mèche haute, plus haut dans la zone ± 3,
  clôture sous ce plus haut) ;
- bougie hors de 9h00-9h05 et de 15h30-15h45 (volume d'ouverture structurel).
Stop : celui de la présentée (2 points au-delà de l'extrême de la fenêtre de 15 minutes, donc au moins 2 points sous la
bougie de capitulation). Contrôles avant calcul : présentée, V2 et zonestops inchangées sur les 17 séances ; séance
fabriquée : le call est pris avec la bougie de capitulation (volume 5 fois la moyenne), refusé sans elle (1,5 fois).

## Ce qui est calculé

1. Information (passé, sans verdict) : carte manuelle 17 séances, carte automatique du test 18 sur 61 séances, à côté de
   la présentée ; nombre de fois où R1 est levé et résultat de ces trades.
2. Verdict uniquement en avant à partir du 14/12/2026 (label `minute_r1_r4_capitulation`) : à **100 trades clos**, total
   net > 0, **meilleur que la présentée sur les mêmes séances**, et t par trade ≥ **3,44** : **retenue** ; total > 0,
   meilleure et 2 ≤ t < 3,44 : **prometteuse** ; sinon **rejetée**. Les cas étant rares, l'écart avec la présentée sera
   aussi suivi trade par trade (trades ajoutés ou retirés par l'exception).

## Garde-fous

Aucun argent réel (règle 70) ; R1 reste inchangé dans toutes les autres versions ; aucun réglage pendant le suivi.
Note : r1premier (R1 levé au premier contact d'une zone forte) n'est plus suivie depuis le 07/12 (règle 71, STOPPED71).

## Information sur le passé (13/12/2026, après le figement ; sans verdict)

Trades dans `data/backtests/test24_capitulation_passe.json`. Net à 1 point.

| Échantillon | Présentée | Capitulation | Trades ajoutés par l'exception | Trades retirés (place prise) |
|---|---|---|---|---|
| Carte manuelle, 30/11-11/12 | 74 / +5 | 76 / +3,5 | 2 / −1,5 | 0 |
| Carte manuelle, 17 séances | 147 / +83 | 149 / +81,5 | 2 / −1,5 (07/12 19h26 put −5 ; 19h29 put +3,5) | 0 |
| Carte automatique, 61 séances | 638 / −923,5 | 654 / −889 | 20 / +1,5 (10 gagnants, gains de 2,5 à 15 points ; 7 stops de 4,5 à 15,5) | 4 / −30 |

Lecture : l'exception est **rare** (2 cas en 17 séances avec la carte manuelle, 20 en 61 séances avec la carte
automatique, soit environ 1 tous les 3 jours) et **neutre** : les trades ajoutés font +1,5 au total sur la carte
automatique et −1,5 sur la carte manuelle. Le léger mieux de la carte automatique (+34,5) vient surtout de 4 trades
perdants que la présentée prenait et que l'exception a remplacés (effet de place). Cela confirme l'avis de l'analyste :
R1 n'est pas trop restrictif, et la capitulation n'apporte rien de visible. À 1 cas tous les 3 jours environ, le suivi en
avant mettra des mois à distinguer la version de la présentée.
