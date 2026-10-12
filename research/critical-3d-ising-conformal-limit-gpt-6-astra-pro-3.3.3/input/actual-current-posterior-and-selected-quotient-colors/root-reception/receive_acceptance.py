from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

ROOT = Path('/workspace/scratch/028fc82c1e64')
PACK = ROOT / 'oct12-actual-posterior-author-acceptance'
OUT = ROOT / 'oct12-actual-posterior-root-intake/direct-author-acceptance-reception.json'
checks = []
sets = []
joins = []

def identity(path):
    raw = path.read_bytes()
    raw.decode('utf-8')
    return {'bytes': len(raw), 'LF': raw.count(b'\n'), 'CR': raw.count(b'\r'),
            'final_LF': raw.endswith(b'\n'), 'sha256': hashlib.sha256(raw).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(raw)).encode() + b'\0' + raw).hexdigest()}

def normalize(row):
    aliases = {'LF': 'lf', 'CR': 'cr', 'final_LF': 'final_lf'}
    return {k: row[k] if k in row else row[aliases[k]]
            for k in ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')}

def check(path, row, label):
    expected = normalize(row)
    actual = identity(path)
    differences = {k: [expected[k], actual[k]] for k in expected if expected[k] != actual[k]}
    checks.append({'path': str(path), 'label': label, 'expected': expected,
                   'actual': actual, 'differences': differences})
    if differences:
        raise ValueError('Mismatch: ' + label)

def fileset(folder, freeze_name, document):
    expected = sorted([str(Path(x['path']).relative_to(folder)) for x in document['members']] + [freeze_name])
    actual = sorted(str(x.relative_to(folder)) for x in folder.rglob('*') if x.is_file())
    sets.append({'packet': str(folder), 'expected': expected, 'actual': actual, 'equal': expected == actual})
    if expected != actual:
        raise ValueError('File set mismatch: ' + str(folder))

freeze_path = PACK / 'author-acceptance-freeze.json'
check(freeze_path, {'bytes': 3059, 'LF': 79, 'CR': 0, 'final_LF': True,
      'sha256': '29ed30e30d2ba9480a27877748f01fdaf81090a22c244ca0ddac8fcb689f9bd5',
      'git_blob': '1ec0753e6453fba88810873558bd7cbc096ed3cf'}, 'Supplied actual author acceptance freeze')
freeze = json.loads(freeze_path.read_bytes())
for item in freeze['members']:
    check(Path(item['path']), item, 'Acceptance member: ' + Path(item['path']).name)
catalog = json.loads((PACK / 'received-identities.json').read_bytes())
by_path = {}
for row in catalog['objects']:
    item = row['identity']
    path = Path(item['path'])
    if str(path) in by_path:
        raise ValueError('Duplicate received path')
    by_path[str(path)] = normalize(item)
    check(path, item, row['role'])
assert len(by_path) == catalog['object_count'] == 70
candidate_dir = ROOT / 'oct12-post-wmj-original-response-floor'
candidate = json.loads((candidate_dir / 'candidate-freeze.json').read_bytes())
for row in candidate['members'] + candidate['external_bindings']:
    expected = normalize(row)
    actual = by_path[row['path']]
    if expected != actual:
        raise ValueError('Candidate binding join differs: ' + row['path'])
    joins.append({'path': row['path'], 'equal': True})
assert len(joins) == 48
fileset(PACK, 'author-acceptance-freeze.json', freeze)
fileset(candidate_dir, 'candidate-freeze.json', candidate)
review_dir = ROOT / 'oct12-actual-posterior-complete-review'
fileset(review_dir, 'review-freeze.json', json.loads((review_dir / 'review-freeze.json').read_bytes()))
receipt = {'actor': '/root', 'created_utc': datetime.now(timezone.utc).isoformat(),
           'metadata_only': True, 'new_review_votes': 0, 'mathematical_programs': 0,
           'received_helpers_executed': 0, 'checks': checks, 'identity_checks': len(checks),
           'candidate_binding_joins': joins, 'candidate_binding_join_count': len(joins),
           'file_sets': sets, 'file_set_checks': len(sets), 'differences': 0}
if OUT.exists():
    raise FileExistsError(OUT)
OUT.write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print(json.dumps({'receipt': str(OUT), 'identity': identity(OUT),
                  'identity_checks': len(checks), 'candidate_binding_joins': len(joins),
                  'file_sets': len(sets), 'differences': 0, 'created_utc': receipt['created_utc']}))
