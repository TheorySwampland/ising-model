from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import sys

# Fresh metadata-only intake for BPT preparation; no received code is run.
BASE = Path('/workspace/scratch/028fc82c1e64')
OUT = BASE / 'oct11-source-response-route/bpt-review-preparation'
LOC = BASE / 'oct11-main-frontier-audit/post-rce-parity-connectivity-response-route/old-source-locators.json'
CMU = BASE / 'oct11-source-response-route/cmu-review-preparation'
BFV = BASE / 'oct11-source-response-route/bfv-review'
FIELDS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')

def read_json(path):
    return json.loads(path.read_text(encoding='utf-8'))

def identity(path):
    data = path.read_bytes()
    data.decode('utf-8')
    return dict(bytes=len(data), LF=data.count(b'\n'), CR=data.count(b'\r'),
                final_LF=data.endswith(b'\n'), sha256=hashlib.sha256(data).hexdigest(),
                git_blob=hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest())

def fields(record):
    value = record.get('identity', record)
    return {key: value[key] for key in FIELDS}

def canonical(record):
    raw = json.dumps(record, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode('utf-8')
    return hashlib.sha256(raw).hexdigest()

def write_new(path, value):
    with path.open('x', encoding='utf-8') as stream:
        stream.write(json.dumps(value, ensure_ascii=False, indent=2) + '\n')

def members(freeze_path, key):
    frozen = read_json(freeze_path)
    result = {}
    for index, record in enumerate(frozen[key]):
        path = Path(record['path'])
        if not path.is_absolute():
            path = freeze_path.parent / path
        result[str(path)] = {'index_zero_based': index, 'identity': fields(record), 'record': record}
    return result

if len(sys.argv) > 1 and sys.argv[1] == 'ledger-structure':
    path = BASE / 'oct11-main-frontier-audit/post-rce-parity-connectivity-response-route/peer334-intake/peer334-ledger.json'
    value = read_json(path)
    structure = {key: {'type': type(item).__name__, 'length': len(item) if isinstance(item, (dict, list)) else None,
                       'keys': list(item.keys()) if isinstance(item, dict) else None}
                 for key, item in value.items()}
    print(json.dumps(structure, ensure_ascii=False, indent=2))
    raise SystemExit(0)

checks = []
def check(kind, label, actual, expected):
    row = {'kind': kind, 'label': label, 'equal': actual == expected}
    if actual != expected:
        row.update(actual=actual, expected=expected)
    checks.append(row)

locator = read_json(LOC)
locator_identity = identity(LOC)
check('formal-locator-sha', str(LOC), locator_identity['sha256'], '774bbee19110681821e5ba2e0a7b7e117bc0a6f0dc7ceb64883d717cfe013a95')
check('locator-source-count', '20', len(locator['source_objects']), 20)
check('locator-authority-count', '2', len(locator['old_identity_anchors']), 2)
source_by_id = {row['id']: row for row in locator['source_objects']}
objects = []
for record in locator['source_objects'] + locator['old_identity_anchors']:
    path = Path(record['absolute_path'])
    actual = identity(path)
    check('handed-old-object-identity', record['id'], actual, fields(record))
    objects.append({'id': record['id'], 'path': str(path), 'identity': actual,
                    'reading_requirement': record.get('reading_requirement', record.get('verification')),
                    'reading_inferred_from_bytes': False})

authorities = {}
for record in locator['old_identity_anchors']:
    path = Path(record['absolute_path'])
    key = 'bound_objects' if record['id'] == 'peer-intake' else 'bound_files'
    authorities[str(path)] = members(path, key)
authority_relations = []
for record in locator['source_objects']:
    if record.get('old_identity_authority'):
        member = authorities[record['old_identity_authority']][record['absolute_path']]
        check('direct-old-authority-member', record['id'], member['identity'], fields(record))
        authority_relations.append({'id': record['id'], 'authority': record['old_identity_authority'],
                                    'member_index_zero_based': member['index_zero_based'],
                                    'member_record': member['record']})

definitions = [
    ('BCO', CMU / 'source-scope.json', CMU / 'preparation-freeze.json', 'bound_files',
     [('bco-main', 'bco-main'), ('bco-review', 'bco-review')]),
    ('BCR', BFV / 'final-source-object-coverage.json', BFV / 'review-freeze.json', 'bound_objects',
     [('bcr-main', 'received-author/sources/bcr-main.md'), ('bcr-review', 'late-bcr-review/complete-independent-review.md')])
]
personal_records = []
personal_anchors = []
for family, scope_path, freeze_path, key, selectors in definitions:
    scope = read_json(scope_path)
    frozen_members = members(freeze_path, key)
    check('personal-scope-direct-member', family, identity(scope_path), frozen_members[str(scope_path)]['identity'])
    personal_anchors.append({'family': family, 'scope_path': str(scope_path), 'scope_identity': identity(scope_path),
                             'freeze_path': str(freeze_path), 'freeze_identity': identity(freeze_path),
                             'scope_member_index_zero_based': frozen_members[str(scope_path)]['index_zero_based']})
    for source_id, selector in selectors:
        found = [(i, r) for i, r in enumerate(scope['records'])
                 if r.get('id' if family == 'BCO' else 'retained_path') == selector]
        if len(found) != 1:
            raise ValueError('nonunique exact personal source: ' + source_id)
        index, record = found[0]
        copy = Path(record['new_local_copy']) if family == 'BCO' else BFV / record['retained_path']
        expected = fields(source_by_id[source_id])
        check('personal-source-record-identity', source_id, fields(record), expected)
        check('personal-source-copy-identity', source_id, identity(copy), expected)
        check('personal-copy-direct-member', source_id, frozen_members[str(copy)]['identity'], expected)
        personal_records.append({'source_id': source_id, 'family': family, 'scope_path': str(scope_path),
                                 'record_index_zero_based': index, 'record_canonical_sha256': canonical(record),
                                 'personal_copy_path': str(copy), 'copy_identity': expected,
                                 'copy_member_index_zero_based': frozen_members[str(copy)]['index_zero_based'],
                                 'exact_personal_record': record,
                                 'other_actor_reading_or_execution_inherited': False})

errors = [r for r in checks if not r['equal']]
if errors:
    raise RuntimeError(json.dumps(errors, ensure_ascii=False, indent=2))
copies = []
with (OUT / 'old-source-locators.json').open('xb') as stream:
    stream.write(LOC.read_bytes())
new_dir = OUT / 'sources'
new_dir.mkdir(exist_ok=False)
for record in locator['source_objects']:
    if record['id'] in ('agents', 'original-problem', 'bcr-main', 'bcr-review', 'bco-main', 'bco-review'):
        continue
    original = Path(record['absolute_path'])
    suffix = '.json' if original.suffix == '.json' else '.md'
    target = new_dir / (record['id'] + suffix)
    with target.open('xb') as stream:
        stream.write(original.read_bytes())
    check('new-exact-local-copy', record['id'], identity(target), fields(record))
    copies.append({'id': record['id'], 'original_path': str(original), 'copy_path': str(target), 'identity': identity(target)})
time = datetime.now(timezone.utc).isoformat()
personal = {'actor': '/root/source_response_route', 'created_utc': time,
            'kind': 'Four exact prior personal complete-source records; no transferred reading or vote',
            'anchors': personal_anchors, 'records': personal_records,
            'deep_ancestor_guards_replayed': False, 'BPT_candidate_contact': False, 'new_BPT_votes': 0}
result = {'actor': '/root/source_response_route', 'created_utc': time,
          'kind': 'Only handed old-source and exact personal metadata; no candidate mathematics',
          'locator': {'path': str(LOC), 'identity': locator_identity},
          'objects': objects, 'authority_relations': authority_relations,
          'personal_anchor_count': len(personal_anchors), 'personal_record_count': len(personal_records),
          'copies': copies, 'check_count': len(checks), 'checks': checks,
          'differences': [r for r in checks if not r['equal']], 'mathematical_programs': 0,
          'received_helper_execution_import_source_adaptation': 0, 'new_remote_GETs': 0,
          'BPT_candidate_contact': False, 'new_BPT_votes': 0}
write_new(OUT / 'personal-reading-projection.json', personal)
write_new(OUT / 'initial-intake.json', result)
print(json.dumps({'created_utc': time, 'checks': len(checks), 'differences': len(result['differences']),
                  'objects': len(objects), 'direct_authority_relations': len(authority_relations),
                  'personal_records': len(personal_records), 'new_copies': len(copies)}, ensure_ascii=False))
