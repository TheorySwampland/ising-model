"""Independent metadata-only source preparation; never reads candidate bodies."""
from pathlib import Path
import hashlib
import json
from datetime import datetime, timezone

BASE = Path('/workspace/scratch/028fc82c1e64')
OUT = BASE / 'posterior-hessian-review/source-preparation'

def ident(data):
    return {'bytes': len(data), 'LF': data.count(b'\n'), 'CR': data.count(b'\r'),
            'sha256': hashlib.sha256(data).hexdigest(),
            'git_blob': hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()}

def put(path, data):
    dest = OUT / path
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.exists():
        assert dest.read_bytes() == data, f'existing object differs: {path}'
    else:
        dest.write_bytes(data)

rows = [
 ('RH main', 'own102-posterior-intake/sources/context/raw-even-posterior-and-source-hessian.md', 'sources/RH.md', 'cd3480a9d26bcb4026e481e3059ac2d5970ea770862f945265e86d3d4365fa8b', 'b1727c462076352366998f8f3faee89e91c62a55', 232),
 ('RH existing complete review', 'raw-even-source-hessian-review/review-raw-even-posterior-and-source-hessian.md', 'sources/RH-review.md', 'a5182d5b8936c34a3670c082b04527c303893e17ee95936c845948fad74ed799', 'f063b0ad47b6fb71898e33b0260765e0a2ad0e77', 205),
 ('PAT canonical main', 'own102-posterior-intake/sources/PAT/posterior-appell-transfer-and-all-strength-tensors.md', 'sources/PAT.md', '2bcef9e5eb2b63e111bb9baa602de86ac69db05c0c228ab5c81aa9ea6a9fc535', 'f9fbe9c109948217e0c4f4755c395df936dd4904', 262),
 ('PAT canonical complete review', 'own102-posterior-intake/sources/PAT/review-posterior-appell-transfer-and-all-strength-tensors.md', 'sources/PAT-review.md', 'bbf0a0690e3534f1b88ce795af2a633c10c83ca46e0198e185c3a1856bdec969', '61645029c4505ad7fee2df4b70460e66e04b79ed', 289),
 ('WS main', 'finite-deletion-geometry-followup/sources/WS.md', 'sources/WS.md', '0fbd8b4b89148c296f70a4780185a1bfe14edff27be1926a6e76e501030b7939', 'fe3991afd1fad7ddba8c4eff7e912d1d83a79382', 210),
 ('WS complete review', 'finite-deletion-geometry-followup/sources/WS-review.md', 'sources/WS-review.md', '9f716f2aa443b06befd520da0cdf11da5aa355d69c7453b791b64223445186e8', '5d5f26b4888198b33ea606084bac9029806ce942', 104),
 ('CM published main', 'posterior-hessian-continuation/sources/CM/complete-moving-posterior-budget.md', 'sources/CM.md', 'def24e4e960b812d3c81a0d3657f953fba7c2cd5680dacdaceb4aba01757f34d', '5feb6c6401b3125112a34fa39cbd1d166cb79919', 320),
 ('CM published complete review', 'posterior-hessian-continuation/sources/CM/review-complete-moving-posterior-budget.md', 'sources/CM-review.md', 'b1d156f2bc14c148aff1f35f437bf506e3c2ee4b78dcb9956f3b2ccf34714cbf', '83ab26b446851798ffd7f0bca11cfdd90ab505bc', 307),
]
sources = []
for label, src, dst, sha, blob, lf in rows:
    data = (BASE/src).read_bytes()
    rec = ident(data)
    assert rec['sha256'] == sha and rec['git_blob'] == blob and rec['LF'] == lf and rec['CR'] == 0
    put(dst, data)
    sources.append({'label': label, 'source_path': str(BASE/src), 'copy_path': dst, **rec,
                    'reading': 'fresh complete semantic reading before candidate freeze; no new ancestor review vote',
                    'read_LF_inclusive': [[1, lf]]})

binding_rows = [
 ('own102-posterior-intake/sources/PAT/raw/posterior-appell-transfer-and-all-strength-tensors.md', 'bindings/PAT-raw-main.md'),
 ('own102-posterior-intake/sources/PAT/raw/review-posterior-appell-transfer-and-all-strength-tensors.md', 'bindings/PAT-raw-review.md'),
 ('own102-posterior-intake/sources/PAT/frozen-manuscripts.json', 'bindings/PAT-frozen-manuscripts.json'),
 ('own102-posterior-intake/identity-and-binding.json', 'bindings/PAT-intake-identity-and-binding.json'),
 ('raw-even-source-hessian-followup/freeze.json', 'bindings/RH-author-freeze.json'),
 ('raw-even-source-hessian-review/freeze.json', 'bindings/RH-review-freeze.json'),
 ('finite-deletion-geometry-followup/freeze.json', 'bindings/DG-author-freeze.json'),
]
bindings = []
for src, dst in binding_rows:
    data = (BASE/src).read_bytes()
    put(dst, data)
    bindings.append({'source_path': str(BASE/src), 'copy_path': dst, **ident(data),
                     'scope': 'complete byte identity; selected binding fields, not whole embedded metadata semantic reading'})

archive = json.loads((OUT/'bindings/PAT-frozen-manuscripts.json').read_text())
originals = {o['role']: o for o in archive['originals']}
for obj in originals.values():
    data = obj['content'].encode()
    actual = ident(data)
    assert actual['sha256'] == obj['sha256'] and actual['git_blob'] == obj['blob_sha']
    assert actual['bytes'] == obj['bytes'] and actual['LF'] == obj['LF']
maps = []
for canon, raw, role in [('sources/PAT.md','bindings/PAT-raw-main.md','author main'),
                          ('sources/PAT-review.md','bindings/PAT-raw-review.md','complete independent review')]:
    cb = (OUT/canon).read_bytes()
    rb = (OUT/raw).read_bytes()
    lines = cb.splitlines(keepends=True)
    assert b''.join(lines[:2]+lines[4:]) == rb == originals[role]['content'].encode()
    assert lines[2].startswith(b'Publication navigation: ') and lines[3] == b'\n'
    maps.append({'canonical': canon, 'raw': raw, 'removed_literal_LF': [3,4],
                 'insertion_utf8': b''.join(lines[2:4]).decode(), 'inverse_exact': True,
                 'forward_exact': rb.splitlines(keepends=True)[:2]+lines[2:4]+rb.splitlines(keepends=True)[2:] == lines})

rh_author = json.loads((OUT/'bindings/RH-author-freeze.json').read_text())
rh_review = json.loads((OUT/'bindings/RH-review-freeze.json').read_text())
dg = json.loads((OUT/'bindings/DG-author-freeze.json').read_text())
def bound_object(freeze, expected_sha):
    objects = freeze.get('objects', freeze.get('files', []))
    return any(o.get('sha256') == expected_sha for o in objects)
assert bound_object(rh_author, sources[0]['sha256'])
assert bound_object(rh_review, sources[1]['sha256'])
assert bound_object(dg, sources[4]['sha256']) and bound_object(dg, sources[5]['sha256'])

evidence = {
 'created_utc': datetime.now(timezone.utc).isoformat(),
 'unit': 'Ising 3.3.3', 'preparer': 'foundation_audit',
 'status': 'pre-freeze source preparation only; no candidate verdict',
 'sources': sources, 'bindings': bindings, 'PAT_canonical_raw_maps': maps,
 'PAT_four_embedded_original_identities_all_verified': True,
 'PAT_provenance': {'fixed_ref': '6fb14be0eb785d12b05c69701c805ce665f4586e',
   'true_tree': 'c5ca13a8d06047dcd28716319875cf1e57570513',
   'scope': 'retained own102 intake binding checked locally; no new remote acquisition'},
 'CM_provenance': {'fixed_ref': '0e618aac9bc9d9567b46f627d9ea60d309b55c55',
   'true_tree': 'aa5f80ca50960c35fcb5d202a3166be84cee7c9a',
   'scope': 'published path/ref/tree pins supplied by transport; local exact bytes independently verified; no new remote acquisition'},
 'fresh_complete_source_objects': 8, 'fresh_complete_source_LF': sum(r[-1] for r in rows),
 'duplicate_raw_body_LF_not_added': 547,
 'metadata_display_boundary': 'One combined display containing the large PAT archive was truncated. No complete archive-metadata semantic reading is claimed; all four embedded identities and exact canonical/raw maps are checked programmatically without executing received code.',
 'candidate_main_ledger_request_read': False,
 'only_allowed_candidate_directory_reads': [r[1] for r in rows if '/sources/CM/' in r[1]],
 'new_candidate_review_votes': 0, 'new_ancestor_review_votes': 0,
 'mathematical_program_runs': 0, 'received_helper_executions': 0,
 'remote_reads': 0, 'remote_mutations': 0, 'old_object_modifications': 0,
}
put('identity-and-reading-evidence.json', (json.dumps(evidence, ensure_ascii=False, indent=2)+'\n').encode())
objects = []
for path in sorted(OUT.rglob('*')):
    if path.is_file() and path.name != 'freeze.json':
        objects.append({'path': str(path.relative_to(OUT)), **ident(path.read_bytes())})
freeze = {'unit': 'Ising 3.3.3', 'label': 'Posterior Hessian pre-freeze nonauthor source preparation',
          'preparer': 'foundation_audit', 'created_utc': datetime.now(timezone.utc).isoformat(),
          'candidate_proof_not_read': True, 'candidate_verdict': None,
          'new_candidate_review_votes': 0, 'new_ancestor_review_votes': 0,
          'mathematical_program_runs': 0, 'fresh_complete_source_LF': 1929,
          'bound_object_count': len(objects), 'total_files_including_freeze': len(objects)+1,
          'objects': objects}
put('freeze.json', (json.dumps(freeze, ensure_ascii=False, indent=2)+'\n').encode())
print(json.dumps({'main': ident((OUT/'source-preparation.md').read_bytes()),
                  'freeze': ident((OUT/'freeze.json').read_bytes()),
                  'bound_objects': len(objects), 'total_files': len(objects)+1}, indent=2))
