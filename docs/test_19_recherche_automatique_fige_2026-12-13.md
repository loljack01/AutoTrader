# Test 19 (figé le 13/12/2026) : recherche automatique encadrée sur le FCE1, AVANT tout calcul

Rédigé le dimanche 13/12/2026 à la demande de l'utilisateur (« Oui, rédige la fiche du test 19 »), après la question :
« Tu peux t'entraîner seul en ajustant et combinant les variables que nous avons utilisées ou non ? ».
**Statut : FIGÉ le dimanche 13/12/2026** (décision de l'utilisateur : « Le 1 et 3 », précisé « Les 5 points » : les cinq
points ci-dessous sont validés tels quels). **Test de janvier 2027** (règle 29) et seul test de ce mois. La question
« modèle figé ou réappris chaque mois » est restée sans réponse : la fiche garde ce qu'elle prévoyait, **modèle figé**
pendant la phase en avant. Ce commit fige la fiche avant toute ligne de code ; le calcul n'a lieu qu'après le commit
qui fige le script, vérifié sur données fabriquées.

## Idée

Au lieu d'inventer une règle à la main puis de la corriger trade par trade (ce qui a produit les règles 72 à 81 et le
test 18 rejeté), laisser un programme combiner **un ensemble de variables fixé d'avance**, avec une **validation
glissante** et une **période de réserve jamais regardée**, pour savoir s'il existe un avantage qui survit aux frais et à
la recherche multiple. Résultat attendu le plus probable : aucun. C'est aussi une réponse utile.

## 1. Données

| Élément | Choix |
|---|---|
| Marché tradé | FCE1! (contrat à terme CAC 40), bougies **15 minutes**, séance 8h00-22h00 |
| Période de recherche | cache 15m du **22/05 au 11/12/2026** (environ 140 séances) |
| Marchés voisins | FDAX1!, FESX1!, ES1!, NQ1! en 15m (cache existant), alignés sur l'heure de clôture de la bougie |
| **Réserve** | **toutes les séances à partir du 14/12/2026**, jamais utilisées pour chercher ; jugées en avant, une seule fois |
| Exclusions | jours d'échéance (troisième vendredi) ; séances incomplètes (moins de 50 bougies) |

## 2. Variables (liste fermée, toutes calculées à la clôture d'une bougie, avec le passé seulement)

| Famille | Variables |
|---|---|
| Heure et calendrier | minutes depuis 8h00 (sinus et cosinus) ; avant 9h00 (0/1) ; 15h30-16h00 (0/1) ; jour de la semaine ; semaine d'échéance (0/1) |
| Mouvement | rendement des 1, 4 et 16 dernières bougies ; écart de la nuit (ouverture du jour contre dernière cotation de la veille) |
| Position du prix | place dans le range du jour (0 à 1) ; écart au prix moyen pondéré depuis 8h00 ; écarts au plus haut, au plus bas et à la clôture de la veille |
| Volatilité | amplitude moyenne des 14 dernières bougies, rapportée à sa moyenne des 20 dernières séances ; range de la veille rapporté à sa moyenne |
| Volume | volume de la bougie rapporté à la moyenne des 20 bougies précédentes |
| Indicateurs | RSI 14 ; histogramme MACD 12/26/9 |
| Marchés voisins | rendement des 1 et 4 dernières bougies de FDAX1!, FESX1!, ES1!, NQ1! ; écart FCE1 contre FESX1 sur 4 bougies |

Les écarts de prix sont exprimés en multiples de l'amplitude moyenne des 14 dernières bougies (pour être comparables
dans le temps). Pas d'open interest ni de delta (déjà rejetés), pas de niveaux écrits à la main (non rejouables).

## 3. Modèle et trades (fixés d'avance)

| Élément | Choix |
|---|---|
| Modèle | **régression logistique** avec pénalité L2 fixe (C = 1), variables centrées-réduites sur l'apprentissage seulement ; programmée en numpy (pas de nouvelle bibliothèque) ; choisie parce qu'elle est simple et se sur-ajuste peu |
| Cible | le prix sera-t-il plus haut dans H bougies (après 1 point de frais) ? |
| Entrée | à l'ouverture de la bougie suivante : call si la probabilité ≥ S, put si elle ≤ 1 − S |
| Sortie | après H bougies, ou stop à 1,5 fois l'amplitude moyenne des 14 bougies ; stop et sortie dans la même bougie : stop |
| Garde-fous | une position à la fois ; pas d'entrée 15h30-15h45 ni 17h15-17h45 (R4) ; sortie au plus tard à 22h00 ; **1 point de frais, 2 points avant 9h00** |

## 4. Recherche (espace fermé : 8 configurations, comptées au registre)

| Réglage | Valeurs |
|---|---|
| Horizon H | 4 bougies (1 heure) ; 8 bougies (2 heures) |
| Seuil S | 0,55 ; 0,60 |
| Variables | toutes sauf les marchés voisins ; toutes |

## 5. Validation glissante (sur la période de recherche)

- Apprentissage du 22/05 à la fin du mois M−1, prédiction du mois M, pour M = août, septembre, octobre, novembre, décembre
  (jusqu'au 11/12) ; le modèle est réappris chaque mois. Seuls les trades de ces mois prédits comptent.
- Contrôle de la recherche multiple : **test de White (« reality check »)** par rééchantillonnage par blocs de séances,
  1 000 tirages, sur les 8 configurations.

## 6. Critère (fixé avant tout calcul)

1. **Phase de recherche** : la meilleure des 8 configurations (net total sur août-décembre) doit avoir **au moins 100
   trades**, un **total net > 0**, un **t par trade ≥ 2**, une **p du test de White < 0,05**, et être positive sur **au moins
   3 des 5 mois**. Sinon : **rejeté**, fin du test.
2. **Phase en avant** (seulement si 1 réussit) : le modèle est réappris une dernière fois jusqu'au 11/12, puis **figé** et
   appliqué chaque soir aux séances à partir du 14/12, sans argent. Verdict à **100 trades** ou au **31/03/2027** :
   total net > 0 et t ≥ seuil de Bonferroni du registre (environ 3,44 avec ces 8 hypothèses) : **retenu** ;
   total > 0 et 2 ≤ t < seuil : **prometteur**, décision de l'utilisateur un dimanche ; sinon **rejeté**.

Informations sans effet sur le verdict : résultat par mois, calls et puts, avant 9h00 et après, avant frais, variables qui
pèsent le plus, comparaison à des entrées au hasard aux mêmes heures.

## 7. Garde-fous

- Script `scripts/test_19_recherche.py`, vérifié sur des données fictives avant le figement (une série fabriquée avec
  un effet connu doit être retrouvée ; une série au hasard ne doit pas l'être).
- **Aucun regard vers l'avenir** : variables avec les seules bougies closes ; centrage-réduction et apprentissage sur
  le passé du mois prédit uniquement ; données de la veille prises après sa clôture.
- **Aucun réglage après calcul** : pas de 9e configuration, pas d'autre variable, pas d'autre seuil. Toute idée née des
  résultats serait un nouveau test.
- Quel que soit le verdict : **aucun argent réel** (règle 70), aucune règle figée modifiée sans décision écrite.
- Limites connues : 15 minutes seulement (le 1 minute ne couvre que 3 mois) ; 7 mois de données ; les grands fonds
  exploitent déjà ces variables avec moins de frais.

## Points validés le 13/12/2026 (tels quels)

1. Test de janvier 2027 (et seul test du mois) ?
2. Réserve = toutes les séances à partir du 14/12, jugées seulement en avant ?
3. Régression logistique et 8 configurations (H, S, avec ou sans marchés voisins) ?
4. Frais : 1 point, 2 points avant 9h00 ?
5. Critère en deux phases (recherche avec test de White, puis en avant jusqu'à 100 trades ou au 31/03/2027) ?

## Amendement technique avant tout calcul (13/12/2026, en écrivant le script)

Constaté en lisant les dates du cache, avant tout calcul : les marchés voisins commencent plus tard que le FCE1 (FDAX1!
le 30/06, FESX1! le 01/07, ES1! et NQ1! le 02/08). Précisions d'exécution, sans changer la règle ni les 8 configurations :
- une ligne dont une variable manque n'est ni apprise ni prédite (pas de remplissage artificiel) ; pour les
  configurations « toutes variables », l'apprentissage commence donc en août ;
- un mois n'est prédit que si l'apprentissage compte **au moins 1 000 lignes** ; sinon cette configuration n'a pas de
  trade ce mois-là (cela touche au moins août pour les configurations avec marchés voisins) ;
- la cible « plus haut après 1 point de frais » est codée : 1 si le mouvement (ouverture de la bougie suivante → clôture
  H bougies plus loin, même séance) dépasse +1 point, 0 s'il est sous −1 point ; les mouvements entre −1 et +1 ne
  servent pas à l'apprentissage ;
- une ligne n'entre dans l'apprentissage d'un mois que si sa cible est connue avant le début de ce mois ;
- semaine d'échéance = la semaine (lundi-vendredi) qui contient le troisième vendredi.

Vérification sur données fabriquées (`--verifier`) : sur une série au hasard, la phase de recherche est rejetée
(p de White 0,963) ; sur une série où le FCE suit le DAX de la bougie précédente, elle réussit (p 0,000) et les 4
configurations avec marchés voisins battent les 4 sans voisins.

## Phase de recherche : résultat et VERDICT (dimanche 13/12/2026)

Lancée sur décision de l'utilisateur (« Lance la phase »), après les commits 60affe8 (fiche) et 9586c32 (script et
amendement) ; calculée en décembre, elle compte comme **19e levée de la limite de décembre**. Commande :
`python3 -W ignore scripts/test_19_recherche.py --recherche` ; résultats dans `data/backtests/test19_recherche_phase1.json`.
91 séances prédites (août au 11/12). Les configurations avec marchés voisins n'ont de trades qu'à partir d'octobre
(apprentissage de 1 000 lignes atteint seulement alors, voir l'amendement).

| H | S | Voisins | Trades | Gagnants | Net (frais compris) | t | Avant frais | Mois positifs |
|---|---|---|---|---|---|---|---|---|
| 4 | 0,55 | non | 929 | 403 | −1 369,7 | −3,11 | −359,7 | 1/5 (décembre) |
| 4 | 0,55 | oui | 599 | 251 | −850,1 | −2,10 | −199,1 | 0/3 |
| 4 | 0,60 | non | 461 | 187 | −625,7 | −1,95 | −118,7 | 0/5 |
| **4** | **0,60** | **oui** | **399** | **168** | **−354,4** | **−1,01** | **+82,6** | **0/3** |
| 8 | 0,55 | non | 641 | 235 | −1 381,9 | −2,87 | −655,9 | 1/5 |
| 8 | 0,55 | oui | 415 | 152 | −912,7 | −2,12 | −445,7 | 1/3 |
| 8 | 0,60 | non | 399 | 149 | −855,7 | −2,25 | −397,7 | 1/5 |
| 8 | 0,60 | oui | 317 | 113 | −673,5 | −1,74 | −310,5 | 0/3 |

Meilleure configuration : H = 4, S = 0,60, avec marchés voisins : −354,4 sur 399 trades, t −1,01, aucun mois positif.
Test de White : p = **0,985**.

**VERDICT (critère figé) : REJETÉ dès la phase de recherche** (total négatif, t < 2, p ≥ 0,05, moins de 3 mois positifs).
Pas de phase en avant ; aucune tâche programmée n'est créée.

Lecture :
- Les 8 configurations perdent, frais compris, et 7 sur 8 perdent même **avant frais** : les variables retenues (heure,
  mouvements récents, écart de la nuit, position dans le range et par rapport à la veille, prix moyen pondéré,
  volatilité, volume, RSI, MACD, marchés voisins) ne prévoient pas le sens du FCE1 à 1 ou 2 heures mieux que le hasard.
- Seule la meilleure configuration est légèrement positive avant frais (+82,6 sur 399 trades, environ +0,2 point par
  trade) : très loin de payer 1 point de frais.
- Le seuil de Bonferroni du registre passe à 3,44 avec ces 8 hypothèses.
- Aucune 9e configuration ni autre variable ne sera essayée sur ces données : ce serait un nouveau test.
