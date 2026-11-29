# Test 16 figé le 29/11/2026 : filtres F1 à F4 sur le rejeu du FCE1, suivi EN AVANT

Décision de l'utilisateur du dimanche 29/11/2026 : « B » : les remarques tirées des trades perdants du
27/11 ne sont PAS testées sur le passé (elles en viennent) mais appliquées en avant, à partir de la séance
du lundi 30/11, dans chaque rejeu, à côté de la méthode de base. C'est le test de décembre (règle 29) ;
l'utilisateur confirme formellement le dimanche 6/12 (sinon le suivi s'arrête et rien n'est jugé).

## La règle (script `scripts/rejeu_fce1.py`, figé avant toute donnée en avant)

Méthode de base : celle du rejeu causal (règles 37, 41, 42 ; niveaux enregistrés la veille, entrée à la
clôture 15m, stop 2 points derrière, sortie à la première zone, 22h00 au plus tard, 1 point de frais).

Version filtrée = base + :
| Filtre | Règle |
|---|---|
| F1 | un retournement exige une clôture à au moins 2 points au-delà du bord de la zone (les cassures, déjà à 3 points, ne changent pas) |
| F2 | **supprimé avant le départ du suivi** (voir l'amendement ci-dessous) |
| F3 | pas de put si les 3 derniers creux isolés 15m de la séance montent ; pas de call si les 3 derniers sommets isolés baissent |
| F4 | pas d'entrée dans les 15 minutes avant une annonce de forte importance (heures du calendrier du plan de 8h38, passées par `--annonces`) ; si les heures manquent, F4 n'est pas appliqué et la ligne le note |

La version filtrée a sa propre position, indépendante de la base. Les trades des deux versions sont
ajoutés chaque séance à `data/suivi_test16_filtres.csv` (`--suivi`, une fois par date, à partir du 30/11).

## Critère (fixé avant toute donnée en avant)

- Contrôle à 30 trades clos de la version filtrée : si son total net est ≤ 0 OU inférieur au total net de
  la base sur les mêmes séances : **rejetée** (arrêt du suivi). Sinon : **prometteuse**, le suivi continue.
- Verdict à 100 trades clos de la version filtrée : total net > 0, meilleur que la base sur les mêmes
  séances, et t ≥ 2 sur les trades filtrés : **retenue** pour la lecture des séances (pas d'argent réel
  sans décision écrite de l'utilisateur) ; sinon **rejetée**.
- Aucun réglage des filtres pendant le suivi (tout changement serait un nouveau test).

Contrôle de fonctionnement sur le 27/11 (séance d'origine des filtres, donc sans valeur de preuve) : base
13 trades +34,25 nets ; filtrée 7 trades +36,00 nets. Même sur le jour dont ils viennent, les filtres
n'améliorent presque rien (ils retirent aussi des gagnants) : la probabilité de succès est faible.

## Amendement avant le départ du suivi (dimanche 29/11/2026, avant toute donnée en avant)

Décision de l'utilisateur « Corrige le f2 » puis « 1 » : F2 (zone pivot) est supprimé ; la version filtrée
garde F1, F3 et F4. Raison : sur le 27/11, F2 retirait 3 des 4 gagnants bloqués (8h15, 10h15, 14h00). Cet
ajustement est fait sur la journée d'origine ; le verdict reste jugé uniquement sur les séances à partir du
30/11. Contrôle de fonctionnement sur le 27/11 (sans valeur de preuve) : base 13 trades +34,25 nets ;
version filtrée F1-F3-F4 : 9 trades +52,00 nets. Plus aucun changement de filtre jusqu'au verdict.

Aucun argent réel ; aucune stratégie figée modifiée.
