"""Fresh reviewer text/identity relation checks only; no mathematical evaluation.
Received Python files are never loaded as code. Old files remain read-only.
"""
from pathlib import Path
from datetime import datetime, timezone
import json
import hashlib

ROOT = Path('/workspace/scratch/028fc82c1e64')
OWN = ROOT / 'oct11-source-response-route/cmu-review'
PREP = ROOT / 'oct11-source-response-route/cmu-review-preparation'
AUTHOR = ROOT / 'oct11-main-frontier-audit/post-qsr-original-pool-response-route'
FIELDS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')
checks = []

def digest(path):
    value = Path(path).read_bytes()
    value.decode('utf-8')
    return dict(bytes=len(value), LF=value.count(b'\n'), CR=value.count(b'\r'),
                final_LF=value.endswith(b'\n'), sha256=hashlib.sha256(value).hexdigest(),
                git_blob=hashlib.sha1(b'blob ' + str(len(value)).encode() + b'\0' + value).hexdigest())

def read(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))

def check(label, actual, expected):
    okay = actual == expected
    checks.append({'label': label, 'matched': okay})
    assert okay, (label, actual, expected)

def metadata_fields(value):
    item = value.get('identity', value)
    return {key: item[key] for key in FIELDS if key in item}

def members(path):
    record = read(path)
    key = next(name for name in ('bound_objects', 'bound_files') if name in record)
    found = {}
    for index, item in enumerate(record[key]):
        location = Path(item['path'])
        if not location.is_absolute():
            location = Path(path).parent / location
        found[str(location)] = {'index_base_one': index + 1, 'member': item}
    return key, found

freeze = read(AUTHOR / 'candidate-freeze.json')
register = read(AUTHOR / 'source-register.json')
context = read(AUTHOR / 'additional-reading-context.json')
locator = read(AUTHOR / 'old-source-locators.json')
old_scope_path = PREP / 'source-scope.json'
old_scope = read(old_scope_path)
check('own frozen preparation identity', digest(PREP / 'preparation-freeze.json')['sha256'],
      'd12a688118d874cb39c930e2750213ecc8718821952ca1fc0d814cd36c3d8235')
prep_key, prep_members = members(PREP / 'preparation-freeze.json')
own_scope_id = digest(old_scope_path)
check('own source scope exact direct frozen member',
      {key: own_scope_id[key] for key in metadata_fields(prep_members[str(old_scope_path)]['member'])},
      metadata_fields(prep_members[str(old_scope_path)]['member']))
check('30 prepared original source paths', len(old_scope['records']), 30)
by_original = {item['original_path']: (index, item) for index, item in enumerate(old_scope['records'])}
author_bound = {item['path']: item for item in freeze['bound_objects']}
pure_records = {item['id']: item for item in locator['source_objects']}
verify_records = {item['id']: item for item in read(AUTHOR / 'source-identity-verification.json')['source_objects']}
authorities = {}
for item in register['direct_old_authorities'] + context['extra_authorities']:
    authorities[item['absolute_path']] = item['identity']
check('seven unique direct old authority files', len(authorities), 7)
authority_maps = {}
authority_rows = []
for path, expected in sorted(authorities.items()):
    actual = digest(path)
    check('authority actual identity: ' + path, actual, expected)
    key, index = members(path)
    authority_maps[path] = index
    contents = read(path)
    header = {name: value for name, value in contents.items() if name not in ('bound_objects', 'bound_files')}
    authority_rows.append({'path': path, 'identity': actual, 'member_key': key,
                           'declared_member_count': len(index), 'header': header,
                           'transitive_bound_objects_rehashed': False})

relations = []
personal = []
for record in register['source_records']:
    path = record['absolute_path']
    actual = digest(path)
    check('source current identity: ' + record['id'], actual, record['identity'])
    check('source matches author bound: ' + record['id'], actual, metadata_fields(author_bound[path]))
    check('source matches pure old locator: ' + record['id'], actual, metadata_fields(pure_records[record['id']]))
    check('source matches author reported identity: ' + record['id'], actual, verify_records[record['id']]['actual_identity'])
    prior_index, prior = by_original[path]
    check('source matches personal frozen preparation: ' + record['id'], actual, prior['identity'])
    check('personal complete scope: ' + record['id'], prior['complete_personal_scope'], [[1, actual['LF']]])
    authority = record['old_identity_authority']
    member = authority_maps[authority][path]
    wanted = metadata_fields(member['member'])
    check('source direct old authority member: ' + record['id'], {key: actual[key] for key in wanted}, wanted)
    relations.append({'id': record['id'], 'path': path, 'identity': actual, 'authority': authority,
                      'direct_member': member, 'context_only': False})
    serialized = json.dumps(prior, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode('utf-8')
    personal.append({'id': record['id'], 'path': path, 'identity': actual,
                     'own_preparation_scope_path': str(old_scope_path),
                     'own_preparation_record_pointer': '/records/' + str(prior_index),
                     'own_preparation_complete_record_sha256': hashlib.sha256(serialized).hexdigest(),
                     'personal_complete_scope': prior['complete_personal_scope'],
                     'prior_stage_category': prior['current_category'],
                     'retained_contract': prior['retained_contract'],
                     'exact_role_boundary': prior['exact_role_boundary'],
                     'personal_anchor': prior.get('personal_anchor'),
                     'other_actor_reading_inherited': False})

for record in context['records']:
    path = record['absolute_path']
    actual = digest(path)
    check('context actual identity: ' + record['id'], actual, record['identity'])
    check('context author bound identity: ' + record['id'], actual, metadata_fields(author_bound[path]))
    authority = record['authority']
    member = authority_maps[authority][path]
    wanted = metadata_fields(member['member'])
    check('context direct old member: ' + record['id'], {key: actual[key] for key in wanted}, wanted)
    relations.append({'id': record['id'], 'path': path, 'identity': actual, 'authority': authority,
                      'direct_member': member, 'context_only': True,
                      'author_context_scope': record['actual_scope'],
                      'context_scope_does_not_become_reviewer_reading': True})

evidence = []
rpf_evidence_path = ROOT / 'oct11-main-frontier-audit/rpf-review-preparation/source-reading-coverage.json'
rpf_evidence = read(rpf_evidence_path)
rpf_source_paths = {row['absolute_path'] for row in register['source_records'] if row['prior_own_reading_evidence'] == str(rpf_evidence_path)}
for index, item in enumerate(rpf_evidence['records']):
    if 'retained_copy' not in item:
        continue
    path = str(rpf_evidence_path.parent / item['retained_copy'])
    if path in rpf_source_paths:
        check('author old evidence RPF member identity: ' + item['id'],
              digest(path), metadata_fields(item))
        check('author old evidence RPF complete declaration: ' + item['id'], item['cumulative_personal_complete_body'], True)
        evidence.append({'evidence_path': str(rpf_evidence_path), 'pointer': '/records/' + str(index),
                         'whole_selected_record': item, 'recipient_inherits_reading': False})
check('13 exact author RPF reading records projected', len(evidence), 13)
peer_evidence_path = ROOT / 'oct11-main-frontier-audit/post-lts-peer-response-intake/source-reading-coverage.json'
peer_evidence = read(peer_evidence_path)
peer_source_paths = {row['path'] for row in relations if row['authority'] == str(peer_evidence_path.parent / 'intake-freeze.json')}
for index, item in enumerate(peer_evidence['current_remote_source_records']):
    if item['local_path'] in peer_source_paths:
        check('author peer record identity: ' + item['label'], digest(item['local_path']), item['identity'])
        check('author peer complete declaration: ' + item['label'], item['current_full_semantic_read'], True)
        evidence.append({'evidence_path': str(peer_evidence_path), 'pointer': '/current_remote_source_records/' + str(index),
                         'whole_selected_record': item, 'recipient_inherits_reading': False})
check('23 total selected author prior reading records projected', len(evidence), 23)

ledger_members = []
for relative, authority_relative in [
    ('next-original-p-response-frontier/source-reading-and-contributions.md', 'next-original-p-response-frontier/acw-freeze.json'),
    ('next-original-p-response-frontier/old-source-preparation-locators.json', 'next-original-p-response-frontier/acw-freeze.json'),
    ('rpf-review-preparation/source-reading-coverage.json', 'rpf-review-preparation/freeze.json'),
    ('post-lts-peer-response-intake/source-reading-coverage.json', 'post-lts-peer-response-intake/intake-freeze.json'),
]:
    path = str(ROOT / 'oct11-main-frontier-audit' / relative)
    authority = str(ROOT / 'oct11-main-frontier-audit' / authority_relative)
    member = authority_maps[authority][path]
    wanted = metadata_fields(member['member'])
    actual = digest(path)
    check('author old ledger direct member: ' + path, {key: actual[key] for key in wanted}, wanted)
    ledger_members.append({'path': path, 'identity': actual, 'authority': authority, 'direct_member': member})

result = {
    'actor': '/root/source_response_route',
    'verified_utc': datetime.now(timezone.utc).isoformat(),
    'kind': 'Fresh CMU exact source and personal-reuse relations, not mathematical verification',
    'check_count': len(checks), 'differences': [], 'checks': checks,
    'own_preparation_scope_identity': own_scope_id,
    '30_personal_source_projections': personal,
    '39_source_and_context_direct_relations': relations,
    '7_authority_headers_and_identities': authority_rows,
    '4_old_evidence_direct_members': ledger_members,
    'entire_old_binding_collections_rechecked': False,
    'received_helper_execution_import_source_or_adaptation': 0,
    'mathematical_programs': 0,
    'root_or_author_checks_inherited': False,
}
projection = {'kind': 'Author prior-reading evidence, selected whole records only',
              'actor_reading_described_by_records': '/root/main_frontier_audit',
              'reader_of_this_projection': '/root/source_response_route',
              'records': evidence,
              'rpf_evidence_scalar_header': {key: value for key, value in rpf_evidence.items() if not isinstance(value, (list, dict))},
              'peer_evidence_scalar_header': {key: value for key, value in peer_evidence.items() if not isinstance(value, (list, dict))},
              'unselected_old_records_or_nested_arrays_not_projected': True,
              'author_reading_not_inherited': True}
for name, obj in [('source-relation-verification.json', result), ('author-reading-evidence-projection.json', projection)]:
    with (OWN / name).open('x', encoding='utf-8') as stream:
        json.dump(obj, stream, ensure_ascii=False, indent=2)
        stream.write('\n')
    print(json.dumps({'file': name, 'identity': digest(OWN / name)}, ensure_ascii=False))
print(json.dumps({'checks': len(checks), 'differences': 0, 'personal_sources': len(personal),
                  'direct_sources_and_context': len(relations), 'authorities': len(authority_rows),
                  'author_prior_records': len(evidence)}, ensure_ascii=False))
