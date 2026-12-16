# Audit critique de toutes les stratégies suivies (dimanche 29/11/2026)

Demande de l'utilisateur : « Refais un audit sur les différentes stratégies », puis « a + audit critique ».
Relecture des résultats existants : chaque script figé relancé sur le cache (données jusqu'au bilan du
vendredi 27/11), sans appel TradingView, sans règle nouvelle (ce n'est pas un test, règle 29). Aucune règle
n'est modifiée par cet audit : chaque recommandation est une décision à prendre par écrit, le 6/12 ou plus
tard.

## 1. Vue d'ensemble

| Stratégie | Argent | Trades suivis | Résultat | Verdict prévu | État |
|---|---|---|---|---|---|
| **Swing RSI(2), calls** | **réel** | modèle : 7 depuis le 05/11 (5 « pris ») ; **réel : 0** | modèle −5,07 R (−228 EUR à 45 EUR) ; réel 0 EUR | contrôle d'exécution à 30 trades | ⚠️ jamais exécuté |
| Principale SMA20 (10 marchés) | non | 104 depuis le 28/10 | +39,4 R (puts +36,4 R, calls +3,0 R) ; plafonné 5 R +30,8 R | règle séquentielle : +72 R à 200 trades | en cours |
| Variante D « exécutable turbo » (condition) | non | 59 (règle séquentielle à 3 pts) | plafonné +0,6 R | +72 R à 200 trades | ⚠️ très loin |
| Variantes A, B, C (depuis le 06/11) | non | A 73, B 53, C 48 | A +3,1 R (−1,0 R à 3 pts), B +22,9 R, C +29,2 R | 100 trades | en cours |
| Écart continue | non | 105 | +10,5 R (3 pts +7,0 R), t 1,90 | 100 trades, t ≥ 1,65 | ⚠️ **seuil atteint : le script affiche CONFIRMÉE** |
| Simple balayage | non | 170 | +56,6 R (plafonné +30,9 R) | 100 trades | ⚠️ abandonnée le 16/11, mais le script affiche CANDIDATE AU RÉEL |
| P2 (rejet plus haut / plus bas de la veille) | non | 8 depuis le 09/11 | −4,7 R à 3 pts, t −1,36 | 150 trades, abandon à −15 R | ⚠️ trop lent |
| Pétrole (WTI, Brent) | non | 14 depuis le 30/10 | +9,9 R (dont +8,5 R sur un trade) | 50 trades | en cours |
| Alternance (test 11) | non | E1 5, E2 40, E3 6 | E3 +6,2 R | 100 trades | en cours |
| Filtre delta | non | 28 trades filtrés | masqué jusqu'au seuil | 30 trades filtrés | ⏳ verdict imminent |
| Test 16 (FCE1, 6 versions jugées + 7 d'information) | non | départ le 30/11 | — | 30 puis 100 trades | démarre lundi |

Garde-fous (`risk_guard.py`) : argent réel 0 EUR, 0 trade réel ; principale hypothétique +39,4 R, pire écart
−12,8 R, 4 journées à −3 R ou pire (29/10, 09/11, 11/11, 27/11). Tous les contrôles de référence des scripts
sont « OK » (les scripts redonnent leurs chiffres figés).

## 2. Constats critiques, par ordre d'importance

### 1. La seule stratégie en argent réel n'a jamais été exécutée
- Depuis le 05/11, le modèle du swing a pris 5 positions (S&P 500 le 16/11 ; Euro Stoxx 50, FTSE MIB, DAX et
  CAC 40 le 17/11). Aucune n'a été achetée : signaux non transmis le 17/11 (quota TradingView épuisé, règle 32)
  et S&P 500 non acheté (règle 33). Journal réel vide, 0 EUR.
- Les 5 positions du modèle ont toutes été stoppées le 20/11 (−5,07 R, environ −228 EUR) : ne pas les avoir
  prises a évité la perte, mais le contrôle d'exécution à 30 trades ne mesure encore rien (0 sur 5).
- Vérifié : aucun stop du 20/11 n'a été sauté par un écart d'ouverture ; tous ont été touchés en séance.

**Décision à prendre** : soit exécuter réellement les prochains signaux et les noter au journal, soit dire
par écrit que le swing est suspendu en réel ; aujourd'hui, la stratégie « en argent » est de fait sans argent.

### 2. Le swing concentre le risque sur un seul mouvement de marché
- Les 5 positions de la mi-novembre étaient 5 indices qui baissent ensemble : une seule journée (20/11) a
  coûté 5 R, soit environ 228 EUR, **45 % de la limite globale de −500 EUR**. Deux journées de ce type
  suffisent presque à déclencher l'arrêt global.
- Historique du swing (1 332 trades, +92,5 R, 69 % de gagnants, gain moyen 0,60 fois la perte moyenne) : la
  stratégie gagne souvent un peu et perd parfois beaucoup, surtout quand tous les indices cassent ensemble.

**Décision à prendre** (règle de risque, pas de signal) : limiter le risque ouvert simultané, par exemple
3 positions au plus ou 1 seule par zone (Europe, États-Unis, Suisse-Royaume-Uni). Le mesurer sur l'historique
serait un test (règle 29).

### 3. L'avantage de la principale vient des puts tenus plusieurs jours, que la variante D ne peut pas tenir
- Principale : +39,4 R sur 104 trades, dont **+36,4 R par les puts** (calls +3,0 R). Variante C (puts
  seulement) : +29,2 R sur 48 trades depuis le 06/11, presque autant que la principale (+26,2 R sur 60).
- Variante A (sortie le jour même) : +3,1 R, et −1,0 R à 3 points. Variante D (exécutable en turbo, sortie à
  21h45) : +3,3 R à 1 point, +0,6 R plafonné à 3 points. Ce n'est donc pas le coût qui tue D (à 1 point elle
  reste faible) mais la sortie forcée le soir : les gros gains sont des puts gardés plusieurs jours (par
  exemple FTSE MIB 12/11 → 17/11 +5,5 R, 18/11 → 20/11 +6,7 R).
- Le mois de novembre a été baissier (CAC 40 8 217 le 17/11, 7 928 au plus bas le 20/11 ; S&P 500 7 417 le
  16/11, 6 883 le 20/11) : le résultat des puts dépend de ce régime.
- Condition D : +0,6 R pour +72 R exigés à 200 trades ; elle sera très probablement abandonnée, ce qui
  arrêtera toute la famille de la principale (règle 30).

**Décision à prendre** : accepter l'arrêt prévisible de la famille par la règle 30, ou figer un dimanche une
version « turbo gardé la nuit » (comme le swing), qui serait un nouveau test.

### 4. Deux scripts affichent un verdict qui contredit la décision enregistrée
- **Simple balayage** : abandonnée au seuil des 100 trades le 16/11, mais le script recalcule son verdict à
  chaque passage et affiche aujourd'hui « CANDIDATE AU RÉEL » (170 trades, +56,6 R). Le résultat est porté
  par quelques gros gains (Russell 2000 +16,35 R sur un trade ; plafonné à 5 R : +30,9 R) et recoupe la
  principale (37 % des trades identiques, corrélation journalière 0,68) : ce n'est pas une diversification.
- **Écart continue** : 105 trades, +10,5 R, +7,0 R à 3 points, t 1,90 ≥ 1,65 : le script affiche
  « CONFIRMÉE ». Ce verdict n'est inscrit ni au registre ni dans les règles. Le seuil de t 1,65 a été fixé
  avant le début, mais il est bas face aux 114 décisions du registre (seuil de Bonferroni d'environ 3,3).
  Avantage réel : aucun trade commun avec la principale et une corrélation de 0,44 seulement.

**Décisions à prendre** : figer dans les scripts le verdict lu au 100e trade (outillage, ne change aucune
règle) ; inscrire le verdict de l'écart continue et décider de sa suite le 6/12 (suivi prolongé, pas
d'argent sans une nouvelle validation).

### 5. Trop de suivis en parallèle pour les seuils utilisés
- Environ 20 hypothèses sont suivies en même temps (principale et ses 5 variantes, écart continue, simple
  balayage, P2, pétrole, 3 versions de l'alternance, filtre delta, 6 versions jugées du test 16), la plupart
  avec un seuil de t autour de 2 (environ 2 % de chances de passer par hasard chacune) : on doit s'attendre à
  ce qu'une stratégie passe sans valeur réelle.
- Le registre compte 114 décisions ; le seuil noté (3,25) n'a pas été recalculé.

**Décision à prendre** : arrêter les suivis qui n'aboutiront pas dans un délai raisonnable (voir 6) et exiger
une confirmation sur des séances nouvelles avant tout argent réel.

### 6. Certains suivis sont trop lents pour conclure
- P2 : 8 trades en 3 semaines ; à ce rythme, le verdict à 150 trades arriverait dans environ un an.
- Alternance E1 et E3 : 5 et 6 trades ; verdict à 100.
- Pétrole : 14 trades en un mois ; verdict à 50 vers février. Son résultat (+9,9 R) repose sur un trade
  (+8,5 R), alors que l'historique avant le suivi était négatif (−9,5 R).

### 7. Test 16 : points de vigilance avant le départ
- Six versions jugées et sept d'information, réglées sur les mêmes 7 séances (règles 44 à 55) : seul le
  suivi en avant compte.
- Le rejeu dépend d'une demande manuelle chaque soir (pas de tâche programmée) : une séance oubliée est
  perdue pour le suivi.
- Données 1 minute : les soirées peu échangées ont des minutes sans cotation (19/11 : 136 minutes manquantes
  entre 19h et 21h30 ; 26/11, Thanksgiving : 141). Ce sont des minutes sans échange, pas des erreurs, mais un
  stop ou une cible touchés dans ces trous sont datés à la minute suivante.

### 8. Outillage
- `frozen_15m_alternance.py` réécrit son fichier de trades à chaque passage, mais le bilan ne le versionne pas :
  la copie du dépôt est vide (en-tête seulement).
- `scripts/rejeu_fce1.py` : deux listes internes portaient le même nom dans la version filtrée et la nouvelle
  version R7 ; corrigé le 29/11 (règle 55), aucun résultat changé.
- Coûts : la principale compte 1 point (équivalent CAC), la variante D 3 points (règle figée), le FCE1 1 point
  (règle 41) ; cohérent avec l'écart de 0,01 EUR du turbo, mais D reste jugée à 3 points.

## 3. Corrélations et recoupements (trades clos, par jour d'entrée)

| | Principale | Simple balayage | Écart continue | Pétrole |
|---|---|---|---|---|
| Principale | 1 | 0,68 | 0,44 | 0,24 |
| Simple balayage | 0,68 | 1 | 0,23 | 0,18 |
| Écart continue | 0,44 | 0,23 | 1 | 0,43 |
| Pétrole | 0,24 | 0,18 | 0,43 | 1 |

Trades identiques à ceux de la principale : variantes C 100 %, B 94 %, A 82 %, D 79 %, simple balayage 37 %,
écart continue 0 %, pétrole 0 %.

## 4. Recommandations (avis, pas décisions)

1. **Swing** : décider d'exécuter réellement (et noter chaque ordre) ou de suspendre par écrit ; ajouter une
   limite de risque ouvert simultané (par exemple 3 positions ou 1 par zone).
2. **Écart continue** : inscrire au registre le verdict « confirmée » (seuil atteint à 105 trades) ; pas
   d'argent réel, suivi prolongé jusqu'à confirmation sur une période nouvelle.
3. **Simple balayage** : garder l'abandon du 16/11 ; corriger l'affichage du script (verdict figé au 100e
   trade).
4. **Principale** : laisser jouer la règle 30 ; la seule piste sérieuse est un turbo gardé la nuit (nouveau
   test, un dimanche).
5. **P2, alternance E1 et E3** : envisager l'arrêt (trop lents) le 6/12.
6. **Test 16** : automatiser le rejeu du soir, ne plus ajouter de version.

## 5. Ce qui est sain
- Tous les scripts figés redonnent leurs chiffres de référence ; aucun ne regarde la suite d'après les
  contrôles en place.
- Les décisions sont toutes écrites (règles 1 à 55) et le registre est à jour pour les tests.
- Le risque réel est nul aujourd'hui (0 EUR engagé) et les garde-fous sont en place.

## 6. Suite donnée le 29/11

- Recommandation 3 appliquée (outillage, « Ok pour ta recommandation ») : `scripts/frozen_15m_single_sweep.py`
  lit désormais le verdict une seule fois, sur les 100 premiers trades clos. Il redonne bien la décision
  enregistrée : **ABANDONNÉE au 100e trade, clos le 16/11 à 17h45** (100 trades : +0,85 R à 1 point, −6,20 R à
  3 points, −4,60 R plafonné, contre +6,50 R pour la principale). Le recalcul sur tous les trades est affiché
  pour information seulement. Aucune règle modifiée.
- Décisions de l'utilisateur du 29/11 (« 1a avec 3 positions, 2, 5, 6 ») : swing exécuté réellement avec
  3 positions au plus dès le 30/11 (règle 56) ; P2 et alternance E1, E3 arrêtés (règle 57) ; écart continue
  CONFIRMÉE au 100e trade, sans argent, suivi prolongé (règle 58, script corrigé) ; rejeu automatique du
  FCE1 chaque soir à 22h20 (règle 59). Recommandation 4 (principale) : rien à faire, la règle 30 joue.
