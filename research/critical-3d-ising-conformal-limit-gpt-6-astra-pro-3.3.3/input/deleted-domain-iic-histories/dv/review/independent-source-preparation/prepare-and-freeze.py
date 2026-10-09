from pathlib import Path
import hashlib,json,re,shutil

BASE=Path('/workspace/scratch/028fc82c1e64')
OUT=Path(__file__).resolve().parent
CACHE=BASE/'arbitrary-domain-current-finiteness-primary-read-cache'
def identity(p):
    b=p.read_bytes()
    return {'bytes':len(b),'LF':b.count(b'\n'),'CR':b.count(b'\r'),'sha256':hashlib.sha256(b).hexdigest(),'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}
def dump(p,v):
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')
def check(packet,expected):
    freeze=packet/'freeze.json'
    assert identity(freeze)['sha256']==expected
    data=json.loads(freeze.read_text())
    objects=data['objects']
    for entry in objects:
        got=identity(packet/entry['path'])
        for k in ['bytes','LF','CR','sha256','git_blob']:
            if k in entry: assert got[k]==entry[k],(packet,entry['path'],k)
    actual={str(p.relative_to(packet)) for p in packet.rglob('*') if p.is_file()}
    assert actual=={e['path'] for e in objects}|{'freeze.json'}
    return {'path':str(packet),'files_verified':len(actual),'bound':len(objects),'freeze_identity':identity(freeze),'unchanged':True}
assert not (OUT/'freeze.json').exists()
author=BASE/'infinite-deletion-current-followup'
review=BASE/'infinite-deletion-current-continuation-review'
checks=[check(author,'c18cf9a131b9352ae49819a3c9954e4f4273b2184e67f42248597205884ef220'),check(review,'c2f9c948881f93a6ba32ced2a5c4bd44c1ad76de50c4b2a630d3daad56fef5cf')]
bindings=[(author/'freeze.json','CK-author-freeze.json'),(review/'freeze.json','CK-review-freeze.json'),(review/'read-scope.json','prior-CK-review-read-scope.json'),(BASE/'random-infinite-deletion-review/source-preparation/primary-scope-and-hashes.json','retained-primary-scope-and-hashes.json')]
for src,name in bindings:
    dest=OUT/'bindings'/name;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(src,dest)
fresh={'FE':[[1,215]],'FE-review':[],'ID':[[1,145]],'ID-review':[],'AR':[[98,179]],'AR-review':[],'UC':[[1,90],[179,188]],'UC-review':[],'CK':[[1,125],[188,215]],'CK-review':[[1,65]]}
records=[]
for name,ranges in fresh.items():
    if name=='CK': src=author/'critical-current-kernels-and-iic-exterior-disintegration.md';bp='critical-current-kernels-and-iic-exterior-disintegration.md';binding='CK-author-freeze.json'
    elif name=='CK-review':src=review/'review-critical-current-kernels-and-iic-exterior-disintegration.md';bp=src.name;binding='CK-review-freeze.json'
    else:src=author/'source-preparation/sources'/f'{name}.md';bp=f'source-preparation/sources/{name}.md';binding='CK-author-freeze.json'
    old=json.loads((OUT/'bindings'/binding).read_text())
    entry=next(e for e in old['objects'] if e['path']==bp)
    ident=identity(src);assert ident['sha256']==entry['sha256']
    dest=OUT/'sources'/f'{name}.md';dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(src,dest)
    done={i for lo,hi in ranges for i in range(lo,hi+1)}
    remain=[]
    for i in range(1,ident['LF']+1):
        if i in done:continue
        if remain and remain[-1][1]==i-1:remain[-1][1]=i
        else:remain.append([i,i])
    records.append({'id':name,'path':str(dest.relative_to(OUT)),'origin':str(src),'identity':ident,'binding':'bindings/'+binding,'bound_path':bp,'fresh_ranges':ranges,'fresh_LF':len(done),'disjoint_retained_ranges':remain,'disjoint_retained_LF':ident['LF']-len(done),'fresh_remote_GET':False})
assert sum(x['identity']['LF'] for x in records)==1658
assert sum(x['fresh_LF'] for x in records)==760
dump(OUT/'source-identities.json',{'sources':records,'original_packets_verified':checks,'original_files_verified':sum(x['files_verified'] for x in checks),'identity_checks_are_mathematical_tests':False})
dump(OUT/'read-scope.json',{'stage':'old source preparation only; no candidate access','sources':[{'id':r['id'],'fresh_ranges':r['fresh_ranges'],'fresh_LF':r['fresh_LF'],'disjoint_retained_ranges':r['disjoint_retained_ranges'],'disjoint_retained_LF':r['disjoint_retained_LF']} for r in records],'fresh_complete_LF':215,'fresh_selected_LF':545,'disjoint_retained_LF':898,'complete_retained_or_fresh_total_LF':1658,'retained_basis':'prior complete independent CK/UC/AR reviews; not other agents reading','candidate_or_new_formula_opened':False,'new_proof_contribution':False,'new_ancestor_votes':0,'math_programs':0,'received_helpers':0,'metadata_invocations':1,'new_repository_remote_GETs':0})
ranges=[[0,24],[108,121],[147,152],[801,1025],[1045,1063],[1257,1359]]
lines={};receipts=[]
for p in sorted(CACHE.glob('*.json')):
    data=json.loads(p.read_text())
    for item in data.get('content',[]):
        if item.get('type')!='text':continue
        for line in item['text'].splitlines():
            match=re.match(r'^L(\d+)@P[^:]+:\s?(.*)$',line)
            if match:
                n=int(match.group(1)); text=match.group(2)
                if n in lines:assert lines[n]==text,(n,lines[n],text)
                lines[n]=text
    receipts.append({'basename':p.name,'bytes':identity(p)['bytes'],'sha256':identity(p)['sha256'],'kind':'actual rendered-tool JSON, not original PDF bytes'})
selected=[]
for lo,hi in ranges:
    for n in range(lo,hi+1):
        assert n in lines,('missing rendered line',n)
        selected.append(f'L{n}: {lines[n]}')
assert len(selected)==392
digest=hashlib.sha256(('\n'.join(selected)+'\n').encode()).hexdigest()
dump(OUT/'primary-scope-and-hashes.json',{'id':'ADS-v3','url':'https://arxiv.org/pdf/1311.1937v3','version':'v3 29 June 2014','fresh_ranges':ranges,'fresh_selected_renderer_lines':392,'fresh_selected_renderer_utf8_sha256':digest,'hash_definition':'UTF8 selected actual lines normalized to L<number>: <text>, LF joined with final LF; no external text copied into packet','retained_prior_ranges':[[25,24]],'retained_scope_note':'Use exact prior ranges in bindings/retained-primary-scope-and-hashes.json; disjoint retained ADS ranges listed below exclude 45 fresh-overlap lines. No FV use in this preparation.','disjoint_retained_ADS_ranges':[[48,107],[122,146],[153,157],[246,319],[363,465],[1872,1937]],'disjoint_retained_ADS_renderer_lines':333,'full_paper_read':False,'PDF_visual_inspection':False,'original_PDF_bytes_obtained':False,'original_PDF_sha256':None,'primary_calls':{'open':3,'batched_find':1},'receipt_hashes':receipts,'external_cache_excluded':str(CACHE),'external_fulltext_in_packet':False})
primary=json.loads((OUT/'primary-scope-and-hashes.json').read_text());primary.pop('retained_prior_ranges');dump(OUT/'primary-scope-and-hashes.json',primary)
entries=[{'path':str(p.relative_to(OUT)),**identity(p)} for p in sorted(OUT.rglob('*')) if p.is_file()]
dump(OUT/'freeze.json',{'unit':'Ising 3.3.3','stage':'independent old-source preparation; no successor candidate access or proof','objects':entries,'bound_count':len(entries),'total_files':len(entries)+1,'math_programs':0,'received_helpers':0,'metadata_invocations':1,'external_primary_fulltext_excluded':True})
print(json.dumps({'status':'FROZEN','files':len(entries)+1,'bound':len(entries),'main':identity(OUT/'source-preparation.md'),'freeze':identity(OUT/'freeze.json'),'source_total_LF':1658,'fresh_LF':760,'retained_LF':898,'primary_fresh_lines':392,'primary_retained_disjoint_lines':333,'original_files_verified':58,'math_programs':0,'received_helpers':0,'metadata_invocations':1},indent=2))
