# Test 18 (figé le 12/12/2026) : zones de stops et niveaux calculés automatiquement, mesure principale zonestops, AVANT tout calcul

Rédigé le samedi 12/12/2026 à la demande de l'utilisateur (« Maintenant »), puis **refondu le même jour** (« Oui pour
maintenant ») avec l'amélioration n°1 de l'analyste graphique (zones de stops calculées par une règle fixe) et les
10 corrections de l'audit (`docs/audit_quatre_strategies_2026-12-12.md`, section 4).
**Statut : FIGÉ le samedi 12/12/2026** (décision de l'utilisateur : « Exécute sur les 4 dernières semaines », puis
« Oui, le test 18 » et « Figer puis calculer » ; limite de la règle 29 levée, **18e levée de décembre**). Les 5 points
à valider sont acceptés tels que proposés ci-dessous. Ce commit fige la fiche avant toute ligne de code et tout
calcul. **Premier calcul : les 4 dernières semaines (séances du 16/11 au 11/12)** ; le verdict défini plus bas porte sur
toute la période prévue (environ 61 séances, 18/09-11/12) et sera calculé ensuite, sans rien changer à la règle.
Le test 17 (triangle et retour sur le bord) reste un projet distinct.

## Pourquoi

- zonestops (règle 82) est la version la mieux placée (+126 sur 46 trades en avant contre +26 pour la présentée), mais
  l'audit montre que son avantage tient à **deux épisodes** (autour de 8340 : −68 évités ; 8400-8414 : −50,5 évités ;
  ailleurs, les trades évités gagnaient +14,5), **une seule semaine de range**, et des **zones de stops écrites à la
  main**, de largeur irrégulière (1 à 10 points), non reproductibles.
- Les niveaux et zones manuels n'existent que depuis le 17/11 (zones de stops depuis le 30/11) : 10 séances mesurables.
- Une carte mécanique, calculée seulement avec les séances passées, rend environ **61 séances** rejouables
  (18/09-11/12), avec des phases de tendance, et rend le résultat reproductible. Si l'avantage disparaît avec des zones
  automatiques, c'est qu'il venait du jugement de celui qui écrit les zones : c'est en soi une réponse.
- La zonestops actuelle **n'est pas modifiée** : son suivi en avant continue jusqu'à son verdict à 100 trades.

## La carte (à figer dans `scripts/carte_liquidite.py`)

| N° | Élément | Règle |
|---|---|---|
| 1 | Données | bougies 1 minute du FCE1! des **2 séances précédentes** (J−1, J−2), 8h00-22h00, regroupées en 15 minutes ; rien de la séance jugée |
| 2 | Extrêmes | plus haut et plus bas de J−1 et de J−2 |
| 3 | Sommets et creux égaux | sommet 15m confirmé (plus haut ≥ celui des 2 bougies 15m de chaque côté, toutes finies) ; deux sommets (creux) ou plus à **2 points ou moins** l'un de l'autre, sur J−1 et J−2, forment un niveau ; niveau = moyenne |
| 4 | Chiffres ronds | multiples de 100 compris entre le plus bas de J−2/J−1 − 1 % et le plus haut + 1 % |
| 5 | Fusion | niveaux à 3 points ou moins fusionnés (zone = de l'un à l'autre) |
| 6 | Zone du niveau | extrême seul : niveau ± 1 point ; groupe de sommets ou creux : du plus bas au plus haut du groupe ± 1 point ; chiffre rond : ± 1 point |
| 7 | Rôle | au-dessus de la dernière cotation de J−1 : résistance ; au-dessous : support ; tous les niveaux à ±1,5 % de la dernière cotation sont gardés (pas de note, pas de choix) |
| 8 | **Zone de stops** | résistance (sommet) : **de + 0,5 à + 5 points** au-dessus du bord haut (stops des vendeurs) ; support (creux) : **de − 0,5 à − 5 points** sous le bord bas (stops des acheteurs) ; chiffre rond : **± 2 points** autour du multiple de 100, sens selon sa position par rapport à la dernière cotation |
| 9 | Pivots (pas d'entrée au milieu) | aucun : la carte automatique n'en produit pas |
| 10 | Cibles de secours (au-delà des niveaux du jour) | plus haut et plus bas des 20 séances précédentes, zone ± 1 point (remplace les zones « plusieurs mois » écrites à la main) |
| 11 | Heure | carte calculée après 22h00 la veille ; jamais modifiée pendant la séance |

Largeurs fixées d'avance, sans réglage après calcul.

## Ce qui est rejoué (outil `scripts/rejeu_fce1.py` inchangé, seule la source des niveaux et des zones change)

| Version | Rôle dans le test |
|---|---|
| **zonestops (règle 82) avec la carte automatique** | **mesure principale** |
| Minute + R1 + R4 (présentée) avec la carte automatique | comparaison du verdict |
| V2 (règle 78) avec la carte automatique | information |
| zonestops et présentée avec la carte manuelle (17 séances communes) | information |

Période : les séances du cache 1 minute qui ont 2 séances complètes avant elles, soit environ 61 séances du 18/09 au
11/12/2026. 1 point de frais. Annonces : heures fournies du 01 au 11/12 seulement ; avant, l'exclusion autour des
annonces n'est pas appliquée et c'est noté.

## Critère (fixé avant tout calcul)

- t calculé **par trade** (net de chaque trade), comme pour le verdict du suivi.
- Moins de 30 trades de zonestops : **non concluant**.
- zonestops avec la carte automatique : total net > 0, **meilleur que la présentée avec la même carte**, et t ≥ seuil
  de Bonferroni du registre au figement (**3,42** au 12/12, à recalculer) : **retenue**, la carte automatique est alors
  calculée chaque soir à côté de la carte manuelle pour un suivi en avant sans argent ; total > 0, meilleure que la
  présentée et 2 ≤ t < seuil : **prometteuse**, décision de l'utilisateur un dimanche ; sinon **rejetée**.
- Informations sans effet sur le verdict :
  - résultat **sans les entrées avant 9h00**, et avec **2 points de frais avant 9h00** ;
  - septembre-novembre contre décembre ; calls et puts ; avant frais ; sans les 3 meilleures séances ; pire écart ;
  - trades évités par zonestops, regroupés par zone (l'avantage tient-il à quelques endroits ?) ;
  - accord avec la carte manuelle sur les 17 séances communes (part des niveaux manuels à 5 points ou moins d'un
    niveau automatique) ;
  - cartes construites **à cheval sur une échéance** (18/09, 16/10, 20/11 : J−1 ou J−2 sur l'ancien contrat) signalées,
    résultat avec et sans ces séances.

## Garde-fous

- Vérification du script sur des barres fictives seulement avant le figement (pas de données de marché).
- Aucun réglage après calcul (séances, égalité à 2 points, largeurs 0,5-5 et ± 2, ±1,5 %, cibles de secours) : tout
  changement serait un nouveau test.
- La carte manuelle reste celle qui fait foi pour l'analyse de séance (skill `analyse-fce1`) et la zonestops en suivi,
  tant qu'aucune décision écrite ne la remplace.
- Quel que soit le verdict : **aucun argent réel** (règle 70) et aucune règle figée n'est modifiée sans décision écrite
  de l'utilisateur dans `docs/regles_execution.md`.
- Les améliorations 2 (ne bloquer que les retournements), 3 (gain au moins égal au risque) et 4 (pas d'entrée
  12h00-15h30) de l'analyste ne sont **pas** dans ce test : elles n'auraient d'objet que si celui-ci tient.

## Points validés le 12/12/2026 (acceptés tels que proposés)

1. 2 séances passées (J−1, J−2) pour la carte ?
2. Zones de stops de 0,5 à 5 points au-delà des sommets et creux, ± 2 points autour des multiples de 100 ? (Attention :
   ± 2 points autour d'un multiple de 100 bloque aussi les rebonds pris exactement sur ce chiffre rond.)
3. Tous les niveaux à ±1,5 % gardés, sans note ni sélection ?
4. zonestops comme mesure principale, la présentée comme comparaison, la V2 en information ?
5. Compte dans la limite de quel mois : décembre (18e levée) ou test de janvier ? S'il n'y a qu'un test en janvier,
   ma recommandation est ce test 18 plutôt que le 17.

## Premier calcul : 20 séances du 16/11 au 11/12/2026 (12/12/2026, après le figement)

`python3 -W ignore scripts/test_18_carte_liquidite.py 2026-11-16 2026-12-11 --annonces …` (annonces du 01 au 11/12) ;
trades dans `data/backtests/test18_carte_auto_16nov_11dec.json`. Cartes à cheval sur l'échéance du 20/11 : 23 et 24/11.
La carte automatique compte 9,2 niveaux par séance en moyenne (contre 4 à 5 à la main) ; 69 des 120 niveaux manuels
sont à 5 points ou moins d'un niveau automatique.

| Version (carte automatique) | Trades | Gagnants | Net | R | t par trade | Sans les 2 séances d'échéance |
|---|---|---|---|---|---|---|
| **zonestops (mesure principale)** | 87 | 39 | **+15,5** | −6,45 | **0,12** | 77 / +25,5 |
| Présentée (comparaison) | 202 | 91 | **−258,5** | −42,21 | −1,66 | 186 / −125,5 |
| V2 (information) | 54 | 21 | +133,5 | +8,99 | 0,75 | 44 / +192,5 |

Informations : zonestops sans les entrées avant 9h00 +11 ; avec 2 points de frais avant 9h00 +8,5 ; novembre +58,5,
décembre −43 ; calls −157, puts +172,5 ; sans ses 3 meilleures séances −129 ; pire baisse −103,5. zonestops évite 118
trades de la présentée (−225,5 au total), répartis sur une vingtaine d'endroits (plus seulement deux) ; 9 trades nouveaux
(+36). V2 : novembre +131,5, décembre +2 ; sans ses 3 meilleures séances −78.

Sur les 17 séances communes avec la carte manuelle :

| Version | Carte automatique | Carte manuelle |
|---|---|---|
| zonestops | 67 / +23 | 124 / +214 (identique à la présentée avant le 30/11) |
| Présentée | 165 / −152 | 147 / +83 |
| V2 | 38 / +128,5 | 46 / +128,2 |

Lecture (provisoire, le verdict porte sur environ 61 séances) :
- **Avec la carte automatique, la présentée s'effondre** (−258,5) : la carte manuelle apporte beaucoup à la présentée.
- **zonestops protège toujours** : elle évite 118 trades perdants en moyenne, cette fois répartis sur tout le range,
  pas seulement deux endroits. Mais son résultat propre est presque nul (+15,5, t 0,12) : sur ces 4 semaines, elle
  serait « rejetée » (t < 2), bien qu'elle batte la présentée.
- **La V2 ne dépend pas de la carte** : +128,5 avec la carte automatique contre +128,2 avec la manuelle sur les mêmes
  séances ; mais presque tout vient de novembre, et elle perd sans ses 3 meilleures séances.

## Calcul complet et VERDICT : 61 séances du 18/09 au 11/12/2026 (12/12/2026)

Même script, même règle, sans aucun changement (`… 2026-09-18 2026-12-11`) ; trades dans
`data/backtests/test18_carte_auto_18sep_11dec.json`. Cartes à cheval sur une échéance : 21-22/09, 19-20/10, 23-24/11.
9,8 niveaux automatiques par séance en moyenne.

| Version (carte automatique) | Trades | Gagnants | Net | R | t par trade | Sans les 6 séances d'échéance |
|---|---|---|---|---|---|---|
| **zonestops (mesure principale)** | 320 | 130 | **−299,5** | −33,00 | **−1,22** | 284 / −190 |
| Présentée (comparaison) | 638 | 267 | **−923,5** | −113,50 | −3,05 | 584 / −620 |
| V2 (information) | 198 | 71 | −18,2 | −6,47 | −0,06 | 174 / +114,5 |

Par mois (net) : zonestops septembre +4, octobre **−366,5**, novembre +106, décembre −43 ; présentée −49,5 / −644,5 /
−84,5 / −145 ; V2 −88 / −88,5 / +156,2 / +2.
Informations zonestops : sans les entrées avant 9h00 −255,5 ; 2 points de frais avant 9h00 −323,5 ; calls −275, puts
−24,5 ; sans ses 3 meilleures séances −550,5 ; pire baisse −423. zonestops évite 343 trades de la présentée (−572,5) et
en ajoute 38 (+84,5).

**VERDICT (critère figé) : REJETÉE.** zonestops avec la carte automatique a plus de 30 trades, bat la présentée avec la
même carte (−299,5 contre −923,5), mais son total est négatif (condition « total net > 0 » non remplie) et t = −1,22.

Lecture :
- Le filtre « pas d'entrée dans une zone de stops » est utile de façon générale : il évite 343 trades qui perdent
  −572,5 au total, sur trois mois et plusieurs régimes. Mais il ne suffit pas à rendre gagnante une méthode d'entrée
  sur des niveaux mécaniques.
- La présentée avec des niveaux mécaniques perd fortement (−923,5, t −3,05), surtout en octobre : le résultat positif de
  la présentée et de zonestops en suivi dépend du choix des niveaux fait à la main chaque soir, qui ne peut pas être
  rejoué sur le passé.
- La V2 est à l'équilibre sur trois mois (−18,2 ; +114,5 sans les séances d'échéance) : elle ne perd pas avec des
  niveaux mécaniques, mais ne montre pas d'avantage hors de novembre.
- Conséquences : la carte automatique n'est pas mise en suivi ; la zonestops manuelle (règle 82) continue son suivi en
  avant jusqu'à son verdict à 100 trades, sans changement ; aucune règle n'est modifiée ; aucun argent réel.
