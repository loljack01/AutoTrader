# Test 27 figé : version présentée sans les exclusions horaires

Décision de l'utilisateur, mercredi 16/12/2026 vers 8h50 : « Enlève l'interdiction des règles », choix « Signaler en
direct » et « Exclusions horaires », puis « Nouvelle version suivie » (levée explicite de la limite de la règle 29 pour ce
test, 27e levée de décembre). Fiche écrite et commitée AVANT tout calcul de la règle.

## Règle (fixée ici, jamais modifiée)

Version **sansexcl** = la version présentée (minute + R1) SANS aucune exclusion horaire :
- pas d'exclusion de 15 minutes avant et après les annonces de forte importance (règle 35) ;
- pas d'exclusion 15h30-15h45 (ouverture américaine) ni 17h30-17h35 (règle 35) ;
- pas de R4 (entrées permises de 17h15 à 17h45, fixing).
Tout le reste est identique à la présentée : niveaux de la veille, décision à la clôture de la minute sur la bougie
glissante de 15 minutes, R1, stops, cibles, 1 point de frais, entrées de 8h15 à 21h30, une position à la fois.

## Comparaison et verdict

- sansexcl contre la présentée (minute + R1 + R4 avec règle 35), mêmes séances, suivi **en avant seulement** à partir du
  **17/12/2026**. Aucun calcul sur le passé.
- Verdict à **100 trades** de sansexcl, avec total net positif et meilleur que la présentée sur les mêmes séances, selon le
  t de la différence journalière (sansexcl − présentée) : **t ≥ 3,46 (Bonferroni, 182 tests) : RÉUSSI** ; **2 ≤ t < 3,46 :
  PROMETTEUR** ; sinon REJETÉ (deux paliers, comme les tests 21 à 26).
- La présentée n'est pas modifiée ; le test 16 continue. Aucun argent réel (règle 70).
