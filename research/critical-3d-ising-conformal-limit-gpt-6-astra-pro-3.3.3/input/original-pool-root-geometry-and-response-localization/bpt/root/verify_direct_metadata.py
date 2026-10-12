"""Root-owned inert-byte and direct JSON relations; no mathematical execution."""
import datetime
import hashlib
import json
import sys
from pathlib import Path

BASE = Path('/workspace/scratch/028fc82c1e64')
AUTHOR = BASE / 'oct11-main-frontier-audit/post-rce-parity-connectivity-response-route'
PREP = BASE / 'oct11-source-response-route/bpt-review-preparation'
OUT = Path(__file__).resolve().parent
KEYS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')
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

def six(value):
    return {key: value[key] for key in KEYS}

def bindings(value):
    found = [value[key] for key in ('bound_objects', 'bound_files', 'bindings') if key in value]
    if len(found) != 1:
        raise ValueError('Ambiguous binding schema')
    return found[0]

def guard(folder, filename, expected_sha, count, resident):
    path = folder / filename
    equal(filename + ' SHA256', identity(path)['sha256'], expected_sha)
    value = read(path)
    rows = bindings(value)
    equal(filename + ' binding count', len(rows), count)
    expected_files = {str(path.resolve())}
    for index, row in enumerate(rows):
        source = Path(row['path'])
        if not source.is_absolute():
            source = folder / source
        equal(filename + ' binding ' + str(index), identity(source), six(row))
        if source.resolve().is_relative_to(folder.resolve()):
            expected_files.add(str(source.resolve()))
    actual_files = {str(item.resolve()) for item in folder.rglob('*') if item.is_file()}
    equal(filename + ' resident count', len(expected_files), resident)
    equal(filename + ' exact resident file set', sorted(actual_files), sorted(expected_files))
    return value

def canonical(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False,
                                    separators=(',', ':')).encode()).hexdigest()

candidate = guard(AUTHOR, 'candidate-freeze.json',
                  '291e2a6740e7a19394c75d52cdd665e42bca3e0ebdcd169c3308a8069ab4db2c', 39, 30)
preparation = guard(PREP, 'preparation-freeze.json',
                    'f61e109263381f9898daa08c5a5af00738cfb34faf2b84bedc31f1029e2d3726', 61, 31)
locator = read(AUTHOR / 'old-source-locators.json')
scope = read(PREP / 'source-scope.json')
register = read(AUTHOR / 'source-reading-register.json')
equal('copied pure old locator exact', (AUTHOR / 'old-source-locators.json').read_bytes(),
      (PREP / 'old-source-locators.json').read_bytes())
old = {row['id']: row for row in locator['source_objects']}
scoped = {row['id']: row for row in scope['records']}
registered = {row['id']: row for row in register['source_objects']}
equal('20 locator, preparation and author source ids', sorted(old), sorted(scoped))
equal('20 author register source ids', sorted(old), sorted(registered))
equal('source count', len(old), 20)
for sid, row in old.items():
    current = scoped[sid]
    equal(sid + ' actual original identity', identity(row['absolute_path']), six(row))
    equal(sid + ' source scope identity', current['identity'], six(row))
    equal(sid + ' exact path', current['original_path'], row['absolute_path'])
    equal(sid + ' unchanged requirement', current['reading_requirement'], row['reading_requirement'])
    equal(sid + ' unchanged handed locator', current['handed_locator'], row['locator'])
    equal(sid + ' author source identity', six(registered[sid]), six(row))
    equal(sid + ' reported reading requirement met', current['reading_requirement_met'], True)
    if current['current_exact_copy']:
        equal(sid + ' direct copy', identity(current['current_exact_copy']), six(row))
    relation = current['direct_old_authority_relation']
    if relation:
        authority = read(relation['authority'])
        actual = bindings(authority)[relation['member_index_zero_based']]
        equal(sid + ' exact recorded old member', actual, relation['member_record'])
for row in scope['handed_identity_anchors']:
    equal(row['id'] + ' old anchor identity', identity(row['path']), row['identity'])
personal = read(PREP / 'personal-reading-projection.json')
for row in personal['records']:
    old_scope = read(row['scope_path'])
    exact = row['exact_personal_record']
    found = [item for value in old_scope.values() if isinstance(value, list)
             for item in value if isinstance(item, dict) and item == exact]
    equal(row['source_id'] + ' exact old personal record occurrences', len(found), 1)
    equal(row['source_id'] + ' old canonical record hash', canonical(exact), row['record_canonical_sha256'])
    equal(row['source_id'] + ' old own copy identity', identity(row['personal_copy_path']), row['copy_identity'])
for row in personal['anchors']:
    equal(row['family'] + ' personal scope identity', identity(row['scope_path']), row['scope_identity'])
    equal(row['family'] + ' personal freeze identity', identity(row['freeze_path']), row['freeze_identity'])
verification = read(PREP / 'final-verification.json')
equal('source verification stated count', len(verification['checks']), verification['check_count'])
equal('source verification direct flags only', all(row['equal'] is True for row in verification['checks']), True)
equal('preparation candidate contact', scope['BPT_candidate_contact'], False)
equal('preparation verdict', scope['BPT_verdict'], None)
equal('preparation votes', scope['new_BPT_votes'], 0)
now = datetime.datetime.now(datetime.timezone.utc).isoformat()
failures = [row for row in checks if not row['match']]
report = dict(actor='/root', checked_utc=now, scope='Current direct inert identities and exact selected metadata relations; no deep ancestor replay or semantic reading implied.',
              check_count=len(checks), difference_count=len(failures), differences=failures,
              checks=checks, observed_identities=observed, received_helper_execution=False,
              mathematical_program=False, inherited_votes=0, original_problem='OPEN')
target = OUT / 'direct-reception-verification.json'
with target.open('x', encoding='utf-8') as stream:
    json.dump(report, stream, ensure_ascii=False, indent=2)
    stream.write('\n')
print(json.dumps(dict(path=str(target), identity=identity(target), checks=len(checks),
                     differences=failures, checked_utc=now), ensure_ascii=False))
sys.exit(bool(failures))
