"""Self-authored metadata-only source copy and seal; no mathematical test."""
from pathlib import Path
import json,hashlib
B=Path(__file__).resolve().parent
R=B.parent
def ident(b):
    return dict(bytes=len(b),LF=b.count(b'\n'),CR=b.count(b'\r'),sha256=hashlib.sha256(b).hexdigest(),git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())
def dump(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
(B/'sources').mkdir(exist_ok=True);(B/'bindings').mkdir(exist_ok=True)
specs=[
('FUI','full-target-linear-ui-followup/full-target-predictor-fourth-moment-budget.md','full-target-linear-ui-followup/freeze.json','full-target-predictor-fourth-moment-budget.md',[[1,100]],[[101,186]]),
('FUI-review','full-target-linear-ui-continuation-review/review-full-target-predictor-fourth-moment-budget.md','full-target-linear-ui-continuation-review/freeze.json','review-full-target-predictor-fourth-moment-budget.md',[],[[1,127]]),
('FUI-primary-search-scope','full-target-linear-ui-followup/source-preparation/primary-search-scope.md','full-target-linear-ui-followup/source-preparation/freeze.json','primary-search-scope.md',[[1,11]],[]),
('BW','bounded-window-linear-ui-followup/spatial-budget-for-full-target-predictor.md','bounded-window-linear-ui-followup/freeze.json','spatial-budget-for-full-target-predictor.md',[],[[1,211]]),
('BW-review','bounded-window-linear-ui-continuation-review/review-spatial-budget-for-full-target-predictor.md','bounded-window-linear-ui-continuation-review/freeze.json','review-spatial-budget-for-full-target-predictor.md',[],[[1,100]]),
('FWQ114-intake','own114-full-window-intake/intake.md','own114-full-window-intake/freeze.json','intake.md',[],[[1,76]]),
('FWQ','own114-full-window-intake/sources/FWQ.md','own114-full-window-intake/freeze.json','sources/FWQ.md',[],[[1,258]]),
('FWQ-review','own114-full-window-intake/sources/FWQ-review.md','own114-full-window-intake/freeze.json','sources/FWQ-review.md',[],[[1,137]])]
rows=[]
for key,src,fr,member,fresh,retained in specs:
    b=(R/src).read_bytes();i=ident(b);f=json.loads((R/fr).read_text())
    row=next(x for x in f['objects'] if x['path']==member)
    assert all(i[k]==row[k] for k in i),(key,i,row)
    dst=B/'sources'/(key+'.md');dst.write_bytes(b)
    bind=B/'bindings'/(key+'-freeze.json');bind.write_bytes((R/fr).read_bytes())
    rows.append(dict(key=key,local=str(dst.relative_to(B)),original=str(R/src),binding=str(bind.relative_to(B)),binding_member=member,fresh_LF=fresh,retained_disjoint_LF=retained,**i))
dump(B/'sources-and-scope.json',dict(objects=rows,scope='Fresh means this regression continuation; BW/FWQ full reads in preceding intake retained here. Copied complete freezes are binding evidence for selected members, not a claim that this packet includes every old freeze member.',primary_scope='primary-read-scope.md',mathematical_programs=0,new_reviews=0))
allrows=[dict(path=str(p.relative_to(B)),**ident(p.read_bytes())) for p in sorted(B.rglob('*')) if p.is_file() and p.name!='freeze.json']
dump(B/'freeze.json',dict(schema='author-checkpoint-freeze-v1',status='unreviewed exploratory checkpoint; RS3 remains unpaid',objects=allrows,file_count=len(allrows)+1,bound_count=len(allrows),metadata_executions=1,mathematical_programs=0))
print(json.dumps(dict(file_count=len(allrows)+1,bound_count=len(allrows),main=ident((B/'regression-sign-and-relative-mgf-checkpoint.md').read_bytes()),freeze=ident((B/'freeze.json').read_bytes())),indent=2))
