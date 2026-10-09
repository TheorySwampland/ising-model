"""Self-authored old-source identity preparation only; never executes copied code."""
from pathlib import Path
import hashlib
import json

B=Path('/workspace/scratch/028fc82c1e64')
O=B/'signed-source-extension-review/source-preparation'
I=B/'own112-supported-window-intake'
assert not (O/'freeze.json').exists()

def identity(p,name):
    data=p.read_bytes()
    return dict(path=name,bytes=len(data),LF=data.count(b'\n'),CR=data.count(b'\r'),
                sha256=hashlib.sha256(data).hexdigest(),
                git_blob=hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest())

def copy(src,dest):
    target=O/dest
    target.parent.mkdir(parents=True,exist_ok=True)
    assert not target.exists(),target
    target.write_bytes(src.read_bytes())
    assert target.read_bytes()==src.read_bytes()
    return identity(target,dest)

def save(name,obj):
    target=O/name
    assert not target.exists()
    target.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')

assert identity(I/'freeze.json','')['sha256']=='8c098a193fd2267d3d6d57bc3b799fd66ee424262bbf85385978d7cee40856ae'
for row in json.loads((I/'freeze.json').read_text())['objects']:
    got=identity(I/row['path'],row['path'])
    assert all(got[k]==row[k] for k in ('bytes','LF','CR','sha256','git_blob'))
acq=json.loads((I/'acquisition-identities.json').read_text())['objects']
snapshot=json.loads((B/'space-root-moments-upload-parent.json').read_text())
assert snapshot['head']=='03cb5fa5c338000087be87598de93e48d2e1eb98'
assert snapshot['tree']['sha']=='c067ffa50e0be40de616cbb4850a408c672e2563'
for key in ('SWQ','SWQ-review'):
    row=next(r for r in acq if r['local']==f'sources/{key}.md')
    got=identity(I/row['local'],row['local'])
    assert all(got[k]==row[k] for k in ('bytes','LF','CR','sha256','git_blob'))
    leaf=next(e for e in snapshot['tree']['tree'] if e['path']==row['repo_path'])
    assert leaf['sha']==row['git_blob'] and leaf['size']==row['bytes']

paths={
    'SWQ':I/'sources/SWQ.md','SWQ-review':I/'sources/SWQ-review.md','SWQ-intake':I/'intake.md',
    'FUI':B/'full-target-linear-ui-followup/full-target-predictor-fourth-moment-budget.md',
    'FUI-review':B/'full-target-linear-ui-continuation-review/review-full-target-predictor-fourth-moment-budget.md',
    'NQ':B/'near-complete-quadratic-followup/supported-source-quadratics-in-near-complete-records.md',
    'NQ-review':B/'near-complete-even-continuation-review/review-supported-source-quadratics-in-near-complete-records.md',
    'AE':B/'full-target-linear-ui-review/source-preparation/sources/AE.md',
    'AE-review':B/'full-target-linear-ui-review/source-preparation/sources/AE-review.md'
}
fresh={'SWQ':[[1,327]],'SWQ-review':[[1,153]],'SWQ-intake':[[1,117]],
       'NQ':[[1,74],[100,155],[170,241]],'FUI':[[32,65],[75,155]],
       'NQ-review':[],'FUI-review':[],'AE':[],'AE-review':[]}
retained={'NQ':[[1,241]],'NQ-review':[[1,138]],'FUI':[[1,186]],
          'FUI-review':[[1,127]],'AE':[[1,273]],'AE-review':[[1,112]]}
def covered(ranges,total):
    return {i for lo,hi in ranges for i in range(lo,min(hi,total)+1)}
rows=[]; ff=fs=rr=0
for name,path in paths.items():
    info=copy(path,f'sources/{name}.md')
    freshlines=covered(fresh[name],info['LF'])
    old=covered(retained.get(name,[]),info['LF'])-freshlines
    full=len(freshlines)==info['LF']
    if full:ff+=len(freshlines)
    else:fs+=len(freshlines)
    rr+=len(old)
    rows.append(dict(name=name,source_path=str(path),**info,fresh_ranges=fresh[name],
                     fresh_scope='full' if full else 'selected' if freshlines else 'none',
                     fresh_LF=len(freshlines),retained_prior_ranges=retained.get(name,[]),
                     retained_disjoint_LF=len(old)))

for name in ('SWQ_author_draft.md','SWQ112_review.md'):
    copy(I/'originals'/name,'originals/'+name)
mapping=json.loads((I/'canonical-mapping.json').read_text())
for entry in mapping['canonical_maps']:
    canonical=(I/entry['canonical']).read_bytes().splitlines(keepends=True)
    assert b''.join(canonical[:2]+canonical[4:])==(I/entry['raw']).read_bytes()
    assert b''.join(canonical[2:4]).decode()==entry['deleted']

bindings={
    'SWQ-intake-freeze.json':I/'freeze.json',
    'SWQ-fixed-snapshot-bindings.json':I/'fixed-snapshot-bindings.json',
    'SWQ-canonical-mapping.json':I/'canonical-mapping.json',
    'SWQ-acquisition-identities.json':I/'acquisition-identities.json',
    'FUI-author-freeze.json':B/'full-target-linear-ui-followup/freeze.json',
    'FUI-review-freeze.json':B/'full-target-linear-ui-continuation-review/freeze.json',
    'NQ-author-freeze.json':B/'near-complete-quadratic-followup/freeze.json',
    'NQ-review-freeze.json':B/'near-complete-even-continuation-review/freeze.json'
}
for name,path in bindings.items():copy(path,'bindings/'+name)

save('source-identities-and-reading.json',{
    'sources':rows,'source_count':9,
    'totals':dict(fresh_full_LF=ff,fresh_selected_LF=fs,retained_disjoint_LF=rr,
                  distinct_covered_LF=ff+fs+rr),
    'canonical_raw':'Same SWQ mathematical content; two navigation lines removed and checked, no doubled LF count.',
    'candidate_access':False,'new_mathematical_review_votes':0,
    'new_primary_reading':False,'remote_GETs':0,
    'truncated_display':'One combined tool output truncated; full SWQ review and main270–327 reopened separately to complete coverage.'
})
save('execution-and-independence.json',{
    'status':'FROZEN_BEFORE_CANDIDATE_ACCESS',
    'new_review_votes':0,'new_ancestor_votes':0,
    'mathematical_programs':0,'received_helpers_executed':0,
    'metadata_successful_invocations':1,'metadata_failed_invocations':0,
    'command':'uv run --no-project python signed-source-extension-review/source-preparation/freeze-preparation-metadata.py',
    'candidate_or_proof_access':False,'candidate_proof_contribution':False,
    'roles':'Foundation AE/NQ author, NC coauthor, FUI reviewer, BW author; none is a new vote.',
    'author_contact':'Only existing source navigation; no candidate formulas or correction suggestions exchanged.',
    'old_objects_changed':False,'repository_or_remote_mutation':False
})
objects=[identity(p,str(p.relative_to(O))) for p in sorted(O.rglob('*')) if p.is_file()]
assert len(objects)==23,len(objects)
save('freeze.json',{
    'schema':'signed-source-extension-independent-preparation-v1',
    'unit':'Ising 3.3.3','preparer':'/root/foundation_audit',
    'status':'FROZEN_BEFORE_CANDIDATE_ACCESS','new_review_votes':0,
    'mathematical_programs':0,'received_helpers_executed':0,
    'bound_count':len(objects),'packet_count':len(objects)+1,
    'reading_totals':dict(fresh_full_LF=ff,fresh_selected_LF=fs,retained_disjoint_LF=rr),
    'objects':objects
})
print(json.dumps({'main':identity(O/'source-preparation.md','source-preparation.md'),
                  'freeze':identity(O/'freeze.json','freeze.json'),
                  'packet_count':len(objects)+1,'bound_count':len(objects),
                  'reading':dict(fresh_full=ff,fresh_selected=fs,retained_disjoint=rr)},indent=2))
