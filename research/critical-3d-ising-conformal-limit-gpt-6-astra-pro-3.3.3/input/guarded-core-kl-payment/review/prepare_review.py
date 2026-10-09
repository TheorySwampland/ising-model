"""Identity-only CK review archival and freeze; no mathematical computation."""
from pathlib import Path
import hashlib
import json

BASE = Path('/workspace/scratch/028fc82c1e64')
OUT = BASE / 'core-kl-payment-review'
AUTHOR = BASE / 'core-kl-payment-followup'
PREP = OUT / 'source-preparation'
FREEZE_SHA = '22d3ca8a08173a6d14eab28dd8eeee4570db8e4f9ea7a4bf6390ce2d9230c576'
PREP_SHA = '342a50a9d9bc4fcd122f763da5e293c20a8edbedbb14f425cec1afbf9f598dec'

def ident(path):
    b = path.read_bytes()
    return {'bytes': len(b), 'LF': b.count(b'\n'), 'CR': b.count(b'\r'),
            'sha256': hashlib.sha256(b).hexdigest(),
            'git_blob': hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}

def write_new(path, b):
    assert OUT in path.parents
    if path.exists():
        assert path.read_bytes() == b, f'refuse differing overwrite: {path}'
    else:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(b)

def dump(path, obj):
    write_new(path, (json.dumps(obj, ensure_ascii=False, indent=2)+'\n').encode())

def verify(directory, rows):
    for row in rows:
        got = ident(directory / row['path'])
        for k in ('bytes', 'LF', 'CR', 'sha256'):
            assert got[k] == row[k], (directory, row['path'], k)
        assert got['git_blob'] == row.get('git_blob', row.get('blob'))

af = ident(AUTHOR/'freeze.json')
assert af['sha256'] == FREEZE_SHA
assert (af['bytes'], af['LF'], af['CR']) == (7112, 222, 0)
doc = json.loads((AUTHOR/'freeze.json').read_text())
assert len(doc['objects']) == 26
verify(AUTHOR, doc['objects'])
files = sorted(str(p.relative_to(AUTHOR)) for p in AUTHOR.rglob('*') if p.is_file())
assert files == sorted([r['path'] for r in doc['objects']] + ['freeze.json'])
copies = []
for rel in files:
    src = AUTHOR/rel
    dst = OUT/'author-packet'/rel
    write_new(dst, src.read_bytes())
    assert src.read_bytes() == dst.read_bytes()
    copies.append({'path': str(dst.relative_to(OUT)), **ident(dst)})

pf = ident(PREP/'freeze.json')
assert pf['sha256'] == PREP_SHA
pd = json.loads((PREP/'freeze.json').read_text())
verify(PREP, pd['objects'])

source_doc = json.loads((AUTHOR/'sources-and-scope.json').read_text())
source_checks = []
for row in source_doc['sources']:
    local = AUTHOR/row['path']
    got = ident(local)
    assert all(got[k] == row[k] for k in got)
    rec = {'path': row['path'], **got}
    if 'copied_from' in row:
        original = Path(row['copied_from'])
        assert original.read_bytes() == local.read_bytes()
        rec.update({'original': str(original), 'byte_equal': True})
    source_checks.append(rec)

snap_path = BASE/'core-occupation-initial-parent.json'
snap = json.loads(snap_path.read_text())
assert snap['head'] == '54c00422ec49feb9ffc016ab7e60c7b707b82b2d'
assert snap['tree']['sha'] == snap['commit']['tree']['sha'] == '7c8652a9a133f3b5901995802e5406db8f7ea59a'
assert snap['tree']['truncated'] is False
leaves = {r['path']: r for r in snap['tree']['tree'] if r['type']=='blob'}
membership = []
for row in source_doc['sources']:
    if 'repository_path' in row:
        leaf = leaves[row['repository_path']]
        assert row['git_blob'] == leaf['sha'] and row['bytes'] == leaf['size']
        membership.append({'path': row['repository_path'], 'blob': leaf['sha'], 'bytes': leaf['size']})

ancestor_checks = []
for name, row in source_doc['verified_source_packets'].items():
    path = Path(row['source'])
    got = ident(path)
    assert all(got[k] == row[k] for k in got)
    assert (AUTHOR/'provenance'/(name+'-freeze.json')).read_bytes() == path.read_bytes()
    old = json.loads(path.read_text())
    rows = old.get('objects', old.get('files'))
    verify(path.parent, rows)
    assert len(rows) == row['bound_objects_verified']
    ancestor_checks.append({'label': name, 'path': str(path), **got,
                            'bound_objects_identity_verified': len(rows),
                            'not_new_mathematical_review': True})

extra_src = BASE/'initial-source-feasibility-diagnostic/sources/review-p25-source-moments-and-terminal-records.md'
extra_id = ident(extra_src)
assert extra_id['sha256'] == 'f914a6fa318a624f468c65dd024c680165f600f869587ccf3163f1c975c3097c'
assert (extra_id['bytes'], extra_id['LF'], extra_id['CR']) == (26222, 194, 0)
extra_dst = OUT/'reviewer-sources/P25-review.md'
write_new(extra_dst, extra_src.read_bytes())

fresh_full = [
    ('author-packet/sources/P32-GI.md', 303),
    ('author-packet/sources/P32-TP.md', 321),
    ('author-packet/sources/P32-review.md', 132),
    ('author-packet/p33-sources/ns-high-covariance-target-information.md', 318),
    ('author-packet/p33-sources/ns-source-annihilation-information.md', 244),
    ('author-packet/p33-sources/review-p33-information-payments.md', 117),
    ('author-packet/sources/IM.md', 303),
    ('reviewer-sources/P25-review.md', 194),
]
selected = [
    ('author-packet/sources/AD.md', [[190,340]]),
    ('author-packet/sources/SFN.md', [[80,129]]),
    ('author-packet/sources/CP.md', [[214,243]]),
]
retained = [('author-packet/sources/SFN.md',206), ('author-packet/sources/CP.md',271),
            ('author-packet/sources/CO.md',236), ('author-packet/sources/CO-review.md',138)]
scopes = []
for path, n in fresh_full:
    got = ident(OUT/path)
    assert got['LF'] == n
    scopes.append({'path': path, **got, 'mode': 'fresh complete',
                   'inclusive_read_ranges': [[1,n]], 'distinct_LF_read': n})
for path, ranges in selected:
    scopes.append({'path': path, **ident(OUT/path), 'mode': 'fresh selected',
                   'inclusive_read_ranges': ranges,
                   'distinct_LF_read': sum(hi-lo+1 for lo,hi in ranges)})
retained_rows = [{'path': path, **ident(OUT/path), 'inclusive_read_ranges': [[1,n]],
                  'mode': 'retained complete from prior CO task'} for path,n in retained]
assert sum(n for _,n in fresh_full) == 1932
assert sum(sum(hi-lo+1 for lo,hi in ranges) for _,ranges in selected) == 231
assert sum(n for _,n in retained) == 851
dump(OUT/'read-scope.json', {
    'unit': 'Ising 3.3.3', 'reviewer': '/root/transport_review',
    'main': {'path': 'author-packet/guarded-target-secants-and-core-kl-payment.md',
             **ident(AUTHOR/'guarded-target-secants-and-core-kl-payment.md'),
             'complete_read': [[1,230]], 'all_formulas': 'CK1–18'},
    'fresh_sources': scopes, 'fresh_complete_source_LF': 1932,
    'fresh_selected_source_LF': 231, 'retained_complete_sources': retained_rows,
    'retained_complete_source_LF': 851,
    'retained_AD_selected_ranges': [[126,205],[348,405]],
    'fresh_context': [{'path': 'author-packet/sources/P32-intake.md',
                       'inclusive_read_ranges': [[1,212]], 'context_only': True}],
    'not_freshly_read': ['author-packet/p33-sources/ns-high-covariance-information-payments-2026-10-09.md'],
    'metadata_static_read': ['author-execution-ledger.md','review-request.md',
                             'sources-and-scope.json','prepare_and_freeze.py','freeze.json'],
    'truncated_display_repair': 'Dedicated AD190–340, SFN80–129 and CP214–243 reads after combined display truncation.',
    'author_script_executed': False, 'mathematical_program_runs': 0,
    'roles': 'KR author; CO reviewer; prior SFN reviewer; no CK proof contribution.',
    'new_CK_review_votes': 1, 'new_ancestor_review_votes': 0
})
dump(OUT/'identity-evidence.json', {
    'author_freeze': af, 'author_objects_verified': 26, 'author_files_copied': 27,
    'author_copies': copies, 'source_checks': source_checks,
    'ancestor_freeze_checks': ancestor_checks,
    'source_preparation_freeze': pf, 'source_preparation_objects_verified': len(pd['objects']),
    'extra_P25_review': {'source': str(extra_src), 'copy': str(extra_dst), **extra_id},
    'fixed_snapshot': {'path': str(snap_path), **ident(snap_path),
                       'head': snap['head'], 'true_tree': snap['tree']['sha'],
                       'selected_P33_membership': membership},
    'metadata_python_executions': 2, 'mathematical_program_runs': 0,
    'failed_text_write': 'One functions.exec JS SyntaxError before apply_patch or file creation; then corrected.',
    'all_author_and_prior_packets_unchanged': True, 'repository_or_remote_mutation': False
})
verify(AUTHOR, doc['objects'])
assert ident(AUTHOR/'freeze.json') == af
verify(PREP, pd['objects'])
assert ident(PREP/'freeze.json') == pf
for name in ('review-guarded-target-secants-and-core-kl-payment.md',
             'reviewer-role-and-execution-ledger.md'):
    b = (OUT/name).read_bytes()
    assert all(v >= 32 or v == 10 for v in b), 'unexpected control byte in review text'
objects = [{'path': str(p.relative_to(OUT)), **ident(p)}
           for p in sorted(OUT.rglob('*')) if p.is_file() and p != OUT/'freeze.json']
dump(OUT/'freeze.json', {
    'unit': 'Ising 3.3.3', 'label': 'CK complete nonauthor review',
    'reviewer': '/root/transport_review', 'author': '/root/foundation_audit',
    'main': 'review-guarded-target-secants-and-core-kl-payment.md',
    'verdict': 'PASS', 'mandatory_corrections': 0,
    'author_freeze_sha256': FREEZE_SHA,
    'bound_count': len(objects), 'packet_count_including_freeze': len(objects)+1,
    'objects': objects, 'fresh_complete_source_LF': 1932,
    'fresh_selected_source_LF': 231, 'retained_complete_source_LF': 851,
    'context_LF': 212, 'mathematical_program_runs': 0,
    'new_independent_review_votes': 1, 'new_ancestor_review_votes': 0,
    'author_and_prior_packets_unchanged': True
})
print(json.dumps({'verdict': 'PASS', 'mandatory_corrections': 0,
                  'packet_files': len(objects)+1, 'bound_files': len(objects),
                  'review': ident(OUT/'review-guarded-target-secants-and-core-kl-payment.md'),
                  'freeze': ident(OUT/'freeze.json'),
                  'fresh_complete_source_LF': 1932, 'fresh_selected_source_LF': 231,
                  'retained_complete_source_LF': 851, 'mathematical_program_runs': 0}, indent=2))
