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

## Correction du calcul d'information (26/12/2026, avant le suivi en avant)

Le premier calcul d'information (100 trades, +169,5 du 02/12 au 24/12) avait été rejoué sans les heures des annonces
de forte importance, alors que la base enregistrée chaque soir les appliquait (exclusions de la règle 35) : il n'était
pas comparable. Refait du 01/12 au 24/12 avec les heures du calendrier économique (un appel, 26/12) ; le rejeu de la
base retrouve alors exactement les chiffres enregistrés (120 trades, +153). Résultat d'information : A 101 trades,
+230,5, 67,3 % de gagnants (t 1,77) ; base 120 trades, +153 (t 1,04) ; zonestops 77 trades, +111,5 (t 0,84) ; écart
journalier A − base +77,5 (t 1,29, 16 séances). Rien ne change à la règle ni au critère : le verdict reste en avant,
à partir du 28/12. Fichier : `data/backtests/test31_information_0112_2412.txt`.
