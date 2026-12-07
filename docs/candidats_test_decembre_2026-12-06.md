# Candidats pour le test de décembre (décision le dimanche 6/12/2026)

Préparé le 28/11/2026 à la demande de l'utilisateur (« Oui prépare la liste des candidats pour le 6/12 »).
**Aucun calcul n'a été fait** (règle 29) : ce document décrit des idées, pas des résultats. Le 6/12,
l'utilisateur choisit UN test ; la règle complète est alors écrite et figée AVANT tout calcul, avec son
critère. Seuil de Bonferroni du registre après 85 décisions : t ≥ 3,24 (il montera un peu avec la 86e).

Exclus d'office (déjà testés au registre) : cassure du range d'ouverture (23), repli VWAP (24),
comblement d'écart (17), squeeze Bollinger (18), supertrend (25), TSMOM (26-27), NR7 (40), tournant du
mois (42), momentum de fin de séance (39), divergence SMT (33), enchère ratée (32), CHoCH frais (20),
réaction aux niveaux (05/11) et retournement aux bornes (test 12, rejeté le 26/11).
Exclu aussi : toute stratégie où Claude « décide » à partir d'actualités passées (le modèle connaît
déjà la suite : biais d'anticipation impossible à corriger).

## A. Décisions sur des suivis existants (ce ne sont PAS des tests)

| Sujet | État au 27/11 | Décision à prendre |
|---|---|---|
| L'écart continue | 105 trades, +10,46 R (+7,01 R à 3 points), t 1,90 : **CONFIRMÉE** | continuer sans argent, ou fixer une règle de passage en réel (taille, plafond, produit) |
| Simple balayage | verdict officiel ABANDONNÉE au seuil de 100 trades (16/11) ; le script affiche CANDIDATE (170 trades, +56,6 R) | garder le verdict (recommandé : changer un verdict après coup parce que la suite est bonne serait de l'ajustement) ou écrire une nouvelle règle de passage, jugée seulement sur les trades APRÈS la décision |

## B. Candidats au test de décembre (un seul sera retenu)

### B1. Swing « force de la bougie » (IBS) — recommandé
- **Idée** : effet de retour à la moyenne bien documenté sur les indices : quand un indice clôture près
  du bas de sa journée (IBS = (clôture - plus bas) / (plus haut - plus bas) < 0,2) en tendance
  haussière, il a tendance à remonter les jours suivants.
- **Pourquoi lui** : même produit et même logique que le swing en réel (calls, turbos, au-dessus de
  la SMA200), mais un déclencheur différent du RSI(2) ; longue histoire journalière disponible sur les
  10 indices cash (des décennies), 0 appel TradingView en plus.
- **À figer avec toi** : seuil IBS (0,2 ?), filtre SMA200, sortie (clôture au-dessus du plus haut de
  la veille ? 5 jours au plus ?), stop, interaction avec le swing existant (même indice OCCUPÉ ?).
- **Risque** : signaux en partie communs avec le RSI(2) ; à mesurer seulement comme stratégie séparée.

### B2. Tenue de nuit (clôture → ouverture) sur indices
- **Idée** : une part importante de la hausse des indices se fait la nuit (de la clôture à
  l'ouverture suivante), effet décrit dans la littérature académique.
- **Pour toi** : les turbos cotent de 8h à 22h, donc un achat le soir et une revente le matin sont
  exécutables. Données : ouvertures et clôtures journalières des indices cash (longue histoire).
- **À figer** : heure d'achat et de revente (clôture du cash ou 21h45 sur le future ?), filtre de
  tendance, frais réalistes du turbo (écart achat-vente) : c'est le point critique, l'effet par nuit
  est petit.
- **Risque** : gain moyen par nuit faible face aux frais ; risque d'écart d'ouverture.

### B3. Retournement aux bornes, version fidèle à ta lecture
- **Idée** : ta lecture du 26/11, avec TES bornes (SMA20 journalière, plus haut et plus bas de la
  veille, zones touchées au moins 2 fois), au plus 1 trade par jour et par sens.
- **À figer** : la définition exacte d'une borne, la confirmation, le stop, la cible ; tout doit venir
  de toi, avant calcul (le test 12 a été jugé peu fidèle).
- **Risque** : probabilité a priori faible (deux échecs dans la même famille : 05/11 et test 12).

### B4. Cassure puis retest d'une borne (FCE1!, 15m)
- **Idée** : la séquence du 27/11 (cassure de 8152 en grande bougie verte avec volume, retest tenu,
  continuation +36).
- **À figer** : borne connue la veille, critère de cassure (clôture 15m au-delà + volume ?), retest
  (retour à moins de X points sans clôture de l'autre côté), stop, cible.
- **Risque** : idée née d'une seule journée (biais d'après coup) ; historique 15m du FCE1! limité à
  environ 7 mois.

## Recommandation (avis, pas décision)

1. **B1 (IBS)** : le meilleur rapport chances / coût, compatible avec ce qui est déjà en réel, sur
   des décennies de données.
2. B2 si tu préfères une idée sans indicateur, à condition de connaître les frais réels du turbo.
3. B3 et B4 seulement si tu tiens à la lecture des bornes ; probabilité de succès faible.

Quel que soit le choix : aucun argent réel avant un verdict et une décision écrite ; seul le swing
reste en réel.

## C. Pistes nées des perdants du rejeu du FCE1 (ajout du 29/11, candidats de janvier)

Source : rejeu de la version minute + R1 + R4 sur les 7 séances rejouables du 9 au 27/11 (règle 50,
`docs/rejeu_fce1_trois_semaines_2026-11-29.md`) : 68 trades, 24 perdants (13 sur 23 dans les séances
nouvelles du 17, 18 et 20/11 ; 11 sur 45 dans les séances d'origine). Constat descriptif : aucune piste
n'est calculée ; en mesurer une est un nouveau test (règle 29). Le test de décembre est déjà le test 16 ;
ces pistes seraient à suivre en avant à côté de lui, sans toucher à ses cinq versions.

### Ce qui est solide aujourd'hui

| Règle | Séances d'origine (flatteur) | Séances nouvelles | Verdict |
|---|---|---|---|
| R1 (pas de retournement contre la dernière heure) | +154,25 contre +41,25 sans R1 | +82,5 contre +6,5 sans R1 | seule règle qui se confirme hors des séances d'origine (22 trades : à confirmer en avant, test 16) |
| R4 (pas d'entrée 17h15-17h45) | +28 (tout le 25/11) | −19 (20/11) | pas solide ; suivie dans le test 16 (règle 49) |
| R2 (RSI ou stochastique extrême) | +1 | — | neutre, trop rare |
| R3 (stop > 20 points) | −16 | — | à écarter |
| R5 (clôture < 2 points au-delà du bord) | −107,25 | — | à écarter en version minute |
| R6 (pas de retour sur une zone perdante) | −51,5 (−80 avec R4) | — | à écarter sous cette forme |

### Raisons des perdants et pistes

1. **Fausses cassures avec un stop trop court** (10 perdants, dont 7 qu'aucune règle ne couvre) : sur un
   niveau simple, le stop 2 points derrière la borne fait 5 à 7 points, dans le bruit du FCE1 ; le retest
   de la borne le touche (8214,5 le 18/11 à 8h16, 8h23 et 9h32). Une partie se fait contre la dernière
   heure (20/11 8h42, 23/11 9h03, 25/11 15h48 et 16h31), cas que R1 ne couvre pas.
   Pistes : **(a) R1 étendue aux cassures** (pas de cassure contre le mouvement des 60 dernières minutes) ;
   (b) stop derrière la structure des 15 dernières minutes, taille ajustée. À éviter : entrer au retest
   (test 13 rejeté).
2. **Insister sur une zone qui vient de lâcher** (10 perdants : 8214,5 le 18/11 quatre fois, 8026-8037
   le 25/11, 7910-7929,5 le 20/11). Pistes : **(a) deux tentatives au plus par zone et par jour** (R6, une
   seule, coûtait trop) ; (b) après une cassure ratée, seulement le sens inverse.
3. **Retournements au stop énorme pour une cible plus proche** (6 perdants, de −15 à −27,5) : stop derrière
   l'extrême des 15 minutes, clôture à peine au-delà de la borne. Piste : **(a) taille à risque constant en
   euros** (un stop de 25 points joué 2,5 fois plus petit qu'un stop de 10) ; les exclure (R3) coûte.
4. **Contre la tendance de fond** (veille et moyenne 50 en 15 minutes ; 8 perdants ; 5 perdants sur 6
   dans les séances nouvelles, mais bilan direct −15). Pistes : taille réduite plutôt qu'interdiction, ou
   filtre jugé seulement en avant.
5. **9h30-12h** (8 perdants sur 13 trades, contre 22 % de perdants de 12h à 15h30) : à observer seulement,
   revoir à 30 trades du suivi.
6. **Zones larges de plus de 10 points** (5 perdants sur 9) : traiter chaque bord comme un niveau séparé,
   pas d'entrée au milieu.

### Priorité proposée (avis, pas décision)

1. R1 étendue aux cassures : prolonge la seule logique confirmée et vise les perdants qu'aucune règle ne
   couvre.
2. Deux tentatives au plus par zone et par jour.
3. Taille à risque constant en euros : ne change pas les signaux ; décision de méthode à écrire, pas un test
   statistique.

Prudence : 24 perdants sur 7 séances, trades liés entre eux ; plusieurs écarts peuvent venir du hasard.

**Mise à jour du 29/11 (règle 51, limite levée)** : les pistes 1 et 2 ont été rejouées sur les 7 séances
d'où elles viennent. Résultat (minute + R1 + R4 : 68 trades, +245,75, dont +63,5 sur les séances nouvelles) :
R1 aux cassures 59 / +228,75 (+8 sur les séances nouvelles) ; deux entrées au plus par zone 41 / +41 ; les deux
36 / +107 (−54 sur les séances nouvelles). Les deux pistes sont **rejetées** : elles retirent plus de gagnants
que de perdants, même sur les séances dont elles sont tirées. Le risque constant ne change pas l'ordre des
versions (+24,3 R pour minute + R1 + R4). Il ne reste aucun candidat de cette partie C pour janvier.

**Mise à jour du 29/11 (règle 52)** : R7, critère des cassures « premier passage ou extrême du jour », tirée
de la comparaison des 31 cassures, a été rejouée : R1 + R4 + R7 61 trades +267,25 sur les 7 séances, mais
+53,5 seulement sur les 3 séances nouvelles (R1 +82,5, R1 + R4 +63,5) et +19,6 R contre +24,3 R à risque
constant. **Non retenue.**

**Mise à jour du 29/11 (règle 53)** : trois versions assouplies rejouées. **R7c** (cassure bloquée seulement
si elle est un premier passage, 2 franchissements ou moins avant, ET près de l'extrême du jour) : R1 + R7c
65 trades +279,75 (+29,2 R) sur les 7 séances, +104 (+12,8 R) sur les séances nouvelles contre +82,5
(+9,9 R) pour R1. R7a (extrême seul) et R7b (vrai premier passage) font aussi mieux que R1. Mais le gain des
séances nouvelles ne tient qu'à la matinée du 18/11, et les versions ont été réglées après l'échec de R7 sur
les mêmes séances. **Candidat possible pour janvier (R7c), à suivre en avant, à décider le 6/12** : rien
n'est adopté.

**Mise à jour du 29/11 (règle 54)** : sur décision de l'utilisateur, R1 + R7c est ajoutée dès le 30/11 au
suivi en avant du test 16 (sixième version, comparaison). Elle n'est donc plus un candidat de janvier.

## D. Candidats nés de la séance du 01/12 (comparaison lecture du graphique / rejeu, ajout du 01/12)

Source : `docs/analyse_fce1_2026-12-01.md` (comparaison de 18h40) et `docs/revue_perdants_fce1_2026-12-01.md`.
Une seule séance, lue après coup : ce sont des idées, rien n'est calculé (règle 29). Chacune serait un nouveau
test du rejeu minute + R1 + R4, suivi en avant à côté du test 16, si elle est retenue un dimanche.

- **D1. Borne « aimant » (compter les franchissements)** : après N franchissements d'une même borne dans la
  séance (le 01/12 : 8 199 franchi 8 fois avant 11h), plus d'entrée sur cette borne. Proche de la piste « deux
  tentatives au plus par zone » rejetée par la règle 51 : à présenter comme une variante distincte (compte des
  franchissements du prix, pas des trades) ou à écarter. Le 01/12 : aurait évité les perdants de 10h11, 11h12 et
  13h22 ; aurait aussi bloqué des trades non comptés ici.
- **D2. Cassure sur plusieurs minutes** : accepter une cassure quand la clôture passe de ≤ bord à ≥ bord + 3
  points en au plus K minutes (au lieu d'une seule minute). Le 01/12 : deux montées manquées (15h48-15h55 et
  16h37-16h40, puis +44 points jusqu'à 8 243,5). Risque : plus de fausses cassures.
- **D3. Exception à R1 sur un niveau fixé la veille** : un retournement sur un niveau de `data/niveaux_cles.csv`
  (pas une borne découverte pendant la séance) n'est pas bloqué par R1 quand le mouvement de la dernière heure
  vient d'une annonce. Le 01/12 : call de 16h25 sur le pivot 8 175-8 178 écarté par R1, +24 points en 12 minutes.
  À l'inverse, R1 a eu raison à 15h46 : la condition « annonce » est le seul critère proposé.

Défauts encore ouverts de l'outil de rejeu (revue du 01/12, correctifs d'outillage, ne comptent pas dans la
limite) : D2 (libellé d'une clôture exactement sur un niveau à un seul prix), D3 (exclusions de la règle 35 non
appliquées par le rejeu), D4 (journal : colonnes « lisible avant l'entrée » et « connu après »).

**Mise à jour du 02/12 (règle 65)** : les erreurs du 01/12 lues sur les graphiques (bornes du jour, achat en zone de
stops, entrée au milieu du range) sont en suivi d'information depuis le 02/12, avec la limite levée ; elles ne sont plus
des candidats du 6/12. Le 6/12 reste à décider : le test de décembre, et la question de savoir si les levées de limite
des règles 63 et 65 en tiennent lieu.

**Mise à jour du 02/12 au soir (règle 66)** : limite levée par l'utilisateur pour les sept pistes de l'analyste du 02/12
(versions d'information suivies dès le 03/12). Le test de décembre reste le test 16 (confirmation formelle le 6/12) ;
les levées des règles 63, 65 et 66 s'y ajoutent hors limite (128 décisions au registre) : à noter dans le bilan du 6/12.

## Autres points de l'ordre du jour du 6/12

- **Audit critique du 29/11** (`docs/audit_strategies_2026-11-29.md`) : swing jamais exécuté en réel (0 sur 5)
  et risque concentré (5 R le 20/11, 45 % de la limite globale) ; verdict « confirmée » de l'écart continue à
  inscrire ; affichage du simple balayage à corriger ; arrêt possible de P2 et de l'alternance E1-E3 (trop
  lents) ; automatisation du rejeu du test 16.
- Propositions 1 à 7 de l'audit de la règle des tableaux après coup.
- Connecteur Interactive Brokers : à autoriser dans les réglages des connecteurs de claude.ai (seulement
  utile avec un compte IBKR, en lecture seule).
- Échéance des contrats à terme le 18/12 : passage au contrat suivant pour la semaine du 14 au 18/12.
- Symbole du FTSE MIB futur : la routine du bilan dit bien « FIB1! » (qui fonctionne) ; le 27/11, j'ai
  utilisé à tort EUREX:FIB1! et IDEM:FIB1!, refusés. Rien à changer dans la routine.

**Mise à jour du 04/12 au soir (séance du 04/12 : rejeu minute + R1 + R4, 9 trades, −39,5 net ; 5 perdants)**. Constats
de la séance et du rapport de l'expert (`docs/analyse_expert_graphique_fce1_2026-12-04.md`), **non calculés** (règle 29) :
- **N1. Pas de nouvelle entrée dans le même sens juste après une sortie gagnante** (9h07 → 9h23, 12h49 → 12h53 : deux
  perdants, −23). Idée nouvelle, non suivie.
- **N2. Pas de call contre une suite de sommets descendants des 2-3 dernières heures** (15h01, 16h17, 18h11 : −39).
  Horizon plus long que R1 (60 minutes). Idée nouvelle, non suivie.
- **N3. Cible au moins égale au stop** : déjà suivie (rapport1, règle 67) ; le 04/12 elle ne suffit pas seule (−35 sur 3 trades).
- **N4. Pas d'entrée dans une zone de stops** : déjà suivie (zonestops, règle 65), en tête des versions d'information au cumul.
- **N5. Borne franchie 5 fois ou plus** : 2 perdants, 1 gagnant le 04/12 : trop peu, constat seulement.
Outillage (ne compte pas dans la limite) : équivalent cash mesuré à la même minute (corrigé le 04/12 : −8,5 au lieu de
−10,5) ; sommets précis gardés dans la carte quand une zone large les englobe (8 407,5-8 408,5 noyés dans 8 400-8 420 le
04/12 : changer la carte du rejeu modifie ses entrées, donc décision écrite nécessaire) ; coût du suivi minute par minute
(environ 15 appels TradingView pour 30 minutes).

**Décisions du 06/12 (règle 69)** : test 16 confirmé comme test de décembre ; pistes du 04/12 (N1, N2, Momentum et
moyennes 15 min dans le sens du trade) gardées pour le test de janvier ; carte du rejeu inchangée.

## Ajout du 07/12/2026

Règles candidates de l'expert sur les 14 perdants du 01/12 au 07/12 (en mots, non calculées) : voir
`docs/perdants_regles_candidates_2026-12-07.md`. Nouvelles par rapport à cette liste : cible déjà défendue avec rapport < 1,
retournement à l'extrême loin de la VWAP, borne aimant près de la VWAP, entrée après le balayage ; repère de régime
serré lisible avant la séance.
