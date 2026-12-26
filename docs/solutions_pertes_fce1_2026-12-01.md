# Causes des pertes du FCE1 et solutions possibles (01/12/2026)

Demande de l'utilisateur (01/12/2026) : chercher les causes des pertes du FCE1 et diverses solutions pour y
pallier. Suite de `docs/revue_perdants_fce1_2026-12-01.md`, mise à jour après les règles 61 (correction D1
appliquée, suivi du test 16 reparti le 01/12), 62 (indicateur LuxAlgo écarté : rien n'en est lu ici) et 63
(versions d'information aimant, lente et r1annonce en suivi dès le 02/12 : non reproposées).

- **Nature : relecture de trades existants** (règle 29). Aucune règle nouvelle n'est calculée : pas de rejeu
  modifié, pas de net, pas de taux de réussite d'une variante, **pas de comptage des gagnants qu'une solution
  retirerait**. `scripts/rejeu_fce1.py` a été relancé sans `--suivi` (avec l'ancienne détection pour retrouver
  les trades enregistrés avant la règle 61). Aucun appel TradingView ni IBKR ; aucun autre fichier modifié.
- **Matériel** : `data/journal_perdants_fce1.csv` au 01/12 soir : 52 perdants, −727 points nets.
  - 31 de la version présentée (minute + R1 + R4), −419 : 24 des 7 séances du 17 au 27/11, 2 du 30/11, 5 du 01/12
    (détection corrigée).
  - 2 du 01/12 qui n'existent qu'avec l'ancienne détection (source « avant correction D1 »), −48,5.
  - 19 des versions 15 minutes antérieures, −259,5.
- **Limite** : seuls les perdants sont lus. Un trait fréquent chez eux peut l'être autant chez les gagnants. Tous
  les constats ci-dessous disent combien de trades les portent ; 31 trades de 9 séances, liés entre eux (mêmes
  bornes), ne permettent **aucune conclusion statistique**. Toute solution qui change une entrée, un stop, une
  sortie ou les niveaux est un **nouveau test (règle 29)**, à décider un dimanche ; le test de décembre est déjà
  le test 16 (candidats, partie C), et la limite a été levée le 01/12 pour les trois versions de la règle 63 :
  un test de plus en décembre demanderait une nouvelle levée explicite.

## 1. Les cinq perdants du 01/12 (détection corrigée, règle 61) : −43 points

Séance : ouverture 8 208,5, plus bas 8 171,5 (9h32), plus haut 8 243,5 (18h04). Niveaux connus la veille :
8 199 (niveau à un seul prix, zone de stops écrite « au-dessus de 8 210,5 et jusqu'à 8 225 »), pivot
8 175-8 178, 8 150-8 156, 8 117-8 122 ; zone de plusieurs mois 8 200-8 230 (cible de secours seulement).
Version présentée : 7 trades, 2 gagnants (+17, +15,5), 5 perdants, −10,5 net.

| Trade | Lisible AVANT l'entrée (ignoré par la méthode) | Su seulement APRÈS |
|---|---|---|
| **8h38 call 8 203**, cassure de 8 199, stop 8 197 (6), cible 8 230 (27) ; −7 | Stop de 6 points sur une borne à un seul prix, **22 minutes avant l'ouverture du cash** ; la borne est à 1 point du VWAP (8 198) : le prix est à l'équilibre de la séance, pas au-dessus d'une résistance tenue. Pour l'entrée : creux montants 8 187-8 191 sous la borne, volume 3 fois les 20 minutes précédentes. | Retest tenu jusqu'à 8h45, descente de 8h57 qui prend le stop, 8 218,5 à 9h01. |
| **9h00 call 8 210,5**, nouvelle cassure de 8 199, stop 8 197 (13,5), cible 8 230 (19,5) ; −14,5 | Minute de l'enchère d'ouverture du cash (exclue par la règle 35, réadmise « signalée » par la règle 37) ; entrée 11,5 points au-dessus de la borne, **au bord de la zone de stops écrite la veille** (on achète là où les stops des vendeurs servent de contrepartie) ; 3 minutes après le stop du call précédent, même borne, même sens ; borne franchie 5 fois depuis 8h00. | Étoile filante 15m de 9h00 (close à 9h15), stop à 9h21. |
| **10h11 call 8 203,5**, cassure de 8 199, stop 8 197 (6,5), cible 8 230 (26,5) ; −7,5 | **Troisième call de cassure sur 8 199 depuis 8h38, les deux premiers perdus** ; borne franchie 9 fois ; borne à 1,7 point du VWAP ; cassure contre le mouvement des 60 dernières minutes (−5,5) ; le call de 9h41 venait d'atteindre sa cible… sur cette même borne (10h09). | Sommet 8 208,5 à 10h12, retour sous 8 199 à 10h19, stop à 10h20. |
| **11h12 put 8 197**, rejet de 8 199 (plus haut 8 200), stop 8 202 (5), cible 8 178 (19) ; −6 | **12 minutes après l'annonce de 11h00** (inflation zone euro) : entrée exclue par la règle 35 (15 minutes avant et après une annonce), que le rejeu n'applique pas (défaut D3) ; borne franchie 15 fois, à 2,4 points du VWAP ; stop de 5 points ; creux montants 8 171,5 puis 8 181,5 (11h00) sous la borne. | Creux 8 188 à 11h21, range puis sortie par le haut à 12h00, stop à 12h01. |
| **13h22 put 8 196,5**, rejet de 8 199 (plus haut 8 201,5), stop 8 203,5 (7), cible 8 178 (18,5) ; −8 | Borne franchie **22 fois** ; à 1,5 point du VWAP ; le triangle de la matinée autour de 8 199 (sommets 8 218,5, 8 208,5, 8 200,5 ; creux 8 171,5, 8 181,5, 8 188) a été **rompu par le haut à 12h00** (8 211 à 12h30) : le put parie sur un retour sous une borne que le prix vient de reprendre ; volume faible. | Double creux 8 192 (13h25), remontée lente, stop à 13h39, puis +44 points jusqu'à 18h04. |

Ce qui relie les cinq : **la même borne à un seul prix, 8 199, confondue avec le VWAP de la séance** (à moins de
3 points du VWAP à chaque entrée) ; quatre stops de 5 à 7 points ; deux entrées autour de l'ouverture du cash ;
une entrée dans la fenêtre d'exclusion d'une annonce. La version d'information « aimant » (règle 63, à partir de
4 franchissements) vise 9h00, 10h11, 11h12 et 13h22 ; elle **ne couvre pas** le premier (8h38, 1 franchissement),
ni le choix d'un niveau à un seul prix, ni la proximité du VWAP, ni l'annonce.

## 2. Familles de causes

### 2.1 Version présentée : 31 perdants, −419 points

Familles exclusives, d'après le mécanisme lisible à l'entrée (traversée au sens de la règle 61 : bougie de décision
ouverte de l'autre côté de la zone) :

| Famille | Trades | Points | Statut |
|---|---|---|---|
| 1. Traversée prise pour un retournement (ancienne détection) | 7 | −144 | **corrigée par la règle 61** (et la traversée du 01/12 9h33, −35, n'existe plus) |
| 2. **Stop court (7,5 points ou moins)**, presque toujours sur un niveau à un seul prix : cassure ou rejet repris par le bruit autour de la borne | **12** | **−80,5** | ouverte ; c'est maintenant la famille la plus nombreuse (4 des 5 perdants du 01/12) |
| 3. Cassure au stop de 10 points ou plus (zone large, entrée loin de la borne) | 8 | −121,5 | ouverte |
| 4. Retournement venu du bon côté, stop de 10 points ou plus, raté | 4 | −73 | ouverte |
| **Total** | **31** | **−419** | |

Les 2 perdants « avant correction D1 » du 01/12 : 9h33 (traversée, −35) et 10h20 (rejet de 8 199 venu du bon
côté, stop 12,5, −13,5).

### 2.2 Traits transversaux des 31 (non exclusifs, lisibles avant l'entrée sauf le dernier)

| Trait | Trades | Points | Remarque |
|---|---|---|---|
| Niveau à un seul prix (pas une zone) | 17 | −180,5 | les 5 du 01/12 ; 8 214,5 le 18/11 (4 fois), 8 280,5 le 17/11 (2) |
| Borne déjà franchie 4 fois ou plus avant l'entrée | 11 | −131,5 | visé par la version « aimant » (règle 63), non reproposé |
| Borne à 3 points ou moins du VWAP de la séance | 11 | −123,5 | **nouveau constat** : les 5 du 01/12, 2 du 30/11, 2 du 23/11, 1 du 20/11, 1 du 27/11 |
| Entrée de 8h00 à 9h05 (peu échangé, enchère du cash) | 8 | −100,5 | dont les cassures à stop court du 30/11 8h31 et du 01/12 8h38, stoppées entre 8h57 et 9h01 |
| Cassure contre le mouvement des 60 dernières minutes | 7 | −91 | R1 étendue aux cassures : rejetée (règle 51), non reproposée |
| Cible plus proche que le stop | 7 | −125,5 | 5 des 7 étaient des traversées : déjà traitées par la règle 61 |
| *Après l'entrée* : écart favorable de 5 points ou plus avant le stop | 17 | −223 | 8 sont allés à +10 ou plus ; constat après coup, sert seulement à juger les idées de gestion |

Par séance : 20/11 6 perdants (−124), 18/11 5 (−64), 01/12 5 (−43), 23/11, 25/11 et 26/11 3 chacun, 17/11,
27/11 et 30/11 2 chacun.

### 2.3 Versions 15 minutes antérieures : 19 perdants, −259,5 (rappel de la revue)

Contre le mouvement en cours 7 (−86) ; heure ou marché particulier 5 (−68) ; entrée loin de la borne 2 (−68,5) ;
milieu de range ou pivot 4 (−32) ; clôture à peine au-delà du bord 1 (−5). Plusieurs de ces causes ont déjà reçu
une réponse (R1, R4, décision à la minute, règle 43).

## 3. Solutions possibles

Légende : **O** = correctif d'outillage (l'outil ou le journal ne suit pas le texte, ou affichage seul : ne compte
pas dans la limite de la règle 29, mais s'il change des trades du test 16 il demande une décision écrite comme la
règle 61) ; **T** = nouveau test (règle 29), à figer avant tout calcul et à décider un dimanche. Les illustrations
sont qualitatives ; les gagnants retirés ne sont pas comptés.

### a. Gestion du trade

| N° | Solution | Ce qu'elle vise | Illustration | Risque | Classe |
|---|---|---|---|---|---|
| a1 | **Stop au-delà de la zone de stops écrite la veille** (et pas d'entrée dans cette zone) ; taille réduite d'autant | stops posés là où les stops sont chassés | 30/11 8h31 (stop 8 201 dans « au-dessus de 8 200 »), 01/12 9h00 (entrée au bord de la zone), 01/12 11h12 et 13h22 (stops 8 202 et 8 203,5 sous la zone, prix monté à 8 211 à 12h30) | stops de 20 à 30 points : perte par perdant bien plus grande, taille plus petite ; seules les séances depuis le 30/11 ont une zone de stops écrite (3 séances) | T |
| a2 | **Stop minimal** (par exemple 10 points, ou une fraction de l'amplitude des 15 dernières minutes) avec taille ajustée au risque | famille 2 (12 trades, −80,5) | 4 perdants du 01/12 (stops 5 à 7) | perdants plus coûteux en points ; ne change rien si la borne est vraiment cassée ; proche de la piste C.1(b) des candidats, jamais calculée | T |
| a3 | Stop ramené au point d'entrée après +X points | perdants passés en gain avant le stop (17 à +5, 8 à +10) | 17/11 11h33 (+18,5 avant −6), 25/11 15h48 (+32 avant −18,5), 01/12 11h12 (+9 avant −6) | sortir de gagnants qui reviennent tester l'entrée avant de partir (non compté) | T |
| a4 | Sortie partielle (moitié) à +X points | même cible que a3 | mêmes cas | réduit le gain des gagnants qui vont à la cible | T |
| a5 | Cible minimale : pas d'entrée si la cible est plus proche que le stop | 7 trades (−125,5) | après la règle 61, il n'en reste que 2 (26/11 9h54, 27/11 13h03) | faible intérêt depuis la règle 61 | T |
| a6 | Sortie au temps (par exemple 45 minutes sans +X) | perdants longs | 17/11 11h33 (124 min), 20/11 13h42 (95), 26/11 10h27 (76) | peu de cas ; coupe des gagnants lents | T |

### b. Filtres d'entrée

| N° | Solution | Ce qu'elle vise | Illustration | Risque | Classe |
|---|---|---|---|---|---|
| b1 | **Pas d'entrée sur une borne à 3 points ou moins du VWAP de la séance** (la borne est alors l'équilibre du jour, pas une frontière) | 11 trades (−123,5) | les 5 du 01/12 ; 30/11 8h31 et 9h12 | le VWAP sert aussi de support ou de résistance réels ; idée née surtout d'une séance (5 des 11) | T |
| b2 | Pas d'entrée de 8h00 à 9h05, ou pas de cassure à stop court avant 9h00, ou pas d'entrée à la minute de 9h00 (règle 35 d'origine) | 8 trades (−100,5) | 30/11 8h31, 01/12 8h38 et 9h00 | les premières heures portent aussi des mouvements nets (non comptés) | T (sauf la minute 9h00 : voir e1) |
| b3 | Pas de retournement sur une borne que le prix vient de casser dans l'autre sens dans l'heure | rejets contre une reprise récente | 01/12 13h22 (8 199 repris à 12h00) | proche de la piste R6 (retour sur une zone qui vient de perdre), écartée le 29/11 : à présenter comme variante distincte ou à écarter | T |
| b4 | Figure en cours autour de la borne (sommets descendants et creux montants qui se resserrent) : attendre la sortie | rejets dans un triangle | 01/12 11h12 (triangle en formation : sommets 8 218,5 et 8 208,5, creux 8 171,5 et 8 181,5) | définition difficile à figer sans lecture après coup | T, faible priorité |
| b5 | Volume : afficher à l'entrée le rang du volume par rapport à la normale de son heure (règle 31, `scripts/volume_normal.py`) | lecture du volume conforme à la règle 31 (les ratios « 20 minutes précédentes » du journal ne le sont pas) | 01/12 9h00 : « 6,7 fois » mais à la minute de 9h00, normale de son heure | aucun, c'est un affichage ; le volume ne déclenche jamais un trade (règle 31.1) | O |

Non reproposées : R1 étendue aux cassures (règle 51, 7 perdants ici, −91) ; deux tentatives au plus par zone
(règle 51) ; aimant, cassure lente, R1 levé après annonce (règle 63, en suivi).

### c. Choix des niveaux de la veille

| N° | Solution | Ce qu'elle vise | Illustration | Risque | Classe |
|---|---|---|---|---|---|
| c1 | **Pas de niveau à un seul prix** : chaque niveau est une zone d'au moins N points (par exemple les bornes de la zone de stops, ou ±2 points), le stop se met derrière la zone | 17 trades (−180,5) sur des niveaux à un seul prix ; famille 2 | 8 199 le 01/12 (5 perdants), 8 214,5 le 18/11 (4) | change toutes les entrées et tous les stops de la méthode ; zones larges : famille 3 (stop large) | T |
| c2 | **Marquer « aimant » dans `niveaux_cles.csv` un niveau traversé de nombreuses fois la veille** (le 30/11 : « 8 199 testé au moins 8 fois », écrit dans la raison du niveau) et ne pas le trader | aimant connu dès 8h00, avant le premier franchissement | 01/12 8h38 et 9h00, que la version « aimant » de la règle 63 (compte du jour) ne couvre pas ou tard | un niveau très testé la veille peut céder franchement le lendemain | T |
| c3 | Toujours un niveau de chaque côté du dernier cours, à moins de X points (plus haut et plus bas de la veille, fin de la zone de stops) | séances sans niveau dans un sens | 01/12 : rien au-dessus de 8 199 sauf la zone de plusieurs mois (cible seulement) ; le plus haut du 30/11 (8 225) n'était écrit que dans le texte de la zone de stops ; après 16h40, +44 points sans signal (constat après coup) | plus de niveaux, plus de trades, plus de perdants (non comptés) ; la règle 37 (f) limite à 3 à 5 niveaux | T |
| c4 | Zone de plusieurs mois collée à un niveau du jour (8 200-8 230 contre 8 199) : la fusionner ou l'écarter pour le calcul de la cible | cibles absurdes | 01/12 : trois rebonds ignorés parce que la cible était « 8 200 à 0,5 point » (9h23, 10h28, 14h00) ; les calls de cassure visaient 8 230 (bord opposé, l'entrée étant dans la zone) | change des cibles et des signaux | T (la règle écrite est appliquée : ce n'est pas un bogue, voir D5) |

### d. Risque à l'échelle de la journée

| N° | Solution | Ce qu'elle vise | Illustration | Risque | Classe |
|---|---|---|---|---|---|
| d1 | **Pause après un perdant sur une borne** : plus d'entrée dans le même sens sur cette borne pendant 60 minutes | répétition immédiate de la même idée | 01/12 9h00 (3 minutes après le stop de 8h38, même borne, même sens), 10h11 (3e call de cassure sur 8 199) ; 18/11 : 8 214,5 quatre fois | proche de la piste « deux tentatives par zone », rejetée (règle 51) : différence à écrire (durée, même sens) ; retire des reprises réussies | T |
| d2 | Perte maximale du jour (par exemple −20 points ou 2 R) | séances qui s'enchaînent mal | 20/11 (6 perdants, −124), 18/11 (5, −64), 01/12 (5, −43) | retire les gagnants de fin de journée (non comptés) ; c'est aussi une décision de gestion du capital, à écrire avec la taille des turbos | T |
| d3 | Arrêt après N perdants consécutifs | même cible que d2 | mêmes séances | même risque | T |

### e. Outillage (défauts encore ouverts et nouveaux)

| N° | Correctif | Code ou fichier | Illustration | Classe |
|---|---|---|---|---|
| e1 | **D3 : exclusions de la règle 35 non appliquées par le rejeu** (15 minutes avant et après une annonce, 15h30-15h45, et la minute de 9h00 que la règle 37 réadmet « signalée »). Il faut décider par écrit quelle règle s'applique au rejeu ; si c'est la règle 35, le rejeu ne fait pas ce que le texte dit (comme D1). | `scripts/rejeu_fce1.py` : seule exclusion horaire ligne 207 (`"08:15" <= close_hm <= "21:30"`) ; F4 (ligne 297) seulement dans la version filtrée et seulement avant l'annonce | **01/12 11h12 (−6), entré 12 minutes après l'annonce de 11h00** ; 01/12 9h00 (−14,5, minute de 9h00) | O (change des trades du test 16 : décision écrite) |
| e2 | **D4 : journal** : colonnes « signal », « stop », « cible », « lisible avant l'entrée », « su après » ; ne citer en cause que ce qui était connu à l'entrée | `data/journal_perdants_fce1.csv` et la tâche du soir | 4 des 5 lignes du 01/12 citent un fait postérieur à l'entrée (9h00 : étoile filante close à 9h15 ; 10h11 : sommet de 10h12 ; 11h12 : creux de 11h21 ; 13h22 : creux de 13h25). Une ligne « avant D1 » du 01/12 mentionne encore l'indicateur écarté par la règle 62. | O |
| e3 | Affichage à chaque entrée : distance du stop et de la cible, franchissements de la borne dans la séance, distance de la borne au VWAP, stop dans la zone de stops (oui ou non), rang du volume de l'heure (b5) | ligne « ACHAT » du rejeu | aurait montré à 13h22 : « borne franchie 22 fois, à 1,5 point du VWAP, stop 7 » | O (aucun trade changé) |
| e4 | D2 : sur un niveau à un seul prix, une clôture exactement sur le niveau compte des deux côtés | lignes 215 et 217 (`pc <= hi`, `pc >= lo`) | 30/11 8h31 (libellé « cassure » pour un contact par en dessous) | O (libellé ; à préciser par écrit) |
| e5 | **D5 (nouveau)** : la cible prend le bord d'une zone de plusieurs mois collée au niveau du jour (8 200 à 1 point de 8 199). Ce n'est pas un bogue (la règle dit « première zone dans le sens du trade ») mais un effet de la liste des niveaux : à traiter par c4. | `target()` (ligne 135) et `zones_for()` (ligne 104) : les zones du jour et de plusieurs mois ne sont jamais fusionnées entre elles | 3 signaux ignorés le 01/12 | constat ; solution en c4 (T) |

Contrôle fait : la correction D1 de la règle 61 est conforme au texte (bougie glissante ouverte au plus au haut de
la zone pour un put, au moins au bas pour un call ; `win[0].Open` sur la même fenêtre que le plus haut et le plus
bas). Aucun autre écart entre le code et la règle écrite n'a été trouvé.

## 4. Classement par priorité (avis)

| Rang | Solution | Classe | Pourquoi |
|---|---|---|---|
| 1 | e1 (D3, exclusions de la règle 35) | O | le rejeu ne suit pas une règle écrite ; un perdant concret le 01/12 ; même traitement que D1 |
| 2 | e2 + e3 (journal et affichage à l'entrée) | O | aucun trade changé ; sépare enfin ce qui était lisible de ce qui est su après, et prépare le jugement des idées b1, c1, c2 |
| 3 | c1 (pas de niveau à un seul prix, stop derrière une vraie zone) | T | trait le plus fréquent (17 perdants) et cause de la famille 2 devenue la plus nombreuse |
| 4 | b1 (borne confondue avec le VWAP) | T | nouveau constat, 11 perdants, mais 5 d'une seule séance |
| 5 | c2 (aimant connu la veille) | T | couvre ce que la version aimant du jour (règle 63) ne voit pas encore le matin |
| 6 | d1 (pause après un perdant sur la même borne) | T | répétitions du 01/12 et du 18/11 ; à distinguer de la piste rejetée |
| 7 | a1 et a2 (stop hors de la zone de stops, stop minimal) | T | visent la famille 2 mais alourdissent chaque perte |
| 8 | b2 (8h00-9h05) | T | 8 perdants ; la minute de 9h00 relève de e1 |
| 9 | d2, d3 (risque journalier) | T | gestion du capital plutôt que méthode |
| 10 | c3, c4, a3, a4, a5, a6, b3, b4 | T | peu de cas, ou déjà largement traités par la règle 61 |

## 5. Les trois recommandations pour le 6/12

1. **Corriger D3 et le journal (e1, e2, e3), sans attendre un test.** Ce sont des corrections d'outillage : le rejeu
   n'applique pas les exclusions écrites de la règle 35 (le put du 01/12 11h12 est entré 12 minutes après une
   annonce), et le journal mêle des causes connues après l'entrée. Elles ne consomment pas la limite de la règle 29 ;
   e1 change des trades du test 16 et demande une décision écrite (même modèle que la règle 61).
2. **Si un test est ouvert, un seul : c1, des zones au lieu de niveaux à un seul prix, stop derrière la zone.**
   C'est la cause qui reste la plus fréquente après la correction D1 (17 des 31 perdants sur un niveau à un seul
   prix ; famille 2, 12 perdants à stop court) et elle agit à la source, le choix des niveaux de la veille, plutôt
   qu'en ajoutant un filtre de plus. À figer avant tout calcul et à suivre en avant à côté du test 16. Rappel : le
   test de décembre est déjà le test 16 ; ouvrir c1 en décembre demande une levée explicite de la limite.
3. **Observer avant de tester b1 et c2 grâce à l'affichage (e3).** La borne confondue avec le VWAP (11 perdants,
   dont 5 du même jour) et l'aimant connu la veille sont des idées d'une ou deux séances : les afficher à chaque
   entrée pendant le suivi permettra de les juger sur des trades nouveaux, sans les ajuster sur les séances d'où
   elles viennent.
