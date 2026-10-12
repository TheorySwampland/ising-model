"""Self-written ACW review metadata only; no received code or mathematics."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import re
import sys

BASE = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/acw-review')
AUTHOR = Path('/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/next-original-p-response-frontier')
PREP = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/acw-review-preparation')
KEYS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')
ANCHORS = {
    'preparation-freeze.json': 'ab5ff69e8967350bea00406519a261f49ae512e63822aafc650b7246916ee000',
    'source-scope.json': 'b39a8eb373fed9ba6425b94bf7b58171048749766d7a2faee6efbb6410076cce',
    'preparation.md': '49b7a452ed2eca5d30d5d6d45e7bc607f9ef682687f05945f3d3ef4dc6b8cb72',
    'execution-and-contact.md': '99b8cf5090d4e3c0aeb832778bd475e7a7e13b6ab7ffa849fdea7403be4763d5',
    'direct-evidence-projection.json': '52682a0d34217b93f4165988a4b5ff700fa8a8fedd270edee9ffdd132a6821a6',
}

def now():
    return datetime.now(timezone.utc).isoformat()

def identity(data):
    data.decode('utf-8')
    return {
        'bytes': len(data), 'LF': data.count(b'\n'), 'CR': data.count(b'\r'),
        'final_LF': data.endswith(b'\n'), 'sha256': hashlib.sha256(data).hexdigest(),
        'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest(),
    }

def load(path):
    return json.loads(path.read_bytes())

def encode(value):
    return (json.dumps(value, ensure_ascii=False, indent=2) + '\n').encode()

def write_new(path, value):
    with path.open('xb') as handle:
        handle.write(encode(value))

def require(condition, label):
    if not condition:
        raise RuntimeError(label)

def direct_guard():
    author_freeze_data = (AUTHOR / 'acw-freeze.json').read_bytes()
    require(identity(author_freeze_data)['sha256'] == 'c6f8575cba5ced19ddf761deed5008bb301172e7d39f53c99b4988262a9869e3', 'author freeze identity')
    require((BASE / 'author-freeze.json').read_bytes() == author_freeze_data, 'author freeze copy')
    manifest = json.loads(author_freeze_data)
    intake = load(BASE / 'candidate-intake-corrected.json')
    initial = load(BASE / 'candidate-intake.json')
    old_scope = load(PREP / 'source-scope.json')
    old_rows = {row['original_path']: row for row in old_scope['canonical_records']}
    coverage = load(BASE / 'source-object-coverage.json')
    coverage_rows = {row['original_path']: row for row in coverage['direct_bound_objects']}
    require(intake['rows'] == initial['rows'], 'initial and corrected intake rows')
    require(identity((BASE / 'candidate-intake.json').read_bytes())['sha256'] == 'ec9f73054ddd48a8be5073dd935b88c7943011d2dcfc5466e0b23335b9397619', 'preserved initial intake')
    require(intake['external_bound_count'] == 7 and initial['external_bound_count'] == 0, 'actual counter correction')
    require(len(manifest['bound_objects']) == len(intake['rows']) == len(coverage_rows) == 34, 'direct object counts')
    old_matches = 0
    external_rows = []
    for entry, received in zip(manifest['bound_objects'], intake['rows']):
        path = Path(entry['path'])
        data = path.read_bytes()
        measured = identity(data)
        require(all(entry[key] == measured[key] for key in KEYS), f'author declaration {path}')
        require(received['original_path'] == str(path) and received['identity'] == measured, f'intake row {path}')
        require(Path(received['received_copy']).read_bytes() == data, f'copy bytes {path}')
        require(coverage_rows[str(path)]['identity'] == measured, f'coverage identity {path}')
        if str(path) in old_rows:
            prior = old_rows[str(path)]
            old_matches += 1
            require(Path(prior['local_copy']).read_bytes() == data, f'old own copy {path}')
            require(prior['identity'] == measured, f'old own identity {path}')
            current = coverage_rows[str(path)]
            require(current['prior_own_scope_anchor']['canonical_id'] == prior['canonical_id'], f'old canonical relation {path}')
            require(current['prior_prep_retained_contract'] == prior.get('retained_mathematical_contract'), f'old retained contract {path}')
            require(current['prior_prep_excluded_expansion'] == prior.get('excluded_claims_and_role_expansions'), f'old excluded claims {path}')
        external_rows.append({'kind': 'external-original-author-bound-object', 'path': str(path), **measured})
    require(old_matches == 18, 'old canonical match count')
    expected_author_set = {
        str(Path(row['path']).relative_to(AUTHOR))
        for row in manifest['bound_objects'] if row['kind'] == 'resident'
    } | {'acw-freeze.json'}
    actual_author_set = {str(path.relative_to(AUTHOR)) for path in AUTHOR.rglob('*') if path.is_file()}
    require(expected_author_set == actual_author_set and len(actual_author_set) == 28, 'author resident file set')
    require((AUTHOR / 'old-source-preparation-locators.json').read_bytes() == (PREP / 'old-source-preparation-locators.json').read_bytes(), 'pure old source locator equality')
    external_rows.append({'kind': 'external-original-author-freeze', 'path': str(AUTHOR / 'acw-freeze.json'), **identity(author_freeze_data)})
    anchor_records = []
    for name, digest in ANCHORS.items():
        path = PREP / name
        measured = identity(path.read_bytes())
        require(measured['sha256'] == digest, f'old immutable anchor {path}')
        anchor_records.append({'path': str(path), **measured})
        external_rows.append({'kind': 'external-own-frozen-preparation-anchor', 'path': str(path), **measured})
    scope_data = (BASE / 'source-object-coverage.json').read_bytes()
    require(identity(scope_data)['sha256'] == '39f7947fdcedcabe6db6dbfb969061944cedeaa5eaaa6ae107ad868eb0de7aa6', 'current clarified scope identity')
    inverse = json.loads(scope_data)
    inverse.pop('previous_scope_field_policy')
    reverse = {'prior_prep_retained_contract': 'adopted_contract', 'prior_prep_excluded_expansion': 'excluded_expansion'}
    renamed = 0
    for index, row in enumerate(inverse['direct_bound_objects']):
        if 'prior_own_scope_anchor' in row:
            inverse['direct_bound_objects'][index] = {reverse.get(key, key): value for key, value in row.items()}
            renamed += 1
    require(renamed == 18, 'scope clarification count')
    require(identity(encode(inverse))['sha256'] == '73546eb2485a1308c5bf2d11d318bce2b4cbc1b244baab35bb6da8aac00fd147', 'exact scope inverse')
    formula = load(BASE / 'formula-and-request-coverage.json')
    main_path = Path(formula['main_path'])
    main_lines = main_path.read_text(encoding='utf-8').splitlines()
    require(identity(main_path.read_bytes()) == formula['main_identity'], 'formula object target identity')
    extracted = [(match.group(1), index) for index, line in enumerate(main_lines, 1) for match in re.finditer(r'\\tag\{(ACW\d+)\}', line)]
    described = [(row['tag'], row['tag_LF']) for row in formula['all_tagged_formulas']]
    require(extracted == described and len(extracted) == 27, 'all exact formula tags and locations')
    flattened = [number for row in formula['all_main_prose'] for number in range(row['range'][0], row['range'][1] + 1)]
    require(flattened == list(range(1, 311)) and len(formula['all_main_prose']) == 20, 'all 310 lines in 20 consecutive prose groups')
    request_lines = (BASE / 'received-author' / 'complete-independent-review-request.md').read_text(encoding='utf-8').splitlines()
    require(len(formula['complete_request_groups']) == 10, 'all request groups')
    for row in formula['complete_request_groups']:
        require(request_lines[row['request_LF'] - 1] == row['complete_original_request'], f'complete request text {row["group"]}')
    require(formula['required_revisions'] == 0, 'recorded independent review disposition')
    require(len(external_rows) == 40 and len({row['path'] for row in external_rows}) == 40, '40 direct external binding paths')
    return {
        'direct_author_bound_objects': 34, 'author_resident_files_including_freeze': 28,
        'author_resident_bound_objects': 27, 'author_external_bound_objects': 7,
        'original_to_received_copy_pairs': 34, 'author_freeze_copy_pairs': 1,
        'old_own_source_original_copy_identity_relations': 18,
        'old_own_scope_retained_and_excluded_field_pairs': 18,
        'own_immutable_preparation_anchors': 5, 'pure_locator_comparison': 1,
        'preserved_initial_intake_and_count_correction': True,
        'source_scope_exact_inverse_label_check': True, 'clarified_scope_rows': 18,
        'formula_text_tags': 27, 'consecutive_prose_groups': 20,
        'main_LF_covered': 310, 'complete_request_texts': 10,
        'deep_WPV_bindings_or_other_transitive_old_sets_rechecked': False,
        'differences': [], 'anchor_identities': anchor_records,
    }, external_rows

def current_residents():
    return sorted((path for path in BASE.rglob('*') if path.is_file() and path.name != 'review-freeze.json'), key=str)

mode = sys.argv[1] if len(sys.argv) == 2 else ''
require(mode in ('check', 'freeze'), 'mode must be check or freeze')
require(not (BASE / 'review-freeze.json').exists(), 'review already frozen')
checks, external_bindings = direct_guard()
if mode == 'check':
    record = {
        'kind': 'ACW complete independent review final direct metadata guard',
        'actor': '/root/source_response_route', 'created_utc': now(),
        'own_current_UV_metadata_ordinal': 7,
        'verification_scope': checks,
        'resident_objects_at_this_check_before_this_record_and_final_readback': len(current_residents()),
        'readback_and_formula_checks_are_text_metadata_not_mathematical_programs': True,
        'semantic_reading_comes_from_actual_displays_and_prior_frozen_scope': True,
        'candidate_repairs': 0, 'old_object_writes': 0, 'remote_writes': 0,
        'received_helper_execution_import_source': 0, 'mathematical_programs': 0,
        'original_problem': 'OPEN',
    }
    write_new(BASE / 'final-verification.json', record)
    print(json.dumps({'stage': mode, 'created_utc': record['created_utc'], 'own_current_UV_metadata_ordinal': 7, 'differences': checks['differences'], 'record_identity': identity((BASE / 'final-verification.json').read_bytes())}))
else:
    require((BASE / 'final-verification.json').exists() and (BASE / 'final-readback.md').exists(), 'actual final verification and readback required')
    resident_bindings = []
    for path in current_residents():
        data = path.read_bytes()
        measured = identity(data)
        if path.suffix == '.json':
            json.loads(data)
        kind = 'resident-review-record'
        if path.suffix == '.py':
            kind = 'resident-self-written-metadata-helper-inert-for-recipient'
        elif 'received-author' in path.parts or 'received-external' in path.parts or path.name == 'author-freeze.json':
            kind = 'resident-immutable-received-copy'
        resident_bindings.append({'kind': kind, 'path': str(path), **measured})
    frozen = {
        'freeze_id': 'ACW-v1-complete-independent-nonauthor-review',
        'frozen_utc': now(), 'reviewer': '/root/source_response_route',
        'candidate_new_proof_author': '/root/main_frontier_audit',
        'reviewer_is_candidate_author': False,
        'current_verdict': 'PASS within stated scope',
        'required_revisions': 0, 'optional_revisions_requested': 0,
        'blockers': 0, 'unresolved_objections': 0, 'reviewer_candidate_repairs': 0,
        'one_continuous_independent_ACW_review': True,
        'new_ancestor_votes': 0, 'original_problem': 'OPEN',
        'review_report': str(BASE / 'complete-independent-review.md'),
        'complete_formula_and_request_coverage': str(BASE / 'formula-and-request-coverage.json'),
        'actual_source_scope': str(BASE / 'source-object-coverage.json'),
        'actual_readback': str(BASE / 'final-readback.md'),
        'candidate_author_freeze_sha256': 'c6f8575cba5ced19ddf761deed5008bb301172e7d39f53c99b4988262a9869e3',
        'candidate_main_sha256': 'd473115c78a028e7922e7a6e0fa96a18fa5929082df3bd70a29efc7e43c44e3c',
        'preparation_frozen_before_candidate': True,
        'own_preparation_freeze_sha256': ANCHORS['preparation-freeze.json'],
        'binding_policy': 'Exact direct absolute objects only; excludes this manifest. Old source and candidate objects are unchanged. External original objects and five own old preparation anchors are bound; no inherited or newly claimed full transitive metadata check. Received and self-written helper bodies are inert for recipients.',
        'scope_policy': 'The complete analytic review covers the 310-LF candidate, all 27 formula tags, all unnumbered proofs and 10 request groups. Fourteen old complete mathematical objects are personally reused by exact identity; three old WPV evidence objects retain only the explicitly recorded prior selected semantic scope. This is not author acceptance, publication or a proof of the original problem.',
        'current_metadata_execution': {
            'own_successful_UV_metadata_operations_including_this_freeze': 8,
            'UV_failures': 0, 'recovered_display_incidents': 2,
            'recovered_operation_failures': 2, 'initial_aggregate_count_correction': 1,
            'prefreeze_own_scope_label_clarification': 1,
            'mathematical_programs': 0, 'received_helper_execution_import_source': 0,
            'remote_GETs': 0, 'remote_writes': 0, 'old_object_writes': 0,
        },
        'final_repeated_direct_guard_summary': {key: value for key, value in checks.items() if key != 'anchor_identities'},
        'resident_bound_count': len(resident_bindings),
        'resident_files_including_this_freeze': len(resident_bindings) + 1,
        'external_bound_count': len(external_bindings),
        'bound_count': len(resident_bindings) + len(external_bindings),
        'bound_objects': resident_bindings + external_bindings,
    }
    write_new(BASE / 'review-freeze.json', frozen)
    mismatches = []
    for entry in frozen['bound_objects']:
        measured = identity(Path(entry['path']).read_bytes())
        if any(entry[key] != measured[key] for key in KEYS):
            mismatches.append(entry['path'])
    actual_set = {str(path) for path in BASE.rglob('*') if path.is_file()}
    expected_set = {row['path'] for row in resident_bindings} | {str(BASE / 'review-freeze.json')}
    require(not mismatches and actual_set == expected_set, 'postfreeze identity or resident set mismatch')
    print(json.dumps({
        'stage': mode, 'frozen_utc': frozen['frozen_utc'], 'own_current_UV_metadata_ordinal': 8,
        'bound_count': frozen['bound_count'], 'resident_bound_count': len(resident_bindings),
        'resident_files_including_freeze': len(actual_set), 'external_bound_count': len(external_bindings),
        'postfreeze_differences': mismatches, 'postfreeze_resident_set_differences': [],
        'freeze_identity': identity((BASE / 'review-freeze.json').read_bytes()),
        'report_identity': identity((BASE / 'complete-independent-review.md').read_bytes()),
        'readback_identity': identity((BASE / 'final-readback.md').read_bytes()),
        'execution_identity': identity((BASE / 'execution-and-contact.md').read_bytes()),
        'source_scope_identity': identity((BASE / 'source-object-coverage.json').read_bytes()),
    }))
