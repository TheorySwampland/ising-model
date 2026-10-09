"""BS review metadata only: no mathematical tests or source-helper execution."""
from pathlib import Path
import hashlib
import json
import shutil

ROOT = Path('/workspace/scratch/028fc82c1e64')
AUTHOR = ROOT / 'bulk-small-dose-quotient'
OUT = ROOT / 'bulk-small-dose-quotient-review'

def identity_bytes(data):
    return {'bytes': len(data), 'LF': data.count(b'\n'), 'CR': data.count(b'\r'),
            'sha256': hashlib.sha256(data).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()}

def identity(path):
    data = path.read_bytes()
    data.decode('utf-8')
    return identity_bytes(data)

af = json.loads((AUTHOR / 'freeze.json').read_text())
assert identity(AUTHOR / 'freeze.json')['sha256'] == 'b8a0b1794956d934ee0d57ffafc583746b7ed8e3f1dffbc9e8badc715e6346e6'
expected = {x['path'] for x in af['objects']} | {'freeze.json'}
actual = {str(p.relative_to(AUTHOR)) for p in AUTHOR.rglob('*') if p.is_file()}
assert expected == actual and len(actual) == 31
checks = []
for item in af['objects']:
    found = identity(AUTHOR / item['path'])
    assert all(found[k] == item[k] for k in found), item['path']
    checks.append({'path': item['path'], **found, 'matches_author_freeze': True})
for rel in sorted(actual):
    dest = OUT / 'author-packet' / rel
    dest.parent.mkdir(parents=True, exist_ok=True)
    data = (AUTHOR / rel).read_bytes()
    if dest.exists():
        assert dest.read_bytes() == data, rel
    else:
        shutil.copyfile(AUTHOR / rel, dest)
    assert dest.read_bytes() == data

rg = ROOT / 'raw-gaussian-positive-time-interface-review'
assert identity(rg / 'freeze.json')['sha256'] == '809342a27dee95c7584d536fabc7c94fe9ca4ffca8efa26b56d5a22e2d3ec55e'
retained = []
for label in ('PAI', 'WA', 'NCS'):
    old = rg / 'author-packet' / 'interface-sources' / (label + '.md')
    now = AUTHOR / 'sources' / (label + '.md')
    assert now.read_bytes() == old.read_bytes()
    retained.append({'label': label, 'prior_copy': str(old), 'current_path': 'sources/' + label + '.md',
                     **identity(now), 'byte_equal_to_complete_RG_review_input': True})

mapping = json.loads((AUTHOR / 'sources/own97-canonical-original-mapping.json').read_text())
restored = []
for label, local in (('QAB', 'QAB.md'), ('QABR', 'QAB-review.md')):
    expected_original = next(o for o in mapping['objects'] if o['label'] == label)
    lines = (AUTHOR / 'sources' / local).read_bytes().splitlines(keepends=True)
    assert len(lines) >= 4 and b'Adopted in Ising' in lines[2] and lines[3] == b'\n'
    result = identity_bytes(b''.join(lines[:2] + lines[4:]))
    assert result['git_blob'] == expected_original['restored_original_blob']
    assert result['sha256'] == expected_original['restored_original_sha256']
    assert result['bytes'] == expected_original['restored_bytes']
    assert result['LF'] == expected_original['restored_LF']
    restored.append({'label': label, 'operation': 'delete only canonical LF lines 3 and 4 in memory', **result})

scope = json.loads((AUTHOR / 'sources-and-scope.json').read_text())
scope_checks = []
for item in scope['sources'] + scope['concurrent_sources']:
    got = identity(AUTHOR / item['path'])
    assert all(got[k] == item[k] for k in got)
    if 'copied_from' in item:
        assert Path(item['copied_from']).read_bytes() == (AUTHOR / item['path']).read_bytes()
    scope_checks.append({'path': item['path'], 'identity_match': True, 'local_origin_match': 'copied_from' in item})

fresh = {
 'sources/QAB.md': [(1,237)], 'sources/QAB-review.md': [(1,162)],
 'sources/WS.md': [(1,210)], 'sources/WS-review.md': [(1,104)],
 'sources/SMC.md': [(1,72),(254,284)],
 'concurrent-sources/peer334-native-capacity-progress.md': [(1,38),(287,320)],
 'concurrent-sources/peer334-review-native-binder-floor.md': [(1,60)],
 'concurrent-sources/own99-QNC.md': [(1,74),(198,275)],
 'concurrent-sources/own99-QNC-review.md': [(1,42),(141,173)],
 'concurrent-sources/peer335-cubic-variance-cancellation.md': [(1,80),(273,361),(423,448)],
 'concurrent-sources/peer335-review-cubic-variance-cancellation.md': [(1,47),(232,262)],
 'concurrent-sources/peer335-posterior-fourth-budget.md': [(1,251)],
 'concurrent-sources/peer335-review-posterior-fourth-budget.md': [(1,55),(185,221)],
 'concurrent-sources/raw-quotient-source-information-separation.md': [(1,97),(194,257)],
 'concurrent-sources/review-raw-quotient-source-information-separation.md': [(1,47),(123,170)],
}
read_objects = []
for rel, ranges in fresh.items():
    ident = identity(AUTHOR / rel)
    seen = set()
    for start, end in ranges:
        assert 1 <= start <= end <= ident['LF']
        seen.update(range(start, end + 1))
    read_objects.append({'path': 'author-packet/' + rel, **ident, 'fresh_ranges_inclusive': ranges,
                         'distinct_fresh_LF': len(seen), 'complete_fresh_body': len(seen) == ident['LF'],
                         'purpose': 'proof interface' if rel in fresh and rel.startswith('sources/') and rel != 'sources/SMC.md' else 'bounded frontier/provenance context; not a new ancestor review'})
assert sum(o['distinct_fresh_LF'] for o in read_objects) == 2047
assert sum(o['LF'] for o in retained) == 768
readscope = {'reviewer': 'foundation_audit', 'candidate_complete_LF': 217,
 'fresh_source_distinct_LF': 2047, 'complete_fresh_source_LF': 964, 'selected_context_LF': 1083,
 'retained_complete_source_LF': 768, 'fresh_source_objects': read_objects, 'retained_complete_sources': retained,
 'retained_review_freeze': identity(rg / 'freeze.json'),
 'metadata_scope': 'Author main/request/freeze/sources-and-scope/author ledger and canonical mappings read completely. Acquisition and concurrency JSON verified/parsed as metadata; only selected header/path information was semantically inspected. Not a fresh audit of every changed path.',
 'noninheritance': 'Author claims of complete CV/RQS/QNC reviews are not inherited as reviewer reading. QNB/deeper ancestors are adopted through accepted QAB, not freshly audited. Broad truncated search output is not a full read.',
 'new_BS_review_votes': 1, 'new_ancestor_review_votes': 0}
(OUT / 'read-scope.json').write_text(json.dumps(readscope, indent=2) + '\n')
evidence = {'operation_type': 'identity metadata only', 'author_freeze': identity(AUTHOR / 'freeze.json'),
 'bound_objects_verified': len(checks), 'author_packet_files_copied': len(actual), 'checks': checks,
 'retained_source_equality': retained, 'canonical_original_restoration': restored, 'source_ledger_checks': scope_checks,
 'mathematical_program_runs': 0, 'symbolic_checker_runs': 0, 'numerical_scans': 0, 'test_replays': 0,
 'remote_acquisitions': 0, 'original_files_modified': 0, 'all_original_files_still_equal': all((AUTHOR / p).read_bytes() == (OUT / 'author-packet' / p).read_bytes() for p in actual)}
(OUT / 'identity-evidence.json').write_text(json.dumps(evidence, indent=2) + '\n')
print(json.dumps({'author_bound_verified': len(checks), 'copied': len(actual), 'fresh_source_LF': 2047,
                  'retained_source_LF': 768, 'canonical_restorations': len(restored), 'math_runs': 0}))
