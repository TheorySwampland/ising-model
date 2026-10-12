"""Self-authored reception metadata only; never run or import source code."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

BASE = Path('/workspace/scratch/028fc82c1e64')
OWN = BASE / 'oct11-main-frontier-audit/bcr-review'
SRC = BASE / 'oct11-selected-spin-route/fnc-review-author-acceptance'
DEST = OWN / 'post-intake-fnc-author-acceptance'

def ident(path):
    b = path.read_bytes()
    b.decode('utf-8')
    return {'bytes': len(b), 'LF': b.count(b'\n'), 'CR': b.count(b'\r'),
            'final_LF': b.endswith(b'\n'), 'sha256': hashlib.sha256(b).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(b)).encode() + b'\0' + b).hexdigest()}

assert not DEST.exists()
assert not (OWN / 'review-freeze.json').exists()
fid = ident(SRC / 'acceptance-freeze.json')
assert fid['sha256'] == '87f0a8b072d5a4a7550d1dcbbb54d9d0a1b97f3ab0776365f720bb4815e6c337'
freeze = json.loads((SRC / 'acceptance-freeze.json').read_text())
assert len(freeze['bound_objects']) == freeze['bound_count'] == 18
checks = []
for row in freeze['bound_objects']:
    p = Path(row['path'])
    assert 'next-boundary-pair-mass-budget' not in str(p)
    assert all(forbidden not in str(p).lower() for forbidden in ('/mgc/', '/mce/', '/rg-main', '/rg-review'))
    actual = ident(p)
    assert all(row[k] == v for k,v in actual.items()), str(p)
    checks.append({'path': str(p), 'identity': actual, 'differences': 0})
expected_resident = sorted([str(Path(r['path']).relative_to(SRC)) for r in freeze['bound_objects']
                            if Path(r['path']).is_relative_to(SRC)] + ['acceptance-freeze.json'])
actual_resident = sorted(str(p.relative_to(SRC)) for p in SRC.rglob('*') if p.is_file())
assert actual_resident == expected_resident and len(actual_resident) == 6
DEST.mkdir()
copied = []
for name in ('selected-author-acceptance.md', 'author-reading-and-execution.md',
             'opening-contact.json', 'acceptance-freeze.json'):
    data = (SRC / name).read_bytes()
    with (DEST / name).open('xb') as f:
        f.write(data)
    assert (DEST / name).read_bytes() == data
    copied.append({'original': str(SRC / name), 'retained': str(DEST / name),
                   'identity': ident(DEST / name), 'differences': 0})
raw = json.loads((SRC / 'identity-verification.json').read_text())
skip = {'packet_checks', 'retained_pair_checks', 'source_triple_checks'}
projected = {k:v for k,v in raw.items() if k not in skip}
projected['packet_headers'] = [{k:v for k,v in r.items() if k != 'checks'} for r in raw['packet_checks']]
record = {
    'kind': 'Late FNC author acceptance during BCR complete review',
    'reviewer': '/root/main_frontier_audit', 'recorded_utc': datetime.now(timezone.utc).isoformat(),
    'directory_confirmed_absent': True, 'freeze_identity': fid,
    'bound_count_checked': 18, 'resident_files_including_freeze': 6,
    'checks': checks, 'retained_core_count': 4, 'retained_core': copied,
    'complete_actual_raw_reading': {'selected-author-acceptance.md': [1,13],
                                  'author-reading-and-execution.md': [1,37],
                                  'opening-contact.json': [1,18],
                                  'acceptance-freeze.json': [1,178]},
    'identity_verification_actual_scope': 'All nonrepeated fields; all three packet headers excluding checks; all eight historical freeze identity records; both later author-history records. No full5961LF reading or execution of its327 old binding checks.',
    'identity_verification_original_identity': ident(SRC / 'identity-verification.json'),
    'identity_verification_semantic_projection_read': projected,
    'helper': {'path': str(SRC / 'verify_fnc_reception_metadata.py'), 'scope': 'Byte identity only; text not semantically read, no execution/import/source.'},
    'root_review_receipt_bound_in_acceptance': 'Two root receipt files newly byte-checked as part of18; no semantic reading of their prose/body and no inheritance of their checks.',
    'BFV_contact': 'Only name/pending-history and freeze locator/hash metadata in this explicitly handed-off acceptance. No opening, hashing, copying or adoption of the BFV original freeze/body or any formula.',
    'new_FNC_review_votes': 0, 'new_ancestor_votes': 0,
    'current_FNC_author_acceptance': 'Accepted scoped PASS; zero objections, repair or new proof.',
    'prep_initial_intake_and_earlier_late_receipt_pending_history_unchanged': True,
    'new_GET': 0, 'remote_writes': 0, 'received_helpers_executed_imported_sourced': 0,
    'mathematical_programs': 0, 'old_frozen_or_candidate_objects_modified': False,
    'differences': 0, 'original_problem': 'OPEN',
}
with (OWN / 'late-fnc-author-acceptance-reception.json').open('x') as f:
    json.dump(record, f, ensure_ascii=False, indent=2)
    f.write('\n')
print(json.dumps({'recorded_utc': record['recorded_utc'], 'bound': 18, 'resident_files': 6,
                  'retained_core': 4, 'differences': 0,
                  'receipt_identity': ident(OWN / 'late-fnc-author-acceptance-reception.json')},ensure_ascii=False))
