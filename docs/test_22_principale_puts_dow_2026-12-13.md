# Test 22 : principale, puts seulement, Dow Jones, sur l'historique avant le suivi (13/12/2026)

Décision de l'utilisateur, dimanche 13/12/2026 : « Teste la principale en puts seulement sur le Dow », puis « Oui, je lève
la limite » (règle 29 : **22e levée de décembre**) et « Historique avant le 28/10 ». Idée choisie après avoir vu le
classement du suivi en avant (Dow, puts de la principale : 11 trades, +9,02 R depuis le 28/10). Règle inchangée : la
principale figée (`scripts/frozen_15m_calls_trend.py`, SMA20 ; les puts sont identiques en SMA10), sans aucun réglage
nouveau, appliquée aux barres 15 minutes du cache **avant le 27/10/2026** (période de référence du script). Contrôle :
Dow, tous sens, 25 trades −2,46 R, conforme à la référence figée du script (25, −2,5).

**Limite** : cet historique a déjà servi à concevoir la principale (la règle « puts toujours » vient de là) ; il n'est
donc pas neuf pour la stratégie, seulement pour le choix « Dow + puts ». Le cache 15m du Dow commence le 02/08/2026.

## Résultat (puts de la principale, trades clos avant le 27/10)

| Marché | Depuis | Puts | Gagnants | Net (1 pt) | t | Net (3 pts) |
|---|---|---|---|---|---|---|
| **Dow Jones** | 02/08 | **17** | **5** | **−2,81 R** | **−0,47** | **−4,49 R** |
| S&P 500 | 02/08 | 32 | 13 | +24,54 R | 1,36 | +21,91 R |
| Russell 2000 | 02/08 | 19 | 12 | +16,26 R | 2,35 | +9,12 R |
| Euro Stoxx 50 | 01/07 | 22 | 10 | +15,48 R | 1,25 | +8,65 R |
| FTSE 100 | 01/07 | 12 | 4 | +38,32 R | 0,96 | +36,95 R |
| FTSE MIB | 01/06 | 19 | 7 | +10,26 R | 1,04 | +11,24 R |
| Nasdaq 100 | 02/08 | 13 | 4 | +9,36 R | 0,83 | +9,82 R |
| CAC 40 | 22/05 | 22 | 8 | +7,54 R | 0,78 | +8,12 R |
| DAX | 30/06 | 22 | 7 | +4,11 R | 0,43 | +9,07 R |
| SMI | 01/06 | 34 | 4 | −24,70 R | −4,86 | −22,31 R |

Dow, par mois : août 6 puts −0,26 R ; septembre 6 puts +0,37 R ; octobre 5 puts −2,92 R. Sans ses 3 meilleurs puts :
−9,64 R ; gains plafonnés à 5 R : −2,81 R.

**Verdict : pas d'avantage.** Sur l'historique, les puts de la principale sur le Dow perdent (−2,81 R, t −0,47) : c'est
le 2e plus mauvais des 10 marchés, après le SMI. Le bon résultat du suivi en avant (+9,02 R sur 11 puts) n'est pas
confirmé par la période précédente : il ressemble à une bonne série, choisie après coup. Rien n'est changé ; la
principale continue son suivi sur les 10 marchés ; aucun argent réel (règle 70).
