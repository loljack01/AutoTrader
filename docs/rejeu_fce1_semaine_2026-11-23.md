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

## Analyse du 23/11 et du 26/11 (29/11)

**Lundi 23/11 : journée de tendance haussière.** Règlement du 20/11 7934,5 (après la chute à 7866,5) ;
ouverture 7944, plus bas 7942 à 8h00, plus haut 8079 à 19h25, règlement 8050,5 (+1,5 %), volume normal
(53 898). La hausse se fait par paliers : range 7953-8004 jusqu'à 14h50, cassure à 14h55 (volume 801),
puis 8031, 8051,5, 8060, 8066,5, 8079. Cause de la hausse non vérifiée. Le rejeu perd −15,5 : ses 3 puts
vont contre la tendance du jour (−55,5 à eux trois, dont 10h30 gardé 4h25 après avoir manqué sa cible d'un
point, et 9h15 avec un stop de 23,5 points) ; les calls dans le sens de la hausse gagnent (+40).

**Jeudi 26/11 : jour férié américain (Thanksgiving), marché étroit.** Ouverture 8119,5 en écart de +132
sur le règlement du 25/11 (7987,5) ; plus bas 8096 à 8h59 (faux passage sous 8100), plus haut 8151 à 11h00,
puis range 8106-8137,5 tout l'après-midi ; volume 23 584, la moitié d'un jour normal. Le rejeu perd −41 :
16 trades et 8 stops, presque tous au milieu du range (allers-retours sur 8116,5 et 8129-8138), deux puts
contre la remontée du matin, un call acheté à 5 points du plus haut (−22,5, cible manquée de 3,5 points) et
un call gardé le soir sans volume jusqu'au stop de 21h59 (−19).

**Causes récurrentes (12 perdants ajoutés à `data/journal_perdants_fce1.csv`)** :
- trades contre la tendance du jour (23/11 : 3 puts ; 26/11 : 2 puts contre le rebond du matin) ;
- allers-retours au milieu d'un range ou sur un pivot traversé plusieurs fois (26/11) ;
- cibles manquées de peu (1 point le 23/11, 3,5 points le 26/11) puis position gardée jusqu'au stop ;
- stops très larges (21 à 26 points) ou très serrés (3 points) ;
- séances anormales : ouverture hachée 8h-9h, jour férié américain, soirée sans volume.

Constat, pas une règle : chaque filtre tiré de ces causes serait un nouveau test (règle 29).
