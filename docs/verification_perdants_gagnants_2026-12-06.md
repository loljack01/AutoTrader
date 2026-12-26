# Vérification : les perdants de la version présentée sont-ils résolus sans perdre les gagnants ? (dimanche 06/12/2026)

*Expert en analyse graphique. Lecture après coup de trades déjà enregistrés : jamais un signal, jamais un ordre. Aucune
stratégie n'est jouée en argent réel depuis le 06/12/2026 (règle 70).*

## Périmètre

- **Trades jugés** : les 24 trades de la version présentée **minute + R1 + R4** du test 16 (règle 49), suivi en avant du
  01/12 au 04/12 : **12 gagnants, 12 perdants, +65,5 points nets** (frais de 1 point par trade inclus). Source :
  `data/suivi_test16_filtres.csv`, version `minute_r1_r4`. Le détail des perdants vient de `data/journal_perdants_fce1.csv`
  (source « rejeu minute + R1 + R4 (version presentee, regle 49) », 01/12 au 04/12).
- **Résolutions vérifiées** :
  - (a) les **32 autres versions déjà enregistrées** dans le même fichier (versions jugées et versions d'information),
    comparées trade par trade, seulement sur les séances où elles existent ;
  - (b) les **résolutions proposées dans mon audit du 04/12** (C1 à C10, O1, O4) : **non calculées**. La décision du
    06/12 (règle 69) les garde pour le test de janvier. Je rappelle seulement le contrôle à la main du 04/12.
- **Ce que je n'ai pas fait** : aucun script de stratégie, aucun rejeu (`--suivi` non relancé), aucune variante nouvelle,
  aucun outil TradingView. J'ai seulement relu le fichier de suivi avec pandas, pour apparier des trades déjà enregistrés.
  Aucune zone LuxAlgo n'est lue (règle 62).
- **Actualités (règle 68)** : sans objet ici. Ce rapport relit des trades enregistrés et n'analyse aucune séance nouvelle.
  Les actualités de chaque séance sont dans `docs/analyse_fce1_2026-12-0[1-4].md`.

### Méthode d'appariement

- **Même trade** : même date, même heure d'entrée, même sens.
- **Versions 15 minutes** (base, filtrée) : elles décident à la clôture d'une bougie de 15 minutes. Un trade du même sens
  entré 0 à 15 minutes plus tard compte comme le même trade, décalé (exemple : put de 09h24 → put de 09h30).
- **Versions minute** : un trade du même sens entré à 10 minutes près compte comme le même trade décalé. Quatre cas
  seulement : lente P5 (15h02), lente et r1lente G6 (11h41), interieur G12 (18h27), plafond P10 (15h03).
- **« Position prise »** : la version avait déjà un trade ouvert à l'heure d'entrée de la présentée. Le rejeu n'a qu'une
  position à la fois, donc ce trade ouvert empêche l'entrée.

### Dates de départ des versions

| Versions | Enregistrées depuis | Séances comparables | Référence |
|---|---|---|---|
| base, filtree, minute, minute_r1, minute_r1_r7c (jugées) ; r7, r7a, r7b, avec ou sans R4, et r4_r7c (information) | 01/12 | 01 au 04/12 (4) | règles 49, 54, 55, 61 |
| aimant, lente, r1annonce (D1-D3) ; bornes, zonestops, milieu (A-C) | 02/12 | 02 au 04/12 (3) | règles 63, 65 |
| stopzone, cassestops, volsec, interieur, attente, plusieursmois, r1lente | 03/12 | 03 et 04/12 (2) | règle 66 |
| rapport1, origine, plafond, f1minute, pause, r1premier, rebondmeche, remed | 04/12 | 04/12 seul (1) | règle 67 |

Les quatre perdants du 01/12 (P1 à P4) ne peuvent être jugés que par les 12 versions présentes depuis le 01/12.

## Les 24 trades de référence (minute + R1 + R4)

Les numéros suivent l'ordre chronologique : G = gagnant, P = perdant.

| Code | Date | Entrée → sortie | Sens | Prix d'entrée | Stop | Cible | Sortie | Net |
|---|---|---|---|---|---|---|---|---|
| P1 | 01/12 | 08h38 → 08h57 | call | 8203 | 8197 | 8230 | stop | −7 |
| P2 | 01/12 | 09h00 → 09h21 | call | 8210,5 | 8197 | 8230 | stop | −14,5 |
| G1 | 01/12 | 09h24 → 09h31 | put | 8196 | 8201 | 8178 | cible | +17 |
| G2 | 01/12 | 09h41 → 10h09 | call | 8182,5 | 8173 | 8199 | cible | +15,5 |
| P3 | 01/12 | 10h11 → 10h20 | call | 8203,5 | 8197 | 8230 | stop | −7,5 |
| P4 | 01/12 | 13h22 → 13h39 | put | 8196,5 | 8203,5 | 8178 | stop | −8 |
| G3 | 02/12 | 08h33 → 08h59 | call | 8222 | 8213,5 | 8240 | cible | +17 |
| G4 | 02/12 | 09h01 → 14h00 | call | 8259 | 8238 | 8331 | cible | +71 |
| P5 | 02/12 | 15h01 → 15h27 | call | 8345 | 8333,5 | 8400 | stop | −12,5 |
| G5 | 03/12 | 09h07 → 09h21 | call | 8372 | 8350,5 | 8387 | cible | +14 |
| P6 | 03/12 | 10h20 → 10h32 | put | 8383 | 8395,5 | 8371 | stop | −13,5 |
| P7 | 03/12 | 11h16 → 11h19 | put | 8386 | 8391 | 8371 | stop | −6 |
| G6 | 03/12 | 11h38 → 12h00 | put | 8386,5 | 8401 | 8371 | cible | +14,5 |
| G7 | 03/12 | 12h02 → 14h15 | call | 8375,5 | 8357 | 8387 | cible | +10,5 |
| G8 | 03/12 | 15h24 → 15h36 | put | 8386,5 | 8392 | 8371 | cible | +14,5 |
| G9 | 04/12 | 09h03 → 09h05 | put | 8374,5 | 8394,5 | 8370,5 | cible | +3 |
| G10 | 04/12 | 09h07 → 09h09 | put | 8361,5 | 8372,5 | 8356,5 | cible | +4 |
| P8 | 04/12 | 09h23 → 10h07 | put | 8360 | 8372,5 | 8356,5 | stop | −13,5 |
| G11 | 04/12 | 12h02 → 12h49 | call | 8388 | 8374 | 8399 | cible | +10 |
| P9 | 04/12 | 12h53 → 13h32 | call | 8400 | 8391,5 | 8419,5 | stop | −9,5 |
| P10 | 04/12 | 15h01 → 15h47 | call | 8402 | 8385 | 8419,5 | stop | −18 |
| P11 | 04/12 | 16h17 → 16h59 | call | 8387,5 | 8374 | 8399 | stop | −14,5 |
| P12 | 04/12 | 18h11 → 18h15 | call | 8371 | 8365,5 | 8376 | stop | −6,5 |
| G12 | 04/12 | 18h17 → 18h38 | put | 8363 | 8373,5 | 8356,5 | cible | +5,5 |

Correspondance avec mon audit du 04/12 : G1 → G9, G2 → G10, P1 → P8, G3 → G11, P2 → P9, P3 → P10, P4 → P11, P5 → P12,
G4 → G12.

## 1. Les 12 perdants × les versions existantes

**Légende.**

- **E** : évité, la version ne prend pas le trade et sa position est libre.
- **E→G** : évité, mais la position est prise par un autre trade **gagnant** de la version (entre parenthèses).
- **E→P** : évité, mais la position est prise par un autre trade **perdant**. Ce n'est pas une résolution.
- **R** : réparé, le même trade (ou le même trade décalé) devient gagnant.
- **P** : encore perdant, identique. **P−** : encore perdant, perte réduite. **P+** : encore perdant, perte aggravée.
- **—** : version non suivie ce jour-là.

Je compte comme **résolu** : E, E→G et R.

| Version | P1 | P2 | P3 | P4 | P5 | P6 | P7 | P8 | P9 | P10 | P11 | P12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| minute | P | P | P | E→P (call 13h12 −12) | P | P | P | P | P | P | P | P |
| minute_r1 | P | P | P | P | P | P | P | P | P | P | P | P |
| base | E | P | P− (−6 à 10h15) | E | E | E | E→G (call 11h15 +4,5) | P+ (−15 à 09h30) | P− (−7 à 13h00) | P− (−6,5 à 15h15) | E | E |
| filtree | E | P | P− (−6 à 10h15) | E | E | E | E→G (call 11h15 +4,5) | P+ (−15 à 09h30) | E | E | E | E |
| minute_r1_r7c | P | P | P | P | P | P | P | P | P | P | P | P |
| minute_r1_r7a | P | P+ (−20) | P | P | P | P | P | P | P | P | P | P |
| minute_r1_r7b | P | P | P | P | P | P | P | P | P | P | P | P |
| minute_r1_r7 | P | P+ (−20) | P | P | P | P | P | P+ (−19,5) | P | P | P | P |
| minute_r1_r4_r7c | P | P | P | P | P | P | P | P | P | P | P | P |
| minute_r1_r4_r7b | P | P | P | P | P | P | P | P | P | P | P | P |
| minute_r1_r4_r7a | P | P+ (−20) | P | P | P | P | P | P | P | P | P | P |
| minute_r1_r4_r7 | P | P+ (−20) | P | P | P | P | P | P+ (−19,5) | P | P | P | P |
| minute_r1_r4_aimant | — | — | — | — | P | P | P | P | P | P | E | E |
| minute_r1_r4_lente | — | — | — | — | R (+19 à 15h02) | P | P | P | P | P | E→G (put 16h16 +4,5) | P |
| minute_r1_r4_r1annonce | — | — | — | — | P | P | P | P | P | P | P | P |
| minute_r1_r4_bornes | — | — | — | — | P | P | P | P | P | P | P | P |
| minute_r1_r4_zonestops | — | — | — | — | E | P | P | E | E | E | P | P |
| minute_r1_r4_milieu | — | — | — | — | P | P | P | P | P | P | E | P |
| minute_r1_r4_stopzone | — | — | — | — | — | P | P+ (−10,5) | P | P+ (−16) | E→P (call 12h53 −16) | P | P+ (−9,5) |
| minute_r1_r4_cassestops | — | — | — | — | — | P | P | P | P | P | P | P |
| minute_r1_r4_volsec | — | — | — | — | — | P | E | P | E | P | P | P |
| minute_r1_r4_interieur | — | — | — | — | — | P | P | P | P+ (−16) | E→P (call 12h53 −16) | P | E→P (call 17h56 −10,5) |
| minute_r1_r4_attente | — | — | — | — | — | P | P | P | P | E→P (call 14h46 −18,5) | E→G (put 16h16 +4,5) | P |
| minute_r1_r4_plusieursmois | — | — | — | — | — | P | P | P | P | P | R (+5) | P |
| minute_r1_r4_r1lente | — | — | — | — | — | P | P | P | P | P | E→G (put 16h16 +4,5) | P |
| minute_r1_r4_rapport1 | — | — | — | — | — | — | — | E | P | P | E | E |
| minute_r1_r4_origine | — | — | — | — | — | — | — | P+ (−19,5) | P | P− (−11) | E | P |
| minute_r1_r4_plafond | — | — | — | — | — | — | — | E | E→G (call 12h02 +13) | P+ (−18,5 à 15h03) | P | P+ (−14) |
| minute_r1_r4_f1minute | — | — | — | — | — | — | — | P | E | P | P | E |
| minute_r1_r4_pause | — | — | — | — | — | — | — | P | P | P | P | P |
| minute_r1_r4_r1premier | — | — | — | — | — | — | — | P | P | P | P | P |
| minute_r1_r4_rebondmeche | — | — | — | — | — | — | — | P | P | P | E→G (put 16h16 +4,5) | P |
| minute_r1_r4_remed | — | — | — | — | — | — | — | E | E→G (call 12h02 +13) | E | E | E |

**Qui résout quoi** (versions où le perdant est E, E→G ou R) :

| Perdant | Résolu par | Commentaire |
|---|---|---|
| P1 01/12 08h38 call −7 | base, filtrée | seulement les versions 15 minutes, qui ne prennent rien avant 9h00 ce jour-là |
| P2 01/12 09h00 call −14,5 | **aucune** | les versions 15 minutes prennent exactement le même trade ; r7a et r7 l'aggravent (−20) |
| P3 01/12 10h11 call −7,5 | **aucune** | les versions 15 minutes le réduisent seulement (call de 10h15, −6) |
| P4 01/12 13h22 put −8 | base, filtrée | « minute » l'évite, mais par un call perdant de 13h12 (−12) |
| P5 02/12 15h01 call −12,5 | base, filtrée, lente (R, +19), zonestops | |
| P6 03/12 10h20 put −13,5 | base, filtrée | aucune version minute |
| P7 03/12 11h16 put −6 | base, filtrée (E→G), volsec | |
| P8 04/12 09h23 put −13,5 | zonestops, rapport1, plafond, remed | **toutes perdent G10** |
| P9 04/12 12h53 call −9,5 | filtrée, zonestops, volsec, plafond (E→G), f1minute, remed (E→G) | |
| P10 04/12 15h01 call −18 | filtrée, zonestops, remed | stopzone, interieur et attente l'évitent par un perdant plus gros |
| P11 04/12 16h17 call −14,5 | base, filtrée, aimant, lente, milieu, attente, plusieursmois (R), r1lente, rapport1, origine, rebondmeche, remed | le perdant le plus souvent résolu |
| P12 04/12 18h11 call −6,5 | base, filtrée, aimant, rapport1, f1minute, remed | **toutes les versions minute qui l'évitent perdent G12** |

## 2. Les 12 gagnants × les versions existantes

**Légende.**

- **G** : gardé tel quel. **G+** : gardé et amélioré.
- **A** : abîmé, le gain est plus petit (souvent une entrée plus tardive). **A→P** : abîmé au point de devenir perdant.
- **Rp** : la présentée gagnait ici, mais la version avait déjà un trade **du même sens** ouvert, gagnant et plus petit.
  Le gain est remplacé (compté comme abîmé).
- **X** : perdu. Entre parenthèses : le trade qui occupait la position, s'il y en avait un.
- **—** : version non suivie ce jour-là.

| Version | G1 | G2 | G3 | G4 | G5 | G6 | G7 | G8 | G9 | G10 | G11 | G12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| minute | G | G | G | G | G | G | G | Rp (put 14h30 +13,5) | G | G | G | G |
| minute_r1 | G | G | G | G | G | G | G | G | G | G | G | G |
| base | A (+4,5 à 09h30) | A (+9 à 09h45) | A (+13 à 08h45) | A (+52 à 09h15) | A (+6,5 à 09h15) | A (+12 à 11h45) | A→P (−15 à 12h15) | Rp (put 14h30 +13,5) | X | X | A (+5 à 12h15) | G+ (+6 à 18h30) |
| filtree | A (+4,5 à 09h30) | A (+9 à 09h45) | A (+13 à 08h45) | A (+52 à 09h15) | A (+6,5 à 09h15) | A (+12 à 11h45) | A→P (−15 à 12h15) | Rp (put 14h45 +6,5) | X | X | A (+5 à 12h15) | X |
| minute_r1_r7c | G | G | G | X | G | G | G | G | G | X | G | G |
| minute_r1_r7a | X (call 09h00 −20) | G | G | X | G | G | G | G | G | X | G | G |
| minute_r1_r7b | G | G | G | X | G | G | G | G | G | X | G | G |
| minute_r1_r7 | X (call 09h00 −20) | X | G | X | G | G | G | G | G | X | G | G |
| minute_r1_r4_r7c | G | G | G | X | G | G | G | G | G | X | G | G |
| minute_r1_r4_r7b | G | G | G | X | G | G | G | G | G | X | G | G |
| minute_r1_r4_r7a | X (call 09h00 −20) | G | G | X | G | G | G | G | G | X | G | G |
| minute_r1_r4_r7 | X (call 09h00 −20) | X | G | X | G | G | G | G | G | X | G | G |
| minute_r1_r4_aimant | — | — | G | G | G | G | G | X | G | G | X | X |
| minute_r1_r4_lente | — | — | G | G | G | A (+11,5 à 11h41) | G | Rp (put 14h38 +11) | G | G | G | G |
| minute_r1_r4_r1annonce | — | — | G | G | G | G | G | G | G | G | G | G |
| minute_r1_r4_bornes | — | — | G | G | G | G | G | G | G | G | G | G |
| minute_r1_r4_zonestops | — | — | G | G | G | G | G | G | G | X | G | X |
| minute_r1_r4_milieu | — | — | G | G | X | G | G | G | X | G | G | G |
| minute_r1_r4_stopzone | — | — | — | — | G | G | G | G | G | G | G | X (call 18h11 −9,5) |
| minute_r1_r4_cassestops | — | — | — | — | G | G | G | G | G | G | G | G |
| minute_r1_r4_volsec | — | — | — | — | X | G | G | X | X | G | G | G |
| minute_r1_r4_interieur | — | — | — | — | G | G | G | G | G | G | X | A (+5 à 18h27) |
| minute_r1_r4_attente | — | — | — | — | G | G | G | G | G | G | G | G |
| minute_r1_r4_plusieursmois | — | — | — | — | G | G | G | G | G | X | A (+4,5) | X |
| minute_r1_r4_r1lente | — | — | — | — | G | A (+11,5 à 11h41) | G | G | G | G | G | G |
| minute_r1_r4_rapport1 | — | — | — | — | — | — | — | — | X | X | X | X |
| minute_r1_r4_origine | — | — | — | — | — | — | — | — | G | G | G | G |
| minute_r1_r4_plafond | — | — | — | — | — | — | — | — | G | X | G+ (+13) | X (call 18h11 −14) |
| minute_r1_r4_f1minute | — | — | — | — | — | — | — | — | X | G | G | X |
| minute_r1_r4_pause | — | — | — | — | — | — | — | — | G | G | G | X |
| minute_r1_r4_r1premier | — | — | — | — | — | — | — | — | G | G | G | G |
| minute_r1_r4_rebondmeche | — | — | — | — | — | — | — | — | G | G | G | G |
| minute_r1_r4_remed | — | — | — | — | — | — | — | — | X | X | G+ (+13) | X |

**Gagnants les plus fragiles.**

- **G10** (04/12 09h07 put +4) : perdu par 15 versions, dont toutes les R7, zonestops, plafond, rapport1, remed et
  plusieursmois.
- **G12** (04/12 18h17 put +5,5) : perdu par 10 versions et abîmé par interieur.
- **G4** (02/12 09h01 call +71, le meilleur trade du suivi) : perdu par les 8 versions R7. La cassure de 9h01 était un
  premier passage au-dessus du plus haut du jour : c'est exactement ce que R7 bloque.
- **G9** (04/12 09h03 put +3) : perdu par 7 versions.
- **G3 et G7** : seules les versions 15 minutes les touchent. G7 y devient même perdant (call de 12h15, −15).

## 3. Bilan par version (mêmes séances que la version présentée)

« Perdants résolus » : E, E→G ou R sur les perdants des séances suivies. « Trades ajoutés » : trades de la version sans
équivalent dans la présentée, y compris ceux qui occupaient la position.

| Version | Depuis | Séances | Perdants résolus / suivis | Gagnants gardés / suivis | Gagnants abîmés | Gagnants perdus | Trades ajoutés (gagnants, perdants ; net) | Net version | Net présentée mêmes séances | Écart |
|---|---|---|---|---|---|---|---|---|---|---|
| minute | 01/12 | 4 | 0/12 | 11/12 | 1 | 0 | 15 (7 G, 8 P ; +8) | +67 | +65,5 | +1,5 |
| minute_r1 | 01/12 | 4 | 0/12 | 12/12 | 0 | 0 | 1 (0 G, 1 P ; −12,5) | +53 | +65,5 | −12,5 |
| base | 01/12 | 4 | 7/12 | 1/12 | 9 | 2 | 20 (11 G, 9 P ; +11) | +55 | +65,5 | −10,5 |
| filtree | 01/12 | 4 | 9/12 | 0/12 | 9 | 3 | 16 (10 G, 6 P ; +11) | +62,5 | +65,5 | −3 |
| minute_r1_r7c | 01/12 | 4 | 0/12 | 10/12 | 0 | 2 | 1 (0 G, 1 P ; −12,5) | −22 | +65,5 | −87,5 |
| minute_r1_r7a | 01/12 | 4 | 0/12 | 9/12 | 0 | 3 | 1 (0 G, 1 P ; −12,5) | −44,5 | +65,5 | −110 |
| minute_r1_r7b | 01/12 | 4 | 0/12 | 10/12 | 0 | 2 | 1 (0 G, 1 P ; −12,5) | −22 | +65,5 | −87,5 |
| minute_r1_r7 | 01/12 | 4 | 0/12 | 8/12 | 0 | 4 | 1 (0 G, 1 P ; −12,5) | −66 | +65,5 | −131,5 |
| minute_r1_r4_r7c | 01/12 | 4 | 0/12 | 10/12 | 0 | 2 | 0 (0 G, 0 P ; +0) | −9,5 | +65,5 | −75 |
| minute_r1_r4_r7b | 01/12 | 4 | 0/12 | 10/12 | 0 | 2 | 0 (0 G, 0 P ; +0) | −9,5 | +65,5 | −75 |
| minute_r1_r4_r7a | 01/12 | 4 | 0/12 | 9/12 | 0 | 3 | 0 (0 G, 0 P ; +0) | −32 | +65,5 | −97,5 |
| minute_r1_r4_r7 | 01/12 | 4 | 0/12 | 8/12 | 0 | 4 | 0 (0 G, 0 P ; +0) | −53,5 | +65,5 | −119 |
| minute_r1_r4_aimant | 02/12 | 3 | 2/8 | 7/10 | 0 | 3 | 2 (2 G, 0 P ; +13,5) | +74,5 | +70 | +4,5 |
| minute_r1_r4_lente | 02/12 | 3 | 2/8 | 8/10 | 2 | 0 | 12 (7 G, 5 P ; −6) | +92,5 | +70 | +22,5 |
| minute_r1_r4_r1annonce | 02/12 | 3 | 0/8 | 10/10 | 0 | 0 | 1 (1 G, 0 P ; +14) | +84 | +70 | +14 |
| minute_r1_r4_bornes | 02/12 | 3 | 0/8 | 10/10 | 0 | 0 | 1 (0 G, 1 P ; −8,5) | +61,5 | +70 | −8,5 |
| minute_r1_r4_zonestops | 02/12 | 3 | 4/8 | 8/10 | 0 | 2 | 0 (0 G, 0 P ; +0) | +114 | +70 | +44 |
| minute_r1_r4_milieu | 02/12 | 3 | 1/8 | 8/10 | 0 | 2 | 2 (2 G, 0 P ; +13,5) | +81 | +70 | +11 |
| minute_r1_r4_stopzone | 03/12 | 2 | 0/7 | 7/8 | 0 | 1 | 0 (0 G, 0 P ; +0) | −7 | −5,5 | −1,5 |
| minute_r1_r4_cassestops | 03/12 | 2 | 0/7 | 8/8 | 0 | 0 | 0 (0 G, 0 P ; +0) | −5,5 | −5,5 | +0 |
| minute_r1_r4_volsec | 03/12 | 2 | 2/7 | 5/8 | 0 | 3 | 0 (0 G, 0 P ; +0) | −21,5 | −5,5 | −16 |
| minute_r1_r4_interieur | 03/12 | 2 | 0/7 | 6/8 | 1 | 1 | 3 (1 G, 2 P ; −14,5) | −12,5 | −5,5 | −7 |
| minute_r1_r4_attente | 03/12 | 2 | 1/7 | 8/8 | 0 | 0 | 3 (2 G, 1 P ; −7) | +20 | −5,5 | +25,5 |
| minute_r1_r4_plusieursmois | 03/12 | 2 | 1/7 | 5/8 | 1 | 2 | 6 (4 G, 2 P ; −4,5) | −5,5 | −5,5 | +0 |
| minute_r1_r4_r1lente | 03/12 | 2 | 1/7 | 7/8 | 1 | 0 | 6 (4 G, 2 P ; +2,5) | +8,5 | −5,5 | +14 |
| minute_r1_r4_rapport1 | 04/12 | 1 | 3/5 | 0/4 | 0 | 4 | 1 (0 G, 1 P ; −7,5) | −35 | −39,5 | +4,5 |
| minute_r1_r4_origine | 04/12 | 1 | 1/5 | 4/4 | 0 | 0 | 2 (2 G, 0 P ; +13,5) | −10,5 | −39,5 | +29 |
| minute_r1_r4_plafond | 04/12 | 1 | 2/5 | 2/4 | 0 | 2 | 2 (2 G, 0 P ; +9) | −22 | −39,5 | +17,5 |
| minute_r1_r4_f1minute | 04/12 | 1 | 2/5 | 2/4 | 0 | 2 | 0 (0 G, 0 P ; +0) | −32 | −39,5 | +7,5 |
| minute_r1_r4_pause | 04/12 | 1 | 0/5 | 3/4 | 0 | 1 | 0 (0 G, 0 P ; +0) | −45 | −39,5 | −5,5 |
| minute_r1_r4_r1premier | 04/12 | 1 | 0/5 | 4/4 | 0 | 0 | 0 (0 G, 0 P ; +0) | −39,5 | −39,5 | +0 |
| minute_r1_r4_rebondmeche | 04/12 | 1 | 1/5 | 4/4 | 0 | 0 | 3 (3 G, 0 P ; +16) | −9 | −39,5 | +30,5 |
| minute_r1_r4_remed | 04/12 | 1 | 5/5 | 1/4 | 0 | 3 | 0 (0 G, 0 P ; +0) | +13 | −39,5 | +52,5 |

**Lecture.**

- **Versions présentes les 4 jours.**
  - Les versions minute (minute, minute + R1, toutes les R7) **ne résolvent aucun perdant**. Les R7 perdent en plus 2 à
    4 gagnants, dont G4 (+71) : de −75 à −131,5 contre la présentée.
  - Base et filtrée résolvent 7 et 9 perdants, mais ce sont des versions 15 minutes : elles décalent presque tout. Elles
    abîment 9 gagnants sur 12, en perdent 2 à 3 et ajoutent 16 à 20 trades. Au total : −10,5 et −3.
- **Meilleur écart** :
  - **remed**, +52,5, mais sur une seule séance et avec un seul trade (elle ne garde que G11) ;
  - **zonestops**, +44 sur 3 séances, sans aucun trade ajouté.
- **Versions qui ne touchent aucun gagnant** : r1annonce (+14 sur 3 séances), bornes (−8,5, un perdant ajouté),
  cassestops et r1premier (sans effet), attente (+25,5 sur 2 séances), et, sur le 04/12 seul, origine (+29) et
  rebondmeche (+30,5). Lente et r1lente ne perdent aucun gagnant mais en abîment.

## 4. Réponse : une version existante résout-elle TOUS les perdants sans perdre AUCUN gagnant ?

**Non.** Aucune des 32 versions enregistrées n'en approche :

- aucune ne résout plus de **9 perdants sur 12** (filtrée, au prix de 9 gagnants abîmés et 3 perdus) ;
- parmi les versions minute, aucune n'en résout plus de **4 sur 8** (zonestops) ;
- **P2 et P3** (01/12) ne sont résolus par **aucune** version ;
- **P1, P4 et P6** ne le sont que par les versions 15 minutes, qui changent tout le reste.

### Les plus proches, selon le critère

1. **Le plus de perdants résolus pour le moins de dégâts : zonestops** (règle 65 B, information, depuis le 02/12).
   - **Résout** P5, P8, P9 et P10, soit 4 perdants sur 8 et 53,5 points de pertes. Ce sont tous des entrées dans une zone
     de stops (zone où des ordres stop sont probablement accumulés) écrite la veille : 8 343-8 350 le 02/12, 8 360-8 364
     et 8 400-8 402 le 04/12. Les entrées du 03/12 (8 383 et 8 386) étaient sous la zone 8 393,5-8 400.
   - **Garde** 8 gagnants sur 10, sans trade ajouté : +114 contre +70 (+44).
   - **Sacrifie** G10 (+4) et G12 (+5,5). Ces deux ventes entrent aussi dans la zone de stops des acheteurs 8 360-8 364
     (8 361,5 et 8 363).
   - **Ne résout pas** P6, P7, P11 et P12. P1 à P4 ne sont pas jugés : la version n'existait pas le 01/12.
2. **Aucun gagnant perdu, le plus de perdants résolus : lente** (règle 63 D2, depuis le 02/12).
   - **Résout 2 perdants sur 8** :
     - P5 réparé : cassure lente de 15h02, stop sous la zone, +19 ;
     - P11 évité : la position est prise par le put gagnant de 16h16.
   - **Abîme 2 gagnants** d'environ 3 points : G6 (+11,5 à 11h41) et G8, remplacé par le put de 14h38 (+11).
   - **Ajoute 5 perdants**, soit −68,5 : put de 14h05 le 02/12, calls de 10h37 et 11h30 le 03/12, calls de 16h45 et
     18h43 le 04/12. Ses 12 trades ajoutés font −6 au total.
   - Écart : +22,5.
3. **Aucun gagnant touché** : attente, origine, rebondmeche et r1lente ne résolvent **que P11**, le call de 16h17 du
   04/12. Ils le remplacent par des puts gagnants sur le rejet du plafond. Attente évite aussi P10, mais par un call
   perdant de 14h46 (−18,5).
4. **remed** (04/12 seul) résout les 5 perdants du jour, mais ne garde que G11. Elle perd G9, G10 et G12 et ne prend
   qu'un trade dans la journée : c'est presque ne pas trader.

### Pourquoi certains perdants restent non résolus (cause graphique)

- **P2, 01/12 09h00, call 8 210,5, −14,5**
  - Achat au pic de l'ouverture du marché au comptant, après la 5e traversée de la borne 8 199 et juste après le stop
    de P1.
  - Le journal note l'entrée dans la zone de stops des vendeurs 8 211-8 225. L'étoile filante de 9h00 (bougie à longue
    mèche haute, signe de rejet) n'est connue qu'à 9h15.
  - Les versions 15 minutes prennent le même trade à la même minute (9h00 est aussi une clôture de 15 minutes).
  - Les versions dont le critère vise ce cas (zonestops, aimant) n'existaient pas le 01/12 : **non vérifié**. Le
    calculer serait un nouveau test.
- **P3, 01/12 10h11, call −7,5**
  - Cassure d'une borne « aimant » : 8 199, franchie 9 fois avant, où le prix revient sans cesse.
  - Le sommet est plus bas (8 208,5 sous 8 218,5).
  - aimant n'est enregistrée que depuis le 02/12 : **non vérifié**.
- **P1 et P4, 01/12**
  - P1 : fausse cassure à 8h38, dans la plage peu échangée d'avant l'ouverture du cash.
  - P4 : rejet de 8 199 franchie 22 fois.
  - Seules les versions 15 minutes les évitent : elles ne décident pas à ces minutes-là (rien avant 9h00 ce jour-là).
- **P6, 03/12 10h20, put −13,5**
  - Une « cassure vers le bas » d'une résistance où le prix n'était entré que par le bas. C'est un rejet sous un autre
    nom : il passe R1 (pas de retournement contre la dernière heure), qui ne s'applique pas aux cassures.
  - Il va contre des creux montants. Rapport cible/stop 0,96 (la cible est plus proche que le stop).
  - Toutes les versions minute le prennent. Les versions 15 minutes achètent à 10h00 (+11,5) : elles sont dans le bon
    sens.
  - Les versions dont le critère vise ce cas (origine, rapport1) n'existent que depuis le 04/12 : **non vérifié**.
- **P7, 03/12 11h16, put 8 386, −6, contre G6, 11h38, put 8 386,5, +14,5**
  - Même zone, même sens, même prix, 22 minutes d'écart.
  - La différence lisible est l'**emplacement du stop** :
    - P7 : stop 8 391, à 5 points, **dans** la zone, après une remontée en V de 21 points ;
    - G6 : stop 8 401, au-dessus de la zone de stops.
  - Seule volsec (volume sec) évite P7, mais elle perd G5, G8 et G9.
  - stopzone (stop 2 points au-delà de la zone, soit 8 395,5) **aggrave** P7 (−10,5) : le prix monte à 8 399 à 11h30.
- **P8 contre G10, 04/12**
  - Même support 8 364,5-8 370,5 cassé vers le bas, même sens, même zone de stops 8 360-8 364, 16 minutes d'écart.
  - Rapport cible/stop sous 1 dans les deux cas : 0,28 et 0,45.
  - **Toute version existante qui évite P8 perd G10** (zonestops, rapport1, plafond, remed).
  - Ce qui les distingue à la lecture : G10 vend au début de la cassure ; P8 est la 2e vente sur la même zone, 14 minutes
    après le gain de G10, à 3,5 points d'un support déjà touché. Seul C2, vérifié à la main, vise cette différence
    (partie 5).
- **P12 contre G12, 04/12**
  - Même borne 8 364,5-8 370,5, 6 minutes d'écart, sens opposés.
  - Les filtres qui portent sur la borne retirent les deux trades :
    - aimant : borne franchie 6 fois ;
    - f1minute : clôture à au moins 2 points au-delà du bord ;
    - rapport1 : rapport 0,91 pour P12, 0,62 pour G12.
  - Seule la version base (15 minutes) évite P12 et garde G12 (put de 18h30, +6).
  - Ce qui les distingue : P12 achète par en dessous un support perdu au fixing (structure de creux et sommets plus
    bas) ; G12 vend dans le sens de cette structure. C'est ce que vise C4, vérifié à la main seulement.
- **P11, 04/12 16h17**
  - Résolu par 12 versions. Le call entre dans un range (8 379-8 396) à la sortie de la fenêtre de l'annonce de 16h00 ;
    le rejet du plafond était le bon sens.
  - Parmi les versions minute qui le résolvent, aimant, milieu, rapport1 et remed perdent un ou plusieurs gagnants ailleurs ; lente et r1lente en abîment.

**En résumé.** Les perdants non résolus ressemblent graphiquement à des gagnants du suivi :

- même borne ou même zone de stops (P8 et G10, P12 et G12) ;
- même zone et même prix (P7 et G6).

Les versions existantes filtrent sur des critères que ces paires partagent (zone de stops, rapport cible/stop, nombre de
franchissements, volume). Ce qui les sépare (structure de creux plus bas, réentrée juste après un gain, emplacement du
stop) n'est mesuré par aucune version enregistrée.

## 5. Les résolutions de mon audit du 04/12 : rappel, non vérifiées ailleurs

Ces résolutions n'ont été **vérifiées qu'à la main, sur les 9 trades du 04/12**. Elles ne sont **pas calculées sur le
01/12, le 02/12 ni le 03/12**. Le faire serait un nouveau test (règle 29), et la décision du 06/12 (règle 69) les garde
pour le test de janvier. Codes du 04/12 traduits dans la numérotation de ce rapport :

| Code | Idée | Perdants du 04/12 évités à la main | Gagnants du 04/12 touchés à la main |
|---|---|---|---|
| C1 (N1 tel qu'écrit) | pas de nouvelle entrée dans le même sens juste après un gain | P8, P9 | **G10 perdu** |
| C2 (N1 restreint) | pas d'entrée même sens, même zone, moins de 60 minutes après un gain sur cette zone | P8 | aucun |
| C3 (N2 symétrique) | pas de call après un creux confirmé cassé, pas de put après un sommet confirmé dépassé | P10, P11, P12 | **G9 perdu** |
| C4 (N2 calls seuls) | pas de call après un creux confirmé cassé | P10, P11, P12 | aucun (forme dissymétrique choisie après coup) |
| C5 | Momentum et moyennes 10-50 + MACD 15 minutes dans le sens du trade | les 5 (P8 à P12) | aucun, mais **surajustement** (règle taillée sur les données qu'elle juge) : sur les 24 trades du suivi, constat déjà publié, le Momentum était avec 7 perdants sur 12 et les moyennes avec 8 sur 12 |
| C6 | pas d'entrée sur une borne franchie 5 fois ou plus | P11, P12 | **G12 perdu** |
| C7 | arrêt de la journée après 3 pertes (ou 2) | P11, P12 (et P10 avec 2) | **G12 perdu** |
| C8 | pas d'entrée après une fenêtre d'annonce aux signaux contradictoires | P11 | aucun (un seul cas) |
| C9 | pas de 2e entrée même sens sur une zone stoppée dans les 3 heures | P10 | aucun (proche de R6, écartée le 29/11) |
| C10 | pas d'entrée après 17h35 | P12 | **G12 perdu** |
| O1 | carte : garder les sommets précis 8 407,5-8 408,5 dans la zone large | P10 devient gagnant (+4,5) | aucun, mais les nouvelles entrées ne sont pas vérifiables à la main |
| O4 | carte : fusionner la zone du jour et la zone de plusieurs mois voisine | P9, P10, P11 (position occupée) | **G11 abîmé** (+10 → −15) |

**Ce que cela dit, et ne dit pas.**

- Sur le seul 04/12, à la main, C5 séparait parfaitement les 5 perdants des 4 gagnants. C2, C4, C8, C9 et O1 en
  couvraient une partie sans gagnant touché.
- **Aucune n'est vérifiée sur les 15 autres trades** : P1 à P7 et G1 à G8.
- Les paires difficiles de la partie 4 (P7 et G6 le 03/12) et les perdants du 01/12 (P2, P3) restent sans réponse
  connue. Je ne combine pas ces résolutions : une combinaison serait elle aussi une variante nouvelle.

## 6. Limites

- **Échantillon minuscule** : 4 séances, 24 trades. Certaines versions ne sont jugées que sur 1 séance (règle 67 : 04/12)
  ou 2 (règle 66 : 03/12 et 04/12). Un écart de +30 sur une séance ne dit presque rien.
- **Dates d'enregistrement différentes** : les totaux ne sont comparables qu'avec la colonne « présentée, mêmes
  séances ». Les versions des règles 63 et 65 ne voient pas le 01/12, où sont P1 à P4. Celles de la règle 67 ne voient
  que la plus mauvaise séance (−39,5), ce qui les avantage mécaniquement.
- **Surajustement** : les versions des règles 65, 66 et 67 sont nées des pertes du 01/12, du 02/12 et du 03/12. Leur
  période en avant commence le lendemain, mais elles ont été pensées pour ce type de séance. Mes résolutions du 04/12
  sont, elles, entièrement « dans l'échantillon ».
- **Appariement** : les correspondances décalées des versions 15 minutes et les cas « position prise » sont une lecture.
  Les chiffres viennent tels quels du fichier de suivi, sans recalcul.
- **Règle 55** : les versions d'information sont enregistrées **sans verdict**. Seules base, filtrée, minute, minute +
  R1, minute + R1 + R4 et minute + R1 + R7c sont jugées (contrôle à 30 trades, verdict à 100). Faire passer une version
  d'information en version jugée, ou en version présentée, demande une **décision écrite un dimanche** dans
  `docs/regles_execution.md`, puis sa propre période en avant.
- **Règle 29** : le test de décembre est le **test 16, confirmé le 06/12 (règle 69)**. Calculer une résolution de la
  partie 5 sur d'autres séances, ou une combinaison de versions, serait un nouveau test. Il est gardé pour janvier.
- **Aucune promotion** : ce rapport ne recommande d'adopter aucune version. La présentée reste minute + R1 + R4 jusqu'au
  verdict (règles 49 et 69).
- Lecture après coup : jamais un signal, jamais un ordre ; aucune stratégie en argent réel depuis le 06/12 (règle 70).

*Fin du rapport. Fichier unique écrit : `docs/verification_perdants_gagnants_2026-12-06.md`. Aucun autre fichier modifié,
aucun commit.*
