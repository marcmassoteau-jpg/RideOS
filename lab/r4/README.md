# RideOS R4
Ouvrir studio.html dans un navigateur WebGL 2. Le modèle est incorporé, sans serveur. RideOS-R4.glb utilise le mètre et les STEP le millimètre. Le Blender utilise une unité de scène par mm. Le grain procédural du Blender se voit dans les rendus, le GLB conserve les matériaux de base et la texture de l'écran.

Pour reproduire depuis ce dossier avec Python 3.12, CadQuery 2.7, scikit-fem 13, SciPy, NumPy, Matplotlib, Pillow, ReportLab, polices DejaVu et Blender 4.3.2, exécuter dans l’ordre :

    python3 fit.py
    python3 plate.py
    python3 dial.py
    blender -b -P aero.py
    python3 book.py
    npm pack @google/model-viewer@4.0.0 --ignore-scripts
    tar xf google-model-viewer-4.0.0.tgz
    python3 viewer.py package

Visionneuse Google model-viewer, révision a54cc246f70bb9d47c94ddd544a743649793257f. Licence du paquet incluse dans studio.html. Les rendus proviennent de la scène de conception. Le calcul de plaque traite la portée libre envisagée, non la lentille complète. Le PDF suit le cas fixe de plate.py. Actualiser le texte si les paramètres changent.

## Limites d’intégration
Les STEP superposables représentent le volume extérieur plein et les réservations provisoires. fit.py vérifie la contenance dans ce volume et les collisions entre neuf parallélépipèdes. Il ne réserve pas la peau, les portées, le joint, le verrou, la nappe ou le gonflement de la batterie. Les cotes des références du CSV restent à confronter aux fiches fabricant. Le chevauchement en projection de l’antenne GNSS et de l’écran demande une correction RF. Prévoir la charge protégée, le routage, la fixation de la carte, les membranes et l’interface mécanique du support. Les contacts, le quart de tour et les touches de la maquette sont illustratifs. Aucun indice IP ni gain aérodynamique démontré.
