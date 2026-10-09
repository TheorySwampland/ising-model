from pathlib import Path
import hashlib, json

B = Path('/workspace/scratch/028fc82c1e64')
A = B/'iic-macroscopic-overlap-followup'
P = B/'iic-macroscopic-overlap-review/source-preparation'
O = B/'iic-macroscopic-overlap-continuation-review'

def ident(data):
    return dict(bytes=len(data), lf=data.count(b'\n'), cr=data.count(b'\r'),
                sha256=hashlib.sha256(data).hexdigest(),
                git_blob=hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest())

def put(path,data):
    path.parent.mkdir(parents=True,exist_ok=True)
    if path.exists():
        assert path.read_bytes()==data, f'existing different object: {path}'
    else:
        path.write_bytes(data)

def putjson(path,value):
    put(path,(json.dumps(value,ensure_ascii=False,indent=2)+'\n').encode())

def copy_frozen(src,dst,expected):
    fdata=(src/'freeze.json').read_bytes()
    assert ident(fdata)['sha256']==expected
    manifest=json.loads(fdata)
    rows=manifest['objects']
    declared={row['path'] for row in rows}|{'freeze.json'}
    actual={str(p.relative_to(src)) for p in src.rglob('*') if p.is_file()}
    assert actual==declared, (src, actual-declared, declared-actual)
    for row in rows:
        data=(src/row['path']).read_bytes()
        got=ident(data)
        for key,val in got.items():
            assert row[key]==val,(src,row['path'],key)
        put(dst/row['path'],data)
    put(dst/'freeze.json',fdata)
    return dict(source=str(src), count=len(actual), freeze_identity=ident(fdata))

assert not (O/'freeze.json').exists()
author=copy_frozen(A,O/'author-packet','f9532c05456fe9404b07c2f1ace0db860ead6fe5f7a8158c396a3dbe2e768e56')
prep=copy_frozen(P,O/'source-preparation','6859dadc492f7cd9182395e47579d80a6ee98adbca079a8e02eefde55d88c5e6')
assert author['count']==21 and prep['count']==15
oldscope=json.loads((P/'source-identities.json').read_bytes())
ledger=json.loads((A/'source-preparation/source-identities.json').read_bytes())
bykey={row['key']:row for row in ledger}
for row in oldscope:
    key=row['key']
    assert (P/row['copy']).read_bytes()==(A/'source-preparation'/bykey[key]['copy']).read_bytes()
scope=[]
for row in oldscope:
    scope.append(dict(key=row['key'], path='source-preparation/'+row['copy'],
                      fresh_ranges=[[1,row['lf']]], fresh_lf=row['lf'],
                      identity={k:row[k] for k in ['bytes','lf','cr','sha256','git_blob']}))
for key,lo,hi in [('GW',60,160),('GW-review',30,100)]:
    row=bykey[key]
    scope.append(dict(key=key,path='author-packet/source-preparation/'+row['copy'],
                      fresh_ranges=[[lo,hi]],fresh_lf=hi-lo+1,
                      identity={k:row[k] for k in ['bytes','lf','cr','sha256','git_blob']}))
assert sum(row['fresh_lf'] for row in scope)==1877
putjson(O/'review-evidence.json',{
    'verdict':'PASS','mandatory_corrections':0,'reviewer':'foundation_audit',
    'new_review_votes':1,'ancestor_review_votes':0,
    'author_packet':author,'independent_preparation':prep,
    'candidate_full_read_lf':187,'request_items':10,'all_LM1_to_LM17_and_prose_reconstructed':True,
    'source_reading':scope,'fresh_source_lf':1877,
    'H_not_freshly_read_and_not_premise':True,
    'candidate_access_after_independent_preparation':True,
    'prior_roles':['SC author','BI complete reviewer','MI complete reviewer','SCC prior reader, not author'],
    'candidate_proof_contributions_by_reviewer':0,
    'new_primary_requests':0,'mathematical_programs':0,'received_helpers_executed':0,
    'metadata_invocations':{'preparation':1,'final_review':1},
    'old_packages_repository_and_remote_unchanged':True,
    'scheduling_note':'Root resolved parallel source-preparation assignment: foundation alone receives this candidate for full review; NI preparation adds no LM vote.'
})
objects=[]
for path in sorted(O.rglob('*')):
    if path.is_file():
        objects.append(dict(path=str(path.relative_to(O)),**ident(path.read_bytes())))
putjson(O/'freeze.json',{
    'packet':'LM-v1 complete nonauthor review','reviewer':'foundation_audit',
    'date':'2026-10-09 UTC','verdict':'PASS','mandatory_corrections':0,
    'new_review_votes':1,'ancestor_review_votes':0,'bound_count':len(objects),'objects':objects
})
print(json.dumps({'files':len(objects)+1,'bound':len(objects),
    'main':ident((O/'review-gaussian-mixed-local-iic-meeting.md').read_bytes()),
    'freeze':ident((O/'freeze.json').read_bytes())},ensure_ascii=False,indent=2))
