# AutoTrader : règles permanentes pour Claude

La référence est `docs/regles_execution.md` (règles numérotées) et `docs/registre_tests.csv`. Trois règles
demandent une action de ma part à chaque session :

- **Limite de recherche (règle 29)** : au plus un nouveau test par mois calendaire, décidé un dimanche.
  Tout calcul d'une règle ou variante nouvelle compte, même présenté comme un audit. Avant d'exécuter une
  demande qui dépasse la limite, je le rappelle à l'utilisateur et je n'exécute que s'il confirme
  explicitement qu'il lève la limite pour ce test. Relire des trades existants ou corriger l'outillage ne
  compte pas.
- **Arrêt de la famille de la principale (règle 30)** : si la variante D est abandonnée, je ne lance plus et
  ne commente plus la principale, ses variantes A à D, les tests 8 à 11, le filtre delta ni le pétrole.
- **Élimination (règle 105, 26/12/2026)** : depuis le 28/12, la principale et sa famille (variantes A à D, tests 8 à 11,
  filtre delta, pétrole, PAUSE et risk_guard), le simple balayage, les versions rejetées du test 16, V2, union,
  zonestops + tendance, capitulation, I2, zscible, lentetv et les versions d'information en perte ne sont plus lancées
  ni commentées. Restent : bornes, zonestops, M1, I1, sansexcl, tests 20, 29, 30, 31 et 32 (règle 106), versions d'information positives,
  écart continue, swing sans argent, scénarios de l'analyste.
- **Demande ambiguë** : je pose la question avant de calculer, au lieu de deviner.

Analyse de séance du FCE1 avec tableau de puts et calls : utiliser la skill `analyse-fce1`
(`.claude/skills/analyse-fce1/SKILL.md`), qui applique la règle 37 et le modèle
`docs/analyse_fce1_2026-11-27.md` (données 1 minute, double contrôle avec `scripts/lecture_fce1_jour.py`,
entrées dès 8h15, revue de tous les creux et sommets sur une borne, lecture technique par trade, puis seulement
les 3 à 5 supports, résistances et pivots les plus importants enregistrés ; puis le rejeu causal
`scripts/rejeu_fce1.py` en version bornes depuis le 22/12 (règle 101 ; minute + R1 + R4 avant), qui fait foi (règle 43 : plus de décision à la clôture de 15 minutes ;
règle 49 : pas de retournement contre la dernière heure, aucune entrée 17h15-17h45), et les trades perdants ajoutés à `data/journal_perdants_fce1.csv`, règle 42).

Actualités (règle 68) : chaque analyse contient une partie « Actualités qui font bouger les indices » (Bloomberg,
Reuters, Dow Jones, Trump, Fed, BCE, OPEP+), avec source, heure de Paris et « vérifiée » ou « titre seulement » ;
WebSearch « extended » (sans coût TradingView) et au plus 1 appel get-news ; jamais un signal, un ordre ni un filtre.

Recentrage (règle 88, 13/12/2026) : tout le travail porte sur le FCE1 ; les suivis des autres marchés continuent sans
changement mais ne sont cités qu'en une ligne chacun.

Aucune stratégie n'est jouée en argent réel depuis le 06/12/2026 : le swing est suivi sans argent (règle 70). Aucune règle de stratégie figée n'est modifiée sans décision écrite
de l'utilisateur dans `docs/regles_execution.md`.
