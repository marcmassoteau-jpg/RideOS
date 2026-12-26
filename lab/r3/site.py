"""Prepare the static Sites distribution, keeping the V2 illustration separate."""
import shutil,sys
from pathlib import Path
lab=Path(__file__).resolve().parents[1]
dest=Path(sys.argv[1])
dest.mkdir(parents=True,exist_ok=True)
for name in ['RideOS.pdf','RideOS.step','bom.csv','wokwi/sketch.ino','wokwi/diagram.json','r3/R3.step','r3/rapport.html','r3/rapport.pdf']:
    (dest/name).parent.mkdir(exist_ok=True)
    shutil.copyfile(lab/name,dest/name)
html=(lab/'index.html').read_text()
html=html.replace('</header>','''</header>
<nav style="text-align:center;padding:16px;background:#153242;color:white;font-size:14px;line-height:2">
Étude R3 &nbsp; · &nbsp;
<a style="color:#69f3cb" href="r3/rapport.html">Autonomie, étanchéité et simulation S3</a>
&nbsp; · &nbsp; <a style="color:white" href="r3/R3.step" download>Boîtier STEP</a>
&nbsp; · &nbsp; <a style="color:white" href="r3/rapport.pdf">Rapport PDF</a></nav>''')
html=html.replace('PROTOTYPE &nbsp;', 'V2 &nbsp;').replace('joint actuel','joint V2')
(dest/'index.html').write_text(html)
r4=dest/'r4'
r4.mkdir(exist_ok=True)
for name in ('studio.html','R4.pdf','RideOS-R4.glb','aero.png','back.png','profile.png','plate.png','bom.csv'):
    shutil.copyfile(lab/'r4'/name,r4/name)
section="""<section class="lab" style="margin-top:18px">
<small>R4  /  ÉTUDE DE FORME</small><h2>RideOS graphite</h2>
<a href="r4/studio.html" style="margin:0"><img src="r4/aero.png" alt="RideOS R4 en perspective" style="width:100%;max-height:470px;object-fit:contain;background:#e6eaed"></a><br>
<a href="r4/studio.html">Manipuler en 3D</a><a href="r4/R4.pdf">Dossier R4</a><a href="r4/RideOS-R4.glb" download>Modèle GLB</a><a href="r4/plate.png">Simulation de la vitre</a>
<p>Concept de finition. Références à confirmer. Le modèle de plaque concerne la vitre seule. Le banc interactif ci-dessous reste celui de la V2.</p></section>"""
(dest/'index.html').write_text(html.replace('<main>',section+'<main>'))
