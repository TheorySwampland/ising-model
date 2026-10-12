"""Reviewer-written metadata-only TPG receipt; no received code is executed."""
from pathlib import Path
from datetime import datetime, timezone
import json, hashlib

OUT=Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/tpg-review')
SOURCE=Path('/workspace/scratch/028fc82c1e64/oct11-selected-spin-route/next-native-comparison')
AGENT=OUT.parent

def ident(b):
    return {'bytes':len(b),'LF':b.count(b'\n'),'CR':b.count(b'\r'),
      'sha256':hashlib.sha256(b).hexdigest(),
      'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}

def check(path,row):
    assert not path.is_symlink()
    b=path.read_bytes(); actual=ident(b)
    assert all(row[k]==v for k,v in actual.items() if k in row),str(path)
    return b,actual

prior=[]
for relative,sha in [
 ('fresh-gaussian-review-preparation/preparation-freeze.json','59ed36055d0f0bf13361e1ed20e77d477c0347f7d19eac921948c95bdc697278'),
 ('ffb-review/review-freeze.json','0795809f95576b460351b2ec520e7d9bef9f24ec7f0a6571f92595f578493789')]:
    path=AGENT/relative;b,actual=check(path,{'sha256':sha});m=json.loads(b)
    rows=m['bound_files'] if 'bound_files'in m else m['files']
    for row in rows:check(path.parent/row['path'],row)
    prior.append({'path':str(path),**actual,'bound_files_unchanged':len(rows)})
mb,mi=check(SOURCE/'tpg-freeze.json',{
 'bytes':51922,'LF':1304,'CR':0,
 'sha256':'63b894da36d746e8d6fee4589d86957e8a43ab823ee51ae43bdac33ff580c8d2',
 'git_blob':'db10e0e70ec9c4e69f1d47c2e0575736df722f48'})
m=json.loads(mb);assert len(m['bound_files'])==38 and not m['review_verdicts']
payload=[]
for row in m['bound_files']:
    rel=Path(row['path']);assert not rel.is_absolute() and '..'not in rel.parts
    b,actual=check(SOURCE/rel,row);payload.append((rel,b,actual))
received=OUT/'received';assert not received.exists();received.mkdir()
(received/'tpg-freeze.json').write_bytes(mb)
for rel,b,actual in payload:
    target=received/rel;target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(b)
    assert ident(target.read_bytes())==actual
result={'kind':'Actual TPG-v1 complete packet receipt','reviewer':'/root/source_response_route',
 'received_at_utc':datetime.now(timezone.utc).isoformat(),'source_directory':str(SOURCE),
 'candidate_manifest':mi,'candidate_bound_files':38,'candidate_bound_LF':sum(a['LF']for _,_,a in payload),
 'preparation_and_FFB_review_unchanged':prior,'TPG_verdict':None,
 'TPG_body_read_at_receipt':False,'QAC_body_or_review_read_at_receipt':False,
 'received_helpers_executed':0,'mathematical_programs':0,
 'files':[{'path':str(p),**a}for p,_,a in payload]}
(OUT/'initial-receipt.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:result[k]for k in ['received_at_utc','candidate_manifest','candidate_bound_files','candidate_bound_LF','TPG_verdict']},indent=2))
