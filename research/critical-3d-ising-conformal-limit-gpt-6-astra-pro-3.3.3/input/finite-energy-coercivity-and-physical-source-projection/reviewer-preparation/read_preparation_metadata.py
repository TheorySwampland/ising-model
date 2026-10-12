"""Self-written complete-field display of only this preparation's JSON metadata."""
from pathlib import Path
import json
import sys

ROOT = Path('/workspace/scratch/028fc82c1e64/oct11-selected-spin-route/fep-review-preparation')
ALLOWED = {'locator-and-object-verification.json', 'personal-evidence-verification.json', 'additional-source-verification.json',
           'source-reading-specification.json', 'source-reading-records.json', 'preparation-freeze.json',
           'final-object-verification.json'}
name, section = sys.argv[1:3]
assert name in ALLOWED
data = json.loads((ROOT / name).read_text(encoding='utf-8'))
if section == 'header':
    print(json.dumps({key: value for key, value in data.items() if not isinstance(value, list)}, ensure_ascii=False))
else:
    rows = data[section]
    assert isinstance(rows, list)
    start, stop = map(int, sys.argv[3:5])
    for index in range(start, min(stop, len(rows))):
        print(json.dumps({'index': index, 'record': rows[index]}, ensure_ascii=False, separators=(',', ':')))
    print(json.dumps({'section': section, 'start': start, 'stop': min(stop, len(rows)), 'total': len(rows)}))
