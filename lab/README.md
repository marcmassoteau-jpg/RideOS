# RideOS / Étude 01

Ouvrir index.html dans un navigateur avec JavaScript. Aucun serveur requis.
RideOS.step est en mm. Les STL sont des études de forme en mm.
Le modèle ne doit pas servir de plan de fabrication.

Pour régénérer sous Linux avec Python 3 et Chromium dans /usr/bin
(cadquery 2.7.0, playwright 1.62, reportlab 4.4.9, polices DejaVu Sans) :

    python3 model.py
    python3 wiring.py
    python3 render.py
    python3 dossier.py

Dans Wokwi, créer un projet Arduino ESP32-S3 puis remplacer sketch.ino
et diagram.json par les fichiers de wokwi/. Vérifier le nom des broches
GND et UART selon la carte, puis lancer. Console série à 115200.
Essai proposé, non exécuté dans Wokwi. Touches 1, 2, 3 pour précédent,
suivant, perte de cadence. Dix cycles appui/relâchement par touche.
Attendre un seul événement par appui, 30 au total, même avec appui long.
Aucune bibliothèque externe. Ce montage de substitution ne cible pas la Feather.

## Version web 02

Descendre au banc GPIO pour tester les trois boutons et télécharger le rapport JSON.
Garder les fichiers associés dans le même dossier pour les téléchargements.
Exécuter `node lab/test.cjs` depuis la racine pour les contrôles hors navigateur.
Le PDF et les images archivés illustrent la version initiale.

## Étude R3
Depuis la racine, sous Linux avec Python 3.12, CadQuery 2.7, Playwright et Chromium :

    python3 lab/browser_test.py
    python3 lab/r3/housing.py
    python3 lab/r3/report.py
    python3 lab/r3/check_report.py

Le rapport autonome lab/r3/rapport.html permet de changer la capacité et les charges supplémentaires. Les captures de lab/evidence proviennent du fichier V2 local. Le STEP R3 étudie uniquement la fermeture. La vue V2 conserve son dessin initial.

Pour les essais série, utiliser ESP-IDF 5.5.1 et QEMU Xtensa Espressif 9.0.0 puis exécuter sh tools/s3.sh avant le rapport, dans un répertoire de compilation propre. Voir le job engineering dans .github/workflows/check.yml. Les traces série sont des données de simulation. Vérifier la date du journal local avant de l'associer à une révision.

Le firmware ESP-IDF minimal produit sept trames RIDE_SIM (secondes, km/h, tr/min, mètres, −1 si indisponible), puis le résumé du trajet de référence. tools/qemu.py vérifie chaque trame. Le rapport permet de relire la trace après l’exécution. Il ne pilote pas de carte physique. Utiliser `python3 lab/r3/site.py build/site` pour assembler la distribution web.
