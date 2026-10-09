from pathlib import Path
import hashlib, json
from datetime import datetime, timezone

ROOT=Path('/workspace/scratch/028fc82c1e64')
DEST=ROOT/'near-complete-hessian-review/source-preparation'

def identity(data):
    return {'bytes':len(data),'LF':data.count(b'\n'),'CR':data.count(b'\r'),
            'sha256':hashlib.sha256(data).hexdigest(),
            'git_blob':hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()}

def write_json(path,value):
    path.write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n')

def readj(relative):
    return json.loads((ROOT/relative).read_text())

ah_freeze=readj('posterior-hessian-continuation/freeze.json')
ahr_freeze=readj('posterior-hessian-continuation-review/freeze.json')
snapshot=readj('own106-107-posterior-intake/snapshot-binding.json')
oldrefs=readj('posterior-hessian-continuation/sources-and-scope.json')
ownbase='own106-107-posterior-intake/sources/work/'
defs=[
('IFP.md',ownbase+'innovation-flow-poincare-and-centered-source-variance.md',[[1,249]],'full'),
('IFP-review.md',ownbase+'review-innovation-flow-poincare-and-centered-source-variance.md',[[1,125]],'full'),
('WTC.md',ownbase+'source-tail-posterior-tensors-in-partial-windows.md',[[1,188]],'full'),
('WTC-review.md',ownbase+'review-source-tail-posterior-tensors-in-partial-windows.md',[[1,68]],'full'),
('AH.md','posterior-hessian-continuation/all-strength-raw-hessian-via-innovations.md',[[1,257]],'full'),
('AH-review.md','posterior-hessian-continuation-review/review-all-strength-raw-hessian-via-innovations.md',[[1,189]],'full'),
('PAT.md','posterior-hessian-continuation/sources/PAT.md',[[1,262]],'full'),
('PAT-review.md','posterior-hessian-continuation/sources/PAT-review.md',[[1,289]],'full'),
('RH.md','posterior-hessian-continuation/sources/RH.md',[[140,232]],'selected'),
('PFT.md','posterior-hessian-continuation/sources/PFT.md',[[1,138]],'selected'),
('GLM.md','posterior-hessian-continuation/sources/GLM.md',[[1,185]],'selected')]
(DEST/'sources').mkdir(exist_ok=True)
(DEST/'bindings').mkdir(exist_ok=True)
records=[]
for name,src,ranges,scope in defs:
    b=(ROOT/src).read_bytes(); meta=identity(b)
    if src.startswith(ownbase):
        row=next(x for x in snapshot['selected_leaves'] if x['path'].endswith('/'+Path(src).name))
        assert meta['git_blob']==row['sha'] and meta['bytes']==row['size']
        binding={'kind':'saved immutable selected tree leaf','ref':snapshot['head'],
                 'tree':snapshot['tree_sha'],'repository_path':row['path']}
    elif name=='AH-review.md':
        row=next(x for x in ahr_freeze['objects'] if x['path']=='review-all-strength-raw-hessian-via-innovations.md')
        assert all(meta[k]==row[k] for k in meta)
        binding={'kind':'existing independent review freeze','path':'posterior-hessian-continuation-review/freeze.json'}
    else:
        key=src.removeprefix('posterior-hessian-continuation/')
        row=next(x for x in ah_freeze['objects'] if x['path']==key)
        assert all(meta[k]==row[k] for k in meta)
        binding={'kind':'existing AH author freeze','path':'posterior-hessian-continuation/freeze.json'}
        if name not in ('AH.md',):
            old=next(x for x in oldrefs['source_objects'] if x['path']==key)
            for k in ('repository_path','fixed_ref'):
                if k in old: binding[k]=old[k]
    assert max(z[1] for z in ranges)<=meta['LF']
    if scope=='full': assert ranges==[[1,meta['LF']]]
    dest=DEST/'sources'/name
    assert not dest.exists()
    dest.write_bytes(b)
    records.append({'path':'sources/'+name,'original_local_path':str(ROOT/src),**meta,
                    'fresh_reading':scope,'fresh_ranges_LF':ranges,
                    'fresh_read_LF':sum(j-i+1 for i,j in ranges),'binding':binding})

binding_defs=[('own106-snapshot-binding.json','own106-107-posterior-intake/snapshot-binding.json'),
('AH-author-freeze.json','posterior-hessian-continuation/freeze.json'),
('AH-review-freeze.json','posterior-hessian-continuation-review/freeze.json'),
('AH-sources-and-scope.json','posterior-hessian-continuation/sources-and-scope.json')]
for name,src in binding_defs:
    (DEST/'bindings'/name).write_bytes((ROOT/src).read_bytes())

write_json(DEST/'source-identities.json',{'unit':'Ising 3.3.3','reviewer':'transport_review',
    'fresh_complete_source_LF':1627,'fresh_selected_source_LF':416,
    'fresh_distinct_local_mathematical_source_LF':2043,'sources':records,
    'candidate_read':False,'candidate_proof_contributions':0,'new_review_votes':0,
    'new_remote_repository_fetches':0,'canonical_original_inverse_mapping_repeated':False})
write_json(DEST/'primary-reading.json',{'source':'Ding–Song–Sun, A New Correlation Inequality for Ising Models with External Fields',
    'url':'https://arxiv.org/html/2107.09243v3','fresh_web_opens':2,
    'retrieval_refs':['turn87view0','turn88view0'],
    'semantic_read_ranges_renderer_LF':[[48,81],[263,286]],
    'scope':'Finite setup, Theorem 1.1, Corollary 1.3 and nearby remarks; both Corollary 1.3 derivations. Not the full induction, mixing application or appendix.',
    'source_full_text_archived':False,'received_helper_executions':0})
write_json(DEST/'execution-and-roles.json',{'date_utc':'2026-10-09','preparer':'transport_review',
    'candidate_authors':['root','foundation_audit'],
    'preparer_prior_roles':['AH author','RH author','RG author','BS coauthor'],
    'foundation_prior_roles':['AH independent reviewer','RH independent reviewer'],
    'candidate_proof_inputs_sent_by_preparer':0,'candidate_files_read_before_preparation_freeze':0,
    'new_mathematical_review_votes':0,'new_ancestor_review_votes':0,
    'mathematical_program_runs':0,'received_helper_executions':0,
    'own_metadata_script_successful_execution':1,
    'scope_note':'One initial aggregated display truncated IFP review; a later separate full read completed its scope. Metadata identity reads do not count as mathematical checks.',
    'ordering':'Old source reading and this freeze precede opening the new manuscript/request/ledger/author seed.'})
assert sum(x['fresh_read_LF'] for x in records)==2043
objects=[{'path':str(p.relative_to(DEST)),**identity(p.read_bytes())}
         for p in sorted(DEST.rglob('*')) if p.is_file() and p.name!='freeze.json']
write_json(DEST/'freeze.json',{'unit':'Ising 3.3.3','status':'INDEPENDENT_OLD_SOURCE_PREPARATION_ONLY',
    'created_utc':datetime.now(timezone.utc).isoformat(),'preparer':'transport_review',
    'candidate_unread_at_freeze':True,'candidate_verdict':None,
    'mathematical_program_runs':0,'new_review_votes':0,'new_ancestor_review_votes':0,
    'fresh_complete_source_LF':1627,'fresh_selected_source_LF':416,
    'bound_object_count':len(objects),'total_files_including_freeze':len(objects)+1,'objects':objects})
for name in ('source-preparation.md','freeze.json'):
    print(json.dumps({'path':str(DEST/name),**identity((DEST/name).read_bytes())}))
print(json.dumps({'files':len(objects)+1,'bound':len(objects),'fresh_local_LF':2043}))
