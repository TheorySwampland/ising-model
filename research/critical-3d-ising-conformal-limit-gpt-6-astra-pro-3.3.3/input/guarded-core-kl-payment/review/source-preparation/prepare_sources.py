"""Identity-only CK source preparation; never read the unfrozen CK manuscript."""
from pathlib import Path
import hashlib
import json

BASE = Path('/workspace/scratch/028fc82c1e64')
OUT = BASE / 'core-kl-payment-review' / 'source-preparation'
P32 = BASE / 'p32-history-intake'
P33 = BASE / 'core-kl-payment-followup' / 'p33-sources'
SNAP = BASE / 'core-occupation-initial-parent.json'

def ident(path):
    b = path.read_bytes()
    return {'bytes': len(b), 'LF': b.count(b'\n'), 'CR': b.count(b'\r'),
            'sha256': hashlib.sha256(b).hexdigest(),
            'git_blob': hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}

def write_new(path, b):
    assert OUT in path.parents
    if path.exists():
        assert path.read_bytes() == b
    else:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(b)

def dump(path, x):
    write_new(path, (json.dumps(x, ensure_ascii=False, indent=2)+'\n').encode())

snapshot = json.loads(SNAP.read_text())
assert snapshot['head'] == '54c00422ec49feb9ffc016ab7e60c7b707b82b2d'
assert snapshot['tree']['sha'] == snapshot['commit']['tree']['sha'] == '7c8652a9a133f3b5901995802e5406db8f7ea59a'
assert snapshot['tree']['truncated'] is False
leaves = {r['path']: r for r in snapshot['tree']['tree'] if r['type'] == 'blob'}
prefix = 'research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/'
names32 = ['ns-covariance-guarded-information-bound.md',
           'ns-rare-answer-tail-information.md', 'review-p32-guarded-information.md']
names33 = ['ns-high-covariance-target-information.md',
           'ns-source-annihilation-information.md', 'review-p33-information-payments.md']
ledger32 = json.loads((P32 / 'source-identities.json').read_text())
ledger33 = json.loads((P33 / 'identities.json').read_text())
assert ledger33['ref'] == snapshot['head']
math_sources = []
for name in names32 + names33:
    src = (P32 / 'sources' / 'work' / name) if name in names32 else (P33 / name)
    got = ident(src)
    leaf = leaves[prefix + name]
    assert got['git_blob'] == leaf['sha'] and got['bytes'] == leaf['size']
    rows = ledger32 if name in names32 else ledger33['files']
    row = next(r for r in rows if Path(r['path']).name == name)
    for k in ('bytes', 'LF', 'CR', 'sha256'):
        assert got[k] == row[k]
    assert got['git_blob'] == row.get('git_blob', row.get('blob'))
    dst = OUT / 'sources' / name
    write_new(dst, src.read_bytes())
    assert dst.read_bytes() == src.read_bytes()
    math_sources.append({'path': str(dst.relative_to(OUT)), 'copied_from': str(src),
                         **got, 'fresh_complete_read': [1, got['LF']],
                         'repository_path': prefix + name, 'snapshot_leaf': leaf})
assert sum(r['LF'] for r in math_sources) == 1435

intake = P32 / 'intake.md'
assert ident(intake)['sha256'] == '401ba46c76cc2d0aeae8bfec6992c3532ba48b13bfc3f6dd56f017e3e4c1c19e'
write_new(OUT / 'sources' / 'p32-intake.md', intake.read_bytes())
for src, name in [(P32/'freeze.json', 'p32-intake-freeze.json'),
                  (P32/'source-identities.json', 'p32-source-identities.json'),
                  (P33/'identities.json', 'p33-source-identities.json')]:
    write_new(OUT/'provenance'/name, src.read_bytes())
dump(OUT / 'source-identity-and-reading-evidence.json', {
    'snapshot_file': str(SNAP), 'snapshot_identity': ident(SNAP),
    'head': snapshot['head'], 'true_tree': snapshot['tree']['sha'],
    'untruncated': True, 'tree_entry_count': len(snapshot['tree']['tree']),
    'math_sources': math_sources, 'fresh_math_source_LF': 1435,
    'intake': {'path': 'sources/p32-intake.md', **ident(intake),
               'fresh_complete_read': [1, 212], 'context_only': True},
    'unfrozen_CK_manuscript_read': False, 'CK_proof_contribution': False,
    'mathematical_program_runs': 0, 'new_independent_review_votes': 0,
    'remote_acquisition': 'None here; exact local immutable acquisition and snapshot verified.',
    'new_ancestor_review_votes': 0
})
objects = [{'path': str(p.relative_to(OUT)), **ident(p)}
           for p in sorted(OUT.rglob('*')) if p.is_file() and p != OUT/'freeze.json']
dump(OUT / 'freeze.json', {
    'label': 'CK source preparation before main-proof reading', 'unit': 'Ising 3.3.3',
    'reviewer_designate': '/root/transport_review', 'status': 'No CK verdict',
    'bound_count': len(objects), 'packet_count_including_freeze': len(objects)+1,
    'objects': objects, 'mathematical_program_runs': 0,
    'new_independent_review_votes': 0, 'unfrozen_CK_read': False
})
print(json.dumps({'packet_files': len(objects)+1,
                  'main': ident(OUT/'preparation-scope.md'),
                  'freeze': ident(OUT/'freeze.json'),
                  'fresh_math_source_LF': 1435, 'context_LF': 212,
                  'CK_verdict': None, 'mathematical_program_runs': 0}, indent=2))
