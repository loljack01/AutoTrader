# Audit des règles et de leur application (mardi 22/12/2026)

Demande de l'utilisateur : « Audite les règles et recherche toutes les erreurs ». Relecture des 97 règles de
`docs/regles_execution.md`, du registre `docs/registre_tests.csv`, de `CLAUDE.md`, de la skill `analyse-fce1`, des
consignes des routines, et contrôle des constantes de `scripts/rejeu_fce1.py` contre le texte des règles.
Relecture et outillage seulement : aucun calcul de règle nouvelle (règle 29), aucune règle modifiée.

## Ce qui est conforme

- Numérotation 1 à 97 complète ; décomptes des levées de décembre cohérents avec le registre (lignes 94 à 99 = levées
  12 à 17 du 12/12, d'où la « 18e » du test 18) ; seuils de Bonferroni du registre (3,42 à 3,46) cohérents avec les
  règles 85, 91, 92, 94 et 95.
- Constantes du rejeu conformes aux règles : frais 1 point (41), stop 2 points, cassure 3 points, cible minimale
  3 points (37), F1 2 points, exclusions 15h30-15h45, 17h30-17h35 et annonces ±15 min (35, 64), R4 17h15-17h45 (49),
  entrées 8h15-21h30 (59), D1 (61), aimant 4, lente 5 min, annonce 60 min (63), milieu 30 % et 20 points (65), volsec,
  attente (66), plafond, pause (67), règlement 2 points (72), extreme, balayage, deuxieme (73), creux15 12 bougies (74),
  principeA 1 point (75), suiveuse 2 points (76), limitestops 3 points (77), V2 poche 8 et égaux 1 point (78), M1, I1,
  I2 (91), zscible 2 et 1 point (92), régime 30 min, seuils 0,30 et 0,20 (96).

## Erreurs trouvées

| # | Gravité | Où | Erreur | Preuve |
|---|---|---|---|---|
| 1 | Forte | Règle 71, « Échéance du 18/12 » | Écrit « passage au contrat de **mars** » : les contrats CAC 40 sont **mensuels**, le suivant était **janvier** (FCEF2027). Et la consigne « le soir du 18/12 » arrivait trop tard : FCE1! est passé sur janvier **dès l'ouverture du 18/12** | Cache 1 minute : clôture du 17/12 à 21h59 8072,5 (décembre), ouverture du 18/12 à 8h00 8083,5 (janvier), écart janvier − décembre au règlement du 17/12 +12 |
| 2 | Forte | Niveaux du 18/12 (`data/niveaux_cles.csv`) | Les 5 niveaux du 18/12 ont été écrits le 17/12 avec des barres du contrat de **décembre**, puis joués sur le contrat de **janvier** : environ 12 points trop bas. Les résultats du 18/12 enregistrés dans `data/suivi_test16_filtres.csv` reposent sur ces niveaux | Même preuve que le point 1 ; niveaux 8090, 8066, 8050, 8031, 8010 tirés des barres du 16 et du 17/12 |
| 3 | Forte (corrigée le 21/12) | Niveaux de plusieurs mois | Non décalés au changement de contrat ; faux cours 8590 du 14/04 ; moyennes mobiles périmées | Règle 97, `docs/revision_niveaux_plusieurs_mois_2026-12-21.txt` |
| 4 | Moyenne (corrigée le 22/12) | `scripts/rejeu_fce1.py` | M1 affiché sous l'étiquette « zonestops » dans le détail, d'où une fausse correction le 21/12 | Commit 2ad11d1 |
| 5 | Moyenne | Filtre de tendance (principale, règle 89 zstendance, règle 95 lentetv) | Moyenne 20 jours calculée sur le contrat continu **non ajusté** : pendant 20 séances après chaque changement de contrat, elle mélange deux contrats (ici environ +12 points sur les dernières clôtures) et peut changer le sens de la tendance | `tendance_haussiere` lit `journalier_fce1` (cache 1D non ajusté) |
| 6 | Moyenne | Règles 16, 71, 78, 82 contre le registre | Seuils incohérents : le registre exige t ≥ 3,46 après 183 décisions, mais les verdicts du test 16 et de zonestops demandent t ≥ 2, et la V2 est jugée à 30 trades sans aucun seuil de t | Règles 49, 54, 71, 78, 82 ; registre ligne 111 |
| 7 | Moyenne | Règle 5 et `risk_guard.py` | La PAUSE (−15R sous le plus haut) est déclenchée depuis plusieurs jours, mais aucune règle ne dit qui fait la « révision », quand, ni ce qu'elle décide | Bilan du 21/12 : écart −18,60R |
| 8 | Faible | Règle 68 | Texte périmé : « Seul le swing est joué en argent réel » (contredit la règle 70 du 06/12) ; cite encore les contrôles swing de 17h55 et 21h42, désactivés le 06/12 | Règle 70 |
| 9 | Faible | Règle 34 | Texte périmé : « priorité aux appels du swing en argent réel » ; le budget (environ 50 par jour) est dépassé en pratique : la limite est tombée le 21/12 après environ 44 appels (12 en journée et 32 au bilan) | Bilan du 21/12 : swing et pétrole manquants (aussi le 18/12) |
| 10 | Faible | Règle 37 (e) | Texte périmé : « 3 points de frais » ; la règle 41 a remplacé par 1 point (la skill est à jour) | Règle 41 |
| 11 | Faible | Règles 5, 7, 8, 9, 12, 56, 59 | Passages remplacés par des règles plus récentes (16, 15, 29, 57, 60, 70) sans renvoi dans leur texte | Lecture |
| 12 | Faible | `scripts/day_plan.py` | Affiche encore « Positions SWING en argent » et date mal le niveau 8141 (« 21/12 08:15 ») | Plan du 21/12 |

## Corrections qui demandent une décision écrite de l'utilisateur

- Point 1 : corriger le texte de la règle 71 et fixer la procédure de changement de contrat (contrat de janvier,
  échéance le vendredi 15/01/2027 : décaler les niveaux le soir du **jeudi 14/01**, veille du passage).
- Point 2 : choisir entre (a) laisser le 18/12 tel quel avec une note ; (b) rejouer le 18/12 avec ses niveaux décalés
  de +12 (écart connu le 17/12 au soir) et remplacer ses lignes du suivi (correction de données, pas une règle nouvelle).
- Points 5 à 7 : choix de méthode (ajustement des moyennes au changement de contrat, seuil de t unique, procédure de
  révision de la PAUSE).
- Points 8 à 12 : corrections de texte ou d'affichage, sans effet sur les résultats.

## Suite (22/12/2026, décision « Toutes ») : règle 98

| # | État |
|---|---|
| 1 | Corrigé : note sur la règle 71, procédure de changement de contrat (règle 98, étape 5 bis de la tâche de 22h20, options `--echeance` et `--decaler` du script de révision) |
| 2 | Corrigé : 18/12 rejoué avec les niveaux décalés de +12 ; anciennes lignes archivées (`data/suivi_test16_filtres_avant_contrat.csv`) |
| 8 à 11 | Corrigés : notes de renvoi sur les règles 5, 7, 8, 9, 12, 34, 37, 56, 59 et 68 |
| 12 | Corrigé : `day_plan.py` (heure de formation des sommets et creux, libellés sans argent) |
| 5 à 7 | En attente d'une décision de méthode |

## Suite (22/12/2026) : choix de méthode et nouvelle erreur (règle 99)

| # | État |
|---|---|
| 5 | Affichage seulement : tendance ajustée au changement de contrat dans le rejeu et le plan |
| 6 | Deux seuils affichés : `scripts/verdicts_fce1.py`, repris chaque soir par la tâche de 22h20 |
| 7 | Révision un dimanche : `risk_guard.py` donne la date ; révision programmée le dimanche 27/12/2026 |
| 13 (nouveau) | **Verdicts du test 16 jamais rendus** : minute, minute + R1, minute + R1 + R4 (présentée) et minute + R1 + R7c sont rejetées à leur 100e trade ; la présentée reste en place jusqu'à décision écrite |
| 14 (nouveau) | La tâche de 22h20 présentait encore minute + R1 et minute + R1 + R7c comme « jugées » après leur échec au contrôle à 30 trades : corrigé (étape 7 b) |
