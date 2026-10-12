"""Root-authored BLC reception v2: explicit path/absolute_path source schemas."""
import datetime
import hashlib
import json
import sys
from pathlib import Path

BASE = Path('/workspace/scratch/028fc82c1e64')
REVIEW = BASE / 'oct11-selected-spin-route/blc-review'
PREP = BASE / 'oct11-selected-spin-route/branching-review-preparation'
AUTHOR = BASE / 'oct11-main-frontier-audit/post-bpt-branching-response-route'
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

def rows(value):
    found = [value[key] for key in ('bound_objects', 'bound_files', 'bindings') if key in value]
    assert len(found) == 1
    return found[0]

def normalized(items, folder):
    result = []
    for row in items:
        names = [row[key] for key in ('path', 'absolute_path') if key in row]
        assert len(names) == 1
        path = Path(names[0])
        if not path.is_absolute():
            path = folder / path
        expected = row['identity'] if 'identity' in row else {key: row[key] for key in KEYS}
        result.append(dict(path=str(path.resolve()), identity=expected))
    return sorted(result, key=lambda row: row['path'])

freeze_path = REVIEW / 'review-freeze.json'
freeze = read(freeze_path)
equal('fixed review freeze SHA256', identity(freeze_path)['sha256'],
      'd651d458e140e627ba652aa26e41e22e6fb3d11998d19ecdb426c4a9eded27c5')
equal('review direct binding count', len(freeze['bound_objects']), 85)
resident = {str(freeze_path.resolve())}
for index, row in enumerate(freeze['bound_objects']):
    path = Path(row['path']).resolve()
    equal('review direct binding ' + str(index), identity(path), row['identity'])
    if path.is_relative_to(REVIEW.resolve()):
        resident.add(str(path))
equal('review exact ten-file resident set', sorted(resident),
      sorted(str(path.resolve()) for path in REVIEW.rglob('*') if path.is_file()))
equal('review resident count', len(resident), 10)
equal('review stated verdict', freeze['verdict'], 'PASS within the explicitly stated scope')
equal('review sole independent vote', freeze['independent_review_votes'], 1)
for key in ('mandatory_revisions', 'blockers', 'unresolved_math_objections', 'candidate_proof_repairs'):
    equal('review ' + key, freeze[key], 0)
verification = read(REVIEW / 'candidate-and-source-verification.json')
for key in ('candidate_freeze', 'own_preparation_freeze'):
    row = verification[key]
    equal('current named anchor ' + key, identity(row['path']), row['identity'])
author = read(AUTHOR / 'candidate-freeze.json')
prep = read(PREP / 'preparation-freeze.json')
equal('all 52 candidate identity records match current freeze', normalized(verification['author_bound'], AUTHOR), normalized(rows(author), AUTHOR))
equal('all 50 preparation identity records match current freeze', normalized(verification['preparation_bound'], PREP), normalized(rows(prep), PREP))
for label, folder, key in (('author', AUTHOR, 'author_resident_files'), ('preparation', PREP, 'preparation_resident_files')):
    equal(label + ' recorded resident file set', sorted(verification[key]),
          sorted(str(path.relative_to(folder)) for path in folder.rglob('*') if path.is_file()))
prior_path = PREP / 'source-and-personal-verification.json'
prior = read(prior_path)
by_id = {row['id']: row for row in prior['source_objects']}
equal('current source count', len(verification['source_objects']), 21)
equal('all current and prior source IDs', sorted(by_id), sorted(row['id'] for row in verification['source_objects']))
for row in verification['source_objects']:
    sid = row['id']
    old = by_id[sid]
    equal(sid + ' current actual identity', identity(row['path']), row['identity'])
    equal(sid + ' exact prior path', row['path'], old['path'])
    equal(sid + ' exact prior identity', row['identity'], old['identity'])
    equal(sid + ' named prior record', row['own_preparation_record'], str(prior_path))
    equal(sid + ' exact prior reading description', row['own_preparation_reading'], old['current_reading'])
    equal(sid + ' exact prior personal evidence record', row['own_preparation_personal_reuse'], old['personal_reuse'])
    equal(sid + ' exact prior locator provenance', row['source_locator_provenance'], old['locator_provenance'])
for row in verification['captured_selected_leaves']:
    equal('captured leaf actual identity ' + row['path'], identity(row['local']), row['identity'])
    frame = read(AUTHOR / 'peer338-context' / ('peer338-' + row['tree'] + '-tree.json'))
    found = [entry for entry in frame['tree'] if entry['path'] == row['path']]
    equal('captured leaf exact selected tree row ' + row['path'], found, [row['selected_tree_row']])
equal('reported current checks actual count', len(verification['checks']), 169)
equal('reported current checks declared count', verification['check_count'], 169)
equal('reported current checks flags only', all(row['equal'] is True for row in verification['checks']), True)
equal('reported current differences', verification['differences'], [])
equal('original problem', freeze['original_problem'], 'OPEN')
now = datetime.datetime.now(datetime.timezone.utc).isoformat()
failures = [row for row in checks if not row['match']]
report = dict(actor='/root', checked_utc=now,
              scope='All 85 current review bindings and exact ten-file set; copied candidate/preparation identity records, all 21 exact prior-source joins and five selected captured leaves. Source 169 reported flags checked structurally, not inherited execution. No deep ancestor replay or semantic reading implied.',
              check_count=len(checks), difference_count=len(failures), differences=failures,
              checks=checks, observed_identities=observed,
              mathematical_programs=0, received_helper_execution_import_source_adaptation=0,
              proof_contributions=0, independent_review_votes_added=0, original_problem='OPEN')
target = OUT / 'review-reception-verification.json'
with target.open('x', encoding='utf-8') as stream:
    json.dump(report, stream, ensure_ascii=False, indent=2)
    stream.write('\n')
print(json.dumps(dict(path=str(target), identity=identity(target), checked_utc=now,
                     checks=len(checks), differences=failures), ensure_ascii=False))
sys.exit(bool(failures))
