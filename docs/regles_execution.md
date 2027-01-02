# Règles d'exécution (fixées le 05/11/2026 après l'audit)

1. **Une seule source de signaux pour la stratégie principale** : le moteur officiel
   (`scripts/incremental_engine.py`, utilisé par `scripts/day_plan.py`) et le suivi
   `scripts/frozen_15m_calls_trend.py`, sur les bougies 15m de TradingView.
   Les bougies 15m reconstruites à partir du 1m (dossier de travail) ne font **jamais**
   foi : le 05/11 elles ont donné un put à 15h45 au lieu de 16h45.
2. **« Exécute sur le fce1 »** : toujours lancer `day_plan.py` (ligne « Signal de la
   principale ») AVANT toute lecture 1m/5m, et annoncer d'abord ce signal.
3. **Indicateur Pine « Principale 15m »** : il sert d'alerte. En cas de différence avec
   le moteur officiel, c'est le moteur officiel qui compte, et la différence est corrigée.
4. **Données différées** (NQ1! ~10 min, NDX ~15 min) : jamais de décision en temps réel
   sur ces séries ; utiliser une série en temps réel (ex. CAPITALCOM:US100) en
   recalculant l'écart.
5. **Garde-fous** (`scripts/risk_guard.py`, mis à jour le 06/11/2026) : en ARGENT RÉEL,
   arrêt global si le résultat des 91 derniers jours atteint −500 €, arrêt du jour à −3R
   réalisés, pas d'ordre inverse après un stop sans signal du système (point 10). Pour la
   principale (sans argent) : arrêt du jour à −3R, pause si le suivi tombe 15R sous son
   plus haut.
    [Note du 22/12/2026, règle 98 : la fenêtre de 91 jours et la « tolérance de 500 € sur 3 mois » sont remplacées par la règle 16 (−500 € au total) ; aucune stratégie en argent réel depuis le 06/12 (règle 70).]
6. **Ordre minimum de 500 €** (courtage gratuit) : levier du turbo = (risque en € × cours /
   distance du stop en points) / 500.
7. **Tailles (remplacé le 06/11/2026 : capital 10 000 €, tolérance 500 € sur 3 mois)** :
   - swing : phase 1 en réel à **25 €** par trade, **5 positions au maximum** (priorité au
     RSI(2) le plus bas), chaque exécution notée dans `data/journal_swing.csv` avec le
     **cours de l'indice** (pas le prix du turbo) ; contrôle d'exécution à 30 trades ;
     frein à −10R ; phase 2 plafonnée à **37,5 €** (jamais 50 €) ;
   - principale : **sans argent**. L'audit du 06/11 lui donne environ 1 % de chances de
     passer sa règle séquentielle avec la condition D. Si elle y passait un jour, ce
     serait à **8-10 € par trade au plus** (à 25 €, une fenêtre de 3 mois sur quatre
     atteindrait −500 € avec le swing) ;
   - produit du swing : turbo call (infini de préférence), **ordre d'environ 500 €** (un peu
     plus au maximum, précision de l'utilisateur du 07/11), levier = exposition / 500 (≈ 1,2
     à 2,7 selon le stop), barrière à au moins 35 % du cours (levier ≤ 2,85) ; voir point 14.
    [Note du 22/12/2026, règle 98 : tailles remplacées par les règles 15 et 16, puis swing sans argent depuis le 06/12 (règle 70).]
8. **Réponses de l'utilisateur du 06/11/2026** (questions du groupe de travail) :
   - **perte maximale tolérée : 500 € sur 3 mois**, soit 20R à 25 €. Règle globale :
     si le résultat réel cumulé de TOUTES les stratégies en argent sur les 3 derniers
     mois atteint −500 €, tout s'arrête et on fait une révision avant de reprendre
     (les freins propres à chaque stratégie restent en place).
     Calcul descriptif (swing limité à 5 positions, 2012-2026, 1124 trades) : pire
     période de 3 mois −13R, 5e centile −6,4R, pire baisse −31,3R. À 25 € la pire
     période de 3 mois fait −325 € (compatible) ; à 1 % (50 €) elle ferait −650 €
     (incompatible). Taille maximale du swing compatible avec la tolérance :
     500 / 13 ≈ 38 € (0,75 %). La phase 2 du swing est donc plafonnée à 0,75 %.
   - **disponible à 17h25 et à 21h50** : contrôles avant clôture du swing à ces heures
     (indices européens, puis indices américains).
   - **spread payé sur les turbos : 0,01 €** (sur le prix du turbo), soit en points du
     sous-jacent 0,01 × parité (1 point CAC pour une parité de 100). Les coûts des
     modèles (0,05 % du sous-jacent pour le swing, environ 4 points CAC ; 1 et 3 points
     pour la principale) sont donc prudents, hors élargissement du spread à
     l'ouverture et autour des annonces.
    [Note du 22/12/2026, règle 98 : la « tolérance de 500 € sur 3 mois » était une mauvaise lecture, corrigée par la règle 16.]
9. **Capital porté à 10 000 € (06/11/2026, option D du groupe de travail).**
   Le risque par trade n'est PAS doublé : il reste borné par la tolérance de 500 € sur
   3 mois (pire période de 3 mois du swing : −13R).
   - swing phase 1 : **25 €** par trade (0,25 %), inchangé ; phase 2 : jusqu'à
     **37,5 €** (0,375 %) si le contrôle d'exécution passe ; 50 € (0,5 %) seulement si
     la tolérance est relevée à environ 650-700 € sur 3 mois ;
   - le capital supplémentaire sert à tenir les 5 positions avec peu ou pas de levier
     (environ 700 à 900 € d'exposition chacune, soit 3 500 à 4 500 € au total : ETF ou
     tracker, ou turbo de levier ≤ 1,5), ce qui réduit le risque de désactivation sur un
     écart d'ouverture ;
   - principale (sans argent jusqu'à son verdict) : même borne de 25 € par trade, et la
     règle globale −500 € sur 3 mois s'applique à l'ensemble.
    [Note du 22/12/2026, règle 98 : tailles remplacées par les règles 15 et 16 ; aucune stratégie en argent réel depuis le 06/12 (règle 70).]
10. **Réponses de l'utilisateur au coach de discipline (06/11/2026)** :
   - ordres réels hors système depuis le 22/10 : **zéro** (le compteur global de −500 € sur
     3 mois part donc de 0 €) ;
   - après une perte : « j'arrête, ou je reprends dans l'autre sens en espérant ». Règle
     ajoutée sur recommandation du coach : **après un stop, aucun ordre dans le sens inverse
     sans signal du système** (moteur officiel ou contrôle swing) ; un ordre inverse « en
     espérant » est un trade de revanche, il est interdit et noté au journal hors système
     s'il est passé quand même ;
   - temps disponible : variable selon les jours, souvent important. La routine reste de
     25 minutes environ (9h05, 17h25, 21h50, 22h15) ; le temps en plus sert au journal et
     à la revue du dimanche, pas à regarder le 1 minute.
11. **Frais de vente des turbos : 0 €** (confirmé par l'utilisateur le 06/11/2026 sur son avis
    d'opéré Boursorama). Achat et vente à 0 € pour les ordres >= 500 € : seul le spread
    (0,01 € sur le prix du turbo) coûte, ce qui reste sous les coûts des modèles. Le swing
    reste donc en turbos sur le compte-titres (avis du fiscaliste : le PEA n'exécute pas les
    signaux US de 22h et sa vente d'ETF serait payante).
12. **Discipline de recherche (audit complet du 06/11/2026, accord de l'utilisateur)** :
    - **moratoire** : aucune nouvelle idée de stratégie testée avant le verdict du test 4
      (P2, 150 trades) ;
    - au plus **une modification de règle par semaine**, décidée le dimanche, jamais en
      séance ni dans les 24 h qui suivent une perte ;
    - la règle et son critère sont commités et poussés dans un commit, le résultat (avec la
      sortie brute) dans un commit séparé ;
    - chaque test et chaque changement de règle de passage est inscrit dans
      `docs/registre_tests.csv` (seuil corrigé selon le nombre cumulé de tests).
    [Note du 22/12/2026, règle 98 : le moratoire est remplacé par la limite de la règle 29 (et n'a plus d'objet depuis la règle 57).]
13. **Routines** : la « checklist pré-séance CAC 8h50 » (ancien plan v3, 100 € par trade) est
    supprimée le 06/11/2026. Les semaines où la Bourse de New York ferme à 21h00 (heure de
    Paris : Europe et États-Unis pas encore ou plus à la même heure d'été), le contrôle swing
    US se fait à 20h42 (routine dédiée) ; `swing_preclose.py` affiche l'heure de clôture US.
    Audit complet : `docs/audit_complet_2026-11-06.md`.
14. **Ordre minimum de 500 € pour CHAQUE trade (rappel de l'utilisateur, 07/11/2026)** :
    - swing : ordre = max(500 €, exposition / 2,85), au levier exposition / ordre (précisé le
      07/11 : l'utilisateur engage environ 500 € par trade, un peu plus au maximum) ; le
      risque reste de 25 € tant que le levier choisi vaut exposition / ordre. **Le montant
      engagé n'est pas la perte** : la perte au stop vaut ordre × levier × distance du stop
      (500 € × 1,6 × 3,2 % ≈ 25 €). Un turbo de levier trop élevé pour l'ordre (ex. levier 3,5
      avec 500 € et un stop à 3,2 %) porterait le risque à ≈ 56 € : à éviter ;
    - quand l'exposition pour 25 € de risque est inférieure à 500 € (2,5 % des signaux,
      stops larges, surtout Nasdaq et FTSE MIB), l'ordre reste à 500 € au levier le plus bas
      disponible (~1) : le risque réel monte alors jusqu'à ~34 € (médiane ~27 €), accepté
      pour garder 100 % des signaux ; `swing_preclose.py` l'affiche ;
    - principale (si un jour en réel à 8-10 €) : ordre de 500 € minimum, levier =
      exposition / 500 (≈ 6 pour un stop CAC de 26 points à 10 €).
15. **Décision de l'utilisateur du 07/11/2026 : 500 € par ordre, au minimum.** Le turbo call
    au plus petit levier chez Boursomarkets est à environ 2,8 (CAC 40 : prix d'exercice
    5 250, échéance 19/03/2027, levier 2,79, barrière à 35 % sous le cours). Avec 500 €
    engagés, la perte au stop vaut 500 × 2,8 × distance du stop, **environ 40 à 50 € par trade
    (1R ≈ 45 €)** au lieu de 25 €. Historique du swing (2012-2026) à 44 € par R : gain moyen
    ≈ +211 € par an avant impôt, pire période de 3 mois ≈ −573 €, la limite de −500 € sur
    3 mois aurait été atteinte une fois en 14 ans (arrêt et révision), pire baisse ≈ −1 375 €.
    La limite globale reste fixée à −500 € sur 3 mois (l'utilisateur ne l'a pas changée) ;
    le frein du swing reste à −10R (≈ −450 €) ; plus de « phase 2 » : la taille ne monte pas
    au-delà. Si un turbo de levier plus bas apparaît, le prendre (perte plus faible).
16. **Correction de l'utilisateur du 07/11/2026 : « ce n'est pas 500 € sur trois mois, c'est au
    minimum 500 € par trade ».** Sa réponse « 500 € » du 06/11 désignait le montant minimum engagé par
    ordre, pas une perte tolérée sur 3 mois : la « tolérance de 500 € sur 3 mois » des points 5, 7, 8, 9
    et 15 était une mauvaise lecture. Question posée le 07/11 (« quelle perte totale en argent réel
    acceptez-vous avant d'arrêter tout et de faire le point ? ») : **−500 € au total**. Règle en vigueur :
    si le résultat réel cumulé de toutes les stratégies en argent depuis le premier trade atteint
    −500 €, tout s'arrête et on fait une révision avant de reprendre (`risk_guard.py`, sans fenêtre de
    3 mois). Les autres freins (swing −10R, arrêt du jour −3R, anti-revanche) restent en place.
17. **Signal « A CONFIRMER » du contrôle avant clôture (accord de l'utilisateur, dimanche 08/11/2026)** :
    le contrôle est suivi tel qu'il s'affiche, même quand il dit « A CONFIRMER » (cours à moins de
    0,3 % d'un seuil, environ une ligne sur deux au rejeu du 07/11). Le lendemain, on s'aligne sur le
    bilan de 22h15 : entrée faite mais que le modèle n'a pas prise → revente à l'ouverture suivante ;
    sortie manquée (le modèle est sorti à la clôture) → vente à l'ouverture suivante ; sortie faite
    alors que le modèle garde la position → pas de rachat. Chaque écart est noté au journal (colonne
    `ecart`) et compte dans le contrôle d'exécution à 30 trades. Le swing ne prend que des calls :
    les puts (règle miroir, RSI(2) > 90 sous la SMA200) ont été REJETÉS le 05/11 (425 trades,
    −11,7R à 0,05 %, 3 indices positifs sur 10 ; `scripts/test_swing_rsi2.py`), sans nouvel essai.
18. **Test 5 lancé le 08/11/2026 (moratoire levé pour ce seul test, à la demande explicite de
    l'utilisateur)** : seuil RSI(2) < 15 du swing, règle et critère figés avant (commit `Freeze test 5`) :
    **non adopté** (gain 117 % de la référence pour 120 % exigés, t = 2,06 pour 2,33). Le swing reste à
    RSI(2) < 10 ; le moratoire sur les autres idées reste en vigueur jusqu'au verdict du test 4.
19. **Test 6 lancé le 08/11/2026 (sur le feu vert explicite de l'utilisateur)** : seuil RSI(2) < 20 du
    swing, règle et critère figés avant (commit `Freeze test 6`) : **non adopté** (117 % du gain de
    référence pour 120 % exigés, t = 1,83 pour 2,39). Le swing reste à RSI(2) < 10, sans nouvel essai de
    seuil. Le moratoire reste en vigueur pour toute autre idée jusqu'au verdict du test 4.
20. **Test 7 lancé le 09/11/2026 (sur l'ordre explicite de l'utilisateur, moratoire levé pour ce seul test)** :
    petit écart d'ouverture (moins de 0,25 ATR) joué dans le sens de la tendance, règle et critère figés avant
    (commit `Freeze test 7`) : **rejeté** (425 trades, +4,0R à 1 pt, −13,5R à 3 pts, t = 0,35, sous le 95e centile
    du hasard). Aucun autre test d'écart d'ouverture. Le moratoire reste en vigueur pour toute autre idée jusqu'au
    verdict du test 4.
21. **Audit trade par trade de la principale (10/11/2026)** : `docs/audit_trades_principale_2026-11-10.md`
    (49 trades : 14 OK, 30 KO, 5 ouverts ; +13,2R dont +22,0R sur 4 trades). Recommandation appliquée à la
    demande de l'utilisateur : **aucune règle modifiée** ; la seule piste jamais testée (stop suiveur structurel)
    est figée comme test 8 (`docs/test_8_stop_suiveur_fige_2026-11-10.md`), **non lancée**, à lancer un
    dimanche sur ordre explicite. Les autres pistes sont déjà rejetées (sorties du 26/10, filtres de
    direction, entrée sur repli) ou déjà en suivi (variantes A, B, D, filtre delta).
22. **Test 9 figé et lancé le 13/11/2026 (sur l'ordre explicite de l'utilisateur, moratoire levé pour ce seul
    test)** : durée de la fenêtre balayage → retournement de la principale (1 h, 2 h, 6 h, 8 h face aux 4 h de
    référence), `docs/test_9_fenetre_fige_2026-11-13.md`, `scripts/frozen_15m_window.py`. **Suivi en avant
    uniquement** (trades entrés dès le 13/11 11h00), aucun résultat passé calculé ; verdict à 100 trades clos de
    la référence. **La principale n'est pas modifiée.** Le moratoire reste en vigueur pour toute autre idée
    jusqu'au verdict du test 4.
23. **Test 10 figé et lancé le 13/11/2026 (sur l'ordre explicite de l'utilisateur, moratoire levé pour ce seul
    test)** : les durées du test 9 refaites sur bougies de 5 et de 30 minutes (10 combinaisons face à la
    principale 15 minutes / 4 h), `docs/test_10_fenetre_unites_fige_2026-11-13.md`,
    `scripts/frozen_window_units.py`. **Suivi en avant uniquement** (trades entrés dès le 13/11 14h00), aucun
    résultat passé calculé ; verdict à 100 trades clos de la référence, seuil t ≥ 2,84. **La principale n'est
    pas modifiée.** Le moratoire reste en vigueur pour toute autre idée jusqu'au verdict du test 4.
24. **Audit du 14/11/2026 « plusieurs ordres sur un même indice » (à la demande de l'utilisateur)** :
    `docs/audit_ordres_multiples_2026-11-14.md`, mesures fixées avant le calcul. Trades simultanés (2, 3,
    sans limite), sortie partielle à +1R et renfort à +1R sur la principale : **aucune piste ne ressort, aucune
    règle modifiée**. Sur la version exécutable en turbo (D), aucun cas de trades simultanés depuis le 28/10.
25. **Audit du 14/11/2026, suite : règle d'alternance de l'utilisateur** (« après un call un put, après un put
    un call », jamais deux trades du même sens à la suite sur un indice), section 5 de
    `docs/audit_ordres_multiples_2026-11-14.md`. L'alternance stricte avec retournement (A+R) ressort sur les
    huit découpages (moins de trades, pire creux réduit de moitié) mais **n'est pas prouvée** (t ≤ 2,27, seuil
    3,22). **Aucune règle modifiée** ; à figer en suivi en avant seulement sur décision de l'utilisateur.
26. **Test 11 figé le 14/11/2026 (accord de l'utilisateur, moratoire levé pour ce seul test)** : règle
    d'alternance de l'utilisateur (alternance stricte avec retournement) sur les signaux de la principale,
    avec le filtre des calls (E1) et sans (E2), `docs/test_11_alternance_fige_2026-11-14.md`,
    `scripts/frozen_15m_alternance.py`. **Suivi en avant uniquement** (trades entrés dès le dimanche 15/11 à
    23h00), verdict à 100 trades clos par version, frein à −15R. **La principale n'est pas modifiée** et rien
    ne passe en argent réel. Le moratoire reste en vigueur pour toute autre idée jusqu'au verdict du test 4.
27. **Test 11 amendé le 14/11/2026, avant le départ du suivi (demande de l'utilisateur : « La même chose pour
    les puts »)** : version E3 ajoutée (alternance avec le filtre de tendance sur les calls ET sur les puts :
    puts seulement sous la moyenne 20 jours), même verdict ; E1 reste la version par défaut. Aucun trade en
    avant n'existait au moment de l'amendement.
28. **Contrôle du swing européen APRÈS la clôture (décision de l'utilisateur, dimanche 15/11/2026)** : la
    routine « Swing avant clôture Europe » passe de 17h12 à **17h55**, avec les cours de clôture définitifs
    (`scripts/swing_preclose.py --apres-cloture`). Raisons : le 13/11 la routine de 17h12 a tourné à 17h33,
    après la clôture ; avant la clôture le signal n'est jamais certain (16 désaccords sur 41 au rejeu du
    06/11) ; les cours du DAX et du SMI arrivent avec 15 minutes de retard chez TradingView, donc le
    contrôle de 17h12 les lisait à 16h57 ; les turbos retenus cotent jusqu'à 22h. L'ordre se passe dès la
    réponse de la routine. Journal : `prix_entree` = clôture de l'indice (le cours du signal), `heure_ordre`
    renseignée, prix du turbo noté. Le stop affiché est provisoire (ATR de la veille) : le bilan de 22h15
    donne le stop exact. La règle 17 (« À CONFIRMER ») ne concerne plus que les indices américains, dont le
    contrôle reste avant la clôture (21h42), puisque les turbos cessent de coter à 22h. Limite : l'écart
    entre la clôture et le cours réel au moment de l'achat n'est plus visible dans le cours d'indice du
    journal ; il se lit sur le prix du turbo et l'heure.
29. **Limite de recherche (décision de l'utilisateur, dimanche 15/11/2026 ; remplace le moratoire du
    point 12)** : **au plus un nouveau test par mois calendaire**, décidé un dimanche. Compte comme test tout
    calcul d'une règle ou d'une variante nouvelle, sur l'historique ou en suivi en avant, y compris dans un
    « audit ». Ne comptent pas : relire ou décrire des trades existants, corriger l'outillage, lancer les
    scripts déjà figés. Novembre 2026 est consommé (tests 9, 10, 11 et audits du 14/11) : prochain test
    possible à partir du 1er décembre 2026. **Avant d'exécuter une demande qui dépasse la limite, Claude le
    rappelle et n'exécute que si l'utilisateur confirme explicitement qu'il lève la limite pour ce test.** Le
    test 8 (figé, non lancé) compte comme le test du mois où il est lancé. Les autres règles du point 12
    restent : règle et critère dans un commit, résultat dans un autre, inscription au registre.
30. **Arrêt de la famille de la principale si la condition D est abandonnée (décision de l'utilisateur,
    dimanche 15/11/2026)** : si la variante D « exécutable turbo » est abandonnée selon sa règle
    séquentielle (cumul plafonné à 5R ≤ −15R à un moment quelconque, ≤ 0 à partir de 200 trades, ou 600
    trades sans passer), on arrête de lancer et de commenter : la principale (SMA20 et SMA10), les variantes
    A à D, les tests 8 à 11, le filtre delta et le pétrole. Ne sont pas concernés : le swing, « l'écart
    continue », P2, et le simple balayage (qui garde son verdict à 100 trades). `frozen_15m_variants.py`
    affiche le rappel dès que D est abandonnée.
31. **Règles de lecture du volume et de l'analyse de séance (décision de l'utilisateur, lundi 16/11/2026,
    après l'analyse de la séance du FCE1 en 1, 5, 15 et 30 minutes)** : ce sont des règles de **lecture**
    pour nos analyses et le suivi en direct. **Le volume n'entre dans aucune règle de stratégie** : aucune
    règle figée n'est modifiée, et ces règles ne sont pas un test (règle 29).
    1. **Le volume ne déclenche jamais un trade, il confirme ou il infirme.** Ordre de lecture fixe : le
       niveau, puis la réaction du prix sur ce niveau, puis le volume. Un pic sans niveau ni réaction est
       ignoré, quelle que soit sa taille.
    2. **Le volume se compare à la normale de son heure, jamais aux bougies précédentes.** Référence : la
       médiane du même créneau (heure de Paris) sur les séances passées (60 en 5 et 15 minutes, l'historique
       disponible en 1 minute), avec le rang. **Anormal seulement au-delà du 90e rang (fort) ou en deçà du
       10e (faible).** Raison : le 16/11, les « pics » lus à 9h00, 15h30 et 17h30 (dont un « climax de 11× »
       à 17h34) étaient au niveau ou sous la normale de leur heure. Le suivi en direct affiche cette mesure
       (ligne « Volume » de `scripts/live_fce1_turbo.py`).
    3. **Minutes exclues de la lecture** (volume et mèches ne sont pas des signaux) : les enchères
       d'ouverture (9h00) et de clôture (17h30 à 17h35) du cash, l'ouverture de Wall Street (15h30) et
       les quelques minutes autour d'une publication macro du calendrier.
    4. **Les niveaux clés sont listés avant 9h00** dans le plan de journée (plus haut et plus bas de la
       veille, poches de liquidité, plus haut et plus bas sur 20 jours), puis complétés au fil de la séance
       par le plus haut et le plus bas du jour. Un pic de volume ne compte que s'il se produit tout près
       d'un de ces niveaux. Le 16/11, sur 8 épisodes de volume anormalement fort en 1 minute, les 3 utiles
       étaient sur un niveau et les 5 autres au milieu du range ou du drapeau.
    5. **Une réaction du prix est exigée dans la même minute ou la suivante** : une grande mèche contre le
       mouvement au niveau (absorption) ou une clôture au-delà du niveau (initiative). Sinon, le volume ne
       compte pas.
    6. **On compte des épisodes, pas des minutes** : des pics à moins de 5 minutes d'écart forment un seul
       épisode.
    7. **Pour le jeu réel, le volume se lit sur les bougies de 15 minutes** (ligne « Volume » du suivi). La
       bougie de 1 minute sert à comprendre une séance après coup, pas à décider : latence et écart de prix
       d'un turbo.
    8. **Le cache de 1 minute est rafraîchi** pour viser au moins 60 séances d'historique (43 au 16/11).
    9. **Toute lecture de séance faite après coup le dit** : critères choisis en connaissant la fin, une
       seule séance, aucune valeur de test. Les cibles et les bords de range utilisés sont ceux **connus au
       moment de l'entrée**, jamais un sommet ou un creux apparu ensuite.
    Une règle de trading tirée de ces lectures (par exemple « volume anormalement faible à l'approche d'un
    bord du range, jouer le retour ») serait un nouveau test au sens de la règle 29 : définitions écrites
    avant, décision un dimanche, au plus tôt en décembre 2026, jugement sur au moins une centaine
    d'épisodes au seuil du registre.
    **Complément du 20/11/2026 (décision de l'utilisateur : « Oui les 2 ») : semaine d'échéance du future.**
    Le future CAC 40 expire le 3e vendredi du mois à 16h. Pendant la semaine d'échéance, les échanges passent
    sur le contrat suivant alors que FCE1! reste sur le contrat sortant jusqu'au jour d'échéance : son volume
    s'effondre (19/11 : 13 260 contrats sur novembre contre 32 519 sur décembre ; la « baisse sans vendeurs »
    lue ce jour-là était un artefact, avec les contrats cumulés la baisse de 16h30 à 18h30 s'est faite sur un
    volume anormalement fort, rangs 90 à 98). Outillage (ce n'est pas un test, règle 29) :
    `scripts/volume_normal.py` (et la ligne « Volume » de `scripts/live_fce1_turbo.py`) calcule la normale
    hors semaines d'échéance (du lundi au vendredi d'échéance) et, pendant une semaine d'échéance, ajoute au
    volume de FCE1! celui du contrat suivant (`EURONEXT:FCE<code mois><année>`, par exemple
    `EURONEXT:FCEZ2026`, un appel de plus, ingéré sous ce nom) ; sans lui, la lecture est marquée « non
    fiable ». La fenêtre du règlement final (15h40-16h le jour d'échéance) s'ajoute aux minutes exclues. Les
    niveaux de `data/niveaux_cles.csv` portent le nom du contrat quand il diffère de FCE1! (par exemple
    `FCEZ2026` le 20/11, décembre = novembre + 7,5 points).
32. **Signaux swing du 17/11/2026 non reçus à temps : comptés comme manqués (décision de l'utilisateur,
    jeudi 19/11/2026, « Les compter comme manquer »)** : les 4 entrées à la clôture du 17/11 (Euro Stoxx 50
    6212,12, FTSE MIB 50845,80, DAX 26045,37, CAC 40 8216,78) n'ont pas été transmises le soir même (quota
    journalier de TradingView épuisé, contrôle de 17h55 et bilan de 22h15 sans données). Elles ne sont pas
    achetées avec retard. Le modèle figé les garde comme positions prises (règles inchangées : elles
    occupent leur place, l'indice reste OCCUPÉ, et la limite de 5 positions joue jusqu'à leur sortie) ; elles
    comptent comme non exécutées dans le contrôle d'exécution à 30 trades. Rien n'est écrit au journal
    `data/journal_swing.csv` pour ces signaux (aucune exécution). Cette décision vaut pour ces 4 signaux ;
    une règle générale pour les signaux manqués reste à décider par l'utilisateur.
    Le signal S&P 500 du 16/11/2026 (entrée 7416,59, stop 7136,83, transmis par le bilan du 16/11) n'a pas
    été acheté non plus (l'utilisateur, 19/11/2026 : « Non je n'ai rien acheté ») : même traitement, non
    exécuté, rien au journal, le modèle le garde. Au 19/11, aucune position réelle n'est ouverte.
33. **Signal swing non exécuté le jour même : jamais acheté après coup (décision de l'utilisateur, jeudi
    19/11/2026, « Oui, en faire la règle générale »)** : un signal d'entrée du swing qui n'est pas exécuté le
    soir du signal (avant 22h, heure de fin de cotation des turbos), quelle qu'en soit la raison (signal non
    transmis, données indisponibles, absence, choix de ne pas le prendre), n'est jamais acheté les jours
    suivants. Il est compté comme manqué : rien au journal `data/journal_swing.csv`, non exécuté dans le
    contrôle d'exécution à 30 trades. Le modèle figé n'est pas modifié : il garde la position, qui occupe
    sa place (indice OCCUPÉ, limite de 5 positions) jusqu'à sa sortie selon ses règles. Les cas du 16/11
    (S&P 500) et du 17/11 (règle 32) en sont la première application.
34. **Budget d'appels TradingView (décision de l'utilisateur, jeudi 19/11/2026, « Allège les routines pour
    rester sous le quota »)** : l'abonnement autorise environ 50 appels par jour (et environ 25 par minute) ;
    les 17 et 18/11, le quota épuisé a fait échouer les contrôles swing et le bilan du soir. Priorité aux
    appels du swing en argent réel. Budget d'une journée de semaine : plan du matin 4 appels (CAC seul en
    données fraîches, Nasdaq et pétrole depuis le cache de la veille, plus d'actualités ni de calendrier des
    résultats), contrôles swing 1 appel chacun, bilan du soir 34 appels (par groupes de 10, swing d'abord),
    données 1 minute 5 appels les mardi, mercredi et jeudi (US mardi et jeudi, Europe mercredi) et 10 le
    samedi, CAC40 cash 1 minute le samedi seulement. Les demandes en direct (lecture minute par minute)
    coûtent un appel par point : au plus 15 minutes, ou un point toutes les 5 minutes.
    [Note du 22/12/2026, règle 98 : la priorité « swing en argent réel » n'a plus d'objet (règle 70) ; ordre de priorité actuel du bilan : FCE1, les 9 autres marchés, les indices du swing, le pétrole. En pratique, la limite tombe vers 44 appels sur 24 heures glissantes (21/12 : 12 en journée et 32 au bilan) : le bilan a été incomplet les 18 et 21/12 (swing et pétrole manquants).]
35. **Fenêtre des analyses du FCE1 : 8h00-22h00 (décision de l'utilisateur, jeudi 26/11/2026, « Les horaires
    du fce1 vont de 8h00 à 22h, prends-le en compte pour toutes les analyses »)** : toutes les analyses de
    séance, cartes de niveaux et tableaux de puts et calls après coup couvrent la séance complète du contrat
    à terme, de 8h00 à 22h00 (heure de Paris), et non plus 9h15-17h35. Les périodes 8h00-9h00 et
    17h35-22h00 sont lues et comptées, avec la mention « peu échangé » (moins d'ordres, clôtures moins
    fiables). Restent exclues pour une entrée : la minute de 9h00 (ouverture du cash), 15h30-15h45
    (ouverture américaine), 17h30-17h35 (fixing de clôture) et 15 minutes avant et après une annonce
    (règle 31). Les niveaux du FCE1 sont donnés avec l'équivalent du CAC 40 cash (écart future - cash) quand
    une analyse sert aux turbos. Cette règle d'analyse ne modifie aucune stratégie figée : la principale,
    ses variantes (D garde ses entrées 8h-21h30), le swing et les tests en cours restent inchangés.
36. **Test 12 hors limite de novembre (décision de l'utilisateur, jeudi 26/11/2026, « Les 2 »)** :
    l'utilisateur lève la limite de la règle 29 pour un seul test supplémentaire en novembre, le test 12
    « retournement confirmé sur une borne » (`docs/test_12_retournement_bornes_fige_2026-11-26.md`). La
    limite de décembre reste entière (un test, décidé le dimanche 6/12). Aucun argent réel, aucune
    stratégie figée modifiée.
37. **Méthode des tableaux intraday du FCE1 après coup (décision de l'utilisateur, vendredi 27/11/2026,
    « Entrées dès 8h00 » puis « Enregistre tout cela pour les fois suivantes »)** : chaque analyse de séance
    du FCE1 avec tableau de puts et calls suit le modèle `docs/analyse_fce1_2026-11-27.md` :
    (a) données exactes 1 minute (pas la capture), **double contrôle** par deux calculs indépendants
    (`scripts/lecture_fce1_jour.py`) avant de donner un résultat ; (b) d'abord la journée réelle (grands
    mouvements et où ils ont tourné), puis les figures et la structure, puis le tableau ; (c) tableau avec
    les lignes ACHAT et VENTE séparées, les colonnes CALL et PUT côte à côte, l'heure, le niveau FCE1 et son
    équivalent cash, et pour chaque entrée : bougie 15m, indicateurs (RSI(14), moyenne exponentielle 20,
    moyenne 50 en 15m, prix moyen pondéré depuis 8h, volume rapporté aux 20 bougies précédentes),
    support / résistance et figure, lecture smart money (balayage de liquidité, cassure ou changement de
    structure, trou de cotation, dernière bougie opposée), cause et conséquence ; (d) **entrées dès la
    clôture de 8h15**, y compris 8h45, 9h00 et autour des annonces du matin (ces entrées sont signalées
    « annonce » ou « 9h00 ») ; restent signalées comme exclues 15h30-15h45, 17h30-17h35 et les annonces
    après 9h15 (règles 31 et 35) ; (e) méthode : niveaux connus la veille (`data/niveaux_cles.csv`), entrée
    à la clôture 15m après un retournement ou une cassure sur une borne, stop 2 points derrière, sortie à la
    première zone touchée (depuis l'intérieur d'une zone : son bord opposé), pas de trade si la cible est à
    3 points ou moins, 3 points de frais (1 point depuis la règle 41 ; entrée à la minute depuis la règle 43), une position à la fois ; **passer en revue tous les creux et
    sommets qui touchent une borne** (creux ou sommets égaux, creux montants) avant de donner le tableau ;
    (f) enregistrer ensuite dans `data/niveaux_cles.csv` SEULEMENT les supports, résistances et pivots les
    plus importants (décision du 27/11 : « seulement les supports résistances et pivot les plus importants
    sont à enregistrer »), en pratique 3 à 5 niveaux, chacun avec sa zone de stops probable (déduite, pas
    observée : juste au-delà des plus hauts et plus bas, sommets ou creux égaux, chiffres ronds et bornes
    cassées ; décision du 27/11 « Oui ajoute la zone de stops probable »). C'est une lecture après coup :
    pas un signal, pas un test (règle 29), aucun ordre sur capture ; aucune stratégie figée n'est modifiée.
38. **Test 13 hors limite de novembre (décision de l'utilisateur, dimanche 29/11/2026, « Cas 2 » : « Je lève
    la limite pour B4 en plus, comme le test 12 »)** : l'utilisateur lève la limite de la règle 29 pour un
    seul test supplémentaire en novembre, le test 13 « cassure puis retest d'une borne »
    (`docs/test_13_cassure_retest_fige_2026-11-28.md`), calculé le 29/11 sur les données en cache jusqu'au
    vendredi 27/11 inclus. La limite de décembre reste entière (un test, décidé le dimanche 6/12). Aucun
    argent réel, aucune stratégie figée modifiée.
39. **Test 14 hors limite de novembre (décision de l'utilisateur, dimanche 29/11/2026, « Cas 2 et OK »)** :
    l'utilisateur lève la limite de la règle 29 pour un test supplémentaire en novembre, le test 14 « swing
    force de la bougie (IBS) » (B1, `docs/test_14_ibs_swing_fige_2026-11-29.md`), et valide les 9 points
    proposés. Calcul le 29/11 sur les données journalières jusqu'au 27/11 inclus. La limite de décembre reste
    entière (un test, décidé le dimanche 6/12). Aucun argent réel, aucune stratégie figée modifiée (le swing
    RSI(2) en réel est inchangé).
40. **Test 15 hors limite de novembre (décision de l'utilisateur, dimanche 29/11/2026, « Cas 2, OK, pas de
    courtage »)** : l'utilisateur lève la limite de la règle 29 pour un test supplémentaire en novembre, le
    test 15 « tenue de nuit » (B2, `docs/test_15_tenue_de_nuit_fige_2026-11-29.md`), et valide la fiche :
    écart achat-vente des turbos 0,01 € (donné par l'utilisateur), frais retenus 0,02 % par nuit, pas de
    courtage. Calcul le 29/11 sur les données journalières jusqu'au 27/11. La limite de décembre reste
    entière (un test, décidé le dimanche 6/12). Aucun argent réel, aucune stratégie figée modifiée.
41. **Frais réels des turbos (décision de l'utilisateur, dimanche 29/11/2026, « Modifie les frais ils sont de
    0.01 », puis « a et b »)** : écart achat-vente de 0,01 € par turbo, sans courtage. (a) Les tableaux de
    puts et calls après coup du FCE1 (règle 37, skill `analyse-fce1`) comptent désormais **1 point** de frais
    par trade (turbo CAC, parité 100 : 0,01 € = 1 point), au lieu de 3 ; les tableaux déjà publiés et les
    verdicts des tests 12 et 13 restent à 3 points (calculés avant). (b) Swing RSI(2) recalculé pour
    information (règle et verdicts inchangés, journal et suivi toujours à 0,05 % et 0,10 %), historique
    2012-2026, 1332 trades : +92,5 R à 0,05 % ; +102,1 R avec l'écart réel de 0,01 € par indice ; +90,6 R avec
    l'écart et un financement des turbos estimé à 3 % par an sur le prix d'exercice (4,4 jours de détention
    en moyenne). Les 0,05 % retenus étaient donc réalistes une fois le financement compté. Le FTSE MIB est
    plus cher (0,03 €, parité 1 000 : +2,6 R au lieu de +5,2 R).
42. **Rejeu causal et journal des trades perdants (décision de l'utilisateur, dimanche 29/11/2026, « Oui »
    à « que la skill analyse-fce1 alimente ce journal automatiquement »)** : chaque analyse de séance du FCE1
    (règle 37) est complétée par le rejeu minute par minute sans regarder la suite
    (`scripts/rejeu_fce1.py`, niveaux de la veille, 1 point de frais), qui fait foi face au tableau fait
    après coup ; chaque trade perdant du rejeu est ajouté avec sa cause à `data/journal_perdants_fce1.csv`.
    C'est un constat, pas une règle de trading : tout filtre tiré de ce journal serait un nouveau test
    (règle 29). Aucune stratégie figée n'est modifiée.
43. **Décisions à la minute, plus à la clôture de 15 minutes (décision de l'utilisateur, dimanche 29/11/2026,
    « Ne plus prendre les décisions sur le 15 minutes »)** : dans les analyses de séance du FCE1, les tableaux
    de puts et calls et les rejeux (règles 37 et 42), une entrée se décide à la clôture de CHAQUE minute, sur
    une bougie glissante faite des 15 dernières minutes, quand la clôture de la minute franchit le niveau ;
    stops, cibles, frais (1 point) et le reste de la méthode ne changent pas. Le résultat présenté d'une séance
    est celui de la version minute de `scripts/rejeu_fce1.py`. Les versions 15 minutes (base et filtrée) ne
    servent plus qu'à la comparaison du test 16 jusqu'à son verdict (suivi en avant inchangé). Les analyses
    et tableaux déjà publiés restent tels quels. Ce n'est pas une règle de trading : aucun signal, aucun
    argent réel ; aucune stratégie figée n'est modifiée.
44. **Version minute rejouée sur la semaine du 23 au 27/11 (dimanche 29/11/2026)** : après deux rappels de
    la règle 29, l'utilisateur a répété « Rejoue le fce1 minutes par minutes sur la semaine écoulée » ; sa
    demande vaut levée de la limite pour ce seul calcul d'information. La version minute (règle 43, test 16)
    n'est pas modifiée après ce résultat ; son verdict reste jugé en avant à partir du 30/11.
45. **Test 16 : ajout de R1 et retrait de F3 avant le départ du suivi (décision de l'utilisateur, dimanche
    29/11/2026, « option 1 avec R1, retirer F3 »)** : une quatrième version est suivie en avant à partir du
    30/11, la version minute + R1 (pas de retournement, rejet ou rebond, contre le mouvement des 60 dernières
    minutes ; cassures non concernées) ; le filtre F3 (compression) est retiré de la version filtrée, qui
    garde F1 et F4. Raison : relecture des 100 trades de la semaine (contre la dernière heure : 56 % de
    perdants, −201,5 ; « compression contre le trade » : 17 % de perdants). Plus aucun changement jusqu'au
    verdict. Aucun argent réel, aucune stratégie figée modifiée.
46. **Quatre versions du test 16 rejouées sur la semaine du 23 au 27/11 (décision de l'utilisateur, dimanche
    29/11/2026, « Je lève la limite »)** : calcul d'information seulement, sur les séances d'où viennent R1 et
    le retrait de F3 (résultat flatteur par construction). Aucune version n'est modifiée après ce résultat ;
    le verdict du test 16 reste jugé en avant à partir du 30/11.
47. **Règles R2 à R6 rejouées une à une avec R1 sur la semaine du 23 au 27/11 (dimanche 29/11/2026, « Je lève
    la limite »)** : après le rappel de la règle 29, l'utilisateur a levé la limite pour ce seul calcul
    d'information (« Rejoue chaque règle et compare les résultats […] R1 avec R2 compare avec le résultat R1 »).
    Chaque règle proposée (R2 RSI ou stochastique extrême, R3 stop de plus de 20 points, R4 fixing 17h15-17h45,
    R5 clôture à moins de 2 points au-delà du bord, R6 pas de retour sur une zone qui vient de perdre) est
    ajoutée seule à la version minute + R1, par une copie de l'outil (`scripts/rejeu_fce1.py` n'est pas
    modifié). Résultat flatteur par construction (mêmes séances que celles d'où viennent les règles). Aucune
    version du test 16 n'est modifiée ; adopter une de ces règles serait un nouveau test, décidé un dimanche.
48. **R2, R3, R5 et R6 ajoutées une à une à R1 + R4 sur la semaine du 23 au 27/11 (dimanche 29/11/2026, « a, je
    lève la limite »)** : après le rappel de la règle 29, l'utilisateur a levé la limite pour ce seul calcul
    d'information (quatre variantes). Même copie de l'outil que la règle 47 ; `scripts/rejeu_fce1.py` n'est pas
    modifié. Résultat flatteur par construction. Aucune version du test 16 n'est modifiée ; adopter R4 ou une
    combinaison serait un nouveau test, décidé un dimanche.
49. **R1 + R4 retenues pour la suite (décision de l'utilisateur, dimanche 29/11/2026, « On retient donc r1 + r4
    pour la suite », puis « 1a, 2a »)** : (1a) une cinquième version est suivie en avant dans le test 16 à
    partir du 30/11, la version minute + R1 + R4 (la version minute + R1 sans aucune entrée à la clôture d'une
    minute comprise entre 17h15 et 17h45, fixing), en plus des quatre autres ; même critère (contrôle à 30
    trades, verdict à 100, t ≥ 2) et, pour information, écart avec minute + R1. Cette décision remplace, pour ce
    seul ajout, le « plus aucun changement jusqu'au verdict » de la règle 45. (2a) Dans les analyses de séance
    du FCE1 (règles 37, 42 et 43), le résultat présenté est celui de la version minute + R1 + R4 de
    `scripts/rejeu_fce1.py` ; les autres versions servent de comparaison, et le tableau après coup écarte
    aussi les retournements contre la dernière heure et les entrées 17h15-17h45. Fiche :
    `docs/test_16_filtres_en_avant_fige_2026-11-29.md` (amendement 4). Plus aucun changement jusqu'au verdict.
    Ce n'est pas une règle de trading : aucun signal, aucun argent réel ; aucune stratégie figée modifiée.
50. **Cinq versions du test 16 rejouées sur les trois dernières semaines (dimanche 29/11/2026, « Je lève la
    limite »)** : calcul d'information sur les séances rejouables du 9 au 27/11 (17, 18, 20, 23, 25, 26 et
    27/11 ; les autres n'ont pas de niveaux fixés avant 8h00 et ne sont pas reconstruites après coup), avec
    l'outil figé. Détail : `docs/rejeu_fce1_trois_semaines_2026-11-29.md`. Aucune version n'est modifiée après
    ce résultat ; le verdict du test 16 reste jugé en avant à partir du 30/11.
51. **Pistes de la partie C des candidats du 6/12 rejouées sur les 7 séances (dimanche 29/11/2026, « b, je
    lève la limite »)** : calcul d'information, par une copie de l'outil (contrôlée identique à l'outil figé
    pour minute + R1 et minute + R1 + R4), de R1 étendue aux cassures, de deux entrées au plus par zone et par
    jour, des deux ensemble, et du résultat en R à risque constant. Les pistes viennent de ces mêmes séances
    (résultat flatteur partout). `scripts/rejeu_fce1.py` et le test 16 ne sont pas modifiés. Détail :
    `docs/rejeu_fce1_trois_semaines_2026-11-29.md`.
52. **R7 rejouée avec R1 et avec R1 + R4 sur les 7 séances (dimanche 29/11/2026, « Je lève la limite »)** :
    calcul d'information. R7, figée avant le calcul : pas de cassure si la borne cassée a été franchie 2 fois
    ou moins dans la séance avant la minute de cassure (clôtures 1 minute depuis 8h00), ni si la clôture de la
    minute de cassure est à 2 points ou moins du plus haut du jour (call) ou du plus bas du jour (put), ou
    au-delà ; retournements non concernés. Critère tiré de ces mêmes séances (résultat flatteur). Copie de
    l'outil contrôlée identique à l'outil figé ; `scripts/rejeu_fce1.py` et le test 16 ne sont pas modifiés.
53. **Trois versions assouplies de R7 rejouées sur les 7 séances (dimanche 29/11/2026, « les trois, je lève la
    limite »)** : calcul d'information, figé avant le calcul. Une cassure est bloquée : R7a si la minute de
    cassure clôture à 2 points ou moins de l'extrême du jour (ou au-delà) ; R7b si la borne n'a jamais été
    franchie avant dans la séance ; R7c si les deux conditions de R7 sont réunies à la fois (2 franchissements
    ou moins avant ET près de l'extrême du jour). Chacune avec R1 et avec R1 + R4. Versions réglées sur les
    séances où R7 venait d'échouer (résultat flatteur, risque de hasard élevé). Copie de l'outil contrôlée ;
    `scripts/rejeu_fce1.py` et le test 16 ne sont pas modifiés ; une éventuelle adoption serait un nouveau
    test décidé un dimanche.
54. **R1 + R7c ajoutée au suivi du test 16 (décision de l'utilisateur, dimanche 29/11/2026, « Ajoute R1 + R7c au
    suivi du test 16 »)** : une sixième version est suivie en avant à partir du 30/11, la version minute + R1
    + R7c (minute + R1 sans cassure qui soit à la fois un premier passage, borne franchie 2 fois ou moins
    avant dans la séance, ET faite à 2 points ou moins de l'extrême du jour ; pas de R4). Même critère que les
    autres versions (contrôle à 30 trades, verdict à 100, t ≥ 2) ; pour information, écart avec minute + R1 et
    avec minute + R1 + R4. Le résultat présenté des analyses de séance reste minute + R1 + R4 (règle 49).
    Cette décision remplace, pour ce seul ajout, le « plus aucun changement jusqu'au verdict » des règles 45 et
    49. Contrôle de l'outil : les 7 séances rejouables redonnent 65 trades, +279,75 (résultat flatteur : R7c a
    été réglée sur ces séances, règle 53). Fiche : `docs/test_16_filtres_en_avant_fige_2026-11-29.md`
    (amendement 5). Aucun argent réel ; aucune stratégie figée modifiée.
55. **Sept versions d'information ajoutées au suivi du test 16 (décision de l'utilisateur, dimanche 29/11/2026,
    « Et si on enregistre les 10 pour comparaisons », puis « a »)** : à partir du 30/11, `scripts/rejeu_fce1.py
    --suivi` enregistre aussi, SANS verdict, minute + R1 + R4 + R7c, + R4 + R7b, + R4 + R7a, minute + R1 + R7a,
    + R7b, + R7 et + R4 + R7 (définitions de R7, R7a, R7b, R7c : règles 52 et 53). Elles apparaissent dans le
    classement de chaque contrôle, pour comparaison. Le verdict reste réservé aux six versions jugées (base,
    filtrée, minute, minute + R1, minute + R1 + R4, minute + R1 + R7c), avec le résultat présenté inchangé
    (minute + R1 + R4, règle 49). Faire passer une version d'information en version jugée demande une décision
    écrite un dimanche, puis sa propre période en avant comptée à partir de cette décision. Contrôle de
    l'outil : les sept versions redonnent sur les 7 séances rejouables les chiffres des règles 52 et 53. Aucun
    argent réel ; aucune stratégie figée modifiée.
56. **Swing : exécution réelle et 3 positions au plus (décision de l'utilisateur, dimanche 29/11/2026, « 1a avec 3
    positions »)** : à la suite de l'audit du 29/11 (`docs/audit_strategies_2026-11-29.md` : 0 signal exécuté sur
    5, et 5 R perdus en une journée par le modèle le 20/11, 45 % de la limite globale), les prochains signaux du
    swing sont exécutés réellement le soir du signal et notés au journal `data/journal_swing.csv` (règles 32 et
    33 inchangées). À partir des signaux de la clôture du lundi 30/11/2026, le modèle tient **3 positions
    ouvertes au plus** au lieu de 5 (même ordre de priorité : signaux d'une même clôture par RSI(2) le plus bas ;
    un signal qui trouve 3 positions ouvertes est ignoré). Les trades antérieurs du modèle ne changent pas.
    `frozen_swing_rsi2.py` et `swing_preclose.py` appliquent la limite ; le contrôle de référence n'est pas
    touché. Les autres règles du swing (500 EUR par ordre, turbo au plus petit levier, frein à −10 R, limite
    globale de −500 EUR) ne changent pas.
    [Note du 22/12/2026, règle 98 : l'exécution réelle du swing est remplacée par la règle 70 (suivi sans argent depuis le 06/12) ; la limite de 3 positions reste dans le modèle.]
57. **Arrêt de P2 et de l'alternance E1 et E3 (décision de l'utilisateur, dimanche 29/11/2026, « 5 »)** : suivis
    trop lents pour conclure (P2 : 8 trades en 3 semaines pour un verdict à 150 ; E1 : 5 trades et E3 : 6 pour un
    verdict à 100). Ils sont arrêtés sans verdict : ne plus les lancer ni les commenter (les scripts affichent
    « ARRÊTÉ » et leurs chiffres pour information seulement). L'alternance E2 continue. Le moratoire lié au
    verdict du test 4 (P2) n'a plus d'objet : la limite de la règle 29 s'applique aux nouvelles idées.
58. **Écart continue : verdict CONFIRMÉE, sans argent, suivi prolongé (décision de l'utilisateur, dimanche
    29/11/2026, « 2 »)** : la règle fixée avant le suivi (au moins 100 trades clos, net > 0 à 1 et à 3 points, t à
    1 point ≥ 1,65) est remplie au 100e trade clos, le 26/11 à 12h00 (102 trades clos à cette heure : +10,01 R,
    +6,67 R à 3 points, t 1,82). Le verdict est lu une seule fois, à ce moment (script corrigé comme celui du
    simple balayage). Aucun argent réel : le seuil de t est bas face au nombre de décisions du registre. Suivi
    prolongé sur une période nouvelle : trades entrés à partir du 30/11/2026, mêmes critères, lus une fois au
    100e trade clos. Seule une nouvelle décision écrite, après ce second verdict, pourrait ouvrir la question
    de l'argent réel.
59. **Rejeu automatique du FCE1 chaque soir pour le test 16 (décision de l'utilisateur, dimanche 29/11/2026, « 6 »,
    et « Les heures du fce1 se font de 8h00 à 22h »)** : une tâche programmée du lundi au vendredi à 22h20 (après
    la fin de séance du FCE1 à 22h00 et le bilan de 22h15) : (1) récupère les barres 1 minute du FCE1 de la
    séance (1 appel TradingView) et les ingère dans le cache ; (2) récupère les heures des annonces de forte
    importance du jour (1 appel) ; (3) lance `scripts/rejeu_fce1.py AAAA-MM-JJ --annonces ... --suivi` sur la
    séance de 8h00 à 22h00 (entrées de 8h15 à 21h30, sortie au plus tard à 22h00) ; (4) enregistre dans
    `data/niveaux_cles.csv` les 3 à 5 niveaux les plus importants pour la séance suivante, avec leur zone de
    stops (skill `analyse-fce1`, section 6) ; (5) commit et push ; (6) donne en quelques lignes les six versions
    jugées et le classement des sept versions d'information. Budget : 2 appels de plus par jour (environ 44 sur
    50). Les trades perdants ne vont pas au journal tant que l'utilisateur ne l'a pas décidé.
    [Note du 22/12/2026, règle 98 : les perdants vont au journal depuis la règle 60 ; budget réel : voir la note de la règle 34.]
60. **Perdants de la version présentée au journal, pour améliorer la stratégie (décision de l'utilisateur, lundi
    30/11/2026, « Ok prise en compte des perdants et leurs raisons pour améliorer la stratégie »)** : chaque trade
    perdant de la version minute + R1 + R4 (résultat présenté, règle 49) est ajouté à
    `data/journal_perdants_fce1.csv` avec un type de cause court et réutilisable et un détail vérifié dans les
    données (source « rejeu minute + R1 + R4 (version presentee, regle 49) » ; une ligne par date, source et
    heure d'entrée, jamais deux fois). Ajout fait le 30/11 : les 24 perdants des 7 séances rejouées le 29/11 et
    les 2 perdants du 30/11 jusqu'à 10h10 ; ensuite chaque soir par la tâche de 22h20 (règle 59). Usage : le
    journal est relu à chaque contrôle du test 16 (30 trades) et un dimanche par mois ; les causes qui se
    répètent deviennent des candidats écrits. En tirer un filtre reste un nouveau test (règle 29), décidé un
    dimanche et suivi en avant à côté du test 16 ; aucune version du test 16 n'est modifiée en cours de suivi.
61. **Correction D1 de l'outil de rejeu du FCE1, suivi du test 16 relancé (décision de l'utilisateur, mardi 01/12/2026,
    « Correction à », réponse « a » à la question posée après la revue des perdants
    `docs/revue_perdants_fce1_2026-12-01.md`)** : dans `scripts/rejeu_fce1.py`, un retournement n'est accepté que si
    le prix **arrive du bon côté de la zone**, comme le dit le texte de la règle (« la bougie monte jusqu'à une
    zone ») : la bougie de décision (bougie 15m, ou bougie glissante des 15 dernières minutes en version minute) a
    **ouvert au plus au haut de la zone pour un put** et **au moins au bas de la zone pour un call**. Une traversée
    venue de l'autre côté n'est plus un retournement (stop placé à l'autre bout de la fenêtre) ; elle reste une
    cassure si elle franchit le bord de 3 points (règle inchangée). Correction d'outillage (le code ne faisait pas ce
    que la règle écrite dit) : elle ne compte pas dans la limite de la règle 29, mais elle change les versions jugées
    du test 16 en cours de suivi ; donc : (1) elle s'applique à TOUTES les versions (base, filtrée, minute, minute +
    R1, minute + R1 + R4 présentée, minute + R1 + R7c, et les sept versions d'information) ; (2) **le suivi en avant
    du test 16 repart le 01/12/2026** (contrôle à 30 trades, verdict à 100, mêmes critères) ; les trades du 30/11
    calculés avec l'ancienne détection sont archivés dans `data/suivi_test16_filtres_avant_d1.csv` et ne comptent
    pas ; (3) l'option `--avant-d1` rejoue l'ancienne détection pour reproduire les résultats passés (rejeux du
    29/11, règles 47 à 55) ; `--suivi` la refuse ; (4) le journal des perdants garde les lignes antérieures telles
    quelles (constat de l'ancien outil) ; pour le 01/12, les perdants qui n'existent qu'avec l'ancienne détection
    portent la source « rejeu minute + R1 + R4 avant correction D1 (regle 61) ». Les défauts D2 à D4 et les
    évolutions de la revue ne sont pas appliqués : D2 et D4 restent à décider ; toute évolution qui change une règle
    reste un nouveau test (règle 29).
62. **Indicateur LuxAlgo écarté des analyses (décision de l'utilisateur, mardi 01/12/2026, « Ne prends plus en compte
    Luxalgo »)** : les zones et pourcentages de l'indicateur « Institutional Order Flow Strength Classifier »
    (LuxAlgo, version d'origine ou corrigée) ne sont plus lus, recalculés ni commentés dans les analyses du FCE1,
    les tableaux, les revues de perdants et les comparaisons, même s'ils apparaissent sur une capture. Les fichiers
    de l'audit et de la version corrigée (`tradingview/luxalgo_iofsc_*.pine`, `scripts/luxalgo_iofsc.py`) restent
    dans le dépôt, sans usage.
63. **Trois versions d'information de plus pour le rejeu du FCE1, dès le 02/12/2026 (décision de l'utilisateur,
    mardi 01/12/2026, « je lève la limite pour D1, D2 et D3 en suivi dès demain », paramètres choisis le même jour :
    4, 5 minutes, annonce de moins de 60 minutes)** : candidats D1 à D3 de `docs/candidats_test_decembre_2026-12-06.md`
    (partie D), ajoutés à la version présentée minute + R1 + R4, sans verdict et sans changer le test 16 :
    - **aimant (D1)** : plus d'entrée sur une borne déjà franchie 4 fois dans la séance (une clôture passée d'un
      côté à l'autre de la zone compte pour un franchissement ; les clôtures dans la zone ne comptent pas) ;
    - **lente (D2)** : cassure aussi quand la clôture passe de ≤ bord à ≥ bord + 3 points en au plus 5 minutes
      (premier passage à bord + 3 depuis la dernière clôture ≤ bord ; stop inchangé) ;
    - **r1annonce (D3)** : R1 ne bloque pas un retournement si une annonce de forte importance (liste `--annonces`
      du plan de 8h38) a eu lieu dans les 60 minutes avant l'entrée.
    Calculées seulement pour les séances à partir du 02/12/2026 (aucun calcul sur les séances antérieures) et
    enregistrées par `--suivi` avec les autres versions d'information (labels `minute_r1_r4_aimant`,
    `minute_r1_r4_lente`, `minute_r1_r4_r1annonce`). Limite de la règle 29 levée explicitement pour ces trois
    versions (registre, ligne 79) ; le test de décembre du 6/12 reste à décider. Les faire passer en version jugée
    demandera une décision écrite un dimanche et leur propre période en avant.
64. **Corrections D3 et D4 de l'outil de rejeu du FCE1 (décision de l'utilisateur, mardi 01/12/2026, « D3 et d1
    maintenant », précisé : « Tout sauf 9h00 » et « D4 : journal et affichage »)**, recommandation 1 de
    `docs/solutions_pertes_fce1_2026-12-01.md` :
    - **D3** : `scripts/rejeu_fce1.py` applique à TOUTES les versions les exclusions d'entrée de la règle 35 :
      15h30-15h45 (ouverture américaine), 17h30-17h35 (fixing) et 15 minutes avant et après chaque annonce de
      forte importance (liste `--annonces` du plan de 8h38). La minute de 9h00 reste permise et signalée (règle
      37). Correction d'outillage (le rejeu ne suivait pas une règle écrite), hors limite de la règle 29. Elle
      s'applique dès le départ du suivi du test 16 (01/12/2026, règle 61), aucune séance n'étant encore
      enregistrée : le suivi n'est pas relancé. `--avant-d3` rejoue sans ces exclusions (reproduction des
      résultats passés) ; `--suivi` le refuse. Le put de 11h12 du 01/12 (12 minutes après l'annonce de 11h00)
      disparaît : sa ligne du journal porte la source « avant correction D3 (regle 64) ».
    - **D4** : à chaque entrée, le rejeu affiche ce qui est lisible à l'entrée (distance du stop et de la cible,
      rapport cible/stop, nombre de franchissements de la borne avant l'entrée, VWAP depuis 8h00 et distance de la
      borne au VWAP, côté d'où vient le prix) ; aucune décision n'en dépend. Le journal des perdants a deux colonnes
      de plus : `lisible_avant_entree` (cette ligne du rejeu) et `connu_apres` (ce qu'on n'a su qu'après l'entrée) ;
      les lignes antérieures au 01/12 les laissent vides.
65. **Trois versions d'information de plus nées des erreurs du 01/12 (décision de l'utilisateur, mercredi 02/12/2026 à
    6h, « Lève », en réponse à la proposition A, B, C et à ses réglages par défaut ; limite de la règle 29 levée)** :
    ajoutées à la version présentée minute + R1 + R4, sans verdict, sans changer le test 16, calculées seulement à
    partir de la séance du 02/12/2026 :
    - **bornes (A)** : en plus des niveaux de la veille, les sommets et creux égaux à 2 points près formés depuis 8h00
      (pivots 15 minutes confirmés par deux bougies finies de chaque côté, égalité avec les voisines permise) servent
      de zones, avec la même mécanique d'entrée (rejet, rebond, cassure), de stop et de cible ;
    - **zonestops (B)** : aucune entrée dont le prix est dans une zone de stops écrite la veille dans
      `data/niveaux_cles.csv` (bornes = plus petit et plus grand prix cités après « ZONE DE STOPS PROBABLE ») ;
    - **milieu (C)** : aucune entrée sur une borne dont le centre est dans la bande centrale de 30 % du range formé
      depuis 8h00 (|centre de la borne − milieu du range| ≤ 15 % de la largeur), quand ce range fait au moins 20 points.
    Labels du suivi : `minute_r1_r4_bornes`, `minute_r1_r4_zonestops`, `minute_r1_r4_milieu` (registre, ligne 80).
    La règle 37 (jamais un niveau découvert pendant la séance) reste celle de la version présentée et des tableaux.
66. **Sept versions d'information de plus, nées de l'analyse graphique du 02/12 (décision de l'utilisateur, mercredi
    02/12/2026 vers 18h40, « Lève la règle et mets à jour toutes les pistes », puis « Info en suivi » et « Dès le 03/12 » ;
    limite de la règle 29 levée)** : ajoutées à la version présentée minute + R1 + R4, sans verdict, sans changer le
    test 16, comptées seulement à partir de la séance du 03/12/2026. Les pistes viennent de la séance du 02/12 : leur
    résultat ce jour-là est montré à part, « dans l'échantillon », et n'est pas enregistré. Réglages fixés le 02/12 au
    soir avant toute donnée en avant :
    - **stopzone** : le stop d'un rebond ou d'un rejet est placé 2 points au-delà de toute la zone (ou au-delà de
      l'extrême de la fenêtre s'il est plus loin), au lieu de 2 points au-delà de l'extrême seul ;
    - **cassestops** : une zone de stops écrite la veille devient aussi un niveau de cassure, dans le sens des stops
      (stops des vendeurs : cassure vers le haut ; des acheteurs : vers le bas), avec la mécanique d'une cassure
      (clôture à 3 points au-delà, stop 2 points de l'autre côté de la zone de stops) ;
    - **volsec** : un rebond ou un rejet n'est pris que si le volume sèche : moyenne des 5 minutes avant la minute du
      signal inférieure à 0,8 fois celle des 30 minutes précédentes (au moins 10) ; cassures non concernées ;
    - **interieur** : un rebond ou un rejet dont la fenêtre de 15 minutes a ouvert dans la zone est traité comme une
      cassure (stop 2 points de l'autre côté de la zone ; R1 ne s'applique plus, comme pour toute cassure) ;
    - **attente** : un signal bloqué par une exclusion de la règle 35 est pris à la première minute permise, au plus
      15 minutes après le dernier blocage, si le prix est encore du bon côté de la zone et du stop ;
    - **plusieursmois** : les zones de plusieurs mois servent aussi de niveaux d'entrée, pas seulement de cibles ;
    - **r1lente** : la cassure lente de la règle 63 est soumise à R1 (pas contre le mouvement des 60 dernières minutes).
    La piste « prudence au fixing après un sommet plat » reste une lecture (R4 bloque déjà les entrées de 17h15 à
    17h45) : elle est ajoutée à la revue de séance de la skill, sans version. Labels du suivi : `minute_r1_r4_stopzone`,
    `minute_r1_r4_cassestops`, `minute_r1_r4_volsec`, `minute_r1_r4_interieur`, `minute_r1_r4_attente`,
    `minute_r1_r4_plusieursmois`, `minute_r1_r4_r1lente` (registre, ligne 81). Le résultat présenté et les tableaux ne
    changent pas.
67. **Huit versions d'information de plus, nées de la revue des pertes du 03/12 (décision de l'utilisateur, jeudi
    03/12/2026 vers 12h30, « exécute /fce1 avec tes remarques », puis « Lève : jour + suivi » et remédiations 1 à 5 ;
    limite de la règle 29 levée)** : ajoutées à la version présentée minute + R1 + R4, sans verdict, sans changer le
    test 16, comptées à partir de la séance du 04/12/2026 ; le 03/12, d'où viennent les pistes, est montré à part
    (« dans l'échantillon », `--pistes`). Réglages fixés le 03/12 à midi :
    - **rapport1** : pas d'entrée si la cible est plus proche que le stop (rapport cible/stop < 1) ;
    - **origine** : une cassure exige que la fenêtre de 15 minutes ait ouvert du bon côté (au plus au haut de la zone pour
      un call, au moins au bas pour un put) : ferme le contournement de R1 par une cassure venue de l'autre côté ;
    - **plafond** : chaque zone du jour est fusionnée avec les zones de stops de la veille qui la touchent (écart ≤ 2
      points), et le stop d'un retournement est placé 2 points au-delà de la zone fusionnée ;
    - **f1minute** : un retournement exige une clôture de minute à au moins 2 points au-delà du bord (F1 en version minute) ;
    - **pause** : pas de nouvelle entrée sur une zone moins de 60 minutes après un stop sur cette zone ;
    - **r1premier** : R1 ne s'applique pas au premier contact d'une zone d'importance forte (aucune barre ne l'a touchée
      avant la fenêtre de 15 minutes) ;
    - **rebondmeche** : rebond ou rejet accepté quand une mèche des 3 dernières minutes a touché la zone sans clôture
      dedans (clôture au-delà du bord et en progression) ;
    - **remed** : rapport1 + origine + plafond + f1minute + pause ensemble.
    Labels du suivi : `minute_r1_r4_<nom>` (registre, ligne 82). La carte des niveaux de plusieurs mois enregistrée le
    03/12 (6 mois, 1 an) s'applique comme cibles dès le 04/12 dans toutes les versions. Le résultat présenté ne change pas.

68. **Actualités qui font bouger les indices dans toutes les analyses (décision de l'utilisateur, vendredi 04/12/2026 à
    8h50, « Pour toutes analyses tient compte des informations importantes qui peut faire évoluer les indices. Prends ces
    infos chez les spécialistes Bloomberg ou autres, Trump etc. »).** Chaque analyse (plan de 8h38, /analyse-fce1, suivis
    en direct, contrôles swing de 17h55 et 21h42, bilan de 22h15) contient une partie « Actualités qui font bouger les
    indices » :
    - sources : agences et presse financière (Bloomberg, Reuters, Dow Jones/MarketWatch, Financial Times, Les Échos,
      CNBC), déclarations de Trump et de la Maison-Blanche, banques centrales (Fed, BCE), OPEP+, géopolitique ;
    - moyens : WebSearch en mode « extended » (ne coûte pas d'appel TradingView ; « standard » renvoie souvent des
      articles anciens), et au plus 1 appel get-news TradingView par analyse (2 si un article doit être lu en entier) ;
    - chaque information porte sa source et son heure de Paris, et l'une de ces mentions : « vérifiée » (article lu),
      « titre seulement » (article payant ou non lu) ;
    - une cause n'est attribuée à un mouvement que si l'heure de l'information et celle du mouvement concordent dans
      les barres ; sinon « cause non vérifiée » ;
    - c'est une **lecture de contexte** : jamais un signal, jamais un ordre, jamais un filtre des stratégies (un filtre
      tiré des actualités serait un nouveau test, règle 29). Seul le swing est joué en argent réel.
    [Note du 22/12/2026, règle 98 : « Seul le swing est joué en argent réel » est périmé : aucune stratégie n'est jouée en argent réel depuis le 06/12 (règle 70), et les contrôles swing de 17h55 et 21h42 sont désactivés depuis le même jour.]

69. **Confirmation formelle du test 16 et décisions du dimanche 06/12/2026 (décision de l'utilisateur, dimanche 06/12/2026).**
    - Le test 16 (rejeu causal du FCE1 suivi en avant depuis le 01/12, résultat présenté minute + R1 + R4) est
      **confirmé comme test de décembre** (règle 29). Le suivi continue sans changement jusqu'aux contrôles à 30 trades
      et aux verdicts à 100 trades. État au 04/12 : minute + R1 + R4 24 trades +65,5 ; base 34 trades +55 ; filtrée
      27 trades +62,5 ; minute 37 trades +67 (contrôle à 30 trades passé : **prometteuse**, +114 contre +83,5 pour la
      base sur les mêmes séances) ; minute + R1 25 trades +53 ; minute + R1 + R7c 23 trades −22.
    - Les pistes nées de la séance du 04/12 (pas de call après un creux plus bas ; Momentum et moyennes 15 min dans le
      sens du trade ; pas de nouvelle entrée juste après un gain) sont **gardées pour le test de janvier** : rien n'est
      calculé d'ici là.
    - Carte du rejeu **inchangée** pendant le test 16 : les sommets précis noyés dans une zone large de plusieurs mois
      (8 407,5-8 408,5 le 04/12) sont seulement choisis dans les 3 à 5 niveaux du jour.

70. **Swing passé en suivi sans argent (décision de l'utilisateur, dimanche 06/12/2026, « Passe le swing en suivi sans
    argent »).** Le swing « repli en tendance » (RSI(2), calls) n'est plus joué en argent réel : ses signaux sont calculés
    et suivis comme avant (bilan de 22h15, contrôles de 17h55 et 21h42), mais **aucun ordre n'est demandé ni passé**.
    Cela remplace la règle 56 sur ce point (3 positions au plus : conservé dans le modèle). Constat qui a motivé la
    décision : 0 ordre réel sur 5 signaux depuis le 05/11 (audit du 29/11, point 1). **Aucune stratégie n'est donc jouée
    en argent réel depuis le 06/12/2026** ; la limite de −500 EUR au total et l'arrêt du jour restent inscrits pour le jour
    où une stratégie repasserait en réel, ce qui demandera une décision écrite. Le journal `data/journal_swing.csv` reste
    en place, vide. Le même jour, sur décision de l'utilisateur (« Oui désactive les contrôles de 17h55 et 21h42 »), les
    tâches programmées de contrôle swing de 17h55, 21h42 et 20h42 sont **désactivées** : le bilan de 22h15 suffit au suivi
    sans argent et le quota TradingView est gardé pour lui.

71. **Ménage des versions d'information, règle de promotion et outillage du rejeu (décision de l'utilisateur, dimanche
    06/12/2026, « Oui pour tout »).**
    - **Versions d'information arrêtées à partir du 07/12** (clairement en perte au 04/12 ; arrêter un suivi n'est pas un
      test) : minute + R1 + R7 (−66), minute + R1 + R7a (−44,5), minute + R1 + R7b (−22), minute + R1 + R4 + R7 (−53,5),
      minute + R1 + R4 + R7a (−32), pause (−45), rapport1 (−35), r1premier (−39,5), f1minute (−32). Leurs lignes déjà
      enregistrées restent dans `data/suivi_test16_filtres.csv`. Les six versions jugées du test 16 ne changent pas
      (minute + R1 + R7c reste jugée).
    - **Règle de promotion fixée à l'avance** (la règle 55 interdisait toute promotion) : une version d'information est
      **promue au rang de version jugée** du test 16 (mêmes critères : contrôle à 30 trades, verdict à 100) quand, à son
      30e trade clos, (1) son total net dépasse de plus de 30 points celui de la version présentée minute + R1 + R4 sur les
      mêmes séances, et (2) elle garde au moins 8 gagnants sur 10 de la version présentée sur ces séances (appariement :
      même date, même sens, entrée à 10 minutes près). Sinon elle reste en information. Une promotion ne change ni le
      résultat présenté ni l'argent réel : remplacer le résultat présenté demandera une décision écrite.
    - **Outillage du rejeu (affichage seulement, aucune entrée ne change ; vérifié : 01/12 au 04/12 identiques)** :
      la ligne « lisible à l'entrée » indique aussi si l'entrée est dans une zone de stops écrite la veille et la
      structure des 3 dernières heures (creux et sommets par heure : montants, descendants, mixtes) ; `--detail` affiche
      aussi les trades des versions R7 et des règles 63 et 65 ; le rejeu affiche les minutes manquantes de la séance
      (8h00-21h59 ; le soir, une minute sans échange n'a pas de barre) et avertit avec `--suivi` au-delà de 15.
    - **Équivalent cash** : l'écart FCE1 - cash se mesure à la même minute (soir : barre FCE1 de 17h34 contre la clôture
      du CAC cash ; en séance : les deux cours d'un même appel ou d'une même capture), jamais en comparant deux minutes
      différentes (erreur du 04/12).
    - **Échéance du 18/12** : le soir du 18/12, comparer le contrat continu FCE1! avant et après le passage au contrat de
      mars (saut de prix) et décaler la carte des niveaux de plusieurs mois si le continu n'est pas ajusté.
      [ERREUR corrigée le 22/12/2026, règle 98 : les contrats du CAC 40 sont mensuels ; le contrat suivant était **janvier**
      (FCEF2027), pas mars, et FCE1! est passé sur janvier dès l'ouverture du 18/12 (jour d'échéance) : le décalage devait
      se faire le soir du 17/12. Procédure en vigueur : règle 98.]

72. **Deux versions d'information nées du put perdant de 8h15 le 07/12 (décision de l'utilisateur, lundi 07/12/2026,
    « Ajoute l'amélioration tout de suite », choix « Zone de stops déjà balayée » et « Stop collé au règlement », mode
    « Information dès ce soir » ; limite de la règle 29 levée pour ces deux hypothèses, registre ligne 83).** Ajoutées à
    minute + R1 + R4, comptées dès la séance du 07/12, sans verdict (règle 55) et jugées par la règle de promotion
    (règle 71) :
    - **balayee** : pas d'entrée (call ou put) quand le prix d'entrée est dans une zone de stops écrite la veille que le
      prix a déjà traversée plus tôt dans la séance (zone « stops des acheteurs » sous un support : plus bas de la séance
      déjà au bord bas de la zone ou dessous ; zone « stops des vendeurs » au-dessus d'une résistance : plus haut déjà au
      bord haut ou dessus) ;
    - **reglement** : pas d'entrée quand le stop est à moins de 2 points du règlement de la veille (clôture journalière du
      FCE1!).
    Le 07/12, toutes deux auraient écarté le put de 8h15 (zone 8 340-8 342 balayée à 8h00 ; stop 8 355,5 à 0,5 point du
    règlement 8 356) : c'est la séance d'origine, elle ne prouve rien. Aucun calcul sur les séances passées. Le résultat
    présenté reste minute + R1 + R4 ; aucune stratégie en argent réel (règle 70).

73. **Quatre versions d'information nées des mouvements manqués du 07/12 (décision de l'utilisateur, lundi 07/12/2026 au
    soir, « Lève la limite pour mise à jour aujourd'hui », choix « Pas d'achat à l'extrême », « Entrer après le
    balayage », « Sortie au 2e bord », « Pas de 2e tentative », mode « Information dès ce soir » ; limite de la règle 29
    levée pour ces quatre hypothèses, registre ligne 84).** Ajoutées à minute + R1 + R4, sans verdict (règle 55), jugées
    par la règle de promotion (règle 71). Paramètres fixés le 07/12 au soir :
    - **extreme** : pas de rebond ni de rejet quand le prix d'entrée est à 2 points ou moins du plus haut du jour (call)
      ou du plus bas du jour (put) **et** à plus de 15 points de la VWAP du même côté ; les cassures restent permises ;
    - **balayage** : signal de plus, prioritaire : le prix dépasse de 3 points au plus un extrême de la séance formé il y a
      plus de 15 minutes, ou entre de 3 points au plus dans une zone de stops écrite la veille, puis une minute clôture de
      retour de l'autre côté (dans les 15 minutes) ; stop 2 points derrière l'extrême balayé ; R1 ne s'applique pas à ce
      signal (R4 et la règle 35 oui) ;
    - **sortie2** : quand la cible (premier bord) est touchée, la position reste ouverte avec le stop au point d'entrée et
      la cible au bord de zone suivant ; sans bord suivant, sortie au premier bord comme avant ;
    - **deuxieme** : pas de nouvelle entrée de même sens sur la même zone pendant 60 minutes après un gain sur cette zone,
      ou après un dépassement refusé (bougie 15m close qui dépasse la zone puis clôture de retour, corps d'au moins 10
      points) ; l'entrée dans le sens du refus reste permise.
    **Comptées à partir de la séance du 08/12** : les idées viennent de la séance du 07/12 ; elle est montrée à part
    (`--pistes`, dans l'échantillon, non enregistrée), comme pour les règles 66 et 67. Correction faite le soir même avant
    tout enregistrement : la première écriture de « balayage » prenait pour référence l'extrême de la minute précédente et
    donnait un signal à chaque nouveau plus haut en tendance ; la référence est l'extrême formé il y a plus de 15 minutes.
    Sur le 07/12 (dans l'échantillon, ne prouve rien) : extreme +19,5 net (écarte les achats de 12h39 et 16h12), sortie2
    +43,5, balayage −22,5, deuxieme −25,5, contre −14 pour minute + R1 + R4. Le résultat présenté reste minute + R1 + R4 ;
    aucune stratégie en argent réel (règle 70).

74. **Version d'information « creux15 » née des calls perdants du 08/12 (décision de l'utilisateur, mardi 08/12/2026 au
    soir, après « −48 est inadmissible » ; choix « Lever règle 29 : info » et définition « Creux 15m cassé » ; limite de
    la règle 29 levée pour cette hypothèse, troisième levée de décembre, registre ligne 85).** Ajoutée à minute + R1 + R4,
    sans verdict (règle 55), jugée par la règle de promotion (règle 71). Paramètres fixés le 08/12 au soir :
    - **creux15** : pas de call tant qu'un creux 15m confirmé (plus bas strictement sous les deux bougies 15m de chaque
      côté) a été cassé par une **clôture** 15m dans les 3 dernières heures (12 bougies) sans qu'une clôture 15m soit
      revenue au-dessus ; symétrique pour les puts avec un sommet 15m cassé en clôture ; une mèche seule ne compte pas ;
      s'applique à toutes les entrées (rebond, rejet, cassure) ; l'état est mis à jour à chaque clôture 15m.
    C'est la règle candidate 5 de l'expert (`docs/perdants_regles_candidates_2026-12-07.md`), avec sa version symétrique.
    **Comptée à partir de la séance du 09/12** ; les séances du 01 au 08/12, d'où vient l'idée, sont montrées à part
    (`--pistes`, dans l'échantillon, non enregistrées). Sur ces six séances (ne prouve rien, idée choisie après les avoir
    vues) : creux15 +51,5 net en 41 trades contre +32,5 en 45 pour minute + R1 + R4 ; 08/12 +16,5 contre −19,5 (écarte
    les calls de 12h55 et 16h01, pas ceux de 8h47 et 10h17, aucun creux 15m n'étant encore cassé), 04/12 −33 contre −39,5,
    mais 03/12 +19,5 contre +34 (écarte un put gagnant) et 07/12 −22,5 contre −13,5 (écarte un call gagnant). Le résultat
    présenté reste minute + R1 + R4 ; aucune stratégie en argent réel (règle 70).

75. **Version d'information « principeA » (décision de l'utilisateur, mercredi 09/12/2026 vers 9h, « Lève la limite pour
    tester le principe A » ; limite de la règle 29 levée pour cette hypothèse, quatrième levée de décembre, registre
    ligne 86).** Principe A de l'expert (`docs/analyse_fce1_2026-12-08.md`, « Pertes et gagnants manqués ») et solution de
    l'audit (`docs/audit_perdants_2026-12-08.md`). Ajoutée à minute + R1 + R4, sans verdict (règle 55), jugée par la règle
    de promotion (règle 71). Entrée, stop et cible inchangés ; trois interdictions fixées le 09/12 :
    - **cible du jour obligatoire** : pas de trade si la première cible n'est qu'un niveau « plusieurs mois » ;
    - **pas d'entrée à l'extrême** : pas d'achat à 1 point ou moins du plus haut du jour, pas de vente à 1 point ou moins
      du plus bas du jour (extrêmes de la séance depuis 8h00, minute du signal comprise) ;
    - **pas contre la séance** : pas de call si la dernière clôture 15m est sous la VWAP **et** qu'un creux 15m confirmé a
      été cassé en clôture dans les 3 dernières heures sans être repris (définition de creux15, règle 74) ; symétrique
      pour les puts (clôture 15m au-dessus de la VWAP et sommet 15m cassé non repris).
    **Comptée à partir de la séance du 10/12** (décision prise pendant la séance du 09/12, déjà commencée) ; les séances
    du 01 au 09/12 sont montrées à part (`--pistes`, non enregistrées). Dans l'échantillon (01-08/12, idée tirée de ces
    séances, ne prouve rien) : principeA 35 trades, +152 net, contre 47 trades, +50 pour minute + R1 + R4 ; par séance
    −4 / +88 / +19,5 / −5,5 / +13 / +41 contre −4,5 / +75,5 / +34 / −39,5 / −13,5 / −2. Elle écarte aussi des gagnants
    (put de 15h24 le 03/12, call de 18h21 le 08/12) et en remplace certains trades par d'autres (puts perdants de 8h49
    et 8h58 le 01/12). Le résultat présenté reste minute + R1 + R4 ; aucune stratégie en argent réel (règle 70).

76. **Version d'information « suiveuse » (décision de l'utilisateur, mercredi 09/12/2026 vers 18h30, « Lève la limite pour
    tester la sortie suiveuse », choix « Creux 15m » ; limite de la règle 29 levée pour cette hypothèse, cinquième levée de
    décembre, registre ligne 87).** Ajoutée à minute + R1 + R4, sans verdict (règle 55), jugée par la règle de promotion
    (règle 71). Entrée, stop initial et 1er bord inchangés. Quand le 1er bord est touché (sans que le stop le soit dans la
    même minute), le stop passe au prix d'entrée et la cible est supprimée ; ensuite, à chaque clôture 15m, le stop monte
    sous le plus bas de la dernière bougie 15m close moins 2 points (call), ou descend au-dessus de son plus haut plus 2
    points (put), sans jamais reculer ; sortie au stop ou à 22h00. Paramètres fixés le 09/12.
    **Comptée à partir de la séance du 10/12** ; les séances du 01 au 09/12 sont montrées à part (`--pistes`). Dans
    l'échantillon (01-09/12, le 09/12 jusqu'à 18h19 ; ne prouve rien) : suiveuse 44 trades, +18,5 net, contre 55 trades,
    +77 pour minute + R1 + R4 ; par séance −33,5 / +48 / −14 / −41,5 / +14 / +1 / +44,5 contre −4,5 / +75,5 / +34 / −39,5 /
    −13,5 / −2 / +27. Elle gagne sur les longs mouvements (02/12 +60,5 sur un seul call, 07/12, 08/12 au soir, 09/12) mais
    rend souvent le gain du 1er bord (stop ramené à l'entrée, retour du prix : puts de 12h00 et 15h36 le 03/12 sortis à +1
    au lieu de +14,5) et reste en position pendant d'autres signaux. Le résultat présenté reste minute + R1 + R4 ; aucune
    stratégie en argent réel (règle 70).

77. **Version d'information « limitestops » : ordre limite en zone de stops (décision de l'utilisateur, jeudi 10/12/2026
    vers 9h40, « Lève la limite pour tester l'ordre limite en zone de stops » ; choix : milieu de zone, stop 3 points
    au-delà, sortie à la 1re zone touchée, passé + suivi ; limite de la règle 29 levée pour cette hypothèse, sixième levée
    de décembre, registre ligne 88).** Indépendante des signaux de minute + R1 + R4, sans verdict (règle 55), jugée par la
    règle de promotion (règle 71). Pour chaque zone de stops écrite la veille avec un sens lisible (« stops des acheteurs »
    sous un support, « stops des vendeurs » au-dessus d'une résistance) : un ordre limite d'achat (call) ou de vente (put)
    au milieu de la zone, armé dès qu'une minute clôture du bon côté de la zone, rempli quand le prix atteint le milieu (à
    l'ouverture de la minute si elle s'ouvre déjà au-delà) ; stop 3 points au-delà de la zone ; cible = 1re zone touchée,
    la zone de stops étant fusionnée à la zone du jour qu'elle touche (sinon la cible serait à 1 ou 2 points ; depuis
    l'intérieur, bord opposé de la zone fusionnée) ; pas d'ordre si la cible est à 3 points ou moins. Remplissage de 8h15 à
    21h30 seulement, hors exclusions de la règle 35 et hors 17h15-17h45 ; une position à la fois ; un seul remplissage par
    zone et par séance ; ordre annulé si une minute autorisée s'ouvre déjà au-delà de la zone ; stop prioritaire dans la
    même minute ; sortie au plus tard à 22h00. Paramètres fixés le 10/12.
    **Comptée à partir de la séance du 11/12** (la séance du 10/12 était commencée) ; les séances du 02 au 10/12 sont
    montrées à part (`--pistes`, non enregistrées). Dans l'échantillon (02-09/12, ne prouve rien) : limitestops 15 trades,
    9 gagnants, +39,75 net (+2,65 par trade), contre 54 trades, 32 gagnants, +90 (+1,67 par trade) pour minute + R1 + R4 ;
    par séance −14,5 / +8,75 / +2 / +9 / +14 / +20,5 contre +75,5 / +34 / −39,5 / −13,5 / −2 / +35,5. Le 10/12 (jusqu'à
    9h35) : aucun trade (ordre de 8372,5 annulé à 8h15). Limites : 5 des 15 remplissages ont seulement touché le prix de
    l'ordre sans le dépasser (dans la réalité, pas toujours servis) ; les zones de stops sont lues dans le texte du
    soir (« sous 8372 (creux 8373) » donne la zone 8372-8373). Le résultat présenté reste minute + R1 + R4 ; aucune
    stratégie en argent réel (règle 70).

78. **Version jugée « v2 » : les trois priorités de l'analyste graphique (décision de l'utilisateur, jeudi 10/12/2026 vers
    12h30, « Met à jour pour que cela n'arrive plus » ; choix : nouvelle version jugée, poche = zone fusionnée + égaux,
    risque fixe et sortie moitié/moitié ; limite de la règle 29 levée pour cette hypothèse, septième levée de décembre,
    registre ligne 89).** Suivie sans argent à partir de la séance du **11/12** à côté de minute + R1 + R4, qui reste le
    résultat présenté et n'est pas modifiée (le test 16 continue). Base minute + R1 + R4, plus :
    1. **Zones de stops** : pas d'entrée dans une zone de stops écrite la veille tant qu'elle n'a pas été balayée (prix
       au-delà de son bord lointain) puis reprise (clôture de retour au-delà de son bord proche) ; zone sans sens lisible :
       toujours bloquée.
    2. **Stop au-delà de toute la poche** : 2 points au-delà du plus loin entre l'extrême du retournement (ou la borne
       cassée), le bord de la zone du jour fusionnée à ses zones de stops de la veille, et les creux (sommets) 15m égaux à
       1 point près de la séance situés à 8 points au plus derrière l'extrême. Taille calculée pour risquer le même montant
       (résultats en R : net / risque initial). **Gain au moins égal au risque** (1re zone touchée à une distance au moins
       égale au stop), sinon pas de trade.
    3. **Sortie moitié/moitié** : moitié à la 1re zone touchée, stop du reste au prix d'entrée, reste visé sur le bord
       proche de la zone de stops opposée de la veille au-delà de la 1re zone (sinon 22h00) ; trade = moyenne des deux
       moitiés, 1 point de frais par trade.
    **Jugement** à son 30e trade clos, sur les mêmes séances, en R : v2 remplace la version présentée si son total net en R
    est positif et supérieur à celui de minute + R1 + R4 ; sinon elle reste une information. Paramètres fixés le 10/12.
    Dans l'échantillon (01-10/12, le 10/12 jusqu'à 11h59 ; règles tirées de ces séances, ne prouve rien) : v2 13 trades,
    9 gagnants, +74,75 points nets, +5,75 R nets (+0,44 R par trade), contre 63 trades, +89,5 points, +4,66 R (+0,07 R par
    trade) pour minute + R1 + R4 ; par séance (R) −1,26 / +1,73 / +0,87 / 0 / −1,07 / +1,98 / +1,50 / +2,00 contre −0,71 /
    +4,29 / +2,58 / −3,76 / −1,31 / +0,39 / +2,49 / +0,69. Elle prend 5 fois moins de trades : un seul mauvais trade pèse
    lourd. Exemple : le call de 13h57 le 09/12, stoppé à 8346,5 dans la version présentée, tient avec le stop v2 à 8340
    (creux 8341,5 à 14h47) et gagne +17,25. Aucune stratégie en argent réel (règle 70).

79. **Version d'information « niveauxjour » : supports et résistances formés pendant la séance (décision de
    l'utilisateur, vendredi 11/12/2026 vers 17h05, « Il faut absolument récupérer les niveaux support et résistances » ;
    choix : niveaux du jour en séance, sommets et creux à 12 points, version d'information, échantillon + suivi sur la
    version présentée ; limite de la règle 29 levée explicitement pour ce test, huitième levée de décembre, registre ligne
    90).** Base minute + R1 + R4 (inchangée, toujours le résultat présenté), plus : chaque sommet (creux) de la séance
    devient un niveau d'entrée dès que le prix s'en est éloigné de 12 points (zigzag 1 minute, même méthode que
    `scripts/lecture_fce1_jour.py`), à la clôture de la minute qui le confirme (aucun regard vers l'avenir) ; zone de 2 points
    de chaque côté du niveau. Ces zones s'ajoutent aux zones de la veille pour les entrées (rebond, rejet, cassure, mêmes
    règles) et pour les cibles. Suivie sans argent à partir du **14/12/2026**, sans verdict (règle 55) ; promotion possible
    selon la règle 71. Paramètres fixés le 11/12. Dans l'échantillon (01-11/12, le 11/12 jusqu'à 16h48 avec le call de
    16h31 compté à 8192,5 ; idée tirée de la séance du 11/12, ne prouve rien) : niveauxjour 99 trades, 58 gagnants, +48
    points nets, −5,28 R nets, contre 71 trades, 38 gagnants, +32,5 points, +0,31 R pour minute + R1 + R4 ; par séance
    (points nets) −28 / +59,5 / −17,5 / −25 / −25,5 / +15 / +22,5 / +24 / +23 contre −4,5 / +75,5 / +34 / −39,5 / −13,5 /
    −2 / +35,5 / −46,5 / −6,5. Plus de points mais un résultat négatif en R : les stops derrière des niveaux serrés sont
    courts, et les pertes pèsent plus en R. Aucune stratégie en argent réel (règle 70).

80. **Version d'information « bougies » : confirmation par les chandeliers japonais (décision de l'utilisateur, samedi
    12/12/2026, après la lecture d'un article sur les chandeliers ; « Exécute la journée d'hier avec ces éléments
    complémentaires » ; choix : confirmation sur nos niveaux, bougies de 15 minutes, niveaux de la veille + niveaux du jour ;
    limite de la règle 29 levée explicitement pour ce test, neuvième levée de décembre, registre ligne 91).** Base
    « niveauxjour » (règle 79 : minute + R1 + R4, zones de la veille + sommets et creux du jour à 12 points), plus une
    confirmation par la bougie glissante de 15 minutes qui juge le signal : un rebond (call) n'est pris que sur un marteau,
    un avalement haussier (contre les 15 minutes précédentes) ou une étoile du matin (45 dernières minutes) ; un rejet
    (put) que sur une étoile filante, un avalement baissier ou une étoile du soir ; une cassure que sur une grande bougie
    dans son sens (corps d'au moins 70 % de l'amplitude), avec un stop 2 points derrière la mèche de cette bougie. Figures
    définies comme dans `scripts/lecture_fce1_jour.py`. Suivie sans argent à partir du **14/12/2026**, sans verdict (règle
    55) ; promotion possible selon la règle 71. Paramètres fixés le 12/12. Dans l'échantillon (01-11/12 ; idée examinée sur
    ces séances, ne prouve rien) : bougies 39 trades, 28 gagnants, +129 points nets, +3,51 R nets, contre 72 trades, 38
    gagnants, +21,5 points, −0,23 R pour minute + R1 + R4 et 101 trades, +32,5 points, −5,74 R pour niveauxjour ; par séance
    (points nets) +4 / +77,5 / +10,5 / −11 / +1 / +23,5 / +5 / +9 / +9,5. Le 11/12 : call 11h10 (cassure de 8109,5-8113,5
    sur une grande bougie verte) +7, call 18h54 (rebond sur 8200-8219,5, étoile du matin) +2,5, soit +9,5 contre −17,5 pour
    la version présentée. Aucune stratégie en argent réel (règle 70).

81. **Version d'information « arbre » : cassure de triangle confirmée par le volume, le RSI et le MACD (décision de
    l'utilisateur, samedi 12/12/2026, « Exécute la journée d'hier avec cet arbre » ; choix : triangles seuls dans les deux
    sens, seuils standard, sortie à la hauteur du triangle ; limite de la règle 29 levée explicitement pour ce test,
    dixième levée de décembre, registre ligne 92).** Indépendante des niveaux. Bougies 15m de la séance ; triangle
    ascendant à la clôture d'une bougie : les deux derniers sommets 15m confirmés (2 bougies de chaque côté) des 4 dernières
    heures de la séance égaux à 3 points près, les deux derniers creux confirmés en hausse d'au moins 3 points, le dernier
    creux après le premier sommet ; call à la première clôture 15m au-dessus du plafond si le volume atteint 1,5 fois la
    moyenne des 20 bougies précédentes, si le RSI(14) est entre 50 et 70 et si le MACD(12, 26, 9) est au-dessus de sa ligne
    de signal avec un histogramme en hausse. Triangle descendant symétrique (put, RSI entre 30 et 50). Stop 2 points au-delà
    du dernier creux (sommet), objectif = hauteur du triangle reportée au-delà du plafond (plancher), sortie à 22h au plus
    tard, entrées 8h15-21h30 hors règle 35 et 17h15-17h45, une position à la fois, 1 point de frais. Suivie sans argent à
    partir du **14/12/2026**, sans verdict (règle 55). Paramètres fixés le 12/12. Dans l'échantillon (01-11/12) : 1 seul
    trade (put du 10/12 à 16h15, triangle descendant 8333-8335,5, +29 points nets, +0,67 R) ; 4 autres triangles refusés,
    tous pour volume insuffisant (01/12 14h15, 07/12 19h30, 09/12 13h00, 10/12 21h15) ; aucun triangle le 11/12 (le
    plafond 8162-8164,5 de midi n'est pas formé de sommets 15m confirmés). Signal très rare : il faudra beaucoup de séances
    pour juger. Aucune stratégie en argent réel (règle 70).

    **Complément du 12/12/2026 (règle 81, seuil de volume ; « Diminue le volume pour les triangles et rejoue le test » ;
    limite de la règle 29 levée explicitement pour ce test, onzième levée de décembre, registre ligne 93).** Trois seuils
    comparés à la règle 81 (1,5 fois) sur l'échantillon 01-11/12, tout le reste inchangé : 1,2 fois et 1,0 fois donnent
    exactement le même résultat que 1,5 fois (1 trade, +29 points, +0,67 R), car les quatre triangles refusés avaient 0,2 à
    0,6 fois le volume moyen ; sans critère de volume : 4 trades, 1 gagnant, −14 points nets, −1,65 R (put 01/12 14h15
    −19,5, call 07/12 19h30 −4,5 à 22h, put 09/12 13h00 −19, put 10/12 16h15 +29 ; le triangle du 10/12 à 21h15 reste
    refusé par le RSI et le MACD). La règle 81 reste à 1,5 fois ; aucune variante n'est suivie tant que l'utilisateur n'en
    a pas choisi une. Aucune stratégie en argent réel (règle 70).

82. **Promotion de la version « zonestops » au rang de version jugée (application de la règle 71, contrôle fait le
    samedi 12/12/2026 à la demande de l'utilisateur ; relecture des trades enregistrés, pas un nouveau test).** zonestops
    (règle 65 : minute + R1 + R4 sans entrée dans une zone de stops écrite la veille) a fermé son 30e trade le 09/12 à 9h42.
    À ce moment, sur les mêmes séances (02/12 au 09/12 9h42) : (1) zonestops +136,5 points nets contre +68,5 pour
    minute + R1 + R4, soit +68 points d'écart (seuil : plus de 30) ; (2) elle garde 20 des 25 gagnants de la version
    présentée (80 %, seuil : 8 sur 10 ; appariement même date, même sens, entrée à 10 minutes près). Les deux conditions
    sont remplies : **zonestops est promue version jugée du test 16 à compter du 09/12**. Son contrôle à 30 trades est
    passé (+136,5 > 0 et supérieur à la base, +107 sur les mêmes séances) ; verdict à 100 trades clos (total > 0, meilleur
    que la base sur les mêmes séances, t ≥ 2). Au 11/12 : 46 trades, 28 gagnants, +126 points nets, contre +26 pour
    minute + R1 + R4 et +82,5 pour la base sur les mêmes séances. Le résultat présenté reste minute + R1 + R4 : le
    remplacer demandera une décision écrite. Aucune stratégie en argent réel (règle 70).
83. **Test 18 figé : zones de stops et niveaux calculés automatiquement, mesure principale zonestops (décision de
    l'utilisateur, samedi 12/12/2026 vers 17h, « Exécute sur les 4 dernières semaines », « Oui, le test 18 », « Figer puis
    calculer » ; limite de la règle 29 levée, 18e levée de décembre)** : fiche `docs/test_18_carte_liquidite_fige_2026-12-12.md`
    (figée au commit cc8c572 avant tout code), script `scripts/test_18_carte_liquidite.py` (vérifié sur barres fictives,
    commit 7dcb665 avant calcul). Premier calcul sur les 20 séances du 16/11 au 11/12 (résultat dans la fiche) ; le
    verdict porte sur toute la période prévue (environ 61 séances, 18/09-11/12), à calculer sans rien changer. La carte
    manuelle, la zonestops en suivi (règle 82) et le résultat présenté ne changent pas. Aucun argent réel (règle 70).
    **Verdict (calcul complet, 61 séances, 12/12/2026) : REJETÉE** : zonestops avec la carte automatique −299,5 sur 320
    trades (t −1,22), meilleure que la présentée avec la même carte (−923,5) mais négative. La carte automatique n'est
    pas mise en suivi ; le suivi de la zonestops manuelle continue sans changement.
84. **Test 19 figé : recherche automatique encadrée (décision de l'utilisateur, dimanche 13/12/2026, « Les 5 points », puis
    « Lance la phase » ; test de janvier 2027 calculé en décembre, 19e levée de la limite de décembre)** : fiche
    `docs/test_19_recherche_automatique_fige_2026-12-13.md`, script `scripts/test_19_recherche.py` (vérifié sur données
    fabriquées). Régression logistique, 8 configurations, validation glissante août-décembre, test de White.
    **Verdict : REJETÉ dès la phase de recherche** : les 8 configurations perdent (meilleure −354,4 sur 399 trades,
    t −1,01, p de White 0,985) ; 7 sur 8 perdent même avant frais. Pas de phase en avant, aucune tâche programmée.
    Le test de janvier 2027 est donc déjà fait. Aucun argent réel (règle 70).
85. **Test 20 figé : recherche libre sur le passé, jugement uniquement en avant (décision de l'utilisateur, dimanche
    13/12/2026, « Apprends de toutes ces données et réajuste jusqu'à être positif », puis « Je lève la limite, lance la
    recherche maintenant » ; 20e levée de décembre)** : fiche `docs/test_20_recherche_libre_fige_2026-12-13.md`, script
    `scripts/test_20_recherche_libre.py`. 3 888 configurations essayées sur le passé (127 positives, meilleur t ≈ 0,9,
    résultat flatteur par construction) ; 3 candidates figées (`data/test20_candidates.json`, toutes « calls seulement »),
    appliquées chaque soir à partir du 14/12 sans argent (`data/suivi_test20.csv`). Verdict par candidate à 100 trades ou
    au 31/03/2027 : total > 0 et t ≥ 3,44 retenue ; 2 ≤ t < 3,44 prometteuse ; sinon rejetée. Aucun argent réel (règle 70).
86. **Test 21 figé : union de zonestops et de la V2, une position à la fois (décision de l'utilisateur, dimanche
    13/12/2026, « Combine zonestops et la V2 et teste », « Oui, je lève la limite », « Union, une position », « Passé en
    info + jugement en avant » ; 21e levée de décembre)** : fiche `docs/test_21_union_zonestops_v2_fige_2026-12-13.md`,
    version `union` de `scripts/rejeu_fce1.py` (versions existantes vérifiées identiques). Information sur le passé :
    union +51,2 (carte manuelle, 30/11-11/12) contre +136 pour zonestops et +67,8 pour la V2 ; −174,2 (carte automatique,
    61 séances) contre −18,2 pour la V2 : jamais meilleure que ses composantes ; sa partie « V2 » est positive partout,
    sa partie « présentée » nulle ou perdante. Verdict uniquement en avant à partir du 14/12 (label minute_r1_r4_union),
    à 100 trades. Aucun argent réel (règle 70).
87. **Test 22 : principale, puts seulement, Dow Jones, sur l'historique avant le 27/10 (décision de l'utilisateur, dimanche
    13/12/2026, « Teste la principale en puts seulement sur le Dow », « Oui, je lève la limite », « Historique avant le
    28/10 » ; 22e levée de décembre)** : `docs/test_22_principale_puts_dow_2026-12-13.md`. Puts du Dow avant le 27/10 :
    17 trades, 5 gagnants, −2,81 R (t −0,47), −4,49 R à 3 points ; 2e plus mauvais des 10 marchés. Le +9,02 R du suivi en
    avant n'est pas confirmé. Rien n'est changé ; aucun argent réel (règle 70).
88. **Recentrage de tout le travail sur le FCE1 (décision de l'utilisateur, dimanche 13/12/2026, « Recentre tout le travail
    sur le FCE1 », puis « Continuer en silence » et « Plan : Nasdaq, pétrole, biotechs » + « Garder les données
    voisines »)** : les analyses, tests et comptes rendus portent sur le FCE1 (CAC 40). Les suivis des autres marchés
    (principale et variantes sur 10 marchés, écart continue, swing, pétrole) continuent **sans aucun changement de règle
    ni de données**, mais ne sont plus cités qu'en une ligne chacun. Le plan de 8h38 ne traite plus le Nasdaq, le pétrole
    ni les biotechs (Genfit, Inventiva) ; il garde la nuit, le risque France, les annonces et les actualités comme
    contexte du FCE1. Les marchés voisins (DAX, Euro Stoxx, S&P 500, Nasdaq) restent récupérés en 15 minutes par le
    bilan de 22h15 (test 20). Le briefing hebdomadaire du Nasdaq n'est pas modifié. Aucun argent réel (règle 70).
89. **Test 23 figé : zonestops + filtre de tendance de la principale sur le FCE1 (décision de l'utilisateur, dimanche
    13/12/2026, « Combine zonestops et la principale sur le FCE1 », « Oui, je lève la limite », « zonestops + tendance » ;
    23e levée de décembre)** : fiche `docs/test_23_zonestops_tendance_fige_2026-12-13.md`, version `zstendance` de
    `scripts/rejeu_fce1.py` (calls seulement si la clôture journalière de la veille est au-dessus de sa moyenne 20 jours ;
    puts toujours). Information sur le passé : carte manuelle 17 séances +92 contre +214 pour zonestops ; carte automatique
    61 séances +55,5 contre −299,5 pour zonestops (t 0,22). Verdict uniquement en avant à partir du 14/12 (label
    minute_r1_r4_zstendance), à 100 trades. Aucun argent réel (règle 70).
90. **Test 24 figé : R1 levé après une capitulation (décision de l'utilisateur, dimanche 13/12/2026, « Teste
    l'assouplissement capitulation sur le FCE1 », « Oui, je lève la limite », « Passé en info + en avant » ; 24e levée de
    décembre)** : fiche `docs/test_24_capitulation_r1_fige_2026-12-13.md`, version `capitulation` de
    `scripts/rejeu_fce1.py`. Information sur le passé : exception rare (2 cas en 17 séances, 20 en 61 séances) et neutre
    (trades ajoutés −1,5 et +1,5) ; présentée +83 contre +81,5 (carte manuelle). Verdict en avant à partir du 14/12
    (label minute_r1_r4_capitulation), à 100 trades. R1 inchangé partout ailleurs. Aucun argent réel (règle 70).
91. **Test 25 figé : trois améliorations de zonestops proposées par l'analyste (décision de l'utilisateur, dimanche
    13/12/2026, « Demande-lui de tester ses améliorations », « Oui, je lève la limite », « M1, I1, I2 », « Passé en info +
    en avant » ; 25e levée de décembre)** : fiche `docs/test_25_ameliorations_zonestops_fige_2026-12-13.md`. M1 zones de
    stops calculées (0,04 × ATR14 journalier), I1 stop au moins 0,25 × ATR 15 minutes et cible au moins 0,5 × ATR,
    I2 filtre d'écart à la VWAP (1 ATR). Information sur 17 séances (carte manuelle) : zonestops +214 ; M1 +155 ; **I1
    +320,4 (t 1,80), meilleure que zonestops en novembre et en décembre** ; I2 +145. Verdict de chacune uniquement en avant
    à partir du 14/12, à 100 trades (meilleure que zonestops, t ≥ 3,45). zonestops inchangée. Outillage : clôtures
    journalières manquantes complétées par le cache 15 minutes (`journalier_fce1`). Aucun argent réel (règle 70).

92. **Test 26 figé : cible avant le premier obstacle (remède A de l'analyste) sur zonestops (décision de l'utilisateur,
    lundi 14/12/2026, « Demande à l'expert analyste pour remédier à ce défaut », « Oui je lève la limite, seuil 2 » ; 26e
    levée de décembre)** : fiche `docs/test_26_cible_obstacle_fige_2026-12-14.md`. Version zscible = zonestops dont la
    cible est ramenée au bord proche du premier obstacle moins 1 point (zone du jour, zone de stops de la veille, trou de
    cotation 15m d'au moins 2 points encore ouvert), pas de trade si la cible est à 3 points ou moins. Suivi en avant
    seulement à partir du 15/12, verdict à 100 trades : total positif, meilleur que zonestops, t de la différence
    journalière ≥ 3,45 : réussi ; 2 ≤ t < 3,45 : prometteur ; sinon rejeté (deux paliers, choisis par
    l'utilisateur le 14/12 avant toute donnée, après un premier « seuil 2 »). zonestops inchangée. Aucun argent réel (règle 70).

93. **Signalement en direct sur demande (décision de l'utilisateur, mercredi 16/12/2026 : « Enlève l'interdiction des
    règles », choix « Signaler en direct »)** : pendant la séance, quand l'utilisateur le demande, Claude récupère les
    dernières données 1 minute du FCE1 et donne, à partir du rejeu causal (`scripts/rejeu_fce1.py`), les entrées que
    déclenchent les versions suivies (présentée minute + R1 + R4 en premier, puis zonestops, zscible et les autres versions
    jugées) : heure, sens (call ou put), entrée, stop, cible, et les signaux bloqués avec leur raison. Ce n'est plus
    seulement une lecture après coup. Limites inchangées : le signal est la sortie mécanique des règles figées, avec le
    retard des données ; aucune stratégie n'est jouée en argent réel (règle 70 maintenue) ; Claude ne passe aucun ordre
    (IBKR exclu) et ne dit jamais « achetez » ; c'est l'utilisateur seul qui décide. Les règles de stratégie (R1, R4,
    exclusions horaires) ne changent pas par cette décision.

94. **Test 27 figé : présentée sans exclusions horaires (décision de l'utilisateur, mercredi 16/12/2026, « Exclusions
    horaires », « Nouvelle version suivie » ; 27e levée de décembre)** : fiche `docs/test_27_sans_exclusions_fige_2026-12-16.md`.
    Version sansexcl = minute + R1 sans exclusions de la règle 35 (annonces, 15h30-15h45, 17h30-17h35) ni R4 ; suivie en
    avant à partir du 17/12, verdict à 100 trades : total positif, meilleure que la présentée, t de la différence
    journalière ≥ 3,46 : réussi ; 2 ≤ t < 3,46 : prometteur ; sinon rejeté. Présentée et test 16 inchangés. Aucun argent
    réel (règle 70).

95. **Test 28 figé : cassure lente dans le sens de la tendance et de la VWAP (décision de l'utilisateur, mercredi
    16/12/2026, « Lever la limite : test 28 », « Lente + tendance + VWAP » ; 28e levée de décembre)** : fiche
    `docs/test_28_lente_tendance_vwap_fige_2026-12-16.md`. Version lentetv = présentée + cassure lente (règle 63) seulement
    dans le sens de la tendance journalière (règle 89) et du côté de la VWAP de séance ; suivie en avant à partir du 17/12,
    verdict à 100 trades : total positif, meilleure que la présentée, t de la différence journalière ≥ 3,46 : réussi ;
    2 ≤ t < 3,46 : prometteur ; sinon rejeté. Présentée et test 16 inchangés. Aucun argent réel (règle 70).

96. **Régime intraday range / tendance, lecture seule (décision de l'utilisateur, mercredi 16/12/2026 : « Tu dois définir
    quand on est en range ou en tendance dans l'intraday », choix « Lecture seule », fenêtre 30 minutes, « Efficacité du
    mouvement »)** : à chaque minute close, sur les 30 dernières minutes de la séance (31 clôtures, depuis 8h00),
    efficacité = |clôture − clôture d'il y a 30 min| / somme des |variations minute|. Efficacité ≥ 0,30 : **tendance**
    (haussière si la clôture a monté, baissière sinon) ; < 0,30 : **range** ; moins de 30 minutes de séance :
    « indéterminé ». Affichée dans la ligne « lisible à l'entrée » du rejeu et dans la lecture du jour
    (`scripts/lecture_fce1_jour.py`, à chaque clôture 15m). **Aucune décision n'en dépend** : ce n'est ni un filtre ni un
    signal ; s'en servir pour bloquer ou prendre un trade serait un nouveau test (règle 29). Aucun argent réel (règle 70).
    Complément (décision de l'utilisateur, 16/12/2026 vers 13h30, « Faire les 2 et comparer ») : deux seuils affichés côte
    à côte, **0,30** (strict) et **0,20** (large). Comparaison descriptive du 01/12 au 16/12 (12 séances, sans aucun gain ou
    perte par régime) : minutes en tendance 21 % / 42 % ; bascules 59 / 87 par jour ; grands mouvements (jambes du zigzag
    12 pts ≥ 30 pts) vus au moins une minute 59/67 / 61/67 ; part des minutes de ces mouvements étiquetées tendance dans
    le bon sens 26 % / 45 % ; part des minutes « tendance » situées dans un grand mouvement du même sens 51 % / 43 %.
97. **Révision des niveaux « plusieurs mois » du FCE1 au changement de contrat (décision de l'utilisateur, lundi
    21/12/2026 vers 13h55 : « Recherche les niveaux incertains et mets les à jour », après la revue « On revoit les
    supports et résistances si tout est bien à jour sans devinette ni erreurs »)** : le FCE1! continu est passé du
    contrat de décembre à celui de janvier le 18/12 sans ajustement (écart janvier − décembre aux règlements : +14,5
    début décembre, +12 les 16-17/12, EURONEXT:FCEF2027) ; l'ajustement de +17,5 du graphique TradingView n'est pas
    utilisé. Chaque contact cité dans un niveau est converti un par un : prix + (base actuelle − base de son jour), base =
    règlement FCE1! − clôture du CAC 40 cash (fichier Euronext), base actuelle 10,7 (18/12 : 8165 − 8154,31) ; zone =
    contacts convertis du plus bas au plus haut, niveau = son milieu. Contrôle : plus haut ou plus bas du cash du même jour
    + 10,7, concordant à ±3 points quand le contact a eu lieu pendant la séance du cash ; les grands écarts venaient de
    contacts hors séance du cash (8h-9h, après 17h30). Retirés : 8590 du 14/04 (faux cours), moyennes mobiles périmées
    (SMA20, 50, 100, 200 du 24/11, d'où la suppression du niveau 8145), 8209,5 et 8210,5 du 19/11 (cours du contrat de
    décembre), le 7862,5 du 04/05 (base −53,6, dividendes : le « double creux » 7862,5 / 7866,5 n'existe pas sur le
    contrat courant). Script : `scripts/revision_niveaux_plusieurs_mois.py` ; 32 lignes « JEU COMPLET » datées du 21/12
    (fixées à 14h00) dans `data/niveaux_cles.csv`. Le rejeu (`zones_for`) n'utilise plus, à partir du 22/12, que le
    dernier jeu complet connu avant la séance ; les séances passées sont rejouées avec les anciens niveaux (vérifié : 18/12
    et 21/12 inchangés). Limite : la base du contrat de janvier baisse jusqu'à l'échéance (15/01/2027), donc un écart de
    quelques points s'accumule ; refaire la révision à chaque changement de contrat. Ce n'est pas un test (règle 29) :
    c'est une correction de données ; aucune règle d'entrée, de stop ou de sortie n'est changée. Aucun argent réel (règle 70).

98. **Corrections de l'audit du 22/12/2026 et procédure de changement de contrat (décision de l'utilisateur, mardi
    22/12/2026, « Toutes », en réponse aux corrections proposées par `docs/audit_regles_2026-12-22.md`)** :
    - **Changement de contrat du FCE1** : les contrats du CAC 40 sont mensuels et expirent le 3e vendredi du mois ;
      FCE1! (continu, non ajusté) passe au contrat suivant **dès 8h00 le jour d'échéance**. La veille au soir, la
      tâche de 22h20 (étape 5 bis) mesure l'écart = règlement du contrat suivant − règlement de FCE1! (1 appel
      TradingView), écrit les niveaux du jour d'échéance décalés de cet écart (chiffres ronds non décalés) et recopie le
      dernier jeu complet de niveaux de plusieurs mois décalé de cet écart (`scripts/revision_niveaux_plusieurs_mois.py
      --echeance AAAA-MM` puis `--decaler ECART JOUR FIXE`). Prochaine échéance : vendredi 15/01/2027 (contrat de
      février FCEG2027), décalage le soir du jeudi 14/01. La note de la règle 71 (« contrat de mars ») est corrigée.
    - **Séance du 18/12 rejouée** : ses 5 niveaux, écrits le 17/12 sur le contrat de décembre et joués sur celui de
      janvier, sont décalés de +12 (écart au règlement du 17/12, connu avant la séance ; chiffres ronds non décalés,
      niveau d'origine écrit dans la raison, `fixe_le` inchangé). Les 137 lignes du 18/12 calculées avec les anciens
      niveaux sont archivées dans `data/suivi_test16_filtres_avant_contrat.csv` et ne comptent plus ; le 18/12 est
      rejoué avec `--annonces 08:00 --suivi`. Présentée : 3 trades +25 avant, 4 trades +21,5 après ; base +32,5 → +8 ;
      zonestops +3,5 → +31,5 ; V2 +15 → +9. Le perdant de 8h59 garde sa ligne au journal avec la source « avant
      correction du contrat (règle 98) » ; le perdant de 8h25 (call 8109, stop 8100, −10) est ajouté. Les niveaux de
      plusieurs mois du 18/12 restent ceux de l'époque (la révision de la règle 97 vaut à partir du 22/12).
    - **Textes périmés annotés** (règles 5, 7, 8, 9, 12, 34, 37, 56, 59, 68) sans changer leur contenu d'origine.
    - **Affichage** : `scripts/day_plan.py` date un sommet ou un creux à l'heure où il s'est formé (et non plus à sa
      confirmation, deux bougies plus tard) et n'écrit plus « SWING en argent » ; `scripts/rejeu_fce1.py` affiche M1
      sous l'étiquette `zsm1`.
    Corrections de données et d'outillage : pas un test (règle 29) ; aucune règle d'entrée, de stop ou de sortie
    n'est modifiée. Les points 5 à 7 de l'audit (moyenne 20 jours au changement de contrat, seuil de t unique,
    révision de la PAUSE) restent à décider. Aucun argent réel (règle 70).

99. **Choix de méthode de l'audit du 22/12/2026 et verdicts du test 16 constatés en retard (décisions de l'utilisateur,
    mardi 22/12/2026 : « Afficher seulement », « Afficher les deux seuils », « Révision un dimanche »)** :
    - **Tendance au changement de contrat (point 5, affichage seulement)** : `scripts/rejeu_fce1.py` (`tendance_ajustee`)
      et `scripts/day_plan.py` calculent aussi la tendance 20 jours sur une série ajustée (clôtures antérieures à un
      changement de contrat des 20 dernières séances + écart entre contrats : 20/11 +7,5, 18/12 +12, puis les écarts
      mesurés par l'étape 5 bis) et signalent « ATTENTION tendance ajustée » quand elle diffère de la brute. Aucune
      version, ni la principale, ni zstendance, ni lentetv, ne l'utilise : leurs règles restent sur la tendance brute.
    - **Deux seuils de t (point 6)** : `scripts/verdicts_fce1.py` affiche pour chaque version jugée son t par trade et
      le t de la différence journalière avec sa référence, contre t ≥ 2 (critère figé) et le seuil du registre
      (3,46 au 22/12, information). Les critères figés ne changent pas ; un passage en argent réel exigerait le seuil
      du registre. Le script calcule aussi les jalons du test 16 et de zonestops (contrôle à 30 trades, verdict à
      100 trades, lus une seule fois au trade qui atteint le seuil, contre la base sur la même période) ; la tâche de
      22h20 les reprend chaque soir.
    - **Révision de la PAUSE (point 7)** : quand la principale passe sous −15R de son plus haut, `scripts/risk_guard.py`
      affiche la date de déclenchement et le dimanche de révision. Ce dimanche-là, Claude présente une relecture des
      trades depuis le plus haut (sans calcul nouveau, règle 29) ; l'utilisateur décide par écrit de continuer,
      d'arrêter ou d'ouvrir une modification (qui serait un nouveau test). PAUSE actuelle : déclenchée le 17/12/2026 à
      9h00 ; le dimanche 20/12 étant passé avant cette règle, révision le **dimanche 27/12/2026** (tâche programmée).
    - **Verdicts du test 16 non rendus (nouvelle erreur trouvée par l'audit)** : la fiche
      `docs/test_16_filtres_en_avant_fige_2026-11-29.md` prévoit un verdict à 100 trades clos (total > 0, meilleur que
      la base sur les mêmes séances, t ≥ 2). Il n'avait pas été lu. Relecture des trades enregistrés (pas un test) :
      **minute REJETÉE** (100e trade le 11/12 à 17h00 : +5,5, base +31,5, t 0,04) ; **minute + R1 + R4, la version
      présentée, REJETÉE** (100e trade le 17/12 à 13h19 : −27,5, base +139, t −0,19) ; minute + R1 (−51, t −0,35) et
      minute + R1 + R7c (−153, t −1,20) rejetées aussi à 100 trades, après avoir échoué à leur contrôle à 30 trades le
      07/12 ; filtrée : 99 trades clos, verdict au prochain ; zonestops : 77 trades. La correction du 18/12 (règle 98)
      ne change aucun de ces verdicts (tous lus avant le 18/12). Conséquence à décider par écrit : la version présentée
      reste minute + R1 + R4 jusqu'à une décision de l'utilisateur (la règle 49 ne prévoit pas son remplacement).
      Décision de l'utilisateur (22/12/2026, « En décider dimanche avec la révision de la PAUSE ») : le sort de la
      version présentée sera décidé le dimanche 27/12/2026, avec la révision de la PAUSE (tâche programmée).
    Outillage et relecture : pas un test (règle 29). Aucun argent réel (règle 70).

100. **Niveaux formés pendant la séance dans les analyses du FCE1 (décision de l'utilisateur, mardi 22/12/2026 :
    « Pourtant pour l'intraday c'est important », puis « Oui les 3 pour aujourd'hui »)** : (A) chaque analyse de séance et
    chaque tableau des puts et calls donne une partie « Niveaux formés pendant la séance » (sommets et creux du zigzag
    12 points et pivots 15m, sommets et creux égaux, plus haut et plus bas du jour, trous de cotation) avec ce que le
    prix y a fait, et les trades des versions d'information qui les utilisent (bornes, niveauxjour, bougies, arbre).
    Lecture seulement (skill `analyse-fce1`, section 4) : pas un test (règle 29) ; la version présentée n'entre que sur
    les niveaux de la veille (règle 37). Les options B (version présentée fondée sur les niveaux du jour) et C (règle
    nouvelle « poursuite après un écart d'ouverture ») demandent une confirmation explicite et leurs réglages : elles ne
    sont pas appliquées par cette règle. Aucun argent réel (règle 70).

101. **Version présentée « bornes » et test 29 « cassure par l'écart d'ouverture » (décisions de l'utilisateur, mardi
    22/12/2026 vers 8h50 : « Oui les 3 pour aujourd'hui », choix « bornes (niveaux du jour) », « Oui, je lève la
    limite », « Cassure par l'écart », « En avant seulement »)** :
    - **(B) Version présentée** : à partir de la séance du 22/12/2026, le résultat présenté des analyses, des tableaux
      et du rejeu du FCE1 est la version **bornes** (règle 65 : minute + R1 + R4 avec, en plus des niveaux de la veille,
      les sommets et creux égaux formés depuis 8h00 ; label `minute_r1_r4_bornes`, suivi depuis le 02/12 : 117 trades,
      +26,5 au 21/12). Elle remplace minute + R1 + R4, rejetée à son 100e trade (règle 99), qui reste enregistrée pour le
      test 16. Les perdants de bornes vont au journal (règle 60) avec la source « rejeu bornes (version presentee, regle
      101) ». Cette décision remplace pour ce point la décision prévue le 27/12 ; la révision de la PAUSE reste le 27/12.
      bornes n'a pas de verdict propre (version d'information jusqu'ici) : ses jalons sont affichés à titre indicatif.
    - **(C) Test 29** (limite de la règle 29 levée pour ce seul test, 29e levée de décembre, registre ligne 112) : fiche
      `docs/test_29_cassure_ecart_ouverture_fige_2026-12-22.md` (figée au commit 633ba60 avant tout code). Version
      `ecartouv` = bornes + un CALL (PUT) à 8h15 quand l'écart d'ouverture a traversé une zone de la veille et que la
      clôture de 8h14 reste au-delà du bord de 3 points ; stop 2 points de l'autre côté de la zone ; cible = 1re zone
      touchée. Suivie en avant à partir du 23/12 (le 22/12, d'où vient l'idée, est montré à part : CALL à 8274, stop
      8249, cible 8292,5, non enregistré). Verdict à 100 trades : total positif, meilleure que bornes, t de la
      différence journalière ≥ 3,46 réussi ; 2 ≤ t < 3,46 prometteur ; sinon rejeté.
    Vérifié : le rejeu des séances passées (18/12, 21/12) est identique à l'octet près. Aucun argent réel (règle 70).

102. **Suivi des scénarios de l'analyste graphique (décision de l'utilisateur, mardi 22/12/2026 : « Oui », à la question
    « enregistrer chaque soir les scénarios de l'analyste et ce que le marché a réellement fait »)** : chaque fois que
    l'analyste donne des scénarios chiffrés pour la suite de la séance, Claude les enregistre aussitôt, avant la suite,
    dans `data/suivi_scenarios_analyste.csv` : heure de l'avis, type (range, hausse, baisse), déclencheur à la clôture
    de la minute, objectifs, invalidation, heure limite, avis qualitatif (« le plus probable », « moyenne »…). Chaque
    soir, la tâche de 22h20 lance `scripts/scenarios_analyste.py --evaluer JOUR` : déclenché ou non, à quelle heure,
    objectifs atteints avant invalidation, range tenu ou non. `--bilan` donne les taux par type et par avis qualitatif.
    Constat seulement : pas un test (règle 29), jamais un signal ni un filtre ; un scénario complexe (balayage puis
    retour) n'est enregistré que si ses déclencheurs sont chiffrés. Premiers scénarios : ceux de 12h00 le 22/12 (R range
    8289-8311 jusqu'à 15h30, H au-dessus de 8311, B sous 8289). Aucun argent réel (règle 70).

103. **Définition du range pour les scénarios de l'analyste (décisions de l'utilisateur, mardi 22/12/2026 vers 18h25 :
    « Il faut définir les règles du range on voit que cela ne fonctionne pas », puis choix « Synthèse des deux » pour la
    définition et « Cassure de l'analyste » pour l'évaluation)** : constat du 22/12 : les 3 ranges terminés de l'analyste
    (R 8289-8311, R2 8282-8295, R3 8277-8297) ont échoué ; ils étaient annoncés avec le prix à 1 à 6 points de la borne
    basse, des bornes tirées de trous ou d'anciens plateaux jamais touchés dans la phase, dans une séance à sommets
    descendants, et R3 une minute avant le fixing. À partir du 23/12, l'analyste n'annonce un scénario « range » que si
    TOUTES les conditions suivantes sont réunies (ATR15 = ATR(14) de Wilder des bougies 15m closes à l'avis) :
    - **(A) Bornes réelles** : borne haute = au moins 2 sommets 1m à 0,2 × ATR15 près, séparés d'au moins 15 minutes,
      chacun suivi d'un recul d'au moins 0,5 × ATR15 ; borne basse symétrique avec les creux. Haut = plus haut des
      touches, bas = plus bas des touches ; jamais un trou, la VWAP ou un ancien plateau non touché dans la phase.
    - **(B) Rotation** : au moins 4 touches en alternance (haut, bas, haut, bas ou l'inverse).
    - **(C) Ancienneté** : le range existe depuis au moins 45 minutes (3 bougies 15m) ; la dernière touche de chaque
      borne date de moins de 120 minutes.
    - **(D) Largeur** : au moins max(10 points ; 1,0 × ATR15), au plus 3,0 × ATR15.
    - **(E) Volume et bougies** : bougies 15m du range à 1,0 fois la moyenne ou moins, aucune à 2,0 fois ; aucun corps
      15m d'au moins 0,8 × ATR15.
    - **(F) Régime et moyennes** : régime 30 min de la règle 96 « range/range » aux deux dernières clôtures 15m ; VWAP
      dans le range ou à moins de 0,5 × ATR15 d'une borne ; EMA20 15m dans le range et à plat (variation sur 4 bougies
      inférieure à 0,25 × ATR15).
    - **(G) Position du prix** : dans le tiers central du range à l'annonce (jamais dans le tiers près d'une borne).
    - **(H) Annonce interdite** : de 8h45 à 9h30 ; de 15h15 à 16h00 ; de 15 minutes avant à 30 minutes après une annonce
      de moyenne ou forte importance ; de 17h15 à 17h50 ; régime « hausse » ou « baisse » à l'une des 2 dernières
      clôtures 15m ; nouvel extrême de séance ou cassure de structure dans les 30 dernières minutes ; bougie 15m de corps
      ≥ 0,8 × ATR15 ou de volume ≥ 2,0 fois parmi les 2 dernières.
    - **(I) Heure limite** : au plus 90 minutes après l'annonce, et au plus tard 15 minutes avant la prochaine fenêtre
      interdite (8h45, 15h15, annonce, 17h15) ; la plus proche des deux.
    - **(J) Évaluation** (`scripts/scenarios_analyste.py`, ranges datés du 23/12 ou après) : le range est raté si (a) une
      bougie 15m close dans la fenêtre clôture à 2 points ou plus au-delà d'une borne, (b) 5 clôtures de minute de suite
      hors du range, ou (c) un extrême de minute à plus de 0,5 × ATR15 au-delà d'une borne. Une sortie revenue dans le
      range en 5 minutes ou moins sans (a) ni (c) est un « faux passage », noté à part : le range tient.
    Claude rappelle cette définition à l'analyste à chaque demande de scénarios et signale tout range annoncé qui ne la
    respecte pas (il est enregistré quand même, avec la mention « non conforme à la règle 103 » dans le texte). Les
    ranges du 22/12 (R, R2, R3, R4) restent jugés par la règle 102 (première clôture de minute dehors) : pas de recalcul
    du passé, sinon ce serait un test (règle 29). Constat seulement, jamais un signal ni un filtre ; aucun argent réel
    (règle 70).

104. **Test 30 « changement de structure » sur les mouvements de la séance en cours (décisions de l'utilisateur, mardi
    22/12/2026 vers 20h55 : après « Call 8210 a 8329, Put 8329 a 8270, Call 8279 a 8302, Put 8302 a 8275, Call 8275 a
    8316 » et « il faut aussi prendre les mouvements de la séance en cours », choix « Je lève la limite maintenant »,
    « Changement de structure », « Garder R4 »)** : limite de la règle 29 levée pour ce seul test (30e levée de décembre,
    registre ligne 113, 185 décisions, seuil 3,46). Fiche `docs/test_30_changement_structure_fige_2026-12-22.md` (figée au
    commit 7f9b6c1 avant tout code). Version `structure` = version présentée (bornes) + CALL à la première clôture
    au-dessus du dernier sommet après un creux plus haut (zigzag causal de 12 points de la règle 79), PUT symétrique
    après un sommet plus bas ; stop 2 points au-delà du creux plus haut (sommet plus bas) ; cible = premier niveau connu
    (veille, plusieurs mois, points confirmés de la séance) à plus de 3 points ; R4 gardée, règle 35 appliquée, R1 non
    applicable (cassure) ; une position à la fois avec la présentée, qui passe en premier ; un montage cassé pendant
    une position est consommé. Suivie en avant à partir du 23/12 (label `minute_r1_r4_structure`) ; le 22/12 est montré
    à part (1 trade : CALL 8327,5 à 9h16, stoppé à 8302,5 à 11h01, −26 ; non enregistré). Verdict à 100 trades comme le
    test 29. Les 5 mouvements de référence de l'utilisateur sont suivis dans `data/mouvements_reference_fce1.csv`
    (relecture, pas un test). Vérifié : le rejeu des séances passées (18/12, 21/12) est identique à l'octet près. Aucun
    argent réel (règle 70).

105. **Élimination de ce qui ne fonctionne pas (décisions de l'utilisateur, samedi 26/12/2026 : « Elimine tout ce qui ne
    fonctionne pas et garde tout ce qui être amélioré » ; groupe 1 « Donne moi la meilleure solution » (solution retenue :
    tout éliminer), groupe 2 « Éliminer les négatives », groupe 3 « Arrêter les négatifs »)** : à partir de la séance du
    lundi 28/12/2026, plus aucun calcul, affichage, enregistrement ni commentaire pour :
    - **Groupe 1, échecs selon leur propre règle figée** : la stratégie principale (ABANDON au contrôle de 200 trades de
      la règle séquentielle du 05/11, constaté le 23/12) et toute sa famille au sens de la règle 30 : variantes A à D,
      tests 8 à 11, filtre delta (REJETÉ par sa règle du 30/10), pétrole ; avec elle la PAUSE et les garde-fous de
      `risk_guard.py`, qui ne portaient que sur la principale (la révision de la PAUSE du 27/12 devient sans objet). Le
      simple balayage (ABANDONNÉ le 16/11). Les versions du test 16 rejetées ou en échec à leur jalon : filtrée (REJETÉE
      à son 100e trade le 24/12), minute, minute + R1, minute + R1 + R7c. minute + R1 + R4 (REJETÉE le 17/12) reste
      calculée comme référence de sansexcl et socle de bornes, sans commentaire ; la base 15 minutes reste la référence
      de zonestops.
    - **Groupe 3, versions jugées arrêtées avant leur verdict (cumul négatif au 24/12)** : V2 (−8,0R, 16 trades sur 30),
      union (−69,8), zonestops + tendance (−89,5), capitulation (−8,5), I2 (−28), zscible (−57), lentetv (−3,5). Leur
      cumul final est affiché à part par `verdicts_fce1.py`, sans verdict (arrêt par décision, pas par critère).
    - **Groupe 2, versions d'information à cumul négatif** : balayage, suiveuse, intérieur, origine, cassestops,
      principeA, lente, r7c, r7b, stopzone, sortie2, r1lente, règlement, niveauxjour, deuxième, attente, extrême, volsec,
      creux15, bougies, remed (en plus de celles déjà arrêtées par la règle 71).
    **Gardé, pour être amélioré** : la version présentée bornes (règle 101), zonestops (jugée, règle 82), M1 et I1
    (règle 91), sansexcl (règle 94), les tests 29 (ecartouv) et 30 (structure), les 3 candidates du test 20, les versions
    d'information positives (plusieursmois, aimant, plafond, rebondmeche, limitestops, milieu, r1annonce, balayée) et
    arbre ; l'écart continue (période 2, verdict à 100 trades), le swing sans argent, les scénarios de l'analyste, la
    lecture du FCE1 (règle 37) et les niveaux du soir. Mise en œuvre : `scripts/rejeu_fce1.py` (ensemble `STOPPED105`,
    actif dès le 28/12 ; le rejeu des séances antérieures est identique à l'octet près, vérifié sur les 21/12 et 24/12),
    `scripts/verdicts_fce1.py` (versions arrêtées à part), routines du matin, du soir et de 22h20 allégées, routine 1
    minute du filtre delta désactivée. Le code et les données passés ne sont pas effacés. Une version arrêtée ne peut
    revenir que comme nouveau test (règle 29). Aucun argent réel (règle 70).

106. **Tests 31 et 32 (décisions de l'utilisateur, samedi 26/12/2026 : « Exécute A et B », puis, au rappel de la règle
    29 (12 levées déjà en décembre, samedi et non dimanche), « Je lève la limite pour A et B »)** : limite levée pour ces
    deux tests (31e et 32e levées de décembre, registre lignes 114 et 115, 187 décisions, seuil 3,46). Fiches figées avant
    tout code : `docs/test_31_base15_zonestops_fige_2026-12-26.md` (A : base 15 minutes + zonestops, en avant à partir du
    28/12, verdict à 100 trades) et `docs/test_32_niveaux_veille_automatiques_fige_2026-12-26.md` (B : faux passage du
    plus haut et du plus bas de la veille, niveaux automatiques, phase 1 sur l'historique 1 minute du 17/09 au 24/12,
    phase 2 en avant jusqu'à 300 trades). Aucun argent réel (règle 70).

107. **Trois tests de janvier 2027 (décisions de l'utilisateur, vendredi 01/01/2027 : « Il faut corriger les défauts du
    30 », choix « Cibles de 3 points ou moins » à lancer le « Dimanche 03/01 » ; puis « il faut corriger les calls contre
    une séance de baisse et privilégier les puts et voir le défaut de r1 qui bloque les vente » ; au rappel de la règle 29
    (un test par mois), « Je lève la limite pour 3 tests » ; sens défini « Selon la séance »)** : limite levée pour trois
    tests séparés, chacun jugé contre bornes sur les mêmes séances : test 33 (cibles de 3 points ou moins : viser la zone
    suivante), test 34 (pas de call quand la séance est en baisse, pas de put quand elle est en hausse), test 35 (R1 jugé
    sur la structure au lieu des 60 dernières minutes). Fiches en projet : `docs/test_33_cibles_proches_projet_2027-01-01.md`,
    `docs/test_34_sens_seance_projet_2027-01-01.md`, `docs/test_35_r1_structure_projet_2027-01-01.md`. Elles ne sont ni
    figées, ni inscrites au registre, ni calculées avant la validation écrite de l'utilisateur le dimanche 03/01/2027 ;
    le seuil du registre sera recalculé à l'inscription. Aucune règle figée n'est modifiée. Aucun argent réel (règle 70).

108. **Test 36 : recherche des 3 meilleurs setups de PUT intraday sur 2026 (décisions de l'utilisateur, samedi 02/01/2027 :
    « Je veux vous cherchiez les 3 meilleurs setup qui se répètent plusieurs fois par semaine sur l année 2026 pour les puts » ;
    au rappel de la règle 29 (4e test de janvier, samedi et non dimanche), « Je lève la limite » ; données « Les deux »,
    catalogue « Les deux », critère « t par séance, 1 pt de frais »)** : limite levée pour ce 4e test de janvier. Fiche figée
    avant tout code : `docs/test_36_recherche_setups_put_fige_2027-01-02.md` (24 setups de PUT, 15 minutes du 26/05 au 31/12,
    contrôle en 1 minute du 16/09 au 31/12, au moins 2 trades par semaine, classement par t par séance). Recherche
    exploratoire : ses 3 gagnants sont des candidats ; un suivi en avant demandera une fiche figée et une décision écrite.
    Registre ligne 116. Aucune règle figée n'est modifiée. Aucun argent réel (règle 70).
    **Résultat (02/01/2027)** : `docs/test_36_resultats_2027-01-02.md`. Aucun candidat : les 3 meilleurs éligibles (double
    sommet t 0,62 ; repli sur la moyenne 20 t 0,43 ; bougie intérieure t 0,39) ont chacun une moitié négative et ne battent
    pas nettement le placebo. Rien n'est mis en suivi en avant.
