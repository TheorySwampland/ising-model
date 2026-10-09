"""CO review identity-only archival and freeze. No mathematical computation."""
from pathlib import Path
import hashlib
import json

BASE = Path('/workspace/scratch/028fc82c1e64')
AUTHOR = BASE / 'core-reference-occupation-followup'
OUT = BASE / 'core-reference-occupation-review'
EXPECTED_FREEZE = '2c7b6270779d216bac08650b8762b1b37821dfaa551bafd690542dfe2dbab27d'

def identity(path):
    data = path.read_bytes()
    return {'bytes': len(data), 'LF': data.count(b'\n'), 'CR': data.count(b'\r'),
            'sha256': hashlib.sha256(data).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()}

def write_new(path, data):
    assert OUT in path.parents
    if path.exists():
        assert path.read_bytes() == data, f'refuse different overwrite: {path}'
    else:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)

def dump(path, value):
    write_new(path, (json.dumps(value, ensure_ascii=False, indent=2) + '\n').encode())

def verify_rows(directory, rows):
    for row in rows:
        got = identity(directory / row['path'])
        for key in ('bytes', 'LF', 'CR', 'sha256'):
            assert got[key] == row[key], (directory, row['path'], key)
        assert got['git_blob'] == row.get('git_blob', row.get('blob'))

author_freeze_id = identity(AUTHOR / 'freeze.json')
assert author_freeze_id['sha256'] == EXPECTED_FREEZE
author_doc = json.loads((AUTHOR / 'freeze.json').read_text())
assert len(author_doc['objects']) == 22
verify_rows(AUTHOR, author_doc['objects'])
actual_author_files = sorted(str(p.relative_to(AUTHOR)) for p in AUTHOR.rglob('*') if p.is_file())
assert actual_author_files == sorted([r['path'] for r in author_doc['objects']] + ['freeze.json'])
copied = []
for rel in actual_author_files:
    src = AUTHOR / rel
    dst = OUT / 'author-packet' / rel
    write_new(dst, src.read_bytes())
    assert dst.read_bytes() == src.read_bytes()
    copied.append({'path': str(dst.relative_to(OUT)), **identity(dst)})

source_doc = json.loads((AUTHOR / 'sources-and-scope.json').read_text())
fresh = {'CP.md': [[1, 271]], 'CP-review.md': [[1, 182]],
         'SFN.md': [[1, 206]], 'KR-review.md': [[1, 196]],
         'NS.md': [[1, 266]], 'AD.md': [[126, 205], [348, 405]]}
retained = {'KR.md': [[1, 176]], 'DH.md': [[1, 208]],
            'FRA.md': [[1, 207]], 'FRA-review.md': [[1, 123]]}
source_checks = []
scopes = []
for row in source_doc['sources']:
    src = Path(row['copied_from'])
    local = AUTHOR / row['path']
    assert src.read_bytes() == local.read_bytes()
    got = identity(local)
    assert all(got[k] == row[k] for k in got)
    source_checks.append({'path': row['path'], 'original': str(src),
                          'byte_equal': True, **got})
    name = local.name
    mode = 'fresh' if name in fresh else 'retained complete'
    ranges = fresh.get(name, retained.get(name))
    assert ranges is not None
    scopes.append({'path': 'author-packet/' + row['path'], **got,
                   'mode': mode, 'inclusive_read_ranges': ranges,
                   'distinct_LF_read': sum(hi-lo+1 for lo, hi in ranges),
                   'own_author_source': name == 'KR.md',
                   'new_independent_ancestor_review_vote': 0})
fresh_count = sum(r['distinct_LF_read'] for r in scopes if r['mode'] == 'fresh')
retained_count = sum(r['distinct_LF_read'] for r in scopes if r['mode'] != 'fresh')
assert (fresh_count, retained_count) == (1259, 714)

packet_checks = []
for name, row in source_doc['verified_source_packets'].items():
    src = Path(row['source_freeze'])
    got = identity(src)
    assert all(got[k] == row[k] for k in got)
    provenance = AUTHOR / 'provenance' / (name + '-freeze.json')
    assert provenance.read_bytes() == src.read_bytes()
    original_doc = json.loads(src.read_text())
    rows = original_doc.get('objects', original_doc.get('files'))
    verify_rows(src.parent, rows)
    assert len(rows) == row['bound_objects_verified']
    packet_checks.append({'packet': name, 'freeze': str(src), **got,
                          'bound_objects_identity_verified': len(rows),
                          'not_new_mathematical_review': True})

dump(OUT / 'read-scope.json', {
    'reviewer': '/root/transport_review', 'unit': 'Ising 3.3.3',
    'main': {'path': 'author-packet/certified-core-reference-occupation.md',
             **identity(AUTHOR / 'certified-core-reference-occupation.md'),
             'inclusive_read_ranges': [[1, 236]], 'all_formulas': 'CO1–13'},
    'sources': scopes, 'fresh_source_LF': fresh_count,
    'retained_complete_source_LF': retained_count,
    'source_display_repair': 'NS first combined display truncated; dedicated LF1–125 completes all 266 LF.',
    'metadata_static_reads': ['author-execution-ledger.md', 'review-request.md',
                              'sources-and-scope.json', 'prepare_and_freeze.py', 'freeze.json'],
    'author_script_executed': False,
    'P32': 'Message only; no theorem premise.',
    'independence': 'KR author; prefreeze CO candidate announcement received without proof contribution; CO first draft reading after freeze.',
    'new_CO_independent_review_votes': 1, 'new_ancestor_review_votes': 0,
    'mathematical_program_runs': 0
})
dump(OUT / 'identity-evidence.json', {
    'author_freeze': author_freeze_id,
    'author_bound_objects_verified': 22,
    'author_packet_files_copied': len(copied), 'copies': copied,
    'source_copy_checks': source_checks,
    'source_freeze_identity_checks': packet_checks,
    'metadata_program_runs': 1, 'mathematical_program_runs': 0,
    'author_script_executed': False,
    'write_scope': str(OUT), 'old_packets_unchanged': True
})
verify_rows(AUTHOR, author_doc['objects'])
assert identity(AUTHOR / 'freeze.json') == author_freeze_id
objects = [{'path': str(p.relative_to(OUT)), **identity(p)}
           for p in sorted(OUT.rglob('*')) if p.is_file() and p != OUT / 'freeze.json']
dump(OUT / 'freeze.json', {
    'unit': 'Ising 3.3.3', 'label': 'CO complete nonauthor review',
    'reviewer': '/root/transport_review', 'author': '/root/foundation_audit',
    'main': 'review-certified-core-reference-occupation.md',
    'verdict': 'PASS', 'mandatory_corrections': 0,
    'bound_count': len(objects), 'packet_count_including_freeze': len(objects) + 1,
    'author_freeze_sha256': EXPECTED_FREEZE,
    'objects': objects, 'mathematical_program_runs': 0,
    'new_independent_review_votes': 1, 'new_ancestor_review_votes': 0,
    'source_fresh_LF': fresh_count, 'source_retained_LF': retained_count,
    'prior_packets_and_repository_unchanged': True
})
print(json.dumps({'verdict': 'PASS', 'mandatory_corrections': 0,
    'packet_files': len(objects) + 1, 'bound_files': len(objects),
    'review': identity(OUT / 'review-certified-core-reference-occupation.md'),
    'freeze': identity(OUT / 'freeze.json'),
    'source_fresh_LF': fresh_count, 'source_retained_LF': retained_count,
    'mathematical_program_runs': 0}, indent=2))
