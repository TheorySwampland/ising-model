"""Author-owned metadata only: source copies, identities and bounded path audit.

No Ising calculation, symbolic test, graph enumeration or numerical experiment.
Never import or execute a received helper. Writes only this new packet directory.
"""
from pathlib import Path
import hashlib
import json
import re

ROOT = Path('/workspace/scratch/028fc82c1e64')
OUT = ROOT / 'finite-fault-correlation-followup'

def ident(p):
    b = p.read_bytes()
    return {'bytes': len(b), 'LF': b.count(b'\n'), 'CR': b.count(b'\r'),
            'sha256': hashlib.sha256(b).hexdigest(),
            'git_blob': hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}

def save(name, obj):
    p = OUT / name
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(obj, ensure_ascii=False, indent=2)+'\n')

source_specs = [
 ('DG', 'finite-deletion-geometry-followup/linear-finite-deletion-and-core-kl.md',
  'Fresh complete reread in this task, 201 LF; plaquette mechanism, restored graph, actual KL and limits.',
  'e85e53cc36c14af397580f2f9ea161e209e6402939eaec2e690ff39e416eab36'),
 ('DG-review', 'finite-deletion-geometry-review/review-linear-finite-deletion-and-core-kl.md',
  'Retained complete 139-LF reading from immediately preceding SD source preparation; not a new review vote.',
  'b5ab4b31697494cc4b446bb95ef96f1f86c2f1f45b128105aac900e2513ca5d7'),
 ('CO', 'core-reference-occupation-followup/certified-core-reference-occupation.md',
  'Fresh complete reread in this task, 236 LF; certified rule, target factor and original reference normalization.',
  '7cb8bc60cc0d5ff85e3a85fe4d7981c3861b600dfc71350a03fa02c86b8e040e'),
 ('CO-review', 'core-reference-occupation-review/review-certified-core-reference-occupation.md',
  'Retained complete 138-LF reading from SD source preparation; authored earlier by this FF author, no new independent vote.',
  '97c3bd738436a0318b8b9c2cb3b185743483650c099f8d33b256717223cca7f3'),
 ('CK', 'core-kl-payment-followup/guarded-target-secants-and-core-kl-payment.md',
  'Fresh complete read in this task, 230 LF; CK5, CK8-10, CK13, CK16-18 and source/measure attribution.',
  '5761852a50e18796e4b06471c0a93ce3e93259c4202a56f57aad7e492a26a398'),
 ('CK-review', 'core-kl-payment-review/review-guarded-target-secants-and-core-kl-payment.md',
  'Retained complete 150-LF review, this FF author was its reviewer; current task also selected its Jensen discussion. No new ancestor vote.',
  '616f0c0cc763ca597abe6575e4bfe5c7965d1d644a9d1970a3e8f2a735a3b2a3'),
 ('GI', 'p32-history-intake/sources/work/ns-covariance-guarded-information-bound.md',
  'Fresh complete read in this task for bounded attribution; guarded four-mark/success-measure log target costs. Not a proof premise.' , None),
 ('GI-review', 'p32-history-intake/sources/work/review-p32-guarded-information.md',
  'Retained complete reading from P32 intake; no fresh full reading or new review vote in FF.', None),
 ('WS', 'native-unweighted-review/source-preparation/sources/WS.md',
  'Retained complete 210-LF reading from immediately preceding SD source preparation; original Gaussian definitions only, no deleted-domain envelope.',
  '0fbd8b4b89148c296f70a4780185a1bfe14edff27be1926a6e76e501030b7939'),
 ('WS-review', 'native-unweighted-review/source-preparation/sources/WS-review.md',
  'Retained complete 104-LF reading from immediately preceding SD source preparation; no new ancestor vote.',
  '9f716f2aa443b06befd520da0cdf11da5aa355d69c7453b791b64223445186e8'),
]

snapshot_path = ROOT / 'posterior-strength-initial-parent.json'
snapshot = json.loads(snapshot_path.read_text())
tree = snapshot['tree']
assert not tree.get('truncated', False)
entries = tree['tree']
assert snapshot['head'] == '55e2fb6a2596d20b074687b479f93416bb4322b5'
assert tree['sha'] == 'd9a1062e11cfbd7f5e6841b952116a2ae526d000'
leaves = [e for e in entries if e['type'] == 'blob']

records = []
for label, relative, scope, expected_sha in source_specs:
    src = ROOT / relative
    record = ident(src)
    if expected_sha is not None:
        assert record['sha256'] == expected_sha, (label, record)
    dst = OUT / 'sources' / (label + '.md')
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_bytes(src.read_bytes())
    assert ident(dst) == record
    matches = [e for e in leaves if e['sha'] == record['git_blob']]
    work_matches = [e for e in matches if '/work/' in e['path']]
    assert matches, ('No exact published blob for source', label, record)
    records.append({'label': label, 'packet_path': str(dst.relative_to(OUT)),
                    'original_local_path': str(src), 'reading_scope': scope,
                    **record, 'fixed_remote_matches': work_matches or matches})

save('sources-and-scope.json', {
 'schema': 'FF-source-scope-v1', 'proof_inputs': ['DG', 'CO', 'CK'],
 'interface_source': ['WS'], 'bounded_attribution_only': ['GI'],
 'remote_ref': snapshot['head'], 'remote_true_tree': tree['sha'],
 'source_records': records,
 'fresh_full_LF': sum(r['LF'] for r in records if r['reading_scope'].startswith('Fresh')),
 'retained_full_LF': sum(r['LF'] for r in records if r['reading_scope'].startswith('Retained')),
 'new_independent_math_review_votes': 0,
 'author_roles': ['KR author', 'earlier CO/CK/SFN reviewer; those earlier reviews are not votes on FF'],
 'not_read_as_premises': ['peer334 batch29 source-hit main proofs/reviews', 'SD spatial deweighting for this manuscript'],
})

diff_path = ROOT / 'posterior-strength-initial-concurrency-diff.json'
diff = json.loads(diff_path.read_text())
pattern = re.compile(r'(fault|deletion|plaquette|guarded-information|core-kl|core-reference|certified-core|relative.*correlation|inverse.*correlation)', re.I)
title_hits = [e for e in leaves if '/work/' in e['path'] and e['path'].endswith('.md') and pattern.search(e['path'])]
save('fixed-remote-path-audit.json', {
 'scope': 'Exact supplied snapshot read locally; selected source blobs rebound and bounded path-title scan. No full current remote semantic census or new network fetch.',
 'snapshot_path': str(snapshot_path), 'snapshot_identity': ident(snapshot_path),
 'head': snapshot['head'], 'true_tree': tree['sha'], 'entries': len(entries), 'leaves': len(leaves), 'truncated': False,
 'concurrency_diff_path': str(diff_path), 'concurrency_diff_identity': ident(diff_path),
 'changed_paths': [d['path'] for d in diff],
 'own_unit_changes': [d['path'] for d in diff if d['path'].startswith('research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/')],
 'title_search_regex': pattern.pattern, 'bounded_title_hits': title_hits,
 'disclaimer': 'Title matches only are not semantic reading, and no absence or global novelty conclusion is drawn.'
})

save('author-execution-ledger.json', {
 'mathematical_program_executions': 0,
 'graph_enumerations': 0, 'symbolic_checkers': 0, 'numerical_scans': 0, 'simulations': 0,
 'analytic_calibrations': ['Unit square source/vacuum parity polynomial by hand', 'Long cycle formula by two paths and vacuum cycle by hand'],
 'received_helpers_executed': 0,
 'metadata_executions': [
  {'order': 1, 'command': 'uv run --no-project python finite-fault-correlation-followup/prepare_metadata.py', 'result': 'Metadata assertion failure: script incorrectly required every published review to have a /work/ path. WS-review exists at its exact blob elsewhere. Source copies were written; no mathematics was run.'},
  {'order': 2, 'command': 'uv run --no-project python finite-fault-correlation-followup/prepare_metadata.py', 'purpose': 'After allowing exact published review paths outside /work/, copy old sources, compute identities, parse fixed snapshot and bounded paths; no mathematics'},
  {'order': 3, 'command': 'uv run --no-project python finite-fault-correlation-followup/freeze_metadata.py', 'purpose': 'Final source immutability and packet identity binding only; recorded when actually run'}
 ],
 'metadata_note': 'Final freeze script completes and confirms the third execution; the first failed metadata assertion is not a mathematical failure or successful test. No helper from another agent is imported or executed.',
 'shell_reads_and_searches': 'cat/rg/ls/head only; includes an initial ls of not-yet-created packet that returned missing path. One large concurrency diff display was truncated, and complete path parsing here replaces no semantic body reading.',
 'external_search_calls': 2, 'external_search_queries': 4, 'external_primary_papers_adopted': 0,
})

print(json.dumps({'sources': len(records), 'fresh_full_LF': sum(r['LF'] for r in records if r['reading_scope'].startswith('Fresh')),
                  'retained_full_LF': sum(r['LF'] for r in records if r['reading_scope'].startswith('Retained')),
                  'snapshot_entries': len(entries), 'snapshot_leaves': len(leaves),
                  'own_changes': len([d for d in diff if d['path'].startswith('research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/')]),
                  'path_hits': len(title_hits)}, indent=2))
