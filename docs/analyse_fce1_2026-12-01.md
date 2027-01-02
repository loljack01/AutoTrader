# Analyse du FCE1, mardi 01/12/2026 (séance en cours, données jusqu'à 8h22)

Lecture après coup, sans argent (règle 37). Données 1 minute en temps réel, double contrôle CONCORDE.
Niveaux fixés le 30/11 à 22h27 : 8 199 résistance (stops 8 211-8 225), 8 175-8 178 pivot, 8 150-8 156
support, 8 117-8 122 support. Équivalent cash incertain : écart FCE1 − cash de +2 le 27/11 et d'environ +10
le 30/11 (mesure à 17h35 dans une minute très agitée).

## Jusqu'à 8h22

Dernier cours de lundi 22h : 8 185,5. Ouverture 8 208,5 (+23), plus haut 8 210 à 8h00, plus bas 8 189 à 8h22.
Même schéma que lundi : ouverture au-dessus de 8 199, retour dessous dès 8h02 (8 198), retest à 8 199 à 8h11
(clôture exactement sur la borne) puis rejet ; bougie 8h15 rouge pleine (8 196,5 → 8 189), volume faible
(0,3 fois). RSI 15m de 73 à 64 ; prix sous le VWAP (8 199,1).

| Heure | Ordre | CALL | PUT | Niveau FCE1 | Lecture | Résultat |
|---|---|---|---|---|---|---|
| 8h00-8h14 | aucune entrée (avant 8h15) | | | 8 199 | ouverture au-dessus, retour dessous à 8h02, retest à 8h11 | — |
| 8h15 | ACHAT | | 8 197 *(base et filtrée seulement)* | rejet de 8 199 (plus haut 8 210) | stop 8 212, cible 8 178 (haut du pivot) | ouvert, +7 net à 8h22 |
| 8h15-8h22 | aucune entrée (versions minute) | | | 8 199 | le franchissement de 8 199 a eu lieu à 8h02 et 8h12, avant 8h15 | — |

Version présentée (minute + R1 + R4) : aucun trade. Prochain niveau sous le cours : le pivot 8 175-8 178
(ne pas trader au milieu).

## Mise à jour à 8h52

Plus bas **8 187 à 8h24** (2 points sous le creux de 8h22 ; marteau 15m de 8h15, volume 0,4 fois), puis
remontée : 8 194 à 8h29, 8 197,5 à 8h34, **cassure de 8 199 à 8h37** (8 199 → 8 204, clôture 8 203, 42 lots, plus
gros volume depuis 8h01) ; retest de la borne de 8h38 à 8h45 (plus bas 8 198,5, quatre clôtures à 8 199-8 199,5
sans clôture dessous), puis 8 207 à 8h51. Dernier 8 203,5. Bougie 15m de 8h30 : avalement haussier, trou de
cotation haussier 8 196,5-8 198,5 ; RSI 74 ; prix au-dessus du VWAP (8 198,7).

| Heure | Ordre | CALL | PUT | Niveau FCE1 | Bougie 15m | Indicateurs | Support / résistance, figure | Lecture smart money | Résultat |
|---|---|---|---|---|---|---|---|---|---|
| 8h15 | ACHAT | | 8 197 *(base et filtrée)* | rejet de 8 199 | 8h00 rouge | RSI 73 | sommet 8 210 | | ouvert, −6,5 brut à 8h52 (stop 8 212) |
| 8h38 | **ACHAT** | **8 203** | | cassure de 8 199 vers le haut | 8h30 avalement haussier | RSI 72, au-dessus du VWAP | creux montants 8 187 → 8 189 → 8 191 sous la résistance | compression sous 8 199 puis sortie avec volume ; les stops au-dessus de 8 210,5 restent à prendre | ouvert, stop 8 197, cible 8 230 (bord de la zone de plusieurs mois) ; **+0,5 brut à 8h52** (plus haut 8 207, plus bas 8 198,5) |
| 8h38-8h45 | renfort signalé | *8 199-8 199,5* | | retest de la borne cassée | 8h45 | | 8 199 devenu support | | non compté (une position à la fois) |

Rejeu causal (`rejeu_fce1.py 2026-12-01 --annonces 11:00,16:00`, sans `--suivi`) : versions minute, minute + R1,
**minute + R1 + R4 (présentée)**, minute + R1 + R7c et les 7 versions d'information : le même call de 8h38, +0,5
latent ; base et filtrée : put de 8h15, −6,5 latent. R1 ne bloque pas (cassure dans le sens de l'heure). Annonces à
venir : 11h00 (inflation zone euro), 16h00 (ISM, JOLTS) ; pas d'entrée dans les 15 minutes autour.

## Mise à jour à 9h12

Après 8 207 (8h51) : **descente à 8 193,5 à 8h57** (131 lots, sous 8 199) puis, avec l'ouverture du cash,
**8 210,5 à 8h59 et plus haut du jour 8 218,5 à 9h01** (753 lots à 9h00) : entrée dans la zone de stops 8 211-8 225
au-dessus de 8 199. Retour à 8 203 à 9h11 ; dernier 8 205. Bougie 15m de 8h45 : 3,7 fois le volume, clôture au plus
haut (8 210,5) ; bougie de 9h00 en cours : étoile filante (mèche haute 9, volume 17,5 fois) ; VWAP 8 207,3.

| Heure | Ordre | CALL | PUT | Niveau FCE1 | Bougie 15m | Indicateurs | Support / résistance, figure | Lecture smart money | Résultat |
|---|---|---|---|---|---|---|---|---|---|
| 8h57 | **VENTE** | **8 197** | | stop | 8h45 | RSI 77 | retour sous 8 199 | les stops courts sous la borne sont pris juste avant le cash | ❌ −6 brut, **−7 net** |
| 9h00 *(9h00)* | **ACHAT** | **8 210,5** | | nouvelle cassure de 8 199 vers le haut | 8h45 clôture au plus haut, 3,7 fois | RSI 77 | 8 199 | ouverture du cash ; prise des stops 8 211-8 225 jusqu'à 8 218,5 | ouvert, stop 8 197, cible 8 230 ; **−5,5 brut à 9h12** |
| 9h00 | VENTE | | 8 212 *(base et filtrée)* | stop du put de 8h15 | | | | | ❌ −15 brut, −16 net |

Rejeu causal à 9h12 : **minute + R1 + R4 (présentée) : 1 perdant (−7 net) et le call de 9h00 ouvert (−5,5 latent)** ;
identique en minute, minute + R1, minute + R1 + R7c. Base et filtrée : −16 net. Le perdant de 8h38 est ajouté au
journal (règle 60) : même schéma que le put de 8h31 du 30/11 (stop court pris juste avant l'ouverture du cash).

## Mise à jour à 11h51

| Heure | De → à | Points | Ce qui s'est passé |
|---|---|---|---|
| 9h01-9h32 | 8 218,5 → **8 171,5** | −47 | rejet de la zone de stops 8 211-8 225 (étoile filante 15m de 9h00, volume 20 fois) ; 8 199 perdu à 9h20 ; trous de cotation baissiers 5m à 9h20, 9h25 et 9h30 ; plus bas du jour sous le pivot 8 175-8 178 |
| 9h32-10h12 | 8 171,5 → 8 208,5 | +37 | marteau 15m de 9h45 (mèche basse 9) puis reprise de 8 199 à 10h10 |
| 10h12-11h00 | 8 208,5 → 8 181,5 | −27 | retour sous 8 199 à 10h19 ; grande bougie rouge 15m de 10h45 ; plus bas 8 181,5 à 11h00 (inflation zone euro, 192 lots ; chiffre publié non vérifié) |
| 11h00-11h51 | 8 181,5 → 8 200 → 8 197,5 | +16 | avalement haussier 15m de 11h00 ; 8 200 à 11h10 ; range 8 188-8 200,5 ; dernier 8 197,5 (VWAP 8 196,5) |

Structure : 8 199 franchi dans les deux sens au moins 8 fois depuis 8h00 (8h02, 8h37, 8h57, 8h59, 9h20, 10h10,
10h19, 11h10) : la borne sert d'aimant, pas de frontière. Sommets descendants 8 218,5 → 8 208,5 → 8 200,5 ;
creux montants 8 171,5 → 8 181,5 → 8 188 : **triangle symétrique autour de 8 199** (constat après coup).

| Heure | Ordre | CALL | PUT | Niveau FCE1 | Bougie 15m | Indicateurs | Support / résistance, figure | Lecture smart money | Résultat |
|---|---|---|---|---|---|---|---|---|---|
| 9h21 | **VENTE** | **8 197** | | stop du call de 9h00 | 9h15 grande rouge, volume 5,2 fois | RSI 73 → 52 | 8 199 reperdu | achat au pic de l'ouverture du cash dans la zone de stops | ❌ −13,5 brut, **−14,5 net** |
| 9h23 | *ignoré* | *8 199* | | rebond sur 8 199 | | | | | cible 8 200 à 0,5 point |
| 9h24 | **ACHAT** | | **8 196** | cassure de 8 199 vers le bas | 9h15 | | trou baissier 5m 9h20 | | |
| 9h31 | **VENTE** | | **8 178** | cible (haut du pivot) | 9h30 | | | | ✅ +18 brut, **+17 net** |
| 9h33 | **ACHAT** | | **8 172,5** | rejet du pivot 8 175-8 178 (plus haut de la fenêtre 8 204,5) | 9h30, mèche basse 11,5 | RSI 55 | plus bas du jour 8 171,5 | vente au plus bas après −47 ; stop 34, cible 16,5 | |
| 10h11 | **VENTE** | | **8 206,5** | stop | 9h45 marteau, 10h00 haussière | RSI 62 | reprise de 8 199 | | ❌ −34 brut, **−35 net** |
| 10h18 | *écarté (R1)* | *8 202,5* | | rebond sur 8 199 | | | | contre la baisse de la dernière heure | non pris |
| 10h20 | **ACHAT** | | **8 198** | rejet de 8 199 (plus haut 8 208,5) | 10h15 doji | RSI 62 | sommet plus bas | | ouvert, stop 8 210,5, cible 8 178 ; **+0,5 brut à 11h51** (plus bas 8 181,5 à 11h00, cible manquée de 3,5) |

Rejeu causal à 11h51 : **minute + R1 + R4 (présentée) : 4 trades clos, 1 gagnant, −39,5 net ; put de 10h20 ouvert
(+0,5 brut)**. Identique en minute, minute + R1 et minute + R1 + R7c. Base et filtrée : −21,5 net (6 trades,
dont 2 gagnants). Versions d'information : R7a et R7 à −62,5. Perdants
de 9h00 et 9h33 ajoutés au journal (règle 60).

## Mise à jour à 12h37

Range 8 188-8 200,5 jusqu'à 11h59, puis **sortie du triangle par le haut à 12h00** (avalement haussier 15m,
trou de cotation haussier 8 199-8 206) : 8 209 à 12h11 (sommet de 10h12 à 8 208,5 dépassé ; zone rouge LuxAlgo
8 203,5-8 208,5 effacée), **8 211 à 12h30**, volume faible (0,2 à 0,9 fois ; pic de 266 lots à 12h26). Dernier
8 208 ; bougie 15m de 12h30 en cours : étoile filante ; RSI 62 ; prix au-dessus du VWAP (8 197,3).

| Heure | Ordre | CALL | PUT | Niveau FCE1 | Bougie 15m | Indicateurs | Support / résistance, figure | Lecture smart money | Résultat |
|---|---|---|---|---|---|---|---|---|---|
| 12h30 | **VENTE** | | **8 210,5** | stop du put de 10h20 (2 points au-dessus du sommet de 10h12) | 12h30 étoile filante (en cours) | RSI 62, au-dessus du VWAP | triangle cassé par le haut à 12h00 | stops au-dessus de 8 208,5 pris, volume faible | ❌ −12,5 brut, **−13,5 net** |
| 12h00-12h37 | aucune entrée (présentée) | | | 8 199 | | | | | position put encore ouverte au moment de la cassure (une position à la fois) ; ensuite aucun nouveau franchissement |
| 12h15 | ACHAT *(base et filtrée)* | 8 206 | | cassure de 8 199 (clôture 15m) | 12h00 | | | | ouvert, cible 8 230 |

Rejeu causal à 12h37 : **minute + R1 + R4 (présentée) : 5 trades, 1 gagnant, −53 net, aucune position**. Identique
en minute, minute + R1 et minute + R1 + R7c. Base −24, filtrée −25 (call de 12h15 ouvert). Perdant de 10h20 ajouté au
journal (règle 60).

## Correction D1 (règle 61, décision de 12h50) : rejeu de la séance avec la détection corrigée

Un retournement doit désormais arriver du bon côté de la zone. Le put de 9h33 (traversée du pivot venue du haut)
et le put de 10h20 n'existent plus ; le rejeu corrigé, jusqu'à 12h40, donne pour la **version présentée (minute + R1
+ R4)** :

| Entrée | Sens | Prix | Stop | Sortie | Net |
|---|---|---|---|---|---|
| 8h38 | call, cassure de 8 199 | 8 203 | 8 197 | 8h57 stop | −7 |
| 9h00 *(9h00)* | call, cassure de 8 199 | 8 210,5 | 8 197 | 9h21 stop | −14,5 |
| 9h24 | put, cassure de 8 199 vers le bas | 8 196 | 8 201 | 9h31 cible 8 178 | +17 |
| 9h41 | call, cassure du pivot 8 175-8 178 | 8 182,5 | 8 173 | 10h09 cible 8 199 | +15,5 |
| 10h11 | call, cassure de 8 199 | 8 203,5 | 8 197 | 10h20 stop | −7,5 |
| 11h12 | put, rejet de 8 199 venu du bas | 8 197 | 8 202 | 12h01 stop | −6 |

**6 trades, 2 gagnants, −2,5 net** (contre −53 avec l'ancienne détection, `--avant-d1`). Identique en minute + R1 et
minute + R1 + R7c ; minute −4 ; base −21,5, filtrée −22,5. Le suivi du test 16 repart aujourd'hui (règle 61) ; la
séance sera enregistrée par la tâche de 22h20. Journal : les puts de 9h33 et 10h20 passent en source « avant
correction D1 » ; les perdants de 10h11 et 11h12 sont ajoutés.

## Mise à jour à 15h55 (détection corrigée, règle 61)

| Heure | De → à | Points | Ce qui s'est passé |
|---|---|---|---|
| 12h30-12h55 | 8 211 → 8 198 | −13 | étoile filante 15m de 12h30, grande bougie rouge de 12h45, trou baissier 8 201,5-8 204,5 |
| 13h00-13h59 | 8 192 → 8 203,5 → 8 194,5 | | range autour de 8 199 (double creux 8 192 à 13h00 et 13h25), volume 0,3 à 0,7 fois |
| 14h00-14h21 | 8 200 → **8 184** | −16 | grande bougie rouge 15m de 14h00 (trou baissier 8 192-8 194,5) |
| 14h21-15h44 | 8 184 → 8 202,5 | +18,5 | creux 8 184 (14h21), 8 184,5 (14h45), 8 188 (15h00 et 15h30) ; ouverture américaine 15h30 (271 lots), marteaux 15m de 15h00, 15h15 et 15h30, volume 2 à 2,7 fois |
| 15h44-15h55 | 8 194,5 → 8 208,5 → 8 207 | +14 | montée avant l'ISM de 16h00 (trou haussier 5m 8 202-8 207) ; cause non vérifiée |

Zones IOFSC (calcul, réglages 4 / 8 / 8, mode d'origine comme l'écran) : rouge 8 206-8 208,5 (25,6 %, connue à
12h48) toujours active, le prix est dedans à 15h55 ; vertes 8 197,5-8 199,5 (40 %, connue à 15h53), 8 188-8 189,5
(77 %), 8 184,5-8 185,5 (65 %).

| Heure | Ordre | CALL | PUT | Niveau FCE1 | Bougie 15m | Indicateurs | Support / résistance, figure | Lecture smart money | Résultat |
|---|---|---|---|---|---|---|---|---|---|
| 13h10-13h14 | *écartés (R1)* | *8 199-8 200* | | rebond sur 8 199 | 13h00 marteau | | | contre la baisse de la dernière heure | non pris |
| 13h22 | **ACHAT** | | **8 196,5** | rejet de 8 199 venu du bas (plus haut 8 201,5) | 13h15 | RSI 53 | double creux 8 192 sous la borne | | |
| 13h39 | **VENTE** | | **8 203,5** | stop | 13h30 doji | RSI 54 | | montée lente, volume 6 à 19 lots | ❌ −7 brut, **−8 net** |
| 14h00 | *ignoré* | *8 199,5* | | rebond sur 8 199 | | | | | cible 8 200 à 0,5 point |
| 14h01-14h03 | *écartés (R1)* | | *8 198* | rejet de 8 199 | 14h00 | | | contre la hausse de la dernière heure | non pris ; le marché est descendu à 8 184 |
| 15h46 | *écarté (R1)* | | *8 197* | rejet de 8 199 | 15h45 | | | contre la hausse de la dernière heure | non pris ; le marché est monté à 8 208,5 |
| 15h48-15h55 | *non détecté* | *≈ 8 202* | | passage de 8 199 par paliers d'une minute | 15h45 | RSI 60 | | | aucune minute ne passe de ≤ 8 199 à ≥ 8 202 : pas de cassure selon la règle ; de plus, 15h45-16h15 est autour de l'annonce de 16h00 (règle 35, non appliquée par le rejeu, défaut D3) |

Rejeu causal à 15h55 : **minute + R1 + R4 (présentée) : 7 trades, 2 gagnants, −10,5 net, aucune position**. Identique
en minute + R1 et minute + R1 + R7c ; minute −24 ; base −48,5 ; filtrée −49,5 (put de 14h15 stoppé à 15h43). Perdant de
13h22 ajouté au journal.

## Mise à jour à 18h40 (détection corrigée, règle 61)

Écart FCE1 − cash mesuré aujourd'hui : CAC cash 8 217,69 à la clôture, FCE1 8 227,5 à 17h35, soit **≈ +10**
(cash ≈ FCE1 − 10).

| Heure | De → à | Points | Ce qui s'est passé |
|---|---|---|---|
| 15h55-16h22 | 8 208,5 → **8 175** | −33,5 | ISM et JOLTS à 16h00 : avalement baissier 15m de 16h00 (corps 23,5, volume 2,1 fois) ; chiffres publiés non vérifiés ; creux sur le haut du pivot 8 175-8 178 |
| 16h22-16h45 | 8 175 → 8 202 | +27 | rebond depuis le pivot, 8 199 repassé par paliers (16h37-16h40) |
| 16h45-17h29 | 8 202 → 8 228 | +26 | grandes bougies vertes, trous haussiers 15m 8 204-8 211,5 et 8 215-8 217 ; sommet de lundi (8 225) dépassé à 17h28 |
| 17h29-17h35 | 8 228 → 8 215,5 → 8 232 | | fixing : balayage à 8 215,5 (17h33) puis 2 055 lots à 17h34 (plus gros volume de la journée) |
| 17h35-18h40 | 8 232 → **8 243,5** (18h04) → 8 237,5 | +11,5 | plus haut du jour, volume faible après le cash |

Structure : sortie du range 8 171,5-8 218,5 par le haut ; la zone de stops 8 211-8 225 au-dessus de 8 199 est prise ;
**plus haut du jour 8 243,5 à 18h04** ; RSI 15m 70.

| Heure | Ordre | CALL | PUT | Niveau FCE1 | Bougie 15m | Indicateurs | Support / résistance, figure | Lecture smart money | Résultat |
|---|---|---|---|---|---|---|---|---|---|
| 15h45-16h15 | aucune entrée | | | | 16h00 avalement baissier | | | annonce de 16h00 (règle 35) | — |
| 16h25 | *écarté (R1)* | *≈ 8 180* | | rebond sur le pivot 8 175-8 178 (plus bas 8 175) | 16h15 | RSI 48 | creux sur le haut du pivot | contre la baisse de la dernière heure | non pris ; le marché est monté à 8 199 en 12 minutes (les versions 15m prennent ce call : +8,5) |
| 16h37-16h40 | *non détecté* | *≈ 8 202* | | 8 199 repassé par paliers | 16h30 | RSI 54 | | | aucune minute ne passe de ≤ 8 199 à ≥ 8 202 (8 197 → 8 199 → 8 200,5 → 8 202) : pas de cassure selon la règle ; le marché est monté à 8 243,5 |
| 16h40-21h30 | aucune entrée | | | | | | aucun niveau connu la veille au-dessus de 8 199 | | la seule cible restante est la zone de plusieurs mois 8 200-8 230 |

Rejeu causal à 18h40 : **minute + R1 + R4 (présentée) : 7 trades, 2 gagnants, −10,5 net, aucune position** (pas de
trade depuis 13h39). Identique en minute + R1 et minute + R1 + R7c ; minute −5,5 ; base −46,5 ; filtrée −47,5.

## Synthèse de la journée, 8h00-19h18 (détection corrigée, règle 61)

Règlement du 30/11 8 153,5 ; ouverture 8 208,5 ; plus haut **8 243,5 à 18h04** ; plus bas **8 171,5 à 9h32** ; dernier
8 227 à 19h18 (+73,5). Écart FCE1 − cash ≈ +10 (cash 8 217,69 à la clôture). Depuis 18h04 : repli lent à 8 227 sur
volume très faible (0,1 à 0,4 fois), avalement baissier 15m de 18h45.

Version présentée (minute + R1 + R4) : **7 trades, 2 gagnants (+17, +15,5), 5 perdants, −10,5 net, aucune position** ;
dernier trade clos à 13h39. Minute +3,5 brut / −5,5 net ; base −46,5 ; filtrée −47,5. Écarts entre le tableau et le
rejeu : 5 occasions écartées par R1 (9 minutes de signal), 3 ignorées (cible à 0,5 point), 2 cassures lentes non détectées (15h48-15h55,
16h37-16h40).

## Journal des décisions minute par minute, 8h00-19h18 (version présentée minute + R1 + R4, détection corrigée)

Heure = clôture de la minute de décision. « Ensuite » = plus haut et plus bas des 30 minutes suivantes (constat).

| Heure | Ordre | CALL | PUT | Niveau | Décision | Ensuite (30 min) |
|---|---|---|---|---|---|---|
| 8h38 | ACHAT | 8 203 | | cassure de 8 199 | stop 8 197, cible 8 230 | |
| 8h57 | VENTE | 8 197 | | stop | −7 net | |
| 9h00 | ACHAT | 8 210,5 | | cassure de 8 199 | stop 8 197, cible 8 230 | |
| 9h21 | VENTE | 8 197 | | stop | −14,5 net | |
| 9h23 | ignoré | *8 199,5* | | rebond sur 8 199 | cible 8 200 à 0,5 point | 8 200 / 8 171,5 |
| 9h24 | ACHAT | | 8 196 | cassure de 8 199 vers le bas | stop 8 201, cible 8 178 | |
| 9h31 | VENTE | | 8 178 | cible | +17 net | |
| 9h41 | ACHAT | 8 182,5 | | cassure du pivot 8 175-8 178 | stop 8 173, cible 8 199 | |
| 10h09 | VENTE | 8 199 | | cible | +15,5 net | |
| 10h11 | ACHAT | 8 203,5 | | cassure de 8 199 | stop 8 197, cible 8 230 | |
| 10h20 | VENTE | 8 197 | | stop | −7,5 net | |
| 10h28 | ignoré | *8 199,5* | | rebond sur 8 199 | cible 8 200 à 0,5 point | 8 203 / 8 185 |
| 10h32 | écarté R1 | | *8 198,5* | rejet de 8 199 | contre la dernière heure | 8 200 / 8 181,5 |
| 10h39 | écarté R1 | | *8 197,5* | rejet de 8 199 | contre la dernière heure | 8 198 / 8 181,5 |
| 11h12 | ACHAT | | 8 197 | rejet de 8 199 | stop 8 202, cible 8 178 | |
| 12h01 | VENTE | | 8 202 | stop | −6 net | |
| 13h10-13h14 | écarté R1 | *8 199,5-8 201* | | rebond sur 8 199 | contre la dernière heure (3 minutes de signal) | 8 203,5 / 8 192 |
| 13h22 | ACHAT | | 8 196,5 | rejet de 8 199 | stop 8 203,5, cible 8 178 | |
| 13h39 | VENTE | | 8 203,5 | stop | −8 net | |
| 14h00 | ignoré | *8 199,5* | | rebond sur 8 199 | cible 8 200 à 0,5 point | 8 200 / 8 184 |
| 14h01-14h03 | écarté R1 | | *8 197,5-8 198,5* | rejet de 8 199 | contre la dernière heure | 8 199 / 8 184 |
| 15h46 | écarté R1 | | *8 197,5* | rejet de 8 199 | contre la dernière heure | 8 208,5 (15h55) puis 8 182 |
| 15h48-15h55 | non détecté | *≈ 8 202* | | 8 199 repassé par paliers | pas de minute de ≤ 8 199 à ≥ 8 202 ; autour de l'annonce de 16h00 | 8 208,5 puis 8 175 |
| 16h25 | écarté R1 | *8 179,5* | | rebond sur le pivot 8 175-8 178 | contre la dernière heure (baisse de l'annonce) | 8 210 / 8 179 |
| 16h37-16h40 | non détecté | *≈ 8 202* | | 8 199 repassé par paliers | pas de minute de ≤ 8 199 à ≥ 8 202 | jusqu'à 8 243,5 à 18h04 |
| 16h40-19h18 | aucun signal | | | aucun niveau connu la veille au-dessus de 8 199 | | |

## Corrections D3 et D4 (règle 64, décision de 19h50)

Le rejeu applique désormais les exclusions de la règle 35 (15h30-15h45, 17h30-17h35, 15 minutes autour des annonces de
11h00 et 16h00 ; 9h00 permise). Le put de 11h12 (12 minutes après l'annonce de 11h00) disparaît ; le rejet de 15h46 est
bloqué par la règle 35 au lieu de R1. Version présentée jusqu'à 19h18 : **6 trades, 2 gagnants, −4,5 net** (minute + R1
et minute + R1 + R7c identiques ; minute +2,5 ; base −37,5 ; filtrée −33,5). À chaque entrée, le rejeu affiche
maintenant ce qui était lisible (stop, cible, rapport, franchissements de la borne, distance au VWAP, côté d'arrivée).

## Erreurs de la journée, lues sur les graphiques de l'utilisateur (11h58, 12h35, 15h55, 18h40)

Constats après coup, sans calcul de règle nouvelle (règle 29) ; LuxAlgo non lu (règle 62).

Le range réel de la journée, visible sur les captures (lignes rouges et bleues), était **8 181,5-8 211** de 10h à 16h :
sommets 8 208,5 (10h12), 8 211 (12h30), 8 203,5 (13h38), 8 208,5 (15h55 : sommets égaux avec 10h12) ; creux 8 181,5
(11h00), 8 184 (14h21 et 14h40 : creux égaux), 8 188 (15h10). **8 199 était le milieu de ce range** : les 6 trades de
la version présentée ont été pris au milieu, avec des stops de 5 à 7 points dans le bruit.

| Erreur | Où | Ce que montrait le graphique | Ce qu'a fait le marché ensuite |
|---|---|---|---|
| 1. Trader le milieu du range (8 199) | 8h38, 10h11, 13h22 (perdants) | 8 199 entre les sommets 8 208,5-8 211 et les creux 8 181,5-8 184 | aller-retour de bord à bord |
| 2. Ignorer les bornes du jour (règle : seuls les niveaux de la veille) | 10h12, 12h30, 13h38, 15h55 (sommets) ; 11h00, 14h21-14h40 (creux) | rejets des sommets ; creux tenus | après les sommets : 8 181,5 / 8 192 / 8 184 / 8 175 ; après les creux : 8 200,5 / 8 197 |
| 3. Acheter le pic de l'ouverture du cash | 9h00 (perdant −14,5) | entrée dans la zone de stops 8 211-8 225 notée la veille | 8 171,5 à 9h32 |
| 4. Manquer le balayage des creux égaux 8 184 | 16h00-16h22 | creux égaux 8 184 (14h21, 14h40), puis l'annonce de 16h00 les balaie jusqu'à 8 175 | +68,5 jusqu'à 8 243,5 ; call de 16h25 sur le pivot écarté par R1 |
| 5. Manquer la sortie du range par le haut | 16h37-16h50 | sommets égaux 8 208,5 et 8 211 dépassés après le balayage du bas | 8 243,5 à 18h04 ; pas de cassure détectée (passage par paliers, aucun niveau de la veille au-dessus de 8 199) |

Ce que la règle ne pouvait pas faire, par construction : utiliser les sommets et creux formés pendant la séance (règle 37 :
jamais un niveau découvert pendant la séance). Les captures montrent que c'étaient les vraies bornes du 01/12.
