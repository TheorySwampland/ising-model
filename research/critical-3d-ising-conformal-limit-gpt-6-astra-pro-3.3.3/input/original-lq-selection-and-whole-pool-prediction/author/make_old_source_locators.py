"""Own old-source locator metadata only; no new candidate text or mathematics."""
from pathlib import Path
import hashlib
import json
from datetime import datetime, timezone
D=Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/lq-original-pool-prediction-route')
I=D.parent/'p64-lq-prediction-intake'
S=json.loads((I/'source-scope.json').read_text())
F=json.loads((I/'intake-freeze.json').read_text())
idx={r['path']:r for r in F['bound_files']}

def ident(p):
    p=Path(p); b=p.read_bytes(); b.decode('utf-8')
    return {'path':str(p),'bytes':len(b),'LF':b.count(b'\n'),'CR':b.count(b'\r'),
            'sha256':hashlib.sha256(b).hexdigest(),
            'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}

labels=['P62 main','P62 complete review','P62 frozen source','P62 report and adoption',
        'ACW main','ACW own review','WPV main','WPV complete review',
        'CFK main','CFK complete review','SSG main','SSG complete review','PPD main','PPD own review']
rows=[]
for group in ['current','prior_complete']:
    for k,r in enumerate(S[group]):
        if group=='current' and r['label'] not in ['p64-main','p64-review','p64-source','p64-adoption','p64-report']:
            continue
        if group=='prior_complete' and r['label'] not in labels:
            continue
        a=ident(r['identity']['path']); b=idx[a['path']]
        assert all(a[x]==b[x] for x in ['bytes','LF','CR','sha256','git_blob'])
        rows.append({'label':r['label'],'identity':a,
                     'personal_reading_anchor':str(I/'source-scope.json'),
                     'anchor_pointer':'/'+group+'/'+str(k),
                     'own_prior_full_reading':True,
                     'current_author_route_reread':[[1,a['LF']]] if r['label'] in ['p64-main','P62 main'] else [],
                     'needed_old_scope':'Complete original main and full review/source limits; preserve the source actor and any finite/critical, density, observer, strength, normalization and scale-family restrictions.'})
assert len(rows)==19
out={'kind':'Pure existing-source locators for independent preparation; no new formula, proof summary or verdict',
     'prepared_utc':datetime.now(timezone.utc).isoformat(),'actor':'/root/source_response_route',
     'objects':rows,'anchors':[ident(I/'source-scope.json'),ident(I/'intake-freeze.json')],
     'source_rule':'The author complete-reading anchor is evidence of this author history only; a reviewer must record their own actual reading. Source reviews are existing old votes, not a new vote on an unhanded candidate.',
     'limits':'ACW deeper moment/allocation/source contracts are used only at their explicit direct-main scope unless independently followed. P65 and its embedded failed-route packets are dedup context, not proposed proof premises.',
     'new_mathematical_content':False,'new_independent_verdict':None,
     'received_helper_execution_import_source':0,'mathematical_programs':0,'remote_writes':0}
p=D/'old-source-locators.json'
p.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'locator':ident(p),'old_object_count':len(rows),'identity_differences':0},ensure_ascii=False,indent=2))
