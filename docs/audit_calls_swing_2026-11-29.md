# Audit : pourquoi les calls du swing RSI(2) marchent (29/11/2026)

Demande de l'utilisateur : « Fais un audit pour voir pourquoi les calls marchent ». Relecture descriptive
des trades de la règle figée (au-dessus de la SMA200, RSI(2) < 10, sortie à la 1re clôture au-dessus de la
SMA5, stop 2,5 ATR, 10 jours au plus), 10 indices cash, 2012 → 27/11/2026, frais 0,05 %. **Aucune
variante n'est calculée et aucun réglage n'en découle** (règle 29) : les découpages ci-dessous sont de
l'information. Pour la comparaison avec les puts : `docs/audit_puts_swing_2026-11-29.md`.

| Mesure | Valeur |
|---|---|
| Trades | 1332, net **+92,5 R** (+0,069 R par trade), 69 % gagnants |
| Gain moyen / perte moyenne | +0,40 R / −0,67 R |
| Lendemain du signal | +0,033 R en moyenne, favorable 58 % des fois |
| Sorties | SMA5 83 % (+0,31 R en moyenne) ; stops 17 % (dont 2 % à l'ouverture, −1,29 R en moyenne) |
| Durée | 1 à 3 séances pour 67 % des trades ; ils font +170,7 R ; ceux de 4 séances et plus font −78,2 R |
| Concentration | sans les 20 meilleurs trades : +70,7 R (le gain ne dépend pas de quelques coups) |
| Recul pendant un trade gagnant | médiane 0,32 R ; 12 % des gagnants passent par −0,5 R |
| Indices / années | 10 sur 10 positifs ; 12 années sur 15 positives (pires : 2018 −26,5 R, 2020 −7,7 R) |
| Avant 2012 (contrôle hors échantillon du 05/11) | 1991-2011 : 1613 trades, +0,066 R par trade, t hebdomadaire 2,72 |
| Hasard (contrôle du 05/11) | entrées au hasard en tendance haussière : médiane +4,8 R, 95e centile +28,1 R, très loin de +97,8 R |

## Les causes

1. **Un vrai retour à la moyenne en tendance haussière.** Après 2 ou 3 jours de forte baisse (baisse
   médiane de 1,9 % sur les 3 jours avant le signal) dans un marché au-dessus de sa SMA200, les acheteurs
   reviennent : le lendemain est favorable 58 % des fois. L'effet est connu (Connors et Alvarez, 2009) et
   tient sur 35 ans, avant comme après sa publication.
2. **La pente de fond aide.** Au-dessus de la SMA200, la tendance de fond est haussière : chaque jour gardé
   profite en plus de la dérive à la hausse des indices (les puts la subissent).
3. **Une sortie rapide qui encaisse le rebond.** La sortie sur la SMA5 prend le rebond dès qu'il a lieu :
   l'essentiel du gain se fait en 1 à 3 séances. Les trades qui traînent (4 séances et plus) sont ceux où le
   rebond ne vient pas, et ils perdent : la règle coupe vite ce qui ne marche pas.
4. **Beaucoup de petits gains, des pertes limitées.** 69 % de gagnants pour un rapport gain/perte de 0,60 :
   l'équilibre serait vers 62 %, la marge est d'environ 7 points. Le stop large (2,5 ATR) est rarement touché
   (17 %) et laisse le rebond se faire.
5. **Robuste, pas chanceux.** Positif sur les 10 indices, sur 12 années sur 15, avant 2012 comme après, et
   très au-dessus du hasard ; le gain reste solide sans les meilleurs trades.

## Les limites (à garder en tête)

- **Avantage modeste** : +0,069 R par trade, soit environ 3 EUR par trade à 45 EUR le R. Il dépend des frais
  (0,05 % retenus, réalistes avec le financement, voir la règle 41).
- **Années difficiles** : 2018 (−26,5 R) et 2020 (−7,7 R) : des chutes rapides qui traversent le stop, parfois
  à l'ouverture. Le frein à −10 R est fait pour ces périodes.
- **Suivi en direct depuis le 05/11** : 5 trades du modèle, 0 gagnant, −5,07 R (aucun en argent réel, 0 sur 5
  au journal). 5 trades ne disent rien statistiquement (l'historique compte des séries de 5 pertes), mais
  c'est le contrôle des 30 trades et le frein qui jugeront.
- **Peu de signaux en marché baissier** : avec 7 indices sur 10 sous leur SMA200 (27/11), le swing attend ;
  c'est voulu.
- Découpages par distance à la SMA200 ou par niveau de RSI(2) : tous positifs, sans écart qui justifierait
  un réglage ; en choisir un après coup serait de l'ajustement.
