"""DG source-copy and identity metadata only; no mathematical computation."""
from pathlib import Path
import hashlib
import json

BASE = Path('/workspace/scratch/028fc82c1e64')
OUT = BASE / 'finite-deletion-geometry-followup'
UG = BASE / 'unguarded-core-kl-followup'

def identity(path):
    b = path.read_bytes()
    b.decode('utf-8')
    return {'bytes': len(b), 'LF': b.count(b'\n'), 'CR': b.count(b'\r'),
            'sha256': hashlib.sha256(b).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(b)).encode() + b'\0' + b).hexdigest()}

def save(path, content):
    assert OUT in path.parents
    if path.exists():
        assert path.read_bytes() == content, f'refuse differing overwrite: {path}'
    else:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content)

def dump(path, obj):
    save(path, (json.dumps(obj, ensure_ascii=False, indent=2) + '\n').encode())

source_freeze = UG / 'freeze.json'
assert identity(source_freeze)['sha256'] == 'e11eb5d1ee150b443b9c142fa95b56ab375239c7f812205e7e8a3b0b8065320a'
frozen = json.loads(source_freeze.read_text())
rows = frozen['objects']
by_path = {r['path']: r for r in rows}
for row in rows:
    got = identity(UG / row['path'])
    for field in ('bytes', 'LF', 'CR', 'sha256', 'git_blob'):
        assert got[field] == row[field], (row['path'], field)
save(OUT / 'provenance' / 'UG-freeze.json', source_freeze.read_bytes())
save(OUT / 'provenance' / 'UG-sources-and-scope.json', (UG/'sources-and-scope.json').read_bytes())

specs = [
    ('ambient-core-restoration-and-discounted-kl.md', 'UG.md', 242,
     'Joint root/foundation author freeze; independent review pending when DG began. Restoration is credited and fully re-proved, not presumed PASS. Cubic-shell baseline and original cost architecture compared.'),
    ('sources/CP.md', 'CP.md', 271,
     'Retained previous complete proof, including author previous CP reviewer role. Actual consistent core/source projection, CP11–13 and fixed-source passage.'),
    ('sources/CO.md', 'CO.md', 236,
     'Retained previous complete author proof, independently reviewed separately. Certified-root rule, full original exterior kernels/theta and marked FK occupation.'),
    ('sources/CO-review.md', 'CO-review.md', 138,
     'Retained previous complete independent PASS/0 record, no DG vote.'),
    ('sources/CK.md', 'CK.md', 230,
     'Retained complete prior authored proof and full UG-stage reread. Target secant, ordinary loss submeasure, original normalizers and first Gaussian loss-selected moment.'),
    ('sources/CK-review.md', 'CK-review.md', 150,
     'Retained complete fresh UG-stage reading of independent PASS/0; no DG vote.'),
    ('sources/SFN.md', 'SFN.md', 206,
     'Retained complete prior authored proof; exact local source-normalized minor and original prefix/loss bound, adopted through CP/CK.'),
    ('sources/WS.md', 'WS.md', 210,
     'Retained complete UG-stage fresh read at canonical byte identity. Only unconditional all-real WS4–5 used; no power/weak-channel premise.'),
    ('sources/WS-review.md', 'WS-review.md', 104,
     'Retained complete UG-stage fresh read of exact canonical review; original math-freeze/canonical metadata distinction preserved.'),
]
sources = []
for rel, name, lf, scope in specs:
    assert rel in by_path
    src = UG / rel
    got = identity(src)
    assert got['LF'] == lf
    dst = OUT / 'sources' / name
    save(dst, src.read_bytes())
    sources.append({'path': str(dst.relative_to(OUT)), 'copied_from': str(src),
                    **got, 'bound_by_source_freeze': 'provenance/UG-freeze.json',
                    'read_mode': 'retained previous complete', 'inclusive_prior_read_range': [1,lf],
                    'fresh_read_ranges_this_continuation': [], 'used_scope': scope})

dump(OUT / 'sources-and-scope.json', {
    'unit': 'Ising 3.3.3', 'label': 'DG author v1', 'author': '/root/foundation_audit',
    'sources': sources, 'verified_parent_freeze': {'path': str(source_freeze), **identity(source_freeze),
       'bound_objects_verified': len(rows), 'semantic_reading_not_inferred_from_metadata': True},
    'fresh_mathematical_source_body_LF': 0,
    'retained_complete_source_LF': sum(s['LF'] for s in sources),
    'new_manuscript_readback': 'Complete DG1–19 main and all prose read back after drafting; author check, not independent review.',
    'external_search': 'external-and-local-search-scope.md; bounded two-engine metadata/snippet lookups, one failed primary PDF open; zero primary theorem-body readings or adopted external theorem.',
    'local_search': 'Existing own-unit local checkout only; not current-remote or all-unit census; no priority claim.',
    'UG_status_scope': 'Joint author-frozen object was pending independent review when this continuation began; no PASS presumed in DG. Required restoration proof repeated with full ancestry.',
    'deeper_inputs': 'NS/DH/P32/AD/FRA and primary GKS/FK ancestry adopted only through the exact CP/CO/CK interfaces already completely read earlier. No fresh deep-source audit claimed.',
    'P33_P34_context': 'Their previously read full scope remains in UG/CK immutable packets; not freshly reread or new premises here.',
    'roles': {
        'foundation': 'Sole new DG author: plaquette-restriction argument, incidence improvement, sharpness, polynomial compensation and scale consequence. Prior SFN/DH/CO/CK author, CP reviewer and UG coauthor.',
        'root': 'DG direction and formula recipient only; no new DG proof supplied before this freeze. Prior joint UG author remains credited.',
        'other_agents': 'No helper, geometry proof or DG repair used. Transport only sent a later source-intake availability notice; its new intake was not read for this proof.'},
    'mathematical_program_runs': 0, 'new_independent_review_votes': 0,
    'writes': 'New scratch directory only; old packets, repo, peer units and remote unchanged.'})

main = OUT / 'linear-finite-deletion-and-core-kl.md'
assert identity(main)['CR'] == 0
objects = [{'path': str(p.relative_to(OUT)), **identity(p)}
           for p in sorted(OUT.rglob('*')) if p.is_file() and p.name != 'freeze.json']
dump(OUT / 'freeze.json', {
    'unit': 'Ising 3.3.3', 'label': 'DG author v1', 'date_UTC': '2026-10-09',
    'author': '/root/foundation_audit', 'main': main.name,
    'status': 'author frozen; requires complete separate nonauthor review',
    'bound_count': len(objects), 'packet_count_including_freeze': len(objects)+1,
    'objects': objects, 'mathematical_program_runs': 0, 'new_independent_review_votes': 0,
    'verification': 'Pinned UG freeze and all 28 bound objects verified; all nine copied source objects exactly match it. Complete main author readback, UTF-8 and zero-CR new main. Metadata work only.',
    'old_packets_repository_peer_and_remote_unchanged': True})
print(json.dumps({'packet_files': len(objects)+1, 'bound_files': len(objects),
                  'main': identity(main), 'freeze': identity(OUT/'freeze.json'),
                  'retained_source_LF': sum(s['LF'] for s in sources),
                  'fresh_source_body_LF': 0, 'mathematical_program_runs': 0}, indent=2))
