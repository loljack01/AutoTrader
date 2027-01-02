# Test 30 : changement de structure sur les mouvements de la séance (figé le mardi 22/12/2026, avant tout calcul)

Décision de l'utilisateur (22/12/2026 vers 20h55, après avoir listé les 5 mouvements de la journée : « Call 8210 a
8329, Put 8329 a 8270, Call 8279 a 8302, Put 8302 a 8275, Call 8275 a 8316 », puis « il faut aussi prendre les
mouvements de la séance en cours ») : « Je lève la limite maintenant » (règle 29 : limite levée pour ce seul test,
30e levée de décembre), règle « Changement de structure », fixing « Garder R4 ».

Rappel lu dans le suivi avant la décision (pas un calcul nouveau) : balayage (retournement sur l'extrême du jour, R1
levé) 162 trades −344,5 au 21/12 ; niveauxjour 75 trades −19 ; bougies 31 trades +4 ; bornes 117 trades +26,5. Le test
entre donc APRÈS la confirmation du retournement, jamais sur l'extrême lui-même.

## Règle (version `structure`, `scripts/rejeu_fce1.py`)

- **Sommets et creux de la séance** : zigzag causal de 12 points sur les barres 1 minute depuis 8h00, exactement celui
  de la règle 79 (niveauxjour) : un sommet (creux) est confirmé à la clôture de la minute où le prix s'en est éloigné de
  12 points ou plus.
- **Montage haussier** : les trois derniers points confirmés sont un creux L1, un sommet H, puis un creux L2 avec
  L2 > L1 (creux plus haut). **Entrée CALL** à la première clôture de minute strictement au-dessus de H, à partir de la
  minute qui confirme L2 (comprise). Le montage est annulé si un nouveau point est confirmé avant l'entrée ou si une
  clôture de minute passe sous L2.
- **Montage baissier** (symétrique) : sommet H1, creux L, sommet H2 avec H2 < H1 (sommet plus bas) ; **entrée PUT** à la
  première clôture strictement sous L ; annulé par un nouveau point confirmé ou une clôture au-dessus de H2.
- Chaque montage ne sert qu'une fois.
- **Stop** : 2 points au-delà du creux plus haut (L2 − 2) ou du sommet plus bas (H2 + 2).
- **Cible** : le premier niveau connu dans le sens du trade parmi les zones du jour écrites la veille, les zones de
  plusieurs mois et les sommets et creux de la séance déjà confirmés (zone de 2 points de chaque côté, comme la règle
  79) ; depuis l'intérieur d'une zone, son bord opposé (fonction `target` de la version présentée). Pas de trade si la
  cible est absente ou à 3 points ou moins.
- **Sortie** : cible, stop (prioritaire si les deux sont touchés dans la même minute) ou 22h00 ; 1 point de frais.
- **Heures** : entrées de la clôture de 8h15 à 21h30 ; aucune entrée de 17h15 à 17h45 (R4, gardée) ; exclusions de la
  règle 35 comme la version présentée (15h30-15h45, 17h30-17h35, 15 minutes autour des annonces fournies). R1 ne
  s'applique pas : l'entrée est une cassure dans le sens du nouveau mouvement, pas un retournement.
- **Version complète** = la version présentée (bornes, règle 101), inchangée, à laquelle s'ajoutent ces trades, avec
  une position à la fois : un trade de structure n'est pris que si aucune position n'est ouverte ; pendant un trade de
  structure, la présentée ne prend aucune entrée ; si les deux signalent à la même minute, la présentée passe en
  premier.

## Jugement (en avant seulement)

- Comptée à partir de la séance du **mercredi 23/12/2026**. La séance du 22/12, d'où vient l'idée, est montrée à part et
  n'est pas enregistrée. Aucun calcul sur les séances passées.
- Verdict à 100 trades clos de la version complète : total positif, meilleur que la version présentée sur les mêmes
  séances, t de la différence journalière (structure − présentée) ≥ seuil du registre (3,46 au 22/12, 185 décisions) :
  réussie ; 2 ≤ t < seuil : prometteuse ; sinon rejetée. Les deux seuils sont affichés (règle 99).
- Aucun argent réel (règle 70). Aucune autre version n'est modifiée ; les tests 29 (ecartouv) et 30 sont suivis
  séparément, chacun contre la présentée.
