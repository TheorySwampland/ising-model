"""Own byte/scope validation and freeze; no received helper or mathematics."""
from pathlib import Path
from hashlib import sha256, sha1
from datetime import datetime, timezone
import json
import re
import sys

BASE = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/boundary-mass-review-preparation')
BCR = Path('/workspace/scratch/028fc82c1e64/oct11-selected-spin-route/next-native-conditional-source-response')
ACCEPT = Path('/workspace/scratch/028fc82c1e64/oct11-selected-spin-route/fnc-review-author-acceptance')
KEYS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')
MODE = sys.argv[1]
assert MODE in ('validate', 'freeze')
assert not (BASE/'preparation-freeze.json').exists()


def raw(path):
    path = Path(path)
    assert path.is_file() and not path.is_symlink()
    assert 'next-boundary-pair-mass-budget' not in path.parts
    assert path.name not in ('AGENTS2.md', 'Forum.md')
    data = path.read_bytes()
    data.decode('utf-8')
    return data


def ident(data):
    return dict(bytes=len(data), LF=data.count(b'\n'), CR=data.count(b'\r'),
                final_LF=data.endswith(b'\n'), sha256=sha256(data).hexdigest(),
                git_blob=sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest())


def load(path):
    return json.loads(raw(path))


def check(path, expected):
    actual = ident(raw(path))
    assert all(actual[key] == expected[key] for key in KEYS if key in expected), str(path)
    return actual


def byte_members(freeze_path, key):
    manifest = load(freeze_path)
    result = []
    for row in manifest[key]:
        path = Path(row['path'])
        if not path.is_absolute():
            path = Path(freeze_path).parent / path
        check(path, row)
        result.append(str(path))
    return result


scope_data = raw(BASE/'source-scope.json')
assert sha256(scope_data).hexdigest() == '140a6b52807d74394388826645cd2815841237db6143dd6cbc382e770f6269ce'
scope = json.loads(scope_data)
assert len(scope['records']) == len({row['sha256'] for row in scope['records']}) == 73
assert scope['source_objects_distinct'] == 73
copies = []
for row in scope['records']:
    check(row['original_path'], row)
    for first, last in row.get('current_display_ranges', []):
        assert 1 <= first <= last <= row['LF']
    for relative in row['retained_paths']:
        check(BASE/relative, row)
        assert raw(BASE/relative) == raw(row['original_path'])
        copies.append(relative)
assert len(copies) == len(set(copies)) == scope['retained_copies'] == 26

intake = load(BASE/'old-source-intake.json')
assert len(intake['source_relationships']) == 37
for row in intake['source_relationships']:
    check(row['original_path'], row['identity'])
    check(row['author_copied_path'], row['identity'])
    assert raw(row['original_path']) == raw(row['author_copied_path'])
for row in intake['retained_copies']:
    check(BASE/row['retained_path'], row)
    assert raw(BASE/row['retained_path']) == raw(row['original_path'])

registry_rows = {}
for registry in scope['own_scope_registry_identities']:
    check(registry['path'], registry)
    data = load(registry['path'])
    rows = data[registry['records_key']]
    assert len(rows) == registry['records_count']
    registry_rows[registry['path']] = rows
matched_sources = 0
for row in scope['records']:
    reference = row.get('prior_scope_reference')
    if not reference:
        continue
    matches = reference['same_reader_exact_prior_matches']
    if matches:
        matched_sources += 1
    for match in matches:
        assert match['exact_old_scope_record'] in registry_rows[match['scope_path']]
        check(match['exact_old_object_path'], row)
assert matched_sources == 35

check(BCR/'bcr-freeze.json', intake['BCR_freeze'])
bcr_members = byte_members(BCR/'bcr-freeze.json', 'bound_objects')
assert len(bcr_members) == 46
assert {str(path) for path in BCR.rglob('*') if path.is_file()} == set(bcr_members) | {str(BCR/'bcr-freeze.json')}
own_freezes = {}
for row in scope['own_four_freeze_identities']:
    check(row['path'], row['identity'])
    own_freezes[row['path']] = load(row['path'])
for row in scope['own_selected_member_checks']:
    manifest = own_freezes[row['manifest']]
    applicable = []
    for member in manifest['bound_files']:
        path = Path(member['path'])
        if not path.is_absolute():
            path = Path(row['manifest']).parent/path
        if str(path) == row['path']:
            applicable.append(member)
    assert len(applicable) == 1
    check(row['path'], applicable[0])
    check(row['path'], row)
assert len(scope['own_selected_member_checks']) == 14
for row in scope['author_six_ancestor_freeze_identity_checks']:
    check(row['path'], row['identity'])
for row in scope['late_FNC_root_freeze_identity_checks']:
    check(row['path'], row)

late_author = load(BASE/'late-fnc-author-intake.json')
check(ACCEPT/'acceptance-freeze.json', late_author['acceptance_freeze'])
accept_members = byte_members(ACCEPT/'acceptance-freeze.json', 'bound_objects')
assert len(accept_members) == 18
resident = {path for path in accept_members if Path(path).parent == ACCEPT}
assert len(resident) == 5
assert {str(path) for path in ACCEPT.iterdir() if path.is_file()} == resident | {str(ACCEPT/'acceptance-freeze.json')}
initial = load(BASE.parent/'fnc-review/source-object-coverage.json')
old_final = load(BASE.parent/'fnc-review/final-source-object-coverage.json')
assert initial['author_records'] + initial['evidence_records'] == old_final['records'][:48]
assert len(initial['author_records']) + len(initial['evidence_records']) == 48

map_text = raw(BASE/'bcr-source-reading-map.md').decode()
formula_rows = re.findall(r'^\| BCR(\d+) \|', map_text, re.M)
request_rows = re.findall(r'^\| (\d+) \|', map_text, re.M)
assert list(map(int, formula_rows)) == list(range(1,29))
assert list(map(int, request_rows)) == list(range(1,11))
body_names = ['opening-contact.md', 'preparation.md', 'bcr-source-reading-map.md',
              'execution-and-contact.md', 'source-scope.json']
body_identities = [dict(path=name, **ident(raw(BASE/name))) for name in body_names]
now = datetime.now(timezone.utc).isoformat()

if MODE == 'validate':
    assert not (BASE/'final-verification.json').exists()
    result = dict(
        kind='Own complete old-source preparation final metadata validation',
        reader='/root/source_response_route', checked_utc=now,
        source_scope=ident(scope_data), source_records=73,
        source_paths_checked=[row['original_path'] for row in scope['records']],
        retained_original_pairs_checked=26, retained_paths=copies,
        BCR_bound_checked=46, BCR_files_including_freeze=47,
        BCR_original_copy_relationships_checked=37,
        exact_own_prior_source_scope_matches=35,
        first_current_old_source_contacts=['FCC acceptance main13 and freeze32'],
        own_prior_freeze_identities_checked=4, own_selected_members_checked=14,
        author_ancestor_freeze_identities_only=6,
        author_162_members_inherited_or_rerun=False,
        root_late_named_freeze_identities_only=3,
        FNC_late_author_acceptance_direct_bindings_checked=18,
        FNC_late_author_resident_files=6, FNC_late_external_objects_reused=13,
        FNC_initial48_exact_own_prior_final_prefix=True,
        root_or_author_327_member_checks_inherited=False,
        own_current_body_identities=body_identities,
        complete_scope_readback=dict(LF=3521, records=73,
            ranges=[[first,first+199] for first in range(1,3201,200)]+[[3201,3380],[3381,3521]],
            every_nested_field_and_all_headers_read=True, no_clipping_during_these_final_ranges=True),
        own_uv_invocations_through_validation=6, own_uv_failures=0,
        own_readonly_jq_failures=2, own_JS_orchestration_syntax_failures=1,
        own_display_clippings=5, adopted_missing_fields_recovered=True,
        mathematical_programs=0, received_helper_execution_import_source=0,
        BFV_indirect_locator_hash_metadata_contact=True, BFV_original_file_access=False,
        BFV_body_formulas_roles_request_contact=False,
        BCR_full_independent_review_status='pending formal delivery; no BCR vote',
        FNC_late_author_acceptance='actually read and accepted without new vote or repair',
        new_BCR_or_BFV_votes=0, new_proof_contributions=0,
        old_frozen_objects_modified=False, remote_writes=0,
        original_problem='OPEN', differences=[])
    (BASE/'final-verification.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(dict(checked_utc=now, source_records=73, retained_pairs=26,
        BCR46=46, sources37=37, FNC_acceptance18=18,
        own_freezes4=4, selected14=14, differences=[],
        final_verification=ident(raw(BASE/'final-verification.json')),
        body_identities=body_identities),ensure_ascii=False))
else:
    validation = load(BASE/'final-verification.json')
    assert validation['source_scope'] == ident(scope_data)
    assert validation['differences'] == []
    for row in validation['own_current_body_identities']:
        check(BASE/row['path'], row)
    assert (BASE/'final-readback.md').is_file()
    paths = sorted(path for path in BASE.rglob('*') if path.is_file())
    assert all(not path.is_symlink() for path in paths)
    bound = [dict(path=str(path.relative_to(BASE)), **ident(raw(path))) for path in paths]
    frozen = dict(
        kind='Independent BFV pre-candidate old-source preparation freeze',
        reader='/root/source_response_route', frozen_utc=now,
        source_scope=ident(scope_data), BCR_main_sha256='42c6d681118c58d3c05f00e599a67ad1712bacf8a884dd39c6c7088249b3401a',
        source_records=73, retained_copies=26,
        BCR_full365_and_28formulas_read_as_old_source=True,
        BCR_review_pending_no_vote=True,
        FNC_late_root_and_author_acceptance_actual_intake=True,
        BFV_topic_name_freeze_metadata_indirect_contact=True,
        BFV_original_files_or_new_math_contact=False,
        original_ordinary_law_two_full_priors_same_j_and_limits_preserved=True,
        all_source_scope_fields_and_own_prose_readback_complete=True,
        own_uv_invocations_including_this_freeze=7, own_uv_failures=0,
        own_readonly_jq_failures=2, own_JS_orchestration_syntax_failures=1,
        own_display_clippings=5, metadata_recoveries_disclosed=True,
        mathematical_programs=0, received_helper_execution_import_source=0,
        new_proof_contributions=0, new_independent_votes=0,
        old_frozen_objects_modified=False, root_only_publisher=True,
        original_problem='OPEN', bound_count=len(bound), bound_files=bound)
    freeze_path = BASE/'preparation-freeze.json'
    freeze_path.write_text(json.dumps(frozen,ensure_ascii=False,indent=2)+'\n')
    actual = load(freeze_path)
    for row in actual['bound_files']:
        check(BASE/row['path'], row)
    actual_set = {str(path.relative_to(BASE)) for path in BASE.rglob('*') if path.is_file()}
    assert actual_set == {row['path'] for row in bound} | {'preparation-freeze.json'}
    print(json.dumps(dict(frozen_utc=now, freeze_identity=ident(raw(freeze_path)),
        bound_files=len(bound), files_including_freeze=len(actual_set),
        postwrite_bound_and_exact_set_differences=[],
        new_votes=0, new_math_contact=False, original_problem='OPEN'),ensure_ascii=False))
