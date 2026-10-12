"""BFV reviewer self-written identity, coverage and freeze metadata only."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import re
import sys

BASE = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/bfv-review')
ROOT = BASE.parent.parent
AUTHOR = ROOT / 'oct11-selected-spin-route/next-boundary-pair-mass-budget'
PREP = BASE.parent / 'boundary-mass-review-preparation'
BCR_REVIEW = ROOT / 'oct11-main-frontier-audit/bcr-review'
BCR_ACCEPT = ROOT / 'oct11-selected-spin-route/bcr-review-author-acceptance'
FNC = BASE.parent / 'fnc-review'
FIELDS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')
MAIN = 'boundary-fragments-and-the-original-colored-fk-variance-budget.md'

def identity(path):
    body = path.read_bytes()
    body.decode('utf-8')
    return dict(bytes=len(body), LF=body.count(b'\n'), CR=body.count(b'\r'),
                final_LF=body.endswith(b'\n'), sha256=hashlib.sha256(body).hexdigest(),
                git_blob=hashlib.sha1(b'blob '+str(len(body)).encode()+b'\0'+body).hexdigest())

def read(path):
    return json.loads(path.read_text())

def check(path, expected):
    actual = identity(path)
    for key in FIELDS:
        if key in expected:
            assert actual[key] == expected[key], (str(path), key)
    return actual

def new_json(path, value):
    with path.open('x', encoding='utf-8') as stream:
        json.dump(value, stream, ensure_ascii=False, indent=2)
        stream.write('\n')

def top_members(packet):
    for key in ('bound_objects', 'bound_files', 'files', 'bindings', 'objects'):
        rows = packet.get(key)
        if isinstance(rows, list) and rows and all(isinstance(r, dict) and isinstance(r.get('path'), str) for r in rows):
            return rows
    raise AssertionError('no declared top-level binding array')

def absolute(member_path, parent):
    path = Path(member_path)
    return path if path.is_absolute() else parent / path

def packet_check(freeze_path, expected_identity, expected_bound, expected_resident):
    frozen = check(freeze_path, expected_identity)
    members = top_members(read(freeze_path))
    assert len(members) == expected_bound
    expected_paths = {freeze_path.resolve()}
    checked_paths = []
    for entry in members:
        path = absolute(entry['path'], freeze_path.parent)
        check(path, entry)
        checked_paths.append(str(path))
        if path.is_relative_to(freeze_path.parent):
            expected_paths.add(path.resolve())
    actual_paths = {p.resolve() for p in freeze_path.parent.rglob('*') if p.is_file()}
    assert actual_paths == expected_paths and len(actual_paths) == expected_resident
    assert len(checked_paths) == len(set(checked_paths))
    return dict(freeze_path=str(freeze_path), freeze_identity=frozen,
                bound_count=expected_bound, resident_files_including_freeze=expected_resident,
                all_bindings_and_exact_resident_set_differences=0)

def prior_anchor(registry, index, row):
    return dict(registry=registry, record_index_zero_based=index,
                old_object=row.get('object_key', row.get('retained_path', row.get('original_path'))),
                old_category=row.get('reading_category', row.get('category')),
                old_current_ranges=row.get('current_display_ranges', row.get('actual_display_ranges', [])),
                old_scope=row.get('scope', row.get('mathematical_or_role_use', row.get('role_and_use'))),
                same_reader='/root/source_response_route', exact_identity_match=True,
                not_a_new_raw_read_or_vote=True)

def inspect_all():
    intake = read(BASE / 'candidate-reception.json')
    late = read(BASE / 'late-bcr-reception.json')
    acceptance = read(BASE / 'late-bcr-author-acceptance-reception.json')
    scope = read(BASE / 'final-source-object-coverage.json')
    formulas = read(BASE / 'formula-and-request-coverage.json')
    packets = [
        packet_check(AUTHOR / 'bfv-freeze.json', intake['author_freeze'], 46, 47),
        packet_check(PREP / 'preparation-freeze.json', intake['own_prep_freeze'], 43, 44),
        packet_check(BCR_REVIEW / 'review-freeze.json', late['review_freeze_identity'], 88, 40),
        packet_check(BCR_ACCEPT / 'acceptance-freeze.json', acceptance['freeze_identity'], 23, 6),
    ]
    records = scope['records']
    external = scope['late_external_records'] + scope['supplementary_external_records']
    assert len(records) == 110 and len(external) == 67
    assert len({r['retained_path'] for r in records}) == 110
    assert len({r['original_path'] for r in external}) == 67
    copied_roots = ['received-author', 'prior-preparation', 'prior-fnc', 'root-intake',
                    'late-bcr-review', 'late-bcr-author-acceptance']
    actual_copies = {p.relative_to(BASE).as_posix() for d in copied_roots for p in (BASE/d).rglob('*') if p.is_file()}
    assert actual_copies == {r['retained_path'] for r in records}
    by_copy = {r['retained_path']: r for r in records}
    registries = {}
    for registry in scope['prior_registries']:
        check(BASE / registry['path'], registry['identity'])
        rows = read(BASE / registry['path'])['records']
        assert len(rows) == registry['records']
        registries[registry['path']] = rows
    anchor_count = 0
    range_count = 0
    for row in records + external:
        check(Path(row['original_path']), row)
        if 'retained_path' in row:
            check(BASE / row['retained_path'], row)
        for start, end in row['actual_current_display_ranges']:
            assert 1 <= start <= end <= row['LF']
            range_count += 1
        for anchor in row['same_reader_prior_anchors']:
            old = registries[anchor['registry']][anchor['record_index_zero_based']]
            assert old['sha256'] == row['sha256']
            assert anchor == prior_anchor(anchor['registry'], anchor['record_index_zero_based'], old)
            anchor_count += 1
        for key in ('matching_current_alias', 'same_current_review_scope_alias'):
            alias = row.get(key)
            if alias:
                assert by_copy[alias]['sha256'] == row['sha256']
    source_pair_count = 0
    explicit_source_member_count = 0
    source_freeze_itself_count = 0
    old_cache = {}
    for row in intake['source_records']:
        check(Path(row['original_path']), row)
        check(AUTHOR / row['author_copied_path'], row)
        check(BASE / 'received-author' / row['author_copied_path'], row)
        source_pair_count += 1
        frozen = Path(row['original_binding_freeze'])
        if Path(row['original_path']).resolve() == frozen.resolve():
            assert row['binding_kind'] == 'freeze itself'
            check(frozen, row)
            source_freeze_itself_count += 1
            continue
        assert row['binding_kind'] == 'explicit original member'
        if str(frozen) not in old_cache:
            old_cache[str(frozen)] = top_members(read(frozen))
        matches = [member for member in old_cache[str(frozen)]
                   if absolute(member['path'], frozen.parent).resolve() == Path(row['original_path']).resolve()]
        assert len(matches) == 1, (row['original_path'], str(frozen), len(matches))
        check(Path(row['original_path']), matches[0])
        explicit_source_member_count += 1
    assert source_pair_count == 37
    assert explicit_source_member_count == 34 and source_freeze_itself_count == 3
    for row in intake['old_freeze_identity_checks']:
        check(Path(row['path']), row)
    fnc_freeze = FNC / 'review-freeze.json'
    check(fnc_freeze, intake['own_fnc_review_freeze'])
    fnc_members = top_members(read(fnc_freeze))
    for target in intake['own_fnc_selected_binding_checks']:
        matches = [row for row in fnc_members if absolute(row['path'], FNC).resolve() == Path(target).resolve()]
        assert len(matches) == 1
        check(Path(target), matches[0])
    for row in late['same_BCR_current_author_source_identities']:
        check(Path(row['late_original']), row)
        check(Path(row['already_received']), row)
    for row in late['same_own_FNC_core_objects']:
        check(Path(row['late_copy_original']), row)
        check(Path(row['own_exact_prior']), row)
    lines = (AUTHOR / MAIN).read_text().splitlines()
    assert len(lines) == 343
    tags = [(i+1, int(m.group(1))) for i, line in enumerate(lines)
            if (m := re.search(r'\\tag\{BFV(\d+)\}', line))]
    assert [number for _, number in tags] == list(range(1, 25))
    assert len(formulas['formulas']) == 24
    for row, (line, number) in zip(formulas['formulas'], tags):
        assert row['formula'] == f'BFV{number}' and row['tag_LF'] == line
        assert row['display_LF'][0] <= line <= row['display_LF'][1]
    groups = formulas['continuous_whole_body_and_unnumbered_groups']
    assert len(groups) == 23
    next_line = 1
    for group in groups:
        start, end = group['whole_body_LF']
        assert start == next_line and end >= start and group['entire_range_read']
        next_line = end + 1
    assert next_line == 344
    assert [r['group'] for r in formulas['request_groups']] == list(range(1, 11))
    assert scope['verdict'] == formulas['verdict'] == 'PASS within stated scope'
    assert not scope['mandatory_corrections'] and not scope['blockers'] and not scope['unresolved_mathematical_objections']
    return dict(packets=packets, directly_rechecked_bound_occurrences=200,
                retained_original_copy_pairs=110, external_location_identities=67,
                exact_source_original_author_copy_review_copy_triples=37,
                exact_source_explicit_original_members=34, source_freeze_itself_identities=3, old_freeze_identities=8,
                own_FNC_freeze_identity_and_selected_members=[1, 4],
                late_BCR_source_pairs=3, late_own_FNC_core_pairs=8,
                prior_registry_record_counts=[73, 116], personal_prior_anchor_projections=anchor_count,
                actual_range_records_within_EOF=range_count,
                formula_tags=24, continuous_body_groups=23, main_LF_covered=[1, 343], request_groups=10,
                differences=0, metadata_is_not_mathematical_testing=True,
                old314_or_other_deep_child_checks_reexecuted_or_inherited=False)

mode = sys.argv[1] if len(sys.argv) == 2 else ''
assert mode in ('verify', 'freeze')
if mode == 'verify':
    result = inspect_all()
    now = datetime.now(timezone.utc).isoformat()
    snapshot = [dict(path=p.relative_to(BASE).as_posix(), **identity(p))
                for p in sorted(BASE.rglob('*')) if p.is_file()]
    output = dict(kind='BFV reviewer final self-executed identity and coverage gate',
                  reviewer='/root/source_response_route', checked_utc=now, **result,
                  current_resident_snapshot_count=len(snapshot), resident_snapshot_before_this_validation=snapshot,
                  own_UV_successful_calls_through_this_verification=6,
                  own_UV_calls_through_this_verification=7, own_UV_failures=1,
                  recovered_metadata_gate_issue='First verify omitted three freeze-itself source cases; this successful full gate checks34 explicit members plus3 freeze identities. No source difference or mathematical repair.',
                  received_helpers_execution_import_source=0,
                  mathematical_programs=0, new_repository_or_primary_GET=0, remote_writes=0,
                  verdict='PASS within stated scope', mandatory_corrections=0, blockers=0,
                  unresolved_mathematical_objections=0, new_BFV_complete_nonauthor_votes=1,
                  new_ancestor_votes=0, candidate_or_old_objects_modified=False, original_problem='OPEN')
    new_json(BASE / 'final-verification.json', output)
    print(json.dumps({k:v for k,v in output.items() if k not in ('packets','resident_snapshot_before_this_validation')}, ensure_ascii=False))
else:
    assert not (BASE / 'review-freeze.json').exists()
    previous = read(BASE / 'final-verification.json')
    for row in previous['resident_snapshot_before_this_validation']:
        check(BASE / row['path'], row)
    expected = {row['path'] for row in previous['resident_snapshot_before_this_validation']}
    expected.update(['final-verification.json', 'final-readback.md'])
    assert {p.relative_to(BASE).as_posix() for p in BASE.rglob('*') if p.is_file()} == expected
    result = inspect_all()
    scope = read(BASE / 'final-source-object-coverage.json')
    residents = [dict(path=str(p), **identity(p), scope='resident review object; precise semantic scope in current coverage/readback')
                 for p in sorted(BASE.rglob('*')) if p.is_file()]
    external_rows = scope['late_external_records'] + scope['supplementary_external_records']
    external = [dict(path=row['original_path'], **{k:row[k] for k in FIELDS},
                     scope='read-only external source/evidence; exact personal semantic scope in coverage')
                for row in external_rows]
    bound = residents + external
    assert len({r['path'] for r in bound}) == len(bound)
    frozen = dict(kind='BFV-v1 complete independent nonauthor review freeze',
                  reviewer='/root/source_response_route', frozen_utc=datetime.now(timezone.utc).isoformat(),
                  verdict='PASS within stated scope', mandatory_corrections=0, blockers=0,
                  unresolved_mathematical_objections=0, proof_repairs=0,
                  new_BFV_complete_nonauthor_votes=1, new_ancestor_votes=0,
                  candidate_main_identity=identity(AUTHOR / MAIN),
                  author_freeze_identity=identity(AUTHOR / 'bfv-freeze.json'),
                  own_preparation_freeze_identity=identity(PREP / 'preparation-freeze.json'),
                  complete_formula_tags=24, complete_main_LF=343, complete_request_groups=10,
                  retained_original_copy_pairs=110, external_locations=67,
                  final_source_coverage_records=177, source_original_author_review_triples=37,
                  direct_packet_bound_occurrences=200, personal_prior_anchor_projections=result['personal_prior_anchor_projections'],
                  all_final_checks_differences=0, own_successful_UV_calls_through_freeze=7,
                  own_UV_calls_through_freeze=8, own_UV_failures=1,
                  source_explicit_member_and_freeze_itself_counts=[34,3],
                  recovered_metadata_gate_issue='First verify omitted freeze-itself cases; full rerun and final recheck both succeed without any source/candidate modification.',
                  received_helpers_execution_import_source=0, mathematical_programs=0,
                  new_repository_or_primary_GET=0, remote_writes=0, candidate_and_old_frozen_objects_unchanged=True,
                  BCR_acceptance_received_late_without_rewriting_pending_history=True,
                  root_only_publisher=True, original_problem='OPEN', paths_are_absolute=True,
                  bound_count=len(bound), resident_bound_count=len(residents), external_bound_count=len(external),
                  resident_files_including_freeze=len(residents)+1, bound_objects=bound)
    path = BASE / 'review-freeze.json'
    new_json(path, frozen)
    for row in bound:
        check(Path(row['path']), row)
    assert {p.relative_to(BASE).as_posix() for p in BASE.rglob('*') if p.is_file()} == expected | {'review-freeze.json'}
    print(json.dumps(dict(freeze_path=str(path), freeze_identity=identity(path), frozen_utc=frozen['frozen_utc'],
                         bound_count=len(bound), resident_bound=len(residents), external_bound=len(external),
                         resident_files_including_freeze=len(residents)+1, postfreeze_binding_and_fileset_differences=0,
                         report_identity=identity(BASE / 'complete-independent-review.md'), original_problem='OPEN'), ensure_ascii=False))
