# Lire le sens du FCE1 pendant la séance : méthodes des 7 analystes (02/01/2027)

Conception seulement : aucune règle calculée sur plusieurs séances (règle 29), aucun ordre, aucun argent réel (règle 70).
Exemple commun : la séance du 30/12/2026 lue après coup (plus haut 8431,5 à 8h41, plus bas 8397 à 13h20, puis 8420 à 15h35 et
8383 à 20h29).

## Les méthodes

| Analyste | Outil | Hausse / baisse | Range | 30/12 : première baisse déclarée | Retard estimé |
|---|---|---|---|---|---|
| Dow | Zigzag 12 pts en 1 min + range 8h-9h | 2 sommets et 2 creux dans le même sens | Sommets et creux qui se contredisent | 9h12 vers 8416,5 | 15-25 pts (plus de 40 sans repli) |
| Smart money | Dernier pivot du zigzag cassé en clôture | Clôture au-delà du dernier sommet ou creux | Cassure ratée en 15 min, ou 2 cassures opposées en 2 h | 9h31 à 8413 | 15-25 pts |
| Wyckoff | Profil de volume du jour (point de contrôle, zone de valeur) | 2 clôtures 15 min hors de la zone de valeur | Retour dans la zone | 9h45 à 8408,5 | 15-25 pts ; rien avant 9h30 |
| Graphique pur | Rectangle en cours (dernier sommet et creux 15 min) | Clôture 15 min hors du rectangle ± 2 | Retour dans le rectangle, ou rectangle ≤ 12 pts pendant 90 min | 9h45 (fausse), puis 11h45 à 8403,5 | 15-25 pts |
| Elliott | Longueur des jambes du zigzag | Jambe ≥ 1 fois la précédente, repli ≤ 0,618 | Jambes qui se chevauchent | 13h11 vers 8400 (31 des 34,5 pts faits) | 15-30 pts |
| Quant | Mouvement de la dernière heure, netteté, ATR 15 min | Mouvement ≥ 1 ATR et netteté ≥ 0,30 | Sinon | 11h31 à 8406 | 15-25 pts et 30-90 min |
| Statisticien | Mouvement de l'heure en multiples de l'agitation normale (z) | z ≥ 3 et netteté ≥ 0,3 | État par défaut | Jamais : la séance reste dans l'agitation normale | 30-50 pts |

## Vérifications (cache 1 minute)
- Pivots du zigzag du 30/12 (Dow, smart money, Elliott) : concordent (8417,5 ; 8431,5 ; 8414 ; 8428,5 ; 8406 ; 8425 ; 8398,5 ; 8411,5 ; 8397 ; 8420).
- Cassures du smart money : clôtures de 9h31 (8413), 15h27 (8412) et 18h51 (8396), à une minute près de ses heures.
- Clôtures 15 min de Wyckoff et du graphique pur : concordent (8415,5 ; 8408,5 ; 8420,5 ; 8408,5 ; 8403,5 ; 8407,5 ; 8402).
- Plus bas du soir : 8383 à 20h29 (Wyckoff écrit 20h15).
- Dow cite « 129 trades, +242 en structure mêlée » : chiffre introuvable dans les documents, non vérifié.

## Points communs
- Le sens n'est visible qu'avec 15 à 30 points de retard, alors qu'une jambe médiane fait environ 35 points.
- Le range est l'état le plus fréquent ; toute lecture de sens y échoue.
- Usage commun : ne pas entrer contre un sens déclaré récent. Jamais entrer dans le sens (−280,5 en décembre ; −197,5 au test 36).
- La minute sert à l'exécution, le jour au contexte.
- Statisticien : un marché au hasard donne environ 6 « tendances » d'une heure par jour et 7 à 17 retournements du zigzag de
  12 pts par séance ; une structure « sommets et creux descendants » apparaît souvent par hasard (cela touche les tests 34 et 35).
- Juger une de ces méthodes serait un nouveau test (règle 29) : juger la prévision des 30 à 60 minutes suivantes, contre
  « toujours range », le simple signe du mouvement et un tirage au hasard, sur des séances futures.

## Ajout : deux analystes graphiques purs (demande de l'utilisateur « Si ce n est pas convaincant ajoutes des purs analystes graphique »)

| Analyste | Outil | Sens | Alerte précoce | Retard | Fausses alertes |
|---|---|---|---|---|---|
| Price action (bougies) | Bougie d'impulsion 15 min (corps ≥ 6 pts, plus grand que les 8 précédents, peu de mèche) | Sens de la dernière impulsion tant que son ouverture n'est pas repassée | 2 des 3 dernières bougies avec une longue mèche à 3 pts au plus de l'extrême | Alerte 3-8 pts ; sens 15-20 pts | 1 sur 3 le 30/12 |
| Lignes et canaux | Ligne de tendance de la jambe en cours (1 min, tracée depuis le dernier pivot du zigzag) et canal 15 min | Sortie du canal en clôture 15 min | Clôture d'une minute au-delà de la ligne de plus d'1 pt | 3-11 pts (gain de 5 à 9 pts seulement) | 3 sur 7 le 30/12 ; 3 sur 4 le 31/12 |

Vérifié sur le cache : bougies 15 min du 30/12 (9h15 et 9h30 corps −7,5 ; 11h00 corps −11,5, clôture 8406 ; 17h45 corps −7,5,
clôture 8402) ; minutes 8h57 (8421), 9h06 (8422), 10h02 (8416), 10h16 (8417) ; clôture 15 min de 15h15 (8410,5).

Conclusion des deux : le retard baisse un peu, mais les fausses alertes augmentent. Une alerte dit « la jambe s'essouffle »,
pas « le sens s'inverse ». Tous deux donnent raison au statisticien (le hasard produit les mêmes figures). Seule piste propre
au graphiste : ne compter une alerte que près d'un bord fixé à l'avance ; non prouvée, ce serait un nouveau test (règle 29).
