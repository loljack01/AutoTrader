# Revue des trades perdants du FCE1 (01/12/2026) : erreurs, causes, évolutions

Demande de l'utilisateur (01/12/2026) : revue des perdants du FCE1, erreurs, causes et évolutions à faire.

- **Nature : relecture de trades existants** (règle 29 : ne compte pas comme un test). Aucune règle nouvelle
  n'a été calculée : aucun rejeu modifié, aucun net ni taux de réussite d'une variante. L'outil figé
  `scripts/rejeu_fce1.py` a seulement été relancé, sans `--suivi`, pour relire les trades du journal (stop,
  cible, fenêtre glissante). Aucun appel TradingView ni IBKR. Aucun fichier modifié hors de ce document.
- **Matériel** : `data/journal_perdants_fce1.csv` (49 perdants, −705,5 points nets), dont **30 de la version
  présentée** (minute + R1 + R4, règle 49 : 24 des 7 séances rejouées du 17 au 27/11, 2 du 30/11 et 4 du
  01/12 jusqu'à 12h30), −446 points, et 19 des versions 15 minutes antérieures (−259,5).
- **Limite de toute la revue** : seuls les perdants sont lus. Un trait fréquent chez les perdants peut l'être
  autant chez les gagnants : sans compter les gagnants (ce serait mesurer une règle, donc un test), **aucun
  constat ci-dessous n'est une preuve**. Chaque constat dit combien de trades le portent ; 30 trades liés
  entre eux (mêmes séances, mêmes bornes) ne permettent aucune conclusion statistique.
- Zones IOFSC : `scripts/luxalgo_iofsc.py`, mode corrigé, pivot 4, 1 minute, calcul depuis le 26/10. Ce sont
  les zones **actives à la clôture de la minute de décision** (donc connues), à moins de 25 points du prix.
  C'est une lecture, pas un filtre.

## 1. Mesures faites (toutes connues AVANT l'entrée sauf mention)

Pour chaque perdant de la version présentée, à la minute de décision (minute qui précède l'heure d'entrée
du journal) :

| Mesure | Définition |
|---|---|
| Signal | « ret » = retournement (rejet ou rebond), « cas » = cassure, d'après le libellé de l'outil |
| Côté d'approche | pour un retournement : la première clôture de la bougie glissante (15 minutes) était-elle déjà de l'autre côté de la zone ? Oui = **traversée** (le prix a traversé la zone au lieu d'y venir et d'en repartir) |
| Stop, cible | distances en points depuis l'entrée, fixées par l'outil à l'entrée |
| Franchissements | nombre de fois où les clôtures 1 minute de la séance ont changé de côté de la borne avant l'entrée |
| Heure, VWAP, dernière heure | heure de l'entrée ; prix au-dessus ou au-dessous du VWAP depuis 8h00 ; mouvement des 60 dernières minutes dans le sens du trade |
| Après l'entrée (**connu seulement après**) | meilleur écart favorable avant la sortie, durée |

## 2. Les six perdants du 30/11 et du 01/12

| Trade | Ce qui était lisible AVANT l'entrée et n'a pas été pris en compte | Ce qu'on ne sait qu'APRÈS (à ne pas compter comme une erreur) |
|---|---|---|
| **30/11 8h31, put 8 196, cassure de 8 199 vers le bas, stop 8 201 (5), cible 8 156 (40) ; −6** | (1) Le prix était sous 8 199 toute la matinée : la bougie glissante (8h16-8h30) ouvre à 8 193,5 et monte à 8 199 tout juste ; la « cassure vers le bas » est en fait un **contact par en dessous** compté comme cassure parce que la clôture de 8h29 vaut exactement 8 199 (voir défaut D2). (2) Stop à 8 201, **dans la zone de stops écrite la veille** (« au-dessus de 8 189,5 et de 8 200, stops des vendeurs »). (3) 29 minutes avant l'ouverture du cash (heure connue), avec un stop de 5 points. (4) Zone verte IOFSC 8 191-8 192,5 (58 %, créée 3 minutes avant) 4 points sous l'entrée. | 9h00 : volume 17,4 fois et poussée à 8 210,5 qui prend le stop à 9h01 (au niveau de la normale de 9h00, règle 31.2). |
| **30/11 9h12, call 8 201,5, « rebond sur 8 199 », stop 8 184 (17,5), cible 8 230 (28,5) ; −18,5** | (1) **Traversée** : la bougie glissante ouvre à 8 190,5 sous 8 199, plus bas 8 186 ; le prix franchit 8 199 de 2,5 points (moins des 3 points d'une cassure) et l'outil l'étiquette « rebond », stop sous le plus bas de la fenêtre (défaut D1). (2) Sommet plus bas 8 225 puis 8 210,5 et faux passage au-dessus de 8 199 revenu dessous (9h05-9h06) ; creux égaux 8 184,5 (8h04) et 8 186 (9h00). (3) Cible au bord de la zone de plusieurs mois 8 200-8 230, derrière la zone rouge IOFSC 8 224-8 226. | Sommet 8 203 de 9h31, triangle descendant, cassure des creux à 9h41. |
| **01/12 8h38, call 8 203, cassure de 8 199, stop 8 197 (6), cible 8 230 (27) ; −7** | (1) Stop 2 points sous une borne à un seul prix, 6 points au total, **22 minutes avant l'ouverture du cash** ; même configuration que le put de 8h31 du 30/11 (2 trades sur 2 séances : aucune conclusion). (2) 8 199 déjà franchie à 8h02 et touchée en clôture à 8h11. Pour : compression à creux montants 8 187-8 191 sous la borne, cassure avec le plus gros volume depuis 8h01, zones vertes IOFSC 8 185,5-8 191,5 (64 %) et 8 188-8 189,5 (82 %) sous l'entrée. | Retest tenu jusqu'à 8h45, puis descente de 8h57 (131 lots) qui prend le stop juste avant 9h00 ; 8 218,5 à 9h01. |
| **01/12 9h00, call 8 210,5, nouvelle cassure de 8 199, stop 8 197 (13,5), cible 8 230 (19,5) ; −14,5** | (1) Entrée **11,5 points au-dessus de la borne**, à la clôture de 8h59 : enchère d'ouverture du cash (exclue par la règle 35, admise et signalée « 9h00 » par la règle 37). (2) Entrée **au bord bas de la zone de stops écrite la veille** (« au-dessus de 8 210,5 et jusqu'à 8 225 ») : acheter là, c'est acheter là où les stops des vendeurs fournissent la contrepartie. (3) Deuxième tentative sur 8 199 en 22 minutes, juste après le stop du call de 8h38 ; borne franchie 5 fois depuis 8h00. (4) Volume 6,7 fois les 20 minutes précédentes, mais c'est la minute de 9h00 (normale de son heure, règle 31.2). | **Étoile filante 15m de 9h00** (connue à 9h15 seulement) ; plus haut 8 218,5 à 9h01 ; stop à 9h21. Le journal la cite comme cause : c'est une lecture après coup. |
| **01/12 9h33, put 8 172,5, « rejet de 8 175-8 178 (plus haut 8 204,5) », stop 8 206,5 (34), cible 8 156 (16,5) ; −35** | (1) **Traversée** : 13 des 14 clôtures de la fenêtre (9h18-9h31) sont au-dessus de 8 178 ; le prix a traversé la zone de haut en bas et clôture 2,5 points dessous ; l'outil l'appelle « rejet » et met le stop au plus haut de la fenêtre (défaut D1). (2) **Stop 34 points pour une cible à 16,5**, connus à l'entrée. (3) Mouvement déjà fait : −47 points depuis 8 218,5 en 31 minutes, entrée 1 point au-dessus du plus bas du jour, juste après le put de 9h24 arrivé à sa cible (8 178) à 9h31. (4) Entrée posée sur des zones vertes IOFSC de la veille au soir (8 171,5-8 172,5 52 %, 8 169,5-8 172, 8 160-8 161,5 61 %) entre l'entrée et la cible. | Marteau 15m de 9h45 (connu à 10h00), reprise de 8 199 à 10h10, stop à 10h11. |
| **01/12 10h20, put 8 198, rejet de 8 199 (plus haut 8 208,5), stop 8 210,5 (12,5), cible 8 178 (20) ; −13,5** | (1) Borne **franchie au moins 10 fois** depuis 8h00 : elle attire le prix plus qu'elle ne le repousse. (2) **Stop au bord exact de la zone de stops écrite la veille** (8 210,5). (3) Cible 8 178 **juste derrière une zone verte IOFSC fraîche** 8 179,5-8 184,5 (créée vers 9h58, 22 minutes avant l'entrée). (4) Annonce de 11h00 (inflation zone euro) connue : le trade la traverse. Pour : sommet plus bas 8 208,5 (10h12), fausse reprise de 8 199. Prix au niveau du VWAP. | Plus bas 8 181,5 à 11h00, **dans** la zone verte (cible manquée de 3,5) ; creux montants, triangle, sortie par le haut à 12h00, stop à 12h30 sur volume faible. |

## 3. Familles de causes (journal entier)

### 3.1 Version présentée (minute + R1 + R4) : 30 perdants, −446 points

Familles exclusives, d'après le mécanisme lisible à l'entrée :

| Famille | Trades | Points | Perdants |
|---|---|---|---|
| **A. Retournement pris sur une traversée** (la fenêtre vient de l'autre côté de la zone, franchissement de moins de 3 points, stop à l'extrême opposé de la fenêtre) | **9** | **−206,5** | 18/11 8h59, 9h58 ; 20/11 13h42, 15h57, 18h23 ; 23/11 10h16 ; 27/11 14h09 ; 30/11 9h12 ; 01/12 9h33 |
| B. Cassure d'un niveau à un seul prix, stop court (5 à 6,5 points, dans le bruit ou la zone de stops) | 7 | −46 | 17/11 10h23, 11h33 ; 18/11 8h16, 8h23, 9h32 ; 30/11 8h31 ; 01/12 8h38 |
| C. Cassure au stop large (10 à 20,5 points : zone large, entrée loin de la borne) | 8 | −121,5 | 20/11 8h42, 11h37 ; 23/11 9h03 ; 25/11 15h48, 16h31, 17h48 ; 26/11 9h54 ; 01/12 9h00 |
| D. Retournement venu du bon côté, raté | 6 | −72 | 20/11 20h01 ; 23/11 9h18 ; 26/11 10h27, 14h11 ; 27/11 13h03 ; 01/12 10h20 |
| **Total** | **30** | **−446** | |

Traits transversaux (non exclusifs ; un trade peut en porter plusieurs) :

| Trait lisible avant l'entrée | Trades | Points |
|---|---|---|
| Cible plus proche que le stop | 8 | −160,5 |
| Borne déjà franchie 5 fois ou plus dans la séance (« aimant ») | 11 | −160 |
| Stop de plus de 20 points | 6 | −157,5 |
| Entrée de 8h00 à 9h30 (peu échangé, puis ouverture du cash) | 10 | −133 |
| Entrée de 9h30 à 12h | 10 | −145,5 |
| Prix du mauvais côté du VWAP | 7 | −98 |
| Cassure contre le mouvement des 60 dernières minutes (R1 ne vise que les retournements) | 6 | −83,5 |
| Cible de secours « plusieurs mois » à plus de 50 points (100 à 532) | 4 | −53,5 |

Lecture : la famille A explique à elle seule 46 % des points perdus et 6 des 8 perdants « cible plus proche
que le stop » (les deux autres : la cassure du 26/11 9h54 et le rejet venu du bon côté du 27/11 13h03). C'est une cause mécanique, pas une erreur de lecture :
c'est l'outil qui nomme « rejet » ou « rebond » une traversée de moins de 3 points et place le stop à
l'autre bout de la fenêtre (section 4, D1). La partie C des candidats du 6/12 classait ces trades comme
« retournements au stop énorme pour une cible plus proche » (6 perdants) et proposait la taille à risque
constant ; la cause qui les relie est en fait le côté d'approche.

### 3.2 Versions 15 minutes antérieures (sources « rejeu minute par minute » du 27/11 et « rejeu de la semaine » du 29/11) : 19 perdants, −259,5 points

Ces trades viennent de la décision à la clôture 15 minutes, remplacée depuis (règle 43) ; plusieurs causes
ont déjà reçu une réponse (R1 pour les retournements contre la dernière heure, R4 pour le fixing, décision à
la minute pour les entrées loin de la borne).

| Famille | Trades | Points | Déjà traité depuis |
|---|---|---|---|
| Contre le mouvement en cours (tendance du jour, rebond depuis le plus bas, compression) | 7 | −86 | en partie R1 (retournements seulement) |
| Heure ou marché particulier (8h-9h, jour férié américain, soir sans volume, fixing) | 5 | −68 | R4 pour le fixing |
| Entrée loin de la borne ou au haut du range, stop large (décision 15 minutes) | 2 | −68,5 | décision à la minute (règle 43) |
| Milieu de range ou pivot traversé plusieurs fois | 4 | −32 | non (F2 « zone pivot » supprimé le 29/11) |
| Clôture à peine au-delà du bord, stop court | 1 | −5 | F1 (version filtrée seulement) |
| **Total** | **19** | **−259,5** | |

Journal entier : 49 perdants, −705,5 points.

## 4. Défauts de l'outil de rejeu

Références : `scripts/rejeu_fce1.py` tel que dans le dépôt le 01/12 (non modifié).

### D1. Le retournement ne vérifie pas d'où vient le prix (défaut de détection probable)

Texte de la règle (docstring, lignes 14-16) : « Put sur retournement : la bougie 15m **monte jusqu'à** une zone
(plus haut >= bas de zone) et clôture SOUS la zone. Call sur retournement : le plus bas **descend jusqu'à** une
zone [...] et clôture AU-DESSUS. Stop 2 points au-delà de l'extrême de la bougie. » Code (lignes 185 et
194-197) :

```python
h, l, c = max(x.High for x in win), min(x.Low for x in win), r.Close          # 185 : fenêtre de 15 minutes
if h >= lo and c < lo and (not minute or (pc is not None and pc >= lo)):     # 194 : put « rejet »
    cands.append(("put", h + MARGIN, f"rejet de {lo:g}-{hi:g} (plus haut {h:g})", "ret", (lo, hi)))
if l <= hi and c > hi and (not minute or (pc is not None and pc <= hi)):     # 196 : call « rebond »
    cands.append(("call", l - MARGIN, f"rebond sur {lo:g}-{hi:g} (plus bas {l:g})", "ret", (lo, hi)))
```

Rien ne vérifie que la bougie glissante est **montée** jusqu'à la zone (pour un put) ou **descendue** jusqu'à
elle (pour un call). Une fenêtre qui commence au-dessus de la zone et la traverse vers le bas remplit
`h >= lo and c < lo` : elle est appelée « rejet » alors que c'est une cassure qui n'a pas encore fait ses
3 points, et le stop `h + MARGIN` est posé au sommet d'où le prix est parti.

- **Cas du 01/12 9h33** : fenêtre 9h18-9h32, première clôture 8 203 au-dessus de la zone 8 175-8 178, 13
  clôtures sur 14 au-dessus, clôture de décision 8 172,5 (2,5 points sous le bas). Résultat : « rejet de
  8 175-8 178 (plus haut 8 204,5) », stop 8 206,5 (34 points), cible 8 156 (16,5). **Ce n'est pas la règle
  voulue au sens du texte** (« monte jusqu'à ») : le prix n'est jamais monté vers la zone, il l'a traversée.
  Le stop de 34 points, lui, découle bien de la règle écrite (2 points au-delà de l'extrême de la bougie) une
  fois le signal accepté ; le défaut est la détection, pas le calcul du stop.
- **Discontinuité qui le confirme** : sur la même traversée, une clôture à 3 points sous le bord donne une
  cassure (ligne 200, stop `hi + 2`, ici 8 180, soit 8 points) ; à 2,5 points, un « rejet » au stop de 34
  points. La ligne 240 (`sig = cands[-1]`) fait gagner la cassure quand les deux existent, ce qui montre que
  l'intention est bien de traiter un franchissement franc comme une cassure.
- **Portée** : 9 des 15 retournements perdants de la version présentée sont des traversées (famille A, −206,5).
  Le même code sert la base 15 minutes (ligne 187) : une bougie 15m rouge qui ouvre au-dessus d'une zone et
  clôture dessous est aussi un « rejet ».
- **Non mesuré** : combien de retournements **gagnants** sont aussi des traversées. Le compter, c'est mesurer
  une variante (règle 29).

### D2. Borne à un seul prix : une clôture exactement sur le niveau compte des deux côtés (mineur)

Lignes 198-201 : `pc <= hi` (call) et `pc >= lo` (put), égalités comprises. Quand la zone est un seul prix
(`lo == hi`, cas de 8 199), une minute qui clôture exactement sur le niveau compte comme « au-dessus » pour la
cassure baissière. Le 30/11 à 8h31, le prix était sous 8 199 depuis 8h04 ; la clôture de 8h29 vaut 8 199 et la
fenêtre 8h16-8h30 a pour plus haut 8 199 : le contact par en dessous devient une « cassure de 8 199 vers le
bas » (1 perdant, −6). Ici le stop aurait été presque le même pour un rejet (8 201) ; l'effet est surtout un
libellé faux, qui fausse ensuite la lecture des causes du journal. Le texte « clôture précédente <= haut de
zone » le permet ; c'est une ambiguïté de la règle écrite plus qu'un bogue.

### D3. Exclusions de la règle 35 absentes du rejeu (écart avec le texte, pas avec la fiche du test 16)

La règle 35 exclut pour une entrée 15h30-15h45 et 15 minutes avant et après une annonce ; la règle 37 (d)
garde ces exclusions pour les tableaux. Le rejeu, qui « fait foi » (règle 42), ne les applique dans aucune
version minute : F4 (15 minutes **avant** une annonce seulement) n'existe que dans la version filtrée
(lignes 249-254). La fiche du test 16 ne les prévoit pas non plus : ce n'est donc pas un bogue au regard du
test 16, mais les tableaux et le rejeu ne suivent pas la même règle. Aucun des 30 perdants n'est entré entre
15h30 et 15h45 ; les heures d'annonce des séances du 17 au 27/11 ne sont pas dans le dépôt (non vérifiable).
Le put de 10h20 du 01/12 a traversé l'annonce de 11h00 (entrée 40 minutes avant, hors de toute exclusion).

### Ce qui n'est PAS un défaut (règle écrite appliquée)

- Stop de 5 à 6,5 points derrière un niveau à un seul prix (famille B) : « stop 2 points sous le bas de la
  zone » (ligne 17), appliqué.
- Cible de secours à 100-532 points (17/11 10h23 : 532 ; 25/11 17h48 : 156,5) : « les zones de plusieurs mois
  servent seulement de cible quand aucune zone du jour n'existe » (lignes 13-14 et 268-270), appliqué.
- Aucun contrôle du rapport cible / stop : la règle n'en prévoit pas (seulement « pas de trade si la cible est à
  3 points ou moins », ligne 271).
- R1 (ligne 203) prend bien la clôture d'il y a 60 minutes, ou la première clôture avant 9h00.

### D4. Journal : causes rétrospectives mêlées aux causes lisibles (qualité des données)

Plusieurs détails du journal donnent comme cause un fait postérieur à l'entrée : « étoile filante 15m de 9h00 »
(01/12 9h00, bougie close à 9h15), « marteau 15m de 9h45 » (01/12 9h33), « triangle descendant » (30/11 9h12,
sommet de 9h31). C'est utile pour comprendre, trompeur pour en tirer un filtre : une règle ne peut utiliser que
ce qui était connu à l'entrée (règle 31.9).

## 5. Les erreurs principales (lisibles avant l'entrée)

1. **Prendre une traversée pour un retournement** (9 trades, −206,5) : la fenêtre glissante venait de l'autre
   côté de la zone ; le stop se retrouve à l'autre bout du mouvement (17,5 à 34 points) pour une cible souvent
   plus proche. C'est d'abord un défaut de détection (D1).
2. **Cible plus proche que le stop, acceptée sans contrôle** (8 trades, −160,5 ; 6 recoupent l'erreur 1) :
   les deux distances sont connues à l'entrée. Ce n'est contraire à aucune règle écrite.
3. **Stop posé dans la zone de stops écrite la veille, ou entrée dedans** (3 trades sur les 6 des 30/11 et
   01/12, les seules séances où ces zones sont écrites : 30/11 8h31 stop 8 201 ; 01/12 10h20 stop 8 210,5 ;
   01/12 9h00 entrée 8 210,5) : la carte des niveaux disait où les stops seraient chassés.
4. **Stop court sur un niveau à un seul prix, juste avant l'ouverture du cash** (2 trades, −13 : 30/11 8h31 et
   01/12 8h38, stops pris entre 8h57 et 9h01). Deux cas seulement : à surveiller, rien à conclure.
5. **Insister sur une borne aimant** (11 trades avec 5 franchissements ou plus avant l'entrée, −160 ; 8 199 le
   01/12 franchie 10 fois avant le put de 10h20). La piste voisine « deux tentatives au plus par zone et par
   jour » a été rejouée et **rejetée** le 29/11 (règle 51) : elle n'est pas reproposée.

Zones IOFSC connues à l'entrée : il y a une zone de sens opposé entre l'entrée et la cible sur presque chaque
trade (les 6 des 30/11 et 01/12, par exemple) ; elles ne distinguent donc rien sans compter les gagnants.
Trois cas sont parlants à titre d'illustration : 01/12 10h20 (cible 8 178 derrière la zone verte fraîche
8 179,5-8 184,5, plus bas 8 181,5 dedans), 01/12 9h33 (entrée posée sur trois zones vertes), 27/11 14h09
(call entré à l'intérieur de deux zones rouges 8 139-8 141,5). Pas de proposition de filtre IOFSC.

## 6. Évolutions proposées (classées)

Rien n'est appliqué. Les effets cités sur les perdants sont **qualitatifs** : les gagnants qu'une évolution
retirerait ne sont pas comptés.

### 6.1 Correctifs d'outillage (l'outil ne fait pas ce que le texte dit, ou affichage seulement)

| Rang | Correctif | Code concerné | Illustration sur les perdants |
|---|---|---|---|
| 1 | **D1 : exiger le côté d'approche pour un retournement.** Proposition fidèle au mot « monte jusqu'à » : le put « rejet » exige que la bougie glissante ait ouvert au plus au haut de la zone (`win[0].Open <= hi`), le call « rebond » qu'elle ait ouvert au moins au bas (`win[0].Open >= lo`) ; en 15 minutes, l'ouverture de la bougie 15m. Variante plus stricte : aucune clôture de la fenêtre de l'autre côté de la zone. Une traversée de moins de 3 points ne donne alors aucun signal ; à 3 points, la cassure existante s'applique. | lignes 185-187 et 194-197 | les 9 perdants de la famille A (−206,5) ne seraient plus des retournements, d'après la première clôture de leur fenêtre ; le 01/12 10h20 (première clôture de la fenêtre 8 196,5, sous 8 199 ; fausse reprise) resterait un rejet avec la version fidèle, pas avec la version stricte. Relecture faite sur la première clôture de chaque fenêtre, pas sur son ouverture. |
| 2 | **Affichage à l'entrée, sans filtre** : distance du stop, distance de la cible, rapport, côté d'approche, nombre de franchissements de la borne dans la séance, stop dans la zone de stops écrite (oui ou non). Ne change aucun trade. | lignes 276-280 (ligne « ACHAT ») | aurait montré à 9h33 le 01/12 : « stop 34, cible 16,5, traversée, borne 8 175 franchie 0 fois ». |
| 3 | **D2 : borne à un seul prix**, préciser par écrit si une clôture exactement sur le niveau compte « de l'autre côté » ; sinon exiger `pc > lo` / `pc < hi` quand `lo == hi`. | lignes 198-201 | 30/11 8h31 : libellé « cassure » remplacé par « rejet » (stop presque identique). |
| 4 | **D4 : journal** : ajouter des colonnes « signal », « côté d'approche », « stop », « cible », « lisible avant l'entrée », « connu après » ; ne citer comme cause que ce qui était connu à l'entrée. | format de `data/journal_perdants_fce1.csv` | 01/12 9h00 : l'étoile filante 15m passerait en « connu après ». |
| 5 | **D3 : aligner tableaux et rejeu** sur les exclusions de la règle 35 (15h30-15h45, annonces après 9h15), ou écrire que le rejeu ne les applique pas. Décision de texte. | lignes 190 et 249-254 | aucun des 30 perdants concerné. |

**Attention pour le correctif 1** : il change les trades de cinq versions jugées du test 16 en cours de suivi.
Même si c'est une correction d'outillage au sens de la règle 29 (elle ne consomme pas le test du mois), les
règles 45 et 49 disent « plus aucun changement jusqu'au verdict ». Il faut donc une décision écrite de
l'utilisateur sur (a) le sens voulu du texte (« monte jusqu'à » : côté d'approche exigé ou non) et (b) la façon
de l'appliquer (par exemple : correction à partir de la date de la décision, trades antérieurs gardés et
marqués « ancienne détection », sans recalcul du passé). À décider un dimanche.

### 6.2 Nouvelles règles possibles : **nouveau test (règle 29)**, à décider un dimanche, jamais calculées ici

| Rang | Proposition | Lien avec ce qui existe | Illustration qualitative |
|---|---|---|---|
| 1 | **Rapport cible / stop minimum** (par exemple pas d'entrée si la cible est plus proche que le stop). | Différente de R3 (stop de plus de 20 points), rejouée et écartée le 29/11 ; la taille à risque constant (partie C) ne change pas les signaux. | 8 perdants ont une cible plus proche que le stop (−160,5), dont 01/12 9h33 (16,5 contre 34). Si le correctif 1 est adopté, la plupart disparaissent déjà : à revoir après lui. |
| 2 | **Stop hors de la zone de stops écrite la veille** (stop au-delà de la fin de la zone, taille réduite d'autant), et pas d'entrée dans cette zone. | Proche de la piste C.1(b) des candidats (« stop derrière la structure des 15 dernières minutes, taille ajustée »), jamais calculée. N'est applicable qu'aux séances dont la carte contient une zone de stops (depuis le 30/11). | 30/11 8h31 (stop 8 201 dans « au-dessus de 8 200 »), 01/12 10h20 (stop 8 210,5 au bord de la zone 8 210,5-8 225), 01/12 9h00 (entrée à 8 210,5). 3 trades : échantillon minuscule. |
| 3 | **Pas d'entrée à la minute de 9h00** (retour à la règle 35 d'origine pour la seule enchère d'ouverture). | La règle 37 a réadmis 9h00 (signalée). | 01/12 9h00 (−14,5). 1 trade. |
| 4 | **Mouvement déjà fait** : pas de retournement dans le sens d'un mouvement de plus de N points en 30 minutes, près de l'extrême du jour. | R7a (extrême du jour) existe pour les cassures, en version d'information seulement ; l'étendre aux retournements serait nouveau. | 01/12 9h33 (−47 en 31 minutes, 1 point du plus bas). 1 trade, et le correctif 1 le traite déjà. |

Non reproposées (déjà rejetées le 29/11, règle 51) : R1 étendue aux cassures (6 perdants de ce type ici,
−83,5) et deux tentatives au plus par zone et par jour (lien avec les bornes aimants).

### Ordre conseillé

1. Décider du sens de « monte jusqu'à » et du correctif D1 (outillage, mais touche le test 16) : c'est la cause
   mécanique la plus lourde, et elle fausse la lecture des autres causes.
2. Ajouter l'affichage à l'entrée et les colonnes du journal (outillage, aucun trade changé) : les prochaines
   revues pourront séparer ce qui était lisible de ce qui est su après.
3. Seulement ensuite, et un dimanche : choisir au plus un nouveau test (rapport cible / stop, ou stop hors de
   la zone de stops), écrit et figé avant tout calcul, suivi en avant à côté du test 16.
