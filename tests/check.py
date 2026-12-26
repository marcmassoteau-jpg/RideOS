from pathlib import Path
import csv
import re
root = Path(__file__).resolve().parents[1]
for page in root.rglob("*.md"):
    if set(page.relative_to(root).parts) & {".venv", ".tools", ".git", "private", "build"}:
        continue
    for link in re.findall(r'\]\(([^)]+)\)',page.read_text()):
        if not link.startswith(('https://','http://','#')):
            assert (page.parent/link.split('#')[0]).is_file(), (page,link)
with (root/'hardware/bom.csv').open() as f:
    rows=list(csv.DictReader(f))
assert rows and all(None not in row and None not in row.values() for row in rows)
for row in rows:
    assert int(row['quantity'])>0
    if row['usd_low']:
        assert 0<=float(row['usd_low'])<=float(row['usd_high'])
print('Local handbook links and BOM structure passed')
