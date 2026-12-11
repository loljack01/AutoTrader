# Analyse FCE1 du 11/12/2026

Lecture après coup, sans argent : ni signal, ni ordre (règles 29 et 70).

## 08h13 : ouverture (/analyse-fce1)

Données : 1 appel get-ohlcv 1m (2000 barres jusqu'à 08:13), 1 appel get-news. Double contrôle : CONCORDE
(plus haut 8190 à 08:00, plus bas 8166.5 à 08:08, VWAP 8177.4).

### Actualités (règle 68)
- 10/12 18h03, Reuters : « L'Europe finit en nette baisse, Wall Street souffre après la Fed » (titre seulement).
- 10/12 19h31, AFP : « La Bourse de Paris flanche après la Fed » (titre seulement).
- 11/12 07h50, Reuters : « L'Europe vue dans le rouge après de nouvelles turbulences dans l'IA » (titre seulement) ;
  l'heure précède le trou d'ouverture de 8h00 (8224 -> 8189), cause non vérifiée dans le détail.

### Journée réelle (à 08h13)
- Dernier cours du 10/12 à 21h59 : 8224. Ouverture 8189 (trou baissier de 35 pts, sous le support 8200-8219.5 et
  sous sa zone de stops 8195-8199 : stops des acheteurs déclenchés dans le trou, zone non reprise).
- 08:00 : bougie 1m de 452 lots (plus gros volume), 8190 -> 8180.5 ; 08:00-08:08 : 8190 -> 8166.5 (-23.5).
- 08:05 : entrée dans la zone 8148.5-8175 (support fort, niveau 8160) ; trou 5m baissier 8171-8174.
- 08:06-08:13 : petit range 8166.5-8171, creux égaux 8166.5 (08:08, 08:09). Dernier 8168.5.
- Bougie 15m de 08:00 en cours : RSI 15, 79 pts sous la moyenne exponentielle 20 (8247.4), VWAP 8177.4.
- Équivalent cash : écart du 10/12 (FCE1 - 4) faute de mesure du jour ; 8168.5 ≈ 8164.5 cash.

### Rejeu causal (08:13)
Aucune entrée possible avant la clôture de 8h15 : 0 trade pour toutes les versions, V2 comprise.
Ordres limites de la règle 77 (information) : call 8197 annulé de fait (le prix est sous la zone 8195-8199),
call 8144.5 (zone de stops 8142-8147, stop 8139, cible 8175) en attente ; puts 8269.5 et 8244.5 loin du prix.
