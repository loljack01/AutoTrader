# Audit des trades perdants, version présentée (minute + R1 + R4), 01 au 08/12/2026

*Relecture de trades existants (choix de l'utilisateur le 08/12 au soir : « Constat + solution en mots ») : aucun résultat
de filtre n'est calculé (règle 29). Traits mesurés à l'entrée seulement (bougies 15m closes, VWAP depuis 8h, minutes
passées). Données : `data/audit_trades_presentee_0108.csv` (45 trades). Aucune stratégie en argent réel (règle 70).*

## 1. L'edge actuel

| | Gagnants | Perdants |
|---|---|---|
| Nombre | 23 | 22 |
| Moyenne nette | +11,8 (+9,1 sans le +71 du 02/12) | −10,8 |
| Total net | +270,5 | −238 |

Total +32,5 net sur 45 trades, dont +71 sur un seul trade (02/12 9h01). Sans lui : −38,5 sur 44 trades. **La règle n'a
pas d'avantage démontré** : une moitié de gagnants, gain moyen égal à la perte moyenne.

## 2. Traits comparés (nombre de gagnants / perdants)

| Trait à l'entrée | G | P | Lecture |
|---|---|---|---|
| **Cible sur un niveau « plusieurs mois »** (aucune zone du jour devant) | **0** | **8** | trait le plus net ; tous des calls |
| **Entrée à 1 point ou moins de l'extrême du jour** | **0** | **5** | achat au plus haut ; 3 en commun avec la ligne du dessus |
| Contre la VWAP (call dessous, put dessus) | 4 | 7 | penche, sans trancher |
| RSI 15m déjà dans le sens (call ≥ 60, put ≤ 40) | 5 | 8 | entrée tardive |
| Entrée dans la zone de stops de la veille | 6 | 9 | penche |
| Premier contact de la zone (0 passage) | 5 | 8 | penche |
| Prix venu de l'intérieur de la zone | 12 | 7 | plutôt favorable |
| Setup : rejet / rebond / cassure | 9/7/7 | 6/8/8 | pas de setup nettement meilleur |
| Call / put | 12/11 | 14/8 | les calls perdent plus souvent |
| EMA20/SMA50 15m dans le sens | 12 | 14 | **ne discrimine pas** |
| Bougie 15m précédente dans le sens | 11 | 14 | **ne discrimine pas** |
| Volume 15m (< 0,8 / 0,8-2 / > 2) | 7/11/5 | 8/10/4 | **ne discrimine pas** |
| Tendance 60 min / 180 min dans le sens | 13 / 15 | 15 / 14 | **ne discrimine pas** (R1 a déjà trié) |
| Rapport cible/stop < 1 | 14 | 10 | contre-intuitif : les petites cibles gagnent plus souvent |
| Heure (8h15-9h30 / 9h30-12h / 12h-15h30 / après) | 8/5/5/5 | 5/5/7/5 | pas de créneau à éviter |
| creux15 (règle 74) aurait bloqué | 2 | 3 | faible sur six séances |

## 3. Comportement des perdants

- **14 perdants sur 22 ne sont jamais allés à plus de 2,5 points dans le bon sens** (médiane 1,5) : ils ont tort dès
  l'entrée. Le problème est le choix de l'entrée, pas la gestion de la sortie.
- Les gagnants reculent en moyenne de 3,4 points avant de gagner ; leur stop moyen est de 12,5 points.
- Les deux traits nets (cible lointaine « plusieurs mois », entrée à l'extrême) couvrent 10 perdants sur 22 et aucun
  gagnant. Les 12 autres sont surtout des entrées contre le sens de la journée (calls du 08/12 sous la VWAP, puts des 03 et
  07/12 contre des sommets montants), le thème des familles F1 à F4 de l'expert.

## 4. Solution proposée (en mots, à tester en avant, rien n'est chiffré)

Une version unique, à figer un dimanche avant toute donnée, plutôt qu'une version de plus par idée :

1. **Cible obligatoire sur une zone du jour** : si la première zone devant le prix n'est qu'un niveau « plusieurs mois »,
   pas de trade (achat ou vente au-dessus/au-dessous de toute la carte de la veille).
2. **Jamais d'achat à 1 point ou moins du plus haut du jour, jamais de vente à 1 point ou moins du plus bas.**
3. **Sens de la journée** : pas de call sous la VWAP, pas de put au-dessus (ou creux15, déjà suivi ; un seul des deux).
4. Le reste de la règle (zones, D1, R1, R4, stop, première zone comme cible, 1 point de frais) ne change pas.

Pourquoi c'est la piste « pérenne » : les points 1 et 2 sont structurels (il n'y a pas de place pour gagner quand la cible
est un niveau lointain ou quand on achète le sommet) et ne dépendent pas d'un réglage fin ; le point 3 reprend ce qui revient
dans tous les audits depuis le 07/12.

Ce qui n'est pas pérenne : ajouter une version d'information par séance perdante. Une trentaine de versions sont déjà
suivies ; avec 45 trades, la meilleure d'entre elles battra la version présentée par hasard.

## 5. Limites

Six séances, 45 trades, traits choisis après avoir vu les résultats (une vingtaine de traits comparés : un 8/0 peut être du
hasard). La règle 2 recoupe en partie la version d'information « extreme » (règle 73, qui exige en plus 15 points d'écart
à la VWAP) ; aucune version suivie ne teste la règle 1 (« plusieursmois », règle 66, ajoute des niveaux d'entrée, elle ne
retire pas de cibles).
Décembre a déjà eu trois levées de la règle 29 ; la solution ne peut être testée qu'en janvier, décidée un dimanche, sauf
levée explicite de l'utilisateur.
