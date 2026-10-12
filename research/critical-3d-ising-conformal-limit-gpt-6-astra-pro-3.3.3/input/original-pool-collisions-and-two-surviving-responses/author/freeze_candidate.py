"""Self-written candidate identity freeze only. No received code is imported."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

route = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/qpf-geometric-response-route')
out = route / 'candidate-freeze.json'
assert not out.exists()

def identity(path):
    data = path.read_bytes()
    data.decode('utf-8')
    return {'path': str(path), 'bytes': len(data), 'LF': data.count(b'\n'),
            'CR': data.count(b'\r'), 'final_LF': data.endswith(b'\n'),
            'sha256': hashlib.sha256(data).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()}

verification_path = route / 'final-verification.json'
assert identity(verification_path)['sha256'] == 'cea1f546cfb2f4fc57153d4018739a14ebd79d4b6deeaf5a708ba588c1c6040b'
verification = json.loads(verification_path.read_text())
for row in verification['phase3_to_current_core']:
    assert identity(Path(row['current_identity']['path'])) == row['current_identity']
assert identity(Path(verification['main']['path'])) == verification['main']
assert identity(Path(verification['phase3_snapshot']['path'])) == verification['phase3_snapshot']
prep_path = Path(verification['source_checkpoint']['path'])
assert identity(prep_path) == verification['source_checkpoint']
prep = json.loads(prep_path.read_text())
for row in prep['bound_objects']:
    assert identity(Path(row['path'])) == {k: v for k, v in row.items() if k != 'kind'}
assert sorted(p.name for p in prep_path.parent.iterdir() if p.is_file()) == sorted(prep['resident_files_including_freeze'])

locators = json.loads((route / 'old-source-locators.json').read_text())
external = []
for row in locators['objects'] + locators['old_authority_identities']:
    path = Path(row['path'])
    actual = identity(path)
    assert not path.is_relative_to(route)
    assert all(actual[k] == row[k] for k in actual)
    external.append({**actual, 'kind': 'external old source or direct authority'})
assert len(external) == len({r['path'] for r in external}) == 22
resident_paths = sorted(p for p in route.rglob('*') if p.is_file())
assert out not in resident_paths
resident = [{**identity(p), 'kind': 'resident'} for p in resident_paths]
assert len(resident) == 19
bound = resident + external
assert len(bound) == len({r['path'] for r in bound}) == 41

doc = {
    'kind': 'PCR-v1 complete new-author candidate freeze; no independent verdict',
    'frozen_utc': datetime.now(timezone.utc).isoformat(),
    'directory': str(route),
    'main': verification['main'],
    'new_proof_author': '/root/source_response_route',
    'root_role': 'Task, topic-overlap and eventual review/publication coordination only; no new PCR proof step or review vote.',
    'independent_reviews': 0,
    'original_problem': 'OPEN',
    'source_checkpoint': verification['source_checkpoint'],
    'source_chronology': 'Informal new algebra began during actual old-source rereads before the author source checkpoint; this is not blind nonauthor preparation.',
    'pure_old_source_locator': identity(route / 'old-source-locators.json'),
    'complete_review_request': identity(route / 'complete-independent-review-request.md'),
    'source_scope': identity(route / 'source-preparation/source-scope.json'),
    'author_coverage': identity(route / 'author-formula-and-request-coverage.json'),
    'author_readback': identity(route / 'author-readback.md'),
    'final_direct_verification': identity(verification_path),
    'resident_bound_count': len(resident),
    'external_bound_count': len(external),
    'bound_count': len(bound),
    'resident_file_count_including_freeze': len(resident) + 1,
    'resident_relative_paths_including_freeze': sorted([str(p.relative_to(route)) for p in resident_paths] + [out.name]),
    'bound_objects': bound,
    'verification_scope': {
        'direct_old_sources_and_authorities': 22,
        'selected_own_old_member_relations': 19,
        'source_checkpoint_bindings': 28,
        'source_checkpoint_resident_set': 6,
        'formula_displays': 27,
        'complete_request_groups': 10,
        'continuous_main_lines': [1, 310],
        'whole_ancestor_recheck_claimed': False,
        'phase3_execution_identity': 'Historical earlier 24-LF record; current 27-LF identity is explicitly compared in final-verification.json and bound here.',
        'differences': []
    },
    'execution': {
        'self_written_UV_metadata_ordinal': 5,
        'successful_metadata_through_this_operation': 5,
        'failed_UV_executions': 0,
        'mathematical_programs': 0,
        'received_helper_execution_import_source': 0,
        'new_GET': 0,
        'remote_writes': 0,
        'old_object_writes': 0,
        'display_clipping_before_freeze': 0,
        'recovered_wrong_basename': 1,
        'recovered_JS_pre_execution_syntax_failure': 1
    },
    'reading_scope': 'Complete main, formulas and unnumbered arguments plus all actual source/formation/role/request/coverage/readback records as stated in author-readback.md. Identity checks do not imply additional source reading.',
    'postwrite_verification_method': 'The same executed script rereads this manifest, hashes every direct binding and compares the exact resident file set before reporting success.',
    'received_helpers': 'Inert source/metadata only; recipients must not execute or import them.',
    'publication': 'None by this actor; root is the sole remote publisher.'
}
out.write_text(json.dumps(doc, ensure_ascii=False, indent=2) + '\n')
saved = json.loads(out.read_text())
assert saved == doc
for row in saved['bound_objects']:
    assert identity(Path(row['path'])) == {k: v for k, v in row.items() if k != 'kind'}
actual_set = sorted(str(p.relative_to(route)) for p in route.rglob('*') if p.is_file())
assert actual_set == saved['resident_relative_paths_including_freeze']
print(json.dumps({'freeze': identity(out), 'main': verification['main'],
                  'locators': identity(route / 'old-source-locators.json'),
                  'request': identity(route / 'complete-independent-review-request.md'),
                  'author_readback': identity(route / 'author-readback.md'),
                  'bound_objects': len(bound), 'resident_including_freeze': len(actual_set),
                  'postwrite_bound_differences': [], 'postwrite_set_equal': True},
                 ensure_ascii=False))
