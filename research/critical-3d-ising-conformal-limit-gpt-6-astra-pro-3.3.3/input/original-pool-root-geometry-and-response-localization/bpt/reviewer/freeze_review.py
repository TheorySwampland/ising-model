from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import sys

# This actor's own exclusive freeze and read-only metadata check. No math or received code.
OUT = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/bpt-review')
PREP = OUT.parent / 'bpt-review-preparation'
AUTHOR = Path('/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/post-rce-parity-connectivity-response-route')
FREEZE = OUT / 'review-freeze.json'
FIELDS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))

def identity(path):
    raw = path.read_bytes()
    raw.decode('utf-8')
    return dict(bytes=len(raw), LF=raw.count(b'\n'), CR=raw.count(b'\r'),
                final_LF=raw.endswith(b'\n'), sha256=hashlib.sha256(raw).hexdigest(),
                git_blob=hashlib.sha1(b'blob ' + str(len(raw)).encode() + b'\0' + raw).hexdigest())

def expected(row):
    source = row.get('identity', row)
    return {key: source[key] for key in FIELDS}

mode = sys.argv[1]
if mode == 'create':
    assert not FREEZE.exists()
    verification = read(OUT / 'direct-verification.json')
    assert verification['differences'] == []
    assert verification['check_count'] == 310
    author_freeze = read(AUTHOR / 'candidate-freeze.json')
    initial = read(OUT / 'initial-candidate-reception.json')
    assert identity(AUTHOR / 'candidate-freeze.json') == initial['manifest']['identity']
    for row in author_freeze['bound_objects']:
        assert identity(Path(row['path'])) == expected(row), row['path']
    prior = read(OUT / 'prior-source-reading.json')
    assert identity(PREP / 'preparation-freeze.json') == prior['prior_freeze']['identity']
    assert identity(PREP / 'source-scope.json') == prior['scope_identity']
    assert (OUT / 'final-readback.md').exists()
    resident = sorted(p for p in OUT.rglob('*') if p.is_file())
    external = sorted(set([Path(r['path']) for r in author_freeze['bound_objects']] +
                          [AUTHOR / 'candidate-freeze.json', PREP / 'preparation-freeze.json',
                           PREP / 'source-scope.json', PREP / 'peer-ledger-requested-projection.json']))
    rows = []
    for path in resident + external:
        rows.append({'path': str(path), **identity(path),
                     'category': 'resident reviewer record or exact received copy' if path.is_relative_to(OUT)
                     else 'external immutable author/source/preparation direct evidence'})
    now = datetime.now(timezone.utc).isoformat()
    packet = {
        'kind': 'BPT-v1 complete independent nonauthor review freeze',
        'actor': '/root/source_response_route', 'frozen_utc': now,
        'candidate_author': '/root/main_frontier_audit',
        'candidate_manifest': {'path': str(AUTHOR / 'candidate-freeze.json'),
                               'identity': identity(AUTHOR / 'candidate-freeze.json')},
        'review_main': {'path': str(OUT / 'complete-independent-review.md'),
                        'identity': identity(OUT / 'complete-independent-review.md')},
        'verdict': 'PASS within stated scope',
        'required_changes': 0, 'optional_revision_requests': 0,
        'mathematical_blockers': 0, 'unresolved_objections': 0, 'candidate_repairs': 0,
        'independent_BPT_review_votes': 1,
        'author_or_root_or_source_votes_added': 0,
        'proof_coverage': {'main_LF': 333, 'numbered_displays': 29,
                           'consecutive_main_intervals': 30, 'request_groups': 10,
                           'all_unnumbered_proofs': True},
        'scope': {'candidate_direct_objects_including_manifest': 40,
                   'old_personal_source_records': 20, 'current_complete_objects': 16,
                   'navigation': 'ENTRY1-40 only; ledger18 fields/eight mappings only',
                   'received_helper': 'inert identity/copy only',
                   'deep_guard_replay': False},
        'verification_before_freeze': {'path': str(OUT / 'direct-verification.json'),
                                       'checks': 310, 'differences': 0},
        'execution': {'mathematical_programs': 0,
                       'received_helper_execution_import_source_adaptation': 0,
                       'current_failed_runs_or_launches': 0, 'current_display_clips': 0,
                       'fresh_GETs': 0, 'remote_or_peer_or_old_object_writes': 0},
        'resident_bound': len(resident), 'external_bound': len(external),
        'bound_count': len(rows), 'resident_files_including_freeze': len(resident) + 1,
        'bound_objects': rows, 'original_problem': 'OPEN',
        'postfreeze_readonly_check': 'Required after this exclusive creation; not preclaimed as completed.'
    }
    with FREEZE.open('x', encoding='utf-8') as stream:
        stream.write(json.dumps(packet, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps({'frozen_utc': now, 'manifest': identity(FREEZE),
                      'resident_bound': len(resident), 'external_bound': len(external),
                      'bound_count': len(rows), 'files_including_freeze': len(resident) + 1,
                      'main': identity(OUT / 'complete-independent-review.md')}, ensure_ascii=False))
elif mode == 'check':
    packet = read(FREEZE)
    mismatches = []
    for row in packet['bound_objects']:
        actual = identity(Path(row['path']))
        if actual != expected(row):
            mismatches.append({'path': row['path'], 'actual': actual, 'expected': expected(row)})
    actual_set = sorted(str(p) for p in OUT.rglob('*') if p.is_file())
    wanted_set = sorted([r['path'] for r in packet['bound_objects'] if Path(r['path']).is_relative_to(OUT)] + [str(FREEZE)])
    if actual_set != wanted_set:
        mismatches.append({'kind': 'resident-fileset', 'actual': actual_set, 'expected': wanted_set})
    result = {'checked_utc': datetime.now(timezone.utc).isoformat(),
              'manifest': identity(FREEZE), 'checks': len(packet['bound_objects']) + 1,
              'bound_count': len(packet['bound_objects']), 'resident_files': len(actual_set),
              'differences': mismatches, 'read_only': True}
    print(json.dumps(result, ensure_ascii=False))
    assert not mismatches
else:
    raise ValueError('Only create or check modes are valid.')
