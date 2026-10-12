from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

# This actor's fresh byte/JSON intake. It never executes or imports received code.
BASE = Path('/workspace/scratch/028fc82c1e64')
AUTHOR = BASE / 'oct11-main-frontier-audit/post-rce-parity-connectivity-response-route'
OUT = BASE / 'oct11-source-response-route/bpt-review'
PREP = BASE / 'oct11-source-response-route/bpt-review-preparation'
FIELDS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))

def identity(path):
    raw = path.read_bytes()
    raw.decode('utf-8')
    return dict(bytes=len(raw), LF=raw.count(b'\n'), CR=raw.count(b'\r'), final_LF=raw.endswith(b'\n'),
                sha256=hashlib.sha256(raw).hexdigest(),
                git_blob=hashlib.sha1(b'blob ' + str(len(raw)).encode() + b'\0' + raw).hexdigest())

def fields(row):
    value = row.get('identity', row)
    return {key: value[key] for key in FIELDS}

def canonical(value):
    raw = json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode('utf-8')
    return hashlib.sha256(raw).hexdigest()

def write_new(path, value):
    with path.open('x', encoding='utf-8') as stream:
        stream.write(json.dumps(value, ensure_ascii=False, indent=2) + '\n')

checks = []
def check(kind, label, actual, expected):
    row = dict(kind=kind, label=label, equal=actual == expected)
    if actual != expected:
        row.update(actual=actual, expected=expected)
    checks.append(row)

freeze_path = AUTHOR / 'candidate-freeze.json'
frozen = read(freeze_path)
check('formal-manifest-SHA', str(freeze_path), identity(freeze_path)['sha256'], '291e2a6740e7a19394c75d52cdd665e42bca3e0ebdcd169c3308a8069ab4db2c')
check('bound-count', 'author direct objects', len(frozen['bound_objects']), 39)
main = AUTHOR / 'bridge-conditioning-and-exponential-tails-of-original-path-roots.md'
check('formal-main-SHA', str(main), identity(main)['sha256'], '28d02076cbe0e32aaccfeef87c8d0be01bc3703fa4bc21dc804597b68b695b75')
for row in frozen['bound_objects']:
    check('author-direct-binding', row['path'], identity(Path(row['path'])), fields(row))
resident = [Path(r['path']) for r in frozen['bound_objects'] if Path(r['path']).is_relative_to(AUTHOR)]
check('author-resident-bound', 'manifest count', len(resident), frozen['resident_bound'])
actual_files = sorted(str(p) for p in AUTHOR.rglob('*') if p.is_file())
check('author-resident-set', 'including candidate manifest', actual_files, sorted([str(p) for p in resident] + [str(freeze_path)]))

prep_freeze = read(PREP / 'preparation-freeze.json')
check('prior-preparation-freeze-SHA', 'own prior before candidate', identity(PREP / 'preparation-freeze.json')['sha256'], 'f61e109263381f9898daa08c5a5af00738cfb34faf2b84bedc31f1029e2d3726')
prep_scope = read(PREP / 'source-scope.json')
member_index, member = next((i, r) for i, r in enumerate(prep_freeze['bound_objects']) if r['path'] == str(PREP / 'source-scope.json'))
check('prior-scope-direct-member', 'own20 precise records', identity(PREP / 'source-scope.json'), fields(member))
author_by_path = {r['path']: r for r in frozen['bound_objects']}
projections = []
for index, row in enumerate(prep_scope['records']):
    check('own-source-candidate-join', row['id'], fields(author_by_path[row['original_path']]), row['identity'])
    projections.append({'id': row['id'], 'own_scope_path': str(PREP / 'source-scope.json'),
                        'own_record_index_zero_based': index, 'canonical_sha256': canonical(row),
                        'exact_own_record': row, 'new_body_read_or_source_vote_inferred': False})
differences = [r for r in checks if not r['equal']]
if differences:
    raise RuntimeError(json.dumps(differences, ensure_ascii=False, indent=2))

target = OUT / 'received-author'
target.mkdir(exist_ok=False)
copies = []
for path in resident + [freeze_path]:
    dest = target / path.relative_to(AUTHOR)
    dest.parent.mkdir(parents=True, exist_ok=True)
    with dest.open('xb') as stream:
        stream.write(path.read_bytes())
    check('received-exact-copy', str(dest), identity(dest), identity(path))
    copies.append({'original_path': str(path), 'copy_path': str(dest), 'identity': identity(dest)})
time = datetime.now(timezone.utc).isoformat()
projection = {'actor': '/root/source_response_route', 'created_utc': time,
              'kind': 'Own20 exact pre-candidate source records; no other actor inheritance',
              'prior_freeze': {'path': str(PREP / 'preparation-freeze.json'), 'identity': identity(PREP / 'preparation-freeze.json')},
              'scope_path': str(PREP / 'source-scope.json'), 'scope_identity': identity(PREP / 'source-scope.json'),
              'scope_member_index_zero_based': member_index, 'records': projections,
              'source_content_status': 'Precise old scopes reused; no new body reading inferred from copies or hashes',
              'deep_guards_replayed': False}
write_new(OUT / 'prior-source-reading.json', projection)
receipt = {'actor': '/root/source_response_route', 'created_utc': time,
           'manifest': {'path': str(freeze_path), 'identity': identity(freeze_path)},
           'main': {'path': str(main), 'identity': identity(main)},
           'author_binding_count': 39, 'copy_count': len(copies), 'copies': copies,
           'checks': checks, 'check_count': len(checks), 'differences': [r for r in checks if not r['equal']],
           'prior_source_records': len(projections), 'received_helper_execution_import_source_adaptation': 0,
           'mathematical_programs': 0, 'deep_ancestor_guard_replay': False,
           'verdict': None, 'original_problem': 'OPEN'}
write_new(OUT / 'initial-candidate-reception.json', receipt)
print(json.dumps({'created_utc': time, 'checks': len(checks), 'differences': len(receipt['differences']),
                  'author_bindings': 39, 'received_copies': len(copies), 'own_source_records': len(projections)}, ensure_ascii=False))
