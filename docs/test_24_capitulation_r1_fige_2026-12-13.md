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
