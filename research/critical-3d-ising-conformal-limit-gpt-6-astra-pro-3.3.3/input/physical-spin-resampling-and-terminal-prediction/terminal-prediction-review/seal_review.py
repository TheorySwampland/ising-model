from pathlib import Path
import hashlib, json

BASE = Path('/workspace/scratch/028fc82c1e64')
OUT = Path(__file__).resolve().parent
def ident(b):
    return {'bytes':len(b),'LF':b.count(b'\n'),'CR':b.count(b'\r'),
      'sha256':hashlib.sha256(b).hexdigest(),
      'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}
def check(b,row):
    got=ident(b)
    for k in got:
        if k in row: assert row[k]==got[k],(row.get('path'),k)
    return got
def write(rel,b):
    p=OUT/rel
    assert not p.exists(),p
    p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b)
def dump(rel,x):write(rel,(json.dumps(x,ensure_ascii=False,indent=2)+'\n').encode())
roots=[('author','native-prediction-frontier-followup','697a2886f9a282ae61a9bbe83ce004570cb05ac49d60b1fded0f0851f5a783c2'),
       ('independent-source-preparation','native-prediction-frontier-review/source-preparation','6c4a8ad0e68bf669ae445806aeca7971ae01f66387d5a7f11ba99884906f326c')]
preserved=[]
for target,relative,sha in roots:
    src=BASE/relative;f=(src/'freeze.json').read_bytes();assert ident(f)['sha256']==sha
    rows=json.loads(f)['objects']
    for r in rows:
        b=(src/r['path']).read_bytes();check(b,r);write(target+'/'+r['path'],b)
        preserved.append({'source':str(src/r['path']),'copy':target+'/'+r['path'],**ident(b)})
    write(target+'/freeze.json',f)
    preserved.append({'source':str(src/'freeze.json'),'copy':target+'/freeze.json',**ident(f)})
assert len(preserved)==55
assert (OUT/'author/source-supplement/sources/HP.md').read_bytes()==(OUT/'independent-source-preparation/sources/HP.md').read_bytes()
main=OUT/'author/terminal-full-pool-contact-and-prediction.md'
assert ident(main.read_bytes())['sha256']=='6bd74cfdea820388ae47e4822346a0d948c1b13e556978dd0e6e6955fa3ff23f'
dump('identity-check.json',{'verdict':'PASS','mandatory_corrections':0,'outstanding':0,
 'preserved_count':len(preserved),'preserved':preserved,
 'candidate':ident(main.read_bytes()),'helpers_executed':False})
dump('reading-and-proof-scope.json',{
 'status':'complete nonauthor NPF-v1 review; candidate accessed only after independent preparation freeze',
 'new_review_votes':1,'new_ancestor_votes':0,
 'candidate_read':'all 136 LF, NPF1-14, prose/limits; complete request and author/supplement prose',
 'old_sources_total_distinct_LF':1835,'preparation_fresh_LF':1409,'preparation_retained_LF':426,
 'formal_source_redisplay_overlap_only':[
   {'source':'SP','ranges':[[1,160]],'LF':160},
   {'source':'CD-review','ranges':[[1,87]],'LF':87},
   {'source':'LH-review-v2','ranges':[[1,83]],'LF':83}],
 'full_sources':'Nine exact bodies and fresh/retained ranges are in independent-source-preparation/identities-and-reading.json',
 'source_caveat':'No fresh primary or separate full HP review; P21 complete review audits its inherited HP contract. No later SRP or proper-Q-tail theorem added.',
 'requests':[
  {'id':1,'result':'PASS','reason':'Original SP ordinary pair/current law, marks and full E preserved.'},
  {'id':2,'result':'PASS','reason':'Exact distinct queried-edge coverage and all zero/repeated cases.'},
  {'id':3,'result':'PASS','reason':'SP9 yields exact padded coverage; p and ell factors correct.'},
  {'id':4,'result':'PASS','reason':'HP upper bound, isolated terms and boundary association; no nonlinear thinning assumed.'},
  {'id':5,'result':'PASS','reason':'Original pi cancels G_G only in r term; cemetery and diagonal correct.'},
  {'id':6,'result':'PASS','reason':'Full-record density domination before target integration; no Q beyond T.'},
  {'id':7,'result':'PASS','reason':'LH projected cap and binary-only TV, actual positive mass denominator.'},
  {'id':8,'result':'PASS','reason':'Inherited fixed-source localization, full source before scale, no new family.'},
  {'id':9,'result':'PASS','reason':'All historical versions and direct-corollary attribution retained.'},
  {'id':10,'result':'PASS','reason':'Fresh terminal field/test remains distinct from selected-spin/native payment.'}],
 'roles':{'reviewer':'foundation_audit','new_author':'new_unit_intake',
          'reviewer_ancestor_roles':['SNC author','SRP author','earlier SFN/current/history roles'],
          'new_proof_or_repair_contribution':0}})
for row in preserved:check(Path(row['source']).read_bytes(),row)
dump('execution.json',{'self_written_uv_metadata_success':1,'self_written_uv_metadata_failure':0,
 'mathematical_programs':0,'received_helper_execution':0,'new_GET':0,'new_primary':0,
 'read_failures':0,'display_truncations':0,'old_objects_unchanged':55,
 'repository_or_remote_write':0,
 'separate_intake_activity':'Eleven later proper-Q source GETs occurred before formal candidate access; only publication headers seen. Not used as NPF premises or review evidence.',
 'preparation_execution':'One successful self-written uv metadata operation, separately frozen; no math/helper/GET.'})
rows=[{'path':str(p.relative_to(OUT)),**ident(p.read_bytes())} for p in sorted(OUT.rglob('*')) if p.is_file()]
dump('freeze.json',{'status':'PASS complete independent NPF-v1 review; 0 mandatory corrections/0 outstanding',
 'bound_count':len(rows),'objects':rows})
for row in rows:check((OUT/row['path']).read_bytes(),row)
print(json.dumps({'files':len(rows)+1,'bound':len(rows),
 'review':ident((OUT/'review-terminal-full-pool-contact-and-prediction.md').read_bytes()),
 'freeze':ident((OUT/'freeze.json').read_bytes())},indent=2))
