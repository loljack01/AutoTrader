# Test 35 (PROJET) : R1 jugé sur la structure au lieu des 60 dernières minutes

Statut : **projet, non figé, rien calculé** (règle 107, décision de l'utilisateur du 01/01/2027 ; limite de la règle 29
levée pour trois tests). Figé, inscrit au registre et calculé seulement après validation écrite le dimanche 03/01/2027.

## Défaut constaté

R1 (règle 49) interdit un retournement contre le mouvement des 60 dernières minutes. Le 30/12, il a bloqué les puts de
rejet de 09:07, 10:35, 10:38 et 10:57, au moment où la structure devenait baissière (sommets 8431,5, 8428,5, 8425) ;
le prix est ensuite tombé de 8425 à 8398,5. Contre-exemple : le 31/12, il a bloqué les calls de 08:31 et 08:43 avant un
rebond jusqu'à 8386,5 ; et le 30/12 il a bloqué à juste titre les calls de 13:13 et 13:15.

## Règle proposée (proposée par les experts smart money, Elliott et graphique pur)

- Tout est identique à bornes (règles 43, 65, 101), y compris R4 ; seule la définition de R1 change.
- Nouveau R1 : un **put** de retournement est bloqué seulement si le dernier creux confirmé du zigzag 12 points (règle
  79, barres closes) est plus haut que le précédent (structure haussière) ; un **call** de retournement est bloqué
  seulement si le dernier sommet confirmé est plus bas que le précédent (structure baissière).
- Tant qu'il n'y a pas deux sommets confirmés (pour un call) ou deux creux confirmés (pour un put) dans la séance, R1
  se juge sur la VWAP (condition ajoutée le 01/01/2027, consensus de 3 analystes sur 5, choix « Consensus ») : un call
  de retournement n'est bloqué que si la clôture de la minute est sous la VWAP du jour, un put que si elle est
  au-dessus. Marge observée sur les contre-exemples du 31/12 (08:31, 08:43) : 0,9 point seulement.
- Les cassures ne sont pas concernées (comme aujourd'hui, R1 ne vise que les retournements).

## Mesure et verdict (à confirmer dimanche)

Identiques aux tests 33 et 34 : référence bornes sur les mêmes séances ; phase 1 sur 01/12-31/12/2026 à titre d'étape ;
phase 2 en avant dès le 04/01/2027 jusqu'à 100 trades ; RÉUSSI si total > bornes et t ≥ seuil du registre recalculé à
l'inscription, PROMETTEUR si 2 ≤ t < seuil, sinon REJETÉ.

## Limite connue

Défauts relevés le 01/01/2027 : la règle libère aussi le put du 31/12 à 11:38 (semblable au perdant de 11:44) et
les calls du 30/12 à 16:34, 16:55 et 18:16 (sommet 8420 au-dessus de 8411,5), tous perdants en lecture approchée.


Les tests 34 et 35 utilisent la même structure (zigzag 12 points) : leurs résultats seront liés. Ils restent jugés
séparément ; une combinaison éventuelle serait un nouveau test (règle 29).
