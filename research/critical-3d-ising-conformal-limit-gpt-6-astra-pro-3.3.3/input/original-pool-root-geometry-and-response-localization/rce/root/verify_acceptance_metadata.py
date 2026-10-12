"""Root-authored direct RCE author-response reception; inert bytes and JSON only."""
import datetime
import hashlib
import json
import sys
from pathlib import Path

BASE = Path('/workspace/scratch/028fc82c1e64')
RESPONSE = BASE / 'oct11-main-frontier-audit/rce-review-author-response'
REVIEW = BASE / 'oct11-selected-spin-route/rce-review'
OUT = Path(__file__).resolve().parent
observed = {}
checks = []

def identity(path):
    path = Path(path).resolve()
    data = path.read_bytes()
    data.decode('utf-8')
    value = dict(bytes=len(data), LF=data.count(b'\n'), CR=data.count(b'\r'),
                 final_LF=data.endswith(b'\n'), sha256=hashlib.sha256(data).hexdigest(),
                 git_blob=hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest())
    observed[str(path)] = value
    return value

def read(path):
    identity(path)
    return json.loads(Path(path).read_text(encoding='utf-8'))

def equal(label, actual, expected):
    checks.append(dict(label=label, match=actual == expected))

freeze_path = RESPONSE / 'response-freeze.json'
freeze = read(freeze_path)
equal('received response freeze fixed SHA256', identity(freeze_path)['sha256'],
      'c35ca80207734efc6e30f75f067b92ff07424ceaad9d3fa9533a3dd0133c2e18')
equal('response binding count', len(freeze['bound_objects']), 22)
resident = {str(freeze_path.resolve())}
for index, row in enumerate(freeze['bound_objects']):
    path = Path(row['path']).resolve()
    equal('response direct binding ' + str(index), identity(path), row['identity'])
    if path.is_relative_to(RESPONSE.resolve()):
        resident.add(str(path))
equal('response exact eight-file resident set', sorted(resident),
      sorted(str(path.resolve()) for path in RESPONSE.rglob('*') if path.is_file()))
equal('response resident count', len(resident), 8)
equal('response named resident list', sorted(str((RESPONSE / name).resolve())
                                          for name in freeze['resident_files_including_freeze']), sorted(resident))
equal('response additional independent votes', freeze['additional_independent_votes'], 0)
equal('response original problem', freeze['original_problem'], 'OPEN')
verification = read(RESPONSE / 'reception-verification.json')
review = read(REVIEW / 'review-freeze.json')
equal('author exact copied current review-binding array', verification['review_bound_objects'], review['bound_objects'])
equal('author stated current check count', verification['check_count'], 168)
equal('author actual current check row count', len(verification['checks']), 168)
equal('author current reported flags only', all(row['equal'] is True for row in verification['checks']), True)
equal('author current reported differences', verification['differences'], [])
for key in ('review_freeze', 'main_review'):
    row = verification[key]
    equal('author verification named ' + key, identity(row['path']), row['identity'])
now = datetime.datetime.now(datetime.timezone.utc).isoformat()
failures = [row for row in checks if not row['match']]
report = dict(actor='/root', checked_utc=now,
              scope='All 22 direct response bindings and the exact eight-file response set; exact copied 71-review-binding array, named anchors, and structural inspection of 168 reported flags. No new old-source or descendant guard replay and no semantic reading implied.',
              check_count=len(checks), difference_count=len(failures), differences=failures,
              checks=checks, observed_identities=observed,
              received_helper_execution_import_source_adaptation=0, mathematical_programs=0,
              proof_contributions=0, independent_review_votes_added=0, original_problem='OPEN')
target = OUT / 'acceptance-verification.json'
with target.open('x', encoding='utf-8') as stream:
    json.dump(report, stream, ensure_ascii=False, indent=2)
    stream.write('\n')
print(json.dumps(dict(path=str(target), identity=identity(target), checked_utc=now,
                     checks=len(checks), differences=failures), ensure_ascii=False))
sys.exit(bool(failures))
