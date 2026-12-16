# Test 20 (figé le 13/12/2026) : recherche libre sur le passé, jugement uniquement en avant

Décision de l'utilisateur, dimanche 13/12/2026 : « Apprends de toutes ces données et réajuste jusqu'à être positif », puis,
après l'explication du risque, « Je lève la limite, lance la recherche maintenant » (règle 29 : **20e levée de décembre**).
Ce commit fige la fiche avant tout calcul.

## Principe

1. **Recherche libre sur le passé** (15 minutes du FCE1, mai-décembre 2026) : beaucoup de configurations sont essayées.
   Le résultat obtenu sur le passé **ne prouve rien** : il sert seulement à choisir des candidates.
2. **3 candidates figées** selon une règle de choix fixée ici, avant la recherche.
3. **Jugement uniquement en avant**, sur les séances à partir du lundi 14/12/2026, que personne n'a vues. Aucun argent.

## Espace de recherche (fermé : 3 888 configurations)

Outil : fonctions du test 19 (`scripts/test_19_recherche.py` : variables, régression logistique, validation glissante
mensuelle août-décembre, trades), réutilisées sans changement, avec ces réglages :

| Réglage | Valeurs |
|---|---|
| Pénalité de la régression C | 0,1 ; 1 ; 10 |
| Horizon H (bougies de 15 min) | 2 ; 4 ; 8 ; 16 |
| Seuil S | 0,55 ; 0,60 ; 0,65 |
| Variables | toutes sauf voisins ; toutes ; heure et calendrier seuls ; mouvement et position seuls ; volatilité, volume et indicateurs seuls ; voisins seuls (+ heure) |
| Stop (multiple de l'amplitude moyenne de 14 bougies) | 1 ; 1,5 ; 2,5 |
| Sens | les deux ; calls seulement ; puts seulement |
| Avant 9h00 | permis ; exclu |

Frais : 1 point, 2 points avant 9h00. Une position à la fois ; pas d'entrée 15h30-15h45 ni 17h15-17h45 ; sortie au plus
tard à 22h00. Jours d'échéance et séances incomplètes exclus (comme au test 19).

## Règle de choix des 3 candidates (fixée avant la recherche)

Parmi les configurations qui ont **au moins 100 trades** sur la validation glissante août-décembre : classement par
**total net**, frais compris ; on retient la 1re, puis les suivantes **qui diffèrent de celles déjà retenues par
l'horizon ou par les variables** (pour ne pas garder trois fois la même), jusqu'à 3. Si aucune configuration n'a 100
trades et un total positif, on retient quand même les 3 meilleures, en le disant.

Chaque candidate est ensuite **réapprise une dernière fois** sur toutes les données jusqu'au 11/12, puis **figée**
(poids, moyennes et écarts-types enregistrés dans un fichier).

## Jugement en avant (fixé avant la recherche)

- À partir de la séance du 14/12/2026, chaque candidate figée est appliquée aux nouvelles bougies 15 minutes (tirées du
  cache 1 minute accumulé chaque soir, sans appel TradingView de plus), sans argent, ses trades enregistrés dans
  `data/suivi_test20.csv`.
- Verdict par candidate à **100 trades** ou au **31/03/2027** : total net > 0 et t par trade ≥ **3,44** (seuil de Bonferroni
  du registre, ces 3 candidates comprises) : **retenue** ; total > 0 et 2 ≤ t < 3,44 : **prometteuse**, décision de
  l'utilisateur un dimanche ; sinon **rejetée**.
- Les 3 888 configurations essayées ne sont pas ajoutées au seuil : le jugement se fait sur des séances nouvelles,
  indépendantes de la recherche ; seules les 3 candidates jugées comptent. Le résultat de la recherche n'est jamais
  présenté comme une preuve.
- Aucune candidate n'est modifiée pendant le jugement ; aucun réapprentissage (modèle figé).

## Garde-fous

- Aucun argent réel (règle 70) ; aucune règle figée modifiée sans décision écrite.
- Le résultat de la recherche sur le passé sera **flatteur par construction** (meilleur de 3 888) : il ne sera cité
  qu'avec cette mention.

## Résultat de la recherche et candidates figées (13/12/2026)

Commits avant calcul : 031fe41 (fiche), 8dab0cf (script). Toutes les configurations : `data/backtests/test20_recherche_toutes.json` ;
candidates figées (poids, moyennes, écarts-types) : `data/test20_candidates.json`.

- 3 888 configurations ; 2 374 avec au moins 100 trades ; **127 positives (5 %)**. Médiane −426 ; meilleure +265.
- Le meilleur indice de fiabilité de toute la recherche est **t ≈ 0,9** : même le meilleur des 3 888 essais est très loin
  d'une preuve. Ce résultat est **flatteur par construction**.

| Candidate | Réglages | Trades | Net (recherche) | t | Par mois |
|---|---|---|---|---|---|
| 1 | horizon 16 bougies (4 h), toutes variables, seuil 0,55, stop 2,5, **calls seulement**, pas avant 9h | 141 | +265,0 | 0,86 | oct +156,8 ; nov +85,4 ; déc +22,8 |
| 2 | horizon 8 bougies (2 h), toutes variables, seuil 0,55, stop 1,5, **calls seulement**, pas avant 9h | 167 | +236,4 | 0,85 | oct −4,6 ; nov +126,4 ; déc +114,6 |
| 3 | horizon 4 bougies (1 h), marchés voisins + heure, seuil 0,55, stop 2,5, **calls seulement**, pas avant 9h | 159 | +195,9 | 0,89 | oct +95,0 ; nov +33,1 ; déc +67,8 |

Lecture critique (avant tout jugement en avant) :
- Les 10 meilleures configurations sont **toutes « calls seulement »** et utilisent les marchés voisins, donc ne tradent
  que d'octobre à décembre (apprentissage suffisant seulement alors). Or le FCE1 est passé d'environ 7 833 (01/10) à 8 205
  (11/12) : une partie du gain vient probablement de la **hausse du marché** sur la période, pas d'une capacité à prévoir.
- 5 % de configurations positives, avec un meilleur t de 0,9 : rien qui se distingue de ce qu'une recherche de cette
  taille produit sans avantage réel.
- Le jugement en avant à partir du 14/12 est la seule mesure qui comptera.

Application en avant : `python3 -W ignore scripts/test_20_recherche_libre.py --avant AAAA-MM-JJ`, chaque soir après le
bilan de 22h15 (bougies 15 minutes des 5 marchés déjà mises à jour, aucun appel TradingView de plus), trades dans
`data/suivi_test20.csv`. Contrôle de fonctionnement sur le 11/12 (dans l'échantillon, sans valeur de preuve) : 15 trades.
