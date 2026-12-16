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
