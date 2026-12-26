import csv
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import simpleSplit
from reportlab.lib.colors import HexColor as H
for k,s in [('R',''),('B','-Bold')]:fm.registerFont(TTFont(k,'/usr/share/fonts/truetype/dejavu/DejaVuSans'+s+'.ttf'))
c=Canvas('R4.pdf',pagesize=(600,805));c.setTitle('RideOS R4 / Étude de forme')
def txt(x,y,t,size=11,font='R',color='#172635'):
 c.setFillColor(H(color));c.setFont(font,size);c.drawString(x,805-y,t)
def para(y,t):
 for l in simpleSplit(t,'R',11,522):txt(39,y,l);y+=16
def page(i,title):
 if i>1:c.showPage()
 c.setFillColor(H('#172635'));c.rect(0,746,600,59,fill=1,stroke=0)
 txt(39,36,'RideOS    /    R4',15,'B','#c3fc65');txt(443,35,'PROTOTYPE    0'+str(i),10,'B','#ffffff')
 txt(39,112,title,26,'B')
 txt(39,776,'ÉTUDE INDUSTRIELLE     /     GÉOMÉTRIE PROVISOIRE     /     IP67 NON QUALIFIÉ',9,'B','#457063')
def pic(name,x,y,w,h):c.drawImage(name+'.png',x,805-y-h,w,h,preserveAspectRatio=True)
page(1,'Un profil bas et continu')
pic('aero',0,138,600,490)
txt(39,666,'58 × 104 × 19,7 mm   /   hors commandes et support',15,'B')
para(702,'La coque graphite se resserre vers la fixation. Le liseré souligne la vitre et la touche anis sert de repère. Les valeurs du cadran sont fictives. La résistance aérodynamique reste à mesurer.')
page(2,'Prise en main et fixation')
pic('profile',20,126,550,352)
pic('back',18,482,307,250)
for i,l in enumerate(['Deux commandes par côté.','Relief strié pour les gants.','','La baïonnette et les quatre','contacts de charge sont des','propositions de forme.','','Tester la rétention, les vibrations','et l’accès sur le cintre réel.']):txt(339,525+i*21,l)
page(3,'Sélection de composants')
para(152,'Références candidates à confronter aux plans fabricants. Les fiches, la disponibilité et les indices de protection ne sont pas confirmés. Aucun achat engagé.')
for i,(n,f,r,d) in enumerate(list(csv.reader(open('bom.csv'),delimiter=';'))[1:]):
 y=223+74*i;txt(39,y,n+' ×  '+f+'    /    '+r,13,'B');para(y+21,d)
para(684,'Le cadran couleur est une intention graphique. Avec la dalle Sharp, prévoir une interface noir et blanc. Le support Garmin côté vélo ne fournit pas la géométrie certifiée de l’insert du compteur.')
page(4,'Déformation sous immersion')
pic('plate',25,140,550,367)
txt(39,535,'Vitre de 36 × 60 × 1 mm    /    verre supposé isotrope',14,'B')
para(568,'Plaque mince de Kirchhoff-Love sur quatre appuis simples. E = 70 GPa, coefficient de Poisson 0,23. Pression uniforme de 9,81 kPa. Éléments triangulaires de Morley.')
para(628,'De 120 à 7 680 triangles, la flèche maximale passe de 25,25 à 23,22 µm. La série de Navier donne 23,19 µm. Contrainte principale absolue maximale de 6,68 MPa.')
para(692,'Le calcul ne couvre ni collage, ni chocs, ni joints. Vérifier la portée réelle, la résistance du verre et les défauts de bord avant toute décision de fabrication.')
c.save()
