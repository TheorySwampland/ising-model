from pathlib import Path
import hashlib, json, sys

B=Path('/workspace/scratch/028fc82c1e64'); O=Path(__file__).resolve().parent
REF='3f4424e14234e47fa5fc8c49252d5959a7e515cd'; TREE='d2d9abf9e45bb480c41a1ca15125c3e335278dad'
names=['report.md','terminal-tail-card.md','paid-lower-supplement.json','terminal-tail-source-and-freeze.json']
def ident(p):
    b=p.read_bytes()
    return {'bytes':len(b),'LF':b.count(b'\n'),'CR':b.count(b'\r'),'sha256':hashlib.sha256(b).hexdigest(),'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}
def save(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
assert not (O/'freeze.json').exists()
snapshot=B/'parallel-path-six-spin-preparation-parent.json'; snap=json.loads(snapshot.read_text())
assert snap['head']==REF and snap['commit']['sha']==REF and snap['commit']['tree']['sha']==TREE
assert snap['tree']['sha']==TREE and snap['tree']['truncated'] is False
by={x['path']:x for x in snap['tree']['tree']}; rows=[]
for i,name in enumerate(names):
    receipt=json.loads((O/f'acquisition/fetch-{i}.json').read_text())
    assert receipt['result']['status']=='fulfilled'
    result=receipt['result']['value']; assert not result.get('isError',False)
    obj=result['structuredContent']; raw=obj['content'].encode('utf-8')
    assert ('/blob/'+REF+'/') in obj['display_url']
    path=receipt['path']; leaf=by[path]; dst=O/'sources'/name
    if sys.argv[1]=='prepare': dst.write_bytes(raw)
    assert dst.read_bytes()==raw
    identity=ident(dst)
    assert identity['git_blob']==leaf['sha']==obj['sha'] and identity['bytes']==leaf['size']
    rows.append({'path':path,'local':'sources/'+name,'leaf':leaf,'identity':identity,'acquisition':f'acquisition/fetch-{i}.json','actual_GET':True,'semantic_scope':'complete source/report/metadata, not new full reading of cited proofs'})

prep=B/'iic-adaptive-component-review/source-preparation'
assert ident(prep/'freeze.json')['sha256']=='d3c70ce33721b86314b20d284aacc34081e66916dd70d86cc83a6e9c17a20b39'
f=json.loads((prep/'freeze.json').read_text())
for e in f['objects']:
    g=ident(prep/e['path'])
    for k in ['bytes','LF','CR','sha256','git_blob']:assert g[k]==e[k]
assert {str(p.relative_to(prep)) for p in prep.rglob('*') if p.is_file()}=={e['path'] for e in f['objects']}|{'freeze.json'}

if sys.argv[1]=='prepare':
    supplement=json.loads((O/'sources/paid-lower-supplement.json').read_text())
    companion=json.loads((O/'sources/terminal-tail-source-and-freeze.json').read_text())
    mapped=[]
    for label,es in [('lower.full_sources',supplement['full_sources']),('lower.selected_sources',supplement['selected_sources']),('lower.navigation_only',supplement['navigation_only']),('terminal.source_reading_ledger',companion['source_reading_ledger'])]:
        for e in es:
            path=e['path']; expected=e.get('blob',e.get('git_blob')); leaf=by.get(path)
            mapped.append({'card_section':label,'path':path,'card_blob':expected,'current_leaf':leaf,'same_blob':leaf is not None and leaf['sha']==expected,'semantic_read_this_round':False,'source_card_read_class':e.get('read_class',e.get('read_mode','navigation_only'))})
    save(O/'snapshot-projection.json',{'snapshot_origin':str(snapshot),'snapshot_identity':ident(snapshot),'head':REF,'commit':snap['commit'],'true_tree':TREE,'snapshot_tree_entries':len(snap['tree']['tree']),'truncated':False,'requested_leaves':[r['leaf'] for r in rows],'cited_source_leaf_identity_projection_only':mapped,'fresh_tree_GET_by_this_agent':False,'snapshot_scope':'root-supplied actual complete closure; inspected exact commit/root fields and selected leaves, not every file body'})
    save(O/'source-identities.json',{'sources':rows,'fresh_file_GETs':4,'source_total_LF':sum(r['identity']['LF'] for r in rows),'candidate_prep_verified_unchanged':{'files':22,'freeze':ident(prep/'freeze.json')},'cited_proof_bodies_freshly_read':0,'remote_write':False})
    print(json.dumps({'phase':'PREPARED','sources':[{k:r[k] for k in ['local','identity']} for r in rows],'total_LF':sum(r['identity']['LF'] for r in rows),'mapped_source_claims':len(mapped),'current_blob_matches':sum(x['same_blob'] for x in mapped),'IK_prep_files_unchanged':22,'math_programs':0,'metadata_invocations_so_far':1},indent=2))
elif sys.argv[1]=='freeze':
    for name in ['intake.md','read-scope.json','roles-and-execution.md','source-identities.json','snapshot-projection.json']:assert (O/name).exists()
    es=[{'path':str(p.relative_to(O)),**ident(p)} for p in sorted(O.rglob('*')) if p.is_file()]
    save(O/'freeze.json',{'unit':'Ising 3.3.3','kind':'bounded read-only intake of own120 source/frontier records','ref':REF,'true_tree':TREE,'objects':es,'bound_count':len(es),'total_files':len(es)+1,'new_theorems':0,'new_review_votes':0,'math_programs':0,'received_helpers':0,'fresh_file_GETs':4,'selfwritten_uv_metadata_invocations':2,'metadata_successes':2,'metadata_failures':0,'IK_preparation_unchanged':True})
    print(json.dumps({'phase':'FROZEN','files':len(es)+1,'bound':len(es),'main':ident(O/'intake.md'),'freeze':ident(O/'freeze.json'),'sources':len(rows),'source_LF':sum(r['identity']['LF'] for r in rows),'IK_prep_files_unchanged':22,'math_programs':0,'received_helpers':0,'metadata_invocations':2},indent=2))
else:raise ValueError('mode')
