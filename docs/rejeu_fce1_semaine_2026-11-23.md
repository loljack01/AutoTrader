# Rejeu « comme en direct » de la semaine du 23 au 27/11/2026 (FCE1)

Fait le 29/11/2026 à la demande de l'utilisateur (« Rejoue sur la semaine passée »), avec
`scripts/rejeu_fce1.py` : méthode de base de la règle 37 (niveaux connus avant la séance, entrée à la
clôture 15m, stop 2 points derrière, sortie à la première zone, 22h00 au plus tard, 1 point de frais). Lecture,
pas un test. La version filtrée du test 16 n'est PAS montrée : elle est jugée uniquement en avant, à partir du
30/11.

Corrections de l'outil faites avant ces résultats (contre la triche et les erreurs de lecture) :
- un niveau enregistré après 8h00 le jour de la séance (colonne fixe_le) est ignoré : le 24/11 et le 25/11,
  beaucoup de niveaux avaient été ajoutés pendant la séance ;
- une plage « A-B » de plus de 30 points n'est pas une zone (le 23/11, « retracement de la hausse
  7678,5-8408,5 » englobait tout).

| Séance | Niveaux connus avant 8h00 | Trades | Brut | Net (1 pt) |
|---|---|---|---|---|
| Lun. 23/11 | 15 (fixés le 20/11) | 11 | −4,5 | **−15,5** |
| Mar. 24/11 | aucun (tous ajoutés pendant la séance) | — | — | non rejouable |
| Mer. 25/11 | 2 seulement (8000-8004, 8026-8037) | 5 | +23 | **+18** |
| Jeu. 26/11 | 7 (fixés le 25/11) | 16 | −25 | **−41** |
| Ven. 27/11 | 11 (fixés le 26/11) | 13 | +47,25 | **+34,25** |
| **Semaine** | | **45** | **+40,75** | **−4,25** |

Constats :
- Sur quatre séances, la méthode est à l'équilibre avant frais par trade (+0,9 point) et légèrement négative
  après 1 point de frais : le 27/11 (+34,25) était la meilleure séance de la semaine, pas une séance type.
- Le 26/11 perd surtout par des allers-retours autour de 8116,5 et de 8129-8138 (8 stops sur 16 trades), dont
  un call à 17h45 gardé jusqu'au stop à 21h59 (−19) et un call de 10h30 (−22,5).
- Le 25/11 gagne sur un seul trade (call de 18h15 sur la cassure de 8026-8037, +72 jusqu'à 22h00) avec
  seulement deux zones connues : résultat fragile.
- Cohérent avec les tests 12 et 13 (famille « réaction aux niveaux » rejetée) : la lecture des bornes décrit
  bien une séance, mais appliquée mécaniquement elle ne gagne pas de façon régulière.
