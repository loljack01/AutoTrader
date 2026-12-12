# Test 18 (projet) : carte de liquidité automatique, AVANT tout calcul

Rédigé le samedi 12/12/2026 à la demande de l'utilisateur (« Maintenant »), après l'explication de l'algorithme
« comme les gros intervenants » (carte de liquidité, balayage, absorption, reprise, gestion, garde-fous).
**Statut : projet, non figé et non calculé.** Il ne devient le test figé qu'après validation écrite de
l'utilisateur un dimanche (règle 29 ; le prochain est le 13/12). Le calcul n'a lieu qu'après le commit qui fige
cette fiche et le script. Le test 17 (triangle et retour sur le bord) reste un projet distinct.

## Pourquoi

Les niveaux de la veille et leurs zones de stops sont aujourd'hui fixés à la main chaque soir
(`data/niveaux_cles.csv`, règle 59). Conséquences :
- seules 17 séances sont rejouables (17/11-11/12), alors que le cache 1 minute en contient 63 (16/09-11/12) ;
- les zones de stops n'existent que depuis le 30/11 : la V2 et zonestops ne sont mesurables que sur 10 séances ;
- le choix à la main est une source de jugement, donc de biais, impossible à rejouer à l'identique.

Une carte mécanique, calculée seulement avec les séances passées, rend toutes les séances rejouables et
reproductibles. C'est le module A de l'algorithme ; les modules B, D, E et F existent déjà dans la V2 (règle 78)
et ne sont pas modifiés.

## La règle (à figer dans `scripts/carte_liquidite.py`)

| N° | Élément | Règle |
|---|---|---|
| 1 | Données | bougies 15m du FCE1! des **3 séances précédentes** (8h00-22h00), tirées du cache 15m (depuis le 22/05) ; rien de la séance jugée |
| 2 | Sommets et creux | sommet 15m = plus haut supérieur ou égal aux 2 bougies de chaque côté ; creux symétrique |
| 3 | Regroupement | sommets (creux) à 3 points ou moins les uns des autres = un même niveau ; niveau = moyenne ; zone = du plus bas au plus haut du groupe, élargie de 1 point de chaque côté |
| 4 | Niveaux ajoutés | plus haut et plus bas de la veille ; multiples de 50 points à 1,5 % ou moins du dernier cours de la veille |
| 5 | Note d'importance | +1 par sommet ou creux du groupe ; +2 si c'est le plus haut ou le plus bas de la veille ; +1 si un multiple de 50 est dans la zone ; +1 si le niveau a été touché dans 2 des 3 séances |
| 6 | Sélection | les **5 niveaux de meilleure note** dans ±2 % du dernier cours, avec au moins 1 niveau au-dessus et 1 au-dessous (sinon le meilleur de chaque côté remplace le 5e) ; égalité : le plus proche du dernier cours |
| 7 | Rôle | au-dessus du dernier cours : résistance ; au-dessous : support ; importance « forte » si note ≥ 4, sinon « moyenne » |
| 8 | Zone de stops | résistance : du bord haut de la zone + 1 à + 4 points (stops des vendeurs) ; support : du bord bas − 1 à − 4 points (stops des acheteurs) |
| 9 | Heure | carte calculée après 22h00 la veille ; jamais modifiée pendant la séance |

## Ce qui est rejoué avec la carte automatique (outil `scripts/rejeu_fce1.py` inchangé, seule la source des niveaux change)

| Version | Rôle dans le test |
|---|---|
| **V2 (règle 78)** | **mesure principale** : la stratégie « comme les gros intervenants » (balayage puis reprise d'une zone de stops, stop au-delà, gain ≥ risque, moitié à la 1re zone) |
| Minute + R1 + R4 (présentée) | comparaison |
| zonestops (règle 82) | information |

Période : les 63 séances du cache 1 minute, moins les 3 premières (il faut 3 séances passées) : environ 60 séances
du 21/09 au 11/12/2026. Annonces : fournies du 01 au 11/12 ; avant, l'exclusion autour des annonces n'est pas
appliquée et c'est noté. 1 point de frais.

## Critère (fixé avant tout calcul)

- Moins de 30 trades de la V2 : **non concluant** (la carte continue en avant, à côté de la carte manuelle).
- V2 avec carte automatique : total net > 0, **meilleur que la présentée avec la même carte**, et t ≥ 3,31
  (seuil de Bonferroni du registre) : **retenue** pour un suivi en avant sans argent, la carte automatique
  calculée chaque soir à côté de la carte manuelle ; total > 0, meilleure que la présentée et 2 ≤ t < 3,31 :
  **prometteuse**, décision de l'utilisateur un dimanche ; sinon **rejetée**.
- Informations sans effet sur le verdict : accord avec la carte manuelle sur les 17 séances où elle existe
  (part des niveaux manuels à 5 points ou moins d'un niveau automatique), résultats sur ces 17 séances avec chaque
  carte, calls et puts séparés, avant frais, sans les 3 meilleures séances, pire écart, résultat avant et après
  le 17/11.

## Garde-fous

- Vérification du script sur des barres fictives seulement avant le figement (pas de données de marché).
- Aucun réglage après calcul (nombre de séances, regroupement, note, nombre de niveaux, zone de stops) : tout
  changement serait un nouveau test.
- La carte manuelle reste celle qui fait foi pour l'analyse de séance (skill `analyse-fce1`) tant qu'aucune
  décision écrite ne la remplace.
- Quel que soit le verdict : **aucun argent réel** (règle 70) et aucune règle figée n'est modifiée sans décision
  écrite de l'utilisateur dans `docs/regles_execution.md`.
- Risque connu : la V2 prend peu de trades (16 en 10 séances) ; sur environ 60 séances, 30 trades sont probables
  mais non garantis.

## Points à valider par l'utilisateur (dimanche)

1. 3 séances passées pour la carte ?
2. 5 niveaux au plus, à ±2 % du dernier cours ?
3. Zone de stops de 1 à 4 points au-delà de la zone ?
4. V2 comme mesure principale, la présentée comme comparaison ?
5. Compte dans la limite de quel mois : décembre (16e levée) ou test de janvier ? Et ordre entre les tests 17 et 18
   s'il n'y en a qu'un en janvier (ma recommandation : le 18, qui débloque les rejeus sur trois mois).
