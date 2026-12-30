# Analyse du FCE1, séance du mercredi 30/12/2026 (lecture de 8h00 à 13h22)

Lecture après coup, demandée à 13h20 sur capture. Pas un signal, pas un ordre (règle 29). Aucune stratégie en argent
réel (règle 70). Données : FCE1! 1 minute (1 appel TradingView), double contrôle `lecture_fce1_jour.py` : CONCORDE
(plus haut 8431,5 à 08:41, plus bas 8397 à 13:20, VWAP 8414,8). La capture (haut 8431,5, bas 8397, dernier 8398)
concorde. Équivalent cash : écart du 29/12 à 17h34, 8,4 points (pas de mesure du jour).

## Actualités (règle 68)

| Heure de Paris | Fait | Source | Statut |
|---|---|---|---|
| vers 10h40 | CAC cash au plus haut depuis 3 mois en séance (8 420,75), Kering −3,4 % | Idéal Investisseur | titre seulement |
| début d'après-midi | CAC cash 8 398 (+0,02 %), séance atone avant les minutes de la Fed | BFM Bourse | titre seulement |
| 20h00 (habituel) | Minutes de la Fed attendues ; absentes du calendrier TradingView du matin | BFM Bourse, ABC Bourse | titre seulement |
| aujourd'hui | Dernière séance de Xetra (DAX) jusqu'à 14h00 | Boursorama | titre seulement |

Aucune actualité reliée à un mouvement : aucune heure ne concorde.

## La journée réelle (8h00-13h22)

Règlement de la veille 8406,5. Ouverture 8420,5 (écart haussier de 14 points). Plus haut 8431,5 à 08:41, plus bas
8397 à 13:20, dernier 8397,5.

| Heure | De → à | Points | Ce qui s'est passé |
|---|---|---|---|
| 08:00-08:41 | 8417,5 → 8431,5 | +14 | montée à 0,4x le volume, entre de 0,5 point dans la zone de stops des vendeurs 8431-8436 |
| 08:41-09:00 | 8431,5 → 8414 | −17,5 | bougie de 9h00 à 6x le volume, mèche basse, clôture 8423,5 |
| 09:04-09:46 | 8428,5 → 8406 | −22,5 | deux grandes bougies rouges 15m (09:15, 09:30) |
| 09:46-10:31 | 8406 → 8425 | +19 | rebond jusqu'à la résistance 8423-8430, étoiles filantes 10:30 et 10:45 |
| 10:31-12:04 | 8425 → 8398,5 | −26,5 | grande bougie rouge de 11:00 (corps 11,5), trou baissier 8410,5-8418 |
| 12:04-12:51 | 8398,5 → 8411,5 | +13 | rebond sous la VWAP, étoile filante 12:45 |
| 12:51-13:20 | 8411,5 → 8397 | −14,5 | trou baissier 15m de 13:00 (8400,5-8405), pivot 8402-8408 cassé |

## Figures et structure

- Faux passage du plafond pour la 2e séance de suite : 8430 le 29/12, 8431,5 le 30/12, chaque fois rejeté.
- Sommets descendants 8431,5 → 8428,5 → 8425 → 8411,5 et creux descendants 8414 → 8406 → 8398,5 → 8397 : structure
  baissière en séance ; prix sous la VWAP depuis 11:00.
- Le prix arrive sur le support fort 8395-8399,5 (creux 8395 des 28 et 29/12) ; zone de stops des acheteurs
  8389-8394 juste dessous (déduite).
- Volumes faibles hors de 9h00 (fin d'année).

## Rejeu causal, version bornes (fait foi, règles 43, 49, 101)

| Heure | Sens | Entrée | Stop | Sortie | Net | Cause |
|---|---|---|---|---|---|---|
| 08:42-08:55 | CALL | 8430,5 | 8423 | 8423 | −8,5 | achat sous la zone de stops des vendeurs, cible jamais approchée |
| 09:15-09:31 | CALL | 8423,5 | 8411,5 | 8411,5 | −13 | stop 12 pour une cible 6,5 |
| 10:00-10:02 | PUT | 8412,5 | 8416,5 | 8416,5 | −5 | vente contre le rebond du creux 8406 |
| 10:45-10:55 | CALL | 8419 | 8414,5 | 8423 | +3 | |
| 12:46-13:11 | CALL | 8408,5 | 8400 | 8400 | −9,5 | call dans une structure descendante, sous la VWAP |

Total : 5 trades, −28 bruts, −33 nets. Les 4 perdants sont ajoutés au journal (règle 42).

Occasions écartées : puts sur le rejet de 8423-8430 de 10:35 à 10:57 (bloqués par R1) avant la baisse à 8398,5 ;
puts de 09:01, 09:11, 12:03 et 12:25 ignorés (cible à 2 points ou moins) ; calls de 13:13 et 13:15 sur 8395-8399,5
bloqués par R1.

| Version | Trades | Net |
|---|---|---|
| bornes (présentée) | 5 | −33 |
| zonestops | 4 | −36 |
| base_zonestops (test 31) | 6 | −15,5 |
| M1 | 3 | −27,5 |
| I1 | 4 | −36 |

Constat : les entrées du matin ont acheté le plafond et les rebonds dans une structure de sommets descendants ; les
ventes du rejet de 10:35-10:57 étaient bloquées par R1. Constat seulement : en tirer un filtre serait un test (règle 29).
La séance n'est pas finie : le rejeu de 22h20 fait foi pour la journée complète.

## Synthèse des experts en analyse graphique (13h20-14h, lecture causale, après coup)

Smart money, Dow, Wyckoff et Elliott, sur le même dossier de données exactes. Chiffres revérifiés dans les barres 1 minute
(833 lots de 09:01 à 09:06 ; 68 puis 53 lots par minute sur le creux 8406 ; aucun call de rebond du rejeu de 12:04 à 12:15).
La limite Elliott « vague 5 sous 8432 » n'est pas écrite telle quelle dans la fiche du 27/12 (qui donne le plafond 8424-8432,5).

| # | Mouvement | Lecture commune | Entrée vue (accord) | Rejeu bornes | Confiance |
|---|---|---|---|---|---|
| 1 | 08:00-08:41 +14 | montée sans volume (0,4x) vers le plafond, RSI 78-81 | aucune (3 sur 4) | aucun signal | faible |
| 2 | 08:41-09:00 −17,5 | faux passage de 0,5 pt dans la zone de stops 8431-8436, 2e jour de suite | PUT 08:43-08:45 vers 8424,5-8427, stop 8433,5, cible 8418,5 puis 8414 (4 sur 4) | CALL 08:42 à 8430,5, −8,5 | moyenne |
| 3 | 09:04-09:46 −22,5 | 9h00 à 6x le volume, puis sommet plus bas 8428,5 sur 833 lots | PUT 09:06-09:07 vers 8422-8424, stop 8429,5-8433,5, cible 8408 (4 sur 4) | PUT 09:07 bloqué R1, 09:01 et 09:11 ignorés (cible 2 pts), CALL 09:15 −13 | moyenne à forte |
| 4 | 09:46-10:31 +19 | ventes épuisées sur le pivot 8402-8408 sans le casser | CALL 09:48-10:00 vers 8408-8412,5, stop 8404-8405, cible 8418,5-8423 (4 sur 4) | CALL 09:48 bloqué R1, PUT 10:00 −5 | faible |
| 5 | 10:31-12:04 −26,5 | 3e sommet plus bas dans 8423-8430, étoiles filantes 10:30 et 10:45 | PUT 10:45-11:00 vers 8417,5-8419, stop 8426-8427, cible 8408 puis 8399,5 (4 sur 4) | PUT 10:35, 10:38, 10:57 bloqués R1 ; CALL 10:45 +3 | la plus forte |
| 6 | 12:04-12:51 +13 | marteau de 12:00 sur le support 8395-8399,5, volume qui sèche | CALL 12:15 vers 8403, stop 8396,5-8397, cible 8408-8411,5 (4 sur 4) | pas de call ; PUT ignorés ; CALL tardif 12:46 | faible |
| 7 | 12:51-13:20 −14,5 | 4e sommet plus bas 8411,5, étoile filante 12:45 sous la VWAP, rebond à 0,4x | PUT 13:00-13:05 vers 8405,5-8406, stop 8412,5-8414, cible 8399,5-8395 (4 sur 4) | CALL 12:46 −9,5 ; CALL 13:13 et 13:15 bloqués R1 (à juste titre) | moyenne |

Fil conducteur (4 sur 4) : faux passage du plafond puis escalier de sommets et creux descendants sous la VWAP ; la version
bornes lit chaque zone sans le sens de la séance (4 calls sur 5) ; R1 (60 minutes) a bloqué les puts de rejet dans le sens
de la structure ; les cibles de 3 points ou moins ont écarté les autres.

Pistes proposées (une ligne chacune, aucun résultat ; nouveau test seulement par décision du dimanche, règle 29) :
R1 jugé sur la structure (dernier sommet plus bas ou creux plus haut confirmé) plutôt que sur 60 minutes (smart money,
Elliott) ; pas de call sous un sommet plus bas confirmé et sous la VWAP (Dow) ; pas de rebond dans une suite de sommets
descendants quand la montée se fait sous 0,5x le volume (Wyckoff).

### Ajout : analyste graphique pur (figures chartistes)

Chiffres vérifiés dans les barres 1 minute (seule correction : plus haut après 11:00 = 8416,5, pas 8418,5).

| # | Figure lisible avant | Entrée vue | Rejeu bornes |
|---|---|---|---|
| 1 | cassure nocturne du rectangle du 29/12 soir 8402,5-8417,5 (hauteur 15), retest tenu à 8417,5-8418,5 | CALL 08:15 vers 8421,5, stop 8417, objectif 8432,5 (atteint à 1 pt : 8431,5) | aucun niveau entre 8418,5 et 8423 |
| 2 | double sommet sur deux jours 8430 / 8431,5, fausse cassure | PUT 08:45 vers 8426,5, stop 8432, cible 8418,5 (atteinte 08:58) | CALL 08:42 −8,5 |
| 3 | double sommet 8431,5 / 8428,5, ligne de cou 8414 cassée à 09:30 | PUT 09:10 vers 8425 (anticipé) ou 09:35 vers 8411 (classique, gain limité) | PUT 09:07 bloqué R1, CALL 09:15 −13 |
| 4 | avalement haussier 5 min sur le pivot, retour vers la ligne de cou | CALL 09:50 vers 8412, stop 8405,5, cible 8418 (atteinte 10:07) | CALL 09:48 bloqué R1, PUT 10:00 −5 |
| 5 | 3e sommet plus bas, deux étoiles filantes, rectangle 8414,5-8425 | PUT 11:00 vers 8418, stop 8425,5, objectif 8404 (atteint 11:36) | PUT bloqués R1 x3, CALL 10:45 +3 |
| 6 | marteau 15 min et avalement 5 min sur 8395-8399,5 | CALL 12:15 vers 8403, stop 8398, cible 8410,5 (atteinte 12:50) | CALL tardif 12:46 −9,5 |
| 7 | 4e sommet plus bas, étoile filante sous le trou de 11:00 | PUT 13:00 vers 8405,5, stop 8412, objectif 8396,5 (8397 à 13:20) | aucune vente possible (cible ≤ 3 pts) |

Figure d'ensemble : double sommet 8431,5 / 8428,5, ligne de cou 8414, objectif 8396,5 atteint à 0,5 pt (8397 à 13:20) ;
sur deux jours, triple sommet au plafond d'un rectangle 8395-8431,5. Piste (règle 29, sans calcul) : ne plus appliquer R1
dans le sens d'une figure de retournement dont la ligne de cou est cassée.
