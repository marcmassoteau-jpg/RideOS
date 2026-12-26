"""Build self-contained viewer from npm pack @google/model-viewer@4.0.0, extracted into package/."""
import sys,base64,pathlib
P=pathlib.Path
pkg=P(sys.argv[1])
js=(pkg/'dist/model-viewer.min.js').read_text()
model=base64.b64encode(P('RideOS-R4.glb').read_bytes()).decode()
page="""<!doctype html><html lang=fr><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1">
<title>RideOS R4 • Studio</title>
<style>*{box-sizing:border-box}body{margin:0;font:16px system-ui;color:#1c2930;background:#edf1f2}header,footer{padding:18px 5%;display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap}b{font-size:24px;letter-spacing:-1px}small{letter-spacing:2px}model-viewer{height:67vh;width:100%;background:radial-gradient(white,#d7e0e4)}button{font:inherit;background:#1c2930;color:white;padding:10px 16px;border:none;border-radius:30px;cursor:pointer}button:hover{color:#bdfa62}p{max-width:660px;line-height:1.5;font-size:14px}details{padding:12px 5%}pre{white-space:pre-wrap}</style>
<header><b>RideOS / R4</b><small>ÉTUDE DE FORME &nbsp; • &nbsp; 04</small></header>
<model-viewer id="view" camera-controls touch-action="pan-y" shadow-intensity="1.2" exposure="1.05" camera-orbit="35deg 36deg auto" alt="Compteur de vélo graphite" src="data:model/gltf-binary;base64,MODEL"></model-viewer>
<footer><div><button onclick="orbit(0,0)">Face</button> <button onclick="orbit(40,45)">Volume</button> <button onclick="orbit(90,80)">Profil</button> <button onclick="orbit(0,180)">Dos</button></div>
<p>Faites glisser pour tourner, pincez pour zoomer. Les touches vert anis, le cadran couleur et la fixation illustrent l’intention esthétique. La dalle Sharp envisagée est monochrome.</p></footer>
<details><summary>Licence de la visionneuse</summary><pre>Google model-viewer 4.0.0 • a54cc246f70bb9d47c94ddd544a743649793257f
LICENSE_TEXT</pre></details>
<script>function orbit(a,b){document.querySelector('model-viewer').cameraOrbit=a+'deg '+b+'deg auto'}</script>
<script type=module>JAVASCRIPT
</script></html>"""
P('studio.html').write_text(page.replace('LICENSE_TEXT',(pkg/'LICENSE').read_text()).replace('MODEL',model).replace('JAVASCRIPT',js))
