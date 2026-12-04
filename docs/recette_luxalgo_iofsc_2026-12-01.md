# Recette de l'indicateur « IOFSC corrigé (d'après LuxAlgo) » (01/12/2026)

Suite de l'audit `docs/audit_indicateur_luxalgo_iofsc_2026-12-01.md` (défauts A1-A14, corrections C1-C6,
évolutions E1-E7, critères R1-R8).

- Statut : **outillage** (règle 29). Seule l'exactitude de l'indicateur est vérifiée : aucun taux de réussite
  des zones, aucun résultat d'entrées filtrées par le score, aucune comparaison de gains.
- Livrables :
  - `tradingview/luxalgo_iofsc_corrige.pine` : Pine v6, attribution © LuxAlgo et licence CC BY-NC-SA 4.0
    conservées (version modifiée, même licence), liste des 13 corrections et évolutions en tête ;
  - `scripts/luxalgo_iofsc.py` : implémentation de référence (modes `original` et `corrige`, CLI) ;
  - `tests/test_luxalgo_iofsc.py` : 20 tests (R1 à R4 et R7).
- Réglages par défaut : ceux du vendeur pour Pivot Lookback / Max OBs / Buffer (5 / 5 / 5) ; réglages de
  l'utilisateur 4 / 8 / 8, utilisés pour toute la recette. Défauts de l'audit : historique honnête, bougies
  closes, priorité au score, effacement à la mèche, recherche 300 bougies.
- Appels TradingView : **4 sur 5 permis** (1 `validate-pine-script`, 3 `run-pine-indicator` sans rien
  enregistrer). Aucune alerte, aucun script enregistré sur le compte, aucun appel IBKR.

## 1. Conventions Pine vérifiées sur TradingView (script sonde, 1er appel)

Script sonde lancé sur EURONEXT:FCE1! en 1 minute (21 253 bougies, depuis le 26/10/2026 08h00), comptage des
écarts sur tout l'historique :

| Point | Résultat | Conséquence |
|---|---|---|
| `ta.pivothigh(4, 4)`, égalités | 0 écart avec « haut >= aux 4 bougies plus anciennes et > strictement aux 4 plus récentes » (1 580 pivots) ; 407, 580 et 803 écarts pour les 3 autres conventions. Idem en miroir pour `ta.pivotlow` (0 écart) | convention reprise dans `pivots()` |
| `ta.crossover` avec un `na` | 505 écarts avec la formule naïve `a[1] <= b[1]` : TradingView compare à la dernière bougie où les deux séries n'étaient pas `na` | reprise telle quelle ; dans cet indicateur les deux formules donnent le même résultat (après une remise à `na`, le dernier couple valide est la cassure elle-même) |
| division par zéro | `1/0` = +infini (`math.min(1/0, 1)` = 1, et `na()` d'un infini vaut vrai) ; `0/0` = `na` | A4 en mode original : hauteur nulle et distance > 0 donnent un éloignement plein ; distance nulle donne un score `na` |
| `math.round(x, 1)` | 45,25 → 45,3 ; 0,15 → 0,2 ; et (appels R6) **pas d'arrondi en deux étapes** | voir R6 |
| historique | première bougie 1 minute le 26/10/2026 08h00 ; le cache a exactement le même nombre de bougies | le Python part de la même bougie (bar_index identiques) |

Hors du buffer (`close[i]` au-delà de l'historique gardé) : non testé sur TradingView (une erreur d'exécution
aurait fait perdre l'appel). La version corrigée l'évite par construction : recherche limitée à 900 bougies
au plus, `max_bars_back = 1000` (C4).

## 2. Critères de recette

| N° | Critère | Statut | Preuve |
|---|---|---|---|
| R1 | Référence Python fidèle au Pine, modes original et corrigé | **OK** | `python3 -m pytest tests/test_luxalgo_iofsc.py -q` → 20 passed (≈ 13 s). Pivots et égalités, scénario construit à la main (zone de la bougie 34, cassure en 37, bornes 99-102, score 47,3 en original et 48,0 en corrigé), une seule cassure par pivot, nouveau sommet après cassure. Concordance avec TradingView du mode corrigé : R6. |
| R2 | Score : nominal, plafonds, hauteur nulle, distance négative, sans volume, volume hors bougie de zone | **OK** | tests `test_r2_*` : nominal 48,0 ; plafonds 100 et 70 ; hauteur nulle 80,0 / `na` (original) contre 68,0 / 20,0 (corrigé, 1 tick) ; distance négative 14,0 (original) contre 20,0 ; sans volume 30,0 « sans volume » (corrigé) contre `na` (original) ; moyenne de volume 52,6 (original, la bougie de zone dans sa moyenne) contre 54,0 (20 bougies précédentes) ; recherche limitée (C4). |
| R3 | Aucune lecture du futur, 30/11 et 01/12, pivot 4 | **OK** | `test_r3_aucune_lecture_du_futur[original]` et `[corrige]` : **chaque minute, sans échantillonnage**, 890 minutes (30/11 complet, 837 minutes, et 01/12 jusqu'à 08h52, fin du cache au moment de la recette), 2 modes, réglages 4 / 8 / 8, calcul depuis le 26/11. À chaque minute, les zones actives, les zones affichées (dans l'ordre) et la zone la plus forte calculées sur les données tronquées à cette minute sont identiques à celles du calcul complet à cette minute. |
| R4 | Effacement mèche et clôture, priorité récence et score, chevauchement | **OK** | `test_r4_effacement_meche_et_cloture` (mèche en 39, clôture en 41) ; `test_r4_priorite_et_chevauchement` (zone ancienne à 90 % masquée par une récente à 20 % en récence, l'inverse en score ; bornes incluses) ; `test_r4_invariants_affichage_donnees_reelles` sur toutes les minutes du 26/11 au 01/12 : au plus 8 zones, aucune effacée, aucun chevauchement, ordre par score ou par création, plus forte choisie parmi les zones affichées (C6). |
| R5 | Le Pine corrigé compile | **OK** | `validate-pine-script` sur `tradingview/luxalgo_iofsc_corrige.pine` : `valid: true`, 0 erreur, **0 avertissement** (dont aucun avertissement de série appelée de façon conditionnelle). |
| R6 | Concordance Pine et Python sur le FCE1 | **OK** (par empreintes) | 2 appels `run-pine-indicator` (code non enregistré) sur EURONEXT:FCE1! 1 minute, copie du Pine livré avec les réglages 4 / 8 / 8 et un bloc de recette qui cumule les données exportées (E6) sur la fenêtre du 30/11 08h00 au 01/12 08h50 ; mêmes sommes calculées par le Python (tableau ci-dessous). **16 empreintes sur 16 identiques**, en mode corrigé (priorité au score) et en mode « LuxAlgo d'origine » (E7, priorité à la récence). |
| R7 | Zone 8 158-8 159,5 du 30/11 : visible seulement depuis sa cassure, heure de création | **OK** | section 3 et `test_r7_zone_du_30_11`. |
| R8 | Aucune régression | **OK** | `python3 -m pytest tests -q --continue-on-collection-errors` : avant 113 passed, 1 skipped, 2 erreurs ; après 133 passed (113 + 20), 1 skipped, les **2 mêmes erreurs de collecte, déjà présentes avant ce travail** (`test_premium_discount_strategy.py`, `test_rl_environment.py` : module `bokeh` absent de l'environnement, sans lien avec l'indicateur). |

### Empreintes R6 (fenêtre 30/11 08h00 - 01/12 08h50, sauf les deux dernières lignes : tout l'historique)

| Empreinte | TradingView (corrigé) | Python (score) | TradingView (E7) | Python (récence) |
|---|---|---|---|---|
| zones créées | 55 | 55 | 55 | 55 |
| somme des bas | 449 953 | 449 953 | 449 953 | 449 953 |
| somme des hauts | 450 081 | 450 081 | 450 081 | 450 081 |
| somme des scores | 3 106,4 | 3 106,4 | 3 106,4 | 3 106,4 |
| somme des bar_index de création | 1 145 244 | 1 145 244 | 1 145 244 | 1 145 244 |
| somme des bar_index d'origine | 1 144 908 | 1 144 908 | 1 144 908 | 1 144 908 |
| somme des sens (+1 / -1) | 1 | 1 | 1 | 1 |
| somme des scores de la plus forte (chaque bougie) | 88 700 | 88 700 | 80 057,2 | 80 057,2 |
| somme des hauts de la plus forte | 6 986 899 | 6 986 899 | 7 251 507,5 | 7 251 507,5 |
| somme du nombre de zones affichées | 7 096 | 7 096 | 7 096 | 7 096 |
| zones effacées | 58 | 58 | 58 | 58 |
| somme des clôtures (contrôle des données) | 7 257 081 | 7 257 081 | 7 257 081 | 7 257 081 |
| somme des volumes (contrôle des données) | 34 334 | 34 334 | 34 334 | 34 334 |
| bar_index de la dernière bougie avant 08h50 | 21 247 | 21 247 | 21 247 | 21 247 |
| zones créées, tout l'historique | 1 148 | 1 148 | 1 148 | 1 148 |
| somme des scores, tout l'historique | 55 633,0 | 55 633,0 | 55 633,0 | 55 633,0 |

Le premier appel R6 a trouvé un écart de 0,4 point sur la somme des scores (4,3 sur tout l'historique) : le
Python arrondissait en deux étapes (convention de la bibliothèque PineTS). Avec l'arrondi simple de Pine
(10 × x à l'entier, moitié loin de zéro), les sommes sont identiques ; l'arrondi du Python a été corrigé et un
test ajouté (48,0499999 → 48,0). Le second appel (E7) a été fait avec le Python corrigé : tout concorde du
premier coup.

Bloc de recette ajouté à la copie de test (non livré) :

```pine
int T0 = timestamp("Europe/Paris", 2026, 11, 30, 8, 0)
int T1 = timestamp("Europe/Paris", 2026, 12, 1, 8, 50)
bool inWin = time >= T0 and time < T1
// var float kN, kBas, kHaut, kScore, kCreBi, kOriBi, kDir, kForte, kForteHaut, kAff, kEff, kClose, kVol...
if inWin
    if not na(newScore)
        kN += 1, kBas += newBtm, kHaut += newTop, kScore += newScore
        kCreBi += bar_index, kOriBi += bar_index - newBack, kDir += newDir
    if maxStrength >= 0
        kForte += maxStrength, kForteHaut += strongestTop
    kAff += shown.size(), kEff += nMitig, kClose += close, kVol += volume
// + kNAll, kScoreAll et biT1 sur tout ce qui précède T1 ; un plot par empreinte
```

## 3. Cas R7 : zone 8 158-8 159,5 du 30/11 (pivot 4, 1 minute, réglages 4 / 8 / 8)

Commande : `python3 scripts/luxalgo_iofsc.py --date 2026-11-30 --pivot 4 --max-zones 8 --tampon 8 --mode original`
(puis `--mode corrige`).

| | Mode original | Mode corrigé |
|---|---|---|
| Bougie d'origine | 30/11 **11h01** (rouge, O 8 159,5 H 8 159,5 B 8 158 C 8 158, volume 56) | idem |
| Sommet cassé | sommet pivot 8 169,0 de la bougie de 10h52, confirmé à 10h56 | idem |
| Création (cassure) | bougie de **11h11** (clôture 8 169,5 > 8 169,0) : zone connue à **11h12**, à la clôture de cette bougie | idem |
| Bornes | 8 158,0 - 8 159,5, zone haussière (verte) | idem |
| Score | **97,4 %** | **98,2 %** |
| Détail du score | éloignement (8 169,5 - 8 159,5) / (5 × 1,5) = 1,33, plafonné à 1 → 60 ; volume 56 / 29,95 (moyenne qui inclut la bougie) = 1,87 → 37,4 | même éloignement → 60 ; volume 56 / 29,30 (20 bougies précédentes, C1) = 1,91 → 38,2 |
| Effacement (mèche) | bougie de 17h29 (plus bas 8 155) | idem |
| Affichage | le vendeur dessine la zone **à partir de 11h01** sur un graphique regardé entre 11h11 (dès la bougie en cours) et 17h29, et ne la montre plus du tout après 17h29 | historique honnête : boîte de **11h11 à 17h29** (affichée sur les 378 bougies de 11h11 à 17h28 avec 4 / 8 / 8, en priorité score comme en récence), grisée à 17h29 ; trait pointillé de 11h01 à 11h11 pour la bougie d'origine |

La zone est donc retrouvée avec ces réglages. Entre 11h01 et 11h11 elle n'existait pas : la bougie de 11h01
n'est devenue une zone qu'à la cassure de 11h11. Toute lecture qui la montre avant 11h12 vient du dessin
rétrospectif du vendeur (A1, A2).

## 4. Écarts restants

1. **R6 par empreintes, pas zone par zone** : les sommes (nombre, bougies de création et d'origine, bornes,
   scores, plus forte, effacements) sont identiques sur 55 zones et 890 bougies, plus le nombre et la somme des
   scores des 1 148 zones de tout l'historique. Une compensation exacte de plusieurs écarts est très
   improbable, mais une comparaison bougie par bougie n'a pas été faite (quota TradingView).
2. **Mode `original` du Python non comparé directement à TradingView** (plus d'appel permis) : il est vérifié
   par les tests construits à la main et partage avec le mode corrigé, lui vérifié sur TradingView, la
   détection des pivots, des cassures et de la bougie de zone. Il ne reproduit pas l'erreur d'exécution possible
   du code d'origine au-delà du buffer (A7) : il lit l'historique sans limite.
3. **Dessin, temps réel et alertes non visibles par l'outil** : `run-pine-indicator` ne rend pas le graphique.
   Les boîtes historiques (E1), le gris des zones effacées, les étiquettes au bord droit (C5), le non-calcul en
   cours de bougie (E2) et les trois alertes (E5) sont compilés mais n'ont pas été vus : contrôle visuel à faire
   par l'utilisateur après le copier-coller (voir section 5).
4. **Priorité au score** : sans filtre de distance, elle peut afficher des zones anciennes loin du prix (au
   01/12, la zone de 100 % du 20/11 à 7 868-7 877 reste affichée tant qu'aucune mèche ne l'a touchée). C'est le
   comportement demandé (E3) ; la priorité « Récence » ou un nombre de zones plus petit l'évite. Un filtre de
   distance serait une nouvelle évolution, hors de l'audit.
5. Arrondi d'un score négatif à égalité (moitié) : non vérifié sur TradingView ; ne concerne que le mode
   original (A5), le mode corrigé n'a plus de score négatif.
6. 15 minutes : la CLI utilise le cache 15 minutes complété par les bougies 1 minute regroupées ; le début de
   l'historique 15 minutes de TradingView n'a pas été vérifié (les zones anciennes peuvent différer, celles
   d'une séance récente non, sauf si une zone très ancienne reste active).
7. Le cache 1 minute est mis à jour pendant la journée : R3 a porté sur les minutes présentes au moment de la
   recette (jusqu'au 01/12 08h52).

## 5. Prêt pour la mise en production : **oui** (calcul recetté), avec un contrôle visuel

Le calcul (zones, bornes, bougies de création, scores, effacements, zones affichées, plus forte) est conforme
sur TradingView et sans lecture du futur. Rien n'a été enregistré sur le compte TradingView : la mise en
production se fait seulement avec l'accord de l'utilisateur.

1. Ouvrir l'éditeur Pine, nouveau script, coller tout `tradingview/luxalgo_iofsc_corrige.pine`, enregistrer,
   ajouter au graphique FCE1 en 1 minute.
2. Réglages conseillés : Pivot Lookback **4**, Max Unmitigated OBs **8**, Strongest OB Buffer Size **8** ;
   laisser « Historique honnête » et « Bougies closes seulement » cochés.
3. Contrôle visuel (2 minutes) sur le 30/11 vers 11h : la zone 8 158-8 159,5 commence à 11h11 avec l'étiquette
   « 98.2% », un trait pointillé part de 11h01, la boîte devient grise à 17h29 ; la fenêtre de données de la
   bougie de 11h11 montre « Zone créée : score » = 98,2. Cocher « Mode « LuxAlgo d'origine » » pour comparer avec
   l'affichage du vendeur (même zone tirée depuis 11h01, si l'on regarde avant 17h29).
4. Les alertes ne sont pas créées : l'utilisateur les crée lui-même s'il le souhaite (« IOFSC : nouvelle zone »,
   « zone touchée », « zone effacée »).

Outil de lecture, sans signal : utiliser le score comme filtre d'entrée serait un nouveau test (règle 29).
