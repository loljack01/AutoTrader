# Test 36 : recherche des 3 meilleurs setups de PUT intraday sur 2026 (figé le 02/01/2027, avant tout code)

Décision de l'utilisateur, samedi 02/01/2027 : « Je veux vous cherchiez les 3 meilleurs setup qui se répètent plusieurs fois
par semaine sur l année 2026 pour les puts » ; au rappel de la règle 29 (4e test de janvier) : « Je lève la limite » ;
données « Les deux » (15 minutes puis 1 minute) ; catalogue « Les deux » (5 experts + catalogue large) ; critère
« t par séance, 1 pt de frais ». Règle 108. Aucun argent réel (règle 70). Recherche **exploratoire** : ses 3 gagnants sont des
candidats, pas des stratégies validées ; seul un suivi en avant, à figer par écrit, pourra les juger.

## Données
- Recherche : `data/cache/FCE1_15m.csv`, séances du 26/05 au 31/12/2026 (heure de Paris, 8h00-22h00 ; 14h00 les 24 et 31/12).
- Contrôle : mêmes règles sur des bougies de 15 minutes refaites depuis `data/cache/FCE1_1m.csv` (16/09-31/12), sorties jugées minute par minute.
- Exclus : les 3e vendredis (premier jour d'un nouveau contrat : le plus haut et le plus bas de la veille viennent de l'ancien).
- Limite : pas d'historique des annonces, donc la règle 35 n'est pas appliquée.

## Exécution commune (sauf règle propre au setup)
- Signal à la clôture d'une bougie de 15 minutes ; entrée à ce prix ; 1 point de frais par trade.
- Entrée entre 8h15 et 21h00, jamais à une clôture de 17h15 à 17h45 (R4).
- Stop par défaut : le plus haut de la bougie du signal et de la précédente + 2. Risque de 4 à 30 points, sinon pas de trade.
- Cible par défaut : 1,5 fois le risque. Sortie au temps : 16 bougies (4 h) ou fin de séance.
- Stop et cible dans la même bougie : stop retenu. Une position à la fois, 2 trades au plus par séance et par setup.

## Catalogue (24 setups de PUT)
Experts (adaptés au 15 minutes, règles de leurs fiches du 02/01) : X1 piège au-dessus du plus haut de la veille (Wyckoff),
X2 faux passage d'une résistance forte de `niveaux_cles.csv` (Dow ; niveaux seulement depuis le 17/11), X3 vagues 1-2 après
faux passage (Elliott), X4 balayage du plus haut de la veille (smart money), X5 faux passage rejeté (graphique pur).
Catalogue large : C1 cassure du plus bas de la veille ; C2 cassure du range 9h00-9h30 avant 12h00 ; C3 nouveau plus bas du
jour après 10h00 ; C4 rejet de la VWAP ; C5 repli sur la moyenne exponentielle 20 en tendance baissière (20 < 50) ; C6 double
sommet (zigzag 12 points) ; C7 avalement baissier au plus haut du jour ; C8 étoile filante au plus haut du jour ; C9 RSI 14 qui
repasse sous 70 ; C10 écart d'ouverture haussier (≥ 10 points sur 17h30 de la veille) qui se referme ; C11 continuation d'une
structure baissière ; C12 faux nouveau plus haut du jour après 10h00 ; C13 cassure d'un range serré (16 bougies, ≤ 20 points) ;
C14 bougie baissière forte de 15h30 ; C15 cassure d'une bougie intérieure ; C16 trois clôtures baissières après le plus haut du
jour ; C17 rejet de la bande de Bollinger haute ; C18 rejet sous le plus haut de la veille sans le dépasser ; C19 échec du retour
au-dessus du plus bas de la veille. Définitions exactes : `scripts/recherche_setups_put.py`, commité avec les résultats.

## Critère et sélection
- D_j = gain net du setup la séance j, 0 sans trade ; t = moyenne(D) / (écart-type(D) / √n), toutes les séances comptées.
- Éligible : au moins 2 trades par semaine en moyenne. Les 3 meilleurs t éligibles sont les candidats.
- Affichés à côté, sans changer le classement : total net, gain par trade, % de gagnants, gain en R, chaque moitié de la
  période, le miroir CALL (même code sur les prix inversés), un placebo (mêmes heures, même risque et même cible, séances tirées
  au hasard, graine 36, 500 tirages) et le contrôle en 1 minute.
- Seuil du registre : 188 décisions, z = 3,464 ; avec 24 setups comparés, aucun n'est attendu au-dessus. Un candidat doit avoir
  un total net > 0 sur chaque moitié et faire mieux que son miroir CALL et que le placebo pour être proposé au suivi en avant.
- Rien n'est modifié après les résultats : un changement serait un nouveau test.
