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
