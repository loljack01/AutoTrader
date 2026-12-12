# Audit de la V2, de zonestops, du filtre open interest et du projet de test 18 (12/12/2026)

Demande de l'utilisateur : « Fais un audit sur cette nouvelle stratégie », puis « Les 4 » et « Avec calculs »
(limite de la règle 29 levée, 17e levée de décembre, registre ligne 99). Outil `scripts/rejeu_fce1.py` inchangé ;
mêmes 17 séances rejouables (17, 18, 20, 23, 25, 26, 27, 30/11 et 01-11/12), 1 point de frais sauf mention.
Rien n'est changé dans les règles ; aucun argent réel (règle 70).

## 1. V2 (règle 78, jugée en avant depuis le 11/12)

| Mesure | 17 séances (filtre partiel avant le 30/11) | Avec zones de stops (30/11-11/12) | En avant (11/12) |
|---|---|---|---|
| Trades / gagnants | 46 / 21 (46 %) | 16 / 10 (62 %) | 1 / 0 |
| Net | +128,2 (+7,82R) | +67,8 (+4,77R) | −6,5 |
| Gain moyen / perte moyenne | +18,8 / −10,7 | +12,2 / −9,0 | |
| t par trade / par jour | 0,92 / 1,34 | 1,45 / 1,28 | |
| Frais 2 pts / 3 pts | +82,2 / +36,2 | +51,8 / +35,8 | |
| Sans les 3 meilleurs trades | **−60,8** | +8,5 | |
| Pire baisse / série perdante | −72 / **9 trades** | −25,5 / 3 | |

Par heure (17 séances) : 8h00-9h15 −24,5 ; 9h15-12h −79 ; 12h-15h30 +60,2 ; 15h30-17h15 +92,8 ; 17h45-22h +78,8.
Sorties : 24 stops (−261) ; les gains viennent des sorties par moitié (« 1re zone + … », 19 trades, +285,7) et de 3 sorties à 22h (+103,5).

Constats :
- **Échantillon minuscule** : 16 trades avec le vrai filtre, 1 seul en avant. Rien n'est jugeable avant 30 trades.
- **Dépendance aux gros gains** : sur 17 séances, sans ses 3 meilleurs trades la V2 perd (−60,8) ; avec les zones
  de stops, elle reste à peine positive (+8,5).
- **Résiste aux frais** : encore +35,8 à 3 points (gain moyen nettement supérieur à la perte moyenne).
- **Série de 9 pertes** sur l'échantillon long : à prévoir psychologiquement si elle est un jour jouée.
- Les règles 72 à 78 sont nées de ces mêmes séances : le résultat de 30/11-11/12 est en partie flatteur par construction.

## 2. zonestops (règle 82, jugée, verdict à 100 trades)

| Mesure | Avec zones de stops (30/11-11/12) | En avant (02/12-11/12) | Présentée, mêmes séances (02/12-11/12) |
|---|---|---|---|
| Trades / gagnants | 51 / 30 (59 %) | 46 / 28 (61 %) | 66 / 36 (55 %) |
| Net | +136 (+9,68R) | **+126** (+8,11R) | +26 (−0,72R) |
| t par trade / par jour | 1,26 / 1,28 | 1,21 / 1,18 | 0,22 / 0,22 |
| Frais 2 pts / 3 pts | +85 / +34 | +80 / +34 | −40 / −106 |
| Sans les 3 meilleurs trades | +30 | +20 | −80 |
| Sans la meilleure séance | +48 | +38 | −49,5 |
| Pire baisse / série perdante | −59,5 / 4 | −59,5 / 4 | −90,5 / 6 |

**Par heure (en avant)** : **8h00-9h15 : 8 trades, +135,5** ; 9h15-12h +26,5 ; 12h-15h30 **−36,5** ; 15h30-17h15 −10 ;
17h45-22h +10,5. La présentée montre la même chose (8h00-9h15 +121,5 ; 12h-15h30 −113).

Constats :
- **Le principal défaut : tout le gain vient de 8h00-9h15.** Hors de ce créneau, zonestops fait −9,5 en avant. Or
  avant 9h00 le CAC cash n'est pas ouvert : les turbos sont cotés plus large et le point de frais retenu (règle 41)
  est probablement trop faible à cette heure. Le résultat réel pourrait être bien moins bon.
- 12h-15h30 perd pour zonestops comme pour la présentée.
- Avantage net sur la présentée sur les mêmes séances (+126 contre +26) et meilleure tenue aux frais : c'est la
  version la mieux placée, mais t ≈ 1,2, loin de 2.
- **Zones de stops saisies à la main, de largeur irrégulière** : 1 à 14,5 points selon les jours (30/11 : 8189,5-8200 ;
  01/12 : 8210,5-8225 ; 08/12 : deux zones de 10 points), lues dans le texte libre de `data/niveaux_cles.csv`. Une zone
  large bloque plus d'entrées : le résultat dépend de la façon dont la zone a été écrite ce soir-là.

## 3. Filtre de sens par l'open interest de la veille (registre ligne 98)

Sensibilité de la forme A (bloquer le sens contraire) au seuil et au décalage de date (décalage 2 = open interest
de l'avant-veille, au cas où la date de TradingView serait en retard d'un jour) :

| Version (sans filtre) | Seuil 500 | 1 000 | 2 000 | 3 000 | Seuil 1 000, décalage 2 |
|---|---|---|---|---|---|
| Présentée (+83) | +88,5 | +88,5 | +72,5 | +86,5 | +128,5 |
| V2 (+128,2) | +91,2 | +91,2 | +112 | +112 | +89,2 |
| zonestops (+214) | +171 | +171 | +197,5 | +217,5 | +242,5 |

Constats :
- **Résultat instable** : selon un seuil choisi arbitrairement ou un décalage d'un jour, l'écart va de −43 à +45
  points. C'est la signature du bruit, pas d'un effet.
- **Date de la donnée non vérifiée** : le décalage 2 fait mieux pour la présentée et zonestops, ce qui pourrait venir
  d'une date mal rattachée ou du hasard ; impossible de trancher sans la date de publication d'Euronext.
- **Échéances** : la série suit le contrat le plus proche et s'effondre avant chaque échéance (18-19/11 ; prochaine
  le 18/12) ; la règle des 20 000 contrats les écarte, mais les jours qui entourent l'échéance restent douteux.
- Verdict inchangé : pas d'avantage, ne pas l'utiliser.

## 4. Projet de test 18 (carte de liquidité automatique), relecture sans calcul

Le calculer maintenant brûlerait le test : relecture seulement. Défauts à corriger avant le figement :
1. **Pivots et cibles de plusieurs mois non définis** : le rejeu utilise aussi les zones « pivot » (pas d'entrée au
   milieu) et les zones de plusieurs mois (cibles de secours) ; la fiche ne dit pas comment la carte les produit.
2. **Largeur des zones** : regroupement à 3 points + 1 point de chaque côté donne des zones de 2 à 8 points, contre 9 à
   15 points à la main ; cela change le nombre de signaux. À fixer en connaissance de cause (ou largeur minimale).
3. **« Touché dans 2 des 3 séances »** : « touché » n'est pas défini (dans la zone ? à combien de points ?).
4. **±2 % du dernier cours** (environ ±165 points) : des niveaux lointains peuvent passer devant des niveaux proches
   plus utiles ; prévoir au moins les 2 plus proches de chaque côté.
5. **t par trade ou par jour** : le critère ne le précise pas.
6. **Comparaison** : seulement à la présentée avec la même carte ; ajouter, pour information, la V2 avec la carte
   manuelle sur les 17 séances communes.
7. **Créneau 8h00-9h15** : vu le point 2 de cet audit, donner le résultat avec et sans ce créneau (information), et
   des frais de 2 points avant 9h00.
8. **Changement de contrat** : les 3 séances passées peuvent chevaucher une échéance (écart entre contrats) ; écarter
   ou signaler les cartes construites à cheval sur une échéance.
9. **Annonces** : heures inconnues avant décembre ; la V2 peut y entrer. À signaler dans le résultat.
10. **Seuil** : 3,42 aujourd'hui, à recalculer au figement.

## Synthèse

| Stratégie | Ce qui tient | Défaut principal | Suite |
|---|---|---|---|
| V2 | Gain moyen nettement supérieur à la perte ; résiste aux frais | 16 trades réels, 1 en avant ; dépend de 3 gros gains | Continuer le suivi, juger à 30 puis 100 trades |
| zonestops | Meilleure que la présentée sur les mêmes séances ; tient à 3 points de frais | **Tout le gain vient de 8h00-9h15**, créneau où les frais réels sont sans doute plus élevés ; zones de stops de largeur irrégulière | Continuer ; ajouter au suivi un résultat « sans 8h00-9h15 » (information) serait un nouveau test |
| Filtre open interest | — | Résultat instable selon seuil et date | Abandonner |
| Test 18 | Débloque les rejeus sur trois mois | 10 points flous ou manquants dans la fiche | Corriger la fiche avant le figement |
