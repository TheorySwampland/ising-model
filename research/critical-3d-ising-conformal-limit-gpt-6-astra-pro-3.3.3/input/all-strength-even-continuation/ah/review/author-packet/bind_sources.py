"""Metadata-only source acquisition, copying and bounded reading ledger for AH."""
from pathlib import Path
import hashlib,json
BASE=Path('/workspace/scratch/028fc82c1e64');OUT=BASE/'posterior-hessian-continuation'
def ident(b):
    return dict(bytes=len(b),LF=b.count(b'\n'),CR=b.count(b'\r'),
        sha256=hashlib.sha256(b).hexdigest(),
        git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())
def save(rel,b):
    p=OUT/rel;p.parent.mkdir(parents=True,exist_ok=True)
    if p.exists():assert p.read_bytes()==b
    else:p.write_bytes(b)
    return dict(path=str(rel),**ident(b))
sp=BASE/'dp-plane-cas-parent-1.json';snap=json.loads(sp.read_text())
assert snap['head']=='0e618aac9bc9d9567b46f627d9ea60d309b55c55'
assert snap['tree']['sha']==snap['commit']['tree']['sha']=='aa5f80ca50960c35fcb5d202a3166be84cee7c9a'
assert not snap['tree']['truncated']
leaves={x['path']:x for x in snap['tree']['tree'] if x['type']=='blob'}
src=[]
for row in json.loads((OUT/'cm-acquisition.json').read_text()):
    b=row['content'].encode();got=ident(b);leaf=leaves[row['repository_path']]
    assert row['ref']==snap['head'] and row['encoding']=='utf-8'
    assert got['git_blob']==row['sha']==leaf['sha'] and got['bytes']==leaf['size']
    item=save(Path('sources/CM')/Path(row['repository_path']).name,b)
    item.update(repository_path=row['repository_path'],fixed_ref=row['ref'],
        reading='Fresh full main/review/report.',ranges=[[1,got['LF']]],
        mathematical_use='Current frontier and source deduplication; no CM cutoff premise for AH.')
    src.append(item)
context=[
 ('own102-posterior-intake','sources/PAT/posterior-appell-transfer-and-all-strength-tensors.md','PAT.md',
  'Retained complete 262 LF from immediately preceding frozen own102 intake.',
  'PAT5 compact-strength actual tensor budget; PAT7 context only.'),
 ('own102-posterior-intake','sources/PAT/review-posterior-appell-transfer-and-all-strength-tensors.md','PAT-review.md',
  'Retained complete 289 LF from immediately preceding frozen own102 intake.',
  'Existing complete nonauthor review; no new ancestor vote.'),
 ('raw-even-source-hessian-followup','raw-even-posterior-and-source-hessian.md','RH.md',
  'Previous author; fully reread 232 LF in immediately preceding own102 intake.',
  'RH6 arbitrary-field scope, filtering, positivity and RH17-21 source-slot/tail/centering.'),
 ('raw-even-source-hessian-followup','sources/PFT.md','PFT.md',
  'Retained earlier complete 288 LF; recent own102 selected 1-80 and 258-288, not new full reading.',
  'PFT3-4 strong tensor completion; 26 partition bound.'),
 ('raw-even-source-hessian-followup','sources/PFT-review.md','PFT-review.md',
  'Retained complete reading in RH author task; no fresh complete reading in AH task.',
  'Existing review of PFT; no new ancestor vote.'),
 ('raw-even-source-hessian-followup','sources/GLM.md','GLM.md',
  'Fresh selected LF1-108; old complete reading not recounted.',
  'Old invariant-diffusion Poincare/twice-used-evenness mechanism; source attribution.'),
 ('raw-even-source-hessian-followup','sources/LG.md','LG.md',
  'Fresh selected LF72-108; old complete reading not recounted.',
  'Older one-site innovation drift; attribution only.'),
 ('raw-even-source-hessian-followup','sources/WS.md','WS.md',
  'Fresh selected LF1-145 after root supplied source locator; previously complete in BS/RH.',
  'WS4-5 all-real convolution and original V normalization.')
]
for parent,rel,fn,scope,use in context:
    p=BASE/parent/rel;b=p.read_bytes();got=ident(b)
    fdpath=BASE/parent/'freeze.json';fd=json.loads(fdpath.read_text())
    rows=[x for x in fd['objects'] if x['path']==rel];assert len(rows)==1
    for k in got:assert rows[0][k]==got[k]
    item=save(Path('sources')/fn,b)
    item.update(original_local_path=str(p),bound_by=str(fdpath),
        original_freeze_identity=ident(fdpath.read_bytes()),reading=scope,mathematical_use=use)
    # Rebind any actual latest-tree path with this exact blob, if present.
    candidates=[r['path'] for r in snap['tree']['tree'] if r['type']=='blob' and r['sha']==got['git_blob']]
    item['latest_snapshot_exact_blob_paths']=candidates
    src.append(item)
ledger=dict(unit='Ising 3.3.3',version='AH-v1',
    author='transport_review',
    root_contribution='Research question and source/range checks. Candidate diffusion and variance-tail formulas were sent only after independent derivation. WS source locator is not a new proof step.',
    fixed_frontier_ref=snap['head'],true_tree=snap['tree']['sha'],untruncated=True,
    provided_snapshot=str(sp),provided_snapshot_identity=ident(sp.read_bytes()),
    source_objects=src,
    fresh_CM_full_LF=sum(x['LF'] for x in src if x['path'].startswith('sources/CM/')),
    new_mathematical_program_runs=0,new_ancestor_review_votes=0,
    source_scope_boundaries=[
      'No fresh complete review of UT/DO/SHF/HC or all primary papers.',
      'DSS is adopted through exact prior RH/PF/GLM scope; no derivative of its inequality is assumed.',
      'CM batch report independent assembly review is not fetched or used; its complete mathematical review is fully read.',
      'No pending UG manuscript or formula is used.',
      'Local broad keyword search and selected fixed-tree filenames are bounded deduplication, not a repository-wide priority claim.',
      'P34/own101 and own102 completed intake freezes remain unchanged.'
    ],
    search_events=[
      'Fresh true-tree path locator for peer335 batch27: successful metadata read.',
      'Bounded local phrase search for innovation/semigroup/Poincare: successful; irrelevant broad regex hits are not full semantic reading.',
      'Fresh true-tree filename selection for posterior/innovation/Hessian ancestors: successful metadata read.',
      'Selected local PF/GLM/LG and old innovation-gap keyword search: successful.',
      'One WS keyword locator failed due unescaped curly brace; directly repaired by reading WS LF1-145; not a mathematical program.'
    ])
save(Path('sources-and-scope.json'),(json.dumps(ledger,ensure_ascii=False,indent=2)+'\n').encode())
print(json.dumps(dict(fresh_CM_full_LF=ledger['fresh_CM_full_LF'],sources=[{k:x[k] for k in ('path','bytes','LF','sha256','git_blob')} for x in src]),indent=2))

