# Test 13 (B4) figé le 28/11/2026 : cassure puis retest d'une borne, AVANT tout calcul

Choix de l'utilisateur le samedi 28/11/2026 : « B4 », puis « OK » sur les 11 points proposés. Règle 29 :
c'est le test de décembre ; la décision formelle et le calcul ont lieu le **dimanche 6/12/2026** (le script
refuse de calculer avant). Aucun autre test en décembre sauf levée explicite et écrite de la limite.

## Origine

Séance du 27/11 (FCE1!) : la borne 8150-8155, rejetée 4 fois le matin, est cassée à 16h00 en grande bougie
verte avec du volume (2,7 fois la moyenne), retestée à 17h32 (creux 8153,5 dans le trou de cotation), puis
le cours monte jusqu'à 8189,5. Idée venue d'une seule journée : fort risque de biais d'après coup.

## La règle (script `scripts/test_13_cassure_retest.py`, figé avant le premier lancement)

| N° | Élément | Règle |
|---|---|---|
| 1 | Bornes connues à 8h00 | plus haut et plus bas de la veille ; SMA20 journalière ; zones touchées au moins 3 fois dans les 3 séances précédentes (groupes d'au moins 3 sommets ou creux isolés 15m à 3 points ou moins, niveau = moyenne) ; bornes à 2 points ou moins fusionnées |
| 2 | Cassure | clôture 15m au-delà de la borne d'au moins 3 points, la clôture précédente étant de l'autre côté (ou dessus) |
| 3 | Volume | volume de la bougie de cassure > 1,5 fois la moyenne des 20 bougies 15m précédentes |
| 4 | Retest | dans les 16 bougies suivantes, retour à moins de 3 points de la borne ; une clôture de l'autre côté de la borne annule le montage |
| 5 | Entrée | à la clôture de la première bougie de retest qui clôture dans le sens de la cassure (verte pour un call, rouge pour un put) |
| 6 | Sens | calls (cassure par le haut) et puts (cassure par le bas) |
| 7 | Stop | 2 points de l'autre côté de la borne |
| 8 | Cible | 1,5 R ; la borne suivante si elle est plus proche et à au moins 1 R |
| 9 | Heures | entrées sur les clôtures de 8h15 à 21h30 ; sortie au plus tard à 22h00 ; 3 points de frais ; une position à la fois ; stop et cible dans la même bougie : stop d'abord |
| 10 | Données | tout le cache 15m du FCE1! jusqu'au vendredi 27/11/2026 inclus (amendement du 29/11, voir ci-dessous) |
| 11 | Critère | moins de 30 trades : non concluant ; total > 0 et t ≥ 3,25 (Bonferroni, 86 décisions) : retenue pour un suivi en avant sans argent ; total > 0 et 2 ≤ t < 3,25 : prometteuse, décision de l'utilisateur un dimanche ; sinon rejetée |

Informations sans effet sur le verdict : calls et puts séparés, résultat avant frais, sans les 3 meilleurs
trades, pire écart, motifs de sortie.

Quel que soit le verdict : **aucun argent réel** (seul le swing est joué en réel) et aucune règle de
stratégie figée n'est modifiée. Vérification du code sur des barres fictives seulement (pas de données de
marché) avant le figement.

## Amendement avant calcul (dimanche 29/11/2026)

Décision de l'utilisateur « Cas 2 » (règle 38) : limite de novembre levée pour ce test en plus, comme le
test 12 ; calcul le 29/11 au lieu du 6/12, sur les données jusqu'au 27/11 au lieu du 4/12. Seuls la date
autorisée et la fin de période changent dans le script ; la règle (points 1 à 9 et 11) est inchangée. Le
test de décembre reste à choisir le 6/12.

## Résultat (calculé le 29/11/2026 après le commit a33d46c qui fige la règle et l'amendement)

| Mesure | Valeur |
|---|---|
| Période | 27/05/2026 au 27/11/2026, 86 jours avec trade |
| Trades | 143 (65 gagnants, 45 %) |
| Total à 3 points | **−24,87 R**, moyenne −0,17 R, **t −1,70**, pire écart −34,07 R |
| Calls / puts | −12,30 R (68) / −12,56 R (75) |
| Avant frais | +15,32 R (+0,11 R par trade) |
| Sans les 3 meilleurs | −29,06 R |
| Avant le 28/10 / depuis | −25,97 R (130 trades) / +1,11 R (13 trades) |
| Sorties | stop 76, objectif 62, fin de séance 5 |

**Verdict (critère fixé avant) : REJETÉE.** La cassure puis le retest d'une borne perd après frais sur le
CAC en 15m.

## Audit critique (29/11, relecture des 143 trades, sans nouveau calcul de règle)

- Avant frais, le signal est légèrement positif (+0,11 R par trade), contrairement au test 12 (−0,03 R) ;
  mais les 3 points de frais coûtent 0,28 R par trade (risque médian 11,5 points) et font tout le résultat
  négatif. Ce petit avantage brut n'est pas significatif et ne suffit pas à payer les frais.
- Le jour d'où vient l'idée confirme le biais d'après coup : le 27/11 donne 2 trades gagnants (+1,32 R à
  16h15 sur 8129,7 et +1,29 R à 17h45 sur 8151, le retest lu à la main), alors que l'ensemble perd.
- Les trades à petit risque (10 points ou moins) perdent le plus (−0,51 R en moyenne, effet des frais) ;
  ceux à risque plus grand sont à l'équilibre (+0,005 R). Tranches horaires : seule 12h-15h est positive
  (+1,95 R sur 14 trades). Choisir une tranche ou un filtre de risque après coup serait de l'ajustement :
  ce serait un nouveau test (règle 29).
- Fidélité à l'idée : bonne (les 11 points ont été validés par l'utilisateur avant calcul). Limite :
  environ 6 mois de données seulement.
- Conclusion : troisième échec de la famille « réaction aux niveaux » (05/11, test 12, test 13). La lecture
  des bornes reste utile pour décrire une séance, pas comme stratégie mécanique avec 3 points de frais.
