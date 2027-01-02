# Relecture des projets de tests 33, 34 et 35 (01/01/2027)

Demande de l'utilisateur : « Donne les stratégies pour correction aux experts graphiques et mathématiques et
statisticiens ». Relecteurs : smart money, Dow, Wyckoff, Elliott, graphique pur, quant ; statisticien (en attente au
moment de la synthèse). Aucun résultat calculé sur l'historique. Calculs du quant vérifiés (scipy).

## Avis par test

| Test | Smart money | Dow | Wyckoff | Elliott | Graphique pur | Quant |
|---|---|---|---|---|---|---|
| 33 cibles proches | corriger, garder | corriger (faible conviction) | garder corrigé | corriger, garder | garder corrigé | corriger, reporter en février |
| 34 sens de la séance | corriger, faible priorité | garder corrigé | garder corrigé | garder corrigé | garder corrigé | garder corrigé |
| 35 R1 structure | garder en priorité, corrigé | corriger ; deux côtés à trancher | corriger : creux pour un call, sommets pour un put | corriger (âge des pivots) | corriger ; deux côtés à trancher | abandonner |

## Corrections communes (accord large)

- Verdict : t de la différence journalière (version − bornes), jours sans trade = 0, toutes les séances du FCE1 ;
  si l'écart-type est nul, t = 0.
- Verdict RÉUSSI : en plus, total net de la version > 0 (bornes perd −59) et au moins 15 jours avec une différence.
- Seuil : 190 décisions après l'inscription des trois tests ; Bonferroni 5 % unilatéral, lu sur la loi de Student
  à n − 1 degrés de liberté (4,47 à 15 séances, 3,67 à 60, 3,58 à 100 ; 3,467 en loi normale).
- Verdict à 60 séances (fin mars environ) au lieu de 100 trades (à 15 séances, la puissance est quasi nulle :
  0,3 % pour un écart de +3 points par jour, σ ≈ 13) ; arrêt pour futilité à 30 séances si la somme < 0 et t ≤ −1.
- Phase 1 sur 02/12-31/12 (bornes n'existe qu'à partir du 02/12), sans verdict ; 30 et 31/12 montrés à part.
- Chaque version rejouée seule, une position à la fois ; afficher les trades modifiés directement et par effet en
  chaîne.
- Zigzag de la règle 79 recalculé chaque séance depuis 8h00 ; pivot confirmé à la clôture de la minute qui s'en
  éloigne de 12 points ; comparaisons strictes ; VWAP au prix typique depuis 8h00, minute incluse, sans arrondi ;
  données 1 minute de 22h20 gelées (md5).
- Interdit : garder après coup le meilleur des trois ou combiner 34 et 35 sans nouveau test.

## Points à trancher par l'utilisateur

1. Test 35 : structure lue d'un seul côté (fiche), du côté opposé (Wyckoff : creux pour un call, sommets pour un put),
   ou des deux côtés (Dow : bloqué si sommets OU creux baissent ; bloquerait aussi le gagnant du 31/12 à 12:21).
2. Test 33 : une zone sans importance écrite (zone du jour, plusieurs mois) compte-t-elle comme forte ? (avis
   partagés : forte pour Wyckoff et graphique pur, non forte pour Elliott et Dow, plusieurs mois forte pour smart money).
3. Verdict à 60 séances (quant) ou à 100 trades (fiches).
4. Garder les trois, ou suivre le quant (34 seul, 33 en février, 35 abandonné).

## Ajout : statisticien (reçu après la synthèse ; chiffres vérifiés avec scipy)

| Point | Avis |
|---|---|
| Statistique | Différence journalière appariée : la bonne unité (écart-type ≈ 13 points par séance contre 31 pour bornes seule) ; t de Newey-West (2 séances) ; contrôle par permutation des signes ; liste des séances fixée d'avance (calendrier Euronext, demi-séances comprises) |
| Seuil | 3,467 (190 décisions, le même pour les trois), lu sur Student : 3,67 à 60 séances, 3,90 à 30 |
| Preuve que 100 trades ne suffisent pas | La permutation ne peut pas passer le seuil avec moins de 12 séances à écart non nul, toutes positives (2^−12 ≤ 2,63·10⁻⁴) ; environ 48 % des séances ont un écart nul |
| Taille | 80 % de puissance : 355 séances pour +3 points par séance, 132 pour +5, 55 pour +8 |
| Proposition | Horizon fixe de 60 séances à partir du 04/01 (fin vers le 30/03/2027) ; jalon unique à 30 séances (REJETÉ si moyenne ≤ 0 ; réussite anticipée si t ≥ 4,90) ; cumul et t masqués d'ici là ; un PROMETTEUR ne prolonge pas l'échantillon |
| RÉUSSI | t ≥ 3,67 ET permutation p ≤ 2,6·10⁻⁴ ET total net > 0 ; écart nul partout = NON CONCLUANT (rejet) |
| Registre | Tests 33 et 35 : 1 décision mais 2 hypothèses chacun (avec ou sans la condition ajoutée le 01/01) |
| Avis | 33 : corriger et garder (définir « forte » mécaniquement ou la retirer) ; 34 : corriger et garder (effet probablement faible, risque de NON CONCLUANT) ; 35 : corriger, premier à abandonner s'il faut en retirer un |
