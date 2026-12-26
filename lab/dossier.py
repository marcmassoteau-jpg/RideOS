from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import simpleSplit
from reportlab.lib.colors import HexColor as H
for k,s in [('R',''),('B','-Bold')]:fm.registerFont(TTFont(k,'/usr/share/fonts/truetype/dejavu/DejaVuSans'+s+'.ttf'))
c=Canvas('RideOS.pdf',pagesize=(600,810));c.setTitle('RideOS | Étude du compteur route')
ink='#142939';green='#027866';grey='#405869';light='#e9f1f3'
def line(x,y,t,s=11,b='R',col=ink):
 c.setFillColor(H(col));c.setFont(b,s);c.drawString(x,810-y,t)
def box(x,y,w,h,k=light):
 c.setFillColor(H(k));c.rect(x,810-y-h,w,h,fill=1,stroke=0)
def para(y,t,x=40,w=515):
 for l in simpleSplit(t,'R',11,w):line(x,y,l,11,'R',grey);y+=16
 return y
def page(i,title,sub):
 if i>1:c.showPage()
 box(40,33,17,17,green);line(66,47,'RideOS   /   INGÉNIERIE',11,'B');line(441,46,'ÉTUDE 01     /     0'+str(i),10,'B',green)
 line(40,103,title,27,'B');para(132,sub)
 box(40,760,520,1);line(40,782,'RideOS    •    Concept préliminaire    /    Base du dépôt  bae6193',9,'R',grey)
def row(y,t,d):
 line(40,y,t,13,'B',green);return para(y+20,d)
def pic(n,x,y,w,h):c.drawImage(n+'.png',x,810-y-h,w,h,preserveAspectRatio=True)
page(1,'Le compteur route','Une étude à l’échelle du produit visé pour le Scott Addict 30. Le banc Feather sert à tester le logiciel sur un écran plus petit.')
pic('lab',40,180,520,382)
row(598,'Une sortie synthétique dans le navigateur','Ouvrir index.html, démarrer puis ajuster la vitesse. Couper le GPS et vérifier que la distance reste stable pendant que le temps avance. Rétablir le signal. Faire glisser la vue pour examiner le boîtier.')
row(697,'Périmètre','Interface JavaScript autonome. La vue utilise les dimensions du modèle CAO et simplifie les surfaces. Elle ne reproduit ni le processeur ni les mesures radio.')
page(2,'Douze solides en coupe éclatée','Dimensions proposées en millimètres. Le fichier STEP décrit les volumes de référence. Les trois STL isolent la coque, le cadre et le joint.')
pic('pieces',22,171,324,338)
for i,(n,d) in enumerate([('01   Face','Vitre de 1 mm et 4 touches'),('02   Cadre','Ouverture de 42 × 62 mm'),('03   Joint','Anneau de 2 mm de large'),('04   Écran','45 × 66 × 3 mm'),('05   Électronique','Carte et réserve GNSS'),('06   Fond','Cellule et coque de 2 mm au fond')]):
 line(353,205+i*49,n,11,'B',green);line(353,221+i*49,d,9)
box(40,523,520,58,ink)
for i,(k,v) in enumerate([('ENVELOPPE','56 × 92 × 23'),('CAVITÉ','48 × 84 × 15'),('DIAGONALE UTILE','2,95 pouces')]):
 line(56+170*i,543,k,9,'B','#68ead4');line(56+170*i,566,v,15,'B','#ffffff')
row(618,'Contrôles effectués avec CadQuery','12 solides valides, 66 paires sans recouvrement volumique détecté au seuil de 0,00001 mm³. Le STEP réimporté contient 12 solides. Les contacts à jeu nul restent possibles.')
row(706,'Avant de figer le dessin','Mesurer le cockpit et les composants. Ajouter supports, nappes, jeux, fixation quart de tour et accès USB-C. Vérifier la réception GNSS sous l’écran.')
page(3,'Quel outil pour chaque essai ?','Les liens ci-dessous sont des pistes à tester. Le catalogue en ligne et les conditions commerciales n’ont pas pu être contrôlés depuis cette session.')
for i,(n,url,d) in enumerate([
('RideOS Lab','', 'Essai local sous Chromium. Rotation et éclaté disponibles. Démarrage, progression de distance, bascule GPS et remise à zéro contrôlés par script.'),
('Wokwi','https://docs.wokwi.com/getting-started/supported-hardware','Candidat web pour le code Arduino ESP32-S3. Montage fourni avec trois boutons sur GPIO 4, 5 et 6 et sortie série. Vérifier la référence de carte dans le catalogue avant exécution.'),
('Espressif QEMU','https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-guides/tools/qemu.html','Le dépôt rapporte 900 m pour son exemple série ESP-IDF. Résultat antérieur. Les cinq tests hôtes C++ ont été relancés avec succès ici.'),
('Onshape','https://www.onshape.com/','Importer le STEP dans un espace privé autorisé pour examiner les coupes et les interférences. Vérifier la confidentialité du forfait avant tout transfert.'),
('SimScale','https://www.simscale.com/','Piste web pour les déformations sous charge. Confirmer le modèle de contact et le comportement du joint dans le solveur choisi. Aucun calcul mécanique effectué.')]):
 y=195+i*96;row(y,n,d)
 if url:c.linkURL(url,(40,810-y-4,240,810-y+16))
row(687,'Écart avec la carte de banc','La Feather #5691 intègre un ST7789 de 240 × 135 pixels. D1 et D2 sont actifs à l’état haut. Le montage générique utilise trois entrées actives à l’état bas et ne pilote aucun écran.')
page(4,'Composants à qualifier','Revue des dix lignes de hardware/bom.csv. Les prix du dépôt sont indicatifs en dollars US. Aucun stock fournisseur ni délai de livraison confirmé.')
for i,(n,d) in enumerate([
('Feather #5691','Compilation consignée. Carte exacte et écran à vérifier sur banc.'),
('Câble USB-C','Vérifier le transfert de données et la détection du port série.'),
('GNSS UART 3,3 V','MAX-M10S envisagé. Simuler une trame puis mesurer dehors.'),
('Lecteur microSD','Vérifier le bus SPI partagé et les sélections de puce.'),
('Carte 16 ou 32 Go','Tester la récupération après interruption d’écriture.'),
('Connectique','Relever hauteurs, détrompage et rayon des câbles.'),
('BMP390 facultatif','Confirmer I²C et concevoir une mise à l’air protégée.'),
('Écran extérieur','Choisir sur échantillon en plein soleil avant de coter la vitre.'),
('Cellule et charge','Mesurer le courant sur 10 h. Prévoir protection et jeu.'),
('Coque et fixation','Mesurer le cintre et tester la rétention avec des gants.')]):
 y=179+41*i;box(40,y,520,39,light if i%2==0 else '#f7f9fa');line(50,y+24,n,10,'B');line(192,y+24,d,9)
row(620,'Budget progressif du dépôt','')
for i,(n,l,h) in enumerate([('Banc',24.95,34.95),('Avec GNSS et stockage',72.95,141.95),('Avec baromètre',82.95,166.95)]):
 y=644+i*25;line(40,y,n,10);box(190,y-9,h*1.48,10,light);box(190,y-9,l*1.48,10,green);line(448,y,f'{l:.2f} – {h:.2f} $',10,'B')
line(40,734,'Vert = minimum. Barre entière = maximum. Hors phase D, taxes et livraison.',9)
page(5,'Étanchéité à démontrer','Le dessin actuel laisse le joint libre. Sa hauteur nominale de 1 mm correspond exactement à l’espace disponible. Aucun effort de serrage ne le comprime.')
box(40,182,520,157,light)
for y,h,k,name in [(203,34,ink,'Cadre'),(237,27,'#12b798','Joint libre • 1 mm'),(264,50,ink,'Paroi de coque')]:
 box(72,y,124 if y!=237 else 70,h,k);line(221,y+h/2+4,name,11,'B')
line(393,254,'0 %',31,'B','#b64220');line(393,277,'de compression',10)
row(377,'01    Définir les interfaces','Choisir le matériau et la section avec le fabricant du joint. Dimensionner la gorge, les butées et le serrage en tenant compte des tolérances. Contrôler la déformation entre vis.')
row(475,'02    Fermer chaque passage','Spécifier collage de la vitre, membrane des touches, connecteur obturé, évent éventuel et inserts de fixation. Vérifier la continuité du joint dans les rayons.')
row(570,'03    Tester une coque vide','Placer un témoin sec dans une coque sans batterie ni électronique. Photographier et peser avant et après une exposition contrôlée. Sécher la surface avant ouverture. Toute trace interne impose une reprise.')
row(683,'04    Qualifier le produit assemblé','Répéter après vibrations, variations thermiques et usure. Faire vérifier séparément poussière et immersion selon IEC 60529 avant de revendiquer IP67.')
page(6,'Gabarit pour le cintre','Imprimer cette page à 100 % sans ajustement. Mesurer le trait de contrôle avant découpe. Vérifier la visibilité, les gants et le dégagement en braquant à fond, vélo immobilisé.')
m=72/25.4
c.saveState();c.translate(300,425);c.scale(m,m)
for x,y,w,h,r,k in [(-28,-46,56,92,9,ink),(-21,-25,42,62,2,'#ffffff')]+[(x-4.5,-38.5,9,7,2,'#ffffff') for x in [-18,-6,6,18]]:
 c.setFillColor(H(k));c.roundRect(x,y,w,h,r,fill=1,stroke=0)
c.restoreState()
line(264,373,'42 × 62 mm',11,'B')
box(300-25*m,560,50*m,2,ink);line(241,584,'Contrôle • 50 mm',11,'B')
row(636,'Relevé à conserver','Photographier le gabarit sur le support. Noter la largeur disponible, la position des câbles et la distance minimale aux mains. Refaire l’essai avec une cale de 23 mm pour simuler l’épaisseur hors fixation.')
line(40,734,'Références internes    /    docs/product.md    •    docs/feather.md    •    STATUS.md',9)
c.save()
