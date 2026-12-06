# Analyse graphique : capture CAC 40 cash (PX1) contre /analyse-fce1, vendredi 04/12/2026

Rédigé le 04/12/2026 à 13h40 (heure de Paris), sur la capture TradingView de 13h30 (PX1, 1 minute) et sur
`docs/analyse_fce1_2026-12-04.md` (mise à jour de 13h32).

**Lecture après coup (règle 37) : ni un signal ni un ordre.** Seul le swing est joué en argent réel. Aucune règle,
variante ni filtre nouveau n'a été calculé (règle 29). Ce qui ressemble à une idée est noté « constat ». Le test de
décembre est le **test 16** (confirmation formelle dimanche 6/12).

- **Données** : `data/cache/FCE1_1m.csv` (331 minutes, 8h00-13h32, heures converties de l'UTC en heure de Paris), lues
  avec Python pour chaque point ci-dessous. Aucun appel TradingView ni IBKR.
- **Lecture de la capture** : les prix du cash sont lus sur l'axe de droite (18,8 pixels par point) et les heures sur
  l'axe du bas (une bougie = 2,4 pixels). Précision : environ ±1 point et ±2 minutes, sauf les étiquettes exactes
  (dernier 8 385,79, Haut 8 393,50, Bas 8 349,75, lignes 8 404,66, 8 381,44, 8 365,59, 8 365,51, 8 349,75).
- **Règle 62 (LuxAlgo)** : non utilisés : les rectangles verts pointillés, le grand rectangle rose clair (8 381-8 394,
  à partir de 12h10), la bande rose foncé vers 8 393,5-8 394,5, le petit rectangle rose vers 8 388,5 (13h21-13h30), le
  cadre bleu sous 8 381, la courte ligne bleue vers 8 358 (avant 9h07) et l'étiquette « Macro Delta Volume NaN% ». Je ne
  peux pas savoir avec certitude lesquels viennent de LuxAlgo. Aucune conclusion ne repose sur eux. J'utilise seulement
  les lignes horizontales avec étiquette de prix, les étiquettes Haut, Bas, dernier et clôture de la veille, et la
  forme des bougies.
- **Origine des lignes** : je ne sais pas si les lignes verte 8 404,66, rouge 8 381,44 et verte 8 365,51 sont tracées
  à la main ou par un indicateur. La rouge et la bleue (8 349,75) s'arrêtent vers 12h40. Je les lis seulement comme des
  niveaux de prix.

## Actualités qui font bouger les indices (règle 68)

| Heure de Paris | Source | Information | Statut |
|---|---|---|---|
| jeudi 03/12 et nuit | Bloomberg, Stocktwits (repris de l'analyse /fce1) | Alerte NSA sur le chiffrement (ordinateurs quantiques), bitcoin −14 % jeudi ; future Nasdaq-100 −2,2 % à 8h38 ; article du WSJ sur les revenus d'OpenAI | voir `analyse_fce1_2026-12-04.md` |
| 10h23 (heure de l'article) | Idéal Investisseur | « Le CAC 40 reste suspendu à l'équilibre en milieu de matinée, malgré le choc sur la cryptographie » ; Nikkei −2,7 % ; valeurs défensives recherchées, technologie en recul ; attente des emplois US | titre et extrait (chiffres du texte incohérents entre eux, heure exacte de la cotation inconnue) |
| 14h30 / 16h00 | calendrier | Emplois US de novembre (prévision 90 k, précédent 165 k), chômage 4,1 % ; Michigan à 16h00 | à venir |

Aucune information trouvée entre 12h00 et 13h30 : la hausse de 12h00-12h54 et le repli qui suit n'ont **pas de cause
vérifiée**. Une seule recherche WebSearch « extended » faite, aucun appel get-news. Contexte seulement, jamais un
signal ni un filtre.

Source : [Idéal Investisseur, 04/12/2026](https://www.ideal-investisseur.fr/bourse-cryptos/le-cac-40-reste-suspendu-a-lequilibre-en-milieu-de-matinee-malgre-le-choc-sur-la-cryptographie-34163.html)

## a) Ce que montre la capture, vérifié contre les données du FCE1

### La journée du cash, lue sur la capture

| Heure | Cash (capture) | FCE1 (données) | Écart FCE1 − cash | Ce qui se passe |
|---|---|---|---|---|
| 03/12, 17h05-17h29 | 8 379 → 8 370 → 8 377 | 8 386 → 8 378 → 8 384,5 | +7 à +8 | fin de séance de la veille (bord gauche de la capture) |
| 03/12, clôture (fixing) | **8 365,59** | 8 376 (17h34, 1 010 lots) | +10,4 | le fixing de clôture imprime 11 points sous les derniers cours |
| 9h00 | ouverture vers 8 375-8 376,5 | 9h00 : 8 378-8 392,5, clôture 8 381,5 | +5,5 (clôture de la barre) | ouverture du cash ; pas de pointe au-dessus de 8 377 |
| 9h00-9h08 | 8 376 → **8 349,75** (Bas) | 8 392,5 → 8 357,5 (9h08), 8 356,5 (9h09) | +6,75 à +7,75 | chute de l'ouverture, −26 points sur le cash |
| 9h18 | rebond vers 8 367-8 369 | 8 376,5 | +7,5 à +9,5 | premier rebond |
| 9h25-9h26 | 2e creux vers 8 350 | 8 358 | +8 | retour sur le plus bas |
| 9h52-9h53 | 3e creux vers 8 351 | 8 358,5 | +7,5 | **triple creux 8 349,75 / 8 350 / 8 351** |
| 10h00-10h20 | 8 358 → reprise de la clôture de la veille (8 365,5) | 8 365 (10h02) → 8 376 | +7 à +8 | remontée, la ligne 8 365,5 repasse sous le prix |
| 10h30-12h00 | range 8 367-8 375 | range 8 374,5-8 384,5 | +7,5 à +9,5 | range au-dessus de la clôture de la veille |
| 12h05 | passage de la ligne rouge 8 381,44 | 8 387-8 389 | +7 | sortie du range par le haut |
| 12h30 | **retour exact sur la ligne rouge** (vers 8 381,5) | plus bas 8 389 | +7,5 | la ligne rouge tient comme support |
| 12h54 | **Haut 8 393,50** | **8 402** | +8,5 | sommet du jour |
| 13h05-13h15 | creux vers 8 384,5-8 385 | 8 392,5 (13h08) | +7,5 à +8 | repli de 9 points |
| 13h19-13h21 | sommet plus bas vers 8 388,5 | 8 398 (13h19) | +9,5 | rebond plus faible que le sommet de 12h54 |
| 13h30 | **8 385,79** (+20,20, +0,24 %) | barre 13h30 : 8 394-8 395,5 ; 13h31 : 8 392 ; 13h32 : 8 391,5 | +6,2 à +9,7 selon la minute | retour vers le creux de 13h08 |

### Vérification de l'écart FCE1 − cash

- **Pendant la séance continue, l'écart reste entre +7 et +9,5, autour de +8**, de la veille à 17h05 jusqu'à 13h30.
  Je retiens **cash ≈ FCE1 − 8 (±1,5)** pour aujourd'hui.
- **Écart 1 : le −10,5 du matin.** Il vient du **fixing de clôture du 03/12** : le cash cotait vers 8 377 à 17h29,
  puis le fixing a imprimé 8 365,59 pendant que le FCE1 descendait à 8 376 (1 010 lots à 17h34). L'écart de +10,4
  n'existe qu'au fixing. Les équivalents cash du tableau des niveaux du matin (−10,5) sont donc trop bas d'environ
  2,5 points.
- **Écart 2 : le −6 de la mise à jour de 13h32.** Il compare le cash de 13h30 (8 385,79) au FCE1 de 13h32 (8 391,5).
  Pour la même minute (13h30), le FCE1 était à 8 395,5, soit +9,7. Le −6 est un décalage d'heure, pas un écart réel.
  Avec −6, les équivalents cash du rejeu de 13h32 sont trop hauts d'environ 2 points (exemple : put de 9h23 à 8 360
  FCE1, ≈ 8 352-8 353 cash et non 8 354).
- **Écart 3 : la hausse de +20,20 (+0,24 %).** Elle est calculée depuis le fixing (8 365,59), qui est 11 points sous
  les derniers cours de la veille. Par rapport au cash de 17h29 la veille (≈ 8 377), le cash ne gagne qu'environ
  +9 points à 13h30.
- Les heures de la capture concordent avec les données (Bas vers 9h07-9h08 contre 9h08-9h09 au FCE1 ; Haut à 12h54 des
  deux côtés). Aucun écart d'horaire visible.

## b) Comparaison point par point avec /analyse-fce1

### Les niveaux

| Niveau sur la capture (cash) | ≈ FCE1 (+8) | Niveau /fce1 correspondant | Lecture de l'expert |
|---|---|---|---|
| **Ligne verte 8 404,66** | ≈ 8 412-8 414 | aucun niveau du jour ; dans la zone de plusieurs mois 8 400-8 420, sous 8 419,5-8 441 | **La capture voit un niveau que /fce1 n'a pas** entre la zone de stops (8 400-8 402) et la cible 8 419,5. C'est le prochain repère cash si le Haut cède. |
| **Haut 8 393,50** (12h54) | **8 402** (mesuré, +8,5) | haut de la zone de stops 8 400-8 402 du plafond | **Concordance exacte.** Le sommet du cash correspond au balayage de la zone de stops vu par /fce1. Piège : le chiffre 8 393,5 existe aussi en FCE1 (sommet du 13/11, dans le triple sommet 8 387-8 393,5). Ce sont deux niveaux différents, à ne pas confondre. |
| **Ligne rouge 8 381,44** | ≈ 8 389 (mesuré à 12h30) | bas du plafond 8 387-8 399 (≈ 8 379-8 391 cash) | **Concordance** : la ligne rouge est 2 points au-dessus du bas du plafond. **Ce que la capture montre et que /fce1 ne dit pas** : à 12h30, le cash est revenu exactement sur la ligne rouge (FCE1 8 389) et a rebondi. L'ancien bas du plafond a servi de support pendant la montée de midi. Cette ligne n'a pas été retouchée depuis : creux de 13h08 vers 8 384,5 cash / 8 392,5 FCE1. |
| **Clôture de la veille 8 365,59** et **ligne verte 8 365,51** | ≈ 8 373-8 374 | entre le support 8 364,5-8 370,5 et le pivot 8 376-8 384 | **Différence de lecture.** Pour /fce1, 8 373-8 374 est un creux entre deux zones. Sur le cash, c'est un niveau qui a servi : le prix l'a cassé à 9h02-9h05, l'a repris vers 10h10-10h20, puis tout le range de 10h30-12h00 est resté au-dessus. Les deux lectures se rejoignent à 1-2 points près : le bas du range du FCE1 (8 374,5-8 376) est aussi le bas du pivot. Les deux lignes (8 365,59 et 8 365,51) sont presque identiques : un seul niveau. |
| **Bas 8 349,75** (ligne bleue) | 8 356,5-8 357,5 (mesuré) | haut du support 8 352,5-8 356,5 | **Concordance exacte.** Le plus bas du cash correspond au plus bas du FCE1 (8 356,5 à 9h09), sur le haut du support. Sur le cash, le plancher tombe sur le chiffre rond 8 350. |

### Les figures et le sens

| Point | Capture (cash) | /fce1 | Verdict |
|---|---|---|---|
| Avant 9h00 | rien (le cash ouvre à 9h00) | 8h00-8h59 : creux 8 360,5, sommet 8 391,5, boucle dans le pivot | **Seul /fce1 voit le début de séance.** |
| Double sommet 8 391,5 / 8 392,5 et balayage à 9h00 | **absent** : le cash ouvre vers 8 375-8 376,5 et baisse aussitôt. Un 8 392,5 FCE1 vaudrait ≈ 8 384,5 cash, jamais coté | figure centrale du matin | **Divergence.** La pointe de 9h00 n'existe que sur le future, pendant le fixing d'ouverture du cash (984 lots). Le cash, lui, n'a fait qu'ouvrir puis chuter. Le sens de la séquence est le même : baisse franche de 9h00 à 9h08. |
| Triple creux de 9h09-9h53 | 8 349,75 / ≈ 8 350 / ≈ 8 351, au plus 1,3 point d'écart, sur le chiffre rond 8 350 | 8 356,5 / 8 358 / 8 358,5 (2 points d'écart) | **Concordance**, et la figure est **plus nette sur le cash** (creux presque égaux, chiffre rond). |
| Range de 10h30 à 12h00 | 8 367-8 375, au-dessus de la clôture de la veille | 8 374,5-8 384,5 dans le pivot | **Concordance.** Ce sont les mêmes 10 points. |
| Hausse de 12h00 à 12h54 | sortie du range, passage de la ligne rouge, retour exact sur elle à 12h30, puis montée sans pause jusqu'au Haut | cassure du pivot, traversée du plafond, sommet dans la zone de stops, volume faible (0,5-0,7 fois) | **Concordance sur le sens.** /fce1 ajoute le volume faible, que la capture ne montre pas (pas de volume affiché). La capture ajoute le retour de 12h30 sur la ligne rouge. |
| Après 12h54 | sommet unique en pointe, creux vers 8 384,5 (13h08), **sommet plus bas** vers 8 388,5 (13h21), retour vers 8 385,8 | avalement baissier 15m à 13h00, retour dans le plafond | **Concordance sur le sens** (repli). La capture montre en plus une suite de sommets plus bas. Au FCE1, à 13h32 (8 391,5), le creux de 13h08 (8 392,5) est déjà cassé ; sur la capture de 13h30, le cash est encore au-dessus de son creux de 13h08. |
| Trous de cotation 15m (10h00, 12h00, 12h30), VWAP, bougies 15m | non visibles (1 minute seulement, pas de VWAP) | présents | **Seul /fce1** les donne. |

En résumé, les deux lectures décrivent la même journée : chute de l'ouverture, plancher sur le haut du support,
range, hausse de midi jusqu'à la zone de stops du plafond, puis repli. Les vraies différences sont au nombre de
trois :

1. la pointe de 9h00 et le double sommet n'existent que sur le future ;
2. la capture montre deux repères absents de /fce1 : le retour sur la ligne rouge à 12h30 et la ligne verte
   8 404,66 (≈ 8 412-8 414 FCE1) ;
3. les conversions en cash de /fce1 (−10,5 le matin, −6 à 13h32) s'écartent de la réalité d'aujourd'hui (−8 ±1,5).

## c) Les deux perdants du rejeu : la capture les aurait-elle évités ?

Lecture graphique seulement, après coup. Pas de calcul de variante (règle 29).

### Put de 9h23 à 8 360 FCE1 (≈ 8 352-8 353 cash), stop 8 372,5, sortie à 10h07 : −13,5

- **Ce que la capture montrait à 9h23** (sans regarder la suite) : un seul creux, 8 349,75 à 9h07-9h08, puis un
  rebond vers 8 367-8 369 et un retour à 2-3 points de ce creux. Le put vendait **à 2-3 points du plus bas du jour**,
  posé sur le chiffre rond 8 350. Le stop (≈ 8 364,5 cash) tombait presque sur la ligne de clôture de la veille
  (8 365,5). Il a été touché à 10h07, quand le cash est revenu sur cette ligne.
- **Verdict : la capture rendait le problème plus visible, mais elle n'apportait pas d'information nouvelle.** Le
  rejeu avait déjà noté le défaut : cible à 3,5 points, stop à 12,5, prix déjà à 3,5 points du support touché à 9h09.
  À 9h23, le double creux n'existait pas encore (2e creux à 9h25-9h26). La capture ne prouvait donc pas que le
  plancher tiendrait. Elle montrait seulement un prix collé au plus bas, avec peu de place pour baisser.
- Constat (pas une règle) : sur le cash, la cible du put et le plus bas du jour étaient à peu près au même endroit.

### Call de 12h53 à 8 400 FCE1 (≈ 8 392 cash), stop 8 391,5 (≈ 8 383,5 cash), sortie à 13h32 : −9,5

- **Ce que la capture montrait à 12h53** : la montée depuis la ligne rouge (12h30) jusqu'à environ 8 392, sans pause,
  sur un **nouveau plus haut du jour**, 11 points au-dessus de la ligne rouge et 12,5 points sous la ligne verte
  8 404,66. Sur le cash, il n'y avait **aucun rebond visible** à 12h52. Le « rebond sur le plafond » du rejeu (FCE1
  8 398 à 12h50, puis clôture 8 400 à 12h52) correspond au cash ≈ 8 390-8 392, où la capture n'a ni ligne ni support.
  Pour un lecteur du cash, c'était un achat au milieu d'un espace vide, au sommet d'un mouvement.
- **Verdict : la capture n'aurait pas donné ce signal d'achat.** Sa raison (rebond sur un support) n'y est pas
  lisible. Elle ne l'interdisait pas non plus : aucune ligne ne s'opposait au-dessus avant 8 404,66. C'est la même
  conclusion que le journal des perdants (« achat dans la zone de stops au-dessus d'une résistance »), vue
  autrement.
- Constat (pas une règle) : le stop du rejeu (≈ 8 383,5 cash) était entre l'entrée et la ligne rouge 8 381,44. À
  13h30, le cash n'est pas revenu sur la ligne rouge (creux vers 8 384,5). Je ne calcule pas ce qu'aurait donné un
  autre stop : ce serait une variante (règle 29).

## d) À surveiller pour la suite de la séance (après coup, pas un signal)

Prix au moment de la capture : FCE1 8 391,5 (13h32) ; cash 8 385,79 (13h30). Conversion du jour : **cash ≈ FCE1 − 8
(±1,5)**.

| Niveau | FCE1 | Cash | Pourquoi |
|---|---|---|---|
| Plusieurs mois | 8 419,5-8 441 | ≈ 8 411,5-8 433 | zone de 6 mois (`niveaux_cles.csv`, 03/12) |
| Ligne verte de la capture | ≈ 8 412-8 414 | 8 404,66 | repère cash au-dessus du Haut |
| Sommet du jour / zone de stops | 8 400-8 402 | 8 392-8 393,5 (Haut) | balayé une fois à 12h54, puis rejet |
| Sommet plus bas de 13h19 | 8 398 | ≈ 8 388,5 | premier plafond du repli |
| Creux de 13h08 | 8 392,5 (déjà cassé à 13h32) | ≈ 8 384,5 | encore au-dessus sur la capture |
| Bas du plafond = ligne rouge | 8 387-8 389 | 8 379-8 381,44 | ancienne résistance, support à 12h30 |
| Pivot / range de 10h30-12h00 | 8 376-8 384 | 8 368-8 376 | 10 points de range, déjà utilisés deux fois |
| Clôture de la veille | ≈ 8 373-8 374 | 8 365,5 | bas du range cash, cassé puis repris le matin |
| Support | 8 364,5-8 370,5 (stops 8 360-8 364) | 8 356,5-8 362,5 (stops 8 352-8 356) | cédé au 3e passage le matin |
| Plus bas du jour, support | 8 352,5-8 356,5 (stops 8 350-8 352) | 8 344,5-8 349,75 (Bas) | triple creux du matin ; 8 343-8 349 FCE1 juste dessous (plusieurs mois) |

- **Emplois US à 14h30 : aucun trade entre 14h15 et 14h45.** Michigan à 16h00. Pas d'entrée entre 17h15 et 17h45
  (règle 49).
- Ce que montrent les deux lectures avant 14h30 : un prix revenu entre la ligne rouge (8 381,44 cash / ≈ 8 389 FCE1)
  et le Haut (8 393,5 / 8 402), après une hausse à faible volume et une suite de sommets plus bas depuis 12h54. Au
  FCE1, le creux de 13h08 est déjà cassé.
- **Pour lire la suite** :
  - au-dessus de 8 402 FCE1 / 8 393,5 cash, le prochain repère est la ligne verte 8 404,66 cash (≈ 8 412-8 414
    FCE1), puis 8 419,5 FCE1 ;
  - sous la ligne rouge (8 381,44 cash / 8 387-8 389 FCE1), le prix revient dans le range de 10h30-12h00 (pivot) ;
  - sous la clôture de la veille (8 365,5 cash / ≈ 8 373 FCE1), le support du matin redevient la référence.
- Le chiffre des emplois peut faire franchir plusieurs de ces niveaux en une minute. Les niveaux servent à
  **lire après coup** ce qui s'est passé, pas à anticiper.

## Synthèse

| Point | Capture (cash PX1, 13h30) | /fce1 (13h32) | Verdict de l'expert |
|---|---|---|---|
| Écart FCE1 − cash | non affiché ; mesuré +7 à +9,5 sur toute la séance | −10,5 le matin, −6 à 13h32 | **Retenir −8 (±1,5) aujourd'hui.** Le −10,5 vient du fixing de la veille, le −6 d'un décalage de 2 minutes. |
| Début de séance 8h00-9h00 | absent | creux 8 360,5, sommet 8 391,5 | seul /fce1 le voit |
| Pointe de 9h00 et double sommet | absents (ouverture vers 8 376) | balayage 8 392,5 | **divergence** : figure propre au future |
| Chute 9h00-9h08 | 8 376 → 8 349,75 | 8 392,5 → 8 356,5 | concordance (même sens, même plancher) |
| Plancher | triple creux 8 349,75-8 351 sur 8 350 | triple creux 8 356,5-8 358,5 au-dessus de 8 352,5-8 356,5 | concordance ; plus net sur le cash |
| Clôture de la veille 8 365,59 / ligne 8 365,51 | support du range de 10h30-12h00 | ≈ 8 373-8 374, entre support et pivot | lectures proches (1-2 points) ; la capture le rend plus visible |
| Range 10h30-12h00 | 8 367-8 375 | pivot 8 374,5-8 384,5 | concordance |
| Ligne rouge 8 381,44 | support retouché à 12h30 | bas du plafond 8 387 (≈ 8 389 mesuré) | concordance ; **le retour de 12h30 n'apparaît que sur la capture** |
| Haut 8 393,50 | sommet en pointe à 12h54 | 8 402, zone de stops 8 400-8 402 balayée | **concordance exacte** (+8,5) |
| Ligne verte 8 404,66 | repère au-dessus du Haut | aucun niveau entre 8 402 et 8 419,5 | **seule la capture le voit** (≈ 8 412-8 414 FCE1) |
| Après 12h54 | sommets plus bas, cash au-dessus du creux de 13h08 | avalement baissier 15m, creux de 13h08 déjà cassé à 13h32 | concordance sur le sens ; /fce1 a 2 minutes de plus |
| Volume, VWAP, trous de cotation | absents | présents (hausse à volume faible) | seul /fce1 les donne |
| Put 9h23 (−13,5) | vendu à 2-3 points du plus bas du jour | « cible plus proche que le stop » | la capture rend le défaut plus visible, sans information nouvelle |
| Call 12h53 (−9,5) | achat au sommet, sans support visible | « achat dans la zone de stops » | la capture n'aurait pas donné ce signal ; elle ne l'interdisait pas |
| Zones colorées et « Macro Delta Volume » | visibles | non utilisés | ignorés (règle 62, origine incertaine) |

---

# Séance complète (8h00-18h46)

Rédigé le 04/12/2026 vers 19h (heure de Paris). **Lecture après coup (règles 37 et 66) : ni un signal ni un ordre.**
Seul le swing est joué en argent réel. Aucune règle, variante ni filtre nouveau n'a été calculé (règle 29) : tout ce
qui suit est un **constat**. Le test de décembre est le **test 16** (confirmation formelle dimanche 6/12). Zones
LuxAlgo : ni lues ni commentées (règle 62).

- **Données** : `data/cache/FCE1_1m.csv`, 643 minutes de 8h00 à **18h46** (heure de Paris, convertie de l'UTC), plus
  `FCE1_15m.csv` et `FCE1_1D.csv` pour les jours précédents. **L'analyse s'arrête à 18h46** : la séance continue
  jusqu'à 22h00, mais 17h35-22h00 est peu échangé (15 lots par minute en moyenne de 17h56 à 18h46). Aucun appel
  TradingView ni IBKR.
- **Double contrôle** (`scripts/lecture_fce1_jour.py`) : **CONCORDE** (plus haut 8 412 à 14h43, plus bas 8 351 à
  17h33, VWAP 8 378,9, 44 bougies 15m). **Rejeu causal** (`scripts/rejeu_fce1.py 2026-12-04 --annonces 14:30,16:00`,
  sans `--suivi`) : minute + R1 + R4, **9 trades, −30,5 brut, −39,5 net**, identique à la mise à jour de 18h46.
- **Équivalent cash** : **cash ≈ FCE1 − 8,5** (FCE1 8 356 à 17h34, clôture du CAC 8 347,4). Il concorde avec le Haut
  du cash lu à 13h30 (8 393,50 pour 8 402 FCE1) et avec le plus haut du cash publié (8 402,94 pour 8 412 FCE1). Avant
  9h00 le cash n'est pas coté : l'équivalent est alors théorique.
- Volumes : en lots par minute (1m) ou en multiple de la moyenne des bougies 15m (calcul du script à 18h46 ; la
  bougie de 9h00 sort à 13,7 fois ici contre 11,7 fois à 9h10, parce que la moyenne porte sur plus de bougies).

## Actualités qui font bouger les indices (règle 68)

| Heure de Paris | Source | Information | Statut |
|---|---|---|---|
| nuit et matin | Bloomberg, Stocktwits, WSJ (repris de `analyse_fce1_2026-12-04.md`) | alerte NSA sur le chiffrement, bitcoin au plus bas de deux ans, future Nasdaq −2,2 % à 8h38, revenus d'OpenAI | voir l'analyse /fce1 |
| 14h30 | BLS (repris de l'analyse /fce1) | emplois US **−6 000** (prévision 80-90 k), révisions −78 000, chômage 4,0 % | vérifiée ; **l'heure concorde** avec la bougie 14h30 (276 lots) |
| 15h30 | Reuters (repris) | ouverture de Wall Street : Nasdaq −1,3 %, S&P 500 −0,7 % | extrait ; concorde avec 15h30 (166 lots) puis la baisse 15h45-15h50 |
| séance | Idéal Investisseur | le CAC 40 « touche un plus haut de trois mois » à **8 402,94** puis cède du terrain à la clôture | extrait ; le chiffre concorde avec le FCE1 8 412 de 14h43 (−9) ; l'article dit « en matinée », ce qui **ne concorde pas** avec les barres (le matin, le cash n'a pas dépassé ≈ 8 384) |
| 18h05 (heure de l'article) | Boursorama (Reuters) | « L'Europe finit sans direction, nouvelle vague de ventes à New York » ; CAC −0,22 % à 8 347,40, +2,35 % sur la semaine | titre et extrait |
| séance | Option Finance / Zonebourse, BFM Bourse | « Le CAC 40 stoppe sa série, l'IA questionne encore » ; emplois US jugés décevants | titres et extraits |

**Baisse de 16h45-17h33** : les dépêches parlent d'une « nouvelle vague de ventes à New York » sans heure précise ;
aucune information datée entre 16h45 et 17h33 n'a été trouvée. **Cause non vérifiée** (la baisse s'est faite pendant
la dernière heure du cash puis le fixing). **Chute de 14h58** (309 puis 192 lots) : aucune information à cette heure,
**cause non vérifiée**. Une seule recherche WebSearch « extended » faite pour cette section, aucun appel get-news.
Contexte seulement, jamais un signal ni un filtre.

Sources : [Boursorama, 04/12/2026 18h05](https://www.boursorama.com/bourse/actualites/l-europe-finit-sans-direction-nouvelle-vague-de-ventes-a-new-york-8b9a985bb74c1b2b03ba8cf7ceb4b03f),
[Idéal Investisseur](https://www.ideal-investisseur.fr/bourse-cryptos/le-cac-40-touche-un-plus-haut-de-trois-mois-mais-cede-du-terrain-a-la-cloture-34176.html),
[Option Finance](https://www.optionfinance.fr/info-financiere-en-continu/d/2026-12-04-le-cac-40-stoppe-sa-serie-lia-questionne-encore.html),
[Zonebourse](https://www.zonebourse.com/actualite-bourse/le-cac-40-stoppe-sa-serie-l-ia-questionne-encore-ce7851d2dc8afe25),
[BFM Bourse](https://www.tradingsat.com/cac-40-FR0003500008/actualites/cac-40-vendredi-sans-relief-pour-le-cac-40-qui-s-adjuge-neanmoins-235-sur-l-ensemble-de-la-semaine-1175021.html).

## 1. Le contexte des jours précédents

- **Journalier** : forte remontée depuis le creux du 20/11 (7 866,5) ; le 02/12 gagne 143 points (8 226,5 → 8 369,5,
  plus haut 8 389) ; le 03/12 reste entre 8 352,5 et 8 399. Au-dessus se trouve la **zone de plusieurs mois
  8 400-8 420** : sommet de janvier 8 400,5, **8 408,5 le 12/11 (10h30)**, **8 407,5 le 16/11 (15h30)**, juste avant
  la chute de 135 points du 17/11.
- **Bougie journalière du 04/12, provisoire à 18h46** : plus haut 8 412 au-dessus de celui du 03/12 (8 399), plus bas
  8 351 sous celui du 03/12 (8 352,5), dernier 8 359,5 sous l'ouverture (8 369) et sous la clôture du 03/12 (8 374).
  C'est une **barre englobante baissière** (elle couvre toute la bougie de la veille et finit en bas), à confirmer à
  22h00. Lecture seulement.

## 2. Le récit de la séance en phases

Prix en FCE1, cash ≈ FCE1 − 8,5 entre parenthèses.

| # | Heure | FCE1 (≈ cash) | Volume | Structure | Ce qui s'est passé |
|---|---|---|---|---|---|
| 1 | 8h00-8h58 | 8 360,5 → 8 391,5 → 8 369,5 (cash non coté) | 33 lots/min | range | **Balayage** sous le support 8 364,5-8 370,5 à 8h00 (8 360,5, dans sa zone de stops, 311 lots) puis reprise ; montée jusqu'au plafond (8 391,5 à 8h08), rejet ; boucle de 15 points dans le pivot 8 376-8 384 |
| 2 | 8h59-9h09 | 8 392,5 → 8 356,5 (≈ 8 384 → 8 348) | 278 lots/min ; bougie 15m 9h00 : 13,7x | tendance baissière | Pointe à 8 392,5 à 9h00 (984 lots, ouverture du cash) : 1 point au-dessus du sommet de 8h08 = **balayage**, puis **double sommet** ; cassure du creux 8 369,5 (8h59) à 9h05 = **changement de structure** baissier ; support 8 364,5-8 370,5 cédé à 9h06 ; arrêt pile sur le haut du support 8 352,5-8 356,5 |
| 3 | 9h10-9h53 | 8 356,5 - 8 376,5 (≈ 8 348 - 8 368) | 70 lots/min, en baisse | range bas | Rebond jusqu'au bas du pivot (8 376,5 à 9h18), puis **triple creux** 8 356,5 (9h09) / 8 358 (9h25) / 8 358,5 (9h53) ; le volume sèche à chaque creux (984 → 81 → 57 lots) |
| 4 | 9h54-10h30 | 8 358,5 → 8 384,5 (≈ 8 350 → 8 376) | 42 lots/min | retournement haussier | Reprise du support à 10h00 (clôture 8 371,5, au-dessus du sommet 8 370,5 de 9h45), puis du sommet 8 376,5 à 10h13 : **changement de structure** haussier ; trou de cotation 15m haussier 8 370,5-8 372,5 |
| 5 | 10h31-12h00 | 8 374,5 - 8 385 (≈ 8 366 - 8 376,5) | 40 lots/min | range, compression | Range dans le pivot ; **sommets plats 8 384-8 385** (10h30, 11h00, 11h30, 11h45, 12h00) et **creux montants** 8 374,5 (11h02) → 8 376 → 8 380 → 8 379 : un **triangle ascendant** (plafond horizontal, creux qui montent) |
| 6 | 12h01-12h54 | 8 384,5 → 8 402 (≈ 8 376 → 8 393,5) | 29 lots/min ; 15m à 0,5-0,7x | tendance haussière à faible volume | Sortie du triangle à 12h01 (clôture 8 388) ; retour à 8 389 à 12h30 (la « ligne rouge » cash 8 381,44 de la capture) ; sommet 8 402 à 12h54, haut exact de la zone de stops 8 400-8 402 = **balayage** |
| 7 | 12h55-14h27 | 8 401,5 → 8 386,5 → 8 399,5 (≈ 8 393 → 8 378 → 8 391) | 22 lots/min, le plus faible du jour | range haut | Avalement baissier 15m à 13h00 ; creux 8 386,5 (13h37) et 8 387 (13h58) **pile sur le bas du plafond** : l'ancienne résistance sert de support (**changement de rôle**) ; remontée lente avant l'annonce |
| 8 | 14h28-14h44 | 8 399 → 8 412 (≈ 8 390,5 → 8 403,5) | 62 lots/min ; 15m 14h30 : 1,7x | impulsion haussière | 8 402-8 403 dès 14h28-14h29 (2e visite de la zone de stops), puis emplois US : 8 410 à 14h30 (276 lots), creux 8 397,5 à 14h31, **plus haut du jour 8 412 à 14h43 et 14h44** (double pointe), 3,5 points au-dessus du sommet du 12/11 (8 408,5) |
| 9 | 14h45-14h59 | 8 411 → 8 394 (≈ 8 402,5 → 8 385,5) | 63 lots/min ; 309 + 192 lots à 14h58-14h59 ; 15m 14h45 : 1,8x, corps 14,5 | **faux dépassement** | Retour sous les sommets de novembre à 14h49 ; à 14h58-14h59, cassure du creux 8 397,5 de 14h31 (le dernier creux avant le sommet) = **premier creux plus bas** : changement de structure baissier sur le 1m |
| 10 | 15h00-15h29 | 8 397 → 8 407,5 → 8 392,5 (≈ 8 388,5 → 8 399 → 8 384) | 35 lots/min | retour de test | Nouvel essai à 8 407,5 à 15h07 (**sommet plus bas**, égal au sommet du 16/11) ; étoile filante 15m à 15h00, avalement baissier 15m à 15h15 ; le prix retombe sous 8 400 à 15h22 |
| 11 | 15h30-15h50 | 8 397,5 → 8 379 (≈ 8 389 → 8 370,5) | 80 lots/min ; 318 lots à 15h41 | tendance baissière | Ouverture de Wall Street ; le plafond 8 387-8 399 est perdu à 15h47 ; creux 8 379 à 15h50, sous le creux de 13h37 (8 386,5) : la structure 15m devient baissière |
| 12 | 15h51-16h44 | 8 376 - 8 396 (≈ 8 367,5 - 8 387,5) | 55 lots/min ; 313 lots à 16h07 | range sous le plafond | Annonce Michigan (16h00) ; **sommets plats 8 396 (16h02), 8 395 (16h07, mèche haute), 8 394,5 (16h12), 8 395 (16h19)** sous le haut du plafond ; creux 8 382,5, 8 380,5 puis 8 376 (16h29, bas du pivot) : creux descendants |
| 13 | 16h45-17h14 | 8 388,5 → 8 366 (≈ 8 380 → 8 357,5) | 45 lots/min ; 15m 16h45 : corps 15 | cassure | Grande bougie 15m rouge de 16h45 ; pivot perdu à 16h58 ; pause de 15 minutes sur 8 366-8 373,5 (haut du support et clôture cash de la veille ≈ 8 374) ; trous de cotation baissiers 16h45 et 17h00 |
| 14 | 17h15-17h35 | 8 369 → 8 351 → 8 358,5 (≈ 8 360,5 → 8 342,5 → 8 350) | 196 lots/min ; 15m 17h15 : 2,9x, 17h30 : 4,1x ; 844 et 798 lots à 17h34-17h35 | cassure au fixing | Support 8 364,5-8 370,5 perdu à 17h16, support 8 352,5-8 356,5 percé à 17h32 ; **plus bas du jour 8 351 à 17h33, dans la zone de stops 8 350-8 352** (balayage), retour au-dessus de 8 356,5 au fixing (17h35) ; clôture du cash 8 347,4 |
| 15 | 17h36-17h55 | 8 358,5 → 8 372,5 (≈ 8 350 → 8 364) | 34 lots/min (0,5x) | rebond technique | **Rebond du soir** : +14 points à faible volume, arrêt à 8 372,5, 2 points au-dessus du support perdu, au niveau de la clôture cash de la veille (≈ 8 365,6 cash) : **test par en dessous** d'un support cassé |
| 16 | 17h56-18h46 | 8 372,5 → 8 354,5 → 8 359,5 (≈ 8 364 → 8 346 → 8 351) | 15 lots/min (0,2x) | dérive baissière, peu échangée | Sommets plus bas 8 371,5 (18h11), 8 367 (18h23) ; support repassé dessous à 18h16 ; creux 8 354,5 à 18h40 sur le haut du support 8 352,5-8 356,5, qui tient ; trous de cotation baissiers 18h15 et 18h30. **Fin de l'analyse à 18h46 (8 359,5).** |

En une phrase : **range et faux départs le matin, hausse lente à faible volume jusqu'à la zone de plusieurs mois,
faux dépassement après les emplois US, puis une suite de sommets descendants jusqu'à la cassure du fixing.**

## 3. Les niveaux qui ont vraiment compté

### Contre la carte d'avant-séance (`niveaux_cles.csv`, fixée le 03/12 à 22h26)

« Passages » = visites séparées d'au moins 10 minutes ; « franchissements » = clôtures 1m qui passent d'un côté à
l'autre de la zone.

| Zone FCE1 (≈ cash) | Rôle prévu | Passages | Franchissements | Ce qu'elle a fait | Verdict |
|---|---|---|---|---|---|
| 8 400-8 420 (≈ 8 391,5-8 411,5), plusieurs mois | résistance principale | 2 (12h51-13h01, 14h28-15h25) | aucune clôture au-dessus de 8 420 | sommet 8 402 puis 8 412 et 8 407,5 : tout s'est arrêté **dans le bas de la zone** | **respectée** |
| 8 400-8 402 (≈ 8 391,5-8 393,5), zone de stops | stops des vendeurs | 3 (12h51, 14h28, 14h58) | 6 | balayée à 12h54 (8 402 pile), traversée à 14h28-14h30, reperdue à 14h58 et 15h22 | **juste** : deux balayages, une vraie sortie qui a échoué |
| 8 387-8 399 (≈ 8 378,5-8 390,5), plafond | résistance forte | 7 | 2 | rejette 8h08 et 9h00 ; cassé à 12h52 ; **sert de support** de 13h00 à 14h28 (8 386,5 et 8 387) ; perdu à 15h47 ; plafonne de nouveau 16h02-16h19 | **le niveau du jour** : résistance, puis support, puis résistance |
| 8 376-8 384 (≈ 8 367,5-8 375,5), pivot | milieu de range | 5 | 6 | range 8h10-8h58 et 10h24-12h00 ; bas tenu à 16h29 (8 376) ; cassé à 16h58 | **aimant** : le prix y revient sans cesse, aucun mouvement n'en part loin sans un autre niveau |
| 8 364,5-8 370,5 (≈ 8 356-8 362), support fort | plancher | 4 | 7 | percé 8h00 (repris), cédé 9h06, repris 10h00, perdu 17h16, testé par en dessous 17h55-18h11, reperdu 18h16 | **usé** : plus il est traversé, moins il compte |
| 8 360-8 364 (≈ 8 351,5-8 355,5), zone de stops | stops des acheteurs | 4 | 7 | balayée à 8h00 (8 360,5) ; occupée 9h06-9h57 | juste, mais c'est un lieu d'échange, pas un déclencheur |
| 8 352,5-8 356,5 (≈ 8 344-8 348), support | support | 3 (9h09, 17h23-17h35, 18h38-18h40) | 2 (17h32 dessous, 17h35 dessus) | arrêt pile à 8 356,5 à 9h09 ; seule cassure au fixing, reprise en 3 minutes ; tient à 18h40 (8 354,5) | **respecté** (seul le fixing l'a percé) |
| 8 350-8 352 (≈ 8 341,5-8 343,5), zone de stops | stops des acheteurs | 1 (17h32-17h34) | 0 | plus bas du jour 8 351 dedans | **balayage exact** au fixing |
| 8 343-8 349, plusieurs mois | support | 0 | 0 | non atteint | sans objet |

**Bilan de la carte** : les quatre zones et trois des quatre zones de stops ont joué, souvent au point près (8 402,
8 356,5, 8 351). La carte décrivait bien la journée. Elle n'a pas trompé ; ce sont les entrées placées entre ses
zones qui ont perdu (voir § 5).

### Les niveaux qui manquaient

| Niveau FCE1 (≈ cash) | D'où il vient | Ce qu'il a fait | Connu avant la séance ? |
|---|---|---|---|
| **8 407,5-8 408,5** (≈ 8 399-8 400) | sommets du 12/11 (8 408,5) et du 16/11 (8 407,5), dans la zone 8 400-8 420 | 8 412 à 14h43 = balayage de 3,5 points au-dessus ; 8 407,5 à 15h07 = sommet plus bas **exactement égal** au 16/11 | **oui** (cache 15m et `niveaux_cles.csv` du 24/11) mais noyé dans la zone de 20 points ; la cible du rejeu (8 419,5) passait par-dessus |
| **ligne cash 8 404,66** (≈ 8 412-8 414) | capture PX1 de 13h30 | plus haut du cash 8 402,94, 1,7 point dessous | oui (relevée à 13h40 dans ce rapport) |
| **8 394-8 397,5** (≈ 8 385,5-8 389) | né pendant la séance : creux 8 397,5 (14h31) et 8 394 (14h59) | support cassé à 14h58, puis **sommets plats** 8 394,5-8 396 de 16h02-16h19 : ancien support devenu résistance | non (formé à 14h31-14h59) |
| **≈ 8 373-8 374** (cash 8 365,6, clôture de la veille) | clôture du cash du 03/12 | 9h02-9h05 cassé, repris 10h10-10h20 ; pause de la cassure 16h59-17h03 (8 371-8 373,5) ; arrêt du rebond du soir à 8 372,5 | oui (dans ce rapport à 13h40) ; absent de la carte FCE1 (entre support et pivot) |
| **8 384-8 385** | plafond du triangle de 10h30-12h00 | cassé à 12h01, départ de la hausse de midi | non (formé pendant la séance) |

## 4. Les figures

- **Double sommet du matin** 8 391,5 (8h08) / 8 392,5 (9h00), creux intermédiaire 8 369,5-8 372,5 (8h58-8h59). Le
  second sommet dépasse le premier de 1 point avec 984 lots (ouverture du cash) : **balayage** des ordres placés
  au-dessus de 8h08, sans atteindre la zone de stops 8 400-8 402. Ligne de creux cassée à 9h05 (clôture 8 365).
  Mesure classique (hauteur 23 points) : ≈ 8 346,5 ; le prix s'est arrêté à 8 356,5, sur le support de la carte.
  Rappel du rapport de 13h40 : sur le cash, cette figure n'existe pas (ouverture vers 8 376 puis chute).
- **Triple creux** 8 356,5 (9h09) / 8 358 (9h25) / 8 358,5 (9h53), sur le haut du support 8 352,5-8 356,5 (cash
  8 349,75 / 8 350 / 8 351, sur le chiffre rond 8 350). Le volume sèche à chaque creux (984 lots à 9h00 contre 81 à
  9h25 et 57 à 9h53) : les vendeurs s'épuisent. Confirmé à 10h00 (reprise de 8 370,5) et 10h13 (reprise de 8 376,5).
- **Triangle ascendant** 10h30-12h00 : sommets plats 8 384-8 385, creux montants 8 374,5 → 8 380. Sortie vers le haut
  à 12h01, sans volume (60 lots).
- **Faux dépassement après les emplois US** : 8 412 à 14h43-14h44 (double pointe), au-dessus des sommets de novembre,
  puis retour dessous à 14h49 ; cassure du dernier creux (8 397,5) à 14h58 avec le plus gros volume de l'après-midi
  avant Wall Street (309 et 192 lots) ; nouvel essai **plus bas** à 8 407,5 (15h07). Deux sommets descendants dans la
  zone de plusieurs mois : la sortie par le haut a échoué.
- **Sommets plats 8 394,5-8 396 avant le fixing** (16h02, 16h07, 16h12, 16h19) : quatre essais sous le haut du
  plafond et sur l'ancien support 8 394-8 397,5 ; mèche haute de 16h07 (8 395, clôture 8 387, 313 lots). En dessous,
  les creux descendent (8 382,5, 8 380,5, 8 376) : un **triangle descendant** (creux qui baissent sous des sommets
  plats), cassé vers le bas à 16h45-16h58.
- **Cassure au fixing** (règle 66, lecture seulement ; R4 bloquait déjà les entrées de 17h15 à 17h45) : bougies 15m de
  17h15 (2,9x) et 17h30 (4,1x), 844 et 798 lots à 17h34-17h35 ; support 8 364,5-8 370,5 perdu à 17h16, plus bas
  8 351 à 17h33 dans la zone de stops 8 350-8 352, puis retour au-dessus de 8 356,5 à 17h35. La cassure du support fort
  est **vraie** (il n'est pas repris durablement) ; la percée sous 8 352,5 est un **balayage** (reprise en 3 minutes).
- **Rebond du soir** 17h36-17h55 : +14 points à 0,5x, arrêt à 8 372,5 (2 points au-dessus du support perdu et sur la
  clôture cash de la veille). Puis sommets plus bas (8 371,5 à 18h11, 8 367 à 18h23) et retour à 8 354,5 (18h40). Un
  rebond technique sous une borne perdue, dans un marché presque vide (moins de 20 lots par minute après 18h).

## 5. Lecture graphique des 9 trades du rejeu (minute + R1 + R4, fait foi)

Convention du rejeu : le prix d'entrée est la clôture de la minute précédant l'heure indiquée. « Avant » = seulement
ce qui était visible à cette clôture.

| Heure | Sens | Entrée (≈ cash) | Stop / cible | Résultat net | Ce qu'un graphiste voyait AVANT l'entrée | Ce qu'on n'a su qu'APRÈS |
|---|---|---|---|---|---|---|
| 9h03 → 9h05 | put | 8 374,5 (≈ 8 366) | 8 394,5 / 8 370,5 (rapport 0,20) | **+3** | Balayage de 8h08 par 1 point à 9h00 (984 lots) et retour immédiat sous le pivot (clôture 8 374,5) : double sommet en formation, impulsion baissière à gros volume. Mais stop 20 points pour une cible de 4, et le creux 8 369,5 de 8h59 juste dessous | Cassure de la ligne de creux à 9h05 ; le trade gagne en 2 minutes grâce à la vitesse de la chute, pas à son rapport |
| 9h07 → 9h09 | put | 8 361,5 (≈ 8 353) | 8 372,5 / 8 356,5 (0,45) | **+4** | Double sommet confirmé (ligne de creux cassée à 9h05), support 8 364,5-8 370,5 cassé à 9h06 pour la 1re fois de la journée en clôture, bougie 15m en cours à volume exceptionnel ; cible = le support suivant de la carte | Arrêt **pile** sur 8 356,5 à 9h09 (fin de la chute) |
| 9h23 → 10h07 | put | 8 360 (≈ 8 351,5) | 8 372,5 / 8 356,5 (0,28) | **−13,5** | Rebond de 9h18 arrêté au bas du pivot (8 376,5) = sommet plus bas, structure encore baissière. **Mais** : prix à 3,5 points d'un support déjà touché à 9h09, deuxième vente sur la même cassure après −36 points en 9 minutes, volume tombé de 984 à 60 lots : la baisse s'essoufflait au contact du plancher | Triple creux (9h25, 9h53), volume qui sèche, reprise du support à 10h00 et stop à 10h07 |
| 12h02 → 12h49 | call | 8 388 (≈ 8 379,5) | 8 374 / 8 399 (0,79) | **+10** | **Triangle ascendant** de 1h30 (sommets 8 384-8 385, creux montants), sortie par le haut à 12h01, triple creux du matin derrière ; cible = haut du plafond, 11 points plus haut. Défauts visibles : sortie sans volume (60 lots), entrée déjà dans le bas du plafond | Le bas du plafond tient comme support (8 387 à 12h04, 8 389 à 12h30) ; cible atteinte à 12h49 |
| 12h53 → 13h32 | call | 8 400 (≈ 8 391,5) | 8 391,5 / 8 419,5 (2,29) | **−9,5** | Hausse de 53 minutes à 0,5-0,7x, sans repli (plus bas récent 8 393,5) ; entrée au bord de la zone de stops 8 400-8 402 et au bas de la zone de plusieurs mois ; sommets de novembre 8 407,5-8 408,5 sur le chemin de la cible ; cash au plus haut du jour, sans support proche | Balayage à 8 402 à 12h54, avalement baissier 15m à 13h00, stop à 13h32 |
| 15h01 → 15h47 | call | 8 402 (≈ 8 393,5) | 8 385 / 8 419,5 (1,03) | **−18** | **Faux dépassement déjà visible** : 8 412 (14h43-14h44) rejeté par la grande bougie 15m rouge de 14h45 (fermée à 15h00), creux 8 397,5 cassé à 14h58 avec le plus gros volume de l'après-midi : premier creux plus bas. L'entrée rachète le retour sur 8 402, au même endroit que le perdant de 12h53, 30 minutes avant Wall Street (Nasdaq déjà annoncé en baisse le matin) | Sommet plus bas 8 407,5 à 15h07, avalement 15m à 15h15, baisse à l'ouverture de Wall Street, stop à 15h47 |
| 16h17 → 16h59 | call | 8 387,5 (≈ 8 379) | 8 374 / 8 399 (0,85) | **−14,5** | Suite de sommets descendants depuis 14h43 (8 412, 8 407,5, 8 396) ; plafond perdu à 15h47 et creux 8 379 sous celui de 13h37 ; **trois sommets plats** 8 394,5-8 396 (16h02, 16h07 avec mèche à 313 lots, 16h12) déjà en place **entre l'entrée et la cible** ; entrée au milieu du range 8 379-8 396, à 0,5 point du VWAP ; pivot franchi 5 fois avant | 4e sommet plat à 16h19 (8 395), creux 8 376 à 16h29, grande bougie rouge 16h45, stop à 16h59 |
| 18h11 → 18h15 | call | 8 371 (≈ 8 362,5) | 8 365,5 / 8 376 (0,91) | **−6,5** | Support perdu au fixing ; rebond du soir à 0,5x arrêté à 8 372,5 (test **par en dessous**) ; bougie 15m de 18h00 rouge ; sommet 8 371,5 sous celui de 17h55 ; marché presque vide (13 à 37 lots par minute) ; support franchi 6 fois avant | Sommets descendants confirmés, support reperdu à 18h16 |
| 18h17 → 18h38 | put | 8 363 (≈ 8 354,5) | 8 373,5 / 8 356,5 (0,62) | **+5,5** | Support reperdu à 18h16, sommets plus bas (8 372,5 → 8 371,5), sens de la cassure du fixing et de la dernière heure ; cible = le support qui avait tenu à 9h09 et au fixing | Cible atteinte à 18h38 sur des minutes à **7 lots** : un gain obtenu dans un marché très mince |

**Ce que montrent les 9 trades** (constats, une seule séance) :

- Les **4 gagnants** (+22,5 au total, +5,6 en moyenne) vont d'une zone de la carte à la **zone voisine** (4 à 11
  points), dans le sens d'un mouvement qui vient de se confirmer : double sommet cassé (9h03, 9h07), triangle cassé
  (12h02), support reperdu après un test par en dessous (18h17).
- Les **5 perdants** (−62 au total, −12,4 en moyenne) ont tous un défaut **visible avant l'entrée** : vente collée
  au plancher (9h23), achat au sommet d'une hausse sans volume (12h53), rachat d'un faux dépassement déjà raté
  (15h01), achat au milieu d'un range sous trois sommets plats (16h17), achat d'un test par en dessous d'un support
  perdu (18h11).
- **Quatre des cinq perdants sont des calls pris après 12h53** ; à partir de 14h43, chaque sommet du FCE1 est plus bas
  que le précédent (8 412, 8 407,5, 8 396, 8 395, 8 388,5, 8 373,5, 8 372,5). Les calls de 15h01, 16h17 et 18h11
  achetaient contre cette suite.
- Deux perdants entrent juste après un gain dans le même sens et plus loin (9h23 après 9h07 ; 12h53 après 12h49).
- Pour mémoire (résultats déjà produits par le rejeu, rien de recalculé) : R1 a écarté le call de 17h36 et R4 le put
  de 17h43 ; R4 n'a écarté aucun trade gagnant ce jour.

## 6. Les grandes leçons de la séance (constats, pas des règles)

Aucune de ces lignes n'est une règle, un filtre ou une variante (règle 29). Le test de décembre est le **test 16**,
confirmé dimanche 6/12. Plusieurs constats rejoignent des versions d'information déjà suivies sans verdict
(règle 55) ; elles ne sont ni recalculées ni retenues ici.

1. **La carte d'avant-séance était bonne.** Les quatre zones et trois zones de stops ont joué, souvent au point près
   (8 402, 8 356,5, 8 351). Les pertes ne viennent pas de niveaux faux mais d'entrées placées **entre** les niveaux
   ou **au bout** d'un mouvement.
2. **Le niveau qui manquait était au-dessus** : les sommets de novembre 8 407,5-8 408,5, inclus dans la zone de
   plusieurs mois mais pas écrits comme niveau du jour. Le plus haut de la séance s'y est formé deux fois (8 412
   balayage, 8 407,5 sommet plus bas), et les deux calls à 8 400-8 402 visaient 8 419,5 en passant par-dessus.
3. **Une zone change de rôle** : le plafond 8 387-8 399 a été résistance (matin), support (13h00-14h28), puis de
   nouveau résistance (16h02-16h19). Le niveau 8 394-8 397,5, né à 14h31-14h59, a fait de même.
4. **Une borne traversée souvent devient un aimant.** Le prix revient sans cesse au pivot (6 franchissements) et au
   support 8 364,5-8 370,5 (7 franchissements). Sur les trois trades pris sur une borne déjà franchie 5 fois ou plus,
   deux perdent (16h17, 18h11) et un gagne sur des minutes de 7 lots (18h17) : trop peu pour conclure.
5. **Le volume a départagé les mouvements.** Les deux mouvements qui ont tenu étaient à fort volume (chute de 9h00 :
   13,7x ; fixing : 2,9x et 4,1x). Les hausses à faible volume (12h00-12h54 à 0,5-0,7x, rebond du soir à 0,5x) ont
   été suivies d'un retournement depuis leur sommet.
6. **Six balayages, un seul vrai départ.** 8 360,5 (8h00), 8 392,5 (9h00), 8 402 (12h54), 8 412 (14h43), 8 407,5
   (15h07, sommet plus bas), 8 351 (17h33) : chaque fois, le prix dépasse l'extrême ou la zone de stops puis revient
   dans les minutes qui suivent. La seule cassure qui a tenu est celle du support fort au fixing (17h16).
7. **La structure de l'après-midi était lisible dès 14h58-15h07** (creux plus bas, puis sommet plus bas dans la zone
   de plusieurs mois). Le rejeu, qui lit des zones et non la suite des sommets et des creux, a acheté trois fois
   contre elle.
8. **Après 17h35, le marché est mince** (15 lots par minute) : un gain (18h17) et une perte (18h11) s'y sont joués
   sur quelques lots, des prix qu'un ordre réel n'aurait pas forcément obtenus.

## 7. Tableau de synthèse

| Phase | Niveau FCE1 (≈ cash) | Ce qui s'est passé | Lisible avant ? | Leçon (constat) |
|---|---|---|---|---|
| 8h00 | 8 360,5 (zone de stops 8 360-8 364) | balayage sous le support, reprise | oui (zone de stops écrite la veille) | une zone de stops attire le prix puis le relâche |
| 8h08-9h00 | 8 391,5 / 8 392,5 (≈ 8 383 / 8 384) | double sommet, balayage de 1 point | oui à 9h00-9h02 (retour sous le pivot) | figure propre au future ; le cash ne la montre pas |
| 9h00-9h09 | 8 392,5 → 8 356,5 (≈ 8 348) | chute à 13,7x, arrêt pile sur le support | la cassure oui, l'arrêt exact oui (support de la carte) | la carte donne la cible ; le volume donne la force |
| 9h09-9h53 | 8 356,5 / 8 358 / 8 358,5 (≈ 8 348-8 350) | triple creux, volume qui sèche | en partie (au 2e creux, 9h25) | vendre collé au plancher après −36 points (put 9h23) |
| 10h30-12h00 | 8 384-8 385 / creux 8 374,5 → 8 380 | triangle ascendant | oui | sortie de compression vers la zone voisine : gagnant (12h02) |
| 12h01-12h54 | 8 402 (≈ 8 393,5) | hausse à 0,5-0,7x, balayage de la zone de stops | oui (volume, zone de stops, pas de repli) | acheter au sommet d'une hausse sans volume (12h53) |
| 13h00-14h28 | 8 386,5-8 387 (bas du plafond) | ancienne résistance devenue support | oui | changement de rôle d'une zone |
| 14h30-14h59 | 8 412 (≈ 8 403,5) ; sommets nov. 8 407,5-8 408,5 | faux dépassement après les emplois US, creux plus bas à 14h58 | le niveau oui (cache) mais absent de la carte du jour | le niveau qui manquait était au-dessus |
| 15h00-15h50 | 8 407,5 (≈ 8 399) puis 8 379 | sommet plus bas, perte du plafond à l'ouverture de Wall Street | oui (avant 15h01 : rejet et creux plus bas) | racheter un faux dépassement raté (15h01) |
| 15h51-16h44 | 8 394,5-8 396 (≈ 8 386-8 387,5) | quatre sommets plats sur l'ancien support, creux descendants | oui à 16h17 (trois sommets déjà en place) | cible derrière des sommets plats, entrée au milieu du range (16h17) |
| 16h45-17h35 | 8 364,5-8 370,5 perdu ; 8 351 (≈ 8 342,5) | grande bougie rouge, cassure au fixing, balayage de 8 350-8 352 | la suite de sommets plus bas oui ; l'ampleur non | règle 66 : lecture seulement ; la cassure du support fort est la seule vraie de la journée |
| 17h36-17h55 | 8 372,5 (≈ 8 364) | rebond à 0,5x arrêté sous / sur le support perdu | oui | un support perdu se teste par en dessous |
| 17h56-18h46 | 8 371,5 → 8 354,5 (≈ 8 346) | dérive baissière, 15 lots/min, support 8 352,5-8 356,5 tient | oui (sommets plus bas) | marché mince : call 18h11 perdu, put 18h17 gagné sur 7 lots |
| Journalier | 8 412 / 8 351 contre 8 399 / 8 352,5 la veille | barre englobante baissière provisoire | non (bougie finie à 22h) | à relire à la clôture de 22h ; lecture seulement |

*Fin de la lecture à 18h46. Le rejeu du soir (22h20, avec `--suivi`) enregistrera la séance ; ce rapport n'écrit
dans aucun autre fichier.*

---

# Audit complet de la séance du 04/12 (causes, conséquences, résolutions)

Rédigé le samedi 05/12/2026 (heure de Paris), à la demande de l'utilisateur : « refaire un audit complet sur la journée
d'hier avec causes, conséquences et résolution, en ne perdant pas les trades gagnants ».

**Lecture après coup (règles 37 et 66) : ni un signal ni un ordre.** Seul le swing est joué en argent réel. Aucune règle
figée n'est modifiée. Zones LuxAlgo : ni lues ni commentées (règle 62).

**Règle 29 (limite de recherche).** C'est la lecture d'**une seule séance, dans l'échantillon** (« in-sample » : les idées
sont jugées sur la journée même d'où elles viennent, ce qui les flatte toujours). J'ai relu les 9 trades existants et
les barres du 04/12. Je n'ai programmé ni rejoué aucune règle nouvelle, et je n'ai rien calculé sur les 24 trades du
suivi ni sur d'autres jours. Chaque résolution est un **candidat pour le dimanche 6/12**. Le test de décembre est le
**test 16** (confirmation formelle le 6/12). Vérifier un candidat sur l'historique demanderait que l'utilisateur **lève
la limite** pour ce candidat.

- **Données** : `data/cache/FCE1_1m.csv`, 825 minutes de 8h00 à **21h59** (heures converties de l'UTC). **Double
  contrôle** (`scripts/lecture_fce1_jour.py` sur `fce1_1m_0412full.json`) : **CONCORDE** (plus haut 8 412 à 14h43,
  **plus bas 8 334,5 à 21h25**, VWAP 8 377,3, 56 bougies 15m).
- **Rejeu causal** (`scripts/rejeu_fce1.py 2026-12-04 --annonces 14:30,16:00`, puis `--detail`, **sans `--suivi`**) : version
  présentée minute + R1 + R4, **9 trades, −30,5 brut, −39,5 net**, identique au rejeu du soir. Les résultats des versions
  d'information cités plus bas sont ceux que ce rejeu imprime déjà (rien n'est recalculé).
- **Limite de cette vérification** : le rejeu n'imprime pas le détail des trades de quatre versions (aimant, lente,
  milieu, bornes). Une relecture en important le module a été refusée par le garde-fou de la session ; je ne l'ai pas
  contournée. Aimant est vérifié à la main à partir des comptes de franchissements affichés à chaque entrée ; lente,
  milieu et bornes ne sont **pas vérifiés trade par trade**.
- **Équivalent cash** : **cash ≈ FCE1 − 8,5** (FCE1 8 356 à 17h34, clôture du CAC 8 347,4). Après 17h35, le cash ne cote
  plus : l'équivalent est théorique.
- Noms courts des 9 trades (version présentée), utilisés dans tout l'audit :

| Code | Trade | Net | Code | Trade | Net |
|---|---|---|---|---|---|
| **G1** | put 9h03 → 9h05 | +3 | **P1** | put 9h23 → 10h07 | −13,5 |
| **G2** | put 9h07 → 9h09 | +4 | **P2** | call 12h53 → 13h32 | −9,5 |
| **G3** | call 12h02 → 12h49 | +10 | **P3** | call 15h01 → 15h47 | −18 |
| **G4** | put 18h17 → 18h38 | +5,5 | **P4** | call 16h17 → 16h59 | −14,5 |
| | | | **P5** | call 18h11 → 18h15 | −6,5 |

## Actualités qui font bouger les indices (règle 68), complément pour la soirée

| Heure de Paris | Source | Information | Statut |
|---|---|---|---|
| 14h30 | BLS (déjà dans `analyse_fce1_2026-12-04.md`) | emplois US −6 000, révisions −78 000, chômage 4,0 % | vérifiée ; l'heure concorde (bougie 14h30, 276 lots) |
| 22h00 (clôture US) | Anadolu, Yahoo Finance | S&P 500 −1,47 % (7 297), Nasdaq −2,37 % (24 187), Dow −0,77 % ; VIX +16,7 % à 21,5 ; technologie −3,8 % | extraits (chiffres concordants entre les sources) |
| heure inconnue | Yahoo Finance, Proactive Investors (via la recherche) | Nvidia en tête de la baisse après un article sur un **report de son rapport trimestriel** ; crainte sur les revenus d'OpenAI ; bitcoin sous 50 000 $ | titres et extraits |

**Baisse de 21h00-21h25** (8 346 → 8 334,5) : elle a lieu pendant la dernière heure de Wall Street, qui finit en forte
baisse, mais aucune information n'a une heure qui tombe à 21h00-21h25. **Cause non vérifiée.** Une seule recherche
WebSearch « extended » faite pour cet audit, aucun appel get-news. C'est du contexte : jamais un signal ni un filtre.

Sources : [Anadolu, clôture du 04/12](https://www.aa.com.tr/en/economy/us-stocks-close-sharply-lower-on-surprise-job-losses-ai-sell-off/4148472),
[Yahoo Finance, direct du 04/12](https://finance.yahoo.com/markets/live/stock-market-today-friday-december-4-dow-sp-500-nasdaq-openai-jobs-090432413.html),
[Proactive Investors](https://www.proactiveinvestors.com/companies/news/1102960/markets-live-wall-street-technology-stocks-tumble-as-nvidia-filing-delay-and-openai-revenue-miss-rattle-investors-1102960.html).

## 1. Vue d'ensemble de la séance complète, 8h00-21h59

Prix en FCE1, cash ≈ FCE1 − 8,5 entre parenthèses. Les phases 1 à 16 résument le récit de 18h46 (plus haut dans ce
fichier) ; les phases 17 à 20 sont nouvelles.

| # | Heure | FCE1 (≈ cash) | Volume | Ce qui s'est passé | Trades |
|---|---|---|---|---|---|
| 1-2 | 8h00-9h09 | 8 360,5 → 8 392,5 → 8 356,5 (≈ 8 384 → 8 348) | 9h00 : 984 lots | balayage sous le support (8h00), double sommet 8 391,5 / 8 392,5, chute de 36 points à l'ouverture du cash, arrêt pile sur le support 8 352,5-8 356,5 | G1, G2 |
| 3-4 | 9h10-10h30 | 8 356,5 - 8 384,5 (≈ 8 348 - 8 376) | en baisse à chaque creux | **triple creux** 8 356,5 / 8 358 / 8 358,5, le volume sèche (984 → 81 → 57 lots), retournement à 10h00-10h13 | **P1** |
| 5-6 | 10h31-12h54 | 8 374,5 → 8 402 (≈ 8 366 → 8 393,5) | 0,5-0,7 fois la moyenne | triangle ascendant puis hausse lente, sommet dans la zone de stops 8 400-8 402 (balayage) | G3, **P2** |
| 7 | 12h55-14h27 | 8 386,5 - 8 401,5 | le plus faible du jour | l'ancien plafond sert de support (changement de rôle) | |
| 8-10 | 14h28-15h29 | 8 412 puis 8 407,5 (≈ 8 403,5 / 8 399) | 14h30 : 276 lots ; 14h58 : 309 lots | emplois US : **faux dépassement** au-dessus des sommets de novembre, creux plus bas à 14h58, sommet plus bas à 15h07 | **P3** |
| 11-12 | 15h30-16h44 | 8 397,5 → 8 379 ; range 8 376-8 396 | 15h41 : 318 lots | ouverture de Wall Street, plafond perdu ; quatre sommets plats 8 394,5-8 396 sous l'ancien support | **P4** |
| 13-14 | 16h45-17h35 | 8 388,5 → 8 351 (≈ 8 380 → 8 342,5) | fixing : 2,9 et 4,1 fois | cassure du pivot puis du support fort au fixing (seule vraie cassure du jour), balayage de 8 350-8 352 | |
| 15-16 | 17h36-18h46 | 8 358,5 → 8 372,5 → 8 354,5 | 15 lots/min | rebond sous le support perdu (test par en dessous), puis sommets plus bas | **P5**, G4 |
| **17** | **18h46-19h09** | 8 361 → **8 346,5** (≈ 8 352,5 → 8 338) | 7 lots/min | le support 8 352,5-8 356,5 cède à 19h05-19h06 (clôture 8 348), entrée dans la zone de plusieurs mois 8 343-8 349 | aucun |
| **18** | **19h10-20h59** | range 8 345 - 8 357,5 (≈ 8 336,5 - 8 349) | 7 lots/min | creux 8 346,5 (19h09), 8 345,5 (20h01), 8 345 (20h58) **dans** la zone de plusieurs mois, qui tient deux heures ; retours sous le support perdu (8 357,5 à 19h30, 8 355,5 à 20h20) : l'ancien support sert de résistance ; **7 puts ignorés** (cible 8 349 à 3 points ou moins) et **1 put bloqué par R1** (20h41) | aucun |
| **19** | **21h00-21h25** | 8 346 → **8 334,5** (≈ 8 337,5 → 8 326) | 15 lots/min ; 73 lots à 21h25 | cassure de 8 343-8 349 à 21h01-21h02 (clôture 8 341), 8 338 à 21h06, retour à 8 347,5 (21h21), **plus bas du jour 8 334,5 à 21h25**, à 3,5 points au-dessus du creux du 16/11 (8 331) | aucun |
| **20** | **21h26-21h59** | 8 334,5 → 8 353,5 → 8 349 (≈ 8 326 → 8 345 → 8 340,5) | 176 lots les 5 dernières minutes | rebond de 19 points (marteau 15m à 21h15, avalement haussier 15m à 21h30), dernier cours 8 349 | aucun |

- **Bougie journalière définitive** (cache 1D) : ouverture 8 369, plus haut 8 412, plus bas 8 334,5, clôture 8 356 (au
  règlement de 17h35 ; dernier cours à 21h59 : 8 349). Elle dépasse le plus haut (8 399) et le plus bas (8 352,5) du 03/12
  et finit sous son ouverture et sous la clôture du 03/12 (8 374) : **barre englobante baissière confirmée**. Lecture
  seulement.
- **En une phrase** : faux départs le matin, hausse lente sans volume jusqu'à la zone de plusieurs mois, faux dépassement
  après les emplois US, sommets descendants jusqu'à la cassure du fixing, puis dérive baissière en marché vide jusqu'à
  8 334,5.
- **Le soir change peu le bilan** : aucune entrée après 18h38 dans la version présentée. Le volume moyen tombe à 9,5 lots
  par minute de 18h46 à 21h59, contre 54 de 9h00 à 17h35.

## 2. Les cinq perdants : cause, conséquence, résolution

Les causes ne reprennent que ce qui était **visible avant l'entrée** (colonne « lisible à l'entrée » du rejeu, barres 1m
et 15m, carte de la veille). Les codes des résolutions renvoient au § 4.

### P1. Put 9h23 à 8 360 (≈ 8 351,5), stop 8 372,5, cible 8 356,5 : −13,5

- **Causes visibles avant** : (1) c'est la deuxième vente sur la même cassure du support 8 364,5-8 370,5, 14 minutes après
  le gain de G2 sur cette zone, après −36 points en 9 minutes ; (2) la cible est à 3,5 points pour un stop de 12,5
  (rapport cible/stop 0,28) ; (3) le prix est à 3,5 points d'un support déjà touché à 9h09, et l'entrée est **dans la
  zone de stops des acheteurs** 8 360-8 364 ; (4) le volume s'effondre (984 lots à 9h00, 60 à 9h22) ; (5) Momentum (10)
  en 15m contre le trade.
- **Conséquences** : −13,5. Le put occupe la seule position permise de 9h23 à 10h07, pendant les 2e et 3e creux puis le
  vrai retournement (9h53-10h13, +24 points jusqu'à 8 382,5). Aucun achat n'était possible pendant ce temps (la version
  plafond, qui n'a pas pris ce put, achète à 10h07 : +4). La journée passe de +7 à −6,5.
- **Résolutions candidates** : C2 (même zone, même sens, moins de 60 minutes après un gain) ; C5 (indicateurs 15m).
  Écartées parce qu'elles coûtent un gagnant : C1, zonestops, rapport1, remed (§ 4).

### P2. Call 12h53 à 8 400 (≈ 8 391,5), stop 8 391,5, cible 8 419,5 : −9,5

- **Causes visibles avant** : (1) entrée 4 minutes après le gain de G3, plus haut ; (2) entrée dans la zone de stops des
  vendeurs 8 400-8 402, au bas de la zone de plusieurs mois ; (3) hausse de 53 minutes à 0,5-0,7 fois le volume moyen,
  sans repli ; (4) cible à 19,5 points qui passe par-dessus les sommets de novembre 8 407,5-8 408,5 ; (5) Momentum 15m
  contre.
- **Conséquences** : −9,5, qui efface presque le gain de G3. Aucun signal manqué pendant le trade (13h00-14h27 n'en donne
  pas). Surtout, la zone 8 400-8 402 devient l'endroit où le rejeu achète et perd : il y rachète à 15h01 (P3).
- **Résolutions candidates** : C5 ; O1 (sommets précis dans la carte) ne la sauve pas (le prix ne dépasse pas 8 402 avant
  le stop). Écartées : C1 (coûte G2), zonestops (coûte G2 et G4), volsec et f1minute (coûtent G1).

### P3. Call 15h01 à 8 402 (≈ 8 393,5), stop 8 385, cible 8 419,5 : −18 (le plus gros perdant)

- **Causes visibles avant** : (1) **faux dépassement déjà fait** : 8 412 à 14h43, grande bougie 15m rouge de 14h45 (corps
  14,5, 1,8 fois), fermée à 15h00 ; (2) **creux plus bas** : 8 394 à 14h59 sous le creux 8 397,5 de 14h31 ; (3) rachat au
  même endroit que P2, perdant 90 minutes plus tôt ; (4) stop de 17 points ; (5) 30 minutes avant l'ouverture de Wall
  Street, sur une journée où le Nasdaq était déjà annoncé en baisse ; (6) Momentum 15m contre.
- **Conséquences** : −18 ; le trade reste ouvert pendant l'ouverture américaine (la sortie y est permise) ; stop à 15h47,
  puis la fenêtre de l'annonce de 16h00 bloque tout jusqu'à 16h15. Cumul de la journée : −24 à 15h47.
- **Résolutions candidates** : C4 (pas de call après un creux plus bas), C9 (pas de deuxième achat sur une zone stoppée
  dans les 3 heures), O1 (cible 8 407,5 : touchée à 15h07, le trade aurait gagné si rien d'autre ne change), C5.
  Écartée : C3 symétrique (coûte G1).

### P4. Call 16h17 à 8 387,5 (≈ 8 379), stop 8 374, cible 8 399 : −14,5

- **Causes visibles avant** : (1) le pivot avait déjà été franchi 5 fois : une borne « aimant » (le prix y revient sans
  cesse) ; (2) **trois sommets plats** 8 394,5-8 396 (16h02, 16h07, 16h12) entre l'entrée et la cible ; (3) sommets
  descendants depuis 14h43 et creux plus bas (8 379 à 15h50) ; (4) entrée à 0,5 point du VWAP, au milieu du range
  8 379-8 396 ; (5) entrée 2 minutes après la fin de l'exclusion de l'annonce de 16h00, pendant laquelle le rejeu avait vu
  **à la fois** des calls (15h49, 15h52, 16h10) et des puts (16h06, 16h09, 16h15) : un range, pas un sens ; (6) moyennes
  10-50 et MACD 15m contre.
- **Conséquences** : −14,5. Le call prend la place des puts que le rejet du plafond offrait : à 16h16, 16h24, 16h33 ou
  16h46, quatre versions déjà suivies vendent et gagnent (+4,5 à +7 chacune, § 3). Le prix tombe de 8 395 (16h19) à
  8 376 (16h29) puis 8 371 (16h59). Cumul : −38,5.
- **Résolutions candidates** : C8 (pas d'entrée dans le quart d'heure qui suit une fenêtre d'annonce aux signaux
  contradictoires) ; C4 ; C5 ; versions déjà suivies **attente, rebondmeche, r1lente, origine** (§ 4). Écartées : aimant
  et C6 (coûtent G4 ; aimant coûte aussi G3), C7 (coûte G4).

### P5. Call 18h11 à 8 371 (≈ 8 362,5), stop 8 365,5, cible 8 376 : −6,5

- **Causes visibles avant** : (1) le support 8 364,5-8 370,5 a été **perdu au fixing** ; le rebond du soir à 0,5 fois le
  volume ne fait que le **tester par en dessous** ; (2) sommets plus bas (8 372,5 à 17h55, 8 371,5 à 18h11) et bougie 15m
  de 18h00 rouge ; (3) borne franchie 6 fois ; (4) marché vide (13 à 37 lots par minute) ; (5) moyennes 10-50 et MACD
  15m contre.
- **Conséquences** : −6,5, en 4 minutes. Pas de trade manqué : le put G4 est pris 2 minutes après la sortie et gagne +5,5.
- **Résolutions candidates** : C4, C5. Écartées : C6, C7, C10 et pause (coûtent toutes G4, l'autre trade du soir sur la
  même borne).

### Ce que les cinq ont en commun (constat)

- Quatre perdants sur cinq sont des **calls pris après 12h53** ; à partir de 14h58, chaque call achète contre une suite
  de creux plus bas et de sommets plus bas (P3, P4, P5 : −39).
- Deux perdants **réentrent dans le même sens juste après un gain** (P1 après G2, P2 après G3 : −23). Mais G2 aussi
  réentre 2 minutes après G1, et il gagne : c'est le piège du § 4.
- Trois perdants entrent **dans une zone de stops** de la veille (P1, P2, P3). Mais G2 et G4 aussi.
- Aucun perdant n'est dû à une carte fausse : la carte a joué au point près (8 402, 8 356,5, 8 351). Les pertes viennent
  de **l'endroit** de l'entrée (bout de mouvement, milieu de range, zone de stops) et du **sens** (contre la structure
  de l'après-midi).

## 3. Les occasions manquées importantes

### M1. La baisse du soir, 18h38-21h25 (8 356,5 → 8 334,5), non prise

- **Cause** :
  - **Pas de place dans la carte.** Le support du jour 8 352,5-8 356,5 est à 3,5 points de la zone de plusieurs mois
    8 343-8 349, qui ne sert que de **cible**. Toute vente sur ce support visait donc 8 349, à 1 à 3 points : la règle
    « pas de trade si la cible est à 3 points ou moins » a écarté les 7 puts de 19h18 à 20h36.
  - Rien n'était écrit sous 8 343 comme niveau du jour.
  - À 20h41, R1 bloque le dernier put : la clôture (8 352) est 2 points au-dessus de celle d'il y a une heure. Le prix
    tournait en rond, et R1 lit ce surplace comme une hausse.
  - Marché vide : 7 lots par minute de 18h46 à 20h59.
- **Conséquence** : 0 trade en 3h20. Le gain réaliste était **petit** :
  - la zone 8 343-8 349 a tenu trois fois (8 346,5, 8 345,5, 8 345) avant de céder à 21h01 ;
  - le plus bas, 8 334,5, n'est que 8,5 points sous 8 343, et le prix est remonté à 8 353,5 avant 22h00 ;
  - trois versions déjà suivies l'ont tenté : r1lente (put 19h07 → 8 343 à 21h01, **+4**), plafond (put 19h38,
    **+5**), plusieursmois (put 21h15 à 8 342,5, cible 8 333 manquée de 1,5 point, stop à 21h39, **−7**).
- **Résolution** :
  - **Outillage de la carte, déjà fait.** La carte du lundi 07/12 (écrite le 05/12 à 7h16) contient 8 343-8 351 et
    8 331-8 336 comme niveaux du jour.
  - **Outillage d'affichage (O3)** : signaler dans le rejeu « cible écartée faute de place entre deux niveaux collés ».
    C'est un simple message, il ne change aucune entrée.
  - **Aucune résolution de stratégie retenue** : fusionner le support du jour avec la zone de plusieurs mois voisine
    (O4) abîme G3 (§ 4), et prendre les zones de plusieurs mois comme niveaux d'entrée (plusieursmois) coûte G2 et G4.

### M2. Les calls de 14h28 et 14h33 bloqués par la règle 35 (emplois US)

- **Cause** : exclusion de 15 minutes avant et après l'annonce (règle 35).
- **Conséquence** : **la règle a protégé.** La cible 8 419,5 n'a jamais été atteinte (plus haut 8 412), et le prix est
  revenu à 8 382,5 à 15h47. La version déjà suivie « attente », qui reprend le signal après la fenêtre, achète à 14h46
  (8 410,5) et perd **−18,5**.
- **Résolution** : aucune. La règle 35 a raison ce jour-là.

### M3. Les six signaux bloqués par la règle 35 autour de 16h00 (Michigan)

- **Cause** : trois calls (rebond sur le pivot) et trois puts (rejet et cassure du plafond) bloqués entre 15h49 et 16h15.
  Ces signaux contradictoires décrivaient un range 8 379-8 396. Après la fenêtre, la version présentée ne prend pas le put
  à 16h16 : aucune nouvelle clôture ne franchit le niveau. Elle prend en revanche le call de cassure à 16h17 (P4).
- **Conséquence** : −14,5 au lieu d'un gain. Le rejet du plafond était le bon sens : quatre versions déjà suivies
  vendent sur ce rejet et gagnent :
  - attente : 16h16, +4,5, puis 16h46, +7 ;
  - rebondmeche : 16h16, +4,5, puis 16h33, +7 ;
  - r1lente : 16h16, +4,5, puis 16h46, +7 ;
  - origine : 16h24, +6,5, puis 16h46, +7.
- **Résolution** : versions déjà suivies (attente, rebondmeche, r1lente, origine) et candidat nouveau C8.

### M4. Le call de rebond de 9h17 (premier creux du futur triple creux) bloqué par R1

- **Cause** : R1 (pas de retournement contre la dernière heure ; −36 points dans l'heure). À 9h17, un seul creux existait
  (8 356,5 à 9h09) ; le 2e (9h25) et le 3e (9h53) n'étaient pas encore formés.
- **Conséquence** : faible. La version minute sans R1 le prend : 8 371,5 → 8 376 à 9h18, **+3,5**. Elle prend aussi P1
  ensuite : le blocage n'a pas causé P1. Sur la journée, **R1 rapporte +14** : il écarte les puts de 10h16 (−6,5) et de
  10h53 (−10), et le call de 18h41 (−6). Il coûte le call de 9h17 (+3,5) et celui de 17h36 (+5). R4 écarte le put de
  17h43 (−12,5) et ne coûte aucun gagnant.
- **Résolution** : aucune. La version déjà suivie r1premier ne lève pas R1 ici : la zone avait été touchée à 8h00 et à
  8h59. Lever R1 sur ce rebond lèverait aussi les deux puts perdants de 10h16 et 10h53, bloqués par la même règle.

### M5. Le vrai retournement de 9h53-10h13 (+24 points), non pris

- **Cause et conséquence** : P1 occupait la position (§ 2). Ce n'est pas une occasion séparée.

## 4. Contrôle « ne pas perdre les gagnants » : chaque résolution, trade par trade

### Les résolutions examinées

**Déjà suivies** (versions d'information des règles 55 et 63 à 67, sans verdict). Leur résultat du 04/12 est celui que le
rejeu imprime : rapport1, zonestops, remed, plafond, volsec, f1minute, pause, origine, attente, rebondmeche, r1lente,
stopzone, interieur, plusieursmois, aimant, R4 + R7a/b/c, r1premier, cassestops, r1annonce.

**Nouvelles, nées de cette séance** (candidats pour le 6/12, **non calculés**, vérifiés seulement à la main sur les 9
trades) :

| Code | Candidat | D'où il vient |
|---|---|---|
| C1 | N1 tel qu'écrit le 04/12 : pas de nouvelle entrée dans le même sens juste après une sortie gagnante | P1, P2 |
| C2 | N1 restreint : pas de nouvelle entrée dans le même sens **sur la même zone** moins de 60 minutes après un gain sur cette zone | P1 |
| C3 | N2 symétrique : pas de call quand le dernier creux confirmé (zigzag de 12 points en 1m) a été cassé ; pas de put quand le dernier sommet confirmé a été dépassé | P3, P4, P5 |
| C4 | N2 pour les calls seulement | P3, P4, P5 |
| C5 | Momentum (10) **et** moyennes 10-50 + MACD en 15m dans le sens du trade (tableau d'indicateurs déjà publié) | les 5 perdants |
| C6 | N5 : pas d'entrée sur une borne franchie 5 fois ou plus | P4, P5 |
| C7 | arrêt de la journée après 3 pertes (variante : après 2) | P4, P5 |
| C8 | pas d'entrée dans les 15 minutes qui suivent une fenêtre d'annonce où des calls **et** des puts ont été bloqués | P4 |
| C9 | pas de deuxième entrée dans le même sens sur une zone moins de 3 heures après un stop sur cette zone | P3 |
| C10 | pas d'entrée après 17h35 (marché peu échangé) | P5 |
| O1 | carte : garder les sommets précis (8 407,5-8 408,5) comme niveau quand une zone large (8 400-8 420) les contient | P3 |
| O4 | carte : fusionner une zone du jour avec la zone de plusieurs mois qui la touche (écart ≤ 2 points) | M1 |

### Tableau résolution × trade

G = gardé tel quel ; **É** = évité ou écarté (bien pour un perdant, **mal pour un gagnant**) ; **A−** = abîmé (plus mauvais) ;
A+ = amélioré ; R = remplacé par un autre trade (indiqué). Les trades ajoutés par une version sont dans la dernière
colonne.

| Résolution | G1 +3 | G2 +4 | P1 −13,5 | G3 +10 | P2 −9,5 | P3 −18 | P4 −14,5 | P5 −6,5 | G4 +5,5 | Net 04/12 (source) | Gagnants touchés |
|---|---|---|---|---|---|---|---|---|---|---|---|
| *Présentée* | G | G | G | G | G | G | G | G | G | −39,5 (rejeu) | – |
| rapport1 | **É** | **É** | É | **É** | G | G | É | É | **É** | −35 (rejeu ; + put 9h42 −7,5) | **4** |
| zonestops | G | **É** | É | G | É | É | G | G | **É** | −8 (rejeu) | **2** (G2, G4) |
| remed | **É** | **É** | É | A+ (+13) | É | É | É | É | **É** | +13 (rejeu, 1 trade) | **3** |
| plafond | G | **É** | É | A+ (+13) | É | G (15h03, −18,5) | G | A− (−14) | **É** | −22 (rejeu ; + call 10h07 +4, put 19h38 +5) | **2** (G2, G4) |
| volsec | **É** | G | G | G | É | G | G | G | G | −33 (rejeu) | **1** (G1) |
| f1minute | **É** | G | G | G | É | G | G | É | **É** | −32 (rejeu) | **2** (G1, G4) |
| pause | G | G | G | G | G | G | G | G | **É** | −45 (rejeu) | **1** (G4) |
| stopzone | G | G | G | G | A− (−16) | É (absorbé par P2) | G | A− (−9,5) | **É** | −36,5 (rejeu) | **1** (G4) |
| interieur | G | G | G | **É** | A− (−16) | É (absorbé) | G | R (17h56, −10,5) | **A−** (18h27, +5) | −54 (rejeu ; + put 10h53 −11,5) | **2** (G3, G4 abîmé) |
| plusieursmois | G | **É** | G | **A−** (+4,5, puis 12h17 +4) | G | G | A+ (+5) | G | **É** | −39,5 (rejeu ; 8 trades ajoutés, dont put 21h15 −7) | **3** |
| aimant (à la main) | G | G | G | **É** (4 franchissements) | G | G | É | É | **É** | −20,5 (rejeu, 7 trades) | **2** (G3, G4) |
| R4 + R7a / R7b / R7c | G | **É** | G | G | G | G | G | G | G | −43,5 (rejeu) | **1** (G2) |
| r1premier, cassestops, r1annonce | G | G | G | G | G | G | G | G | G | −39,5 (rejeu, identiques) | 0 (aucun effet) |
| **origine** | G | G | A− (−19,5) | G | G | A+ (−11) | R (puts 16h24 +6,5 et 16h46 +7) | G | G | **−10,5** (rejeu) | **0** |
| **attente** | G | G | G | G | G | R (call 14h46, −18,5) | R (puts 16h16 +4,5 et 16h46 +7) | G | G | **−14** (rejeu) | **0** |
| **rebondmeche** | G | G (stop 8 379) | G | G | G | G | R (puts 16h16 +4,5 et 16h33 +7) | G | G | **−9** (rejeu ; + put 9h20 +4,5) | **0** |
| **r1lente** | G | G | G | G | G | G | R (puts 16h16 +4,5 et 16h46 +7) | G | G | **−9,5** (rejeu ; + put 19h07 +4) | **0** |
| C1 (N1 tel qu'écrit) | G | **É** (2 min après G1) | É | G | É | G | G | G | G | ≈ −20,5 (à la main) | **1** (G2) |
| **C2** (N1 même zone) | G | G | É | G | G | G | G | G | G | ≈ −26 (à la main) | **0** |
| C3 (N2 symétrique) | **É** (structure haussière à 9h03) | G | G | G | G | É | É | É | G | ≈ −3,5 (à la main) | **1** (G1) |
| **C4** (N2 calls seulement) | G | G | G | G | G | É | É | É | G | ≈ −0,5 (à la main) | **0** |
| **C5** (indicateurs 15m) | G | G | É | G | É | É | É | É | G | ≈ +22,5 (à la main) | **0** |
| C6 (borne ≥ 5) | G | G | G | G | G | G | É | É | **É** | ≈ −24 (à la main) | **1** (G4) |
| C7 (3 pertes ; 2 pertes) | G | G | G | G | G | G (É) | É | É | **É** | ≈ −24 (≈ −6) | **1** (G4) |
| **C8** (annonce contradictoire) | G | G | G | G | G | G | É | G | G | ≈ −25 (à la main) | **0** |
| **C9** (même zone après un stop, 3 h) | G | G | G | G | G | É | G | G | G | ≈ −21,5 (à la main) | **0** |
| C10 (rien après 17h35) | G | G | G | G | G | G | G | É | **É** | ≈ −38,5 (à la main) | **1** (G4) |
| **O1** (sommets précis) | G | G | G | G | G (8 402 au plus) | A+ (cible 8 407,5 touchée à 15h07 : +4,5) | G | G | G | ≈ −17 (à la main) | **0** |
| O4 (fusion jour + plusieurs mois) | G | G | G | **A−** (cible 8 420 jamais atteinte, stop à 16h59 : −15) | É (position occupée) | É | É | G | G | ≈ −22,5 (à la main) | **1** (G3 abîmé) |

### Comment chaque vérification à la main a été faite (les gagnants d'abord)

- **C1** : G2 entre à 9h07, 2 minutes après la sortie gagnante de G1 (9h05), dans le même sens. C1 l'écarte. **Coûte
  G2.**
- **C2** : G1 est sur le pivot, G2 sur le support : zones différentes, G2 gardé. P1 casse la même zone que G2, 14
  minutes après le gain : écarté. G4 est sur cette même zone et dans le même sens que G2, mais 9 heures plus tard :
  gardé. P2 est sur le plafond alors que G3 cassait le pivot : zones différentes, P2 n'est pas évité.
- **C3 et C4** (zigzag de 12 points des barres 1m) :
  - **G1** (9h03) : derniers creux 8 360,5 puis 8 369,5 (creux montants), derniers sommets 8 391,5 puis 8 392,5 (sommet
    plus haut). Structure haussière : le put est contre elle. C3 l'écarte (**coûte G1**) ; C4 ne vise que les calls.
  - **G2** : le creux 8 369,5 est cassé à 9h05. **G4** : creux 8 351 sous 8 376. Puts dans le sens, gardés.
  - **G3** (12h02) : le sommet 8 376,5 a été repassé à 10h13 et les creux montent. Call gardé.
  - **P3** : creux 8 397,5 cassé à 14h58. **P4** : creux 8 394 puis 8 379, sommets 8 412 puis 8 407,5. **P5** : creux
    8 376 cassé au fixing. Les trois calls sont écartés.
  - **P1** est un put dans le sens de la structure : C3 ne l'écarte pas.
  - Limite : C3 ne voit pas qu'à 9h00 le sommet 8 392,5 était un **balayage** (1 point au-dessus du précédent, puis retour
    immédiat).
- **C5** : lu dans le tableau « Indicateurs à l'entrée de tous les trades » de `analyse_fce1_2026-12-04.md`.
  - Les 4 gagnants avaient le Momentum **et** les moyennes 10-50 et le MACD avec eux.
  - P1, P2 et P3 avaient le Momentum contre ; P4 et P5 avaient les moyennes et le MACD contre.
- **C6** : nombre de franchissements affiché par le rejeu à l'entrée : G1 2, G2 0, P1 2, G3 4, P2 0, P3 1, P4 5, P5 6,
  **G4 6**. **Coûte G4.**
- **C7** : avec 3 pertes, l'arrêt vient après P3 (15h47) et retire P4, P5 et **G4**. Avec 2 pertes, l'arrêt vient après
  P2 (13h32) et retire en plus P3. **Coûte G4** dans les deux cas.
- **C8** : seule la fenêtre de 16h00 a des signaux des deux sens. Celle de 14h30 n'a que des calls et ne touche pas P3.
  Aucun gagnant n'entre près d'une annonce.
- **C9** : P3 rachète le plafond où P2 a été stoppé 89 minutes plus tôt. G4 vend une zone où P1 (put) a été stoppé, mais
  8 heures avant : gardé. P5 est un call sur une zone sans call stoppé : gardé.
- **O1** : les cibles des 4 gagnants sont toutes sous 8 400, donc inchangées. P3 touche 8 407,5 à 15h07 sans avoir touché
  son stop (plus bas 8 397 avant 15h07). P2 ne dépasse pas 8 402 avant son stop. **Mais** une zone de plus crée aussi
  de nouvelles entrées, impossibles à vérifier à la main.
- **O4** : le plafond 8 387-8 399 et la zone 8 400-8 420 deviennent un seul plafond 8 387-8 420. G3, entré à l'intérieur
  de ce plafond, vise son bord opposé, 8 420, jamais atteint. Son stop 8 374 est touché à 16h59 : environ −15 au lieu de
  +10. La position, occupée jusque-là, évite P2, P3 et P4. **Abîme G3.**

**À dire franchement.**

- **Coûtent un gagnant ou plus** :
  - **déjà suivies** : rapport1 (les 4), remed (3), plusieursmois (3), zonestops (2), plafond (2), f1minute (2),
    aimant (2), interieur (2), volsec (1), pause (1), stopzone (1), R7 (1) ;
  - **nouvelles** : C1, C3, C6, C7 et C10 ; O4 abîme G3.
- **Deux versions bien placées au cumul coûtent des gagnants ce jour-là** : zonestops (−8, mais sans G2 et G4) et remed
  (+13, mais un seul trade : G3 allongé, G1, G2 et G4 perdus).
- **N1 tel qu'il est écrit dans les candidats du 6/12 coûte G2** : il faut le restreindre à la même zone (C2) pour
  préserver les gagnants.

## 5. Classement final des résolutions

### Résolutions retenues (aucun gagnant du 04/12 touché)

Bénéfice = écart avec la version présentée (−39,5) sur le 04/12 seul, dans l'échantillon.

| Rang | Résolution | Bénéfice 04/12 | Perdants évités ou réparés | Statut | Réserve |
|---|---|---|---|---|---|
| 1 | **C5** indicateurs 15m (Momentum et moyennes 10-50 + MACD avec le trade) | +62 | les 5 | nouvelle | **cas d'école du surajustement** (une règle taillée sur les données qu'elle doit juger) : séparation parfaite sur 9 trades. Le constat déjà publié sur les 24 trades du suivi montre un tri faible : le Momentum est avec 7 perdants sur 12, les moyennes avec 8 sur 12. Je ne calcule pas la combinaison (ce serait un test). |
| 2 | **C4** pas de call après un creux plus bas | +39 | P3, P4, P5 | nouvelle (N2 réécrit) | **forme dissymétrique choisie après coup** : la forme symétrique C3 coûte G1. À ne juger qu'en avant. |
| 3 | **rebondmeche** | +30,5 | P4 remplacé par 2 puts gagnants ; + put 9h20 | **déjà suivie** (règle 67) | aucune ce jour-là |
| 4 | **r1lente** | +30 | P4 remplacé par 2 puts gagnants ; + put du soir 19h07 | **déjà suivie** (règle 66) | aucune ce jour-là |
| 5 | **origine** | +29 | P4 remplacé (+13,5) ; P3 réduit (−11) | **déjà suivie** (règle 67) | abîme un perdant (P1 : −19,5 au lieu de −13,5) |
| 6 | **attente** | +25,5 | P4 remplacé (+11,5) | **déjà suivie** (règle 66) | prend le call de 14h46 (−18,5) à la place de P3 : ce jour-là, la règle 35 avait raison à 14h30 |
| 7 | **O1** sommets précis dans la carte | +22,5 (si rien d'autre ne change) | P3 devient gagnant | outillage de carte, **mais** change les entrées du rejeu : décision écrite nécessaire | les nouvelles entrées ne sont pas vérifiables à la main ; la carte du 07/12 l'applique déjà (zone 8 402-8 412) |
| 8 | **C9** pas de 2e achat sur une zone stoppée dans les 3 heures | +18 | P3 | nouvelle | **proche de R6** (« pas de retour sur une zone perdante »), à écarter depuis le 29/11 (−51,5), et de « pause » (qui coûte G4) |
| 9 | **C8** pas d'entrée après une fenêtre d'annonce aux signaux contradictoires | +14,5 | P4 | nouvelle | un seul cas ; les versions 3 à 6 font mieux sur P4 en prenant les puts |
| 10 | **C2** N1 restreint à la même zone (60 minutes après un gain) | +13,5 | P1 | nouvelle | un seul cas ; P2 n'est pas couvert |
| – | r1premier, cassestops, r1annonce | 0 | – | déjà suivies | sans effet ce jour-là |

**Lecture du classement** :

- **Une seule faute du 04/12 est réparée sans toucher un gagnant par plusieurs versions déjà suivies : P4.** C'est le
  call pris à la sortie de la fenêtre de 16h00. Quatre versions (rebondmeche, r1lente, origine, attente) le remplacent
  par deux puts gagnants. C'est le constat le plus solide de la journée, parce qu'il ne demande aucune règle nouvelle :
  il suffit de laisser le suivi en avant juger ces versions.
- **Les calls de l'après-midi** (P3, P4, P5) relèvent d'une lecture de structure (creux plus bas), que le rejeu ne fait
  pas. La forme sans gagnant perdu (C4) est dissymétrique, donc suspecte.
- **P1 et P2** (réentrée juste après un gain) ne sont couverts sans dommage que dans une forme étroite (C2, P1 seul).
- Pour la confirmation du test 16 le 6/12 : **aucune de ces résolutions n'est à adopter sur la foi du 04/12.** Les
  candidats nouveaux (C2, C4, C5, C8, C9) ne peuvent être vérifiés sur l'historique que si l'utilisateur **lève la
  limite** de la règle 29 pour l'un d'eux ; sinon, ils restent des constats.

### Résolutions qui coûtent un gagnant (non retenues)

| Résolution | Bénéfice 04/12 | Gagnant(s) perdu(s) ou abîmé(s) | Statut |
|---|---|---|---|
| C3 N2 symétrique | +36 | G1 | nouvelle |
| remed | +52,5 | G1, G2, G4 (G3 amélioré) | déjà suivie |
| zonestops | +31,5 | G2, G4 | déjà suivie |
| C7 arrêt après 2 pertes / 3 pertes | +33,5 / +15,5 | G4 | nouvelle |
| aimant | +19 | G3, G4 | déjà suivie |
| C1 N1 tel qu'écrit | +19 | G2 | nouvelle (candidat N1 du 6/12) |
| plafond | +17,5 | G2, G4 (P5 abîmé) | déjà suivie |
| O4 fusion jour + plusieurs mois | +17 | G3 abîmé (+10 → −15) | nouvelle (carte) |
| C6 borne franchie 5 fois | +15,5 | G4 | nouvelle (N5) |
| f1minute | +7,5 | G1, G4 | déjà suivie |
| volsec | +6,5 | G1 | déjà suivie |
| rapport1 | +4,5 | les 4 | déjà suivie (N3) |
| stopzone | +3 | G4 | déjà suivie |
| R4 + R7a/b/c | −4 | G2 | déjà suivies |
| pause | −5,5 | G4 | déjà suivie |
| plusieursmois | 0 | G2, G4 (G3 abîmé) | déjà suivie |
| interieur | −14,5 | G3 (G4 abîmé) | déjà suivie |
| C10 rien après 17h35 | +1 | G4 | nouvelle |

### Ce qui relève de l'outillage, pas de la stratégie (ne compte pas dans la limite)

1. **Équivalent cash mesuré à la même minute** (O2) : −8,5 ce jour (FCE1 8 356 à 17h34 contre 8 347,4), et non −10,5 (fixing
   de la veille) ni −6 (décalage de 2 minutes). Correction déjà notée le 04/12 ; aucun effet sur les trades.
2. **Carte des niveaux** :
   - les sommets précis inclus dans une zone large (O1) et le niveau suivant sous une zone de plusieurs mois collée au
     support (M1) sont **déjà écrits** dans la carte du 07/12 (8 402-8 412, 8 343-8 351, 8 331-8 336) ;
   - la routine du soir (règle 37 f) suffit à les écrire ;
   - **mais** les donner au rejeu change ses entrées : cela demande une décision écrite, pas une correction.
3. **Affichage (O3)** : signaler « cible écartée faute de place entre deux niveaux collés » (7 puts du soir). C'est un
   message seulement, sans effet sur les entrées.
4. **Données** : 11 minutes manquent dans le 1m entre 18h46 et 21h59 (183 barres pour 194 minutes ; minutes sans échange
   en marché vide). Il faut le signaler dans les lectures du soir. Le double contrôle concorde.
5. **Détail des versions d'information** : le rejeu `--detail` n'imprime pas les trades de aimant, lente, milieu et bornes.
   Les ajouter à l'affichage est une correction d'outillage (comme D4, règle 64). Elle rendrait ce contrôle complet
   sans calcul nouveau.

*Fin de l'audit. Aucun autre fichier n'a été modifié, aucun commit. Les candidats C2, C4, C5, C8, C9 et O1 sont des
idées pour le dimanche 6/12, pas des règles.*
