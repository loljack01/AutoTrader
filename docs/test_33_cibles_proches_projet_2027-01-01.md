# Test 33 (PROJET) : viser la zone suivante quand la première cible est à 3 points ou moins

Statut : **projet, non figé, rien calculé**. Écrit le vendredi 01/01/2027 à la demande de l'utilisateur (« Il faut corriger
les défauts du 30 », choix : « Cibles de 3 points ou moins », à lancer le « Dimanche 03/01 »). Règle 29 : c'est le test
de janvier ; il ne sera figé, inscrit au registre et calculé qu'après validation écrite de l'utilisateur le dimanche
03/01/2027. Aucune règle figée n'est modifiée par ce projet.

## Défaut constaté (lecture du 30/12, experts en analyse graphique)

La version présentée (bornes) ignore toute entrée dont la première zone visée est à 3 points ou moins
(`MIN_TGT = 3.0` dans `scripts/rejeu_fce1.py`). Le 30/12, avec cinq zones entre 8380 et 8431,5, cela a écarté les puts
de 09:01 et 09:11 (cible 8418,5 à 2 et 1,5 points) juste avant la baisse de 8428,5 à 8406, et plus tard ceux de 12:03
et 12:25 (cible à 1,5 point). Constat sur une séance : pas une preuve.

## Règle proposée (une seule différence avec bornes)

- Tout est identique à bornes (règles 43, 49, 65, 101) : mêmes signaux, même R1, même R4, mêmes exclusions de la
  règle 35, même stop, 1 point de frais.
- Seul changement : quand la première cible (`target()`) est à 3 points ou moins de l'entrée, la cible devient le bord
  de zone suivant dans le sens du trade (le candidat suivant de `target()` parmi les mêmes zones), s'il est à plus de
  3 points. S'il n'y en a pas, l'entrée reste ignorée comme aujourd'hui.
- Condition ajoutée le 01/01/2027 (consensus de 4 analystes sur 5, choix de l'utilisateur « Consensus ») : la cible
  n'est allongée que si la zone sautée n'est pas notée « forte » dans `data/niveaux_cles.csv` (colonne importance,
  écrite la veille) ; sinon l'entrée reste ignorée.
- La sortie se fait à cette cible, au stop, ou à la fin de séance (22h00 ; 14h00 les demi-séances).

## Mesure et verdict (à confirmer dimanche)

- Référence : bornes sur les mêmes séances ; statistique : t de la différence journalière (jours sans trade = 0).
- Phase 1 : une exécution sur les séances déjà rejouées (01/12-31/12/2026, annonces de forte importance appliquées),
  donnée à titre d'étape, sans verdict.
- Phase 2 : suivi en avant dès le lundi 04/01/2027 jusqu'à 100 trades.
- Verdict à 100 trades : RÉUSSI si le total dépasse bornes et t ≥ seuil du registre au moment de l'inscription
  (3,463 aujourd'hui, 187 décisions) ; PROMETTEUR si 2 ≤ t < seuil ; sinon REJETÉ. Un rejet ne change aucune autre
  version sans décision écrite.

## Limite connue

Les entrées ainsi reprises ont souvent un stop plus grand que la cible d'origine ; la nouvelle cible allonge le trade
et peut aussi le faire perdre (retour au stop avant la 2e zone). Aucune estimation n'est donnée avant la validation.
