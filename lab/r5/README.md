# RideOS R5 • Prototype de montage
Ouvrir R5.html dans un navigateur. Les coûts unitaires du CSV sont des hypothèses arrondies en euros HT pour le profil monochrome de lab/r4/bom.csv. Les fourchettes reflètent des achats indépendants en petite quantité ou un lot de 100. Ce ne sont ni des prix catalogue ni un prix de vente.

## Reproduction depuis ce répertoire
Avec l’environnement Python du job engineering, lancer successivement python case.py, python pcb.py, python study.py, python report.py puis python test_report.py. Le dernier contrôle nécessite Chromium. Les tests de prix figent les hypothèses de cette révision. Les modifier avec le CSV si les devis changent.

## Utilisation
Les STL sont en mm. Imprimer le plateau, le capot et le gabarit du circuit à 100 % pour tester l’encombrement. Le STEP contient les réservations. Les obturateurs pleins ne fonctionnent pas comme des membranes. La gorge et les trous sont des cotes d’étude. Le quart de tour R4 n’est pas intégré. Ne pas monter sur vélo ni utiliser une cellule réelle dans ce montage.

Le PCB KiCad 9 est un contour et des zones documentaires sans cuivre, schéma, netlist ni empreintes électriques. Ne pas envoyer en fabrication. Prévoir une liaison SPI pour le LCD et le stockage avec sélections distinctes, UART pour le GNSS, régulation 3,3 V, surveillance thermique, protections et coupure de charge. Vérifier niveaux, consommation de pointe, brochage, nappe, antennes et gonflement. Les réservations sont provisoires et les essais en atelier restent ouverts.

La simulation idéale traite la coupe longitudinale seule. La traînée réelle exige un écoulement visqueux avec fixation et cintre. La mécanique de choc, la fatigue, les joints et la thermique restent à valider sur pièces. Les rendus R4 ne représentent pas la géométrie R5.
