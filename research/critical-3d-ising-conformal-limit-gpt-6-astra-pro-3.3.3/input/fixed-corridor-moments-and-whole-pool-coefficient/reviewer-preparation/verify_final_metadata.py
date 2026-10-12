"""Newly authored final CMU preparation identity checks; no mathematics."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

HERE = Path(__file__).resolve().parent
OUTPUT = HERE / 'final-verification.json'
if OUTPUT.exists():
    raise FileExistsError(OUTPUT)


def ident(path):
    raw = Path(path).read_bytes()
    raw.decode('utf-8')
    return {'bytes': len(raw), 'LF': raw.count(b'\n'), 'CR': raw.count(b'\r'),
            'final_LF': raw.endswith(b'\n'), 'sha256': hashlib.sha256(raw).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(raw)).encode() + b'\0' + raw).hexdigest()}


def old_ident(row):
    value = row.get('identity', row)
    return {key: value[key] for key in ['bytes','LF','CR','final_LF','sha256','git_blob']}


def digest(value):
    return hashlib.sha256(json.dumps(value, ensure_ascii=False, sort_keys=True,
                                    separators=(',', ':')).encode()).hexdigest()


def resolve_member(manifest_path, row):
    member = Path(row['path'])
    return member if member.is_absolute() else Path(manifest_path).parent / member


scope = json.loads((HERE / 'source-scope.json').read_text())
projection = json.loads((HERE / 'personal-reading-projection.json').read_text())
initial = json.loads((HERE / 'initial-intake.json').read_text())
initial_sources = {row['id']: row for row in initial['sources']}
source_by_id = {row['id']: row for row in scope['records']}
checks = []


def add(kind, label, equal):
    checks.append({'kind': kind, 'id': label, 'equal': bool(equal)})


for row in scope['external_bindings']:
    add('all_external_current_identity', row['path'], ident(row['path']) == row['identity'])

for row in scope['records']:
    init = initial_sources[row['id']]
    authority = Path(row['authority'])
    data = json.loads(authority.read_text())
    key = 'bound_objects' if 'bound_objects' in data else 'bound_files'
    member = data[key][row['direct_authority_member_index'] - row['direct_authority_member_index_base']]
    add('source_original_locator_and_direct_member', row['id'],
        row['identity'] == init['identity'] and
        row['original_path'] == init['original_path'] and
        row['handed_locator'] == init['locator'] and
        row['authority'] == init['handed_authority'] and
        resolve_member(authority, member) == Path(row['original_path']) and
        old_ident(member) == row['identity'])
    if row['new_local_copy']:
        add('new_body_copy_current_identity', row['id'], ident(row['new_local_copy']) == row['identity'])

for row in projection['records']:
    data = json.loads(Path(row['scope_path']).read_text())
    key, index = row['pointer'].strip('/').split('/')
    original_record = data[key][int(index)]
    current_anchor = source_by_id[row['id']]['personal_anchor']
    add('exact_entire_personal_record_projection', row['id'],
        row['record'] == original_record and
        digest(original_record) == row['canonical_record_sha256'] == current_anchor['canonical_record_sha256'] and
        row['scope_path'] == current_anchor['scope_path'] and row['pointer'] == current_anchor['pointer'])

for anchor in scope['personal_reading_anchors']:
    data = json.loads(Path(anchor['freeze_path']).read_text())
    member = data[anchor['scope_direct_member_key']][anchor['scope_direct_member_index']]
    add('personal_scope_direct_frozen_index_and_identity', anchor['id'],
        anchor['scope_direct_member_index_base'] == 0 and
        resolve_member(anchor['freeze_path'], member) == Path(anchor['scope_path']) and
        old_ident(member) == anchor['scope_identity'])

add('canonical_source_inventory', '30-source-26-reuse-4-new',
    len(source_by_id) == 30 and len(projection['records']) == 26 and
    len({row['id'] for row in projection['records']}) == 26 and
    sum(bool(row['new_local_copy']) for row in scope['records']) == 4)
add('no_new_CMU_contact_or_vote', 'phase-boundary',
    not scope['CMU_candidate_body_formula_roles_request_contact'] and
    scope['new_CMU_review_votes'] == 0 and scope['new_CMU_proof_contributions'] == 0 and
    scope['CMU_verdict'] is None)
opening = json.loads((HERE / 'opening.json').read_text())
add('pure_locator_exact_original_copy', '593-LF',
    ident(opening['authorized_locator_original_path']) == ident(HERE / 'old-source-locators.json'))

differences = [row for row in checks if not row['equal']]
record = {'actor': '/root/source_response_route', 'verified_utc': datetime.now(timezone.utc).isoformat(),
          'kind': 'Final direct source identity, exact reading projection and phase checks',
          'check_count': len(checks), 'checks': checks, 'differences': differences,
          'metadata_is_not_mathematical_proof': True, 'mathematical_programs': 0,
          'received_helper_execution_import_source_or_adaptation': 0,
          'all_source_scope_records_personally_read': 30,
          'entire_prior_records_reused_only_if_exactly_equal': 26,
          'full_deep_ancestor_reexecution': False,
          'current_preparation_identity': ident(HERE / 'preparation.md'),
          'current_contact_identity': ident(HERE / 'execution-and-contact.md'),
          'current_scope_identity': ident(HERE / 'source-scope.json'),
          'current_projection_identity': ident(HERE / 'personal-reading-projection.json'),
          'original_problem': 'OPEN'}
OUTPUT.write_text(json.dumps(record, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({'checks': len(checks), 'differences': differences, 'verified_utc': record['verified_utc'],
                  'preparation': record['current_preparation_identity'],
                  'execution': record['current_contact_identity']}, ensure_ascii=False))
if differences:
    raise SystemExit('Identity differences require explicit resolution before freeze')
