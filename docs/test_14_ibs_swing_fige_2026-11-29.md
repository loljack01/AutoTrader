# Test 14 (B1) figé le 29/11/2026 : swing « force de la bougie » (IBS), AVANT tout calcul

Décision de l'utilisateur du dimanche 29/11/2026 : « Cas 2 et OK » (règle 39) : limite de novembre levée
pour ce test en plus (comme les tests 12 et 13), et les 9 points ci-dessous validés. La limite de décembre
reste entière.

## Origine

Candidat B1 de `docs/candidats_test_decembre_2026-12-06.md` : retour à la moyenne à court terme connu
sur les indices quand la clôture est près du plus bas de la journée, en tendance haussière. Même produit
et même logique que le swing RSI(2) joué en réel, avec un autre déclencheur.

## La règle (script `scripts/test_14_ibs_swing.py`, figé avant le premier lancement)

| N° | Élément | Règle |
|---|---|---|
| 1 | Marchés, données | les 10 indices cash du swing, barres journalières en cache (depuis 2011), signaux dès que la SMA200 existe, jusqu'au vendredi 27/11/2026 inclus |
| 2 | Signal | clôture > SMA200 et IBS = (clôture - plus bas) / (plus haut - plus bas) < 0,2 |
| 3 | Entrée | à la clôture du jour du signal |
| 4 | Sortie | 1re clôture au-dessus du plus haut de la veille, ou au plus tard à la clôture du 5e jour |
| 5 | Stop | 2,5 x ATR(14) journalier sous l'entrée (comme le swing) ; une ouverture sous le stop fait sortir à l'ouverture ; le stop est testé avant la sortie de clôture |
| 6 | Positions | une par indice, 5 au plus en tout, priorité à l'IBS le plus bas ; une place se libère à la clôture du jour de sortie |
| 7 | Frais | 0,05 % du prix d'entrée par aller-retour (base du verdict) ; 0,10 % pour information |
| 8 | Lien avec le swing | stratégie séparée ; recouvrement avec le signal RSI(2) < 10 montré pour information |
| 9 | Critère | moins de 30 trades : non concluant ; total > 0 et t ≥ 3,25 (Bonferroni, 87e décision) : retenue pour un suivi en avant sans argent ; total > 0 et 2 ≤ t < 3,25 : prometteuse, décision de l'utilisateur un dimanche ; sinon rejetée |

Quel que soit le verdict : **aucun argent réel** et aucune règle de stratégie figée n'est modifiée. Code
vérifié sur des barres fictives seulement avant le figement.

## Résultat

(à remplir après le calcul)
