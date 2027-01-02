# Analyse complète et critique par quatre experts en analyse graphique (dimanche 27/12/2026)

Demande de l'utilisateur : « Faire une analyse complète et critique par tous les experts en analyse graphique »,
sur le graphique du FCE1 avant le lundi 28/12 et sur les règles des stratégies. Quatre écoles : smart money (ICT),
Dow et figures classiques, Wyckoff et profil de volume, Elliott et Fibonacci. Données du cache jusqu'au 24/12 13h59,
aucun appel TradingView, aucun nouveau calcul de règle (règle 29), aucun ordre ni argent réel (règle 70).

## Point vérifié par moi : le plafond de plusieurs mois mal converti

Les quatre experts signalent que la zone 8408-8414 écrite pour le 28/12 reprend les prix bruts des contrats de
novembre et décembre (8408,5 le 12/11, 8412-8413 les 04 et 09/12). Vérifié avec l'écart future - cash mesuré à la même
minute (médiane 9h30-17h) : 5,8 le 12/11, 8,5 le 04/12, 7,6 le 08/12, 7,4 le 09/12, 11,1 le 24/12 (contrat de janvier).
Ramenés au contrat de janvier par le cash : 8413,8 ; 8414,6 ; 8424,0 ; 8416,7. Le vrai plafond est donc vers
8414-8424 (les experts, avec l'écart au changement de contrat +12 / +19,5, le placent à 8424-8432,5). Le niveau écrit
est trop bas d'environ 6 à 10 points. L'écart cash du 24/12 est vers +11 (et non 13,4).

## FCE1 avant lundi : accords
- Tendance : hausse de 8016,5 (16/12, prix de janvier) à 8404,5 en 6 séances, sous le plafond d'un range de 6 semaines.
- Les quatre placent la barrière structurelle au-dessus de 8400 (8414-8432 selon la conversion) ; 8400-8405 reste le
  plafond du chiffre rond et des sommets égaux du 24/12 (aucun règlement au-dessus de 8395 depuis le 12/11).
- Supports communs : 8389-8395 (point de contrôle et VWAP du 24/12), 8375-8381 (plus bas du 24/12), 8356-8367
  (règlement du 23/12, creux de la vague iv).
- Scénario préféré : Dow et Elliott, correction sous 8377 (essoufflement 1h, divergence RSI, 5 vagues finies) ; Wyckoff,
  faux passage du haut (upthrust) ; smart money, prise de la liquidité au-dessus de 8404,5 ou balayage puis retour.
- Séance entre deux fêtes, volume mince, écart d'ouverture inconnu après 4 jours de pause : faible conviction partout.

## Critique des règles : accords
1. Niveaux de plusieurs mois en prix bruts de trois contrats (point vérifié ci-dessus).
2. Le stop, 2 points derrière l'extrême, tombe dans la zone de stops que la méthode écrit elle-même ; zonestops
   filtre l'entrée, jamais le stop ; 2 points = l'amplitude médiane d'une seule minute.
3. Les cibles ignorent la liquidité et la jambe en cours : 64 trades sur 101 du test 31 ont la cible plus proche que
   le stop (médiane 0,70) ; trades dans le sens de la jambe journalière +284,5 contre −54 (jambes connues après coup).
4. Aucune lecture de l'effort et du résultat (absorption du 24/12 à 9h) ni de la phase du marché pour les faux
   passages (test 32).
Justes : niveaux écrits la veille, décision à 15 minutes (test 31), zonestops, R4, revue des sommets et creux égaux.

Scénarios chiffrés de l'analyste smart money enregistrés pour le 28/12 (règle 102) : H au-dessus de 8408, B sous 8388,5.

## Correction appliquée (27/12, décision de l'utilisateur : « Oui corrige le plafond pour lundi »)

Ligne du 28/12 dans `data/niveaux_cles.csv` : résistance 8408-8414 (zone de stops 8415-8422) remplacée par 8414-8424
(zone de stops 8425-8430), conversion par le cash ; fixe_le 27/12, avant l'ouverture. Vérifié : le rejeu lit bien la
zone 8414-8424 et la zone de stops 8425-8430. Les autres niveaux du 28/12 et le jeu de plusieurs mois du 21/12 ne
changent pas.

## Accord des quatre experts sur « 8400 absorbe tout » (27/12)

Phrase commune (signée par les quatre, une fois leurs formulations rapprochées) : « À l'écran, la zone 8395-8405 a
arrêté les 11 attaques depuis novembre (7 rejets, 4 faux passages, aucune cassure tenue) et aucune séance n'a été
réglée au-dessus de 8395 depuis le 12/11. Ce n'est pas un mur absolu : en prix du contrat de janvier, la zone a cédé
6 fois du 12 au 16/11. Le plafond réel, mesuré par le cash, est 8414-8424 (un CAC cash à 8400 correspond à un FCE1 de
janvier d'environ 8411). Seule une clôture au-dessus de 8424, puis son maintien, change la lecture. »
Refusé par les quatre : « jamais » ou « toujours », un filtre « pas de cassure à 8400 » (nouveau test, règle 29), une
probabilité tirée de 11 cas, les 39 points de baisse moyenne pris comme objectif, tout ordre. Le mot « absorbe » est
contredit par le volume (Wyckoff : peu de volume au-dessus de 8405, l'arrêt se fait au règlement). Les trois experts
qui plaçaient le plafond à 8424-8432,5 retiennent 8414-8424.
