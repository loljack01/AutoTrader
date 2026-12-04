# Audit de l'indicateur « Institutional Order Flow Strength Classifier [LuxAlgo] » (01/12/2026)

Demande de l'utilisateur (01/12/2026) : audit complet de l'indicateur, puis correction et évolution par un
expert en analyse graphique, avec tests et recette jusqu'à une recette OK pour la mise en production.

- Source auditée : `tradingview/luxalgo_iofsc_original.pine` (code collé par l'utilisateur, identique au code de
  la page LuxAlgo, licence CC BY-NC-SA 4.0 : usage personnel non commercial, attribution, modifications
  partagées sous la même licence).
- Réglages de l'utilisateur (capture du 30/11) : Pivot Lookback 4, Max Unmitigated OBs 8, Strongest OB Buffer 8 ;
  défauts du code : 5, 5, 5. Graphique : FCE1 (contrat à terme CAC 40), surtout en 1 minute et 15 minutes.
- Statut : **outil d'aide visuelle, sans effet sur les règles**. Mesurer le résultat d'entrées filtrées par le
  pourcentage serait un nouveau test (règle 29) : hors du périmètre de ce travail.

## 1. Ce que fait l'indicateur (vérifié dans le code)

1. Pivots : `ta.pivothigh/pivotlow(n, n)`, confirmés `n` bougies après le sommet ou le creux.
2. Cassure de structure (BOS) : clôture qui croise le dernier sommet pivot (haussière) ou le dernier creux
   pivot (baissière). Après une cassure, le pivot est remis à `na` (une seule cassure par pivot).
3. Zone : entre le pivot et la bougie de cassure (exclue), la bougie **rouge au plus bas creux** (zone verte)
   ou la bougie **verte au plus haut sommet** (zone rouge) ; zone = toute la bougie, mèches comprises.
4. Score figé à la cassure : `60 % × min((clôture de cassure − bord) / (5 × hauteur), 1) + 40 % × min(volume
   de la bougie / moyenne 20 / 2, 1)`.
5. Effacement (« mitigation ») : zone verte dès qu'une mèche passe sous son bas, rouge dès qu'une mèche passe
   au-dessus de son haut.
6. Affichage seulement à la dernière bougie (`barstate.islast`) : au plus N zones actives, les plus récentes
   d'abord, une zone qui chevauche une zone plus récente déjà affichée est masquée.
7. Fond « zone la plus forte » : meilleur score parmi les N plus récentes zones actives, tracé bougie par bougie.

## 2. Défauts constatés

Gravité : **B** = bogue (résultat faux ou plantage), **T** = trompe la lecture (rétrospectif, biais),
**M** = mineur (affichage, robustesse).

| N° | Gravité | Défaut | Où | Effet concret |
|---|---|---|---|---|
| A1 | T | Les boîtes ne sont dessinées qu'à la dernière bougie, de la bougie d'origine jusqu'à maintenant | section 3 | Sur l'historique, on voit les zones **encore actives aujourd'hui**, tirées en arrière ; les zones balayées entre-temps ont disparu et une zone créée à 11h01 semble exister depuis sa bougie d'origine. Impossible de savoir ce qui était connu au moment d'une entrée (cas de la zone 8 158-8 159,5 du 30/11). |
| A2 | T | La zone part de la bougie d'origine, pas de l'heure où elle devient connue (cassure, elle-même après la confirmation du pivot) | `box.new(ob.startTime, ...)` | Effet de « prévision » visuelle : la zone paraît avoir été là avant le mouvement. |
| A3 | B | La moyenne de volume inclut la bougie de zone (`volSMA[obIdx]`) | calcul du score | Rapport de volume sous-estimé pour les grosses bougies (une bougie à 5 fois la moyenne des 19 autres ne compte que pour 4,2 fois). Même erreur que celle notée dans la skill FCE1. |
| A4 | B | Hauteur de zone nulle (bougie sans range, fréquente en 1 minute la nuit) | `breakoutDist / (obRange * 5)` | Division par zéro : score `na` ou incohérent, étiquette « NaN% », zone exclue du calcul de la plus forte. |
| A5 | B | Distance de cassure négative possible : une bougie entre le pivot et la cassure peut avoir un haut au-dessus de la clôture de cassure | `close - obTop` | Score inférieur à la seule part volume, voire négatif. |
| A6 | B | Instrument sans volume (indice cash PX1, certains CFD) | `obVol / avgVol` | Division par zéro ou `na` : score faux ou absent sur le CAC cash. |
| A7 | B | Recherche de la bougie de zone sur `searchLen` bougies, sans limite | boucle `for i = 1 to searchLen` | Après une longue période sans cassure, référence historique au-delà du tampon : erreur d'exécution possible (« historical offset beyond the buffer limit »), ou boucle lourde. |
| A8 | T | Priorité à la récence : le masquage des chevauchements et le maximum N gardent les zones les plus récentes, pas les plus fortes | section 3 | Une zone ancienne à 90 % est masquée par une zone récente à 20 % sur le même prix. |
| A9 | T | Le fond « la plus forte » peut désigner une zone masquée par le chevauchement (les deux listes ne sont pas les mêmes) | sections 2 et 3 | Fond et boîtes incohérents à l'écran. |
| A10 | T | En temps réel, cassure et effacement sont évalués sur la bougie **en cours** | toute la logique | Une zone peut apparaître ou disparaître pendant la bougie puis revenir à la clôture (clignotement) ; une mèche intrabougie efface une zone. |
| A11 | M | Bord droit de la boîte et étiquette fixés à l'heure du premier dessin | `box.new(..., time, ...)`, `label.new(time, ...)` | En temps réel, la boîte ne s'allonge plus et l'étiquette reste en arrière. |
| A12 | M | Nettoyage mémoire : `array.pop` peut retirer une zone active, et les boîtes ou étiquettes d'une zone retirée ne sont pas supprimées | section 4 | Objets orphelins en temps réel (rare au-delà de 100 zones). |
| A13 | M | Effacement seulement par mèche, sans option à la clôture | section 1 | Choix du vendeur ; sur le FCE1, beaucoup de zones sont effacées par une mèche de balayage. |
| A14 | M | Aucune alerte, aucune donnée exportable (fenêtre de données) | — | Impossible de vérifier ou d'enregistrer les zones sans capture. |

## 3. Corrections et évolutions demandées

Corrections (obligatoires) :

- **C1 (A3)** moyenne de volume calculée sur les 20 bougies **précédant** la bougie de zone.
- **C2 (A4, A5)** hauteur nulle : hauteur minimale d'un tick (`syminfo.mintick`) ; distance négative ramenée à 0.
- **C3 (A6)** sans volume : la part volume est retirée et l'éloignement compte pour 100 %, l'étiquette le signale
  (par exemple « 72% (sans volume) ») et un message l'indique une fois.
- **C4 (A7)** recherche limitée (par exemple 300 bougies, réglable) et `max_bars_back` déclaré.
- **C5 (A11, A12)** boîtes prolongées jusqu'à la dernière bougie, étiquettes au bord droit, nettoyage qui supprime
  les objets graphiques des zones retirées.
- **C6 (A9)** le fond « la plus forte » choisit parmi les zones réellement affichées (ou l'option le dit clairement).

Évolutions (options, réglage par défaut entre parenthèses) :

- **E1 (A1, A2) mode « historique honnête »** (activé) : chaque zone est dessinée **de l'heure de la cassure**
  (quand elle devient connue) jusqu'à son effacement ou la dernière bougie ; une zone effacée reste visible en
  grisé jusqu'à sa bougie d'effacement. Un trait fin optionnel peut montrer la bougie d'origine. On voit sur tout
  l'historique ce qui était connu à chaque instant.
- **E2 (A10)** calculs sur **bougies closes seulement** (activé) : pas de zone créée ni effacée pendant la bougie.
- **E3 (A8)** priorité des zones affichées : « récence » (comportement d'origine) ou « score » (défaut : score).
- **E4 (A13)** effacement : « mèche » (origine) ou « clôture » (défaut : mèche, pour rester fidèle au vendeur).
- **E5 (A14)** alertes `alertcondition` : nouvelle zone (avec score), zone touchée, zone effacée ; aucune alerte
  n'est créée sur le compte TradingView, l'utilisateur les crée lui-même s'il le souhaite.
- **E6 (A14)** données exportables dans la fenêtre de données (`display.data_window`) : haut, bas et score de la
  zone créée sur la bougie, et zone la plus forte active ; elles servent aussi à la recette.
- **E7** un **mode « LuxAlgo d'origine »** (un seul réglage) qui remet le comportement d'affichage du vendeur
  (E1 à E4 désactivés), pour comparer ; les corrections C1 à C6 restent appliquées.

## 4. Critères de recette (tous requis pour « recette OK »)

| N° | Critère | Comment |
|---|---|---|
| R1 | Implémentation de référence Python fidèle au Pine, en mode d'origine (sans C1-C6) et en mode corrigé | `scripts/luxalgo_iofsc.py`, tests unitaires sur séries construites à la main |
| R2 | Formule du score : cas nominal, plafonds, hauteur nulle, distance négative, sans volume, volume hors bougie de zone | tests unitaires |
| R3 | **Aucune lecture du futur** : pour chaque minute des séances du 30/11 et du 01/12 (cache `data/cache/FCE1_1m.csv`), les zones actives calculées sur les données tronquées à cette minute sont identiques à celles que le calcul complet déclare actives à cette minute | test sur données réelles |
| R4 | Effacement mèche et clôture, priorité récence et score, chevauchement | tests unitaires |
| R5 | Le Pine corrigé compile sans erreur (outil `validate-pine-script`) | au plus 2 appels TradingView |
| R6 | Concordance Pine et Python sur le FCE1 : mêmes bougies de création, mêmes bornes, scores à 0,1 près, via les données exportées (E6) | `run-pine-indicator` si disponible, au plus 3 appels ; sinon recette partielle dite clairement |
| R7 | Cas du 30/11 : la zone 8 158-8 159,5 (mèche de 11h01) n'apparaît, en mode historique, qu'à partir de sa cassure, et son heure de création est donnée | rapport de recette |
| R8 | Aucune régression : tests existants du dépôt toujours verts | `python3 -m pytest tests` |

Mise en production : après recette OK, enregistrement du script sur le compte TradingView de l'utilisateur
**seulement avec son accord explicite** (ou copier-coller par l'utilisateur). Aucune alerte n'est créée.
