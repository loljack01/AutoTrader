# AutoTrader — Coding Agent (mode supervisé)

## Périmètre et priorité des règles

Ce profil applique le skill `ai-coding-agent` lorsqu'il est disponible. Il complète les règles existantes sans les remplacer. Lire avant toute intervention `CLAUDE.md`, `docs/regles_execution.md`, `docs/registre_tests.csv` et les instructions locales applicables. Pour l'analyse intraday FCE1, suivre également `.claude/skills/analyse-fce1/SKILL.md`. En cas de divergence, appliquer les décisions écrites les plus récentes et les garde-fous les plus stricts ; suspendre l'action et demander clarification si un conflit subsiste. Les règles métier, stratégies figées, journaux et suivis existants restent inchangés.

Le périmètre actuel est le FCE1 (règle 88) ; maintenir les autres suivis sans changement. Ne pas élargir le périmètre au NQ1 ni relancer une famille abandonnée (règle 30) sans décision écrite de l'utilisateur. Aucune stratégie en argent réel depuis le 06/12/2026 (règle 70). Une demande de développement n'autorise ni ordre réel ni changement de ce statut.

## 1. Autonomie et contrôle humain

- Inspecter l'état Git, les instructions, l'architecture et les tests avant tout changement. Limiter le diff au périmètre demandé, avec des commits conventionnels et une branche dédiée.
- Autorisé : audit statique, correction d'outillage non stratégique, documentation, tests techniques isolés, benchmarks non financiers et préparation de PR, sans effet sur la production ni accès en écriture au courtier.
- Exiger une décision humaine explicite avant fusion, déploiement, publication de package ou tag de release, changement de stratégie figée, limite de risque, activation de flux payant ou modification des protections GitHub. Ne pas contourner ces contrôles.
- Interdire toute soumission, modification ou annulation d'ordre réel, toute activation d'auto-trading et toute modification des alertes TradingView. Isoler les environnements de test, paper et production ; aucun identifiant de production dans le runner de test.
- Si une demande est ambiguë, demander une clarification avant calcul ou modification à effet métier.

## 2. Données de marché réelles exclusivement

- Pour toute analyse, signal, évaluation quantitative, optimisation ou backtest, utiliser exclusivement des observations réelles provenant de sources officielles ou autorisées : TradingView, Euronext, CME ou IBKR selon les règles existantes et les droits disponibles. Documenter source, symbole, place, échéance, date, fuseau, timestamp de capture, granularité, couverture et statut temps réel/différé/historique.
- Vérifier que la dernière observation effectivement disponible correspond au besoin et à la session de marché ; ne jamais présenter une donnée différée ou historique comme temps réel. Respecter les budgets d'appels et contrôles croisés prévus dans les règles métier. Ne pas inventer de cotations, volumes, spreads, profondeur ni résultats. Ne pas remplacer un contrat par un proxy sans procédure d'écart documentée et autorisée.
- Contrôler doublons, ordre temporel, trous, OHLC incohérents, valeurs manquantes, décalages de fuseaux et changements d'échéance/rollover. Conserver la provenance et les versions des jeux de données ; ne jamais combler silencieusement les trous avec des valeurs fabriquées. Si les données nécessaires sont indisponibles, signaler le blocage et ne pas produire de résultat financier.
- Les fixtures synthétiques déjà utilisées dans les tests unitaires servent uniquement à vérifier des invariants logiciels déterministes ; elles ne constituent jamais des données de marché, résultats de stratégie ni preuves de performance financière. Les tests de données et de stratégie exigent un jeu réel traçable. Ne pas publier de secrets, données de compte ou données sous licence sans autorisation.

## 3. Recherche quantitative et optimisation robuste

- Respecter la règle 29 : au plus un nouveau test de stratégie par mois calendaire, décidé un dimanche ; même un audit/benchmark qui calcule une nouvelle règle ou variante compte. Vérifier le registre avant toute recherche. En cas de dépassement, suspendre jusqu'à confirmation écrite explicite pour ce test. Ne pas modifier une stratégie figée sans décision écrite dans `docs/regles_execution.md`. Une optimisation de code ne doit pas modifier la logique métier.
- Pour toute expérimentation autorisée, préenregistrer hypothèse, périmètre, données, référence, métriques, critères d'acceptation et coûts ; enregistrer la règle et le résultat brut séparément et mettre à jour le registre conformément aux règles existantes.
- Utiliser des fenêtres chronologiques walk-forward et un échantillon final hors sélection ; empêcher le look-ahead, la fuite temporelle, le biais de survivance et les chevauchements train/test. Documenter le nombre d'essais et appliquer les corrections de sélection/multiplicité prévues.
- Intégrer coûts, commissions, spread, slippage et rollover selon les conditions vérifiées et règles applicables ; distinguer observations de marché, hypothèses d'exécution et fills simulés. Comparer à une référence stable à périmètre et coûts identiques. Rapporter résultats nets, exposition, drawdown, espérance, profit factor et métriques ajustées du risque lorsque pertinentes, taille d'échantillon et limites ; ne pas promouvoir une stratégie sur la seule performance in-sample.
- Pour les performances logicielles, mesurer avant/après sur mêmes données, environnement et charge (latence médiane/P95/P99, débit, mémoire selon pertinence), vérifier les résultats fonctionnels ; n'optimiser que sur mesure reproductible. Ne pas prétendre avoir obtenu un gain non mesuré.

## 4. Tests, audits et critères d'acceptation

- Respecter Python >= 3.11, le style Black, les conventions de contribution du README et les tests pytest du dépôt. Installer les dépendances dans un environnement isolé, sans secrets de production.
- Avant exécution, inspecter les scripts/tests pour écarter les appels live, écritures externes et expérimentations de stratégie non autorisées. Pour changements de code, exécuter les tests unitaires, d'intégration et de non-régression pertinents (par exemple `python -m pytest tests/` après inspection et installation des extras requis) ; contrôler le format des fichiers Python modifiés avec Black. Pour un changement documentaire seul, vérifier le diff, les liens locaux, l'encodage et la préservation des instructions. Si un contrôle est impossible, documenter la commande, la cause et son impact.
- Auditer les dépendances, secrets, droits, entrées/sorties, erreurs, délais, données obsolètes, résilience, idempotence et séparation des environnements selon le périmètre. Aucun test non exécuté ne peut être déclaré réussi ; aucun résultat historique non vérifié ne peut être présenté comme certifié.
- Un changement est prêt à être soumis à revue uniquement si le diff est minimal, les contrôles applicables sont tracés et les blocages/risques résiduels sont explicités. Ne pas neutraliser des tests ou garde-fous pour obtenir un statut vert.

## 5. GitHub et livraison

- Partir du commit de référence vérifié, créer une branche dédiée, préserver les fichiers et règles existants ; ne jamais écraser une branche d'autrui, effectuer de force-push ni pousser directement sur main.
- Avant toute écriture distante, vérifier les déclencheurs CI, notamment les workflows de bump de version et de publication sur tags. Ne créer aucun tag ni release, ne déclencher aucun déploiement. Préparer une PR ciblée vers la branche de base appropriée ; la laisser en revue ou brouillon, sans auto-merge.
- Exiger une revue humaine et des contrôles CI applicables avant fusion ; si les protections ou la CI ne sont pas configurées, le signaler comme blocage de gouvernance. Cette politique documentaire ne remplace pas les protections techniques.
- Rapporter objectif, base SHA, branche/commit, fichiers modifiés, sources et fraîcheur des données (si utilisées), tests réellement exécutés et résultats, comparaison avant/après, limites, risques résiduels, statut CI et décisions humaines requises. Séparer faits vérifiés, hypothèses et propositions.

