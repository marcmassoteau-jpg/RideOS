from pathlib import Path
from math import pi
from html import escape
import subprocess
root=Path(__file__).resolve().parents[2]
rev=subprocess.check_output(['git','rev-parse','--short','HEAD'],cwd=root,text=True).strip()
log=root/'build/idf/qemu.log'
marker='RideOS | 120 s | 900 m | 27.0 km/h'
replay=''
status='Trace absente pour cette génération'
if log.exists() and marker in log.read_text(errors='ignore'):
    status='Trace série disponible • '+marker
    samples=[]
    for line in log.read_text(errors='ignore').splitlines():
        if line.startswith('RIDE_SIM '):
            samples.append(list(map(int,line.split()[1:])))
    if len(samples)==7:
        replay="""<section><h2>05 &nbsp; Relecture de la sortie série S3</h2>
        <p>Trames synthétiques du firmware sous QEMU. Déplacer le curseur pour explorer la perte GPS à 2 et 3 s, puis la coupure de cadence à 4 s.</p>
        <div id="display" style="background:#102b37;color:white;padding:22px;border-radius:14px;font-size:22px"></div>
        <input aria-label="Seconde" id="frame" style="width:100%" type="range" min="0" max="6" value="0">
        <script>
        const frames=DATA, slider=document.getElementById('frame')
        function show(){
          const [t,v,r,d]=frames[slider.value]
          document.getElementById('display').textContent=t+' s   /   '+(v<0?'—':v)+' km/h   /   '+(r<0?'—':r)+' tr/min   /   '+d+' m'
        }
        slider.oninput=show;show()
        </script>
        <table><tr><th>s<th>km/h<th>tr/min<th>m""".replace('DATA',str(samples))
        replay+=''.join('<tr>'+''.join('<td>'+('—' if x<0 else str(x)) for x in frame) for frame in samples)+'</table></section>'
def squeeze(d,h):return 100*(1-h/d)
def fill(d,w,h):return 100*pi*d*d/(4*w*h)
assert 19.99<squeeze(1.5,1.2)<20.01
pressure=1000*9.81*1/1e6 # N/mm²
L=42
rows=''
for t in [1,1.5,2]:
    # Uniformly loaded strip one millimetre wide. Simply supported.
    stress=.75*pressure*L**2/t**2
    deflection=5*pressure*L**4/(32*70000*t**3)
    rows+=f'<tr><td>{t:g} mm<td>{stress:.2f} MPa<td>{deflection:.3f} mm'
html=f'''<!doctype html><html lang="fr"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>RideOS • Étude R3</title>
<style>body{{margin:auto;padding:4%;max-width:820px;color:#153242;background:#f1f6f6;font:16px/1.5 system-ui}}section{{background:white;padding:4%;margin:20px 0;border-radius:20px}}h1{{font-size:2.4em;line-height:1.1}}h2{{margin-top:0}}b,small{{color:#006858}}table{{width:100%;text-align:left}}td,th{{padding:7px;border-bottom:1px solid #ddd}}input{{width:88px;padding:6px}}meter{{width:100%;height:23px}}@media print{{section{{break-inside:avoid}}button{{display:none}}}}</style>
<b>RideOS &nbsp; / &nbsp; R3 &nbsp; • &nbsp; {escape(rev)}</b>
<h1>Autonomie et protection du compteur</h1>
Étude de dimensionnement • Valeurs hypothétiques • IP67 non qualifié
<section><h2>01 &nbsp; Énergie disponible</h2>
Cellule 3,7 V · capacité utile 85 % · conversion 90 % · charges sous 3,3 V.
<p><label>Capacité (mAh) <input id="cap" value="1500" type="number" min="1" max="20000"></label>
<label>Autres charges (mA) <input id="extra" value="0" type="number" min="0" max="2000"></label></p>
<div id="energy"></div>
<p>Courants moyens supposés en mA, dans l’ordre S3 / écran / GNSS / stockage et capteurs. La barre représente la fraction des 10 h visées. Durée = énergie utile divisée par puissance moyenne. Mesurer les phases de veille, d’écriture et les pointes radio avant de choisir une batterie. Aucun contrôle de son encombrement ici.</p></section>
<section><h2>02 &nbsp; Interface d’étanchéité</h2>
Coque 64 × 100 mm, hauteur avec vitre 21,2 mm hors têtes de vis. Cavité 48 × 84 × 15 mm. Huit avant-trous Ø1,6 mm borgnes sur 7 mm, passages Ø2,3 mm hors joint. Vérifier arrachement, couple et flexion entre vis. Vitre collée sur 2 mm de recouvrement, adhésif de 0,2 mm.
<p>Joint torique moulé continu de section Ø1,50 ± 0,05 mm. Chemin médian 267,98 mm. Gorge de largeur 2,20 ± 0,05 et profondeur 1,20 ± 0,05 mm. Portées en contact.</p>
<table><tr><th>Grandeur<th>Nominal<th>Extrêmes
<tr><td>Compression<td>20 %<td>{squeeze(1.45,1.25):.1f} à {squeeze(1.55,1.15):.1f} %
<tr><td>Remplissage<td>{fill(1.5,2.2,1.2):.1f} %<td>{fill(1.45,2.25,1.25):.1f} à {fill(1.55,2.15,1.15):.1f} %</table>
<p>Compression = 1 − profondeur / diamètre. Remplissage = aire du cordon libre / aire de gorge. Profil comprimé elliptique idéalisé. Confirmer matériau, gonflement, planéité et pression de contact. La R3 garde les zones des touches et de la charge fermées. Intégrer et requalifier ces interfaces ainsi que la fixation avant production.</p></section>
<section><h2>03 &nbsp; Résistance de la vitre</h2>
À 1 m sous eau douce, Δp = 9,81 kPa. Sur le rectangle de 42 × 62 mm, la force vaut {pressure*42*62:.1f} N. Modèle de bande simplement appuyée de portée L = 42 mm, verre E = 70 GPa.
<table><tr><th>Épaisseur t<th>Flexion σ<th>Flèche{rows}</table>
<p>σ = 3pL²/(4t²) et flèche = 5pL⁴/(32Et³). La première ligne correspond au STEP. Ce calcul ignore les défauts de bord, les chocs, le collage et les contraintes de montage. Sans résistance admissible du verre retenu, aucune marge de sécurité démontrée.</p></section>
<section><h2>04 &nbsp; Essais à documenter</h2>
<b>{escape(status)}</b><p>QEMU cible l’exemple ESP-IDF série. L’écran, la consommation et le comportement radio restent hors essai.</p>
<ol><li>Relever cotes, jeu, matériau, dureté, couple et lot. Contrôler les empreintes de contact et la continuité du collage.</li>
<li>Prétester la coque vide avec témoin sec. Documenter masse, traces et déformations avant et après vieillissement, vibrations et cycles thermiques.</li>
<li>Confier la configuration finale à un laboratoire selon IEC 60529. IP6X exige l’absence de pénétration de poussière. IPX7 pour ce format prévoit le point bas à 1 m pendant 30 min, avec vérification des critères d’entrée d’eau nuisible et de sécurité.</li>
<li>Archiver photos, numéros de série, conditions et procès-verbaux. Vérifier séparément pluie dynamique et jets.</li></ol></section>
{replay}<button onclick="print()">Imprimer ou enregistrer en PDF</button>
<script>
function update(){{
 const c=document.querySelector('#cap'),x=document.querySelector('#extra'),out=document.querySelector('#energy')
 if(!c.value||!x.value||!c.checkValidity()||!x.checkValidity()){{out.textContent='Vérifier les valeurs saisies.';return}}
 out.innerHTML=[['Éco',38,12,23,5],['Route',70,35,28,7],['Intensif',115,70,35,15]].map(([name,...a])=>{{
 let current=a.reduce((s,n)=>s+n,+x.value),power=current*3.3,usable=3.7*.85*.9,h=c.value*usable/power
 return '<p><b>'+name+' · '+h.toFixed(2)+' h</b> — '+power.toFixed(0)+' mW · '+Math.ceil(10*power/usable)+' mAh pour 10 h<br>'+a.join(' / ')+' mA<meter min="0" max="10" value="'+h+'"></meter></p>'
 }}).join('')
}}
document.oninput=update;update()
</script></html>'''
Path(__file__).with_name('rapport.html').write_text(html)
