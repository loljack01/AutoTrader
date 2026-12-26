# Analyse FCE1 du jeudi 24/12/2026 (séance raccourcie, fixing du cash à 14h05)

## Point de 9h23 et avis de l'analyste (vérifié)

- Règlement du 23/12 : 8366,5. Ouverture 8384 ; plus haut 8404,5 (8h08) ; plateau 8397,5-8404,5 sans volume jusqu'à 8h58 ;
  vente à 8h59 (210 lots) puis 9h00 (453 lots, bougie 15m à 7,9x, mèche haute 11 pts) ; plus bas 8377 (9h21), dans la zone
  de la veille 8375-8381 ; VWAP 8387,7.
- Rejeu : bornes 0 trade (4 CALL de rebond sur 8375-8381 bloqués par R1) ; ecartouv (test 29) : CALL 8402 à 8h15, stop
  8373, cible 8408 (6 pts pour 29 de risque), ouvert à −24,5 ; structure 0.
- Analyste : contrôle vendeur depuis 9h00 ; scénarios enregistrés B (sous 8374,5 ; 8371,5 / 8358 / 8351 ; invalidé
  au-dessus de 8384 ; 14h05 ; moyen) et H (au-dessus de 8388 ; 8398,5 / 8404,5 ; invalidé sous 8377 ; faible).
  Scénario « balayage sous 8374 puis reprise au-dessus de 8375 » non enregistré (type non pris en charge par l'évaluation).

## Observation de l'utilisateur (captures 4H, 1H, 15m vers 9h38)

- « 8400 est une grosse résistance ». Vérifié avec les niveaux déjà enregistrés : 8400 se trouve entre deux résistances
  de plusieurs mois du contrat de janvier (21/12) : le triple sommet 8384-8399 et la zone principale 8408-8413,5.
  Le 24/12 : passage au-dessus à 8h08 (8404,5), plateau sans volume jusqu'à 8h58, puis vente (8h59-9h00).
- À reprendre pour choisir les niveaux du 28/12 ce soir (pas de niveau ajouté pendant la séance pour une entrée).

## Rectification du journal après clôture (26/12/2026)

La note de 9h23 ci-dessus reste un constat intraday, inchangé. Le rejeu final du moteur de la PR #4
(commit distant `112d6becc80c7de2bd1341356a40c6edaffc247e`) a été exécuté hors réseau, avec
`--suivi` redirigé vers un fichier temporaire, pour comparer les 15 lignes du 24/12 dans
`data/suivi_test16_filtres.csv`. Le FCE (contrat janvier 2027, Europe/Paris) clôturait à 14h00, et non à
22h00 ; la dernière bougie minute commence à 13h59 et clôture à 8401. Sources : [calendrier Euronext](https://live.euronext.com/en/resources/trading-hours-holidays)
et [horaires dérivés Euronext](https://live.euronext.com/sites/default/files/documentation/product/euronext-derivatives-trading-hours-20261019.pdf).
Le contrôle du flux TradingView EURONEXT:FCE1! du 26/12 avait confirmé 357 bougies minute historiques et
24 bougies 15 min sans divergence avec le cache ; 3 minutes manquantes (8h24, 8h38, 8h39), non imputées.
F4 n'avait pas été appliqué faute d'horaires d'annonces ; mêmes conditions conservées pour ce rejeu.

| Version | Entrée | Ancienne sortie / raison | Nouvelle sortie / raison | Prix de sortie | Brut | Net |
|---|---|---|---|---:|---:|---:|
| ecartouv | 8h15 | 13h59 / ouvert | 14h00 / fin 14h | 8401 | -1 | -2 |
| plusieursmois | 13h13 | 22h00 / fin 22h | 14h00 / fin 14h | 8401 | +0,5 | -0,5 |

Les 13 autres lignes de la séance et toutes les lignes des autres dates sont inchangées. Aucun prix d'entrée,
stop, cible, prix de sortie, coût ni résultat n'a été modifié. Les 15 lignes rejouées concordent avec le journal
corrigé ; toutes sont closes, les résultats bruts sont cohérents avec le sens et les prix, et net = brut - 1 point.
Bornes, version présentée, n'a pris aucun trade : aucune entrée à ajouter au journal des perdants.

### Cumuls des trades clos au 24/12

| Version | Trades clos avant → après | Net avant → après (points) |
|---|---:|---:|
| Bornes | 119 → 119 | +35 → +35 |
| V2 (en points, verdict en R) | 16 → 16 | -134,25 → -134,25 |
| Zonestops | 77 → 77 | +111,5 → +111,5 |
| Lente | 139 → 139 | -88,5 → -88,5 |
| Ecartouv (depuis le 23/12) | 2 → 3 | +8,5 → +6,5 |
| Structure (depuis le 23/12) | 2 → 2 | +8,5 → +8,5 |
| Plusieursmois | 159 → 159 | +89,5 → +89,5 |

Le cumul incluant la valorisation historique ouverte était déjà +6,5 points pour ecartouv : il ne change pas.
`scripts/verdicts_fce1.py` confirme 3/100 trades clos, t par trade 0,29, t de l'écart journalier contre bornes
-1,00 (au lieu de non calculable), sans nouveau verdict (seuils 2 et 3,46 ; taille requise 100).
Le verdict V2 reste exprimé en R (-8,0 R arrondi, 16/30). Aucun changement de règle, aucun nouveau test de
stratégie, aucun ordre réel. Les cumuls sont des résultats de simulation sur observations historiques, non des
profits réalisés ; les versions ne sont pas indépendantes.
