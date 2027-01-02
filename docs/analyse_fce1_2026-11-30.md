# Analyse du FCE1, lundi 30/11/2026 (séance en cours, données jusqu'à 10h10)

Lecture après coup, sans argent (règle 37 ; skill `analyse-fce1`). Données 1 minute en temps réel
(TradingView), double contrôle `lecture_fce1_jour.py` : CONCORDE. Équivalent cash : écart FCE1 − CAC cash
du dernier jour connu (27/11 à 17h35 : 8 158 contre 8 156,09, soit +2 points) ; cash ≈ FCE1 − 2.
Niveaux connus la veille (`data/niveaux_cles.csv`) : 8 199 résistance (stops 8 200-8 230), 8 150-8 156
support, 8 129-8 138 pivot, 8 117-8 122 support.

## La journée jusqu'à 10h10

Règlement de vendredi 8 161,5 ; dernier cours de vendredi soir 8 180,5. Ouverture 8 201 ; plus haut 8 225 à
8h00 ; plus bas 8 175,5 à 10h07 ; dernier 8 180.

| Heure | De → à | Points | Ce qui s'est passé |
|---|---|---|---|
| 8h00 | 8 201 → 8 225 → 8 184,5 (8h04) | +24 puis −40,5 | Pic de la première minute dans la zone de stops 8 200-8 230 (513 lots), retour sous 8 199 (cause non vérifiée) |
| 8h04-8h59 | 8 184,5 - 8 199 | 14,5 | Range sous la résistance : 8 199 touché à 8h27, 8h29 (clôture 8 199), 8h52 et 8h59 |
| 9h00-9h05 | 8 186 → 8 210,5 | +24,5 | Ouverture du cash (bougie 9h00 : 17,4 fois le volume moyen) ; passage au-dessus de 8 199 |
| 9h05-9h25 | 8 210,5 → 8 187 | −23,5 | Retour sous 8 199 (faux passage) |
| 9h25-9h31 | 8 187 → 8 203 | +16 | Nouveau passage au-dessus de 8 199, plus haut 8 203 (sommet plus bas) |
| 9h31-10h07 | 8 203 → 8 175,5 | −27,5 | Trou de cotation baissier 5 minutes à 9h35 (8 190,5-8 195) ; creux égaux de 8 184,5-8 187 cassés à 9h41 |

## Figures et structure

- **8 199 testé au moins 8 fois** ; deux faux passages au-dessus (9h01-9h06 jusqu'à 8 210,5 ; 9h30-9h31
  jusqu'à 8 203), tous deux revenus dessous.
- **Sommets descendants** 8 225 → 8 210,5 → 8 203 et **creux égaux** 8 184,5 (8h04), 8 186 (9h00),
  8 187 (9h25) : triangle descendant, cassé par le bas à 9h41 (objectif après coup ≈ 8 160, hauteur 25,5 ;
  non atteint à 10h10). Les stops sous les creux égaux (≈ 8 183) ont été pris.
- Bougies 15m : étoile filante à 8h00 ; doji à 9h00 (volume 17,4 fois) ; 9h30 baissière (corps 12) ;
  clôture de 9h45 sous la moyenne exponentielle 20 (8 181,5 contre 8 184,4) ; RSI de 73 à 50 ; prix sous le
  VWAP (8 195,4) depuis 9h35.

## Tableau (version minute + R1 + R4, rejeu causal ; versions 15 minutes pour comparaison)

| Heure | Ordre | CALL | PUT | Niveau FCE1 (≈ cash) | Bougie 15m | Indicateurs | Support / résistance, figure | Lecture smart money | Résultat |
|---|---|---|---|---|---|---|---|---|---|
| 8h15 | ACHAT | | 8 192,5 *(base et filtrée)* | rejet de 8 199 (≈ 8 197) | étoile filante 8h00 | RSI 71 | pic à 8 225 | balayage des stops 8 200-8 230 | ouvert, +12,5 brut à 10h10 |
| 8h31 | **ACHAT** | | **8 196** | cassure de 8 199 vers le bas (≈ 8 194) | 8h30 étroite, volume 0,3 fois | RSI 71, VWAP 8 198,9 | 3e test de 8 199 | compression sous la résistance | |
| 9h01 *(9h00)* | **VENTE** | | **8 201** | stop | 9h00 doji, volume 17,4 fois | RSI 73 | passage au-dessus de 8 199 | l'ouverture du cash prend les stops courts des vendeurs | ❌ −5 brut, **−6 net** |
| 9h10 | *écarté (R1)* | | *8 197* | rejet de 8 199 après 8 210,5 | 9h00 doji | RSI 73 | faux passage | contre la hausse de la dernière heure | *non pris ; dans la version minute sans R1 : ouvert, +16 net à 10h10* |
| 9h12 | **ACHAT** | **8 201,5** | | rebond sur 8 199 (plus bas 8 186), ≈ 8 199,5 | 9h00 doji | RSI 73 | retour au-dessus de 8 199 | sommet plus bas que 8 225 | cible 8 230 (bord de la zone de plusieurs mois) |
| 9h41 | **VENTE** | **8 184** | | stop (17,5 points) | 9h30 baissière, corps 12 | RSI 54 | sommets descendants, creux égaux cassés | faux passage à 8 203, trou baissier de 9h35 | ❌ −17,5 brut, **−18,5 net** |
| 9h41-10h10 | aucune entrée | | | aucun niveau entre 8 199 et 8 156 | 9h45 sous l'EMA20 | RSI 51-50 | descente vers 8 175,5 | | pas de niveau connu la veille : pas de trade |

## Bilan à 10h10

| Version | Trades | Net (1 point de frais) |
|---|---|---|
| **Minute + R1 + R4 (présentée)** | 2 clos, 2 perdants | **−24,5** |
| Minute + R1, minute + R1 + R7c, 7 versions d'information | 2 clos | −24,5 |
| Minute (sans R1) | 1 clos (−6) + put de 9h10 ouvert | −6, +16 latent |
| Base 15 minutes, filtrée | put de 8h15 ouvert | +11,5 latent |

- Perdant 1 : cassure au stop court (5 points) juste avant l'ouverture du cash de 9h00.
- Perdant 2 : rebond acheté sous une structure de sommets descendants, stop large (17,5 points). R1 a
  écarté le put de 9h10 (gagnant à ce stade) et laissé passer ce call, parce que la dernière heure montait.
- Séance en cours : rien n'est conclu. Les perdants ne sont pas ajoutés au journal (question de
  l'utilisateur encore ouverte pour les versions minute) ; le rejeu de 22h20 (`--suivi`) fait foi pour le
  test 16 et enregistre les niveaux du 01/12.

## Mise à jour à 11h24

Plus bas du jour **8 158 à 11h01**, à 2 points du haut du support 8 150-8 156 sans le toucher, puis rebond à
8 177 (11h17) ; dernier 8 175 ; VWAP 8 189,2. L'objectif après coup du triangle descendant (≈ 8 160) est
atteint. Aucune nouvelle entrée dans la version présentée : aucun niveau franchi entre 10h10 et 11h24 (le
support n'a pas été touché, donc ni rebond ni cassure). Bilan inchangé : 2 perdants, −24,5. Les puts encore
ouverts des versions de comparaison (base, filtrée, minute sans R1) visaient 8 156 et ont manqué leur cible
de 2 points : +16,5 et +21 latents à 11h24.

## Mise à jour à 11h56

Range de 8 167 à 8 177,5 depuis 11h15, volume faible ; dernier 8 174,5. Le rebond depuis 8 158 s'est arrêté sur
8 177 (creux égaux du matin cassés à 9h41, devenus résistance : retest). Occasion non prise : call à 8 158 à
11h01 (zone 8 150-8 156 non touchée de 2 points ; R1 l'aurait bloqué, dernière heure en baisse ; rebond de
+19 jusqu'à 8 177). La zone verte 8 158-8 159,5 de l'indicateur de l'utilisateur part de la mèche de 11h01 :
tracée au contact, pas connue avant. Aucune nouvelle entrée ; version présentée toujours à −24,5.

## Mise à jour à 18h21

Après-midi en range de 8 171 à 8 190,5 (13h30) jusqu'à 15h30 ; baisse à partir de l'ouverture américaine
(8 159,5 à 16h15) puis, pendant le fixing, plongée dans le support : 8 156 à 17h29 (cible des puts), **plus bas
du jour 8 148,5 à 17h35** (1 615 lots à 17h34) sous le bas de la zone 8 150-8 156, et retour immédiat au-dessus
(8 160,5 à 17h35) : balayage des stops sous le support, puis rebond jusqu'à 8 178,5 (18h00) ; dernier 8 175.
Écart FCE1 − cash mesuré à 17h35 : 8 160,5 contre 8 150,11, soit environ +10 (minute très agitée, mesure
fragile).

- Version présentée (minute + R1 + R4) : le call de reprise de la zone (17h31 à 8 160, puis 17h36) est
  **bloqué par R4** (fixing 17h15-17h45) ; toujours 2 trades, −24,5. Sans R4 (minute + R1, + R1 + R7c) : call
  de 17h31 pris, +14 latent, journée à −10,5.
- Versions de comparaison : base et filtrée +48,5 (put de 8h15 à la cible 8 156 à 17h29, +35,5, puis call de
  17h45 ouvert) ; minute sans R1 +48 (put de 9h10 à la cible, +40, puis call de 17h31 ouvert).
- Aujourd'hui, R1 et R4 ont toutes deux coûté à la version présentée. Constat d'une séance, pas une conclusion.
