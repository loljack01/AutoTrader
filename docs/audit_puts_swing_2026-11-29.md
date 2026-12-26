# Audit : pourquoi les puts du swing RSI(2) ne marchent pas (29/11/2026)

Demande de l'utilisateur : « Faites un audit pour voir pourquoi les puts ne marchent pas ». Relecture
descriptive des trades de la règle des puts déjà testée et rejetée le 05/11 (sous la SMA200, RSI(2) > 90,
sortie à la 1re clôture sous la SMA5, stop 2,5 ATR, 10 jours au plus), comparée aux calls. **Aucune
variante n'est calculée** (règle 29) ; décision de l'utilisateur du 29/11 : « On ne change rien, on garde
les calls seulement ». Données en cache 2012 → 27/11/2026, frais 0,05 %.

| Mesure | Calls (en réel) | Puts (rejetés) |
|---|---|---|
| Trades | 1332 | 427 (environ 28 par an) |
| Net | **+92,5 R** | **−12,9 R** |
| Gagnants | 69 % | 57 % |
| Gain moyen / perte moyenne | +0,40 R / −0,67 R (rapport 0,60) | +0,30 R / −0,47 R (rapport 0,64) |
| Sorties sur la SMA5 | 83 %, +0,31 R en moyenne | 85 %, **+0,12 R** en moyenne |
| Stops (dont ouverture au-delà) | 17 % | 11 % |
| Lendemain du signal, dans le sens du trade | **+0,033 R**, positif 58 % | **−0,016 R**, positif 48 % |
| Indices positifs | 10 sur 10 | 3 sur 10 (Nasdaq, S&P, SMI, chacun ≤ +1 R) |
| Années | positives 12 sur 15 | une seule vraie bonne année : 2022 (+9,0 R) ; 2023-2026 toutes négatives |

## Les causes

1. **Pas de retour à la moyenne vers le bas.** Après une forte hausse dans une tendance baissière
   (RSI(2) > 90), le lendemain ne baisse pas en moyenne (−0,016 R, 48 % de jours favorables) ; après une
   forte baisse en tendance haussière, le lendemain remonte (+0,033 R, 58 %). L'effet exploité par les calls
   n'a pas de miroir : les rebonds de marché baissier continuent souvent (rachats des vendeurs, annonces de
   soutien, reprise en V).
2. **Des gains trop petits pour leur taux de réussite.** Avec un rapport gain/perte de 0,64, il faudrait
   environ 61 % de trades gagnants pour être à l'équilibre ; les puts n'en ont que 57 %. La sortie sur la
   SMA5 rapporte en moyenne 2,5 fois moins qu'avec les calls.
3. **La pente de fond des indices joue contre.** Sur 2012-2026 les indices ont surtout monté ; un put
   gardé 4 séances en moyenne paie cette dérive. Les calls la touchent en plus.
4. **Des tendances baissières courtes.** Les passages sous la SMA200 ont souvent été brefs et suivis de
   reprises rapides (2016, 2019, 2020, 2023-2025) : les puts arrivent tard, en fin de baisse. Seule une
   baisse longue et régulière (2022) leur a profité.
5. **Peu de signaux, mal répartis.** Environ 28 trades par an, regroupés sur quelques périodes : une année
   ratée pèse lourd, et aucun indice n'est franchement positif.

## Ce que l'audit ne permet PAS

Choisir après coup un filtre qui aurait rendu les puts gagnants (seulement en 2022, seulement certains
indices, autre seuil) : ce serait de l'ajustement. Toute version nouvelle des puts serait un nouveau test
(règle 29, un par mois, décidé un dimanche), figé avant calcul. Décision du 29/11 : on ne change rien, le
swing reste en calls seulement.
