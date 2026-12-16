# Test 17 (projet) : cassure de triangle puis retour sur le bord cassé, AVANT tout calcul

Rédigé le samedi 12/12/2026 à la demande de l'utilisateur (« Rédige maintenant pour test »). **Statut : projet,
non figé et non calculé.** Il ne devient le test figé qu'après validation écrite de l'utilisateur un dimanche
(règle 29 ; le prochain est le 13/12). Le calcul n'a lieu qu'après le commit qui fige cette fiche et le script.

## Origine

Rejeu de l'arbre (règle 81) sur les 63 séances du cache 1 minute (`docs/rejeu_fce1_17nov_11dec_2026-12-12.md`) :
sans filtre, 16 triangles, 16 trades, −44 points ; avec un objectif à 2 hauteurs, −106. Sur les 16 trades,
l'objectif est **toujours plus proche que le stop** (exemples : 16/09 risque 31 pour 5 de gain possible ; 10/12
risque 43 pour 30), car on entre à la clôture de la cassure, loin du dernier creux. L'idée : garder le signal
mais entrer au retour sur le bord cassé, avec un stop court, pour que l'objectif dépasse le risque.

**Précédent à connaître : le test 13** (cassure puis retest d'une borne, `docs/test_13_cassure_retest_fige_2026-11-28.md`)
a été **rejeté** : 143 trades, −24,87R avec 3 points de frais, t −1,70 ; avant frais +0,11R par trade. Ce projet en
est proche ; il en diffère par les bornes (bords de triangle trouvés dans la séance, pas niveaux connus à 8h00),
l'entrée (ordre limite sur le bord, pas clôture d'une bougie de retest), l'objectif (hauteur du triangle) et
les frais (1 point depuis la règle 41, au lieu de 3). Probabilité de succès jugée faible.

## La règle (à figer dans `scripts/test_17_triangle_retour_bord.py`)

| N° | Élément | Règle |
|---|---|---|
| 1 | Données | cache 15m du FCE1! du 22/05 au 11/12/2026 (environ 140 séances), séance 8h00-22h00 ; le cache 1 minute (depuis le 16/09) sert seulement à l'ordre des événements dans une bougie (point 8) |
| 2 | Triangle et cassure | détection identique à la règle 81 : sommets et creux 15m à 2 bougies de chaque côté, dans la même séance, sur les 16 dernières bougies ; ascendant = deux derniers sommets à 3 points ou moins et creux montant d'au moins 3 points ; descendant symétrique ; cassure = première clôture 15m au-delà du bord (la précédente en deçà) |
| 3 | Filtres | **aucun** (ni volume, ni RSI, ni MACD) pour le verdict ; le résultat avec les filtres de la règle 81 est donné pour information |
| 4 | Retour | dans les 8 bougies 15m (2 heures) qui suivent la clôture de cassure ; une clôture 15m revenue de plus de 2 points à l'intérieur du triangle annule le montage avant l'entrée |
| 5 | Entrée | ordre limite à 1 point au-delà du bord (call : bord + 1 ; put : bord − 1), exécuté quand le prix le touche |
| 6 | Stop | 4 points de l'autre côté du bord (risque de 5 points au prix d'entrée) |
| 7 | Objectif | bord ± hauteur du triangle (comme la règle 81) ; pas de trade si l'objectif est à moins de 1 R (5 points) |
| 8 | Ordre des événements | avec le 1 minute : ordre réel ; sans le 1 minute (avant le 16/09), si la bougie d'exécution touche aussi le stop, c'est un stop ; stop et objectif dans la même bougie : stop d'abord |
| 9 | Heures et frais | cassures sur les clôtures de 8h15 à 21h30 ; pas de cassure ni d'entrée pendant 17h15-17h45 (R4) et aux exclusions de la règle 35 (heures d'annonces quand elles sont connues) ; ordre annulé à 21h45 ; sortie au plus tard à 22h00 ; **1 point de frais** ; une position à la fois |
| 10 | Comparaison | sur les mêmes triangles : entrée à la clôture de cassure (règle 81 sans filtre, objectif 1 hauteur) |
| 11 | Critère | moins de 30 trades : **non concluant** (suivi en avant sans argent jusqu'à 30 trades) ; total net > 0, meilleur que la comparaison du point 10 et t ≥ 3,42 (seuil de Bonferroni, registre) : **retenu** pour un suivi en avant sans argent ; total > 0, meilleur que la comparaison et 2 ≤ t < 3,42 : **prometteur**, décision de l'utilisateur un dimanche ; sinon **rejeté** |

Informations sans effet sur le verdict : part des triangles qui reviennent sur le bord, ce qu'ont fait ceux qui
ne reviennent pas, calls et puts séparés, résultat avant frais, sans les 3 meilleurs trades, pire écart, motifs
de sortie, version avec les filtres de la règle 81.

## Garde-fous

- Vérification du script sur des barres fictives seulement avant le figement (pas de données de marché).
- Aucun réglage après calcul (durée du retour, distance du stop, objectif) : tout changement serait un nouveau test.
- Quel que soit le verdict : **aucun argent réel** (règle 70) et aucune règle figée n'est modifiée sans décision
  écrite de l'utilisateur dans `docs/regles_execution.md`.
- Nombre de trades attendu faible (environ 16 triangles en 3 mois, dont une partie seulement revient sur le bord) :
  un résultat « non concluant » est probable.

## Points à valider par l'utilisateur (dimanche)

1. Retour dans les 2 heures (8 bougies) ?
2. Stop à 4 points derrière le bord (risque 5 points, frais = 0,2 R) ?
3. Sans filtre pour le verdict, filtres de la règle 81 pour information ?
4. Période : tout le cache 15m (22/05-11/12) ?
5. Compte dans la limite de quel mois : décembre (16e levée) ou test de janvier ?
