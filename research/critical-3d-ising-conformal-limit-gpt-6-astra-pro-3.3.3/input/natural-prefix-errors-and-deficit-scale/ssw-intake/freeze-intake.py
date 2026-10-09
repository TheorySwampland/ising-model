from pathlib import Path
import hashlib, json
P=Path('/workspace/scratch/028fc82c1e64/own125-separated-source-intake')
def ident(p):
    b=p.read_bytes()
    return {'path':str(p.relative_to(P)),'bytes':len(b),'LF':b.count(b'\n'),'CR':b.count(b'\r'),'sha256':hashlib.sha256(b).hexdigest(),'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}
for row in json.loads((P/'source-identities.json').read_text())['files']:
    d=ident(P/row['local'])
    assert all(d[k]==row[k] for k in ['bytes','LF','CR','sha256','git_blob'])
assert not (P/'freeze.json').exists()
execution={'readonly_GETs':{'commit':1,'direct_trees':9,'files':9,'total':19,'failures':0},'mathematical_programs':0,'received_helpers':0,'new_review_votes':0,'repo_or_remote_mutations':0,'python_self_metadata':[{'script':'prepare-identities.py','command':'uv run --no-project python /workspace/scratch/028fc82c1e64/own125-separated-source-intake/prepare-identities.py','status':'success'},{'script':'freeze-intake.py','command':'uv run --no-project python /workspace/scratch/028fc82c1e64/own125-separated-source-intake/freeze-intake.py','status':'success upon final freeze and stdout'}],'display_note':'Old own124 acquisition display was truncated and used only for response-shape navigation; not a fresh source-body read. All three new mathematical/report bodies were displayed fully in nontruncated ranges.'}
(P/'execution.json').write_text(json.dumps(execution,ensure_ascii=False,indent=2)+'\n')
objects=[ident(p) for p in sorted(P.rglob('*')) if p.is_file() and p.name!='freeze.json']
freeze={'type':'bounded-readonly-source-intake','unit':'Ising 3.3.3','batch_received':125,'commit':'adb560e9319e3dd451c24187cd8e14757efb0d3d','true_tree':'b2f5bf945fd63ff03847a0c6a312e7f1be9faea8','date':'2026-10-09','new_review_votes':0,'original_problem':'OPEN','objects':objects}
(P/'freeze.json').write_text(json.dumps(freeze,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'main':ident(P/'intake.md'),'freeze':ident(P/'freeze.json'),'files':len(objects)+1,'bound':len(objects),'source_bodies':9,'full_fresh_LF':493},ensure_ascii=False,indent=2))
