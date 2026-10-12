from pathlib import Path
import hashlib
import json
from datetime import datetime, timezone

ROOT = Path('/workspace/scratch/028fc82c1e64')
PACK = ROOT / 'oct12-actual-posterior-complete-review'
OUT = ROOT / 'oct12-actual-posterior-root-intake/direct-review-reception.json'
checks = []

def ident(path):
    raw = path.read_bytes()
    raw.decode('utf-8')
    return {'bytes': len(raw), 'LF': raw.count(b'\n'), 'CR': raw.count(b'\r'),
            'final_LF': raw.endswith(b'\n'), 'sha256': hashlib.sha256(raw).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(raw)).encode() + b'\0' + raw).hexdigest()}

def check(path, supplied, label):
    actual = ident(path)
    aliases = {'LF': 'lf', 'CR': 'cr', 'final_LF': 'final_lf'}
    expected = {k: supplied[k] if k in supplied else supplied[aliases[k]]
                for k in actual if k in supplied or k in aliases and aliases[k] in supplied}
    if set(actual) != set(expected):
        raise ValueError('Incomplete supplied identity: ' + label)
    differences = {k: [expected[k], actual[k]] for k in actual if actual[k] != expected[k]}
    checks.append({'label': label, 'path': str(path), 'expected': expected,
                   'actual': actual, 'differences': differences})
    if differences:
        raise ValueError('Mismatch: ' + label)

freeze_path = PACK / 'review-freeze.json'
check(freeze_path, {'bytes': 31475, 'LF': 874, 'CR': 0, 'final_LF': True,
      'sha256': '7e4a1936fabc1423bdb04eda8693aadd44bc9efc090a539c78060228117132e9',
      'git_blob': '23807fdd7d8e8ffbdfc1b2cbfad635e7bebd589a'}, 'Supplied APQ review freeze')
freeze = json.loads(freeze_path.read_text(encoding='utf-8'))
for row in freeze['members']:
    check(Path(row['path']), row, 'Review member: ' + Path(row['path']).name)
for row in freeze['external_actual_bindings']:
    actual = row['actual']
    check(Path(actual['path']), actual, row['role'] + ': ' + actual['path'])
expected_set = sorted([str(Path(r['path']).relative_to(PACK)) for r in freeze['members']] + ['review-freeze.json'])
actual_set = sorted(str(p.relative_to(PACK)) for p in PACK.rglob('*') if p.is_file())
if expected_set != actual_set:
    raise ValueError('Review frozen membership differs')
receipt = {'actor': '/root', 'created_utc': datetime.now(timezone.utc).isoformat(),
           'metadata_only': True, 'mathematical_programs': 0, 'received_helpers_executed': 0,
           'new_review_votes': 0, 'checks': checks, 'identity_checks': len(checks),
           'file_sets': [{'packet': str(PACK), 'expected': expected_set, 'actual': actual_set, 'equal': True}],
           'file_set_checks': 1, 'differences': 0}
if OUT.exists():
    raise FileExistsError(OUT)
OUT.write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print(json.dumps({'receipt': str(OUT), 'identity': ident(OUT), 'identity_checks': len(checks),
                  'file_set_checks': 1, 'differences': 0, 'created_utc': receipt['created_utc']}))
