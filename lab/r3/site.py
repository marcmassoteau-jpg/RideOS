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
