# Setups de PUT intraday FCE1 : propositions des experts (02/01/2027)

Conception seulement : aucun résultat calculé sur l'historique (règle 29), aucun ordre, aucune stratégie en argent réel (règle 70).
Un calcul serait un 4e test de janvier (règle 107 : 3 tests levés), donc à décider un dimanche avec une levée écrite.

## Les 5 setups

| Expert | Nom | Niveau | Déclencheur | Stop | Cible | Sortie au temps | Filtres propres |
|---|---|---|---|---|---|---|---|
| Wyckoff | UT-PH | Plus haut de la veille | Bougie 15m qui passe au-dessus, fait le plus haut du jour, clôture sous le niveau dans sa moitié basse, volume ≥ médiane ; confirmation par clôture 15m sous son plus bas dans l'heure | Haut du piège + 2 | Plus bas des 2 h avant le piège | 4 h | Gain ≥ 1,5 × risque ; risque 8-25 |
| Dow | Faux passage de résistance forte | Zone « forte » de `niveaux_cles.csv` | Nouveau plus haut du jour au-dessus du haut de zone + 1, puis clôture de minute sous le haut de zone avec rejet (clôture dans le tiers bas des 15 dernières minutes) dans les 30 min | Plus haut entre l'extrême et la zone de stops + 2 ; 12 à 25 points | 1,5 × risque | 90 min ou 17h14 | Pas de support fort à moins de 1 risque |
| Elliott | Vagues 1-2 après faux passage | Plus haut de la veille | Faux passage rejeté, vague 1 ≥ 8 points, rebond plus bas, puis clôture sous le creux de la vague 1 − 0,5 | Extrême + 2 ; 10 à 30 points | Haut de vague 2 − 1,618 × vague 1 | 120 min | Pas de sommets égaux à 2 points ; entrée tardive |
| Smart money | BPV (balayage du plus haut de la veille) | Plus haut de la veille | Dépassement ≥ 1 point, puis clôture de minute sous le niveau − 1 dans les 15 min | Extrême + 2 ; 8 à 20 points | Plus bas du jour avant le balayage (≥ 10 points) | 90 min ou 17h14 | Dépassement ≤ 15 points ; sortie si reclôture au-dessus du niveau + 1 |
| Graphique pur | Faux passage rejeté | Plus haut de la veille ou haut d'une zone forte | Dépassement ≥ 0,5 point et ≤ 8, puis clôture sous le niveau − 1 avec rejet (clôture dans les 40 % bas des 15 dernières minutes, amplitude ≥ 4) dans les 30 min | Extrême + 2 ; 4 à 12 points | Plus bas des 60 min avant la percée | 90 min | Pas de sommets égaux juste au-dessus |

Points communs aux 5 : ouverture sous le niveau, baisse pas déjà installée (zigzag 12 points), R4 (17h15-17h45) et annonces exclues,
miroir CALL en contrôle, défaut principal = rareté.

## Vérification

- Exemple du graphique pur (30/12) : refait sur le cache 1 minute. Plus haut de la veille 8430 ; première minute au-dessus de 8430,5 à 08:40
  (et non 08:41) ; clôture 8427,5 à 08:43 ; extrême 8431,5 ; stop 8433,5 ; rejet au tiers bas. Concorde, à une minute près.
- Ce même put est déjà le trade du test 32 du 30/12 (signal 08:43, entrée 8427, +4,5 net) : les setups recoupent le test 32.
- Le quant écrit que `data/suivi_test32.csv` n'a qu'un trade en avant : il en a deux (30/12 put +4,5 ; 31/12 call −28,5).
- Calculs de puissance du quant et du statisticien recalculés : concordent (par exemple 3 points d'espérance, écart-type 9, seuil 3,468 :
  environ 170 trades ; 0,25R, écart-type 1,05R : environ 330 trades).

## Avis du quant et du statisticien

| Point | Quant | Statisticien |
|---|---|---|
| Lien avec le test 32 | C'est la jambe PUT du test 32 : pas une preuve indépendante | Toute variante du faux passage est une variante du test 32, à comparer aux mêmes jours |
| Recommandation | Pas de nouveau test PUT en janvier ; écrire dès maintenant que le verdict du test 32 donnera PUT et CALL séparément, à titre d'information | Si test : un seul setup choisi avant tout calcul, sur des critères écrits ; jamais calculer les 5 puis garder le meilleur |
| Contrôle | CALL miroir et couple PUT + CALL | CALL miroir (description), puts au hasard (placebo, verdict contre lui), jours haussiers et baissiers séparés |
| Taille | 0,4 signal par séance : +3 points par trade demandent environ 170 trades (420 séances) pour RÉUSSI | 150 trades fixés d'avance (environ 1 an) ; verdict réaliste PROMETTEUR ; jalon unique à 75 trades |
| Données | Décembre exclu du verdict | Historique 16/09-30/11 seulement pour la faisabilité, verdict sur le suivi en avant |
