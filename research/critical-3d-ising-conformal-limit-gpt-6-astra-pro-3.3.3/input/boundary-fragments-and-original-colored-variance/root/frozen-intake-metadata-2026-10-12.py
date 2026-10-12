"""Root-authored UTF-8 / frozen-object metadata only. No mathematical computation."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import sys

BASE = Path('/workspace/scratch/028fc82c1e64')
KEYS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')


def identity(path):
    data = Path(path).read_bytes()
    data.decode('utf-8', errors='strict')
    return dict(bytes=len(data), LF=data.count(b'\n'), CR=data.count(b'\r'),
                final_LF=data.endswith(b'\n'), sha256=hashlib.sha256(data).hexdigest(),
                git_blob=hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest())


def read(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))


def rows(document):
    for key in ('bound_objects', 'bound', 'bound_files'):
        if key in document:
            assert isinstance(document[key], list), key
            return document[key]
    raise AssertionError('No known binding collection')


def resolved(path, directory):
    value = Path(path)
    return (value if value.is_absolute() else directory / value).resolve()


def check(path, expected):
    actual = identity(path)
    expected = expected.get('identity', expected)
    aliases = {'lf': 'LF', 'cr': 'CR', 'final_lf': 'final_LF'}
    normalized = {aliases.get(k, k): v for k, v in expected.items()}
    for key in KEYS:
        if key in normalized:
            assert actual[key] == normalized[key], (str(path), key, actual[key], normalized[key])
    assert 'sha256' in normalized and 'git_blob' in normalized, str(path)
    return actual


def packet(relative, expected_sha, expected_count, expected_files):
    freeze = BASE / relative
    freeze_id = identity(freeze)
    assert freeze_id['sha256'] == expected_sha, str(freeze)
    document = read(freeze)
    bindings = rows(document)
    assert len(bindings) == expected_count
    resident = {freeze.resolve()}
    checked = []
    for row in bindings:
        path = resolved(row['path'], freeze.parent)
        value = check(path, row)
        if path.is_relative_to(freeze.parent):
            resident.add(path)
        checked.append({'original_binding_path': row['path'], 'resolved_path': str(path),
                        'identity': value, 'differences': 0})
    actual_files = {p.resolve() for p in freeze.parent.rglob('*') if p.is_file()}
    assert actual_files == resident, (str(freeze), sorted(map(str, actual_files ^ resident)))
    assert len(actual_files) == expected_files
    return {'freeze_path': str(freeze), 'freeze_identity': freeze_id,
            'direct_bound_checks': len(checked), 'resident_files_including_freeze': len(resident),
            'resident_fileset_differences': 0, 'bound_checks': checked}


def original_member(path, freeze, expected):
    path, freeze = Path(path).resolve(), Path(freeze).resolve()
    value = check(path, expected)
    if path == freeze:
        return 'freeze identity itself'
    matches = [r for r in rows(read(freeze)) if resolved(r['path'], freeze.parent) == path]
    assert len(matches) == 1, (str(path), str(freeze), len(matches))
    check(path, matches[0])
    return 'explicit original member'


mode = sys.argv[1]
started = datetime.now(timezone.utc).isoformat()
report = {'kind': 'Root direct frozen-object metadata intake', 'actor': '/root', 'mode': mode,
          'started_utc': started, 'mathematical_programs': 0,
          'received_helper_execution_import_source': 0, 'new_review_votes': 0,
          'another_actors_reading_or_execution_inherited': False, 'original_problem': 'OPEN'}

if mode == 'BFV-acceptance':
    item = packet('oct11-selected-spin-route/bfv-review-author-acceptance/acceptance-freeze.json',
                  'fb9e7ed902f3cecdeb3701df2ce40eae1b9a9bb7b353c846e8b69c40e3b8c8d9', 25, 9)
    report['packets'] = [item]
    report['direct_bound_occurrences'] = 25
    report['external_bindings_checked'] = 17
    report['author_240_and_reviewer_deep_checks_not_rerun_by_this_reception'] = True
    report['source_scope_reading_view_scope'] = 'All noncollection headers read; full 130-anchor / 177-location view not claimed as newly read or reconstructed by root.'
    report['root_reception_errors'] = [
        {'kind': 'missing guessed filename', 'exit_code': 1, 'guessed': 'final-readback.md',
         'actual': 'author-readback.md', 'recovery': 'Actual nine-file inventory, then full correct readback and opening read; other two prose files were fully read in the first command.'},
        {'kind': 'oversized JSON intake failed', 'stage': 'outer JSON.parse of source-scope-reading-view cat result',
         'command_exit': 0, 'exact_parse_exception_not_retained': True,
         'recovery': 'Bounded jq keys and all noncollection headers read successfully; no full 4937-LF view-read claim.'}]
    destination = BASE / 'oct11-root-continuation/bfv-root-intake/author-acceptance-verification.json'
elif mode == 'WPV-review':
    review = packet('oct11-main-frontier-audit/wpv-review/review-freeze.json',
                    '8208b91d158c6b4dfcda71a30256821c061101a550699de257f1f3962c44cc3d', 87, 37)
    author = packet('oct11-selected-spin-route/next-whole-pool-colored-variance/wpv-freeze.json',
                    '73d71693d0357960fa03fa0b7e22fd2bf360300ecd9330459413fb2a8d8752d0', 45, 46)
    report['packets'] = [review, author]
    report['direct_bound_occurrences'] = 132
    review_dir = BASE / 'oct11-main-frontier-audit/wpv-review'
    source = read(review_dir / 'source-object-coverage.json')['source_records']
    source_checks = []
    for row in source:
        check(row['path'], row['identity'])
        check(row['original'], row['identity'])
        kind = original_member(row['original'], row['original_freeze'], row['identity'])
        source_checks.append({'record': row['record'], 'original': row['original'], 'copy': row['path'],
                              'original_freeze': row['original_freeze'], 'binding_kind': kind, 'differences': 0})
    assert len(source_checks) == 36
    report['source_original_copy_and_specific_binding_checks'] = source_checks
    intake = read(review_dir / 'candidate-intake.json')
    retained = []
    for row in intake['retained']:
        check(row['original'], row['identity'])
        check(row['retained'], row['identity'])
        retained.append({'original': row['original'], 'retained': row['retained'], 'differences': 0})
    assert len(retained) == 12
    report['retained_copy_checks'] = retained
    for row in intake['old_freeze_headers']:
        check(row['path'], row['identity'])
    report['old_freeze_identity_checks'] = len(intake['old_freeze_headers'])
    late = read(review_dir / 'post-intake-bfv-review/reception.json')
    late_checks = []
    bfv_freeze = BASE / 'oct11-source-response-route/bfv-review/review-freeze.json'
    for row in late['selected_objects']:
        kind = original_member(row['original'], bfv_freeze, row['identity'])
        if row['copied']:
            check(row['retained'], row['identity'])
        late_checks.append({'original': row['original'], 'copied': row['copied'],
                            'binding_kind': kind, 'differences': 0})
    assert len(late_checks) == 10
    report['late_BFV_selected_checks'] = late_checks
    report['late_BFV_retained_copies'] = sum(r['copied'] for r in late_checks)
    report['reviewers_34_prior_aliases_179_author_deep_100_prep_deep_not_newly_replayed'] = True
    report['all_BFV_194_or_200_206_or_previous_root240_checks_inherited'] = False
    report['root_reception_display_events'] = ['One combined outer prose display clipped 2448 tokens; unchanged 7435-token complete main/scope result subsequently fully displayed; other prose was fully visible. No command-output clipping of math prose and no received bytes changed.']
    destination = BASE / 'oct11-root-continuation/wpv-root-intake/review-verification.json'
else:
    raise AssertionError(mode)

report['differences'] = 0
report['completed_utc'] = datetime.now(timezone.utc).isoformat()
with destination.open('x', encoding='utf-8', newline='\n') as handle:
    handle.write(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({'path': str(destination), 'identity': identity(destination),
                  'completed_utc': report['completed_utc'], 'direct_bound_occurrences': report['direct_bound_occurrences'],
                  'differences': 0}, ensure_ascii=False))
