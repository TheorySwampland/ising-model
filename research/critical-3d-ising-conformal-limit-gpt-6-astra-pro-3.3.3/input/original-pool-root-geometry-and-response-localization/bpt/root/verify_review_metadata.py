"""Root-authored direct BPT review reception: inert bytes and explicit JSON joins."""
import datetime
import hashlib
import json
import sys
from pathlib import Path

BASE = Path('/workspace/scratch/028fc82c1e64')
REVIEW = BASE / 'oct11-source-response-route/bpt-review'
PREP = BASE / 'oct11-source-response-route/bpt-review-preparation'
AUTHOR = BASE / 'oct11-main-frontier-audit/post-rce-parity-connectivity-response-route'
OUT = Path(__file__).resolve().parent
KEYS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')
observed = {}
checks = []

def identity(path):
    path = Path(path).resolve()
    data = path.read_bytes()
    data.decode('utf-8')
    result = dict(bytes=len(data), LF=data.count(b'\n'), CR=data.count(b'\r'),
                  final_LF=data.endswith(b'\n'), sha256=hashlib.sha256(data).hexdigest(),
                  git_blob=hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest())
    observed[str(path)] = result
    return result

def read(path):
    identity(path)
    return json.loads(Path(path).read_text(encoding='utf-8'))

def six(row):
    return {key: row[key] for key in KEYS}

def equal(label, actual, expected):
    checks.append(dict(label=label, match=actual == expected))

def canonical(value):
    return hashlib.sha256(json.dumps(value, ensure_ascii=False, sort_keys=True,
                                    separators=(',', ':')).encode()).hexdigest()

freeze_path = REVIEW / 'review-freeze.json'
freeze = read(freeze_path)
equal('review freeze fixed SHA256', identity(freeze_path)['sha256'],
      '789b4d4b646ccaa6a278ebf555b45bb8db00b71137fb3cf83277c4d0d379ea60')
equal('review binding count', len(freeze['bound_objects']), 87)
resident = {str(freeze_path.resolve())}
for index, row in enumerate(freeze['bound_objects']):
    path = Path(row['path']).resolve()
    equal('review direct binding ' + str(index), identity(path), six(row))
    if path.is_relative_to(REVIEW.resolve()):
        resident.add(str(path))
equal('review resident file count including freeze', len(resident), 45)
equal('review exact resident file set', sorted(resident),
      sorted(str(path.resolve()) for path in REVIEW.rglob('*') if path.is_file()))
for key in ('candidate_manifest', 'review_main'):
    row = freeze[key]
    equal('freeze named ' + key, identity(row['path']), row['identity'])
equal('review verdict', freeze['verdict'], 'PASS within stated scope')
equal('review sole independent vote', freeze['independent_BPT_review_votes'], 1)
equal('review no other votes', freeze['author_or_root_or_source_votes_added'], 0)
for key in ('required_changes', 'optional_revision_requests', 'mathematical_blockers',
            'unresolved_objections', 'candidate_repairs'):
    equal('review ' + key, freeze[key], 0)

scope = read(REVIEW / 'source-and-object-scope.json')
prior_path = PREP / 'source-scope.json'
prior = read(prior_path)
register = read(AUTHOR / 'source-reading-register.json')
equal('prior scope fixed identity', identity(prior_path), scope['prior_scope_identity'])
for key in ('author_manifest', 'prior_preparation_freeze'):
    row = scope[key]
    equal('scope anchor ' + key, identity(row['path']), row['identity'])
equal('candidate object count', len(scope['objects']), 40)
for index, row in enumerate(scope['objects']):
    equal('object consecutive index ' + str(index), row['index_one_based'], index + 1)
    equal('current object identity ' + str(index), identity(row['path']), row['identity'])
    if 'exact_received_copy' in row:
        equal('current direct copy ' + str(index), identity(row['exact_received_copy']), row['identity'])
equal('current complete object count', sum(row['category'] == 'current_complete_candidate_or_metadata_read'
                                         for row in scope['objects']), 16)
equal('current source count', len(scope['source_records']), 20)
equal('prior source count', len(prior['records']), 20)
by_id = {row['id']: row for row in register['source_objects']}
equal('author and review source IDs', sorted(by_id), sorted(row['id'] for row in scope['source_records']))
for row in scope['source_records']:
    sid = row['id']
    old = prior['records'][row['exact_prior_record_index_zero_based']]
    equal(sid + ' exact prior canonical record', canonical(old), row['exact_prior_record_canonical_sha256'])
    equal(sid + ' prior ID', old['id'], sid)
    equal(sid + ' prior original path', old['original_path'], row['original_path'])
    equal(sid + ' prior identity', old['identity'], row['identity'])
    equal(sid + ' actual original identity', identity(row['original_path']), row['identity'])
    equal(sid + ' author source identity', six(by_id[sid]), row['identity'])
    equal(sid + ' no inherited actor reading', row['other_actor_reading_inherited'], False)
    equal(sid + ' no new source vote', row['new_source_vote'], 0)

verification = read(REVIEW / 'direct-verification.json')
equal('source direct verification stated count', verification['check_count'], 310)
equal('source direct verification actual row count', len(verification['checks']), 310)
equal('source direct verification reported flags only', all(row['equal'] is True for row in verification['checks']), True)
equal('source direct verification reported differences', verification['differences'], [])
equal('source textual tag inventory count only', len(verification['formula_tag_inventory_only']), 29)
equal('source consecutive coverage interval count', len(verification['consecutive_main_intervals']), 30)
equal('source request group count', len(verification['original_request_heading_lines']), 10)
equal('original problem remains open', freeze['original_problem'], 'OPEN')
now = datetime.datetime.now(datetime.timezone.utc).isoformat()
failures = [row for row in checks if not row['match']]
report = dict(actor='/root', checked_utc=now,
              scope='Direct current byte identities, complete review resident file set, explicit 40 object and 20 prior-source joins; source reported verification flags checked structurally only. No deep ancestor replay and no semantic reading implied.',
              check_count=len(checks), difference_count=len(failures), differences=failures,
              checks=checks, observed_identities=observed,
              received_helper_execution_import_source_adaptation=0, mathematical_programs=0,
              independent_review_votes_added=0, original_problem='OPEN')
target = OUT / 'review-reception-verification.json'
with target.open('x', encoding='utf-8') as stream:
    json.dump(report, stream, ensure_ascii=False, indent=2)
    stream.write('\n')
print(json.dumps(dict(path=str(target), identity=identity(target), checked_utc=now,
                     checks=len(checks), differences=failures), ensure_ascii=False))
sys.exit(bool(failures))
