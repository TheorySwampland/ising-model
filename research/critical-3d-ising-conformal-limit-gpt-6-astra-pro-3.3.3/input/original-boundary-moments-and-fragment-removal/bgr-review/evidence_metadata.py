"""Fresh finite identities for two personally read old role ledgers; no mathematics."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import sys

BASE = Path('/workspace/scratch/028fc82c1e64')
OUT = BASE / 'oct13-boundary-fragment-complete-review'
PATHS = [
    BASE / 'oct12-conditional-color-complete-review/source-reading-and-contributions.md',
    BASE / 'oct12-all-real-matrix-wmj-source-preparation/source-reading-and-role-ledger.json',
]

def identity(path):
    assert path.resolve().is_relative_to(BASE)
    raw = path.read_bytes()
    return {'bytes':len(raw),'LF':raw.count(b'\n'),'CR':raw.count(b'\r'),
            'final_LF':raw.endswith(b'\n'),'sha256':hashlib.sha256(raw).hexdigest(),
            'git_blob':hashlib.sha1(b'blob '+str(len(raw)).encode('ascii')+b'\0'+raw).hexdigest()}

rows = [{'path':str(p),'identity':identity(p)} for p in PATHS]
target = OUT / 'supplemental-reading-evidence.json'
if sys.argv[1] == 'capture':
    with target.open('x',encoding='utf-8',newline='\n') as handle:
        json.dump({'UTC':datetime.now(timezone.utc).isoformat(),'actor':'/root/blc_adoption_recovery',
                   'scope':'Two old own reading-role ledgers, freshly read whole; no mathematical execution.',
                   'bound_objects':rows},handle,ensure_ascii=False,indent=2)
        handle.write('\n')
elif sys.argv[1] == 'check':
    assert json.loads(target.read_text(encoding='utf-8'))['bound_objects'] == rows
else:
    raise ValueError(sys.argv[1])
print(json.dumps({'UTC':datetime.now(timezone.utc).isoformat(),'mode':sys.argv[1],
                  'objects':len(rows),'differences':0,'receipt':identity(target)}))
