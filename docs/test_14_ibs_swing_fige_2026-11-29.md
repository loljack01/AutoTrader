# Test 14 (B1) figé le 29/11/2026 : swing « force de la bougie » (IBS), AVANT tout calcul

Décision de l'utilisateur du dimanche 29/11/2026 : « Cas 2 et OK » (règle 39) : limite de novembre levée
pour ce test en plus (comme les tests 12 et 13), et les 9 points ci-dessous validés. La limite de décembre
reste entière.

## Origine

Candidat B1 de `docs/candidats_test_decembre_2026-12-06.md` : retour à la moyenne à court terme connu
sur les indices quand la clôture est près du plus bas de la journée, en tendance haussière. Même produit
et même logique que le swing RSI(2) joué en réel, avec un autre déclencheur.

## La règle (script `scripts/test_14_ibs_swing.py`, figé avant le premier lancement)

| N° | Élément | Règle |
|---|---|---|
| 1 | Marchés, données | les 10 indices cash du swing, barres journalières en cache (depuis 2011), signaux dès que la SMA200 existe, jusqu'au vendredi 27/11/2026 inclus |
| 2 | Signal | clôture > SMA200 et IBS = (clôture - plus bas) / (plus haut - plus bas) < 0,2 |
| 3 | Entrée | à la clôture du jour du signal |
| 4 | Sortie | 1re clôture au-dessus du plus haut de la veille, ou au plus tard à la clôture du 5e jour |
| 5 | Stop | 2,5 x ATR(14) journalier sous l'entrée (comme le swing) ; une ouverture sous le stop fait sortir à l'ouverture ; le stop est testé avant la sortie de clôture |
| 6 | Positions | une par indice, 5 au plus en tout, priorité à l'IBS le plus bas ; une place se libère à la clôture du jour de sortie |
| 7 | Frais | 0,05 % du prix d'entrée par aller-retour (base du verdict) ; 0,10 % pour information |
| 8 | Lien avec le swing | stratégie séparée ; recouvrement avec le signal RSI(2) < 10 montré pour information |
| 9 | Critère | moins de 30 trades : non concluant ; total > 0 et t ≥ 3,25 (Bonferroni, 87e décision) : retenue pour un suivi en avant sans argent ; total > 0 et 2 ≤ t < 3,25 : prometteuse, décision de l'utilisateur un dimanche ; sinon rejetée |

Quel que soit le verdict : **aucun argent réel** et aucune règle de stratégie figée n'est modifiée. Code
vérifié sur des barres fictives seulement avant le figement.

## Résultat (calculé le 29/11/2026 après le commit 0701ca3 qui fige la règle)

| Mesure | Valeur |
|---|---|
| Période | 19/10/2011 au 23/11/2026 (dernière sortie), 10 indices |
| Trades | 2844 (63 % gagnants), détention moyenne 4,3 jours |
| Total à 0,05 % | **+11,40 R**, +0,004 R par trade, **t 0,39**, pire écart −39,65 R |
| Total à 0,10 % | −39,86 R |
| Avant frais | +62,67 R (+0,022 R par trade) ; frais 0,018 R par trade à 0,05 % |
| Moitiés | avant 2019 +4,90 R / depuis +6,50 R ; 12 derniers mois +8,66 R (237 trades) |
| Indices positifs | 5 sur 10 ; sans le Nasdaq 100 (+25,49 R) : −14,08 R |
| Recouvrement avec le RSI(2) < 10 | 429 trades (15 %), +23,74 R ; sans recouvrement : −12,33 R |
| Sorties | clôture au-dessus du plus haut de la veille 2025, stop 410, 5e jour 409 |

**Verdict (critère fixé avant) : REJETÉE.** Total à peine positif à 0,05 %, négatif à 0,10 %, t 0,39 très
loin du seuil.

## Audit critique (29/11, relecture des 2844 trades, sans nouveau calcul de règle)

- Avantage brut minuscule (+0,022 R par trade) presque entièrement mangé par les frais (0,018 R) ; il
  disparaît dès 0,10 % de frais. Pas exploitable en turbo.
- Le peu de gain vient du Nasdaq 100 (+25,5 R) ; sans lui le total est négatif. Seulement 5 indices sur 10
  positifs ; années alternées (2018 −20,9 R, 2013 +18,8 R).
- Les trades qui coïncident avec un signal RSI(2) < 10 gagnent (+23,7 R) et les autres perdent (−12,3 R) :
  l'avantage de B1 est celui du swing RSI(2) déjà joué en réel. B1 n'apporte rien de nouveau ; ajouter ses
  signaux au swing ajouterait surtout des frais.
- Fidélité à l'idée : bonne (paramètres standard validés avant calcul, aucun réglage essayé). Ne pas
  essayer d'autre seuil, d'autre sortie ou un filtre par indice : ce serait de l'ajustement (règle 29).
- Conclusion : le swing RSI(2) reste la seule stratégie en argent réel, inchangée.
