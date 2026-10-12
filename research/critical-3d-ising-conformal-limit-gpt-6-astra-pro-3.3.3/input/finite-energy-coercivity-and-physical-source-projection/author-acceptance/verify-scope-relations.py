from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import sys

# Freshly authored metadata/text inspector for the current author response.
# It does not load or run any received program or evaluate mathematics.
BASE = Path('/workspace/scratch/028fc82c1e64')
OUT = BASE / 'oct11-source-response-route/fep-review-author-response'
REV = BASE / 'oct11-selected-spin-route/fep-review'
CAND = BASE / 'oct11-source-response-route/original-positive-response-route/finite-energy-projection-candidate'
PREP = BASE / 'oct11-selected-spin-route/fep-review-preparation'
CLOSE = BASE / 'oct11-source-response-route/original-positive-response-route/source-completion-after-lqp'

def js(path):
    return json.loads(path.read_text(encoding='utf-8'))

def ident(path):
    data = path.read_bytes()
    data.decode('utf-8')
    return dict(bytes=len(data), LF=data.count(b'\n'), CR=data.count(b'\r'),
                final_LF=data.endswith(b'\n'), sha256=hashlib.sha256(data).hexdigest(),
                git_blob=hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest())

def canonical(value):
    text = json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':'))
    return hashlib.sha256(text.encode('utf-8')).hexdigest()

if len(sys.argv) > 1 and sys.argv[1] == 'show':
    names = ['direct-object-verification.json', 'source-relation-verification.json',
             'final-object-verification.json']
    name = names[int(sys.argv[2])]
    obj = js(REV / name)
    mode = sys.argv[3]
    if mode == 'header':
        view = {key: ({'array_length': len(val)} if isinstance(val, list) else val)
                for key, val in obj.items()}
    elif mode == 'checks':
        start, stop = int(sys.argv[4]), int(sys.argv[5])
        view = {'file': name, 'indices': [start, stop], 'checks': obj['checks'][start:stop]}
    else:
        raise ValueError(mode)
    print(json.dumps(view, ensure_ascii=False, indent=2))
    raise SystemExit(0)

checks = []
def check(kind, label, actual, expected):
    checks.append({'kind': kind, 'label': label, 'equal': actual == expected})
    if actual != expected:
        checks[-1].update(actual=actual, expected=expected)

author = js(CAND / 'source-identity-and-scope.json')
closure = js(CLOSE / 'completed-source-scope.json')
reuse = js(REV / 'own-source-reuse.json')
reviewer_prep = js(PREP / 'source-reading-records.json')
candidate_manifest = js(CAND / 'candidate-freeze.json')
check('source-count', 'author', len(author['records']), 30)
check('source-count', 'reviewer', len(reuse['records']), 30)
reviewer_map = {x['candidate_path']: x for x in reuse['records']}
records = []
for record in author['records']:
    label = record['label']
    old = closure['records'][record['old_closure_record_index'] - 1]
    check('author-closure-canonical-record', label, canonical(old), record['old_closure_record_canonical_sha256'])
    check('author-closure-path', label, old['path'], record['path'])
    check('author-closure-identity', label, old['identity'], record['identity'])
    check('author-closure-stage', label, old['stage'], record['old_stage'])
    check('author-own-old-semantic-scope', label, old['actual_mathematical_or_metadata_scope'], record['exact_old_actual_read_scope'])
    review_record = reviewer_map[record['path']]
    prepared = reviewer_prep['sources'][review_record['own_preparation_record_index']]
    check('reviewer-own-preparation-source', label, prepared['path'], record['path'])
    check('reviewer-author-source-identity', label, review_record['identity'], record['identity'])
    check('reviewer-personal-scope-preserved', label, review_record['personal_reading_scope'], prepared['personal_reading_scope'])
    check('reviewer-personal-relation-preserved', label, review_record['personal_exact_relation'], prepared['personal_exact_relation'])
    check('source-current-bytes', label, ident(Path(record['path'])), record['identity'])
    extra = []
    if label == 'lts-main':
        extra = [[105, 275]]
    elif label == 'CCS main':
        extra = [[137, 185]]
    elif label in ('agents', 'original-problem'):
        extra = [[1, record['identity']['LF']]]
    records.append({'index': record['index'], 'label': label, 'path': record['path'],
                    'identity': record['identity'], 'exact_candidate_record_sha256': canonical(record),
                    'author_old_scope': record['exact_old_actual_read_scope'],
                    'author_old_stage': record['old_stage'], 'personal_anchor': record['personal_anchor'],
                    'personal_anchor_pointer': record['personal_anchor_pointer'],
                    'author_prior_candidate_additional_ranges': record['additional_current_direct_ranges'],
                    'current_response_additional_body_reads': extra,
                    'role_and_credit': record['roles'], 'retained_use': record['current_use'],
                    'reviewer_scope_record_index_zero_based': review_record['own_preparation_record_index'],
                    'reviewer_reading_transferred_to_author': False, 'new_source_vote': 0})

plan = {x['path']: x['identity'] for x in author['external_binding_plan']}
union = {x['path']: x['identity'] for x in author['records'] + author['source_closure_evidence'] + author['history_objects']}
external = {x['path']: x['identity'] for x in candidate_manifest['bound_files'] if x['location'] == 'external'}
check('author-repeated-plan-union', '45 external identities', plan, union)
check('author-repeated-plan-manifest', '45 external identities', plan, external)
check('three-source-path-sets', 'all 30', sorted(reviewer_map), sorted(x['path'] for x in records))
errors = [c for c in checks if not c['equal']]
if errors:
    raise RuntimeError(json.dumps(errors, ensure_ascii=False, indent=2))
stamp = datetime.now(timezone.utc).isoformat()
scope = {'actor': '/root/source_response_route', 'recorded_utc': stamp,
         'kind': 'Author response: exact prior own source scope plus current targeted rereads',
         'author_scope_object': {'path': str(CAND / 'source-identity-and-scope.json'), 'identity': ident(CAND / 'source-identity-and-scope.json')},
         'reviewer_scope_object': {'path': str(REV / 'own-source-reuse.json'), 'identity': ident(REV / 'own-source-reuse.json')},
         'author_closure': {'path': str(CLOSE / 'completed-source-scope.json'), 'identity': ident(CLOSE / 'completed-source-scope.json')},
         'record_count': len(records), 'records': records,
         'current_source_body_GETs': 0, 'current_mathematical_programs': 0,
         'all_primary_and_other_ancestor_readings': 'Only the author prior exact scope; none inferred from reviewer or root.'}
result = {'actor': '/root/source_response_route', 'recorded_utc': stamp,
          'kind': 'Fresh exact semantic-field/provenance relations, not mathematical testing',
          'check_count': len(checks), 'checks': checks, 'differences': errors,
          'reviewer_deeper_execution_rerun': False}
for filename, value in [('author-source-scope.json', scope), ('source-relation-verification.json', result)]:
    with (OUT / filename).open('x', encoding='utf-8') as stream:
        stream.write(json.dumps(value, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({'recorded_utc': stamp, 'checks': len(checks), 'differences': len(errors),
                  'author_records': len(records), 'reviewer_records': len(reuse['records'])}))
