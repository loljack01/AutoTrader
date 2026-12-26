# Perdants et règles candidates d'achat ou non (07/12/2026)

Demande de l'utilisateur (07/12, 13h45) : « Donne l'analyse des trades perdants à notre expert graphique pour donner les
règles d'achat ou non ». Analyse de l'expert graphique sur les 28 trades de la version présentée (minute + R1 + R4),
01/12 au 07/12 à 13h40, à partir du journal des perdants, du suivi du test 16 et du rejeu (relancé avec les heures
d'annonces enregistrées : mêmes trades que le suivi). Chiffres cités vérifiés dans les documents déjà enregistrés.

**Statut** : règles candidates en mots, **non calculées** (règle 29). Aucune règle de stratégie n'est modifiée. Leur mesure
serait un nouveau test, à décider un dimanche (janvier pour C2 et C4, déjà gardées).

## Perdants et règles candidates d'achat ou non (expert, 07/12)

*Lecture après coup : jamais un signal, jamais un ordre. Aucune stratégie en argent réel (règle 70). Aucune zone LuxAlgo
(règle 62). Rien n'est calculé (règle 29) : l'effet des règles candidates n'est pas compté et aucun backtest n'est fait.*
Les codes reprennent ceux de `docs/verification_perdants_gagnants_2026-12-06.md` (P1-P12, G1-G12). Ajouts : P13 (07/12
8h15), P14 (07/12 12h39), G13 (07/12 9h06) et G14 (07/12 11h06).

### 1. Les 14 perdants de la version présentée (minute + R1 + R4)

| Code | Date, heure, sens | Lisible avant l'entrée | Cause principale | Cause secondaire |
|---|---|---|---|---|
| P1 | 01/12 8h38, call 8 203 | cassure de 8 199 ; stop 6 ; borne à 1 point de la VWAP ; avant 9h, peu d'échanges | fausse cassure, stop dans le bruit d'avant l'ouverture du cash | borne collée à la VWAP |
| P2 | 01/12 9h00, call 8 210,5 | 2e cassure 3 minutes après le stop de P1 ; 5e franchissement ; entrée 11,5 points au-dessus de la borne, dans la zone de stops 8 210,5-8 225 ; minute d'ouverture du cash | achat dans la zone de stops, au pic de l'ouverture | entrée loin de la borne |
| P3 | 01/12 10h11, call 8 203,5 | 9e franchissement de 8 199 ; borne à 1,7 point de la VWAP ; sommet 8 218,5 de 9h01 non repris | borne « aimant » (le prix y revient sans cesse) | stop court (6,5) |
| P4 | 01/12 13h22, put 8 196,5 | 22e franchissement ; borne à 1,5 point de la VWAP ; structure 3h montante ; volume faible | borne aimant | vente contre des creux et des sommets montants |
| P5 | 02/12 15h01, call 8 345 | rebond dans la zone de stops 8 343-8 350 ; entrée 52 points au-dessus de la VWAP, près du plus haut du jour ; 30 minutes avant l'ouverture de Wall Street | stop au ras du creux d'un repli en journée de tendance | achat très éloigné de la VWAP, dans une zone de stops |
| P6 | 03/12 10h20, put 8 383 | « cassure » d'une résistance où le prix n'était entré que par le bas ; creux montants 8 352,5 → 8 370 → 8 382,5 ; rapport cible/stop 0,96 | vente contre la structure : un rejet présenté comme une cassure, ce qui contourne R1 | cible plus proche que le stop |
| P7 | 03/12 11h16, put 8 386 | clôture 1 point sous le bord ; stop de 5 points, placé dans la zone ; remontée en V de 21 points en 13 minutes | stop dans la zone, clôture à peine sortie | vente contre une remontée rapide |
| P8 | 04/12 9h23, put 8 360 | 2e vente sur la même zone, 14 minutes après le gain de G10 ; −36 points en 9 minutes ; entrée 3,5 points au-dessus d'un support touché à 9h09 ; zone de stops 8 360-8 364 ; rapport 0,28 | entrée en bout de mouvement, avec pour cible un support qui vient de tenir | nouvelle entrée juste après un gain |
| P9 | 04/12 12h53, call 8 400 | entrée 4 minutes après G11 ; zone de stops 8 400-8 402 ; hausse à 0,5-0,7 fois le volume moyen ; 23 points au-dessus de la VWAP | achat dans la liquidité au-dessus du plafond | nouvelle entrée juste après un gain, volume faible |
| P10 | 04/12 15h01, call 8 402 | 2e cassure après le dépassement refusé de 14h43 (8 412) ; grande bougie 15m rouge de 14h45 déjà close ; stop 17, rapport 1,03 | 2e tentative dans le sens d'un échec | stop large ; ouverture US à 15h30 (Nasdaq −1,3 %, extrait Reuters), connue seulement après l'entrée |
| P11 | 04/12 16h17, call 8 387,5 | 5e franchissement ; borne à 0,5 point de la VWAP ; sommets plats 8 394,5-8 396 ; sommets descendants depuis 8 412 ; rapport 0,85 | borne aimant au milieu du range | achat contre des sommets descendants |
| P12 | 04/12 18h11, call 8 371 | 6e franchissement ; structure 3h avec creux et sommets descendants ; support perdu au fixing (8 351 à 17h33) ; environ 12 lots par minute | achat sous un support perdu, contre la structure | heure peu échangée, borne usée |
| P13 | 07/12 8h15, put 8 342 | zone de stops 8 340-8 342 déjà balayée à 8h00 ; cible 8 336 sur un support qui a tenu deux fois ; rapport 0,44 ; volume faible ; stop à 0,5 point du règlement | vente en bas de mouvement vers un support défendu | zone déjà balayée, avant 9h, stop collé au règlement |
| P14 | 07/12 12h39, call 8 396,5 | clôture 0,5 point au-dessus du bord, au plus haut du jour ; 3e contact de la résistance ; 21,6 points au-dessus de la VWAP ; volume à 0,4-0,5 fois la moyenne ; cible 5,5 pour un stop de 12 | achat en fin d'extension, cible plus proche que le stop | clôture à peine au-delà du bord, volume faible |

Actualités : seule la cause de P10 a une heure qui concorde (emplois US de 14h30, vérifiés le 04/12). Pour les autres
mouvements, cause non vérifiée.

### 2. Familles de causes et gagnants qui partagent les mêmes traits

- **F1. Bout de mouvement, cible plus proche que le stop, vers un niveau qui vient de tenir** (P8, P13, P14 ; même forme
  pour P6, P11, P12). Des gagnants ont aussi un rapport inférieur à 1 : G5, G7, G9, G10, G11, G12, G13. La différence se lit
  sur le graphique : G9, G10 et G13 entrent **au début** du mouvement, ou après une figure de creux (le double creux de G13) ;
  P8 et P13 entrent **après** que le mouvement a consommé la distance.
- **F2. Entrée dans une zone de stops de la veille, ou dans la liquidité au-delà d'un extrême** (P2, P5, P8, P9, P10, P13).
  Gagnants qui partagent ce trait : G10 et G12, deux ventes dans la zone 8 360-8 364. À l'inverse, G1 et G6 vendent
  **après** un balayage, dans le sens du retour.
- **F3. Borne aimant ou range autour de la VWAP** (P1, P3, P4, P11, P12). Gagnants qui partagent ce trait : G1 (8 199
  franchie 8 fois), G8, G11 (borne à 1,3 point de la VWAP) et G12 (6 franchissements).
- **F4. Contre la structure, ou 2e tentative après un échec** (P4, P6, P7, P10, P11, P12 ; réentrée après un gain pour P8
  et P9). Gagnants qui partagent ce trait : G6 et G8, des puts contre des creux montants sur le plafond du 03/12, et G10,
  une réentrée 2 minutes après G9.
- **Trait commun sans règle** : clôture à peine au-delà du bord, ou heure peu échangée (P1, P7, P13, P14). G8 gagne
  pourtant avec une clôture 0,5 point sous le bord. R5 a déjà été écartée (−107,25 enregistré) et f1minute est arrêtée
  (règle 71).

### 3. Règles candidates (en mots, non calculées)

**NE PAS ACHETER**

1. **Cible déjà défendue.** Pas d'entrée si le rapport cible/stop est inférieur à 1 **et** si la cible est un bord touché
   (à 1 point près) depuis la veille à 17h35, dont le prix est reparti d'au moins 8 points.
   - *Raison* : viser un niveau où l'autre camp vient de répondre, avec un gain plus petit que le risque.
   - *Gagnants à risque* : G7 (cible 8 387, déjà touchée plusieurs fois), G12 (support touché au fixing) ; G5, G9 et G11
     sont à vérifier.
   - *Recoupe* : rapport1 (arrêtée, −35 enregistré le 04/12, perdait les 4 gagnants du jour). La condition « cible
     défendue » est l'élément nouveau.
2. **Retournement à l'extrême, loin de la VWAP.** Pas de rebond ni de rejet quand l'entrée est à 2 points ou moins du plus
   haut du jour (call) ou du plus bas du jour (put) **et** à plus de 15 points de la VWAP dans le même sens.
   - *Raison* : on achète la fin d'une extension, là où les stops attirent le prix puis le relâchent (P5, P9, P14).
   - *Gagnants à risque* : les reprises en journée de tendance. Les cassures sont exclues de cette règle, ce qui épargne G4
     (+71) ; les versions R7, qui bloquaient les cassures près de l'extrême, l'avaient perdu. G14 est proche du cas.
   - *Recoupe* : aucune version d'information des règles 63 à 72 ne mesure la distance à la VWAP.
3. **Borne aimant.** Pas d'entrée sur une borne franchie 5 fois ou plus dans la séance **et** située à 2 points ou moins
   de la VWAP.
   - *Raison* : une borne collée au prix moyen n'est plus un niveau, c'est le centre du range.
   - *Gagnants à risque* : G11 (4 franchissements, VWAP à 1,3) est au bord du seuil ; G1 et G12 ont une borne plus éloignée
     de la VWAP.
   - *Recoupe* : aimant (+74,5 contre +70, perdait G8, G11 et G12), milieu et C6 (constat du 04/12, perdait G12) ; classement
     sans verdict.
4. **Pas de 2e tentative dans le sens d'un échec.** Pas de nouvelle entrée de même sens sur la même zone pendant 60 minutes
   après (a) un gain sur cette zone, ou (b) un dépassement de la zone refusé par une bougie 15m close de retour dans la zone
   avec un corps d'au moins 10 points. L'entrée dans le sens du refus reste permise.
   - *Raison* : P8 et P10 rejouent un mouvement déjà épuisé ou déjà refusé.
   - *Gagnants à risque* : G6 si la règle est mal écrite (2e vente sur la même zone, mais dans le sens du refus de 8 399) ;
     G10 si la condition « même zone » est retirée.
   - *Recoupe* : (a) correspond à **C2/N1, gardée pour janvier** (règle 69) ; (b) est proche de C9 (constat).

Déjà suivi, sans nouveau test : **balayee** (règle 72), pas d'entrée dans une zone de stops déjà traversée ; elle vise P13
et sans doute P10, mais G12 vend aussi dans une zone balayée. zonestops : +114 contre +70 au 06/12, perdait G10 et G12.
Classements sans verdict.

**ACHAT (conditions pour entrer)**

5. **Call seulement sans creux 15m cassé en clôture.** Un call n'est pris que si aucun creux 15m confirmé (deux bougies de
   chaque côté) n'a été cassé par une **clôture** 15m dans les 3 dernières heures sans être repris. Une mèche seule ne
   compte pas.
   - *Raison* : P10, P11 et P12 achètent contre des sommets et des creux plus bas.
   - *Gagnants à risque* : G2 et peut-être G5, des rebonds après une baisse. La précision « mèche seule » épargne G13. La
     version symétrique pour les puts toucherait G6 et G8.
   - *Recoupe* : **C4/N2, gardée pour janvier** ; C3, sa version symétrique, perdait G9 (constat du 04/12).
6. **Entrer après le balayage, jamais dedans.** Rebond ou rejet admis en priorité quand le prix a dépassé de 3 points au
   plus un extrême de la séance ou une zone de stops de la veille, puis a clôturé une minute de retour de l'autre côté du
   bord. Stop 2 points derrière l'extrême balayé.
   - *Raison* : c'est le motif de G1, G6 et G13, l'inverse de P2, P9, P10 et P13.
   - *Risque* : R1 bloque souvent ces retours (07/12, 9h01-9h03), et une exception à R1 serait un test à part entière. Cette
     règle ne doit pas exclure les gagnants sans balayage (G2, G3, G4).
   - *Recoupe* : rebondmeche (+30,5 sur le seul 04/12) ; r1premier est arrêtée.

### 4. Régime de marché

Le 02/12, la zone suivante était à 72 points de l'entrée (G4). Sur la carte du 05/12, les bords voisins autour du
règlement sont à 6, 7, 10,5 et 14 points les uns des autres, souvent moins que le stop habituel d'environ 12,5. On peut
reconnaître ce régime **avant la séance** : si l'écart entre le bord de la zone qui contient le règlement et le bord de la
zone suivante, de chaque côté, est plus petit que le stop habituel, la séance est serrée et la méthode y produira
mécaniquement des cibles plus petites que le stop. La baisse de la cible moyenne (de 21 à 8 points) vient de la carte, pas
d'une dégradation de la lecture.

### 5. Conclusion

On peut affirmer : les perdants se regroupent en quatre familles lisibles avant l'entrée ; dans le range du 03 au 07/12,
la carte impose des cibles plus petites que le stop ; plusieurs paires perdant/gagnant partagent presque tous leurs traits
(P7 et G8, P8 et G10, P12 et G12).

On ne peut pas affirmer qu'une de ces règles améliore le résultat (28 trades, un seul trade porte le total, t = 0,71 à 24
trades), ni que le range va durer. La version présentée approche de son contrôle à 30 trades : c'est ce contrôle qui jugera,
pas cette lecture. Toute mesure des règles 1 à 6 est un nouveau test, à décider un dimanche.

**Constat** : les perdants viennent surtout de l'endroit de l'entrée (bout de mouvement, zone de stops, borne aimant) dans
un range où la carte rend la cible plus petite que le stop, mais les gagnants partagent assez de ces traits pour qu'aucune
règle ne puisse être retenue sans test en avant.
