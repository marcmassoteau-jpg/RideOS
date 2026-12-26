"""Exercise the V2 distribution without needing a web server."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import json, shutil
root=Path(__file__).resolve().parent
out=root/'evidence'
out.mkdir(exist_ok=True)
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=shutil.which('chromium'))
    for width,height in [(1366,900),(390,844)]:
        page=browser.new_page(viewport=dict(width=width,height=height),has_touch=width<500)
        page.set_default_timeout(4000)
        errors=[]
        page.on('pageerror',lambda e:errors.append(str(e)))
        page.set_content((root/'index.html').read_text())
        assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
        page.click('#go')
        page.wait_for_function('km>0')
        page.click('#gps')
        dist=page.evaluate('km')
        page.wait_for_timeout(550)
        assert page.evaluate('km')==dist
        page.click('#gps')
        page.wait_for_function('km>'+str(dist))
        page.click('#go')
        page.get_by_text('Éclaté',exact=True).click()
        page.screenshot(path=out/f'v2-{width}.png',full_page=True)
        page.get_by_text('Face',exact=True).click()
        page.get_by_text('Changer de page',exact=True).click()
        page.get_by_text('Remise à zéro',exact=True).click()
        assert page.evaluate('page===1&&km===0&&sec===0&&!run')
        for button in page.locator('#pins button').all(): button.click()
        with page.expect_download() as d:
            page.get_by_text('Exporter le rapport JSON').click()
        report=json.loads(d.value.path().read_text())
        assert report['session']==dict(count=3,page=1,radio=False)
        assert len(report['tests'])==7 and all(t['ok'] for t in report['tests'])
        assert not errors,errors
        print(browser.version,width,'OK')
    browser.close()
