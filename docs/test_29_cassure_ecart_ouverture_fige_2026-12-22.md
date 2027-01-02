# Test 29 : cassure d'une zone par l'écart d'ouverture (figé le mardi 22/12/2026, avant tout calcul)

Décision de l'utilisateur (22/12/2026 vers 8h50, après la montée de 8257,5 à 8285 sans signal) : « Oui les 3 pour
aujourd'hui », puis « Oui, je lève la limite » (règle 29 : limite levée pour ce seul test, 29e levée de décembre),
définition « Cassure par l'écart », jugement « En avant seulement ».

## Règle (version `ecartouv`, `scripts/rejeu_fce1.py`)

- Zones : les zones du jour écrites la veille dans `data/niveaux_cles.csv` (fixées avant 8h00), comme la version
  présentée.
- Écart haussier : la dernière clôture de la séance précédente (dernière barre 1 minute avant 8h00) est au plus au
  bord haut d'une zone, et l'ouverture de 8h00 est au-dessus de ce bord haut. Écart baissier : dernière clôture au
  moins au bord bas, ouverture de 8h00 sous ce bord bas. Si l'écart traverse plusieurs zones, la zone retenue est la
  dernière traversée (la plus proche de l'ouverture).
- Entrée : à la clôture de la minute 8h14 (décision de 8h15), si cette clôture est encore au-delà du bord franchi de
  3 points au moins (bord haut + 3 pour un call, bord bas − 3 pour un put) : CALL (écart haussier) ou PUT (écart
  baissier) à ce cours.
- Stop : 2 points de l'autre côté de la zone (bord bas − 2 pour un call, bord haut + 2 pour un put).
- Cible : la première zone touchée, comme la version présentée (zones du jour, sinon zones de plusieurs mois ; depuis
  l'intérieur d'une zone, son bord opposé) ; pas de trade si la cible est à 3 points ou moins.
- Sortie : à la cible, au stop (prioritaire si les deux sont touchés dans la même minute) ou à 22h00 ; 1 point de frais.
- Au plus un trade de ce type par séance. La version complète = la version présentée (bornes, règle 101) à laquelle
  s'ajoute ce trade : une position à la fois, la présentée ne prend aucune entrée avant la sortie du trade d'écart.

## Jugement (en avant seulement)

- Comptée à partir de la séance du **mercredi 23/12/2026**. La séance du 22/12, d'où vient l'idée, est montrée à part
  et n'est pas enregistrée. Aucun calcul sur les séances passées.
- Verdict à 100 trades clos de la version complète : total positif, meilleur que la version présentée sur les mêmes
  séances, t de la différence journalière (ecartouv − présentée) ≥ seuil du registre (3,46 au 22/12, 184 décisions) : réussie ;
  2 ≤ t < seuil : prometteuse ; sinon rejetée. Les deux seuils sont affichés (règle 99).
- Signal rare (au plus un par séance, seulement les jours d'écart à travers une zone) : la plupart des séances, la
  version complète est égale à la présentée.
- Aucun argent réel (règle 70). Aucune autre version n'est modifiée.
