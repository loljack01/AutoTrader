---
name: analyse-fce1
description: Analyse intraday du FCE1 (contrat à terme CAC 40) et tableau des puts et calls après coup, selon la règle 37 de docs/regles_execution.md. À utiliser quand l'utilisateur envoie une capture du FCE1, demande « analyse le FCE1 », « fais le tableau des puts et calls », « mets à jour le fce1 jusqu'à 22h », « refais le tableau avec indicateurs, bougies, support résistance, SMC », ou « enregistre les supports et résistances ». Lecture après coup : jamais un signal, jamais un ordre.
---

# Analyse intraday du FCE1 (règle 37)

Référence : règle 37 de `docs/regles_execution.md` et le modèle `docs/analyse_fce1_2026-11-27.md`.
Tout se fait en français, avec des niveaux FCE1 ET leur équivalent CAC 40 cash.

## 0. Garde-fous (avant tout)

- **Règle 105 (26/12/2026)** : depuis le 28/12, ne plus citer filtrée, minute, minute + R1, minute + R1 + R7c, V2,
  union, zonestops + tendance, capitulation, I2, zscible, lentetv ni les versions d'information en perte (balayage,
  suiveuse, intérieur, origine, cassestops, principeA, lente, r7b, r7c, stopzone, sortie2, r1lente, règlement,
  niveauxjour, deuxième, attente, extrême, volsec, creux15, bougies, remed). Le tableau du rejeu garde la présentée
  (bornes) et zonestops ; la colonne V2 et la colonne lente sont retirées.

- C'est une **lecture après coup** : pas un ordre, pas un test (règle 29). Exception (règle 93, 16/12/2026) : sur demande
  pendant la séance, donner les entrées que déclenchent les versions suivies (rejeu causal sur les dernières données :
  heure, sens, entrée, stop, cible, signaux bloqués), comme sortie mécanique des règles, jamais comme conseil d'achat. Ne jamais
  calculer une règle nouvelle sur l'historique : ce serait un test (un par mois, décidé un dimanche).
- **Aucune stratégie en argent réel** depuis le 06/12 (règle 70 : le swing est suivi sans argent). Aucun ordre sur capture ni hors alerte.
- **Budget TradingView** (règle 34, environ 50 appels par jour) : l'analyse coûte 1 appel, 2 au plus.
  Après 21h, réutiliser les barres 15m du bilan de 22h15 (0 appel). Ne jamais créer, modifier ou
  supprimer d'alerte TradingView.
- Demande ambiguë (période, entrées autorisées, ce qu'il faut enregistrer) : poser la question avant
  de calculer.
- **LuxAlgo écarté (règle 62)** : ne pas lire, recalculer ni commenter les zones LuxAlgo, même visibles sur une capture.
- Séance du FCE1 : **8h00-22h00** (règle 35) ; 8h00-9h00 et 17h35-22h00 sont « peu échangé ».

## 1. Données exactes (jamais la capture seule)

1. `git pull origin claude/trading-environment-4w4s95`.
2. Un appel `mcp__Trading_view_premium__mcp-tv-get-ohlcv` : symbol `EURONEXT:FCE1!`, interval `1m`,
   count `2000`, format `columns` (le résultat dépasse la limite et est enregistré dans un fichier
   tool-results ; le lire avec Python, ne jamais charger les barres dans la conversation).
   Si le résultat revient dans la conversation, le réécrire tel quel dans un fichier JSON du scratchpad.
3. La capture sert seulement à vérifier : ses valeurs (dernier cours, lignes, « Bas ») doivent
   correspondre aux données. Signaler tout écart.

## 2. Double contrôle (obligatoire avant de donner un chiffre)

```
python3 -W ignore scripts/lecture_fce1_jour.py <fichier 1m> --date AAAA-MM-JJ
```

Le script sort : ouverture, plus haut et plus bas avec l'heure, bougies 15m avec RSI(14), moyenne
exponentielle 20, moyenne 50, prix moyen pondéré depuis 8h, volume rapporté aux 20 bougies
précédentes, motif de bougie, sommets et creux (zigzag 12 points et 15m), trous de cotation 15m et 5m,
gros volumes, et la ligne **DOUBLE CONTRÔLE : CONCORDE**. Si elle affiche DIFFÉRENT, chercher la cause
avant de répondre. Pour la soirée, comparer aussi les bougies 15m du bilan aux bougies recalculées
depuis le 1m (écart attendu : 0).

## 3. Ordre de la réponse

0. **Actualités qui font bouger les indices (règle 68)** : 3 à 6 lignes, chacune avec heure de Paris, source
   (Bloomberg, Reuters, Dow Jones, Trump, Fed, BCE, OPEP+…) et la mention « vérifiée » ou « titre seulement ».
   Moyens : WebSearch en mode « extended » (sans coût TradingView) et au plus 1 appel get-news (2 pour lire un
   article). Lecture de contexte : jamais un signal, un ordre ni un filtre (règle 29).
1. **La journée réelle** : règlement de la veille, ouverture, plus haut et plus bas (heures), dernier
   cours ; tableau des grands mouvements (heure, de → à, points, ce qui s'est passé). Ne donner une
   cause (annonce, actualité) que si elle est vérifiée et que son heure concorde avec le mouvement dans les
   barres ; sinon écrire « cause non vérifiée ».
2. **Figures et structure** : bornes testées (combien de fois, quand), double sommet ou creux, triangle
   et son objectif (constat après coup), balayages de liquidité, cassures et changements de
   structure, trous de cotation, dernière bougie opposée avant l'impulsion, volumes. Après 17h, signaler un **sommet (ou creux) plat touché plusieurs fois avant le fixing** suivi d'une bougie 15m opposée à fort volume (règle 66, lecture seulement : R4 bloque déjà les entrées 17h15-17h45).
3. **Le tableau** (format ci-dessous).
4. **Bilan** : trades clos brut et net, trades ouverts, ce qui a marché, ce qui a échoué, limites.
5. **Stratégies** en une ligne : aucune en argent réel (swing suivi sans argent depuis le 06/12, règle 70), principale sans argent (le bilan de
   22h15 fait foi).

## 4. Méthode du tableau

- Niveaux : ceux connus la veille dans `data/niveaux_cles.csv` (date_seance du jour) ; ne jamais
  utiliser un niveau découvert pendant la séance pour une entrée.
- Entrée (règle 43) : à la **clôture de la minute** qui franchit le niveau, après un retournement ou une
  cassure sur une borne, jugés sur une bougie glissante des 15 dernières minutes (plus de décision à la
  clôture des bougies de 15 minutes). Règle 49 : **pas de retournement contre le mouvement des 60
  dernières minutes (R1)** et **aucune entrée entre 17h15 et 17h45 (R4, fixing)** ; les occasions ainsi
  écartées sont listées avec la raison.
  Entrées dès la clôture de 8h15, y compris 8h45, 9h00 et autour des annonces du matin, mais
  **signalées** (« 9h00 », « annonce ») ; signaler aussi 15h30-15h45, 17h30-17h35 et les annonces
  après 9h15 (règles 31 et 35).
- Stop : 2 points derrière l'extrême du retournement (ou sous la borne cassée).
- Sortie : à la **première zone touchée** ; depuis l'intérieur d'une zone, à son bord opposé ; au plus
  tard à 22h00. Pas de trade si la cible est à 3 points ou moins. **1 point de frais** (écart 0,01 € du turbo CAC, parité 100 ; règle 41). Une position à
  la fois (un « renfort » est signalé, pas compté).
- **Passer en revue TOUS les creux et sommets qui touchent une borne** (creux ou sommets égaux, creux
  montants, faux passages) avant de rendre le tableau. Lire la clôture de CHAQUE bougie 15m.
- Format : lignes **ACHAT** et **VENTE** séparées, colonnes **CALL** et **PUT** côte à côte :

| Heure | Ordre | CALL | PUT | Niveau FCE1 (≈ cash) | Bougie 15m | Indicateurs | Support / résistance, figure | Lecture smart money | Résultat |
|---|---|---|---|---|---|---|---|---|---|

- **Colonnes zonestops et lente (demande de l'utilisateur du 09/12/2026)** : sous le tableau, donner aussi le tableau
  des trades du rejeu (`--detail`) avec quatre colonnes de résultat côte à côte : **Présentée** (minute + R1 + R4, fait
  foi), **V2** (règle 78, jugée, en points et en R), **zonestops** et **lente** (versions d'information des règles 65 et 63) ; « — » avec la raison quand une
  version ne prend pas le trade (zone de stops, déjà en position, cassure lente non vue) ; ligne Total pour chacune,
  puis leur cumul depuis le 01/12 (`data/suivi_test16_filtres.csv`). Affichage seulement, sans verdict (règle 55) : la
  version présentée reste le résultat.
  Ajouter les occasions ignorées ou non détectées avec la raison (cible trop proche, aucun niveau,
  heure exclue) et ce que le marché a fait ensuite.
- **Niveaux du jour en lecture (règle 100, décision de l'utilisateur du 22/12/2026)** : sous le tableau, une partie
  « Niveaux formés pendant la séance » : sommets et creux du zigzag 12 points et pivots 15m (`lecture_fce1_jour.py`),
  sommets et creux égaux, plus haut et plus bas du jour, trous de cotation ; pour chacun, l'heure de formation, les
  retours du prix dessus et ce qu'il y a fait (rebond, rejet, cassure). Donner à côté les trades des versions
  d'information qui les utilisent (bornes, règle 65 ; niveauxjour, règle 79 ; bougies, règle 80 ; arbre, règle 81).
  C'est une lecture : la version présentée n'entre toujours que sur les niveaux de la veille (règle 37).
- **Scénarios de l'analyste (règle 102)** : quand l'analyste donne des scénarios chiffrés, les enregistrer aussitôt dans
  `data/suivi_scenarios_analyste.csv` (type, déclencheur, objectifs, invalidation, heure limite, avis qualitatif) ;
  la tâche de 22h20 les évalue (`scripts/scenarios_analyste.py --evaluer JOUR`).
  Règle 103 (à partir du 23/12) : un scénario « range » doit respecter la définition de la règle 103 (bornes touchées
  2 fois, 4 touches en alternance, 45 min, largeur 1 à 3 ATR15, prix dans le tiers central, heures interdites,
  heure limite 90 min) ; la rappeler à l'analyste à chaque demande et noter « non conforme à la règle 103 » sinon.
- Équivalent cash (règle 71) : écart FCE1 - cash mesuré **à la même minute** : le soir, barre FCE1 de 17h34 contre
  la clôture du CAC cash ; en séance, les deux cours d'un même appel ou d'une même capture (jamais deux minutes
  différentes : erreur du 04/12). Sinon l'écart du dernier jour connu, en le disant.

## 5. Rejeu « comme en direct » et trades perdants (règle 42)

**Depuis le 22/12/2026 (règle 101), la version présentée est `bornes`** (règle 65, label `minute_r1_r4_bornes`) :
partout où cette section dit « minute + R1 + R4 fait foi » ou « résultat présenté », lire bornes ; minute + R1 + R4
reste affichée pour le test 16 (rejetée à 100 trades, règle 99). Perdants de bornes au journal avec la source
« rejeu bornes (version presentee, regle 101) ». Test 29 `ecartouv` (bornes + cassure par l'écart d'ouverture) :
à donner à côté, suivi à partir du 23/12. Test 30 `structure` (règle 104 : bornes + cassure du dernier
sommet après un creux plus haut, symétrique en baisse) : à donner aussi à côté, suivi à partir du 23/12 ; enregistrer
les mouvements de référence de l'utilisateur dans `data/mouvements_reference_fce1.csv`.

- Une fois les niveaux de la veille enregistrés et la séance terminée (ou à l'heure demandée), lancer le
  rejeu causal : `python3 -W ignore scripts/rejeu_fce1.py AAAA-MM-JJ` (il lit le cache 1m du FCE1! ; si la
  séance n'y est pas encore, utiliser le fichier 1m récupéré et l'ingérer d'abord dans le cache, sans appel
  TradingView de plus). Le rejeu applique les exclusions de la règle 35 (15h30-15h45, 17h30-17h35, 15 minutes autour des annonces ; 9h00 permise, règle 64) et affiche à chaque entrée ce qui est lisible. Le rejeu ne voit que les barres passées : c'est sa VERSION MINUTE + R1 + R4 qui fait
  foi (règles 43 et 49 ; base, filtrée, minute et minute + R1 seulement pour la comparaison du test 16), le tableau fait
  après coup sert d'explication. Montrer l'écart entre les deux (trades oubliés, surtout les perdants).
- Ajouter CHAQUE trade perdant de la version minute + R1 + R4 du rejeu (règle 60, source « rejeu minute + R1 + R4
  (version presentee, regle 49) ») à `data/journal_perdants_fce1.csv` (colonnes : date, source,
  heure_entree, heure_sortie, sens, entree, stop, sortie, net_points_1pt, type_de_cause, detail,
  lisible_avant_entree (la ligne « lisible a l'entree » du rejeu), connu_apres (ce qu'on n'a su qu'après ; règle 64) ;
  `csv.writer(..., lineterminator="\n")`), avec un type de cause court et réutilisable (par exemple
  « cloture a peine au-dela du bord », « trade au milieu d'une zone pivot », « vente contre une figure de
  compression haussiere », « annonce pendant le trade ») et le détail vérifié dans les données. Ne pas
  ajouter deux fois le même trade (vérifier date, source et heure d'entrée avant d'écrire).
- Test 16 (suivi en avant ; filtres F1, F4 ; F2 et F3 supprimés le 29/11 ; versions minute, minute + R1, minute + R1 + R4 et minute + R1 + R7c, `docs/test_16_filtres_en_avant_fige_2026-11-29.md`) : pour
  chaque séance à partir du 30/11, lancer `python3 -W ignore scripts/rejeu_fce1.py AAAA-MM-JJ --annonces
  HH:MM,... --suivi` (heures des annonces de forte importance du plan de 8h38 ; sans elles, F4 n'est pas
  appliqué) et donner les six résultats : **minute + R1 + R4 (résultat présenté, sans entrée 17h15-17h45)**, puis
  pour comparaison base (15 minutes), filtrée (F1, F4), minute (décision à chaque minute), minute + R1 (sans
  retournement contre la dernière heure) et minute + R1 + R7c (sans cassure au premier passage près de
  l'extrême du jour, règle 54). Le rejeu enregistre aussi sept versions d'information sans verdict
  (règle 55), plus six à partir du 02/12 (règle 63 : aimant, lente, r1annonce ; règle 65 : bornes, zonestops, milieu) et sept à partir du 03/12 (règle 66 : stopzone, cassestops, volsec, interieur, attente, plusieursmois, r1lente ) et huit à partir du 04/12 (règle 67 : rapport1, origine, plafond, f1minute, pause, r1premier, rebondmeche, remed ; `--detail` affiche leurs trades) : les citer seulement dans un classement, jamais comme résultat. Règle 71 : depuis le 07/12, R1 + R7, R7a, R7b, R1 + R4 + R7, R7a, pause, rapport1, r1premier et f1minute ne sont plus suivies ; une version d'information est promue en version jugée à son 30e trade si elle fait plus de 30 points de mieux que minute + R1 + R4 sur les mêmes séances en gardant au moins 8 gagnants sur 10 ; la ligne « lisible à l'entrée » montre aussi la zone de stops de la veille et la structure 3h, et le rejeu affiche les minutes manquantes. Règle 72 : depuis le 07/12, deux versions d'information de plus, balayee (zone de stops de la veille déjà balayée) et reglement (stop à moins de 2 points du règlement de la veille). Règle 73 : à partir du 08/12, quatre versions d'information de plus, extreme (pas de rebond ni de rejet à l'extrême du jour loin de la VWAP), balayage (retournement après le balayage d'un extrême installé ou d'une zone de stops, R1 levé), sortie2 (sortie au 2e bord, stop au point d'entrée) et deuxieme (pas de 2e tentative sur une zone) ; `--pistes` montre le 07/12 à part. Règle 74 : à partir du 09/12, une version d'information de plus, creux15 (pas de call après un creux 15m cassé en clôture dans les 3 dernières heures et non repris, symétrique pour les puts). Règle 75 : à partir du 10/12, une version d'information de plus, principeA (cible du jour obligatoire, pas d'entrée à 1 point de l'extrême du jour, pas d'entrée contre la séance). Règle 76 : à partir du 10/12, une version d'information de plus, suiveuse (au 1er bord, stop à l'entrée, puis stop suiveur sous la dernière bougie 15m − 2 points, sans cible). Règle 77 : à partir du 11/12, une version d'information de plus, limitestops, indépendante des signaux (ordre limite au milieu de chaque zone de stops de la veille, stop 3 points au-delà, sortie à la 1re zone touchée). Règle 78 : à partir du 11/12, une version JUGÉE de plus, v2 (pas d'entrée dans une zone de stops de la veille non balayée et reprise, stop au-delà de toute la poche, gain au moins égal au risque, taille à risque fixe donc résultats aussi en R, moitié à la 1re zone puis reste vers la zone de stops opposée) : la donner dans le tableau du rejeu en colonne « V2 » à côté de la présentée, en points et en R. Règle 79 : à partir du 14/12, une version d'information de plus, niveauxjour (les sommets et creux formés pendant la séance, confirmés par un écart de 12 points, deviennent des niveaux d'entrée et des cibles, zone de 2 points). Règle 80 : à partir du 14/12, une version d'information de plus, bougies (niveauxjour avec confirmation par la figure de la bougie glissante de 15 minutes : marteau, avalement ou étoile du matin pour un call, étoile filante, avalement ou étoile du soir pour un put, grande bougie pour une cassure). Règle 81 : à partir du 14/12, une version d'information de plus, arbre (cassure de triangle 15m confirmée par volume au moins 1,5 fois la moyenne, RSI 50-70 ou 30-50 et MACD, objectif à la hauteur du triangle), indépendante des niveaux. Règle 82 : zonestops est promue version JUGÉE (règle 71, conditions remplies à son 30e trade le 09/12) ; elle reste affichée à côté de la présentée, verdict à 100 trades. Ne jamais changer un filtre pendant le suivi.
- Depuis le 30/11, une tâche programmée fait ce rejeu chaque soir à 22h20 avec `--suivi` et enregistre les niveaux
  de la séance suivante (règle 59) : vérifier la date dans `data/suivi_test16_filtres.csv` (suivi reparti le 01/12/2026 après la correction D1, règle 61 : un retournement doit arriver du bon côté de la zone ; `--avant-d1` reproduit l'ancienne détection) avant de relancer
  `--suivi` à la main (il refuse une date déjà présente).
- Lecteur interactif si l'utilisateur veut rejouer lui-même : `--json fichier.json`, puis la page de rejeu
  (modèle : l'artefact du 27/11).
- Le journal est un constat : en tirer un filtre serait un nouveau test (règle 29).

## 6. Enregistrement

- **Seulement les 3 à 5 supports, résistances et pivots les plus importants** pour la séance suivante,
  dans `data/niveaux_cles.csv` (colonnes : date_seance, symbole, horizon, niveau, role, importance,
  raison, fixe_le ; fins de ligne `\n` ; écrire avec `csv.writer(..., lineterminator="\n")`).
- Chaque niveau porte sa **zone de stops probable** (déduite, pas observée) : juste au-delà des plus
  hauts et plus bas, sommets ou creux égaux, chiffres ronds et bornes cassées ; « pas de zone de stops »
  pour un pivot en milieu de range. Ces zones servent à ne pas y placer son propre stop, pas à entrer.
- Compléter ou créer `docs/analyse_fce1_AAAA-MM-JJ.md` sur le modèle du 27/11 (journée, figures,
  tableau, erreurs corrigées, constat).
- Commit et push sur `claude/trading-environment-4w4s95` avec le pied de commit habituel.

## 7. Erreurs déjà commises (ne pas refaire)

- Annoncer une entrée « possible seulement à 9h00 » alors que la bougie précédente clôturait déjà
  au-delà de la borne.
- Oublier un call sur deux creux égaux (13h50 le 27/11).
- Calculer un rapport de volume en incluant la bougie elle-même dans la moyenne.
- Conclure avant que les données soient complètes ; donner des chiffres tirés d'une capture.
- Présenter d'abord la règle au lieu de la journée réelle (« ton analyse ne reflète pas la journée »).
- Présenter le tableau après coup comme le résultat : le 27/11 il surestimait la journée de 17 points en
  oubliant 4 perdants ; le rejeu causal fait foi.
