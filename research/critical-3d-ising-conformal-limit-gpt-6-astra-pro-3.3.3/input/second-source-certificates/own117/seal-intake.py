"""Self-authored final byte/metadata verification; no mathematical experiment."""
from pathlib import Path
import hashlib, json
from datetime import datetime, timezone
P=Path(__file__).resolve().parent

def ident(b):
    return dict(bytes=len(b),LF=b.count(b'\n'),CR=b.count(b'\r'),sha256=hashlib.sha256(b).hexdigest(),git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())

m=json.loads((P/'source-manifest.json').read_text())
for row in m['sources']+m['raw']+m['local_sources']:
    assert ident((P/row['path']).read_bytes())==row['identity'], row['path']
for row in m['local_sources']:
    assert (P/row['path']).read_bytes()==Path(row['origin']).read_bytes(),row['origin']
for row in m['sources']:
    r=json.loads((P/row['acquisition']).read_text())
    assert r['structuredContent']['content'].encode('utf-8')==(P/row['path']).read_bytes()
s=json.loads((P/'read-scope.json').read_text())
assert sum(x['LF'] for x in s['full_fresh'])==s['full_fresh_LF']==1179
assert sum(x['LF'] for x in s['selected_fresh'])==s['selected_fresh_LF']==748
assert s['fresh_total_unique_LF']==1179+748==1927
assert sum(x['disjoint_retained_LF'] for x in s['retained_prior'])==s['disjoint_retained_LF']==485
for row in s['full_fresh']+s['selected_fresh']:
    end=ident((P/row['source']).read_bytes())['LF']
    assert all(1<=a<=b<=end for a,b in row['ranges'])
    assert sum(b-a+1 for a,b in row['ranges'])==row['LF']
paths=sorted(p for p in P.rglob('*') if p.is_file() and p.name!='freeze.json')
assert len(list((P/'acquisition').glob('*.json')))==14
out=dict(schema='frozen-bounded-intake-v1',unit='Ising 3.3.3',actual_batch=117,original_task_alias=116,ref=m['ref'],true_tree=m['true_tree'],created_utc=datetime.now(timezone.utc).isoformat(),bound_count=len(paths),total_files=len(paths)+1,mathematical_programs=0,received_helper_executions=0,new_review_votes=0,uv_metadata_successes_this_intake=2,files=[dict(path=str(p.relative_to(P)),**ident(p.read_bytes())) for p in paths])
(P/'freeze.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(dict(directory=str(P),files=out['total_files'],bound=out['bound_count'],main=ident((P/'intake.md').read_bytes()),freeze=ident((P/'freeze.json').read_bytes()),fresh_full_LF=1179,fresh_selected_LF=748,fresh_total_LF=1927,retained_disjoint_LF=485,remote_GETs=14,raw_objects=8,inverse_maps=4,new_review_votes=0,mathematical_programs=0),ensure_ascii=False,indent=2))
