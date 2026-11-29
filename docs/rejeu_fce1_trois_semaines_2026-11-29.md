# Rejeu du FCE1 sur les trois dernières semaines (29/11/2026, règle 50, information)

Outil figé `scripts/rejeu_fce1.py` (cinq versions, règle 49), sans aucune modification. Limite de recherche
levée par l'utilisateur pour ce calcul (« Je lève la limite »).

## Séances rejouables (9 au 27/11)

Il faut les barres 1 minute ET des niveaux enregistrés avant 8h00 le jour même. Rejouables : 17, 18, 20, 23,
25, 26 et 27/11. Non rejouables : 9 au 13/11 et 16/11 (aucun niveau enregistré), 19/11 (niveaux fixés à
12h10) et 24/11 (niveaux fixés à 8h15). Les niveaux manquants ne sont pas reconstruits après coup (ce serait
regarder la suite).

## Résultats (trades / net, 1 point de frais)

| Séance | Base 15 min | Filtrée (F1, F4*) | Minute | Minute + R1 | **Minute + R1 + R4** |
|---|---|---|---|---|---|
| 17/11 | 8 / +63,5 | 8 / +63,5 | 4 / −19 | 5 / +55 | **5 / +55** |
| 18/11 | 11 / −35 | 10 / −62,5 | 9 / −30,5 | 7 / −16,5 | **7 / −16,5** |
| 20/11 | 17 / −22,5 | 14 / +30,5 | 14 / +56 | 10 / +44 | **11 / +25** |
| **3 séances nouvelles** | **36 / +6** | **32 / +31,5** | **27 / +6,5** | **22 / +82,5** | **23 / +63,5** |
| 23/11 | 11 / −15,5 | 10 / −20 | 15 / +2,5 | 13 / +51,5 | 13 / +51,5 |
| 25/11 | 5 / +18 | 6 / +39,5 | 8 / +9,5 | 7 / +17,5 | 5 / +45,5 |
| 26/11 | 16 / −41 | 13 / −18,5 | 18 / −20,5 | 12 / +27 | 12 / +27 |
| 27/11 | 13 / +34,25 | 9 / +52 | 14 / +49,75 | 15 / +58,25 | 15 / +58,25 |
| 4 séances d'origine (flatteur) | 45 / −4,25 | 38 / +53 | 55 / +41,25 | 47 / +154,25 | 45 / +182,25 |
| **7 séances** | **81 / +1,75** | **70 / +84,5** | **82 / +47,75** | **69 / +236,75** | **68 / +245,75** |

\* F4 inactif : heures d'annonces non fournies pour ces séances.

## Lecture

- Sur les 3 séances qui n'ont servi à tirer ni R1 ni R4, R1 reste nettement devant la version minute
  (+82,5 contre +6,5) et la base (+6). Seule la version R1 gagne sur deux séances sur trois.
- R4 coûte 19 points le 20/11 : elle bloque bien le call de 17h40 (cassure de 7910-7929,5, −25,5 dans R1),
  mais la séance continue autrement : put de 18h23 (−27,5), call de 20h01 (−15,5), put de 20h26 (+28,5),
  contre le seul put de 20h45 (+30) dans R1. Sur les séances nouvelles, R4 n'apporte donc rien (−19) ;
  son gain reste celui du seul 25/11.
- 18/11 : journée perdante pour toutes les versions (cassures ratées de 8214,5 dès 8h16, rejets avec un stop
  de 18 points).

Prudence : 3 séances nouvelles seulement ; trades non indépendants. Rien n'est changé dans le test 16, qui
reste jugé en avant à partir du 30/11.

## Trades de minute + R1 + R4 sur les séances nouvelles

| Séance | Entrée | Sens | Prix | Signal | Sortie | Net |
|---|---|---|---|---|---|---|
| 17/11 | 09:06 | put | 8307,5 | rejet de 8310 | 09:55 cible 8302,5 | +4 |
| 17/11 | 10:01 | put | 8300 | rejet de 8302,5 | 10:19 cible 8280,5 | +18,5 |
| 17/11 | 10:23 | put | 8276 | cassure de 8280,5 | 11:28 stop 8282,5 | −7,5 |
| 17/11 | 11:33 | call | 8283,5 | cassure de 8280,5 | 13:36 stop 8278,5 | −6 |
| 17/11 | 13:47 | put | 8279,5 | rejet de 8280,5 | 22:00 à 8232,5 | +46 |
| 18/11 | 08:16 | put | 8210,5 | cassure de 8214,5 | 08:20 stop 8216,5 | −7 |
| 18/11 | 08:23 | put | 8211,5 | cassure de 8214,5 | 08:44 stop 8216,5 | −6 |
| 18/11 | 08:59 | call | 8237,5 | rebond sur 8236 | 09:20 stop 8213 | −25,5 |
| 18/11 | 09:32 | put | 8211 | cassure de 8214,5 | 09:35 stop 8216,5 | −6,5 |
| 18/11 | 09:58 | put | 8214 | rejet de 8214,5 | 10:51 stop 8232 | −19 |
| 18/11 | 12:11 | put | 8212,5 | rejet de 8214,5 | 13:37 cible 8200 | +11,5 |
| 18/11 | 13:42 | put | 8195,5 | rejet de 8197 | 22:00 à 8158,5 | +36 |
| 20/11 | 08:42 | put | 8025 | cassure de 8028-8043,5 | 08:59 stop 8045,5 | −21,5 |
| 20/11 | 09:05 | put | 8020,5 | cassure de 8028-8043,5 | 10:03 cible 8004,5 | +15 |
| 20/11 | 10:06 | put | 7998,5 | rejet de 8000-8004,5 | 10:56 cible 7957 | +40,5 |
| 20/11 | 10:58 | call | 7960 | cassure de 7957 | 11:32 cible 8000 | +39 |
| 20/11 | 11:37 | call | 8008,5 | cassure de 8000-8004,5 | 11:55 stop 7998 | −11,5 |
| 20/11 | 13:42 | put | 7955,5 | rejet de 7957 | 15:16 stop 7977 | −22,5 |
| 20/11 | 15:57 | call | 8007 | rebond sur 8000-8004,5 | 16:17 stop 7982,5 | −25,5 |
| 20/11 | 16:25 | put | 7956,5 | rejet de 7957 | 17:37 cible 7929,5 | +26 |
| 20/11 | 18:23 | put | 7909 | rejet de 7910-7929,5 | 19:55 stop 7935,5 | −27,5 |
| 20/11 | 20:01 | call | 7930 | rebond sur 7910-7929,5 | 20:12 stop 7915,5 | −15,5 |
| 20/11 | 20:26 | put | 7904,5 | cassure de 7910-7929,5 | 22:00 à 7875 | +28,5 |
