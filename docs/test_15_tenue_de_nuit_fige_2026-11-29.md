# Test 15 (B2) figé le 29/11/2026 : tenue de nuit (clôture → ouverture), AVANT tout calcul

Décision de l'utilisateur du dimanche 29/11/2026 : « Cas 2, OK, pas de courtage » (règle 40) : limite de
novembre levée pour ce test en plus (comme les tests 12 à 14), fiche validée. Écart achat-vente des turbos
donné par l'utilisateur : 0,01 € (turbo CAC, parité 100 : 1 point d'indice, ≈ 0,012 %).

## La règle (script `scripts/test_15_tenue_de_nuit.py`, figé avant le premier lancement)

| N° | Élément | Règle |
|---|---|---|
| 1 | Marchés, données | les 10 indices cash, journalier en cache depuis 2011, dernière nuit 26/11 → 27/11/2026 |
| 2 | Signal | chaque soir où la clôture est au-dessus de la SMA200 |
| 3 | Entrée, sortie | achat à la clôture, revente à l'ouverture de la séance suivante (week-ends et fériés compris) |
| 4 | Frais | 0,02 % par nuit (écart 0,01 € + financement du turbo) pour le verdict ; 0,05 % pour information |
| 5 | Courtage | aucun (utilisateur) |
| 6 | Positions | une par indice, tous les indices éligibles tenus ensemble |
| 7 | Mesure | rendement en % de l'indice ; les nuits des indices étant corrélées, le t est calculé sur la série quotidienne du rendement net moyen des indices tenus chaque nuit (portefeuille à parts égales) |
| 8 | Critère | moins de 30 nuits : non concluant ; moyenne nette > 0 et t ≥ 3,25 : retenue pour un suivi en avant sans argent ; moyenne > 0 et 2 ≤ t < 3,25 : prometteuse, décision de l'utilisateur un dimanche ; sinon rejetée |

Précision ajoutée au point 7 avant calcul (le choix du t sur le portefeuille est plus prudent que sur les
nuits mises bout à bout, qui serait gonflé par la corrélation ; ce dernier est montré pour information).
Quel que soit le verdict : **aucun argent réel**, aucune stratégie figée modifiée. Code vérifié sur des
barres fictives seulement avant le figement.

## Résultat (calculé le 29/11/2026 après le commit 23eb082 qui fige la règle)

| Mesure | Valeur |
|---|---|
| Période | 17/10/2011 au 27/11/2026 : 3650 nuits de portefeuille (28 262 nuits d'indice) |
| Portefeuille, frais 0,02 % | **−0,0001 % par nuit, t −0,02**, somme −0,5 %, pire écart −29,9 %, 52 % de nuits positives |
| Avant frais | +0,0199 % par nuit (≈ +5 % par an) : les 0,02 % de frais l'annulent exactement |
| Frais 0,05 % | −0,0301 % par nuit |
| Moitiés | avant 2019 −0,0035 % (t −0,47) ; depuis +0,0030 % (t 0,26) ; 12 derniers mois −0,0081 % |
| Par indice (net 0,02 %) | positifs : Nasdaq 100 +0,030 % (t 2,51), FTSE MIB +0,028 % (t 2,72), S&P 500, DAX, Russell 2000 ; négatifs : FTSE 100, Euro Stoxx 50, SMI, CAC 40, Dow Jones |

**Verdict (critère fixé avant) : REJETÉE.**

## Audit critique (29/11, relecture des nuits, sans nouveau calcul de règle)

- La hausse de nuit existe avant frais (+0,02 % par nuit en moyenne, ≈ +5 % par an), mais elle est du même
  ordre que le coût réel d'une nuit en turbo (écart 0,01 € + financement) : rien ne reste.
- **Défaut de données** : pour le FTSE 100, l'ouverture enregistrée est égale à la clôture de la veille
  54 % des jours (ouverture « figée » chez TradingView), d'où un brut nul et le t aberrant de −67 ; les
  autres indices sont propres (0 à 4 %). Information seulement, sans effet sur le verdict : même sans le
  FTSE 100, le portefeuille donne +0,0015 % par nuit, t 0,20, très loin du seuil.
- Plus généralement, l'ouverture d'un indice cash est calculée sur les premiers échanges et peut sous-
  estimer le mouvement de nuit ; le turbo, lui, suit le contrat à terme. Une mesure sur les contrats à
  terme serait plus juste, mais ce serait un nouveau test (règle 29), et l'historique 15m des contrats ne
  couvre qu'environ 6 mois.
- Nasdaq 100 et FTSE MIB positifs pris seuls : les retenir maintenant serait choisir après coup (deux
  indices sur dix, t sous le seuil de Bonferroni). Pas de suite.
- Conclusion : l'idée est réelle avant frais mais pas exploitable avec des turbos ; le swing RSI(2) reste la
  seule stratégie en argent réel, inchangée.
