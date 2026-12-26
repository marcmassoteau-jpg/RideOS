from pathlib import Path
import base64,json,csv
root=Path(__file__).parent
def inline(name):
    return 'data:image/png;base64,'+base64.b64encode((root/name).read_bytes()).decode()
r=json.loads((root/'results.json').read_text())
rows=list(csv.reader((root/'budget.csv').open(),delimiter=';'))[1:]
def table(rows):
    return ''.join('<tr>'+''.join(f'<td>{v}</td>' for v in row)+'</tr>' for row in rows)
mono=inline('../r4/dial.png')
page=f"""<!DOCTYPE html><html lang="fr"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>RideOS • R5</title>
<style>
body{{font:16px/1.5 system-ui;color:#15303b;background:#eef2f3;margin:4% auto;padding:0 3%;max-width:960px}}
section{{border-radius:20px;background:white;padding:4%;margin-bottom:22px;break-inside:avoid}}
h1{{font-size:clamp(28px,5vw,48px);line-height:1.12}}h2{{margin-top:0}}b,small{{color:#076c60}}
table{{width:100%;border-collapse:collapse;font-size:clamp(11px,2vw,15px)}}td,th{{padding:6px 3px;border-bottom:1px solid #d6e0e0;text-align:right}}td:first-child,th:first-child{{text-align:left}}tr:last-child{{font-weight:bold}}
output{{font-size:1.25em;display:block;padding:18px;background:#142932;color:#c5f97e;border-radius:12px;margin-top:12px}}img{{max-width:100%}}input,select{{font:inherit;padding:5px}}@media print{{body{{font-size:12px}}section{{padding:2%}}}}
</style>
<b>RIDEOS &nbsp; / &nbsp; R5</b><h1>Prix et faisabilité du premier prototype</h1>
<section><h2>Budget estimatif en euros HT</h2>
<p>Hypothèses par appareil, sans devis ni vérification de stock. Choisir la quantité et la réserve pour imprévus.</p>
<select id="qty" aria-label="Quantité"><option value="1">1 appareil</option><option value="100">100 appareils</option></select>
<label> Réserve <input type="number" min="0" max="100" value="20" id="reserve"> %</label><output id="price"></output>
<table><tr><th>Poste<th colspan="2">1 appareil<th colspan="2">100 • par unité</tr>
{table(rows+[['Total direct',*r['cost_eur']]])}</table>
<p>Montants bas et hauts, pièces et assemblage. Hors livraison, taxes, rebuts supplémentaires, ingénierie, logiciels, outillages, essais de qualification et marge commerciale. La série suppose un dessin stabilisé. Les coûts de mise au point ne se déduisent pas du coût unitaire.</p>
</section>
<section><h2>Intégration • maquette de montage</h2>
<p>Corps de 64 × 108 × 24,2 mm hors commandes et fixation. Écran et antenne séparés de 1,5 mm en projection. Carte 44 × 90 × 1 mm. Volume coque et couvercle 58,6 cm³, soit environ 59 g à 1 g/cm³, avant électronique. Peser les pièces pour vérifier la cible de 120 g.</p>
<p>Gorge 2,2 × 1,2 mm, cordon Ø1,5 mm. Compression nominale de 20 %, de 13,8 à 25,8 % si diamètre et profondeur varient de ±0,05 mm. Les huit avant-trous sont hors joint. Les quatre obturateurs représentent des volumes réservés. Les lèvres, le collage, les butées, les efforts de serrage et la course des touches restent à définir. IP67 non démontré.</p>
<div style="display:flex;gap:18px;align-items:center"><img width="95" src="{mono}" alt="Proposition couleur"><img width="95" src="{mono}" style="filter:grayscale(1) contrast(500%) invert(1)" alt="Aperçu monochrome"></div>
<p>Le budget retient le Sharp monochrome de la R4. Comparaison graphique uniquement. Tester lisibilité, polarisation des lunettes et courant au soleil face à une option couleur avant de commander.</p></section>
<section><h2>Écoulement et résistance</h2><img src="{inline('flow.png')}" alt="Champ de vitesse">
<p>Résolution 2D du potentiel via la fonction de courant sur une grille de 1 mm. L’ellipse représente le profil seul. La viscosité, le support et les turbulences sont exclus. Estimation indépendante de puissance aérodynamique par ½ρSCdV³, avec ρ = 1,225 kg/m³, S = 15,49 cm² et Cd supposé entre 0,4 et 1.</p>
<table><tr><th>km/h<th>W bas<th>W haut</tr>{table(r['drag_W'])}</table>
<p>À 150 g, une chute d’un mètre représente {r['drop_J']} J. Force moyenne de freinage de 736 N sur 2 mm, hors poids. Avec une fixation supposée à 18 kN/m et un amortissement relatif de 0,10, le modèle à un degré de liberté prévoit {r['frequency_Hz']} Hz et une amplification de {r['peak_at_natural_frequency']} à cette fréquence. Mesurer la raideur, balayer les fréquences et vérifier la rétention avant usage.</p></section>
<section><h2>Température après une heure au soleil</h2>
<table><tr><th>Convection en W/m²K<th>Température en °C</tr>{table(r['temperature_C'])}</table>
<p>Modèle global à une température, départ et air à 30 °C, soleil 850 W/m², absorption 80 %, électronique 0,462 W, surface dissipative 0,019 m², rayonnement linéarisé 5 W/m²K, capacité thermique 130 J/K. Le cas à faible ventilation justifie une sonde sur la cellule et une limitation de charge selon la fiche fabricant. Aucun seuil de sécurité validé.</p></section>
<script>
const totals={r['cost_eur']};
function calc(){{
const q=Number(qty.value),i=q===1?0:2;
const f=n=>Math.round(n).toLocaleString('fr-FR')+' €';
price.textContent=reserve.value&&reserve.checkValidity()? 'Lot avec réserve • '+f(totals[i]*q*(1+reserve.value/100))+' à '+f(totals[i+1]*q*(1+reserve.value/100))+' HT':'Réserve attendue entre 0 et 100 %'
}}
document.oninput=calc;calc()
</script></html>"""
(root/'R5.html').write_text(page)
