from pathlib import Path
import hashlib
import json
from datetime import datetime, timezone

base = Path('/workspace/scratch/028fc82c1e64')
review = base / 'oct12-all-real-bounded-matrix-complete-review'
candidate = base / 'oct12-all-real-bounded-matrix-route'
destination = base / 'oct12-all-real-bounded-matrix-author-acceptance/direct-review-reception.json'
if destination.exists():
    raise SystemExit('Refuse to replace a prior reception')

def identity(path):
    raw = path.read_bytes()
    return {'bytes': len(raw), 'LF': raw.count(b'\n'), 'CR': raw.count(b'\r'),
            'final_LF': raw.endswith(b'\n'), 'sha256': hashlib.sha256(raw).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(raw)).encode() + b'\0' + raw).hexdigest()}

checks = []
for name, expected in [
    ('review-freeze.json', '91d0cc4b154681cd598e4033967bf34695f46c240c9e2c7bae423c6fb30b19d0'),
    ('complete-independent-review.md', 'e9e4c5a9855c13a14cb8e4e32c2968b11ea3f2afc015da05c5d808e140a85058'),
]:
    measured = identity(review / name)
    checks.append({'kind': 'formal-handoff-pin', 'path': str(review / name),
                   'expected_sha256': expected, 'actual': measured,
                   'differences': [] if measured['sha256'] == expected else ['sha256']})
freeze = json.loads((review / 'review-freeze.json').read_text())
for row in freeze['bound_objects']:
    path = Path(row['path'])
    if not path.is_relative_to(base):
        raise SystemExit('External path outside workspace')
    measured = identity(path)
    differences = [key for key, val in row['identity'].items() if measured.get(key) != val]
    checks.append({'kind': 'original-direct-binding', 'path': str(path),
                   'expected': row['identity'], 'actual': measured, 'differences': differences})
sets = []
expected_review = sorted(freeze['resident_file_names_excluding_freeze'] + ['review-freeze.json'])
expected_candidate = sorted(Path(row['path']).relative_to(candidate).as_posix()
                            for row in freeze['bound_objects'] if Path(row['path']).is_relative_to(candidate))
for root, expected in [(review, expected_review), (candidate, expected_candidate)]:
    actual = sorted(path.relative_to(root).as_posix() for path in root.rglob('*') if path.is_file())
    sets.append({'root': str(root), 'expected': expected, 'actual': actual,
                 'missing': sorted(set(expected) - set(actual)), 'extra': sorted(set(actual) - set(expected))})
failures = sum(bool(row['differences']) for row in checks)
failures += sum(bool(row['missing'] or row['extra']) for row in sets)
result = {'unit': 'Ising 3.3.3', 'actor': '/root', 'role': 'Actual ARB writing author; zero new independent votes',
          'created_utc': datetime.now(timezone.utc).isoformat(), 'checks': checks, 'file_sets': sets,
          'identity_comparisons': len(checks), 'file_set_comparisons': len(sets), 'differences': failures,
          'source_reading_not_inferred_from_hashes': True, 'received_helpers_executed': 0,
          'mathematical_program': False, 'original_problem': 'OPEN'}
if failures:
    print(json.dumps(result, ensure_ascii=False))
    raise SystemExit('Direct reception mismatch')
destination.write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({'created_utc': result['created_utc'], 'identity_comparisons': len(checks),
                  'file_set_comparisons': len(sets), 'differences': failures,
                  'receipt_identity': identity(destination)}, ensure_ascii=False))
