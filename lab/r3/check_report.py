from pathlib import Path
import shutil
from playwright.sync_api import sync_playwright
root=Path(__file__).parent
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=shutil.which('chromium'))
    p=browser.new_page()
    p.set_content((root/'rapport.html').read_text())
    assert '9.19 h' in p.inner_text('#energy')
    p.fill('#cap','3000')
    assert '18.38 h' in p.inner_text('#energy')
    p.fill('#extra','140')
    assert '9.19 h' in p.inner_text('#energy')
    p.fill('#cap','1500')
    p.fill('#extra','0')
    if p.locator("#frame").count():
        p.fill("#frame","2")
        assert "— km/h" in p.inner_text("#display")
        p.fill("#frame","4")
        assert "— tr/min" in p.inner_text("#display")
        p.fill("#frame","6")
        assert "20 m" in p.inner_text("#display")
    p.pdf(path=str(root/'rapport.pdf'),format='A4',print_background=True,margin={'top':'10mm','bottom':'10mm'})
    browser.close()
