"""Self-written PCR review metadata only; never execute received code or mathematics."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import re
import sys

ROOT = Path('/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/pcr-review')
AUTHOR = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/qpf-geometric-response-route')
PREP = Path('/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/pcr-review-preparation')
KEYS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')
FC_SHA = '320862619ac0a8f44915dab2ffbc4772a7d2ac98978785ad9c646f800a5a951c'
PREP_SHA = '586ceeebf2d114c89e63cad56c19d4451ee2c699b63163e75bd990c0e46e953a'
MAIN = 'original-unit-pool-collisions-and-two-surviving-responses.md'


def now():
    return datetime.now(timezone.utc).isoformat()


def ident(path):
    data = Path(path).read_bytes()
    data.decode('utf-8')
    return {'bytes': len(data), 'LF': data.count(b'\n'), 'CR': data.count(b'\r'),
            'final_LF': data.endswith(b'\n'), 'sha256': hashlib.sha256(data).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()}


def read(path):
    return json.loads(Path(path).read_text())


def dump_new(path, obj):
    path = Path(path)
    assert path.parent == ROOT
    with path.open('x') as out:
        out.write(json.dumps(obj, ensure_ascii=False, indent=2) + '\n')


def expect(path, declared):
    actual = ident(path)
    expected = declared.get('identity', declared)
    assert all(k in expected for k in ('bytes', 'LF', 'sha256', 'git_blob')), str(path)
    assert all(actual[k] == expected[k] for k in KEYS if k in expected), str(path)
    return actual


def file_set(directory):
    paths = list(Path(directory).rglob('*'))
    assert not any(p.is_symlink() for p in paths)
    return sorted(str(p.relative_to(directory)) for p in paths if p.is_file())


def direct_guard():
    assert ident(AUTHOR/'candidate-freeze.json')['sha256'] == FC_SHA
    assert ident(PREP/'preparation-freeze.json')['sha256'] == PREP_SHA
    fc = read(AUTHOR/'candidate-freeze.json')
    receipt = read(ROOT/'candidate-intake-verification.json')
    oldcheck = read(ROOT/'received-metadata-verification.json')
    objects = read(ROOT/'source-and-object-coverage.json')
    coverage = read(ROOT/'formula-prose-request-coverage.json')
    prep = read(PREP/'preparation-freeze.json')
    prep_members = {r['path']: r for r in prep['bound_objects']}
    own_sources = read(PREP/'source-reading-coverage.json')['records']
    author_map = {r['path']: r for r in fc['bound_objects']}
    assert len(author_map) == 41
    for row in receipt['candidate_bindings']:
        got = expect(row['path'], row)
        expect(row['path'], author_map[row['path']])
        assert got == row['identity']
    assert len(receipt['candidate_bindings']) == 41
    assert file_set(AUTHOR) == fc['resident_relative_paths_including_freeze']
    assert file_set(ROOT/'received-candidate') == receipt['candidate_resident_files']
    assert len(receipt['exact_candidate_copies']) == 20
    for row in receipt['exact_candidate_copies']:
        expect(row['source'], row)
        expect(row['copy'], row)
        assert Path(row['source']).read_bytes() == Path(row['copy']).read_bytes()
    expect(AUTHOR/'candidate-freeze.json', receipt['candidate_freeze'])
    expect(PREP/'preparation-freeze.json', receipt['own_preparation_freeze'])
    for row in receipt['own_selected_preparation_evidence']:
        expect(row['path'], row)
        expect(row['path'], prep_members[row['path']])
    assert len(receipt['own_selected_preparation_evidence']) == 3
    checkpoint = read(AUTHOR/'source-preparation/preparation-freeze.json')
    assert len(checkpoint['bound_objects']) == 28
    for row in checkpoint['bound_objects']:
        actual = expect(row['path'], row)
        assert actual == expect(row['path'], author_map[row['path']])
    assert file_set(AUTHOR/'source-preparation') == oldcheck['checkpoint_resident_files']
    assert len(oldcheck['checkpoint_resident_files']) == 6
    assert len(objects['old_sources']) == len(own_sources) == 19
    for row in objects['old_sources']:
        prior = own_sources[row['own_preparation_record'] - 1]
        assert prior['path'] == row['path'] and prior['identity'] == row['identity']
        assert prior['same_actor_complete_body_understanding'] is True
        assert row['prior_complete_same_person_reading'] is True
        expect(row['path'], row)
        expect(row['path'], author_map[row['path']])
    direct_paths = set()
    for row in objects['candidate_objects']:
        assert expect(row['original_path'], row) == expect(row['received_copy'], row)
        direct_paths.add(row['original_path'])
    for row in objects['old_sources'] + objects['old_authorities']:
        expect(row['path'], row)
        direct_paths.add(row['path'])
    assert direct_paths == set(author_map) | {str(AUTHOR/'candidate-freeze.json')}
    assert len(objects['candidate_objects']) == 20 and len(objects['old_authorities']) == 3
    lines = (AUTHOR/MAIN).read_text().splitlines()
    assert len(lines) == 310
    assert len(coverage['formulas']) == 27
    for index, row in enumerate(coverage['formulas'], 1):
        assert row['tag'] == 'PCR' + str(index)
        literal = '\n'.join(lines[row['start_LF'] - 1:row['end_LF']])
        assert literal == row['actual_display']
        assert '\\tag{' + row['tag'] + '}' in literal
    end = 0
    for row in coverage['continuous_prose_blocks']:
        assert row['start_LF'] == end + 1
        end = row['end_LF']
    assert end == 310 and len(coverage['continuous_prose_blocks']) == 10
    requests = re.findall(r'^\d+\.\s+(.*)$', (AUTHOR/'complete-independent-review-request.md').read_text(), re.M)
    assert len(requests) == len(coverage['complete_requests']) == 10
    for text, row in zip(requests, coverage['complete_requests']):
        assert text == row['full_request']
    expect(ROOT/'complete-independent-review.md', coverage['review_main'])
    expect(AUTHOR/MAIN, coverage['candidate_main'])
    assert coverage['whole_verdict'] == 'PASS within stated scope'
    assert coverage['independent_whole_review_votes'] == 1
    for key in ['ancestor_votes_added', 'required_changes', 'optional_changes', 'mathematical_blockers', 'unresolved_objections', 'candidate_repairs']:
        assert coverage[key] == 0
    for row in oldcheck['phase_history_comparison']:
        assert ident(AUTHOR/row['name'])['LF'] == row['current_LF']
    failures = read(ROOT/'failure-and-recovery.json')
    assert failures['display_clipping_events_so_far'] == 3
    assert failures['pre_execution_JavaScript_parse_failures'] == 1
    assert failures['failed_commands_so_far'] == 0
    assert len(failures['events']) == 4
    assert not any(r['unresolved_reading_gap'] for r in failures['events'])
    external = {}
    for path in sorted(direct_paths):
        external[path] = {'path': path, 'identity': ident(path), 'residency': 'external',
                          'role': 'Formally offered immutable PCR object, old source or direct authority; actual reading domain in source-and-object-coverage.json'}
    for path in [PREP/'preparation-freeze.json'] + [Path(r['path']) for r in receipt['own_selected_preparation_evidence']]:
        external[str(path)] = {'path': str(path), 'identity': ident(path), 'residency': 'external',
                               'role': 'Own immutable independent preparation anchor or selected evidence; no new whole ancestor replay'}
    assert len(external) == 46
    counts = {'candidate_bindings': 41, 'candidate_files_and_exact_copies': 20,
              'author_checkpoint_bindings': 28, 'author_checkpoint_files': 6,
              'own_preparation_freeze_identities': 1, 'own_selected_evidence_members': 3,
              'own_old_source_joins': 19, 'candidate_source_authority_object_coverage': 42,
              'literal_displays': 27, 'continuous_main_blocks': 10, 'complete_request_texts': 10,
              'author_current_phase_relationships': 6, 'unique_external_bound_objects': 46,
              'differences': 0, 'whole_deep_ancestor_sets_replayed': False}
    return counts, list(external.values())


def snapshot(paths):
    return [{'path': str(ROOT/name), 'identity': ident(ROOT/name), 'residency': 'resident'} for name in paths]


def precheck():
    assert not (ROOT/'review-freeze.json').exists()
    counts, external = direct_guard()
    obj = {'actor': '/root/main_frontier_audit', 'verified_utc': now(),
           'kind': 'Actual self-written final direct metadata guard before readback/freeze',
           'guard_counts': counts, 'resident_snapshot': snapshot(file_set(ROOT)),
           'candidate_freeze': {'path': str(AUTHOR/'candidate-freeze.json'), 'identity': ident(AUTHOR/'candidate-freeze.json')},
           'own_preparation_freeze': {'path': str(PREP/'preparation-freeze.json'), 'identity': ident(PREP/'preparation-freeze.json')},
           'scope': 'Raw checks are direct only. Mathematical proof was reviewed manually; neither hashes nor previous votes establish it.',
           'received_helpers_executed_imported_sourced': 0, 'mathematical_programs': 0}
    dump_new(ROOT/'prefreeze-verification.json', obj)
    print(json.dumps({'verified_utc': obj['verified_utc'], 'guard_counts': counts,
                      'resident_snapshot_count': len(obj['resident_snapshot']),
                      'prefreeze_identity': ident(ROOT/'prefreeze-verification.json')}, indent=2))


def freeze():
    assert not (ROOT/'review-freeze.json').exists()
    counts, external = direct_guard()
    prior = read(ROOT/'prefreeze-verification.json')
    for row in prior['resident_snapshot']:
        expect(row['path'], row)
    expected = {str(Path(r['path']).relative_to(ROOT)) for r in prior['resident_snapshot']}
    expected |= {'prefreeze-verification.json', 'final-readback.md'}
    assert set(file_set(ROOT)) == expected
    resident = snapshot(file_set(ROOT))
    obj = {'title': 'Complete independent nonauthor review of immutable PCR-v1',
           'actor': '/root/main_frontier_audit', 'frozen_utc': now(), 'directory': str(ROOT),
           'verdict': 'PASS within stated scope', 'independent_whole_PCR_votes': 1,
           'required_changes': 0, 'optional_changes': 0, 'blockers': 0, 'unresolved_objections': 0,
           'candidate_repairs': 0, 'new_ancestor_votes': 0, 'new_PCR_proof_authorship': False,
           'source_author': '/root/source_response_route', 'root_role': 'Coordination/intake; not this reviewer execution or vote',
           'blind_review_claim': False, 'original_problem': 'OPEN',
           'whole_scope': 'All310 main LF, all27 displays and every unnumbered argument, ten full requests, complete current candidate/source/role/execution scope. Exact independent preparation precedes candidate delivery.',
           'mathematical_limits': 'Root comparison requires actual parity-measurable j. Original-unit four-component and root survivors remain unpaid; original critical homogeneous Gaussian budgets only. No positive response/mass, native surplus or original conformal closure.',
           'main_review': {'path': str(ROOT/'complete-independent-review.md'), 'identity': ident(ROOT/'complete-independent-review.md')},
           'candidate_freeze': {'path': str(AUTHOR/'candidate-freeze.json'), 'identity': ident(AUTHOR/'candidate-freeze.json')},
           'own_preparation_freeze': {'path': str(PREP/'preparation-freeze.json'), 'identity': ident(PREP/'preparation-freeze.json')},
           'direct_guard_counts': counts, 'display_clippings_recovered': 3, 'pre_execution_JS_failures_recovered': 1,
           'failed_shell_UV_commands': 0, 'unresolved_reading_gaps': 0,
           'received_helpers_executed_imported_sourced': 0, 'mathematical_programs': 0,
           'new_primary_or_repository_GETs': 0, 'old_candidate_peer_or_remote_writes': 0,
           'author_acceptance_or_publication_preclaimed': False,
           'bound_objects': resident + external, 'resident_bound_count': len(resident),
           'external_bound_count': len(external), 'bound_count': len(resident) + len(external),
           'resident_file_count_including_freeze': len(resident) + 1,
           'resident_relative_paths_including_freeze': sorted(file_set(ROOT) + ['review-freeze.json']),
           'postfreeze_rule': 'Read-only verification output follows externally; no frozen member will be updated.'}
    dump_new(ROOT/'review-freeze.json', obj)
    print(json.dumps({'frozen_utc': obj['frozen_utc'], 'freeze_identity': ident(ROOT/'review-freeze.json'),
                      'bound_count': obj['bound_count'], 'resident': len(resident), 'external': len(external),
                      'files_including_freeze': len(resident) + 1}, indent=2))


def postcheck():
    obj = read(ROOT/'review-freeze.json')
    for row in obj['bound_objects']:
        expect(row['path'], row)
    assert len(obj['bound_objects']) == obj['bound_count']
    assert file_set(ROOT) == obj['resident_relative_paths_including_freeze']
    counts, external = direct_guard()
    assert counts == obj['direct_guard_counts']
    names = ['complete-independent-review.md', 'source-scope-and-roles.md', 'execution-and-contact.md',
             'formula-prose-request-coverage.json', 'source-and-object-coverage.json',
             'failure-and-recovery.json', 'prefreeze-verification.json', 'final-readback.md', 'review-freeze.json']
    print(json.dumps({'postverified_utc': now(), 'bound_count': len(obj['bound_objects']),
                      'resident_files': len(file_set(ROOT)), 'differences': 0,
                      'guard_counts': counts, 'artifacts': [{'name': n, 'identity': ident(ROOT/n)} for n in names],
                      'writes_performed': 0}, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    action = sys.argv[1]
    assert action in ('precheck', 'freeze', 'postcheck')
    {'precheck': precheck, 'freeze': freeze, 'postcheck': postcheck}[action]()
