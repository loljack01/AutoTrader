# Test 28 figé : cassure lente dans le sens de la tendance et de la VWAP

Décision de l'utilisateur, mercredi 16/12/2026 vers 13h : après la cassure baissière manquée de 10h30 (sortie de zone en
escalier), choix « Lever la limite : test 28 », puis « Lente + tendance + VWAP » (piste A de l'analyste). Levée explicite
de la limite de la règle 29 pour ce test (28e levée de décembre). Fiche écrite et commitée AVANT tout calcul de la règle.

## Règle (fixée ici, jamais modifiée)

Version **lentetv** = la version présentée (minute + R1 + R4, règle 35, tout identique) PLUS la cassure lente de la
règle 63 (D2 : la clôture passe du bord à 3 points au-delà en au plus 5 minutes, premier passage depuis la dernière
clôture dans la zone), mais une cassure lente n'est prise que si les DEUX conditions sont vraies à la clôture de la minute :
1. **Tendance du jour** : clôture journalière de la veille du FCE1 au-dessus de sa moyenne 20 jours → cassures lentes
   vers le haut (calls) seulement ; en dessous → vers le bas (puts) seulement (même calcul que la règle 89). Si
   l'historique manque (moins de 20 jours), aucune cassure lente.
2. **VWAP de séance** (depuis 8h00, minutes closes jusqu'à la minute de décision incluse) : call si la clôture est
   au-dessus de la VWAP ; put si elle est en dessous.
Stop, cible, frais (1 point), une position à la fois, R1 (ne s'applique pas aux cassures), R4 et règle 35 : comme la
présentée. Les autres signaux de la présentée sont inchangés.

## Comparaison et verdict

- lentetv contre la présentée, mêmes séances, suivi **en avant seulement** à partir du **17/12/2026**. Aucun calcul sur
  le passé (le 16/12 n'est affiché qu'à titre d'information avec `--pistes`).
- Verdict à **100 trades** de lentetv, total net positif et meilleur que la présentée, selon le t de la différence
  journalière (lentetv − présentée) : **t ≥ 3,46 (Bonferroni, 183 tests) : RÉUSSI** ; **2 ≤ t < 3,46 : PROMETTEUR** ;
  sinon REJETÉ (deux paliers, comme les tests 21 à 27).
- Limite connue avant tout calcul : le 16/12, le put lent de 9h02 (−17 dans la version lente) allait dans le sens de la
  tendance et sous la VWAP ; ce filtre ne l'aurait pas écarté.
- La présentée n'est pas modifiée ; le test 16 et la version lente d'information continuent. Aucun argent réel (règle 70).

## Information (16/12, rejeu de 12h34, hors verdict)

Code ajouté après la fiche (`scripts/rejeu_fce1.py`, cand « lentetv », enregistré sous « minute_r1_r4_lentetv » à partir
du 17/12). Non-régression : les autres versions sont identiques sur les 11, 14, 15 et 16/12.
Le 16/12 jusqu'à 12h34 : lentetv 6 trades, −8,5 net (présentée −18,5). Le call lent de 8h18 est écarté (tendance
baissière) ; le put lent de 9h02 est pris et perd −17 (limite annoncée) ; le put lent de 10h29 est pris, +27 ; les autres
trades sont ceux de la présentée.

## Avis de l'analyste (16/12, vérifié, sans modification du test)

Attente : rejeté le plus probable, prometteur possible seulement si la période reste en tendance, réussi très peu
probable (environ 12 différences journalières souvent nulles). Vérifications : 100 trades vers le 6-8/01 (environ 9
trades par séance, Euronext fermé les 25/12, 26/12 et 01/01), pas « mi-janvier » ; t ≈ 2,35 si 4 jours sur 12 font
+20 et les autres 0, t ≈ 1,5 avec en plus un jour à −17 (recalculés) ; contrairement à son avis, début décembre la veille
était 100 à 178 pts au-dessus de la SMA20 (pas « collée ») ; elle en était proche le 30/11 (−19), le 01/12 (+45), le
11/12 (+27) et le 14/12 (+20), puis −68 le 15/12 (bascule baissière pour la séance du 16/12). Indicateurs à suivre en
lecture : cassures lentes filtrées par la tendance et par la VWAP, résultat des seules cassures ajoutées, trades de la
présentée empêchés, entrées à moins de 2 pts de la VWAP, entrées 9h00-9h15, écart de la veille à la SMA20.
