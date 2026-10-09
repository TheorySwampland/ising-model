import json,hashlib
from pathlib import Path
B=Path(__file__).resolve().parent;W=B.parents[1]
def ident(raw):return {'bytes':len(raw),'LF':raw.count(b'\n'),'CR':raw.count(b'\r'),'sha256':hashlib.sha256(raw).hexdigest(),'git_blob':hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()}
A=W/'general-mark-natural-kernel-followup';R=W/'general-mark-natural-kernel-continuation-review'
af=json.loads((A/'freeze.json').read_text());rf=json.loads((R/'freeze.json').read_text())
assert ident((A/'freeze.json').read_bytes())['sha256']=='9df6f8897f825966196ca61968af75460710d4c6530333cac7370af18ff5dc93'
assert ident((R/'freeze.json').read_bytes())['sha256']=='a96574ade2f1e6b3a2cfa2be951576450484ff341f84d9a9a20a2831e2ae2ec3'
index={x['path']:x for x in af['objects']};ri={x['path']:x for x in rf['objects']}
fresh={'NFK':[[60,100]],'FKM':[[91,159]],'NA':[[1,45]],'GN-review':[[1,63]]}
scope={'GW':[[1,125]],'GW-review':[[1,100]],'H':[[1,165]],'H-review':[[1,125],[288,307]]}
rows=[]
ledger=json.loads((A/'source-preparation/source-identities.json').read_text())
items=[(x['key'],A/'source-preparation'/x['copy'],index['source-preparation/'+x['copy']]) for x in ledger['sources']]
items += [('GN',A/'general-mark-overlap-and-gaussian-record-approximation.md',index['general-mark-overlap-and-gaussian-record-approximation.md']),('GN-review',R/'review-general-mark-overlap-and-gaussian-record-approximation.md',ri['review-general-mark-overlap-and-gaussian-record-approximation.md'])]
for key,p,pin in items:
    raw=p.read_bytes();z=ident(raw);assert all(z[k]==pin[k] for k in z)
    q=B/'sources'/f'{key}.md';q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes(raw)
    old=scope.get(key,[[1,z['LF']]])
    freshlines={i for a,b in fresh.get(key,[]) for i in range(a,b+1)}
    retained=sorted({i for a,b in old for i in range(a,b+1)}-freshlines)
    ranges=[]
    for i in retained:
        if ranges and i==ranges[-1][1]+1:ranges[-1][1]=i
        else:ranges.append([i,i])
    rows.append({'key':key,'original':str(p),'copy':str(q.relative_to(B)),**z,'fresh_reread':fresh.get(key,[]),'retained_read_ranges':ranges,'retained_provenance':'GN independent preparation/review evidence; own125 for SSW full; not inherited from author reading'})
binds=[('GN-author-freeze.json',A/'freeze.json'),('GN-review-freeze.json',R/'freeze.json'),('GN-review-evidence.json',R/'evidence.json'),('GN-independent-source-identities.json',W/'general-mark-natural-kernel-review/source-preparation/source-identities.json'),('GN-independent-preparation-freeze.json',W/'general-mark-natural-kernel-review/source-preparation/freeze.json')]
for name,p in binds:q=B/'bindings'/name;q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes(p.read_bytes())
fresh_count=sum(b-a+1 for r in rows for a,b in r['fresh_reread']);retained_count=sum(b-a+1 for r in rows for a,b in r['retained_read_ranges']);assert fresh_count==218
(B/'source-identities.json').write_text(json.dumps({'reader':'transport_review','candidate_seen':False,'new_proof_contribution':False,'fresh_reread_LF':fresh_count,'retained_disjoint_LF':retained_count,'sources':rows},ensure_ascii=False,indent=2)+'\n')
objects=[{'path':str(p.relative_to(B)),**ident(p.read_bytes())} for p in sorted(B.rglob('*')) if p.is_file() and p!=B/'freeze.json']
(B/'freeze.json').write_text(json.dumps({'kind':'independent old-source preparation before physical-spin candidate','candidate_seen':False,'new_review_votes':0,'math_programs':0,'received_helpers':0,'metadata_successes':1,'metadata_failures':0,'display_incidents':['rg routing output truncated; necessary selected old bodies subsequently fully displayed'],'bound_count':len(objects),'total_files':len(objects)+1,'objects':objects},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'main':ident((B/'source-preparation.md').read_bytes()),'freeze':ident((B/'freeze.json').read_bytes()),'files':len(objects)+1,'bound':len(objects),'fresh_reread':fresh_count,'retained':retained_count},indent=2))
