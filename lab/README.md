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
