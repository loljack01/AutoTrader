# Analyse FCE1 du 07/12/2026 (lundi)

Lecture après coup (règle 37) : pas un signal, pas un ordre. Aucune stratégie en argent réel (règle 70).
Équivalent cash : écart du dernier jour connu (04/12, même minute) : cash ≈ FCE1 − 8,5.

## Niveaux du jour (fixés le 05/12 à 07h16)

| Zone FCE1 | ≈ cash | Rôle | Zone de stops probable |
|---|---|---|---|
| 8 402-8 412 | 8 393,5-8 403,5 | résistance forte | au-dessus de 8 413-8 415 |
| 8 386,5-8 396 | 8 378-8 387,5 | résistance | au-dessus de 8 397-8 399 |
| 8 365-8 376 | 8 356,5-8 367,5 | pivot | aucune |
| 8 343-8 351 | 8 334,5-8 342,5 | support | sous 8 342 et 8 340 |
| 8 331-8 336 | 8 322,5-8 327,5 | support fort | sous 8 330 et 8 328 |

## Mise à jour de 8h26

Données : 1 appel 1m (27 minutes), double contrôle **CONCORDE**. Dernier échange du 04/12 : 8 349 (21h59) ;
règlement 8 356. Ouverture 8 340,5 (−8,5 sous le dernier échange, −15,5 sous le règlement).

| Heure | De → à | Points | Ce qui s'est passé |
|---|---|---|---|
| 8h00 | 8 340,5 → 8 336 → 8 352 | −4,5 / +16 | ouverture en baisse, touche le haut du support fort 8 331-8 336, rebond jusque dans la zone 8 343-8 351 (143 lots) |
| 8h03 | 8 353,5 | | plus haut : 2,5 points au-dessus de la zone 8 343-8 351, puis rejet |
| 8h04-8h26 | 8 353,5 → 8 338,5 → 8 344 | −15 / +5,5 | retour sous la zone, glissement lent, échanges très faibles (1 à 16 lots par minute après 8h10) |

Rejeu minute + R1 + R4 (fait foi) : **put à 8h15 à 8 342** (rejet de 8 343-8 351, plus haut 8 353,5), stop 8 355,5,
cible 8 336 ; lisible à l'entrée : stop 13,5 pour une cible de 6 (rapport 0,44), entrée **dans la zone de stops de la
veille 8 340-8 342**. **Ouvert** à 8h26 (8 344 : −2 brut). Même trade dans la base, la minute et minute + R1 ; filtrée
sans trade (F4 non appliqué : annonces non fournies à l'heure du rejeu).

## Mise à jour de 8h41

Données : 1 appel 1m (60 barres), double contrôle **CONCORDE** (plus haut 8 356,5 à 8h41, plus bas 8 336 à 8h00).

| Heure | De → à | Points | Ce qui s'est passé |
|---|---|---|---|
| 8h22 | 8 338,5 | | creux au-dessus du support fort 8 331-8 336 (deuxième appui après 8 336 à 8h00) |
| 8h22-8h41 | 8 338,5 → 8 356,5 | +18 | remontée, retour dans puis au-dessus de la zone 8 343-8 351, au-dessus du règlement 8 356 ; grande bougie 15m verte à 8h30 (corps 12) |

Rejeu minute + R1 + R4 : **put de 8h15 stoppé à 8h40 à 8 355,5 : −13,5 brut, −14,5 net**. Ajouté au journal des perdants
(« vente dans la zone de stops de la veille, stop large pour une cible proche »). Constat : la version d'information
zonestops (pas d'entrée dans une zone de stops de la veille) n'a pris aucun trade (0) ; règle 55, sans verdict.

## Pourquoi le put de 8h15 a perdu (expert)

*Lecture après coup d'un trade déjà enregistré : jamais un signal, jamais un ordre. Aucune stratégie en argent réel
(règle 70). Aucune zone LuxAlgo (règle 62). Aucune règle ni variante nouvelle calculée (règle 29).* Données : cache 1m
8h00-8h41, double contrôle **CONCORDE** ; rejeu minute + R1 + R4 relancé sans `--suivi` : même trade, même perte. Le volume
est comparé à la médiane du même créneau sur 57 séances du cache (règle 31).

### 1. Ce que montrait le graphique avant 8h15

- **Vendredi soir** : baisse jusqu'à **8 334,5 à 21h25**, premier appui sur le support fort 8 331-8 336, puis remontée à
  8 353,5 (21h59). Dernier échange 8 349, **règlement 8 356** (prix officiel de la veille, qui sert de référence).
- **Ouverture en écart** (« gap » : saut de prix entre deux séances) à **8 340,5**, 15,5 points sous le règlement. Cohérent
  avec l'attente d'avant-ouverture (CNBC, live du 06/12 : CAC attendu −0,41 %, DAX −0,79 % ; titre seulement) et les
  futures US en baisse.
- **Minute de 8h00** : le prix ouvre déjà **sous 8 342 et 8 340**, donc dans la zone où dormaient les stops des acheteurs
  (ordres de vente automatiques) ; il descend à **8 336**, le haut du support fort, puis clôture à **8 352 (+16)** sur 143
  lots (normal pour 8h00 : médiane 198). C'est un **balayage** : le prix va chercher les stops, les consomme et repart.
  Deuxième appui sur le support fort en 11 heures.
- **8h03** : plus haut 8 353,5, à 2,5 points au-dessus de la zone 8 343-8 351, **au même prix que vendredi 21h59** et
  sous le règlement 8 356 (écart non comblé). Rejet, étoile filante sur la bougie 15m de 8h00 (longue mèche haute de
  11,5 points, signe de rejet), mais avec une mèche basse de 4,5 points posée sur le support fort.
- **8h04-8h15** : glissement de 8 353,5 à 8 342 **sans nouveau creux** sous 8 336. Volume de 8h10-8h20 : **84 lots contre
  une médiane de 174, 2e rang sur 57 séances** : faible au sens de la règle 31. La minute d'entrée (8h15) a 1 lot.
- **Pour le put** : rejet visible de la zone, étoile filante, prix sous le VWAP (8 346,3 ; prix moyen pondéré par le
  volume) et sous la moyenne EMA20 15m (8 354,4), futures US en baisse. **Contre** : tout ce qui suit.

### 2. Pourquoi il a perdu, cause par cause

**Visible avant l'entrée** (ligne « lisible à l'entrée » du rejeu, barres 1m, carte du 05/12) :

1. **Un pari déséquilibré** : cible 6 points, stop 13,5 (rapport 0,44). Avec 1 point de frais, il fallait gagner environ
   3 fois sur 4 (5 nets gagnés contre 14,5 perdus) pour être à zéro.
2. **La cible était le support qui venait de tenir deux fois** (8 334,5 vendredi 21h25, 8 336 à 8h00). Viser 8 336,
   c'est demander au prix de retourner exactement là où les acheteurs avaient répondu fort.
3. **Vente dans une zone de stops déjà vidée** : les stops sous 8 342 et 8 340 avaient été déclenchés à l'ouverture.
   Le « carburant » d'une baisse rapide (les ventes forcées) était consommé ; vendre à 8 342, c'était vendre au bas du
   mouvement, entre la zone vidée et le support fort.
4. **Une baisse sans vendeurs** : le glissement vers l'entrée se fait au 2e rang de volume le plus bas ; selon la règle
   31, le volume n'a pas confirmé le rejet. Avant 9h00 (cash fermé), quelques lots suffisent à déplacer le prix.
5. **Clôture à peine sortie de la zone** : 8 342, 1 point sous le bord 8 343.
6. **Stop placé 0,5 point sous le règlement** : 8 355,5 contre 8 356. Un simple comblement de l'écart d'ouverture (retour au
   prix de la veille, mouvement classique non mesuré ici) suffisait à le toucher.

**Su seulement après l'entrée** :

7. **8h22 : creux 8 338,5**, plus haut que 8 336 (creux montant). La cible est manquée de 2,5 points.
8. **8h25-8h41 : remontée de 18 points**, retour dans la zone 8 343-8 351 puis au-dessus ; trou de cotation haussier en
   5m à 8h35 (8 349,5-8 353 ; zone sautée sans échange) ; grande bougie 15m verte de 8h30 (corps 12). Volume de 8h16-8h40 :
   310 lots, 19e rang : pas d'achat massif, plutôt l'absence de vendeurs. Stop touché à 8h40 (12 lots), plus haut 8 356,5 à
   8h41 : **l'écart avec le règlement est comblé à 0,5 point près**.
9. **Actualités** : aucune information trouvée dont l'heure concorde avec la remontée de 8h22-8h40 : **cause non vérifiée**.
   L'attente d'avant-ouverture (CNBC) explique l'écart de 8h00, pas la remontée ; Trump (forte baisse des taux), la Fed du
   mercredi 09/12 et le VIX à 21,7 restent du contexte sans heure concordante.

**Constat** : la carte a joué au point près (8 336 a tenu, 8 353,5-8 356 a plafonné). La perte vient de **l'endroit**
de l'entrée (bas du mouvement, zone de stops déjà vidée, 6 points au-dessus d'un support qui venait de tenir), du
**rapport** cible/stop et d'une **heure** peu échangée. Aucune de ces causes n'est apparue après l'entrée.

### 3. Lien avec les perdants semblables du journal

- **Put du 04/12 à 9h23 (P8)** : le jumeau. Vente juste au-dessus d'un support déjà touché (3,5 points), cible plus proche que
  le stop (rapport 0,28), entrée dans la zone de stops des acheteurs 8 360-8 364, volume effondré, puis creux montants et
  stop : −13,5 brut aussi. Même description au journal : « vente juste au-dessus d'un support, cible plus proche que le stop ».
- **Entrées dans une zone de stops de la veille** : P2 (01/12 9h00), P9 (04/12 12h53) au journal ; P5, P8, P10 d'après la
  vérification du 06/12. Le put de 8h15 est le 6e cas depuis le 01/12.
- **Rapport cible/stop sous 1** : 5 des 13 perdants du suivi depuis le 01/12 (P6 0,96 ; P8 0,28 ; P11 0,85 ; P12 0,91 ;
  ce put 0,44). **Mais** des gagnants aussi : les 4 gagnants du 04/12 sont perdus par rapport1 (vérification du 06/12).
- **Avant 9h00, cash fermé** : 7 perdants de la version présentée au journal (18/11 8h16, 8h23, 8h59 ; 20/11 8h42 ; 30/11
  8h31 ; 01/12 8h38 ; ce put), souvent notés « plage 8h-9h peu échangée ». Contre-exemple : le call de 8h33 le 02/12 (+17).

### 4. Ce qui l'aurait évité, déjà suivi, et pistes gardées pour janvier (constats)

- **zonestops** (règle 65 B, information) : **0 trade aujourd'hui**, elle évite le put. Au 06/12, elle évitait déjà P5,
  P8, P9 et P10 sans trade ajouté, mais perdait G10 et G12, deux ventes elles aussi entrées en zone de stops.
- **remed** (règle 67, information) : **0 trade**. À la lecture de ses définitions (pas un calcul), l'entrée échoue au moins
  au rapport cible/stop (0,44 < 1) et à la clôture à 2 points au-delà du bord (1 point seulement). rapport1 et f1minute
  seules ne sont plus suivies depuis le 07/12 (règle 71). remed ne prenait qu'un trade le 04/12 : c'est presque ne pas trader.
- **Filtrée** (version jugée, 15 minutes) : aucun trade ; F4 (annonces) non appliqué.
- **Ne l'évitent pas** (rejeu de ce matin) : base, minute, minute + R1, R7c, R7b, aimant, lente, r1annonce, bornes, milieu,
  stopzone, cassestops, interieur, attente, plusieursmois, r1lente, origine, rebondmeche, **plafond** (la zone de stops fusionnée
  est sous la zone : le stop du put ne bouge pas) et **volsec** (elle exige un volume qui sèche : il séchait, et le trade a perdu).
- **Pistes de janvier (règle 69, audit du 04/12)** : C2 (réentrée après un gain), C3, C4, C6, C9 ne s'appliquent pas (premier
  trade du jour, borne franchie une fois, aucun sommet confirmé dépassé) ; C5 (indicateurs 15m) **non calculé**. Les idées que
  ce trade ajoute (balayage de la zone de stops à l'ouverture, stop collé au règlement d'un écart non comblé, entrées avant
  9h00) sont des **constats** : les calculer serait un nouveau test, à décider un dimanche, pas avant janvier.
- **Aucune promotion** (règles 55 et 71) : zonestops reste en information ; la règle de promotion se juge à son 30e trade.
  La version présentée reste minute + R1 + R4.

Source actualités : [CNBC, live du 06/12/2026](https://www.cnbc.com/2026/12/06/stock-market-today-live-updates.html)
(titre et extrait seulement).
