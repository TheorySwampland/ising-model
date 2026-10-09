from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
ROOT=Path('/workspace/scratch/028fc82c1e64')
DEST=ROOT/'near-complete-even-review/source-preparation'
def ident(b):
    return {'bytes':len(b),'LF':b.count(b'\n'),'CR':b.count(b'\r'),
      'sha256':hashlib.sha256(b).hexdigest(),
      'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}
def writej(p,o):p.write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n')
def load(path):return json.loads((ROOT/path).read_text())
binding_defs={
 'AE-author':('all-strength-even-followup/freeze.json','36c05a2ab0a3fa3b2f12f6e198460c3b0380e094e707735e1bbc1e2cbc3320d5'),
 'AE-review':('all-strength-even-continuation-review/freeze.json',None),
 'NC-author':('near-complete-hessian-followup/freeze.json','8009e786feef8e070237d6f61bbb27b45642545171b72dcf8a3f97f8d1595d0b'),
 'NC-review':('near-complete-hessian-continuation-review/freeze.json','3ce367f1c975cf89715624f3e83266777e3d4f92fb0ad2334a648d1addeec737')}
(DEST/'sources').mkdir(exist_ok=True)
(DEST/'bindings').mkdir(exist_ok=True)
bindings={}
for label,(path,sha) in binding_defs.items():
    b=(ROOT/path).read_bytes()
    if sha:assert ident(b)['sha256']==sha
    bindings[label]=json.loads(b)
    (DEST/'bindings'/(label+'-freeze.json')).write_bytes(b)
defs=[
 ('UT','all-strength-even-followup/sources/UT.md','AE-author','sources/UT.md',296,'fresh_full',[]),
 ('UT-review','all-strength-even-followup/sources/UT-review.md','AE-author','sources/UT-review.md',356,'fresh_full',[]),
 ('NC-review','near-complete-hessian-continuation-review/review-near-complete-windows-and-centered-hessian.md','NC-review','review-near-complete-windows-and-centered-hessian.md',127,'fresh_full',[]),
 ('AE','all-strength-even-followup/all-strength-even-quadratic-prediction.md','AE-author','all-strength-even-quadratic-prediction.md',273,'retained_full',[[19,144]]),
 ('AE-review','all-strength-even-continuation-review/review-all-strength-even-quadratic-prediction.md','AE-review','review-all-strength-even-quadratic-prediction.md',112,'retained_full',[]),
 ('NC','near-complete-hessian-followup/near-complete-windows-and-centered-hessian.md','NC-author','near-complete-windows-and-centered-hessian.md',207,'retained_full',[[96,195]]),
 ('PAT','all-strength-even-followup/sources/PAT.md','AE-author','sources/PAT.md',262,'retained_full',[]),
 ('PAT-review','all-strength-even-followup/sources/PAT-review.md','AE-author','sources/PAT-review.md',289,'retained_full',[]),
 ('WS','all-strength-even-followup/sources/WS.md','AE-author','sources/WS.md',210,'retained_full',[]),
 ('WS-review','all-strength-even-followup/sources/WS-review.md','AE-author','sources/WS-review.md',104,'retained_full',[])]
rows=[]
for label,path,binding,key,lf,reading,ranges in defs:
    b=(ROOT/path).read_bytes();m=ident(b)
    row=next(x for x in bindings[binding]['objects'] if x['path']==key)
    assert all(m[k]==row[k] for k in m),(label,m,row)
    assert m['LF']==lf
    p=DEST/'sources'/(label+'.md');assert not p.exists();p.write_bytes(b)
    rows.append({'label':label,'path':'sources/'+label+'.md','copied_from':str(ROOT/path),**m,
      'binding':'bindings/'+binding+'-freeze.json','binding_object':key,
      'reading':reading,'fresh_selected_LF':ranges,
      'retained_scope_origin':None if reading=='fresh_full' else 'Immediately preceding complete NC review or its independent old-source preparation, at the identical bytes'})
assert sum(x['LF'] for x in rows)==2236
assert sum(x['LF'] for x in rows if x['reading']=='fresh_full')==779
assert sum(x['LF'] for x in rows if x['reading']=='retained_full')==1457
assert sum(j-i+1 for x in rows for i,j in x['fresh_selected_LF'])==226
primary=ROOT/'near-complete-hessian-review/source-preparation/primary-reading.json'
(DEST/'primary-reading-retained.json').write_bytes(primary.read_bytes())
writej(DEST/'source-identities-and-reading.json',{'unit':'Ising 3.3.3','preparer':'transport_review',
 'fresh_complete_LF':779,'retained_complete_LF':1457,'fresh_selected_within_retained_LF':226,
 'complete_source_corpus_distinct_LF':2236,'sources':rows,
 'primary_scope':'Retained prior DSS two-open finite-setup/Cor1.3/derivations reading; no fresh web retrieval',
 'candidate_files_read':0,'candidate_proof_contributions':0})
writej(DEST/'execution-and-roles.json',{'preparer':'transport_review','date_utc':'2026-10-09',
 'prior_authorship':['AH','RH','OQ','RG','BS coauthor'],'prior_review':['NC full nonauthor reviewer'],
 'preparation_new_review_votes':0,'new_ancestor_review_votes':0,
 'candidate_read':False,'candidate_request_or_seed_read':False,'candidate_proof_contributions':0,
 'received_helper_executions':0,'mathematical_program_runs':0,
 'own_metadata_script_successful_calls':1,'own_metadata_script_failed_calls':0,
 'new_remote_GETs':0,'remote_mutations':0,'old_packet_mutations':0,
 'roles_note':'The existing NC review is one prior event, not a new vote here; AH/RH/OQ are my author works and not independent inputs re-reviewed by me.'})
objects=[{'path':str(p.relative_to(DEST)),**ident(p.read_bytes())}
 for p in sorted(DEST.rglob('*')) if p.is_file() and p.name!='freeze.json']
writej(DEST/'freeze.json',{'unit':'Ising 3.3.3','status':'INDEPENDENT_OLD_SOURCE_PREPARATION_ONLY',
 'created_utc':datetime.now(timezone.utc).isoformat(),'preparer':'transport_review',
 'candidate_unread_at_freeze':True,'candidate_verdict':None,
 'fresh_complete_LF':779,'retained_complete_LF':1457,'fresh_selected_within_retained_LF':226,
 'new_review_votes':0,'new_ancestor_review_votes':0,'mathematical_program_runs':0,
 'bound_object_count':len(objects),'total_files_including_freeze':len(objects)+1,'objects':objects})
for name in ('source-preparation.md','freeze.json'):
    print(json.dumps({'path':str(DEST/name),**ident((DEST/name).read_bytes())}))
print(json.dumps({'files':len(objects)+1,'bound':len(objects)}))
