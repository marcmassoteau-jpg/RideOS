from pathlib import Path
import shutil
from playwright.sync_api import sync_playwright
root=Path(__file__).parent
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=shutil.which('chromium'))
    page=b.new_page()
    page.set_content((root/'R5.html').read_text())
    def budget():
        return ''.join(page.inner_text('#price').split())
    assert '292€à616€' in budget(),budget()
    page.select_option('#qty','100')
    assert '13800€à26520€' in budget(),budget()
    page.fill('#reserve','0')
    assert '11500€à22100€' in budget()
    assert page.evaluate('Array.from(document.images).every(x=>x.naturalWidth>0)')
    b.close()
