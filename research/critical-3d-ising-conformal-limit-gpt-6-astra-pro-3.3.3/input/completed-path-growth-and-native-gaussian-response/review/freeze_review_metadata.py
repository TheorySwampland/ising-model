"""Reviewer-written PGR identity, text-inventory and immutable-freeze metadata only.

This file never imports or executes received code and never evaluates mathematics.
All writes are exclusive creates in this review directory.  Run with uv run.
"""
from pathlib import Path
import datetime
import hashlib
import json
import re
import sys

BASE = Path('/workspace/scratch/028fc82c1e64')
REVIEW = BASE / 'oct11-main-frontier-audit/pgr-review'
CANDIDATE = BASE / 'oct11-selected-spin-route/next-actual-contact-growth-comparison'
PREP = BASE / 'oct11-main-frontier-audit/pgr-review-preparation'
FIELDS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')


def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()


def identity(path):
    data = Path(path).read_bytes()
    data.decode('utf-8')
    return dict(bytes=len(data), LF=data.count(b'\n'), CR=data.count(b'\r'),
                final_LF=data.endswith(b'\n'), sha256=hashlib.sha256(data).hexdigest(),
                git_blob=hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest())


def load(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))


def write_new(name, value):
    path = REVIEW / name
    assert path.parent == REVIEW
    with path.open('x', encoding='utf-8') as handle:
        handle.write(json.dumps(value, ensure_ascii=False, indent=2) + '\n')


def guarded(path, expected):
    actual = identity(path)
    differences = {key: [expected.get(key), actual[key]] for key in FIELDS
                   if expected.get(key) != actual[key]}
    assert not differences, (str(path), differences)
    return actual


def path_in(root, value):
    path = Path(value)
    return path if path.is_absolute() else root / path


def prepare_metadata():
    assert not (REVIEW / 'review-freeze.json').exists()
    assert not (REVIEW / 'prefreeze-verification.json').exists()
    intake = load(REVIEW / 'candidate-intake-verification.json')
    coverage = load(REVIEW / 'source-and-object-coverage.json')
    formula = load(REVIEW / 'formula-and-claim-coverage.json')
    author_freeze_path = CANDIDATE / 'pgr-freeze.json'
    guarded(author_freeze_path, intake['candidate_freeze']['identity'])
    author = load(author_freeze_path)
    externals = []
    for record in author['bound_objects']:
        path = path_in(CANDIDATE, record['path'])
        actual = guarded(path, record)
        externals.append(dict(path=str(path), identity=actual,
                              roles=['Formally offered immutable PGR author object; actual read domain in source-and-object-coverage.json']))
    externals.append(dict(path=str(author_freeze_path), identity=identity(author_freeze_path),
                          roles=['Formally offered immutable PGR author freeze']))
    expected_set = sorted(author['resident_files_including_freeze'])
    actual_set = sorted(str(path.relative_to(CANDIDATE)) for path in CANDIDATE.rglob('*') if path.is_file())
    assert actual_set == expected_set
    assert len(author['bound_objects']) == 94 and len(actual_set) == 78
    copies = []
    for record in intake['current_exact_top_level_copies']:
        guarded(record['original'], record['identity'])
        guarded(record['copy'], record['identity'])
        assert Path(record['original']).read_bytes() == Path(record['copy']).read_bytes()
        copies.append(dict(original=record['original'], copy=record['copy'], exact=True))
    assert len(copies) == 10
    prep_rows = {str(path_in(PREP, row['path'])): row['identity']
                 for row in load(PREP / 'preparation-freeze.json')['bound_objects']}
    for record in coverage['immutable_preparation_evidence']:
        actual = guarded(record['path'], record['identity'])
        if Path(record['path']).name != 'preparation-freeze.json':
            assert actual == prep_rows[record['path']]
        externals.append(dict(path=record['path'], identity=actual,
                              roles=['Same-person immutable PGR source preparation evidence; no deeper replay']))
    assert len(coverage['immutable_preparation_evidence']) == 9
    for record in coverage['source_records']:
        guarded(record['path'], record['identity'])
    for record in intake['old_preparation_source_guards']:
        guarded(record['path'], record['identity'])
    assert len(coverage['source_records']) == 38
    main = CANDIDATE / 'completed-path-growth-and-native-gaussian-response.md'
    tags = re.findall(r'\\tag\{(PGR\d+)\}', main.read_text(encoding='utf-8'))
    expected_tags = ['PGR' + str(index) for index in range(1, 26)]
    assert tags == expected_tags == [row['tag'] for row in formula['formula_records']]
    assert len(formula['unnumbered_claim_records']) == 28
    assert len(formula['sections']) == 8 and len(formula['request_groups']) == 10
    assert formula['final_verdict'] == 'PASS within stated scope'
    assert not formula['mandatory_findings'] and not formula['optional_findings']
    assert not formula['blockers'] and not formula['unresolved_mathematical_issues_within_stated_scope']
    residents = [dict(path=str(path), identity=identity(path)) for path in sorted(REVIEW.rglob('*')) if path.is_file()]
    assert len({row['path'] for row in externals}) == len(externals)
    result = dict(actor='/root/main_frontier_audit', verified_utc=now(),
                  kind='Own final prefreeze identity and text inventory check; no mathematical program',
                  candidate_bound_objects_guarded=94, candidate_freeze_guarded=1,
                  candidate_resident_files_guarded=len(actual_set), exact_top_level_copies_guarded=10,
                  selected_own_preparation_evidence_guarded=9,
                  same_person_source_records_guarded=38, formula_tags=tags,
                  unnumbered_claim_groups=28, section_groups=8, request_groups=10,
                  identity_differences=0, fileset_differences=0, coverage_inventory_differences=0,
                  external_bound_objects=externals, exact_copy_relations=copies,
                  resident_inputs_before_this_result=residents,
                  mathematical_verdict_source='Personal complete analytic review, not this metadata program',
                  received_helpers_executed_imported_sourced=0, mathematical_programs=0,
                  new_remote_GETs=0, deep_ancestor_replay=False, other_actor_checks_inherited=False,
                  old_frozen_remote_peer_writes=0)
    write_new('prefreeze-verification.json', result)
    print(json.dumps({key: value for key, value in result.items()
                      if key not in ('external_bound_objects', 'exact_copy_relations', 'resident_inputs_before_this_result')}, ensure_ascii=False))


def freeze():
    assert not (REVIEW / 'review-freeze.json').exists()
    pre = load(REVIEW / 'prefreeze-verification.json')
    assert (REVIEW / 'final-readback.md').is_file()
    for row in pre['resident_inputs_before_this_result']:
        guarded(row['path'], row['identity'])
    external = pre['external_bound_objects']
    for row in external:
        guarded(row['path'], row['identity'])
    resident_paths = sorted(path for path in REVIEW.rglob('*') if path.is_file())
    bindings = [dict(path=str(path), identity=identity(path), roles=['Resident independent PGR review record'])
                for path in resident_paths] + external
    assert len({row['path'] for row in bindings}) == len(bindings)
    result = dict(kind='Final complete independent nonauthor PGR-v1 review freeze',
                  actor='/root/main_frontier_audit', frozen_utc=now(), directory=str(REVIEW),
                  candidate_main=dict(path=str(CANDIDATE / 'completed-path-growth-and-native-gaussian-response.md'),
                                      identity=identity(CANDIDATE / 'completed-path-growth-and-native-gaussian-response.md')),
                  author_freeze=dict(path=str(CANDIDATE / 'pgr-freeze.json'), identity=identity(CANDIDATE / 'pgr-freeze.json')),
                  original_preparation_freeze=dict(path=str(PREP / 'preparation-freeze.json'), identity=identity(PREP / 'preparation-freeze.json')),
                  verdict='PASS within stated scope', independent_PGR_votes=1,
                  mandatory_findings=0, optional_findings=0, blockers=0,
                  unresolved_in_scope_mathematical_issues=0, required_author_repairs=0,
                  current_PGR_proof_contributions=0, prior_votes_reissued=0,
                  formula_coverage=25, unnumbered_claim_groups=28, sections=8, request_groups=10,
                  original_problem='OPEN', blind_review_claim=False,
                  formation='Own frozen source preparation before formal full candidate, then complete analytic nonauthor review',
                  scope='Exact original law, full source and current kernel, actual ordinary record/path, same precolor j, native pool and scale order; decaying conditional lower bounds only',
                  source_history='Own full and selected source scopes recorded; root and author checks not inherited',
                  current_mathematical_programs=0, received_helpers_executed_imported_sourced=0,
                  new_remote_GETs=0, old_frozen_remote_peer_writes=0,
                  PCR_locator_or_new_body_opened_in_this_stage=False,
                  reviewer_failed_metadata_or_text_attempts=3,
                  reviewer_combined_display_calls_with_clipping=3,
                  all_relevant_display_ranges_recovered=True,
                  bound_count=len(bindings), resident_bound_count=len(resident_paths),
                  external_bound_count=len(external),
                  resident_files_including_this_freeze=sorted([str(path.relative_to(REVIEW)) for path in resident_paths] + ['review-freeze.json']),
                  prefreeze_verification_identity=identity(REVIEW / 'prefreeze-verification.json'),
                  final_readback_identity=identity(REVIEW / 'final-readback.md'),
                  bound_objects=bindings, this_freeze_excluded_from_own_hash_list=True)
    write_new('review-freeze.json', result)
    print(json.dumps(dict(path=str(REVIEW / 'review-freeze.json'), identity=identity(REVIEW / 'review-freeze.json'),
                          frozen_utc=result['frozen_utc'], bound_count=len(bindings),
                          resident_bound_count=len(resident_paths), external_bound_count=len(external),
                          resident_files_including_freeze=len(resident_paths)+1), ensure_ascii=False))


def verify_frozen():
    path = REVIEW / 'review-freeze.json'
    frozen = load(path)
    for record in frozen['bound_objects']:
        guarded(record['path'], record['identity'])
    actual = sorted(str(path.relative_to(REVIEW)) for path in REVIEW.rglob('*') if path.is_file())
    assert actual == frozen['resident_files_including_this_freeze']
    print(json.dumps(dict(verified_utc=now(), freeze_identity=identity(path),
                          guarded_bindings=len(frozen['bound_objects']), resident_files=len(actual),
                          identity_differences=0, fileset_differences=0,
                          frozen_files_modified=False, mathematical_verdict_recomputed=False), ensure_ascii=False))


if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'prefreeze':
        prepare_metadata()
    elif mode == 'freeze':
        freeze()
    elif mode == 'verify':
        verify_frozen()
    else:
        raise ValueError('Only prefreeze, freeze, verify are supported')
