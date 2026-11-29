# Test 15 (B2) figé le 29/11/2026 : tenue de nuit (clôture → ouverture), AVANT tout calcul

Décision de l'utilisateur du dimanche 29/11/2026 : « Cas 2, OK, pas de courtage » (règle 40) : limite de
novembre levée pour ce test en plus (comme les tests 12 à 14), fiche validée. Écart achat-vente des turbos
donné par l'utilisateur : 0,01 € (turbo CAC, parité 100 : 1 point d'indice, ≈ 0,012 %).

## La règle (script `scripts/test_15_tenue_de_nuit.py`, figé avant le premier lancement)

| N° | Élément | Règle |
|---|---|---|
| 1 | Marchés, données | les 10 indices cash, journalier en cache depuis 2011, dernière nuit 26/11 → 27/11/2026 |
| 2 | Signal | chaque soir où la clôture est au-dessus de la SMA200 |
| 3 | Entrée, sortie | achat à la clôture, revente à l'ouverture de la séance suivante (week-ends et fériés compris) |
| 4 | Frais | 0,02 % par nuit (écart 0,01 € + financement du turbo) pour le verdict ; 0,05 % pour information |
| 5 | Courtage | aucun (utilisateur) |
| 6 | Positions | une par indice, tous les indices éligibles tenus ensemble |
| 7 | Mesure | rendement en % de l'indice ; les nuits des indices étant corrélées, le t est calculé sur la série quotidienne du rendement net moyen des indices tenus chaque nuit (portefeuille à parts égales) |
| 8 | Critère | moins de 30 nuits : non concluant ; moyenne nette > 0 et t ≥ 3,25 : retenue pour un suivi en avant sans argent ; moyenne > 0 et 2 ≤ t < 3,25 : prometteuse, décision de l'utilisateur un dimanche ; sinon rejetée |

Précision ajoutée au point 7 avant calcul (le choix du t sur le portefeuille est plus prudent que sur les
nuits mises bout à bout, qui serait gonflé par la corrélation ; ce dernier est montré pour information).
Quel que soit le verdict : **aucun argent réel**, aucune stratégie figée modifiée. Code vérifié sur des
barres fictives seulement avant le figement.

## Résultat

(à remplir après le calcul)
