"""Root-authored exact text-link reversal and identity check; source data only."""
from pathlib import Path
import datetime
import hashlib
import json

ROOT = Path('/workspace/scratch/028fc82c1e64')
HERE = ROOT / 'oct12-p70-root-intake'
SPEC = ROOT / 'oct12-p70-source-recovery/metadata/literal-mapping-verification.json'

def identity(b):
    b.decode('utf-8')
    return dict(bytes=len(b), LF=b.count(b'\n'), CR=b.count(b'\r'),
                final_LF=b.endswith(b'\n'), sha256=hashlib.sha256(b).hexdigest(),
                git_blob=hashlib.sha1(b'blob ' + str(len(b)).encode() + b'\0' + b).hexdigest())

spec = json.loads(SPEC.read_bytes().decode('utf-8'))
rows = []
for row in spec:
    b = Path(row['canonical_path']).read_bytes()
    raw = b.decode('utf-8')
    counts = []
    for m in reversed(row['literal_mappings']):
        counts.append(raw.count(m['new']) == m['occurrences'])
        raw = raw.replace(m['new'], m['old'])
    forward = raw
    for m in row['literal_mappings']:
        counts.append(forward.count(m['old']) == m['occurrences'])
        forward = forward.replace(m['old'], m['new'])
    rows.append(dict(path=row['canonical_path'], raw_locator=row['raw_locator'],
                     canonical_identity_equal=identity(b) == row['canonical_identity'],
                     recovered_raw_identity_equal=identity(raw.encode('utf-8')) == row['raw_identity'],
                     exact_forward_equal=forward.encode('utf-8') == b,
                     literal_occurrence_checks=counts))
bad = [r for r in rows if not all([r['canonical_identity_equal'], r['recovered_raw_identity_equal'],
                                  r['exact_forward_equal']] + r['literal_occurrence_checks'])]
out = dict(actor='/root', checked_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
           source_spec_identity=identity(SPEC.read_bytes()), pair_count=len(rows), rows=rows,
           differences=bad, scope='Exact UTF-8 text and the declared literal link migrations only; no mathematical program or source helper execution.')
path = HERE / 'direct-literal-mapping-reception.json'
with path.open('x', encoding='utf-8', newline='') as f:
    f.write(json.dumps(out, ensure_ascii=False, indent=2) + '\n')
print(json.dumps(dict(path=str(path), identity=identity(path.read_bytes()), pairs=len(rows), differences=len(bad))))
if bad:
    raise SystemExit(1)
