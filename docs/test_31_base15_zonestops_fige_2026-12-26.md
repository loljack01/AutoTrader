# Test 31 : base 15 minutes + zonestops (figé le samedi 26/12/2026, avant tout calcul)

Décision de l'utilisateur (26/12/2026) : « Exécute A et B », puis, au rappel de la règle 29 (12 levées déjà en
décembre, samedi et non dimanche), « Je lève la limite pour A et B » : limite levée pour ce test (31e levée de
décembre). Proposition A de l'analyste et du trader de desk (`docs/avis_experts_2026-12-26.md`).

## Règle (version `base_zonestops`, `scripts/rejeu_fce1.py`)

- Exactement la **méthode de base 15 minutes** du test 16 (`simulate(..., filtered=False)` : décision à la clôture
  des bougies 15 minutes, niveaux du jour écrits la veille, stop 2 points au-delà de l'extrême ou de la borne cassée,
  sortie à la première zone touchée, pas de trade si la cible est à 3 points ou moins, exclusions de la règle 35, 1 point
  de frais, une position à la fois, sortie au plus tard à la fin de séance).
- **Seul ajout** : le filtre zonestops de la règle 65 B, inchangé : aucune entrée dont le prix est dans une zone de
  stops écrite la veille dans `data/niveaux_cles.csv` (`stop_zones_for(day)`).
- Aucun autre paramètre, aucune plage horaire ajoutée.

## Suivi et verdict

- En avant à partir de la séance du lundi 28/12/2026 (label `base_zonestops`). Les séances du 02/12 au 24/12 sont
  calculées une fois pour information, sans compter.
- Verdict au 100e trade clos : **RÉUSSI** si le total net est positif, si le t par trade atteint le seuil du registre
  (3,46 avec 187 décisions) et si le total dépasse, sur les mêmes séances, celui de la base 15 minutes et celui de
  zonestops ; **PROMETTEUR** si les mêmes conditions tiennent avec 2 ≤ t < seuil ; sinon **REJETÉ**.
- Aucun argent réel (règle 70). Aucun changement de règle pendant le suivi.
