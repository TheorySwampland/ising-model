"""Self-authored UTF-8 identity/provenance packaging only; no mathematical computation."""
from pathlib import Path
import hashlib, json, shutil, re

BASE = Path('/workspace/scratch/028fc82c1e64')
OLD = BASE / 'own116-source-tail-endpoint-intake'
OUT = BASE / 'own117-source-tail-endpoint-intake'
if OLD.exists():
    assert not OUT.exists()
    OLD.rename(OUT)
REF = '5347718fe0223d4e4d957537feedf033aec95495'
TREE = '9d40c95e61331d256243e56be24ac6e8e060ea99'
U = 'research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/'

def identity(b):
    return dict(bytes=len(b), LF=b.count(b'\n'), CR=b.count(b'\r'), sha256=hashlib.sha256(b).hexdigest(), git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())

def dump(rel,obj):
    p=OUT/rel; p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

spec = [
('own116_IT','TGT.md','work/integer-translation-gaussian-tails-and-cube-windows.md'),
('own116_TGTR','TGT-review.md','work/review-integer-translation-gaussian-tails-and-cube-windows.md'),
('own116_QEP','SEP.md','work/source-endpoint-payment-for-actual-remaining-graph-queries.md'),
('own116_QEPR','SEP-review.md','work/review-source-endpoint-payment-for-actual-remaining-graph-queries.md'),
('own116_report','report.md','output/continuation-source-tails-and-endpoint-query-payment-2026-10-09.md'),
('own116_audit','audit.md','input/source-tail-endpoint-source-audit.md'),
('own116_frozen','frozen-manuscripts.json','input/source-tail-endpoint-intake/frozen-manuscripts.json'),
('own116_identities','source-identities.json','input/source-tail-endpoint-intake/source-identities.json'),
('own116_publication','publication.json','output/continuation-source-tails-and-endpoint-query-publication-2026-10-09.json'),
('own117_LFR','LFR.md','work/log-free-fourth-moments-and-near-critical-windows.md'),
('own117_LFRR','LFR-review.md','work/review-log-free-fourth-moments-and-near-critical-windows.md'),
('own117_QVL','QVL.md','work/proper-q-ordinary-variance-loss-and-fresh-spin-transfer.md'),
('own117_QVLR','QVL-review.md','work/review-proper-q-ordinary-variance-loss-and-fresh-spin-transfer.md'),
]
snapshot_path=BASE/'ising-regression-boundaries-preparation-parent.json'
snapshot=json.loads(snapshot_path.read_text())
assert snapshot['head']==REF and snapshot['commit']['tree']['sha']==TREE
assert snapshot['tree']['truncated'] is False
entries={x['path']:x for x in snapshot['tree']['tree']}
commit_receipt=json.loads((OUT/'acquisition/own117_commit.json').read_text())
commit=json.loads(commit_receipt['structuredContent']['content'])
assert commit['sha']==REF and commit['tree']['sha']==TREE
records=[]; path_to_bytes={}
for key,name,rel in spec:
    receipt=json.loads((OUT/f'acquisition/{key}.json').read_text())
    assert not receipt.get('isError',False)
    obj=receipt['structuredContent']; b=obj['content'].encode('utf-8')
    ident=identity(b); entry=entries[U+rel]
    assert ident['git_blob']==obj['sha']==entry['sha']
    assert ident['bytes']==entry['size'] and entry['type']=='blob' and entry['mode']=='100644'
    p=OUT/'sources'/name; p.parent.mkdir(exist_ok=True); p.write_bytes(b)
    records.append(dict(id=name,path='sources/'+name,repository_path=U+rel,ref=REF,tree=TREE,acquisition=f'acquisition/{key}.json',identity=ident))
    path_to_bytes[U+rel]=b

archive=json.loads((OUT/'sources/frozen-manuscripts.json').read_text())
ids=json.loads((OUT/'sources/source-identities.json').read_text())
pub=json.loads((OUT/'sources/publication.json').read_text())
assert archive['batch']==117 and ids['batch']==117 and pub['batch']==117
raw=[]; raw_by_blob={}
for o in archive['objects']:
    b=o['content'].encode('utf-8'); ident=identity(b)
    assert ident['git_blob']==o['blob_sha'] and ident['sha256']==o['sha256'] and ident['bytes']==o['bytes'] and ident['LF']==o['LF']
    rel='raw/'+o['key']+('.json' if 'metadata' in o['key'] else '.md')
    p=OUT/rel;p.parent.mkdir(exist_ok=True);p.write_bytes(b)
    raw_by_blob[ident['git_blob']]=b
    raw.append(dict(key=o['key'],path=rel,identity=ident,semantic_scope='full main/review via exact inverse mapping' if 'metadata' not in o['key'] else 'selected role/read-scope/identity projection only; not full semantic read'))

maps=[]
for m in ids['canonical_maps']:
    b=raw_by_blob[m['raw_blob']]; text=b.decode('utf-8'); canon=path_to_bytes[m['canonical_path']]
    encoded=text.encode('utf-16-le'); cut=2*m['offset']
    left=encoded[:cut].decode('utf-16-le');right=encoded[cut:].decode('utf-16-le')
    rebuilt=(left+m['inserted_exact']+right).encode('utf-8')
    assert rebuilt==canon
    inserted=m['inserted_exact'].encode('utf-8'); insid=identity(inserted)
    for k in ['bytes','LF','sha256']:assert insid[k]==m['inserted_identity'][k]
    displays=lambda x:re.findall(r'\\\[(.*?)\\\]',x.decode('utf-8'),re.S)
    assert displays(b)==displays(canon)
    assert len(displays(b))==m['display_count']
    maps.append(dict(group=m['group'],role=m['role'],raw_identity=identity(b),canonical_path=m['canonical_path'],canonical_identity=identity(canon),offset=m['offset'],offset_units=m['offset_units'],inserted_identity=insid,exact_forward_and_inverse=True,display_blocks_exact=True,display_count=len(displays(b))))

localspec=[
('BW.md','bounded-window-linear-ui-followup/spatial-budget-for-full-target-predictor.md'),
('BW-review.md','bounded-window-linear-ui-continuation-review/review-spatial-budget-for-full-target-predictor.md'),
('SX-v2.md','signed-source-extension-followup-v2/signed-source-budgets-and-countable-observers.md'),
('SX-review.md','signed-source-extension-continuation-review/review-signed-source-budgets-and-countable-observers.md'),
('LG.md','logarithmic-target-cost-followup/logarithmic-target-cost-and-joint-root-tails.md'),
('LG-review.md','logarithmic-target-cost-review/review-logarithmic-target-cost-and-joint-root-tails.md'),
]
local=[]
for name,rel in localspec:
    b=(BASE/rel).read_bytes();(OUT/'sources'/name).write_bytes(b)
    local.append(dict(id=name,path='sources/'+name,origin=str(BASE/rel),identity=identity(b),fresh_remote_GET=False))

dump('source-manifest.json',dict(task='Bounded readonly intake, actual Ising 3.3.3 batch117 TGT/SEP',task_alias='Initially called batch116; directory/receipt aliases do not change actual proof batch',ref=REF,true_tree=TREE,remote_GETs=dict(fetch_file=13,git_commit=1),snapshot=dict(path=str(snapshot_path),identity=identity(snapshot_path.read_bytes()),scope='previously acquired root snapshot; only commit/tree/selected path metadata projected here',truncated=False),sources=records,raw=raw,local_sources=local,new_review_votes=0))
dump('canonical-raw-verification.json',dict(maps=maps,raw_objects_checked=len(raw),canonical_math_objects_checked=len(maps),mathematical_test=False))
dump('navigation-scope-projection.json',dict(batch=117,prior_publication_batch=116,roles=ids['roles'],prior_actual_receipt=ids['prior_actual_receipt'],publication_status=pub['publication_status'],expected_parent=pub['expected_parent'],base_tree=pub['base_tree'],index_insertions=pub['index_insertions'],scope=dict(checked='13 retrieved exact source blobs against pinned root snapshot and actual commit.tree; 8 raw identities; 4 inverse maps',not_checked='No fresh full tree GET; no current ENTRY/README/status bodies; no independent full-CAS or all-undeclared-leaf audit; B15 card not fetched or adopted; underlying source-depth not inherited'),canonical_maps=maps))
print(json.dumps(dict(directory=str(OUT),remote_sources=[dict(id=x['id'],**x['identity']) for x in records],local_sources=[dict(id=x['id'],**x['identity']) for x in local],raw_objects=len(raw),maps=len(maps)),ensure_ascii=False,indent=2))
