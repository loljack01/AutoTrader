# Test 20 (figé le 13/12/2026) : recherche libre sur le passé, jugement uniquement en avant

Décision de l'utilisateur, dimanche 13/12/2026 : « Apprends de toutes ces données et réajuste jusqu'à être positif », puis,
après l'explication du risque, « Je lève la limite, lance la recherche maintenant » (règle 29 : **20e levée de décembre**).
Ce commit fige la fiche avant tout calcul.

## Principe

1. **Recherche libre sur le passé** (15 minutes du FCE1, mai-décembre 2026) : beaucoup de configurations sont essayées.
   Le résultat obtenu sur le passé **ne prouve rien** : il sert seulement à choisir des candidates.
2. **3 candidates figées** selon une règle de choix fixée ici, avant la recherche.
3. **Jugement uniquement en avant**, sur les séances à partir du lundi 14/12/2026, que personne n'a vues. Aucun argent.

## Espace de recherche (fermé : 3 888 configurations)

Outil : fonctions du test 19 (`scripts/test_19_recherche.py` : variables, régression logistique, validation glissante
mensuelle août-décembre, trades), réutilisées sans changement, avec ces réglages :

| Réglage | Valeurs |
|---|---|
| Pénalité de la régression C | 0,1 ; 1 ; 10 |
| Horizon H (bougies de 15 min) | 2 ; 4 ; 8 ; 16 |
| Seuil S | 0,55 ; 0,60 ; 0,65 |
| Variables | toutes sauf voisins ; toutes ; heure et calendrier seuls ; mouvement et position seuls ; volatilité, volume et indicateurs seuls ; voisins seuls (+ heure) |
| Stop (multiple de l'amplitude moyenne de 14 bougies) | 1 ; 1,5 ; 2,5 |
| Sens | les deux ; calls seulement ; puts seulement |
| Avant 9h00 | permis ; exclu |

Frais : 1 point, 2 points avant 9h00. Une position à la fois ; pas d'entrée 15h30-15h45 ni 17h15-17h45 ; sortie au plus
tard à 22h00. Jours d'échéance et séances incomplètes exclus (comme au test 19).

## Règle de choix des 3 candidates (fixée avant la recherche)

Parmi les configurations qui ont **au moins 100 trades** sur la validation glissante août-décembre : classement par
**total net**, frais compris ; on retient la 1re, puis les suivantes **qui diffèrent de celles déjà retenues par
l'horizon ou par les variables** (pour ne pas garder trois fois la même), jusqu'à 3. Si aucune configuration n'a 100
trades et un total positif, on retient quand même les 3 meilleures, en le disant.

Chaque candidate est ensuite **réapprise une dernière fois** sur toutes les données jusqu'au 11/12, puis **figée**
(poids, moyennes et écarts-types enregistrés dans un fichier).

## Jugement en avant (fixé avant la recherche)

- À partir de la séance du 14/12/2026, chaque candidate figée est appliquée aux nouvelles bougies 15 minutes (tirées du
  cache 1 minute accumulé chaque soir, sans appel TradingView de plus), sans argent, ses trades enregistrés dans
  `data/suivi_test20.csv`.
- Verdict par candidate à **100 trades** ou au **31/03/2027** : total net > 0 et t par trade ≥ **3,44** (seuil de Bonferroni
  du registre, ces 3 candidates comprises) : **retenue** ; total > 0 et 2 ≤ t < 3,44 : **prometteuse**, décision de
  l'utilisateur un dimanche ; sinon **rejetée**.
- Les 3 888 configurations essayées ne sont pas ajoutées au seuil : le jugement se fait sur des séances nouvelles,
  indépendantes de la recherche ; seules les 3 candidates jugées comptent. Le résultat de la recherche n'est jamais
  présenté comme une preuve.
- Aucune candidate n'est modifiée pendant le jugement ; aucun réapprentissage (modèle figé).

## Garde-fous

- Aucun argent réel (règle 70) ; aucune règle figée modifiée sans décision écrite.
- Le résultat de la recherche sur le passé sera **flatteur par construction** (meilleur de 3 888) : il ne sera cité
  qu'avec cette mention.
