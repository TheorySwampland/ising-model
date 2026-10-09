from pathlib import Path
import hashlib, json, shutil, sys

B=Path('/workspace/scratch/028fc82c1e64'); O=Path(__file__).resolve().parent
A=B/'iic-exterior-history-followup'; P=B/'iic-adaptive-component-review/source-preparation'
def ident(p):
    b=p.read_bytes()
    return {'bytes':len(b),'LF':b.count(b'\n'),'CR':b.count(b'\r'),'sha256':hashlib.sha256(b).hexdigest(),'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}
def save(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
def verify(root,expected):
    assert ident(root/'freeze.json')['sha256']==expected
    data=json.loads((root/'freeze.json').read_text()); es=data['objects']
    for e in es:
        got=ident(root/e['path'])
        for a,b in [('bytes','bytes'),('LF','LF'),('lf','LF'),('CR','CR'),('cr','CR'),('sha256','sha256'),('blob','git_blob'),('git_blob','git_blob')]:
            if a in e:assert got[b]==e[a],(root,e['path'],a)
    actual={str(p.relative_to(root)) for p in root.rglob('*') if p.is_file()}
    assert actual=={e['path'] for e in es}|{'freeze.json'}
    return {'origin':str(root),'files_verified':len(actual),'bound':len(es),'freeze':ident(root/'freeze.json'),'unchanged':True}
assert not (O/'freeze.json').exists()
checks=[verify(A,'c01bbce9e6e08cda3c3762b471703606e3bbc3d3737ea285355195b78072e11e'),verify(P,'d3c70ce33721b86314b20d284aacc34081e66916dd70d86cc83a6e9c17a20b39')]
matches=[]
for name in ['CK','CK-review','ID','ID-review','DV','DV-review']:
    aa=A/('source-preparation/sources' if name in ['CK','CK-review','ID','ID-review'] else 'sources')/(name+'.md')
    pp=P/'sources'/(name+'.md'); assert aa.read_bytes()==pp.read_bytes()
    matches.append({'id':name,'author_path':str(aa),'independent_preparation_path':str(pp),'identity':ident(aa),'same_bytes':True})
if sys.argv[1]=='prepare':
    for src,sub in [(A,'author-packet'),(P,'independent-source-preparation')]:
        for p in src.rglob('*'):
            if p.is_file():
                target=O/sub/p.relative_to(src);target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,target)
                assert target.read_bytes()==p.read_bytes()
    save(O/'identity-verification.json',{'old_packets':checks,'original_files_verified':45,'source_matches':matches,'mathematical_testing':False,'received_helper_executed':False})
    print(json.dumps({'phase':'PREPARED','original_files_verified':45,'source_matches':6,'main':ident(A/'actual-iic-interior-conditioning-and-component-histories.md'),'math_programs':0,'reviewer_metadata_invocations_so_far':1},indent=2))
elif sys.argv[1]=='freeze':
    for src,sub in [(A,'author-packet'),(P,'independent-source-preparation')]:
        for p in src.rglob('*'):
            if p.is_file():assert p.read_bytes()==(O/sub/p.relative_to(src)).read_bytes()
    for name in ['review-actual-iic-interior-conditioning-and-component-histories.md','analytic-evidence.md','read-scope.json','roles-and-execution.md','identity-verification.json']:assert (O/name).exists()
    es=[{'path':str(p.relative_to(O)),**ident(p)} for p in sorted(O.rglob('*')) if p.is_file()]
    save(O/'freeze.json',{'unit':'Ising 3.3.3','candidate':'EH-v1','reviewer':'/root/new_unit_intake','verdict':'PASS','mandatory_corrections':0,'new_EH_votes':1,'new_ancestor_votes':0,'objects':es,'bound_count':len(es),'total_files':len(es)+1,'math_programs':0,'received_helpers':0,'reviewer_selfwritten_uv_metadata_invocations':2,'metadata_successes':2,'metadata_failures':0,'shell_transport_disconnections':2})
    print(json.dumps({'phase':'FROZEN','files':len(es)+1,'bound':len(es),'review':ident(O/'review-actual-iic-interior-conditioning-and-component-histories.md'),'freeze':ident(O/'freeze.json'),'original_files_reverified':45,'source_matches':6,'math_programs':0,'received_helpers':0,'reviewer_metadata_invocations':2,'shell_transport_disconnections':2},indent=2))
else:raise ValueError('mode')
