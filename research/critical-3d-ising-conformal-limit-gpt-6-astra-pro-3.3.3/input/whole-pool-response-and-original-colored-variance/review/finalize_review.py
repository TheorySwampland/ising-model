"""Self-authored WPV identity/document metadata only; no mathematical computation."""
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path('/workspace/scratch/028fc82c1e64')
REVIEW = ROOT / 'oct11-main-frontier-audit/wpv-review'
AUTHOR = ROOT / 'oct11-selected-spin-route/next-whole-pool-colored-variance'
PREP = ROOT / 'oct11-main-frontier-audit/wpv-review-preparation'
KEYS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')


def now():
    return datetime.now(timezone.utc).isoformat()


def identity(path):
    data = Path(path).read_bytes()
    data.decode('utf-8')
    return dict(bytes=len(data), LF=data.count(b'\n'), CR=data.count(b'\r'),
                final_LF=data.endswith(b'\n'), sha256=hashlib.sha256(data).hexdigest(),
                git_blob=hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest())


def read(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))


def write_new(name, value):
    path = REVIEW / name
    assert not path.exists(), str(path)
    with path.open('x', encoding='utf-8', newline='\n') as stream:
        stream.write(json.dumps(value, ensure_ascii=False, indent=2) + '\n')


def checked(path, expected):
    actual = identity(path)
    assert all(actual[k] == expected[k] for k in KEYS), str(path)
    return actual


def bound_map(freeze):
    doc = read(freeze)
    rows = doc.get('bound_objects', doc.get('bound_files', []))
    result = {}
    for row in rows:
        path = Path(row['path'])
        if not path.is_absolute():
            path = Path(freeze).parent / path
        assert str(path) not in result
        result[str(path)] = row
    return result


def verify():
    assert not (REVIEW / 'review-freeze.json').exists()
    started = now()
    intake = read(REVIEW / 'candidate-intake.json')
    coverage = read(REVIEW / 'source-object-coverage.json')
    formula = read(REVIEW / 'formula-and-request-coverage.json')
    af = AUTHOR / 'wpv-freeze.json'
    pf = PREP / 'freeze.json'
    checked(af, intake['candidate_freeze_identity'])
    checked(pf, intake['own_preparation_freeze_identity'])
    checked(REVIEW / 'source-object-coverage.json', intake['source_object_coverage_identity'])
    author_map = bound_map(af)
    assert len(author_map) == 45
    for path, expected in author_map.items():
        checked(path, expected)
    author_files = {str(p) for p in AUTHOR.rglob('*') if p.is_file()}
    assert author_files == set(author_map) | {str(af)}
    assert len(author_files) == 46
    for row in intake['retained']:
        checked(row['original'], row['identity'])
        checked(row['retained'], row['identity'])
        assert Path(row['original']).read_bytes() == Path(row['retained']).read_bytes()
    assert len(intake['retained']) == 12

    old_maps = {}
    for row in intake['old_freeze_headers']:
        checked(row['path'], row['identity'])
        old_maps[row['path']] = bound_map(row['path'])
        assert len(old_maps[row['path']]) == row['author_old_bound_count']
    assert len(old_maps) == 7
    prep_map = bound_map(pf)
    prior_count = 0
    for row in coverage['source_records']:
        checked(row['path'], row['identity'])
        checked(row['original'], row['identity'])
        assert Path(row['path']).read_bytes() == Path(row['original']).read_bytes()
        original_freeze = row['original_freeze']
        if row['original'] != original_freeze:
            expected = old_maps[original_freeze][row['original']]
            checked(row['original'], expected)
        for prior in row['same_person_prior_evidence']:
            if prior.get('own_preparation_bound_row'):
                checked(prior['path'], prior['identity'])
                checked(prior['path'], prep_map[prior['path']])
                assert prior['identity'] == row['identity']
                prior_count += 1
    assert len(coverage['source_records']) == 36 and prior_count == 34

    prep_names = ('independent-source-preparation.md', 'contact-and-execution.md',
                  'final-readback.md', 'source-reading-coverage.json', 'source-intake.json')
    for name in prep_names:
        checked(PREP / name, prep_map[str(PREP / name)])

    late = read(REVIEW / 'post-intake-bfv-review/reception.json')
    late_source = ROOT / 'oct11-source-response-route/bfv-review'
    late_freeze = late_source / 'review-freeze.json'
    checked(late_freeze, late['original_review_freeze_identity'])
    late_map = bound_map(late_freeze)
    late_copies = 0
    for row in late['selected_objects']:
        checked(row['original'], row['identity'])
        if row['binding_kind'] != 'freeze header identity itself':
            checked(row['original'], late_map[row['original']])
        if row['copied']:
            checked(row['retained'], row['identity'])
            assert Path(row['original']).read_bytes() == Path(row['retained']).read_bytes()
            late_copies += 1
    assert len(late['selected_objects']) == 10 and late_copies == 8
    late_doc = read(late_freeze)
    checked(AUTHOR / 'sources/bfv-main.md', late_doc['candidate_main_identity'])
    checked(AUTHOR / 'sources/bfv-author-freeze.json', late_doc['author_freeze_identity'])

    # These are document-coverage labels and line ranges, not tests of mathematics.
    main_text = (AUTHOR / 'whole-pool-response-and-colored-fk-variance.md').read_text()
    labels = re.findall(r'\\tag\{(WPV\d+)\}', main_text)
    assert labels == ['WPV' + str(i) for i in range(1, 35)]
    assert [r['formula'] for r in formula['formula_records']] == labels
    assert len(formula['request_records']) == 10
    assert [r['group'] for r in formula['request_records']] == list(range(1, 11))
    covered_lines = set()
    for row in formula['unnumbered_complete_section_coverage']:
        first, last = row['lines']
        covered_lines.update(range(first, last + 1))
    assert covered_lines == set(range(1, 394))

    external = {}
    for row in coverage['source_records']:
        external[row['path']] = dict(path=row['path'], **row['identity'],
                                    category='Explicit author source copy; actual semantic scope in source-object-coverage.json')
    for row in intake['old_freeze_headers']:
        external[row['path']] = dict(path=row['path'], **row['identity'],
                                    category='Original freeze header identity; all historical child checks not reexecuted')
    external[str(pf)] = dict(path=str(pf), **identity(pf), category='Own immutable candidate-before-reading preparation freeze')
    for name in prep_names:
        path = PREP / name
        external[str(path)] = dict(path=str(path), **identity(path),
                                  category='Own prior frozen top evidence; no new complete ancestor-body reading claim')
    assert len(external) == 49
    for row in late['selected_objects']:
        if not row['copied']:
            external[row['original']] = dict(path=row['original'], **row['identity'],
                                            category='Late BFV metadata; only receipt-specified selected semantic fields read')
    assert len(external) == 51
    external_rows = [external[k] for k in sorted(external)]
    write_new('external-source-bindings.json', dict(
        kind='WPV explicit external bindings; reading and proof identity separately recorded',
        actor='/root/main_frontier_audit', created_utc=now(), paths_are_absolute=True,
        bound_count=len(external_rows), source_copies=36, original_freeze_headers=7,
        own_preparation_objects=6, late_BFV_metadata_objects=2, deep_child_checks_inherited=False,
        bound_objects=external_rows))

    snapshot = []
    for path in sorted(REVIEW.rglob('*')):
        if path.is_file():
            snapshot.append(dict(path=str(path), **identity(path)))
    write_new('prefreeze-verification.json', dict(
        kind='WPV actual final independent metadata verification', actor='/root/main_frontier_audit',
        started_utc=started, completed_utc=now(),
        candidate_main_identity=identity(AUTHOR / 'whole-pool-response-and-colored-fk-variance.md'),
        candidate_freeze_identity=identity(af), own_preparation_freeze_identity=identity(pf),
        candidate_bound_checks=45, candidate_fileset_checks=46,
        original_copy_and_explicit_binding_checks=36, same_person_prep_alias_checks=34,
        retained_copy_checks=12, old_freeze_header_checks=7, own_preparation_evidence_checks=5,
        external_bindings=51, formula_labels=34, request_groups=10, covered_main_LF=393,
        late_BFV_selected_member_checks=9, late_BFV_freeze_itself_checks=1,
        late_BFV_retained_copy_checks=8, late_BFV_original_WPV_source_relations=2,
        late_BFV_review_freeze_identity=identity(late_freeze),
        all194_BFV_or_original200_206_or_root240_checks_inherited=False,
        current_formula_document_metadata_only=True,
        author_old179_child_checks_reexecuted=False, own_prep100_child_checks_reexecuted=False,
        differences=0, mathematical_programs=0, received_helpers_executed_imported_sourced=0,
        remote_writes=0, current_command_failures=0, current_display_clipping=0,
        BFV_full_review_formally_received=True, BFV_new_votes=0,
        BFV_author_acceptance_formally_received=False,
        earlier_pending_and_status_only_records_unchanged=True,
        verdict='PASS within stated scope', mandatory_corrections=[], blockers=[],
        unresolved_mathematical_objections=[], original_problem='OPEN',
        resident_snapshot_before_verification_and_readback=snapshot))
    print(json.dumps(dict(stage='prefreeze verification complete', candidate_bound=45,
                         source_copies=36, external_bindings=51, differences=0,
                         verification_identity=identity(REVIEW / 'prefreeze-verification.json')),
                     ensure_ascii=False, indent=2))


def freeze():
    assert not (REVIEW / 'review-freeze.json').exists()
    verification = read(REVIEW / 'prefreeze-verification.json')
    for row in verification['resident_snapshot_before_verification_and_readback']:
        checked(row['path'], row)
    assert (REVIEW / 'final-readback.md').is_file()
    external = read(REVIEW / 'external-source-bindings.json')['bound_objects']
    for row in external:
        checked(row['path'], row)
    resident = [dict(path=str(p), **identity(p), category='Resident WPV complete independent review evidence')
                for p in sorted(REVIEW.rglob('*')) if p.is_file()]
    all_rows = resident + external
    assert len({r['path'] for r in all_rows}) == len(all_rows)
    doc = dict(kind='WPV-v1 complete independent nonauthor review freeze',
               reviewer='/root/main_frontier_audit', frozen_utc=now(),
               proof_authors=['/root', '/root/selected_spin_route'], reviewer_is_author=False,
               review_topic_known_before_candidate=True, blind_review_claim=False,
               candidate_main_identity=verification['candidate_main_identity'],
               candidate_freeze_identity=verification['candidate_freeze_identity'],
               own_preparation_freeze_identity=verification['own_preparation_freeze_identity'],
               verdict='PASS within stated scope', independent_WPV_review_votes=1,
               mandatory_corrections=[], blockers=[], unresolved_mathematical_objections=[],
               candidate_repairs_supplied=0, new_BFV_votes=0,
               BFV_full_review_formally_received=True, BFV_full_review_main_LF=163,
               BFV_author_acceptance_formally_received=False,
               earlier_BFV_pending_and_status_only_records_unchanged=True,
               BFV_late_review_freeze_identity=verification['late_BFV_review_freeze_identity'],
               complete_candidate_main_LF=393, formula_count=34, request_count=10,
               complete_unnumbered_section_ranges=13, old_selected_LF_current_review=795,
               same_person_prior_source_objects=34, source_objects=36,
               new_complete_coauthor_formation_LF=92, original_problem='OPEN',
               bound_count=len(all_rows), resident_bound_count=len(resident),
               resident_files_including_freeze=len(resident)+1, external_bound_count=len(external),
               paths_are_absolute=True, freeze_excludes_itself=True,
               old_frozen_objects_written=0, current_command_failures=0, current_display_clipping=0,
               received_helper_execution_import_source=0, mathematical_programs=0,
               new_GET=0, remote_writes=0, bound_objects=all_rows)
    write_new('review-freeze.json', doc)
    stored = read(REVIEW / 'review-freeze.json')
    for row in stored['bound_objects']:
        checked(row['path'], row)
    current_resident = {str(p) for p in REVIEW.rglob('*') if p.is_file()}
    assert current_resident == {r['path'] for r in resident} | {str(REVIEW / 'review-freeze.json')}
    print(json.dumps(dict(stage='actual immutable freeze and read-only postcheck',
                         frozen_utc=doc['frozen_utc'], postchecked_utc=now(),
                         freeze_identity=identity(REVIEW / 'review-freeze.json'),
                         bound_objects=len(all_rows), resident_files=len(current_resident),
                         external_bindings=len(external), differences=0, verdict=doc['verdict']),
                     ensure_ascii=False, indent=2))


if __name__ == '__main__':
    assert len(sys.argv) == 2 and sys.argv[1] in ('verify', 'freeze')
    verify() if sys.argv[1] == 'verify' else freeze()
