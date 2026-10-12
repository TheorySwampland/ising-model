"""Self-written byte/manifest metadata only; run with uv, never received code."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import sys

BASE = Path('/workspace/scratch/028fc82c1e64')
STAGE = BASE / 'oct11-selected-spin-route/bcr-review-author-acceptance'
AUTHOR = BASE / 'oct11-selected-spin-route/next-native-conditional-source-response'
REVIEW = BASE / 'oct11-main-frontier-audit/bcr-review'
FIELDS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')


def identity(path):
    data = path.read_bytes()
    data.decode('utf-8')
    return dict(bytes=len(data), LF=data.count(b'\n'), CR=data.count(b'\r'),
                final_LF=data.endswith(b'\n'), sha256=hashlib.sha256(data).hexdigest(),
                git_blob=hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest())


def load(path):
    return json.loads(path.read_text(encoding='utf-8'))


def exclusive_json(path, data):
    with path.open('x', encoding='utf-8') as stream:
        stream.write(json.dumps(data, ensure_ascii=False, indent=2) + '\n')


def checked(path, expected):
    actual = identity(path)
    mismatches = {key: {'expected': expected[key], 'actual': actual[key]}
                  for key in FIELDS if key in expected and actual[key] != expected[key]}
    assert not mismatches, (str(path), mismatches)
    return {'path': str(path), 'identity': actual, 'differences': 0}


def packet(path, expected_sha, count):
    assert identity(path)['sha256'] == expected_sha
    obj = load(path)
    rows = obj['bound_objects']
    assert len(rows) == count
    actual = []
    resident = {str(path)}
    for row in rows:
        member = Path(row['path'])
        if not member.is_absolute():
            member = path.parent / member
        actual.append(checked(member, row))
        if member.is_relative_to(path.parent):
            resident.add(str(member))
    files = {str(p) for p in path.parent.rglob('*') if p.is_file()}
    assert files == resident, {'extra': sorted(files-resident), 'missing': sorted(resident-files)}
    return {'freeze_path': str(path), 'freeze_identity': identity(path),
            'bound_count': len(rows), 'resident_files_including_freeze': len(files),
            'all_bound_rows_checked': actual, 'fileset_differences': 0}


def pair(left, right, expected=None):
    if expected is not None:
        checked(left, expected)
        checked(right, expected)
    assert left.read_bytes() == right.read_bytes(), (str(left), str(right))
    return {'original': str(left), 'copy': str(right), 'identity': identity(left), 'differences': 0}


def verify():
    output = {'kind': 'BCR-v1 independent author reception byte verification',
              'actor': '/root/selected_spin_route',
              'checked_utc': datetime.now(timezone.utc).isoformat(),
              'role': 'original author acceptance, zero new independent votes'}
    output['packets'] = [
        packet(REVIEW/'review-freeze.json', '453fd3167065a855556b2b279ca4c39b6513b260b115df69fb92815a0df020e8', 88),
        packet(AUTHOR/'bcr-freeze.json', 'c28cac06c457b13d7eb4cc006bd7e2f0765fc19eba6594b0f96cf4f689b5378e', 46),
    ]
    coverage = load(REVIEW/'source-object-coverage.json')
    output['source_original_copy_checks'] = [
        pair(Path(row['source_original_readonly_path']), Path(row['candidate_source_path']), row['identity'])
        for row in coverage['author_source_records']]
    retained = [pair(Path(row['original_path']), Path(row['retained_path']), row['identity'])
                for row in coverage['candidate_top_objects']]
    for field in ('late_FNC_independent_review', 'later_FNC_author_acceptance'):
        retained.extend(pair(Path(row['original']), Path(row['retained']), row['identity'])
                        for row in coverage[field]['retained_core'])
    output['retained_copy_checks'] = retained
    output['six_old_freeze_identity_checks'] = [
        checked(Path(row['freeze_path']), row['freeze_identity'])
        for row in coverage['old_six_manifest_identity_checks']]
    assert len(output['source_original_copy_checks']) == 37
    assert len(retained) == 22
    output.update(total_author_and_review_bound_rows=134, source_pair_count=37,
                  retained_pair_count=22, old_freeze_identity_count=6,
                  all_differences=0, own_metadata_nonzero_exits=0,
                  own_display_clippings=1,
                  clipping_recovery='Combined review88/author46 binding display clipped at review records51-68; all18 records separately read in full. No mathematical body or coverage clipping.',
                  prior_prep89_RPF62_old162_FNC327_child_checks_reexecuted=False,
                  prior_personal_FNC_full_review_and_acceptance_exactly_reused=True,
                  received_helpers_executed_imported_sourced=False,
                  mathematical_programs=0, remote_or_peer_writes=0,
                  source_body_copies_created=0, old_frozen_objects_modified=False,
                  new_independent_votes=0, original_problem='OPEN')
    exclusive_json(STAGE/'identity-verification.json', output)
    print(json.dumps({key: output[key] for key in ('checked_utc', 'total_author_and_review_bound_rows',
          'source_pair_count', 'retained_pair_count', 'old_freeze_identity_count', 'all_differences')}))


def freeze():
    evidence = [AUTHOR/name for name in ('boundary-cluster-pairs-in-the-actual-root-response.md',
                'source-reading-and-contributions.md', 'complete-independent-review-request.md', 'bcr-freeze.json')]
    evidence += [REVIEW/name for name in ('complete-independent-review.md', 'source-reading-and-scope.md',
                 'contact-and-execution.md', 'final-readback.md', 'formula-and-request-coverage.json',
                 'source-object-coverage.json', 'review-freeze.json', 'prefreeze-validation.json',
                 'failure-and-recovery.json', 'candidate-intake-and-source-identity.json',
                 'late-fnc-review-reception.json', 'late-fnc-author-acceptance-reception.json')]
    evidence += [BASE/'oct11-selected-spin-route/fnc-review-author-acceptance'/name
                 for name in ('selected-author-acceptance.md', 'acceptance-freeze.json')]
    resident = sorted(p for p in STAGE.iterdir() if p.is_file())
    assert len(resident) == 5
    rows = [{'path': str(p), **identity(p), 'scope': 'current author reception evidence'} for p in resident]
    rows += [{'path': str(p), **identity(p), 'scope': 'immutable external reference; actual semantic scope in author-reading-and-execution.md'} for p in evidence]
    record = {'kind': 'BCR-v1 separate author acceptance freeze', 'author': '/root/selected_spin_route',
              'frozen_utc': datetime.now(timezone.utc).isoformat(),
              'accepted_verdict': 'PASS within stated scope', 'author_objections': [],
              'proof_repairs': 0, 'new_independent_votes': 0, 'BCR_total_received_nonauthor_votes': 1,
              'reviewer': '/root/main_frontier_audit',
              'early_pending_histories_unchanged': True,
              'bound_count': len(rows), 'resident_bound_count': len(resident),
              'resident_files_including_freeze': len(resident)+1,
              'paths_are_absolute': True, 'bound_objects': rows, 'original_problem': 'OPEN'}
    target = STAGE/'acceptance-freeze.json'
    exclusive_json(target, record)
    postcheck()


def postcheck():
    target = STAGE/'acceptance-freeze.json'
    obj = load(target)
    for row in obj['bound_objects']:
        checked(Path(row['path']), row)
    expected = {str(target)} | {row['path'] for row in obj['bound_objects'] if Path(row['path']).is_relative_to(STAGE)}
    assert expected == {str(p) for p in STAGE.rglob('*') if p.is_file()}
    print(json.dumps({'freeze': str(target), **identity(target), 'bound_count': len(obj['bound_objects']),
                      'resident_files': len(expected), 'differences': 0}))


if __name__ == '__main__':
    {'verify': verify, 'freeze': freeze, 'postcheck': postcheck}[sys.argv[1]]()
