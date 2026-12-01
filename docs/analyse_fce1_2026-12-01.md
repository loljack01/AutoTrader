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
