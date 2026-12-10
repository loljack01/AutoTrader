# Analyste graphique : stops chassés et sorties trop tôt (10/12/2026, relecture, sans règle nouvelle)

Relecture des 61 trades clos de la version présentée (minute + R1 + R4) du 01/12 au 10/12 matin (+103 net) ; table par trade : `data/relectures/mae_mfe_presentee_0110.csv`. Aucune règle nouvelle calculée (règle 29).

## Diagnostic
- 35 gagnants, 26 perdants. Perdants : MFE médiane 1,5 pt avant le stop ; 17 sur 26 jamais au-delà de 2,5 pts dans le bon sens ; 13 sur 26 jamais repris dans l'heure (vraies erreurs de sens).
- Stops chassés à 0-2 pts puis retour au prix d'entrée : 7 sur 26 (5 vont ensuite à la cible) ; à 5 pts au plus : 11 sur 26. Dans 8 cas sur 11, un extrême plus ancien de la séance était 0 à 8 pts derrière le stop.
- Gagnants : MAE médiane 2,5 pts pour un stop moyen de 12,4 pts. 13 sorties sur 35 suivies d'un mouvement de plus de 10 pts (6 de plus de 20) ; 59 % du mouvement disponible dans l'heure encaissé.
- Traits (comptages sur trades existants, pas des règles testées) : entrée dans une zone de stops de la veille 16 trades, 6 gagnants, -92,5 (hors zone : 45 trades, +195,5) ; stop de 7 pts ou moins 17 trades, +4 (plus de 12 pts : 27 trades, +72) ; rapport cible/stop < 1 : 33 trades, -7 (>= 1 : 28 trades, +110).

## Causes
Entrée sur le premier rejet avant l'extrême réel, devant des creux ou sommets égaux non balayés ; stops chassés à l'ouverture du cash, avant 15h30 et pendant la conférence de la Fed (la règle 35 ne couvre que l'entrée) ; 1re zone de sortie placée avant la vraie poche de liquidité.

## Solutions proposées (en mots)
1. Ne pas entrer dans une zone de stops de la veille avant son balayage et la clôture de retour (zonestops, balayage déjà suivies).
2. Stop au-delà de toute la poche de liquidité, avec une taille réduite pour garder le même risque en euros (plafond, stopzone suivies ; extrême égal de la séance et taille ajustée : idées nouvelles).
3. Rapport cible/stop d'au moins 1 (rapport1, peu de trades).
4. Pas de position ouverte dans les 10 minutes avant 9h00, 14h30, 15h30, 20h00 ni pendant la conférence de la Fed (idée nouvelle).
5. Sortie partielle à la 1re zone, reste avec stop à l'entrée et cible sur la poche opposée (proche de sortie2 ; partielle : nouvelle).
6. Stop suiveur 15m (suiveuse) : à ne pas privilégier.
À ne pas faire : resserrer les stops, élargir sans réduire la taille, ramener le stop à l'entrée trop tôt, acheter au milieu d'une zone de stops avant le balayage, ajouter une version à chaque séance perdante.

## Conclusion de l'analyste
Le défaut principal est l'endroit et le moment de l'entrée, pas la largeur du stop. +1,4 point par trade sur 61 trades n'est pas un avantage. Tout changement reste à figer un dimanche ou après une levée explicite de la règle 29.
