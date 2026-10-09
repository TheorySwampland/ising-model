from pathlib import Path
import hashlib, json

P = Path('/workspace/scratch/028fc82c1e64/own125-separated-source-intake')
def identity(b):
    return {'bytes':len(b),'LF':b.count(b'\n'),'CR':b.count(b'\r'),'sha256':hashlib.sha256(b).hexdigest(),'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}
def save(name,obj):
    (P/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
a=json.loads((P/'acquisition.json').read_text())
c=json.loads(a['commit_response']['structuredContent']['content'])
assert c['sha']=='adb560e9319e3dd451c24187cd8e14757efb0d3d'
assert c['tree']['sha']=='b2f5bf945fd63ff03847a0c6a312e7f1be9faea8'
tree_rows=json.loads((P/'tree-chain-responses.json').read_text())
tree_by_prefix={}
tree_evidence=[]
for row in tree_rows:
    j=json.loads(row['response']['structuredContent']['content'])
    assert not j['truncated']
    entries=sorted(j['tree'],key=lambda e:(e['path']+('/' if e['type']=='tree' else '')).encode())
    body=b''.join((('40000' if e['type']=='tree' else e['mode'])+' '+e['path']).encode()+b'\0'+bytes.fromhex(e['sha']) for e in entries)
    actual=hashlib.sha1(b'tree '+str(len(body)).encode()+b'\0'+body).hexdigest()
    assert actual==j['sha']
    tree_by_prefix[row['prefix']]=j
    tree_evidence.append({'prefix':row['prefix'],'sha':actual,'entries':len(entries),'truncated':False,'direct_git_tree_recomputed':True})
assert tree_by_prefix['']['sha']==c['tree']['sha']
for prefix,j in tree_by_prefix.items():
    if prefix:
        parent,_,name=prefix.rpartition('/')
        e=next(x for x in tree_by_prefix[parent]['tree'] if x['path']==name)
        assert e['type']=='tree' and e['sha']==j['sha']
source_ids=[]
names={}
for row in a['files']:
    r=row['result']['structuredContent']
    body=r['content'].encode()
    d=identity(body)
    assert d['git_blob']==r['sha']
    parent,_,name=row['path'].rpartition('/')
    e=next(x for x in tree_by_prefix[parent]['tree'] if x['path']==name)
    assert e['sha']==d['git_blob'] and e['size']==len(body)
    ext='.json' if 'freeze' in row['name'] or row['name'] in ['publication','source-identities'] else '.md'
    dest=P/'sources'/(row['name']+ext)
    # Canonicalize only our newly made scratch acquisition copies to exact returned UTF-8 bytes.
    dest.write_bytes(body)
    names[row['name']]=body
    source_ids.append({'name':row['name'],'path':row['path'],'local':str(dest.relative_to(P)),**d})
ledger=json.loads(names['source-identities'])
prefix=ledger['canonical_exact_maps'][0]['prefix_exact'].encode()
assert names['main']==prefix+names['native-main']
assert names['review']==names['archived-review']
(P/'canonical-prefix.txt').write_bytes(prefix)
for raw in ledger['raw_objects']:
    row=next(x for x in source_ids if x['path']==raw['path'])
    for k in ['bytes','LF','sha256']:
        assert raw[k]==row[k]
    assert raw['blob_sha']==row['git_blob']
author=json.loads(names['author-freeze'])
review=json.loads(names['review-freeze'])
for k in ['bytes','LF','CR','sha256']:
    assert author['main'][k]==identity(names['native-main'])[k]
assert author['main']['blob_sha']==identity(names['native-main'])['git_blob']
for sub,n in zip(review['subjects'],['native-main','author-freeze']):
    d=identity(names[n])
    assert all(d[k]==sub['identity'][k] for k in ['bytes','LF','sha256','git_blob'])
assert all(identity(names['review'])[k]==review['review']['identity'][k] for k in ['bytes','LF','sha256','git_blob'])
save('source-identities.json',{'commit':c['sha'],'true_tree':c['tree']['sha'],'files':source_ids})
save('tree-chain-verification.json',{'commit':c['sha'],'true_tree':c['tree']['sha'],'direct_trees':tree_evidence,'scope':'Only complete direct trees along nine selected path-chain nodes; not a complete repository census.'})
save('canonical-mapping-verification.json',{'native_main':identity(names['native-main']),'canonical_main':identity(names['main']),'prefix':identity(prefix),'canonical_equals_prefix_plus_native':True,'canonical_review_equals_archived_review':True,'all_four_original_identity_rows_verified':True,'author_and_review_subject_bindings_verified':True,'frozen_versions_seen':['SSW-v1'],'prefreeze_edit':'finite free graph -> finite connected free graph, as recorded by author; no frozen v2 or revision mapped.'})
print(json.dumps({'files':source_ids,'tree_count':len(tree_rows),'prefix':identity(prefix),'total_GETs':1+len(tree_rows)+len(source_ids)},ensure_ascii=False,indent=2))
