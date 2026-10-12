"""Self-authored RPF preparation identity verification and exclusive sealing only."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import sys

BASE = Path('/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/rpf-review-preparation')
FIELDS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')


def read_json(path):
    return json.loads(path.read_text(encoding='utf-8'))


def info(path):
    raw = path.read_bytes()
    raw.decode('utf-8')
    return {'bytes': len(raw), 'LF': raw.count(b'\n'), 'CR': raw.count(b'\r'),
            'final_LF': raw.endswith(b'\n'), 'sha256': hashlib.sha256(raw).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(raw)).encode() + b'\0' + raw).hexdigest()}


def check(path, expected):
    actual = info(path)
    for field in FIELDS:
        if field in expected:
            assert actual[field] == expected[field], (str(path), field)
    return actual


def exclusive_json(name, value):
    with (BASE / name).open('x', encoding='utf-8') as out:
        out.write(json.dumps(value, ensure_ascii=False, indent=2) + '\n')


def verify_inputs():
    intake = read_json(BASE / 'source-intake-and-reuse.json')
    coverage = read_json(BASE / 'source-reading-coverage.json')
    copy_rows = intake['source_objects'] + intake['retained_PPD_review_evidence'] + intake['own_prior_evidence']
    copies = []
    for row in copy_rows:
        origin = Path(row['original_path'])
        retained = BASE / row['retained_copy']
        check(origin, row)
        check(retained, row)
        assert origin.read_bytes() == retained.read_bytes(), str(origin)
        copies.append({'path': row['retained_copy'], 'sha256': row['sha256'], 'differences': 0})
    assert len(copy_rows) == 61
    for row in coverage['records']:
        check(BASE / row['retained_copy'], row)
        for start, end in row['current_actual_body_ranges']:
            assert 1 <= start <= end <= row['LF']
        assert row['cumulative_personal_complete_body']
        assert not row['new_review_vote']
    for oldkey, newkey in [('retained_PPD_review_evidence', 'new_PPD_review_metadata'),
                           ('own_prior_evidence', 'retained_own_prior_evidence'),
                           ('immutable_freeze_checks', 'immutable_freeze_checks')]:
        old, new = intake[oldkey], coverage[newkey]
        assert len(old) == len(new)
        for a, b in zip(old, new):
            assert all(b[k] == v for k, v in a.items()), oldkey
    freeze_checks = []
    for old in intake['immutable_freeze_checks']:
        path = Path(old['freeze_path'])
        check(path, old)
        frozen = read_json(path)
        key = next(k for k in ['bound_files', 'bound_objects', 'files'] if k in frozen)
        for row in frozen[key]:
            leaf = Path(row['path'])
            if not leaf.is_absolute():
                leaf = path.parent / leaf
            check(leaf, row)
        assert len(frozen[key]) == old['bound_checked']
        freeze_checks.append({'freeze_path': str(path), 'sha256': old['sha256'],
                              'bound_checked': len(frozen[key]), 'differences': 0})
    retrieval = read_json(BASE / 'fixed-retrieval.json')
    for row in retrieval['source_returns']:
        path = BASE / 'sources' / (row['id'] + '.md')
        assert row['content'].encode('utf-8') == path.read_bytes()
        assert info(path)['git_blob'] == row['git_blob']
    assert len(retrieval['source_returns']) == 2
    for name in ['independent-source-preparation.md', 'contact-and-execution.md']:
        content = (BASE / name).read_bytes()
        assert not any(c < 32 and c not in (9, 10) for c in content), name
    assert not coverage['RPF_candidate_received_or_read']
    assert coverage['mathematical_objects'] == 36
    assert coverage['prior_personal_complete_mathematical_objects'] == 33
    assert coverage['first_personal_complete_mathematical_LF'] == 714
    return {'checked_utc': datetime.now(timezone.utc).isoformat(),
            'copy_objects': len(copy_rows), 'copy_rows': copies,
            'current_source_records': len(coverage['records']),
            'new_PPD_metadata_rows': len(coverage['new_PPD_review_metadata']),
            'own_prior_evidence_rows': len(coverage['retained_own_prior_evidence']),
            'intake_arrays_identical_to_read_coverage_fields': True,
            'immutable_freeze_checks': freeze_checks,
            'old_bound_objects_checked_this_pass': sum(r['bound_checked'] for r in freeze_checks),
            'fixed_SP_whole_body_return_matches': 2, 'differences': 0,
            'RPF_candidate_contact': False, 'mathematical_programs': 0,
            'received_helpers_executed_or_imported': False, 'new_review_votes': 0}


assert not (BASE / 'freeze.json').exists(), 'Already frozen; no writes permitted.'
mode = sys.argv[1]
result = verify_inputs()
if mode == 'validate':
    result['readback_target_identities'] = [
        {'path': p.name, **info(p)} for p in [BASE / 'independent-source-preparation.md',
        BASE / 'contact-and-execution.md', BASE / 'source-reading-coverage.json', BASE / 'source-intake-and-reuse.json']]
    exclusive_json('pre-freeze-validation.json', result)
    print(json.dumps({k:v for k,v in result.items() if k not in ['copy_rows','immutable_freeze_checks']}, ensure_ascii=False))
elif mode == 'freeze':
    prior = read_json(BASE / 'pre-freeze-validation.json')
    for row in prior['readback_target_identities']:
        check(BASE / row['path'], row)
    assert (BASE / 'final-readback.md').exists()
    files = sorted(p for p in BASE.rglob('*') if p.is_file())
    bound = [{'path': str(p.relative_to(BASE)), **info(p)} for p in files]
    frozen = {'kind': 'Immutable RPF old-source preparation before candidate receipt',
              'preparer': '/root/main_frontier_audit', 'frozen_utc': datetime.now(timezone.utc).isoformat(),
              'RPF_body_formulas_roles_request_received_or_read': False,
              'topic_known': True, 'topic_blindness_claim': False, 'candidate_verdict': None,
              'new_review_votes': 0, 'mathematical_programs': 0, 'received_helpers_executed_or_imported': False,
              'old_LPO_and_other_freezes_modified': False, 'actual_final_input_validation': {
                  k:v for k,v in result.items() if k not in ['copy_rows','immutable_freeze_checks']},
              'bound_files_count': len(bound), 'bound_files': bound}
    exclusive_json('freeze.json', frozen)
    print(json.dumps({'frozen_utc': frozen['frozen_utc'], 'bound_files_count': len(bound),
                      'freeze': info(BASE / 'freeze.json'), 'old_binding_differences': 0}, ensure_ascii=False))
else:
    raise ValueError('Use validate or freeze; no other operation allowed.')
