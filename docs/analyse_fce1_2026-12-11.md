# Analyse FCE1 du 11/12/2026

Lecture après coup, sans argent : ni signal, ni ordre (règles 29 et 70).

## 08h13 : ouverture (/analyse-fce1)

Données : 1 appel get-ohlcv 1m (2000 barres jusqu'à 08:13), 1 appel get-news. Double contrôle : CONCORDE
(plus haut 8190 à 08:00, plus bas 8166.5 à 08:08, VWAP 8177.4).

### Actualités (règle 68)
- 10/12 18h03, Reuters : « L'Europe finit en nette baisse, Wall Street souffre après la Fed » (titre seulement).
- 10/12 19h31, AFP : « La Bourse de Paris flanche après la Fed » (titre seulement).
- 11/12 07h50, Reuters : « L'Europe vue dans le rouge après de nouvelles turbulences dans l'IA » (titre seulement) ;
  l'heure précède le trou d'ouverture de 8h00 (8224 -> 8189), cause non vérifiée dans le détail.

### Journée réelle (à 08h13)
- Dernier cours du 10/12 à 21h59 : 8224. Ouverture 8189 (trou baissier de 35 pts, sous le support 8200-8219.5 et
  sous sa zone de stops 8195-8199 : stops des acheteurs déclenchés dans le trou, zone non reprise).
- 08:00 : bougie 1m de 452 lots (plus gros volume), 8190 -> 8180.5 ; 08:00-08:08 : 8190 -> 8166.5 (-23.5).
- 08:05 : entrée dans la zone 8148.5-8175 (support fort, niveau 8160) ; trou 5m baissier 8171-8174.
- 08:06-08:13 : petit range 8166.5-8171, creux égaux 8166.5 (08:08, 08:09). Dernier 8168.5.
- Bougie 15m de 08:00 en cours : RSI 15, 79 pts sous la moyenne exponentielle 20 (8247.4), VWAP 8177.4.
- Équivalent cash : écart du 10/12 (FCE1 - 4) faute de mesure du jour ; 8168.5 ≈ 8164.5 cash.

### Rejeu causal (08:13)
Aucune entrée possible avant la clôture de 8h15 : 0 trade pour toutes les versions, V2 comprise.
Ordres limites de la règle 77 (information) : call 8197 annulé de fait (le prix est sous la zone 8195-8199),
call 8144.5 (zone de stops 8142-8147, stop 8139, cible 8175) en attente ; puts 8269.5 et 8244.5 loin du prix.

## 10h24 : mise à jour (/analyse-fce1)

Données : 1 appel get-ohlcv 1m jusqu'à 10:24 (ingéré dans le cache). Double contrôle : CONCORDE (plus haut 8190
à 08:00, plus bas 8089 à 10:06, VWAP 8131.2). Dernier 8100.5 (≈ 8096.5 cash avec l'écart du 10/12).
Actualité : CAC cash vers 8130 (-1.5 %) à 09h11 (finanzen.at, vérifiée) ; repli attribué à la Fed et aux craintes
sur l'IA (titres de la veille).

| Heure | De -> à | Points | Fait |
|---|---|---|---|
| 08:00-08:14 | 8190 -> 8166 | -24 | trou d'ouverture prolongé, entrée dans 8148.5-8175 |
| 08:20-09:01 | 8179.5 -> 8126.5 | -53 | sommets descendants, cassure de 8148.5 et de la zone de stops 8142-8147 à l'ouverture du cash (891 lots à 09:00) |
| 09:05-09:26 | 8144 -> 8111.5 | -32.5 | retest raté sous 8142-8147 (sommets 8143.5 et 8144), trou 5m 8128.5-8131.5 |
| 09:38-10:06 | 8135 -> 8089 | -46 | sommet descendant, trous 5m et 15m baissiers 8106-8117.5 |
| 10:06-10:19 | 8089 -> 8111.5 | +22.5 | rebond sous le trou 8106-8117.5, puis retour à 8100.5 |

Structure : sommets 15m descendants (8179.5, 8151.5, 8144, 8135, 8111.5), RSI 15m 11 à 14, marteau de 09:00
(mèche basse 14 pts, 4363 lots, 11.7x) aussitôt effacé. Zone de stops 8142-8147 balayée à 09:00, jamais reprise.

Rejeu causal (fait foi) :
- Présentée minute + R1 + R4 : 1 trade, put 09:00 à 8146 (rejet de 8148.5-8175, stop 8169.5, cible 8141 à 5 pts,
  rapport 0.21), sortie à 8141 la même minute : +4 net (+0.17R). Calls 08:18 et 08:24 bloqués par R1 (le marché
  est ensuite descendu de 53 pts).
- V2 : 0 trade (put de 09:00 bloqué : zone de stops 8142-8147 non balayée et reprise).
- Zonestops : 0 trade ; lente : call 08:27 à 8178 stoppé à 8146.5 (-32.5), put 09:01 à 8134.5 (+5) : -27.5.
- Limitestops (information) : call 8144.5 rempli à 09:00, stoppé à 8139 (-6.5).
- Occasion non détectée : de 09:01 à 10:06, -57 pts sans aucun niveau du jour sous 8148.5 (la carte de la veille
  s'arrêtait à 8148.5-8175) ; aucune entrée possible.

## 11h57 : mise à jour (/analyse-fce1)

Données : 1 appel get-ohlcv 1m jusqu'à 11:57 (ingéré). Double contrôle : CONCORDE (plus haut 8190 à 08:00, plus bas
8089 à 10:06, VWAP 8128.2). Dernier 8152 (≈ 8148 cash, écart du 10/12). Cause du rebond non vérifiée (aucune
actualité datée du jour trouvée).

| Heure | De -> à | Points | Fait |
|---|---|---|---|
| 10:06-10:45 | 8089 -> 8111.5 -> 8091 -> 8092.5 | 0 | triple creux 8089 / 8091 / 8092.5, étoiles filantes 15m sous le trou 8106-8117.5 |
| 10:45-11:26 | 8092.5 -> 8147.5 | +55 | trois bougies 15m vertes, trous haussiers 8109.5-8121 et 8124-8136.5, retour au-dessus de la VWAP vers 11:00 |
| 11:26-11:30 | 8147.5 -> 8137 | -10.5 | rejet sous 8148.5 (bas de la zone 8148.5-8175) |
| 11:30-11:50 | 8137 -> 8162 | +25 | reprise de 8148.5 à 11:34 (zone de stops 8142-8147 balayée à 09:00 puis reprise), trou baissier 8151.5-8162.5 de 08:45 comblé jusqu'à 8162 |
| 11:50-11:57 | 8162 -> 8152 | -10 | étoile filante 15m de 11:45 au bord haut du trou comblé |

Rejeu causal : inchangé depuis 10h24 (présentée : put 09:00 +4 ; V2 : 0 ; zonestops : 0 ; lente : -27.5 ;
limitestops : -6.5). Le retour dans 8148.5-8175 par le bas à 11:34 n'est ni un rebond ni une cassure pour le rejeu
(pas d'entrée). Occasion non prise : rebond de +73 pts depuis 8089, sans niveau du jour sous 8148.5.

## Journal de l'expert (décision de l'utilisateur du 11/12/2026)

Les scénarios de l'expert en analyse graphique (lecture discrétionnaire sans les règles du projet) sont notés dans
`data/journal_expert_fce1.csv` : heure de lecture, données utilisées, scénario, sens (call, put, range),
privilégié ou non, probabilité subjective, déclencheur, entrée, invalidation, objectifs. C'est un constat :
aucun résultat n'est calculé. Mesurer ces scénarios serait un nouveau test (règle 29, décision un dimanche).

## 16h48 : puts et calls du jour avec leurs indicateurs (demande de l'utilisateur)

Rejeu causal jusqu'à 16:48 (cache ingéré, double contrôle CONCORDE : plus haut 8197.5 à 16:41, plus bas 8089 à 10:06,
VWAP 8145.2). Version présentée : put 09:00 +4 (+0.17R) ; call 12:51 à 8176.5 stoppé à 8157 à 16:06 (-20.5, -1.05R,
ajouté au journal des perdants) ; call 16:31 à 8181.5 (cassure de 8148.5-8175, stop 8146.5, cible 8200) OUVERT à
8192.5 à 16:48 (+10 latent). V2 : 0 trade (put 09:00 bloqué, calls 12:51, 15:27, 15:48 et 16:31 ignorés : gain
inférieur au risque, stop 8140 au-delà de la poche). Zonestops : 2 trades (-20.5 et +10 latent). Lente : 4 trades
(-32.5, +5, -20.5, +10 latent). Limitestops : -6.5.

## 17h00 : puts et calls de l'expert et comparaison avec nos versions (demande de l'utilisateur)

Lecture après coup de l'expert (sans les règles du projet), vérifiée dans les barres 1m :
- Seul ordre conforme à sa lecture en direct de 09:02 : PUT à 8135 à 09:38 (déclencheur : clôture 5m de 09:20
  à 8118, sous 8122 ; entrée à la borne basse de sa zone 8135-8142, touchée une seule fois à 09:38, exécution
  incertaine ; stop dur 8152, jamais menacé, plus haut 8135 jusqu'à 10:01) ; 8118 touché à 09:44, 8100 à 10:01 :
  +35 pts théoriques.
- Vus seulement après coup : call 11:00 vers 8107, put 14:20 vers 8176, call 16:30 vers 8172.
- Ses scénarios privilégiés de 12:04, 12:24 et 13:47 (put) étaient faux ; il n'a pris aucun des trois plus grands
  mouvements.

Comparaison : expert +35 (1 trade, après coup pour l'exécution) ; présentée -6.5 net (put 09:00 +4, call 12:51
-20.5, call 16:31 +10 latent) ; V2 0 trade. Causes des écarts données par l'expert : niveaux de la veille
seulement (aucun niveau entre 8141 et 8090, zone 8148.5-8175 de 26.5 pts), entrée à la clôture de la minute à
09:00 au lieu d'attendre un rebond à vendre, stop 2 pts derrière l'extrême dans le bruit du range de midi, stop V2
au-delà de toute la poche donc gain inférieur au risque, une position à la fois de 12:51 à 16:06, biais d'après
coup. Aucune règle proposée (règle 29).

## 12/12 : rejeu du 11/12 avec les chandeliers japonais (règle 80, limite levée)

Séance complète (838 minutes). Version bougies : 2 trades, +9,5 nets (+0,63 R) : call 11:10 à 8116,5 (cassure de
8109,5-8113,5 sur une grande bougie verte, stop 8099 derrière la mèche, cible 8124,5 touchée à 11:15, +7) ; call 18:54 à
8221 (rebond sur 8200-8219,5, étoile du matin et grande bougie verte, stop 8210, cible 8224,5 touchée à 19:43, +2,5).
Comparaison sur la journée : présentée 4 trades −17,5 (−1,14 R) ; V2 1 trade −6,5 (−0,30 R) ; zonestops 3 trades −21,5 ;
lente 6 trades −74,5 ; niveauxjour 13 trades +7,5. Bloqués par l'absence de figure : put 09:00 (grande bougie rouge,
pas de figure de rejet ; la présentée gagne +4), call 12:51 (grande verte, pas de marteau ; la présentée perd −20,5), call
13:10 (étoile filante ; niveauxjour perd −8), cassure 18:05 non confirmée (la présentée perd −18,5).

## 12/12 : rejeu du 11/12 avec l'arbre triangle + volume + RSI + MACD (règle 81, limite levée)

Aucun triangle 15m valide le 11/12, donc aucun trade. Les sommets 15m confirmés de la séance (8194 à 12h45, 8176 à
14h15, 8184 à 15h30, 8235 à 17h30, 8225,5 à 19h30 et 19h45) ne forment pas deux sommets égaux suivis d'un creux montant ;
le plafond 8162-8164,5 de midi est fait de sommets 1m, pas de sommets 15m confirmés. Cassure de 12h45 : RSI 57, volume
0,6x (l'arbre aurait refusé pour le volume). Plancher 8208,5 (18h15 et 20h15) cassé à 21h00 sur 0,1x de volume : refusé
aussi. Échantillon 01-11/12 : 1 trade (+29, le 10/12) et 4 triangles refusés pour le volume.
