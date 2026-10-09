"""RH review identity operations only. No mathematical program or helper run."""
from pathlib import Path
import hashlib
import json
import shutil

ROOT = Path('/workspace/scratch/028fc82c1e64')
AUTHOR = ROOT / 'raw-even-source-hessian-followup'
OUT = ROOT / 'raw-even-source-hessian-review'

def ident_bytes(data):
    data.decode('utf-8')
    return {'bytes': len(data), 'LF': data.count(b'\n'), 'CR': data.count(b'\r'),
            'sha256': hashlib.sha256(data).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()}

def ident(path):
    return ident_bytes(path.read_bytes())

def copy_exact(origin, target):
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.exists():
        assert target.read_bytes() == origin.read_bytes(), str(target)
    else:
        shutil.copyfile(origin, target)
    assert target.read_bytes() == origin.read_bytes()

author_freeze = json.loads((AUTHOR / 'freeze.json').read_text())
assert ident(AUTHOR / 'freeze.json')['sha256'] == '2e414901433d6249088e968ea857f8cb0858a923c02a111edda300988b61b57d'
paths = {o['path'] for o in author_freeze['objects']} | {'freeze.json'}
actual = {str(p.relative_to(AUTHOR)) for p in AUTHOR.rglob('*') if p.is_file()}
assert paths == actual and len(paths) == 15
checks = []
for obj in author_freeze['objects']:
    got = ident(AUTHOR / obj['path'])
    assert all(got[k] == obj[k] for k in got), obj['path']
    checks.append({'path': obj['path'], **got, 'matches_author_freeze': True})
for rel in sorted(paths):
    copy_exact(AUTHOR / rel, OUT / 'author-packet' / rel)

source_checks = []
for obj in json.loads((AUTHOR / 'sources-and-scope.json').read_text())['sources']:
    got = ident(AUTHOR / obj['path'])
    assert all(got[k] == obj[k] for k in got)
    if 'copied_from' in obj:
        assert Path(obj['copied_from']).read_bytes() == (AUTHOR / obj['path']).read_bytes()
    source_checks.append({'path': obj['path'], 'identity_match': True,
                          'origin_byte_match': True if 'copied_from' in obj else 'API checked separately'})

api_checks = []
for label, item in zip(('PFT.md','PFT-review.md'), json.loads((AUTHOR / 'pft-acquisition.json').read_text())):
    assert item['status'] == 'fulfilled'
    data = item['value']['structuredContent']
    assert data['encoding'] == 'utf-8'
    body = data['content'].encode('utf-8')
    assert body == (AUTHOR / 'sources' / label).read_bytes()
    assert ident_bytes(body)['git_blob'] == data['sha']
    assert '/1234c931550c853691e306f335d25ef4360f3d4b/' in data['display_url']
    api_checks.append({'label': label, 'returned_git_blob': data['sha'], 'fixed_url': data['display_url'],
                       'exact_decoded_body_match': True})

pft_lines = (AUTHOR / 'sources/PFT.md').read_bytes().splitlines(keepends=True)
assert b'Adopted in Ising' in pft_lines[2] and pft_lines[3] == b'\n'
original_pft = ident_bytes(b''.join(pft_lines[:2] + pft_lines[4:]))
assert original_pft['bytes'] == 18822 and original_pft['LF'] == 286
assert original_pft['sha256'] == 'fec5ba067eccdeebd29da8b74ef8792067a5ceb74aa188cb2414c67cf4a06155'
assert original_pft['git_blob'] == '710c3d3e3bbcb253cc3f4a8af47d464f972c5017'

rg = ROOT / 'raw-gaussian-positive-time-interface-review'
bs = ROOT / 'bulk-small-dose-quotient-review'
assert ident(rg / 'freeze.json')['sha256'] == '809342a27dee95c7584d536fabc7c94fe9ca4ffca8efa26b56d5a22e2d3ec55e'
assert ident(bs / 'freeze.json')['sha256'] == 'd5fc9604066c5bedde956f41739cbbe885f56ad7d778b5fe8d1e09e266b5805e'
origins = {
 'PAI.md': rg / 'author-packet/interface-sources/PAI.md',
 'FD.md': rg / 'author-packet/sources/finite-strength-deletion-energy.md'}
for label, origin in origins.items():
    copy_exact(origin, OUT / 'prepared-sources' / label)
for label in ('PF.md','PF-review.md','GLM.md'):
    assert (OUT / 'prepared-sources' / label).read_bytes() == (AUTHOR / 'sources' / label).read_bytes()
assert (AUTHOR / 'sources/RG.md').read_bytes() == (rg / 'author-packet/raw-gaussian-to-allocation-interface.md').read_bytes()
assert (AUTHOR / 'sources/WS.md').read_bytes() == (bs / 'author-packet/sources/WS.md').read_bytes()

fresh = {
 'author-packet/sources/PF.md': [(1,251)],
 'author-packet/sources/PF-review.md': [(1,221)],
 'author-packet/sources/GLM.md': [(1,248)],
 'prepared-sources/GLM-review.md': [(1,220)],
 'author-packet/sources/PFT.md': [(1,288)],
 'author-packet/sources/PFT-review.md': [(1,219)],
 'author-packet/sources/RG.md': [(75,170)],
 'prepared-sources/PAI.md': [(1,112)],
 'author-packet/sources/LG.md': [(112,138)],
 'prepared-sources/FD.md': [(1,155)]}
reads = []
for rel, ranges in fresh.items():
    got = ident(OUT / rel)
    seen = set()
    for start, end in ranges:
        assert 1 <= start <= end <= got['LF']
        seen.update(range(start, end + 1))
    reads.append({'path': rel, **got, 'fresh_ranges_inclusive': ranges,
                  'distinct_fresh_LF': len(seen), 'complete_fresh_read': len(seen) == got['LF']})
assert sum(o['distinct_fresh_LF'] for o in reads) == 1837
assert sum(o['LF'] for o in reads if o['complete_fresh_read']) == 1447
retained = [{'path': rel, **ident(OUT / rel), 'scope': 'earlier complete RG or BS review reading retained; not a new full read'}
            for rel in ('author-packet/sources/RG.md', 'prepared-sources/PAI.md', 'author-packet/sources/WS.md')]
assert sum(o['LF'] for o in retained) == 648
scope = {'reviewer': 'foundation_audit', 'candidate_complete_LF': 232, 'request_complete_LF': 22,
 'fresh_local_source_distinct_LF': 1837, 'fresh_complete_source_LF': 1447,
 'fresh_selected_source_LF': 390, 'retained_complete_proof_interface_LF': 648,
 'fresh_source_reads': reads, 'retained_complete_reads': retained,
 'primary_scope_file': 'primary-retrieval-scope.json',
 'chronology': ['DSS and PF/GLM preparation before RH freeze; RH main not read then',
 'Root announcement of own100 recorded as notice only',
 'Received exact RH-v1 freeze and read complete RH main',
 'Fresh complete PFT288/review219 reading at author-captured fixed1234c931, then exact adoption check'],
 'metadata_scope': 'Complete author freeze/request/sources-and-scope/author ledger and concurrency metadata; API bodies locally byte-verified. No new GitHub retrieval or semantic read of other batch100 paths.',
 'deeper_boundary': 'DSS induction and DO/SHF/HC not freshly reviewed; PFT adopted with its published contracts and review. LG selected rank-one context only. FD selected redisplay while locating filtering; no fresh whole FD audit.',
 'accidental_output': 'One metadata key-inspection printed an acquisition value and was truncated; not added to source semantic scope or program count.',
 'new_RH_review_votes': 1, 'new_ancestor_review_votes': 0}
(OUT / 'read-scope.json').write_text(json.dumps(scope, indent=2) + '\n')
evidence = {'operation': 'identity checks only, not a mathematical test',
 'author_freeze': ident(AUTHOR / 'freeze.json'), 'author_bound_verified': len(checks),
 'author_files_copied': len(paths), 'bound_checks': checks, 'source_ledger_checks': source_checks,
 'PFT_API_checks': api_checks,
 'PFT_original_navigation_restoration': {'operation': 'remove only canonical LF3–4 in memory',
                                       **original_pft, 'matches_original_identity_in_complete_review': True},
 'prior_review_freezes': {'RG':ident(rg/'freeze.json'),'BS':ident(bs/'freeze.json')},
 'original_author_package_unchanged': all((AUTHOR/r).read_bytes() == (OUT/'author-packet'/r).read_bytes() for r in paths),
 'math_program_runs': 0, 'symbolic_checker_runs': 0, 'math_replays': 0, 'numerical_scans': 0,
 'source_helper_executions': 0, 'remote_GitHub_acquisitions': 0, 'old_objects_modified': 0}
(OUT / 'identity-evidence.json').write_text(json.dumps(evidence, indent=2) + '\n')
print(json.dumps({'author_bound':len(checks),'author_files':len(paths),'source_fresh_LF':1837,
                  'source_complete_LF':1447,'source_selected_LF':390,'math_runs':0,'PFT_API_body_matches':len(api_checks)}))
