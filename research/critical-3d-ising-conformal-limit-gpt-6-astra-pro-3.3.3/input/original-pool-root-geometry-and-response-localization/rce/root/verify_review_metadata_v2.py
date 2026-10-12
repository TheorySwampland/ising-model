"""Root-owned v2 metadata: preserve credited tag suffixes and the failed v1 report."""
import datetime
import hashlib
import json
import re
import sys
from pathlib import Path

BASE = Path('/workspace/scratch/028fc82c1e64')
REVIEW = BASE / 'oct11-selected-spin-route/rce-review'
AUTHOR = BASE / 'oct11-main-frontier-audit/post-cmu-positive-pool-response-route'
PREP = BASE / 'oct11-selected-spin-route/rce-review-preparation'
OUT = Path(__file__).resolve().parent
KEYS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')
checks, observed = [], {}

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

def check(label, actual, expected):
    checks.append(dict(label=label, match=actual == expected))

def raw_bindings(value):
    return next(value[key] for key in ('bound_objects', 'bound_files', 'bindings') if key in value)

def normalize(folder, row):
    path = Path(row['path'])
    if not path.is_absolute():
        path = folder / path
    raw = row.get('identity', row)
    return dict(path=str(path.resolve()), identity={key:raw[key] for key in KEYS if key in raw})

def current_guard(folder, filename, expected_sha, expected_count, file_count):
    path = folder / filename
    check(filename + ': exact freeze', identity(path)['sha256'], expected_sha)
    value = read(path)
    rows = [normalize(folder, row) for row in raw_bindings(value)]
    check(filename + ': binding count', len(rows), expected_count)
    resident = {str(path)}
    for index, row in enumerate(rows):
        current = identity(row['path'])
        check(filename + ': binding ' + str(index), {key:current[key] for key in row['identity']}, row['identity'])
        if Path(row['path']).is_relative_to(folder):
            resident.add(row['path'])
    check(filename + ': resident count', len(resident), file_count)
    check(filename + ': exact file set', sorted(str(item) for item in folder.rglob('*') if item.is_file()), sorted(resident))
    return value

def member_check(label, path, expected, authority):
    authority_path = Path(authority)
    rows = [normalize(authority_path.parent, row) for row in raw_bindings(read(authority_path))]
    found = [row for row in rows if row['path'] == str(Path(path).resolve())]
    check(label + ': unique selected member', len(found), 1)
    if found:
        record = found[0]['identity']
        check(label + ': selected original identity fields', record, {key:expected[key] for key in record})

freeze = current_guard(REVIEW, 'review-freeze.json',
                       '46acc61b46cc65403dff8afa495721f435c3b7efd0b9977ae06fd4a4ac37e77f', 71, 11)
candidate = current_guard(AUTHOR, 'candidate-freeze.json',
                          '41b7e29f91685198720d0b4a74dd2bcd5bfd2c183a7b13f1ce11dc56f92e47fd', 50, 15)
report = read(REVIEW / 'candidate-and-source-verification.json')
check('report count', report['check_count'], 121)
check('report flag structure', len(report['checks']) == 121 and all(row['equal'] is True for row in report['checks']), True)
check('report remains pre-verdict metadata', report['verdict'], None)
check('source join count', len(report['source_joins']), 26)
for row in report['source_joins']:
    check(row['id'] + ': current source', identity(row['path']), row['identity'])
    member_check(row['id'], row['path'], row['identity'], row['old_authority'])
check('personal evidence count', len(report['own_preparation_evidence']), 9)
for index, row in enumerate(report['own_preparation_evidence']):
    check('personal evidence ' + str(index), identity(row['path']), row['identity'])
    member_check('personal evidence ' + str(index), row['path'], row['identity'], PREP / 'preparation-freeze.json')
for index, row in enumerate(report['author_evidence_joins']):
    check('old author evidence ' + str(index), identity(row['path']), row['identity'])
    member_check('old author evidence ' + str(index), row['path'], row['identity'], row['authority'])
check('full current review identity', identity(freeze['main_review_path']), freeze['main_review_identity'])
for field in ('mandatory_changes', 'blockers', 'unresolved_objections', 'candidate_repairs_by_reviewer'):
    check(field, freeze[field], 0)
check('one nonauthor vote', freeze['complete_new_nonauthor_votes'], 1)
check('scope verdict', freeze['verdict'], 'PASS within stated scope')
check('preseal report structure', len(freeze['preseal_verification']['checks']), freeze['preseal_verification']['check_count'])
main = (AUTHOR / 'root-cardinality-and-exponential-fee-response-obstructions.md').read_text(encoding='utf-8')
coverage = (REVIEW / 'formula-and-request-coverage.md').read_text(encoding='utf-8')
requests = (AUTHOR / 'complete-independent-review-request.md').read_text(encoding='utf-8')
labels = re.findall(r'\\tag\{(RCE[0-9]+)(?:,[^}]*)?\}', main)
check('23 exact main formula labels', labels, ['RCE' + str(i) for i in range(1, 24)])
check('23 coverage sections', re.findall(r'^### (RCE[0-9]+) ', coverage, re.M), labels)
questions = re.findall(r'^([0-9]+)\. (.*)$', requests, re.M)
check('10 original request labels', [x[0] for x in questions], [str(i) for i in range(1, 11)])
for number, text in questions:
    check('request exact quote ' + number, '> ' + text in coverage, True)
now = datetime.datetime.now(datetime.timezone.utc).isoformat()
failures = [row for row in checks if not row['match']]
output = dict(actor='/root', checked_utc=now, scope='Current review/candidate direct identities and selected old member relations only; neither mathematical checking by program nor deep ancestor replay.',
              checks=checks, check_count=len(checks), difference_count=len(failures), differences=failures,
              observed_identities=observed, mathematical_programs=0, received_helper_execution=0,
              root_new_independent_votes=0, original_problem='OPEN')
path = OUT / 'review-reception-verification-v2.json'
with path.open('x', encoding='utf-8') as stream:
    json.dump(output, stream, ensure_ascii=False, indent=2)
    stream.write('\n')
print(json.dumps(dict(path=str(path), identity=identity(path), checked_utc=now,
                     checks=len(checks), differences=failures), ensure_ascii=False))
sys.exit(bool(failures))
