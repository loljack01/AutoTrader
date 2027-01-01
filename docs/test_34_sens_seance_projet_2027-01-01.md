# Test 34 (PROJET) : ne pas prendre de call quand la séance baisse, ni de put quand elle monte

Statut : **projet, non figé, rien calculé** (règle 107, décision de l'utilisateur du 01/01/2027 ; limite de la règle 29
levée pour trois tests). Figé, inscrit au registre et calculé seulement après validation écrite le dimanche 03/01/2027.

## Défaut constaté (30/12, cinq experts d'accord)

Bornes lit chaque zone sans le sens de la séance : le 30/12, 4 trades sur 5 du matin étaient des calls (08:42, 09:15,
10:45, 12:46) dans un escalier de sommets et creux descendants sous la VWAP (−33 net). Contre-exemple déjà connu : le
31/12, le call de 12:21 a gagné +11,5 après des creux montants (8347, 8353, 8355,5).

## Règle proposée (« selon la séance », choix de l'utilisateur)

- Tout est identique à bornes (règles 43, 49, 65, 101), y compris R1 et R4.
- Séance en baisse = le dernier sommet confirmé du zigzag 12 points (règle 79, barres closes seulement) est plus bas que
  le sommet confirmé précédent ET la clôture de la minute d'entrée est sous la VWAP du jour : **aucun call**.
- Séance en hausse = le dernier creux confirmé est plus haut que le creux confirmé précédent ET la clôture est au-dessus
  de la VWAP : **aucun put**.
- Sinon (pas encore deux sommets ou deux creux confirmés, ou conditions mêlées) : rien n'est bloqué.
- Les entrées écartées sont affichées « BLOQUE : contre la séance ».

Revue des contre-exemples du 01/01/2027 (5 analystes) : aucune condition ajoutée (choix « Consensus » : pas d'accord
entre analystes). Constat vérifié : tel qu'écrit, le filtre bloque le call perdant du 30/12 à 12:46 mais laisse
passer ceux de 08:42 (aucun sommet confirmé) et de 09:15 (clôture 0,96 point au-dessus de la VWAP) ; il ne bloque pas
le call gagnant du 31/12 à 12:21. La VWAP est calculée au prix typique depuis 8h00, sans arrondi (10:45 le 30/12 se
joue à 0,01 point).

## Mesure et verdict (à confirmer dimanche)

Identiques au test 33 : référence bornes sur les mêmes séances, t de la différence journalière ; phase 1 sur
01/12-31/12/2026 à titre d'étape ; phase 2 en avant dès le 04/01/2027 jusqu'à 100 trades ; RÉUSSI si total > bornes et
t ≥ seuil du registre recalculé à l'inscription, PROMETTEUR si 2 ≤ t < seuil, sinon REJETÉ.

## Limite connue

Le zigzag confirme un sommet avec retard (12 points de recul) : au début d'un retournement, la séance peut encore être
lue « en hausse » ; le filtre ne bloque rien avant deux sommets ou deux creux confirmés.
