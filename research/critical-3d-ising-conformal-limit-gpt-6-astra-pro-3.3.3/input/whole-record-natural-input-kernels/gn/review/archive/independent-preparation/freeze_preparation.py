from pathlib import Path
import hashlib, json
B=Path('/workspace/scratch/028fc82c1e64')
P=B/'general-mark-natural-kernel-review/source-preparation'
(P/'sources').mkdir(parents=True,exist_ok=True)
(P/'bindings').mkdir(exist_ok=True)
def ident(p):
    b=p.read_bytes()
    return dict(bytes=len(b),LF=b.count(b'\n'),CR=b.count(b'\r'),sha256=hashlib.sha256(b).hexdigest(),git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())
def dump(name,obj):
    (P/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
# No imported or received scripts are executed.
NA='natural-prefix-approximation-followup'
NAR='natural-prefix-approximation-continuation-review'
FK='fixed-mark-natural-kernel-followup'
FKR='fixed-mark-natural-kernel-continuation-review'
rows=[
('NA',NA+'/local-natural-prefix-error-and-deficit-scale.md',NA+'/freeze.json','local-natural-prefix-error-and-deficit-scale.md',[[1,201]],[]),
('NA-review',NAR+'/review-local-natural-prefix-error-and-deficit-scale.md',NAR+'/freeze.json','review-local-natural-prefix-error-and-deficit-scale.md',[[1,107]],[]),
('FKM',FK+'/whole-record-natural-input-deficiency.md',FK+'/freeze.json','whole-record-natural-input-deficiency.md',[[1,171]],[]),
('FKM-review',FKR+'/review-whole-record-natural-input-deficiency.md',FKR+'/freeze.json','review-whole-record-natural-input-deficiency.md',[[1,75]],[]),
('NFK',FK+'/source-preparation/sources/NFK.md',FK+'/source-preparation/freeze.json','sources/NFK.md',[[1,246]],[]),
('NFK-review',FK+'/source-preparation/sources/NFK-review.md',FK+'/source-preparation/freeze.json','sources/NFK-review.md',[[1,108]],[]),
('MPK',FK+'/source-preparation/sources/MPK.md',FK+'/source-preparation/freeze.json','sources/MPK.md',[[1,154]],[]),
('MPK-review',FK+'/source-preparation/sources/MPK-review.md',FK+'/source-preparation/freeze.json','sources/MPK-review.md',[[1,146]],[]),
('PCC',FK+'/sources/PCC.md',FK+'/freeze.json','sources/PCC.md',[[1,118]],[[119,384]]),
('PCC-review',FK+'/sources/PCC-review.md',FK+'/freeze.json','sources/PCC-review.md',[[1,77]],[[78,137]]),
('SSW','own125-separated-source-intake/sources/main.md','own125-separated-source-intake/freeze.json','sources/main.md',[],[[1,293]]),
('SSW-review','own125-separated-source-intake/sources/review.md','own125-separated-source-intake/freeze.json','sources/review.md',[],[[1,119]]),
('NFK-native',FKR+'/archive/independent-preparation/sources/NFK-author-frozen.md',FKR+'/archive/independent-preparation/freeze.json','sources/NFK-author-frozen.md',[],[])
]
sources=[]
binding_cache={}
for label,origin,freeze,member,fresh,retained in rows:
    src=B/origin
    d=ident(src)
    fpath=B/freeze
    f=json.loads(fpath.read_text())
    bound=next(x for x in f['objects'] if x['path']==member)
    for k in ['bytes','LF','sha256']:
        assert d[k]==bound[k],(label,k)
    expected=bound.get('git_blob',bound.get('blob_sha'))
    if expected:
        assert d['git_blob']==expected,label
    dest=P/'sources'/(label+'.md')
    assert not dest.exists()
    dest.write_bytes(src.read_bytes())
    assert dest.read_bytes()==src.read_bytes()
    if freeze not in binding_cache:
        name='freeze-'+str(len(binding_cache)+1)+'.json'
        (P/'bindings'/name).write_bytes(fpath.read_bytes())
        binding_cache[freeze]={'copy':'bindings/'+name,'original':str(fpath),**ident(fpath)}
    sources.append({'label':label,'original':str(src),'copy':str(dest.relative_to(P)),**d,'bound_by':binding_cache[freeze]['copy'],'bound_member':member,'fresh_displayed':fresh,'retained_disjoint':retained,'extra_read_vote':0})
# Confirm the retained PCC copies are the exact bodies previously read by this reader.
for label,old in [('PCC','sources/common-prefix-core-response-capture.md'),('PCC-review','sources/review-common-prefix-core-response-capture.md')]:
    assert (P/'sources'/(label+'.md')).read_bytes()==(B/'own110-core-response-intake'/old).read_bytes()
# NFK native mapping is identity-only, not another full reading.
canon=(P/'sources/NFK.md').read_bytes()
raw=(P/'sources/NFK-native.md').read_bytes()
prefix=b''.join(canon.splitlines(keepends=True)[:4])
assert canon==prefix+raw
(P/'bindings/NFK-prefix.txt').write_bytes(prefix)
for src,name in [
(B/'own110-core-response-intake/freeze.json','own110-freeze.json'),
(B/'own110-core-response-intake/execution-and-reading.json','own110-reading.json'),
(B/ FK/'source-preparation/bindings/MPK-fixed-tree-projection.json','MPK-fixed-tree-projection.json'),
(B/ FK/'source-preparation/bindings/NFK-acquisition-identities.json','NFK-acquisition-identities.json')]:
    (P/'bindings'/name).write_bytes(src.read_bytes())
# Check the two old MPK fixed-tree projection identities, without claiming a new remote census.
projection=json.loads((P/'bindings/MPK-fixed-tree-projection.json').read_text())
for lab,leaf in zip(['MPK','MPK-review'],projection['leaves']):
    d=ident(P/'sources'/(lab+'.md'))
    assert leaf['sha']==d['git_blob'] and leaf['size']==d['bytes']
fresh=sum(b-a+1 for row in sources for a,b in row['fresh_displayed'])
retained=sum(b-a+1 for row in sources for a,b in row['retained_disjoint'])
assert fresh==1403 and retained==738
dump('source-identities.json',{'reader':'transport_review','sources':sources,'binding_freezes':list(binding_cache.values()),'fresh_displayed_LF':fresh,'fresh_full_LF':1208,'fresh_selected_overlap_prior_full_PCC_LF':195,'retained_disjoint_LF':retained,'NFK_native_alias_extra_read_LF':0,'NFK_mapping':{'canonical_equals_prefix_plus_native':True,'prefix':ident(P/'bindings/NFK-prefix.txt')},'new_remote_GETs':0})
dump('execution-and-roles.json',{'candidate_seen':False,'candidate_directory_opened':False,'new_proof_contribution':False,'new_review_votes':0,'math_programs':0,'received_helpers':0,'remote_GETs':0,'repo_mutations':0,'python':[{'command':'uv run --no-project python /workspace/scratch/028fc82c1e64/general-mark-natural-kernel-review/source-preparation/freeze_preparation.py','kind':'self-written source identity/copy/freeze metadata','status':'success if final freeze and stdout emitted'}],'reader_old_roles':['AR/GM/BI/MI/LM/HR author','CO and other prior reviewer roles; no new ancestor vote'],'not_inherited':'NFK/MPK source-thread root and named actor identities or other readers whole-source/primary reads'})
assert not (P/'freeze.json').exists()
objects=[{'path':str(p.relative_to(P)),**ident(p)} for p in sorted(P.rglob('*')) if p.is_file() and p.name!='freeze.json']
dump('freeze.json',{'kind':'independent-old-source-preparation-before-general-mark-candidate','unit':'Ising 3.3.3','reader':'transport_review','date':'2026-10-09','candidate_received':False,'new_review_votes':0,'bound_count':len(objects),'objects':objects})
print(json.dumps({'main':ident(P/'source-preparation.md'),'freeze':ident(P/'freeze.json'),'files':len(objects)+1,'bound':len(objects),'old_source_texts':len(sources),'fresh_displayed_LF':fresh,'retained_disjoint_LF':retained},indent=2))

