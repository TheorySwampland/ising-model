from pathlib import Path
import json, hashlib

ROOT=Path(__file__).resolve().parent
BASE=ROOT.parent
assert not (ROOT/'freeze.json').exists()
REF='bc175f5bff3d515466877fba44e8a886c1953bf3'
TREE='48bce3fcb3eada0b64919cea5801f3bddf3645aa'

def identity(p):
    b=p.read_bytes()
    return {'path':str(p.relative_to(ROOT)), 'bytes':len(b), 'LF':b.count(b'\n'), 'CR':b.count(b'\r'), 'sha256':hashlib.sha256(b).hexdigest(), 'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}

def write_new(p,b):
    p.parent.mkdir(parents=True,exist_ok=True)
    if p.exists(): assert p.read_bytes()==b,p
    else: p.write_bytes(b)

def jnew(name,obj):
    write_new(ROOT/name,(json.dumps(obj,ensure_ascii=False,indent=2)+'\n').encode())

aliases={'native-mean-bubble-bridge.md':'NB','review-native-mean-bubble-bridge.md':'NB-review','bubble-marginal-endpoint-gaussianity.md':'BME','review-bubble-marginal-endpoint.md':'BME-review','gaussian-heat-scale-bridge.md':'GHSC','review-gaussian-heat-scale-bridge.md':'GHSC-review'}
rows=[]
for p in sorted((ROOT/'acquisition').glob('*.json')):
    if p.stem in ('head-and-commit','peer331-work','peer332-work'): continue
    obj=json.loads(p.read_text())
    r=obj.get('response',obj)
    assert not r.get('isError'),p
    sc=r['structuredContent']
    raw=sc['content']
    assert raw.startswith('#'),p
    url=obj.get('url',sc.get('url'))
    assert 'ref='+REF in url,(p,url)
    name=aliases.get(p.stem,p.stem)
    dst=ROOT/'sources'/(name+'.md')
    write_new(dst,raw.encode())
    row=identity(dst)|{'id':name,'remote_fixed_ref':REF,'commit_tree':TREE,'url':url,'acquisition':str(p.relative_to(ROOT)),'identity_depth':'exact fixed-ref contents response body; UTF-8 Git blob recomputed'}
    rows.append(row)

# Compare every used peer body with the independently acquired fixed-ref directory leaf.
listing={}
for name in ('peer331-work','peer332-work'):
    r=json.loads((ROOT/'acquisition'/(name+'.json')).read_text())
    arr=json.loads(r['structuredContent']['content'])
    for x in arr: listing[x['path']]=x['sha']
for row in rows:
    path=row['url'].split('/contents/',1)[1].split('?',1)[0]
    if path in listing:
        assert row['git_blob']==listing[path],row['id']
        row['directory_blob_verified']=True

# The local canonical GHSC main was read completely; bind its bytes to this actual fixed GET.
ghlocal=BASE/'ising-model/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/gaussian-heat-scale-bridge.md'
assert ghlocal.read_bytes()==(ROOT/'sources/GHSC.md').read_bytes()

prep=BASE/'iic-scale-meeting-review/source-preparation'
pf=json.loads((prep/'freeze.json').read_text())
pm={x['path']:x for x in pf['objects']}
for name in ('LM','LM-review'):
    orig=prep/'sources'/(name+'.md')
    dst=ROOT/'sources'/(name+'.md')
    write_new(dst,orig.read_bytes())
    z=identity(dst)
    assert z['sha256']==pm['sources/'+name+'.md']['sha256']
    rows.append(z|{'id':name,'source_path':str(orig),'source_freeze_path':str(prep/'freeze.json'),'source_freeze_sha256':hashlib.sha256((prep/'freeze.json').read_bytes()).hexdigest(),'identity_depth':'exact prior independently frozen source bytes; original author/reviewer bindings preserved'})
for n in ('freeze.json','source-freeze-bindings.json'):
    write_new(ROOT/'bindings'/('LM-preparation-'+n),(prep/n).read_bytes())

hc=json.loads((ROOT/'acquisition/head-and-commit.json').read_text())
head=json.loads(hc['head_response']['structuredContent']['content'])
commit=json.loads(hc['commit_response']['structuredContent']['content'])
assert head['object']['sha']==REF and commit['sha']==REF and commit['tree']['sha']==TREE
assert len(rows)==21
jnew('source-identities.json',{'fixed_ref':REF,'true_commit_tree':TREE,'sources':rows,'source_count':len(rows),'new_review_votes':0,'external_primary_fulltext_copied':0})

scope=[]
for row in rows:
    name=row['id']; n=row['LF']
    if name=='CM': fresh=[[1,85]]; retained=[]; unread=[[86,n]]; mode='selected'
    elif name=='CM-review': fresh=[[1,42],[161,171],[204,212]]; retained=[]; unread=[[43,160],[172,203]]; mode='selected'
    elif name=='LM': fresh=[[1,165]]; retained=[[166,n]]; unread=[]; mode='fresh selected plus exact retained complete'
    elif name=='LM-review': fresh=[]; retained=[[1,n]]; unread=[]; mode='exact retained complete'
    else: fresh=[[1,n]]; retained=[]; unread=[]; mode='fresh full'
    scope.append({'id':name,'path':row['path'],'total_LF':n,'mode':mode,'fresh_ranges_inclusive':fresh,'retained_disjoint_ranges_inclusive':retained,'unread_ranges_inclusive':unread,'fresh_LF':sum(b-a+1 for a,b in fresh),'retained_disjoint_LF':sum(b-a+1 for a,b in retained),'unread_LF':sum(b-a+1 for a,b in unread)})
jnew('read-scope.json',{'sources':scope,'totals':{'fresh_LF':sum(x['fresh_LF'] for x in scope),'retained_disjoint_LF':sum(x['retained_disjoint_LF'] for x in scope),'unread_copied_LF':sum(x['unread_LF'] for x in scope)},'navigation_only':['Fixed main ref and actual commit object; no fresh batch124 proof read.','Fixed peer331 and peer332 work directory metadata; bounded names/search only.','Own ENTRY rg matches: navigation, not proof.','Own input/concurrent-refresh-9996-variance-density.md LF1-100 fresh navigation; initial combined output tail not counted as additional body reading.'],'primary_reading':'No fresh external original paper in this packet; no upstream recursive full-proof audit. Primary claims are attributed through the specific read manuscript contracts.','retention':'LM remainder and complete LM review were previously fully read in this preparer’s own frozen candidate-before-HR preparation, whose original exact freeze/bindings are copied. No other agent’s reading is inherited.','display_scope':'Earlier combined displays with truncation are not counted as complete bodies; VD was repaired by separate ranges. H2 full body was visible and retained, exact acquired bytes matched. GHSC full local canonical main was read and byte-equal fixed remote body checked; full review read separately.'})

ledger='''# Execution, role and preservation ledger

This packet is a bounded source preparation and direction-deduplication record. It has 0 new mathematics reviews, 0 mathematical programs/calibrations/enumerations, and 0 received helpers executed. No candidate proof is authored here. All old objects remain unchanged. There are no repository or remote mutations.

There were 26 actual read-only GitHub GET tool calls: main ref and its actual Git commit (2), an initial four-call batch (4), the repeated retained response batch (4), ten further source calls (10), four NB/BME source calls (4), and two GHSC source calls (2). Twenty-three response objects survive: two in the joint head/commit file, two directory listings, and nineteen source bodies. Three duplicate source/list responses from the first batch were not retained after the parser error; those lost responses supply no reading credit.

Two JavaScript orchestration failures are recorded. First, raw Markdown from contents was incorrectly parsed as JSON after the initial four GETs; VD was saved but three responses were not retained, then reacquired. Second, a raw-text apply_patch construction lacked the final required newline; no source-file change and no planned follow-on H2 call occurred in that failed construction. A selfwritten metadata decoder then wrote exact source bytes correctly. Neither failure was a mathematical computation.

Successful Python execution count for this packet is two, both through `uv run --no-project python`: (1) decode-acquisition.py extracted thirteen exact source bodies and identities; (2) prepare-and-freeze.py extracted the remaining six remote bodies, copied two exact prior sources and bindings, checked all nineteen remote bodies and two retained ones, wrote scope/identity records and this freeze. These scripts only process files, text and hashes; neither computes a mathematical test. They are preparer-authored and are not imported from another packet. No shell or file timestamp is used to invent extra execution history.

Shell read/search commands and display truncation are not mathematical checks. The final report prints actual byte/LF/CR/SHA256/Git blob identities. The true tree comes from commit.tree.sha, not the alias used in a trees/{commit} response. Directory Git blobs for all peer sources were separately checked where that listing was acquired. Own-source bodies are bound directly to exact fixed-ref contents responses; the whole remote tree was not traversed anew.

Root supplied a research-direction question and coordination, not a proof. This preparer has the historical author/reviewer roles disclosed in source-preparation.md and does not turn this preparation into another vote on those ancestors. H2 review participation, SCC/SB/BME self-review status, and the original LM reviewer identity remain as actually recorded. The earlier inability to locate SCC-review did not assert its nonexistence; this task acquired its actual short self-review at the fixed ref.

No external article fulltext, screenshot, figure or page cache is included. No Forum or AGENTS2 body was read. No public priority or repository-wide absence claim is made. Source-preparation questions and direct budget compositions do not solve the original non-Gaussian conformal-limit problem.
'''
write_new(ROOT/'execution-and-role-ledger.md',ledger.encode())
objects=[identity(p) for p in sorted(ROOT.rglob('*')) if p.is_file() and p.name!='freeze.json']
jnew('freeze.json',{'format':'exact-byte-source-preparation-v1','status':'old-source preparation; no candidate; zero votes','bound_count':len(objects),'objects':objects})
print(json.dumps({'files':len(objects)+1,'bound_count':len(objects),'main':identity(ROOT/'source-preparation.md'),'freeze':identity(ROOT/'freeze.json'),'read_totals':json.loads((ROOT/'read-scope.json').read_text())['totals'],'source_counts':{r['id']:r['LF'] for r in rows}},ensure_ascii=False,indent=2))
