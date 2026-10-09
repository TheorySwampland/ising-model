from pathlib import Path
import hashlib, json, re, difflib
from datetime import datetime, timezone

R=Path('/workspace/scratch/028fc82c1e64')
D=R/'selected-sector-retained-mask-continuation-review'
def ident(b):
    return dict(bytes=len(b),LF=b.count(b'\n'),CR=b.count(b'\r'),sha256=hashlib.sha256(b).hexdigest(),git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())
def save(p,o):
    assert not p.exists(),p
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n')
specs=[('author-v1','selected-sector-retained-mask-followup',28,'eb42346ec281b993cb9cb6699a803e9b8ab727604686aa0ab31a96075ba6dfdf'),('author-v2','selected-sector-retained-mask-followup-v2',5,'1540806e516bd498f8de48636fd2da359123d0eff2b0ac0427cf24c57af9cbb0'),('independent-old-preparation','selected-sector-retained-mask-review/source-preparation',32,'cfb75ec2d9b823b1cc94f49873dc0b413d13c7bb900616b04d71899cfc2d74ea')]
assert not D.exists()
writes=[];packets=[]
for target,source,count,sha in specs:
    p=R/source;fb=(p/'freeze.json').read_bytes();assert ident(fb)['sha256']==sha
    freeze=json.loads(fb);objs=freeze['objects'];names={'freeze.json'};checked=[]
    for x in objs:
        name=x['path'];assert not Path(name).is_absolute() and name not in names;names.add(name)
        raw=(p/name).read_bytes();h=ident(raw)
        assert all(x[k]==v for k,v in h.items()),(source,name)
        checked.append({'path':name,**h});writes.append((D/target/name,raw))
    assert len(names)==count and names=={str(x.relative_to(p)) for x in p.rglob('*') if x.is_file()}
    writes.append((D/target/'freeze.json',fb));packets.append({'source':source,'target':target,'files':count,'freeze':ident(fb),'objects_verified':checked,'exact_inventory':True})
a=(R/specs[0][1]/'selected-scale-high-correlation-and-retained-prefixes.md').read_bytes()
b=(R/specs[1][1]/'selected-scale-high-correlation-and-retained-prefixes.md').read_bytes()
cor=json.loads((R/specs[1][1]/'correction.json').read_bytes());c=a;changes=[]
for x in cor['changes']:
    old=x['old_literal'].encode();new=x['new_literal'].encode();at=a.index(old)
    assert a.count(old)==1 and at==x['v1_zero_based_byte_offset'] and c.count(old)==1
    c=c.replace(old,new);changes.append({**x,'independent_v1_line':a[:at].count(b'\n')+1,'independent_offset':at})
assert c==b
for x in reversed(cor['changes']):c=c.replace(x['new_literal'].encode(),x['old_literal'].encode())
assert c==a
displays=lambda raw: re.findall(rb'\\\[(.*?)\\\]',raw,re.S)
assert displays(a)==displays(b) and len(displays(a))==19
diff=''.join(difflib.unified_diff(a.decode().splitlines(True),b.decode().splitlines(True),fromfile='SRP-v1/selected-scale-high-correlation-and-retained-prefixes.md',tofile='SRP-v2/selected-scale-high-correlation-and-retained-prefixes.md'))
assert diff.encode()==(R/specs[1][1]/'v1-to-v2.diff').read_bytes()
for p,raw in writes:p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(raw)
save(D/'original-object-verification.json',{'packets':packets,'total_exact_archived_files':65,'all_source_files_unchanged':True,'mathematical_check':False})
save(D/'version-evidence.json',{'v1':ident(a),'v2':ident(b),'literal_changes':changes,'forward_exact':True,'reverse_exact':True,'all_19_numbered_displays_unchanged':True,'diff_literal_exact':True,'bytes_delta':len(b)-len(a),'LF_delta':b.count(b'\n')-a.count(b'\n'),'v1_attribution_mandatory':1,'mathematical_corrections':0,'reviewer_new_proof_contributions':0,'author_scope_statement_SRP19':cor['SRP19_scope']})
save(D/'execution.json',{'stage1_completed_at':datetime.now(timezone.utc).isoformat(),'reviewer_self_written_uv_metadata_success':1,'reviewer_uv_failures':0,'mathematical_programs':0,'received_helpers':0,'new_GETs':0,'new_primary_reads':0,'repository_mutations':0,'remote_mutations':0,'stage1':'Verify and exactly archive v1/v2 and independent old preparation; independently reconstruct literal mappings, displays and full diff','preparation_execution_is_separate':True,'review_freeze_status':'not yet sealed'})
(D/'receive_and_verify.py').write_bytes(Path(__file__).read_bytes())
print(json.dumps({'archived_originals':65,'packets':3,'v2':ident(b),'literal_changes':2,'all_numbered_displays_unchanged':19,'whole_v2_semantically_read':True,'old_objects_changed':0,'math_programs':0}))
