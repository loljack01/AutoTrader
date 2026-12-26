# Test 32 : faux passage des niveaux automatiques de la veille (figé le samedi 26/12/2026, avant tout calcul)

Décision de l'utilisateur (26/12/2026) : « Exécute A et B », puis « Je lève la limite pour A et B » (règle 29 levée
pour ce test, 32e levée de décembre). Proposition B du spécialiste des systèmes (`docs/avis_experts_2026-12-26.md`) :
mesurer l'avantage de niveaux qui ne dépendent d'aucun choix manuel.

## Données (constat avant calcul)

L'historique 1 minute du FCE1! disponible est le cache `data/cache/FCE1_1m.csv` : 72 séances, du 16/09 au 24/12/2026
(il n'existe pas de 1 minute plus ancien ; le 5 minutes ne couvre que du 24/08 au 12/11). Avec deux niveaux et au plus
un trade par niveau et par jour, l'historique donne au plus environ 140 trades, moins que les 300 voulus. Le test a donc
deux phases (voir plus bas).

## Règle (script `scripts/test_32_niveaux_veille.py`)

- **Niveaux** : H et B = plus haut et plus bas de la séance précédente du FCE1! (8h00 jusqu'à sa fin de séance, 14h00
  les 24/12 et 31/12), sur les barres 1 minute. Aucun niveau choisi à la main.
- **Changement de contrat** : pas de trade le jour d'échéance (3e vendredi du mois) ni quand la séance précédente
  manque dans les données.
- **Signal PUT** : à partir de 8h00, la première barre dont le plus haut atteint H + 1 ouvre le dépassement ; le signal
  est la première clôture de minute strictement sous H après ce dépassement, si cette minute commence entre 8h15 et
  10h59. **Entrée** à l'ouverture de la minute suivante. **CALL** symétrique : plus bas ≤ B − 1, puis clôture
  strictement au-dessus de B.
- **Stop** : extrême atteint depuis le début du dépassement jusqu'à la minute du signal, + 2 points (PUT) ou − 2 points
  (CALL). **Cible** : 1R (même distance que le stop, de l'autre côté). Si stop et cible sont touchés dans la même minute,
  le stop compte. **Sortie forcée** à 12h00 (clôture de la minute 11h59).
- Au plus un trade par niveau et par jour ; une position à la fois (un signal pendant une position est ignoré).
- **Frais** : 2 points par aller-retour (1 point de frais + 1 point de glissement). Résultats en points et en R.

## Phases et verdict

- **Phase 1** : une seule exécution sur tout l'historique 1 minute disponible (17/09-24/12/2026), sans réglage.
  Résultat donné à titre d'étape, sans verdict, sauf échec net : si l'espérance nette est négative ET le t par jour
  ≤ −2, le test est **REJETÉ** dès la phase 1.
- **Phase 2** : suivi en avant à partir du 28/12/2026 avec la même règle, jusqu'à 300 trades au total.
- **Verdict à 300 trades** : **RÉUSSI** si l'espérance nette > 0, t par jour ≥ seuil du registre (3,46), chaque moitié
  chronologique positive et CALL comme PUT ≥ 0 ; **PROMETTEUR** si l'espérance nette > 0 et 2 ≤ t < seuil ; sinon
  **REJETÉ**. Un rejet ne change aucune autre version sans décision écrite de l'utilisateur.
- Précision écrite avant le premier calcul (même jour) : le « t par jour » se calcule sur tous les jours éligibles,
  les jours sans trade comptant pour 0 ; les moitiés chronologiques se coupent au nombre de trades.
- Aucun argent réel (règle 70).
