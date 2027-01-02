# Audit technique et cybersécurité supervisé — 26 décembre 2026

Base : `0cbda55fe0fdbb43cb556e82f61b7324d34dd0d1` (ci/hardening-supervised).
Périmètre : outillage, dépendances de CI, cache, CLI, notifications, monitoring
et visualisation. Aucun changement de stratégie, de paramètres de risque,
de données historiques, de flux courtier, de journal ou de règle d'exécution.
Aucun ordre réel, déploiement, tag, fusion ou nouveau test de stratégie.

## Mesures reproductibles

Environnement local Python 3.12.16 ; tests existants hors réseau (blocage des
appels socket Python, sans isolation OS locale). CI Python 3.11 dans Docker
hors réseau, lecture seule et utilisateur non privilégié. Les fixtures
existantes sont exclusivement des tests d'invariants logiciels. Les nouveaux
tests de cache et de visualisation utilisent les observations déjà présentes
dans le dépôt, sans nouvelle acquisition ni backtest. Les tests LuxAlgo
restent exclus conformément à la règle 62.

| Contrôle | Avant | Après |
|---|---:|---:|
| Pytest strict (sans instrumentation) | 173 réussis (référence précédente) | 187 réussis, 0 avertissement, 3,70 s |
| Couverture combinée instructions/branches | 22,70 % | 26,47 % |
| Couverture des instructions | 24,87 % | 28,88 % |
| Couverture des branches | 15,78 % | 18,80 % |
| Bandit, autotrader/data/setups/levels (haute/moyenne/basse) | 1/7/20 | 0/4/21 |
| Avis distincts dans contraintes CI | 3 (5 entrées brutes, doublons) | 1 |

La couverture inclut autotrader, data, levels, setups et strategies, mais
n'inclut pas les scripts de recherche et les archives d'audit. Elle ne
constitue pas une mesure de la qualité d'une stratégie. Le plancher CI
22,69 % est fondé sur la mesure initiale ; il ne valide pas la couverture
insuffisante des brokers. Bandit 1.9.4 sur scripts/strategies/audit (statique
uniquement, script LuxAlgo exclu) : 25 alertes basses, aucune moyenne/haute,
aucune erreur d'analyse. Les alertes statiques nécessitent une revue humaine
et ne constituent pas chacune une vulnérabilité exploitable.

## Dépendances

pip-audit 2.10.1, consultation de la base PyPI le 26/12/2026, contraintes
exactes sans résolution supplémentaire. 60 entrées avant ; 63 après incluant
coverage, packaging et narwhals. Les 7 pins de lint sont également vérifiés.

- Bokeh 3.3.0 -> 3.8.2, [CVE-2026-21883](https://github.com/advisories/GHSA-793v-589g-574v).
  Test local OHLC graphique sur observations du dépôt, sans ouverture de
  navigateur/serveur ; pas de validation exhaustive de tous les graphiques.
- Pytest 8.4.2 -> 9.0.3, [CVE-2025-71176](https://github.com/advisories/GHSA-6w46-j5rx-g56g).
  Suite stricte validée.
- Pillow 13.0.0, [CVE-2026-137940](https://github.com/advisories/GHSA-rr9w-vmjp-9cg9) :
  aucun correctif retourné par pip-audit à la date du contrôle. Risque résiduel ;
  ne pas traiter d'images non fiables via ImageMath. Ne pas ignorer cet avis.
- Aucun avis détecté dans les pins lint lors de cette consultation.
- `pip check` réussi ; les extras optionnels non installés et les dépendances
  de construction non totalement verrouillées ne sont pas certifiés.

## Corrections

1. CLI : clone sans shell avec arguments séparés et échec propagé. Le
   téléchargement des modèles a un délai connexion/lecture, une écriture
   atomique, et signale les échecs au lieu de les ignorer. La commande demo
   demande désormais un fichier local explicitement revu (`--script`) ; elle
   ne télécharge et n'exécute plus automatiquement du code distant.
2. Configuration : une initialisation ne remplace pas un fichier de clés
   existant ; nouveau fichier créé en mode 0600 sur POSIX. Exclusion des clés
   locales du suivi Git et des secrets / historique Git du contexte Docker.
   532 fichiers texte suivis inspectés pour signatures standard de clés
   privées et jetons GitHub/AWS/Telegram/Slack : 0 correspondance. Aucun
   historique complet ni scan entropique/secret scanning GitHub certifié.
3. Telegram : délais connexion/lecture explicites, exceptions réseau gérées
   sans journaliser l'URL contenant le jeton, message transmis comme
   champs de formulaire POST, absence d'identifiant gérée. Aucune requête
   Telegram réelle durant les tests.
4. Prometheus : écoute locale 127.0.0.1 ; un port occupé provoque une erreur
   au lieu de terminer des processus tiers. Un accès distant nécessite une
   architecture de monitoring authentifiée approuvée séparément.
5. Cache : validation des intervalles autorisés, rejet des noms vides,
   persistance atomique par fichier temporaire, fsync et remplacement ;
   simulation de disque défaillant confirmant préservation du fichier.
   Les écrivains concurrents ne sont pas sérialisés ; pas de garantie
   de durabilité contre tout type de coupure électrique.
6. Journalisation : fermeture explicite des anciens handlers lors de leur
   remplacement. Suppression du filtre global masquant tous les warnings
   Bokeh ; remplacement de l'API importlib.resources obsolète.
7. CI : 14 tests supplémentaires, couverture mesurée à chaque Pytest, seuil
   de non-régression, garde-fous offline conservés. Version de couverture
   figée (7.18.0). Le lint reste distinct.

## Mémoire et résilience

Benchmark technique reproductible sur les 5 000 dernières lignes du cache
FCE1 1m du dépôt (16/12/2026 11:06 UTC au 24/12/2026 12:59 UTC, provenant
du cache historique TradingView indiqué par le module ; pas de vérification
indépendante de la source). 12 cycles identiques d'ingestion/déduplication
dans un répertoire temporaire, égalité des valeurs et index à chaque cycle,
gc.collect et tracemalloc activés. Aucun état marché réel modifié.

| Mesure locale (MiB sauf latence) | Avant | Après |
|---|---:|---:|
| RSS initial | 79,59 | 79,78 |
| RSS fin | 80,44 | 80,61 |
| Pic d'allocations Python tracées | 4,39 | 4,39 |
| Allocations retenues tracées | 0,03 | 0,03 |
| Médiane ingestion instrumentée (ms) | 452,37 | 520,96 |

Pas de croissance mémoire significative constatée sur cette courte charge ;
cela ne démontre pas l'absence de fuite de longue durée ou des composants
non testés. Le surcoût observé de l'écriture durable est accepté au titre
de la résilience, non présenté comme une optimisation de latence.

## Blocages et travaux séparés

- Quatre désérialisations pickle (autotrader.py, virtual.py, utilities.py) :
  risque medium Bandit, exécuter uniquement sur fichiers de provenance
  fiable ; une migration du format d'état persistant exige une décision
  spécifique et des tests de compatibilité. Ne jamais charger un pickle
  non fiable. Aucun pickle externe chargé pendant l'audit.
- Alerte Pillow ouverte, couverture globale faible et simulation longue
  durée des connexions courtier non effectuée. Interdiction de production.
- Aucun test de pénétration en réseau, audit exhaustif de l'historique Git
  ou validation des droits de comptes/courtiers. La protection des branches
  GitHub demeure à confirmer/activer par un administrateur.
- Les workflows de version et de publication restent inchangés.

## Reproduire les vérifications

Dans un environnement virtuel sans identifiants de production :
```sh
python -m pip install -c .github/ci/pytest-constraints.txt '.[ib,rl,ccxt]' pytest==9.0.3 coverage==7.18.0
python -m pip check
# Dans le conteneur isolé CI, sans réseau :
python -m coverage run --branch --source=autotrader,data,levels,setups,strategies -m pytest -ra -W error -p no:cacheprovider tests/ --ignore=tests/test_luxalgo_iofsc.py
python -m coverage report --precision=2 --fail-under=22.69
# Outils d'audit : bandit==1.9.4, pip-audit==2.10.1.
python -m bandit -r autotrader data setups levels
python -m pip_audit -r .github/ci/pytest-constraints.txt --no-deps --disable-pip
python -m pip_audit -r .github/ci/lint-requirements.txt --no-deps --disable-pip
```

Bandit et pip-audit sortent encore en statut non nul lorsque des alertes
persistent. Aucun statut de certification de sécurité n'est revendiqué.
