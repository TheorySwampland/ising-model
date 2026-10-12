from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

OUT = Path('/workspace/scratch/028fc82c1e64/oct11-selected-spin-route/lqp-review')
CAND = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/lq-original-pool-prediction-route')
PREP = Path('/workspace/scratch/028fc82c1e64/oct11-selected-spin-route/lq-pool-review-preparation')
FIELDS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')


def ident(path):
    b = Path(path).read_bytes()
    return dict(bytes=len(b), LF=b.count(b'\n'), CR=b.count(b'\r'),
                final_LF=b.endswith(b'\n'), sha256=hashlib.sha256(b).hexdigest(),
                git_blob=hashlib.sha1(b'blob ' + str(len(b)).encode() + b'\0' + b).hexdigest())


def read(path):
    return json.loads(Path(path).read_text())


checks = []
guards = {}


def check(path, expected, group):
    path = Path(path)
    actual = ident(path)
    equal = all(actual[k] == v for k, v in expected.items() if k in FIELDS)
    checks.append(dict(group=group, path=str(path), equal=equal))
    guards[str(path)] = actual


check(CAND / 'candidate-freeze.json', dict(bytes=23444, LF=634,
      sha256='3984837b559599836ad6e3d0f7c974eb850507979ac9f1769411be5e1dc05eda',
      git_blob='519b22e9497287e5086e99c6df99d26385c85685'), 'candidate_freeze')
check(PREP / 'preparation-freeze.json', dict(bytes=25288, LF=633,
      sha256='70af141a51bea6059b2888ff3d6bc82f9c8385a3534b26b94e8116b1ef49a6ae',
      git_blob='2d6b29a8043aaddee8242b30d53f96e122f1e2d1'), 'own_preparation_freeze')
cand = read(CAND / 'candidate-freeze.json')
prep = read(PREP / 'preparation-freeze.json')
for r in cand['bound_files']:
    check(r['path'], r, 'candidate_binding')
for r in prep['bound_objects']:
    path = Path(r['path'])
    check(path if path.is_absolute() else PREP / path, r, 'own_preparation_binding')
candidate_files = sorted(str(p) for p in CAND.rglob('*') if p.is_file())
expected_cand = sorted([r['path'] for r in cand['bound_files'] if r['location'] == 'resident'] + [str(CAND / 'candidate-freeze.json')])
prep_files = sorted(str(p.relative_to(PREP)) for p in PREP.rglob('*') if p.is_file())
checks.append(dict(group='candidate_fileset', equal=candidate_files == expected_cand,
                   actual_count=len(candidate_files), expected_count=len(expected_cand)))
checks.append(dict(group='preparation_fileset', equal=prep_files == prep['resident_files_including_this_freeze'],
                   actual_count=len(prep_files), expected_count=len(prep['resident_files_including_this_freeze'])))
result = dict(actor='/root/selected_spin_route', checked_utc=datetime.now(timezone.utc).isoformat(),
              purpose='Initial own identity guard, not inherited verification or mathematical testing',
              checks=checks, guarded_objects=[dict(path=p, identity=i) for p, i in sorted(guards.items())],
              summary=dict(check_count=len(checks), differences=sum(not r['equal'] for r in checks),
                           unique_guarded_objects=len(guards), new_candidate_verdict=None,
                           received_helpers_executed=0, mathematical_programs=0))
with (OUT / 'initial-identity-verification.json').open('x') as f:
    json.dump(result, f, ensure_ascii=False, indent=2)
    f.write('\n')
print(json.dumps(result['summary'], indent=2))
if result['summary']['differences']:
    print(json.dumps([r for r in checks if not r['equal']], indent=2))
    raise SystemExit(1)
