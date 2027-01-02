# Test 36 : résultats de la recherche des setups de PUT (02/01/2027)

Fiche figée avant le code : `docs/test_36_recherche_setups_put_fige_2027-01-02.md` (règle 108, registre 116).
Code : `scripts/recherche_setups_put.py`. Sortie complète : `data/backtests/test36_setups_put.json`. Aucun ordre, aucun argent réel.

Période : 150 séances en 15 minutes, du 26/05 au 31/12/2026 (3e vendredis exclus). Le marché est resté presque plat
(+0,15 point par séance en moyenne). Contrôle en 1 minute : 70 séances, du 21/09 au 31/12.

## Classement des 24 setups (t par séance, 1 point de frais)

| Setup | Trades | Par semaine | Net | Par trade | t | 1re moitié | 2e moitié | Miroir CALL t |
|---|---|---|---|---|---|---|---|---|
| C1 cassure du plus bas de la veille | 56 | 1,87 | +194,2 | +3,47 | 1,15 | +48,5 | +145,8 | −2,73 |
| C6 double sommet | 96 | 3,20 | +141,8 | +1,48 | 0,62 | +232,2 | −90,5 | −1,16 |
| C5 repli sur la moyenne 20 en tendance baissière | 123 | 4,10 | +97,0 | +0,79 | 0,43 | −32,5 | +129,5 | −0,30 |
| C15 cassure d'une bougie intérieure | 173 | 5,77 | +97,2 | +0,56 | 0,39 | +202,5 | −105,2 | −1,52 |
| C19 échec du retour au-dessus du plus bas de la veille | 27 | 0,90 | +26,2 | +0,97 | 0,24 | +53,2 | −27,0 | −1,21 |
| C2 cassure du range 9h00-9h30 | 51 | 1,70 | +10,0 | +0,20 | 0,06 | +40,2 | −30,2 | −1,44 |
| X2 résistance forte (Dow) | 0 | 0 | 0 | — | — | — | — | — |
| X3 vagues 1-2 (Elliott) | 0 | 0 | 0 | — | — | — | — | — |
| C3 nouveau plus bas du jour après 10h | 82 | 2,73 | −4,2 | −0,05 | −0,02 | +43,0 | −47,2 | −2,47 |
| C9 RSI sous 70 | 82 | 2,73 | −82,2 | −1,00 | −0,47 | −53,8 | −28,5 | −2,37 |
| C16 trois clôtures baissières après le plus haut | 56 | 1,87 | −80,0 | −1,43 | −0,57 | −46,5 | −33,5 | 0,04 |
| C17 rejet de la bande de Bollinger haute | 127 | 4,23 | −181,5 | −1,43 | −0,76 | −29,2 | −152,2 | −1,61 |
| C11 continuation d'une structure baissière | 116 | 3,87 | −197,5 | −1,70 | −0,79 | +8,5 | −206,0 | −2,91 |
| X5 faux passage rejeté (graphique pur) | 8 | 0,27 | −24,5 | −3,06 | −0,86 | −19,5 | −5,0 | −1,95 |
| C13 cassure d'un range serré | 2 | 0,07 | −24,0 | −12,00 | −0,94 | +1,5 | −25,5 | −1,60 |
| X1 piège au-dessus du plus haut de la veille (Wyckoff) | 1 | 0,03 | −14,0 | −14,00 | −1,00 | −14,0 | 0 | −1,00 |
| C10 écart d'ouverture haussier refermé | 22 | 0,73 | −96,5 | −4,39 | −1,04 | −11,0 | −85,5 | −1,01 |
| X4 balayage du plus haut de la veille (smart money) | 25 | 0,83 | −78,0 | −3,12 | −1,24 | −75,0 | −3,0 | −3,09 |
| C7 avalement baissier au plus haut du jour | 94 | 3,13 | −246,0 | −2,62 | −1,29 | −19,5 | −226,5 | −0,77 |
| C14 bougie baissière forte de 15h30 | 39 | 1,30 | −179,0 | −4,59 | −1,29 | −178,8 | −0,2 | −1,15 |
| C12 faux nouveau plus haut du jour | 139 | 4,63 | −304,0 | −2,19 | −1,62 | +58,5 | −362,5 | 0,46 |
| C4 rejet de la VWAP | 174 | 5,80 | −456,0 | −2,62 | −1,82 | −127,8 | −328,2 | −1,42 |
| C18 rejet sous le plus haut de la veille | 8 | 0,27 | −89,0 | −11,12 | −1,97 | −59,0 | −30,0 | 0,18 |
| C8 étoile filante au plus haut du jour | 83 | 2,77 | −367,2 | −4,42 | −2,71 | −167,8 | −199,5 | −0,62 |

## Les 3 meilleurs setups éligibles (au moins 2 trades par semaine)

| Rang | Setup | t | Placebo par trade (part des tirages qui font mieux) | 1 minute, 21/09-31/12 | 15 minutes, même période | Conditions de la fiche |
|---|---|---|---|---|---|---|
| 1 | C6 double sommet | 0,62 | −0,06 (23,8 %) | 40 trades, −24,0, t −0,15 | 39 trades, −34,5 | 2e moitié négative : non retenu |
| 2 | C5 repli sur la moyenne 20 en tendance baissière | 0,43 | −0,60 (18,6 %) | 51 trades, +169,5, t 1,17 | 51 trades, +120,2 | 1re moitié négative : non retenu |
| 3 | C15 cassure d'une bougie intérieure | 0,39 | −0,56 (20,2 %) | 82 trades, −82,5, t −0,43 | 82 trades, −82,5 | 2e moitié négative : non retenu |

## Constat
- Aucun setup n'approche le seuil du registre (3,464) ; le meilleur t est 1,15 (C1, inéligible : 1,87 trade par semaine).
- Selon la fiche, **aucun candidat n'est proposé au suivi en avant** : les 3 éligibles ont chacun une moitié négative, et le
  placebo fait mieux dans environ 20 % des tirages (pas d'écart net avec le hasard).
- Les setups de retournement au plus haut (étoile filante, avalement, faux nouveau plus haut, rejet de la VWAP, balayage du plus
  haut de la veille) perdent le plus. Les setups de cassure vers le bas (plus bas de la veille, double sommet, bougie intérieure)
  font un peu mieux, sans preuve.
- Les 5 setups des experts sont trop rares en 15 minutes (0 à 25 trades en 7 mois) ; X4 perd 78 points sur 25 trades.
- Le miroir CALL est négatif pour presque tous : ces figures perdent aussi dans l'autre sens.
- C1 ne peut pas être repêché : changer la fréquence minimale après les résultats serait un nouveau test (règle 29).
