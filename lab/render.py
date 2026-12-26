from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 q=b.new_page(viewport={'width':1200,'height':880})
 q.on('pageerror',lambda er: print(er))
 q.set_content(Path('index.html').read_text())
 q.screenshot(path='lab.png')
 for name,button in [('vue','Perspective'),('pieces','Éclaté'),('face','Face')]:
  q.get_by_text(button,exact=True).click(timeout=2000);q.locator('canvas').screenshot(path=name+'.png')
 q.click('#go',timeout=2000);q.wait_for_timeout(550);assert q.evaluate('km>0')
 q.click('#gps');q.wait_for_timeout(400);assert q.evaluate('lost')
 q.get_by_text('Remise à zéro').click();assert q.evaluate('km===0&&!run')
 b.close()
