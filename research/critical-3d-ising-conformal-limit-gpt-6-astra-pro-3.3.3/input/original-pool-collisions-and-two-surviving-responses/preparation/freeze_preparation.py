"""Self-written PCR old-source freeze metadata. No received helper or mathematical program."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import sys

DEST = Path('/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/pcr-review-preparation')
LTS = Path('/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/lts-review-author-acceptance')
LOCATOR = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/qpf-geometric-response-route/old-source-locators.json')
FIELDS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')


def identity(path):
    data = Path(path).read_bytes()
    data.decode('utf-8')
    return {'bytes': len(data), 'LF': data.count(b'\n'), 'CR': data.count(b'\r'),
            'final_LF': data.endswith(b'\n'), 'sha256': hashlib.sha256(data).hexdigest(),
            'git_blob': hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()}


def equal(expected, actual):
    assert all(expected[key] == actual[key] for key in FIELDS)


def load(name):
    return json.loads((DEST/name).read_text())


def write_new(name, value):
    with (DEST/name).open('x', encoding='utf-8') as stream:
        json.dump(value, stream, ensure_ascii=False, indent=2)
        stream.write('\n')


def resolve_member_path(authority, row):
    path = Path(row['path'])
    return str(path if path.is_absolute() else Path(authority).parent/path)


def source_guards():
    intake, reuse = load('source-intake-verification.json'), load('own-reuse-verification.json')
    coverage, pause, resume = load('source-reading-coverage.json'), load('pause-for-lts-author-response.json'), load('resume-after-lts-author-response.json')
    bound = {}

    def add(path, expected, role):
        path = str(Path(path))
        actual = identity(path)
        equal(expected, actual)
        if path not in bound:
            bound[path] = {'path': path, 'identity': actual, 'roles': []}
        assert bound[path]['identity'] == actual
        if role not in bound[path]['roles']:
            bound[path]['roles'].append(role)

    add(LOCATOR, intake['locator_identity'], 'Only formally offered PCR pure old-source locator; full245 read')
    equal(intake['locator_identity'], identity(DEST/'received-old-source-locators.json'))
    authorities = {}
    for record in intake['authority_records']:
        add(record['path'], record['identity'], 'Exact old authority identity; selected members only')
        authorities[record['path']] = json.loads(Path(record['path']).read_text())
    for record in intake['source_records']:
        add(record['path'], record['identity'], 'Exact offered old source: '+record['label'])
        if record['copy']:
            equal(record['identity'], identity(record['copy']))
        members = authorities[record['old_direct_authority']][record['authority_member_array']]
        assert record['selected_original_binding'] in members
        assert resolve_member_path(record['old_direct_authority'], record['selected_original_binding']) == record['path']

    own_authorities = {}
    own_arrays = {}
    scope_member_count = 0
    for anchor in reuse['own_anchor_records']:
        add(anchor['freeze_path'], anchor['freeze_identity'], 'Own exact prior freeze identity; no recursive replay')
        add(anchor['scope_path'], anchor['scope_identity'], 'Own exact prior source-reading evidence')
        authority = json.loads(Path(anchor['freeze_path']).read_text())
        own_authorities[anchor['freeze_path']] = authority
        own_arrays[anchor['freeze_path']] = anchor['member_array']
        matches = [row for row in authority[anchor['member_array']]
                   if resolve_member_path(anchor['freeze_path'], row) == anchor['scope_path']]
        assert len(matches) == 1
        equal(matches[0].get('identity', matches[0]), anchor['scope_identity'])
        scope_member_count += 1
    for record in reuse['reuse_records']:
        add(record['own_previous_exact_path'], record['identity'], 'Exact same-person prior full-read body: '+record['label'])
        members = own_authorities[record['own_freeze']][own_arrays[record['own_freeze']]]
        assert record['exact_prior_binding'] in members
        assert resolve_member_path(record['own_freeze'], record['exact_prior_binding']) == record['own_previous_exact_path']

    old_by_label = {record['label']: record for record in reuse['reuse_records']}
    assert len(coverage['records']) == 19
    for record, old in zip(coverage['records'], intake['source_records'], strict=True):
        assert record['record'] == old['record']
        assert record['path'] == old['path']
        assert record['identity'] == old['identity']
        embedded = record['prior_same_person_exact_reading_join']
        if embedded is not None:
            assert embedded == old_by_label[record['label_as_received']]
    for record in pause['all_current_files_before_this_pause']:
        equal(record['identity'], identity(record['path']))
    equal(resume['prior_pause']['identity'], identity(resume['prior_pause']['path']))

    lts_freeze_path = LTS/'acceptance-freeze.json'
    add(lts_freeze_path, resume['completed_LTS_acceptance_freeze']['identity'], 'Completed intervening LTS author-response chronology only')
    lts = json.loads(lts_freeze_path.read_text())
    for name in ('author-acceptance.md', 'reading-and-execution.md', 'final-readback.md'):
        path = str(LTS/name)
        members = [row for row in lts['bound_objects'] if row['path'] == path]
        assert len(members) == 1
        add(path, members[0], 'Actually read LTS author response; contact/role history, not extra PCR proof premise')
    return sorted(bound.values(), key=lambda row: row['path']), {
        'offered_sources': 19, 'new_exact_QPF_copies': 3,
        'selected_offered_authority_members': 19, 'old_authority_identities': 3,
        'same_person_exact_body_joins': 16, 'own_freeze_identities': 5,
        'own_scope_members': scope_member_count, 'embedded_reuse_equalities': 16,
        'paused_file_identities': 11, 'intervening_LTS_freeze_identities': 1,
        'intervening_LTS_selected_response_members': 3,
        'whole_LTS105_or_old136_93_159_sets_replayed': False,
        'differences': 0,
    }


def resident_files():
    return sorted(path for path in DEST.rglob('*') if path.is_file())


action = sys.argv[1]
if action == 'precheck':
    assert not (DEST/'prefreeze-verification.json').exists()
    assert not (DEST/'final-readback.md').exists()
    assert not (DEST/'preparation-freeze.json').exists()
    external, guards = source_guards()
    files = resident_files()
    for path in files:
        assert not any(byte < 32 and byte not in (9,10,13) for byte in path.read_bytes())
    result = {
        'actor': '/root/main_frontier_audit',
        'checked_utc': datetime.now(timezone.utc).isoformat(),
        'stage': 'Independent old-source preparation only',
        'direct_relationship_guards': guards,
        'external_objects': external, 'external_object_count': len(external),
        'current_file_snapshot': [{'path': str(path), 'identity': identity(path)} for path in files],
        'current_file_count_before_result': len(files),
        'unexpected_control_bytes': 0, 'differences': 0,
        'PCR_candidate_contact': False, 'PCR_verdict': None,
        'new_review_votes': 0, 'mathematical_programs': 0,
        'received_helpers_executed_imported_sourced': 0,
        'original_problem': 'OPEN',
    }
    write_new('prefreeze-verification.json', result)
    print(json.dumps({key:value for key,value in result.items() if key not in ('external_objects','current_file_snapshot')}, ensure_ascii=False))
elif action == 'freeze':
    pre = load('prefreeze-verification.json')
    assert (DEST/'final-readback.md').exists()
    assert not (DEST/'preparation-freeze.json').exists()
    for record in pre['current_file_snapshot']:
        equal(record['identity'], identity(record['path']))
    external, guards = source_guards()
    assert external == pre['external_objects']
    assert guards == pre['direct_relationship_guards']
    files = resident_files()
    expected = {record['path'] for record in pre['current_file_snapshot']} | {str(DEST/'prefreeze-verification.json'), str(DEST/'final-readback.md')}
    assert {str(path) for path in files} == expected
    resident = [{'path': str(path), 'identity': identity(path), 'residency': 'resident',
                 'roles': ['Actual source-preparation reading/identity/contact record or exact old QPF body copy']} for path in files]
    bound = resident+[{**record, 'residency': 'external'} for record in external]
    result = {
        'title': 'Independent PCR old-source preparation frozen before complete candidate handoff',
        'actor': '/root/main_frontier_audit',
        'frozen_utc': datetime.now(timezone.utc).isoformat(),
        'phase': 'Old-source preparation only; not PCR or ancestor independent review',
        'source_objects': 19, 'new_complete_objects': 3, 'new_complete_LF': 649,
        'same_person_complete_reuses': 16, 'reused_complete_LF': 3688,
        'pure_locator_full_read_LF': 245,
        'source_scope': 'Exact old original-law/current/color-feedback/whole-pool/attachment-cost contracts; no positive response or spatial-stage floor inferred',
        'interruption': 'Complete LTS author response formally handed off before PCR resumed; exact pending and resume history retained',
        'PCR_new_main_formulas_request_formation_freeze_read': False,
        'root_PCR_candidate_intake_read': False, 'PCR_verdict': None,
        'new_PCR_or_ancestor_votes': 0, 'PCR_proof_contributions': 0,
        'blind_review_claim': False, 'other_actor_reading_or_checks_inherited': False,
        'current_PCR_failed_commands': 0, 'current_PCR_clipped_displays': 0,
        'historical_wording_clarifications': 1,
        'mathematical_programs': 0, 'received_helpers_executed_imported_sourced': 0,
        'new_repository_or_primary_GETs': 0, 'old_frozen_or_peer_or_remote_writes': 0,
        'direct_guards': guards,
        'bound_objects': bound, 'binding_count': len(bound),
        'resident_binding_count': len(resident), 'external_binding_count': len(external),
        'resident_files_including_freeze': sorted([str(path.relative_to(DEST)) for path in files]+['preparation-freeze.json']),
        'resident_file_count_including_freeze': len(files)+1,
        'freeze_excludes_its_own_hash': True, 'original_problem': 'OPEN',
    }
    write_new('preparation-freeze.json', result)
    print(json.dumps({'frozen_utc': result['frozen_utc'], 'freeze': identity(DEST/'preparation-freeze.json'),
                      'binding_count': len(bound), 'resident_binding_count': len(resident),
                      'external_binding_count': len(external), 'resident_files': len(files)+1}, ensure_ascii=False))
elif action == 'verify':
    freeze_path = DEST/'preparation-freeze.json'
    freeze = load('preparation-freeze.json')
    for record in freeze['bound_objects']:
        equal(record['identity'], identity(record['path']))
    assert sorted(str(path.relative_to(DEST)) for path in resident_files()) == freeze['resident_files_including_freeze']
    print(json.dumps({'verified_utc': datetime.now(timezone.utc).isoformat(),
                      'freeze': identity(freeze_path), 'binding_count': len(freeze['bound_objects']),
                      'resident_files': len(resident_files()), 'differences': 0,
                      'PCR_candidate_contact': False, 'new_review_votes': 0}, ensure_ascii=False))
else:
    raise SystemExit('Only precheck, freeze and verify actions are defined')
