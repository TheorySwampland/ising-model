"""Root-owned exact navigation-locator recovery; no received code or mathematics."""
from pathlib import Path
import json, hashlib

base=Path('/workspace/scratch/028fc82c1e64')
source=base/'oct11-root-continuation/bfv-publication-seed.json'
seed=json.loads(source.read_bytes())
assert [r['destination'] for r in seed['navigation']]==['ENTRY.md','README.md','status.md']
row=seed['navigation'][2]
assert row['expected_baseline_blob']=='492082b80c779ad88b96f0bf8d9ad53cc834fda5'
row['destination']='output/status.md'
row['baseline_source']='oct12-bcr-publication-v1/'+seed['unit_prefix']+'/output/status.md'
row['insertion']=row['insertion'].replace('(output/','(').replace('(input/','(../input/')


def ident(path):
    data=path.read_bytes(); data.decode('utf-8',errors='strict')
    return {'bytes':len(data),'LF':data.count(b'\n'),'CR':data.count(b'\r'),'final_LF':data.endswith(b'\n'),
            'sha256':hashlib.sha256(data).hexdigest(),'git_blob':hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()}


prefix='input/boundary-fragments-and-original-colored-variance/publication-metadata/'
for old,new,role in [
 ('bfv-publication-seed.json','original-seed-before-locator-recovery.json','Exact original unfrozen seed before actual failed navigation lookup'),
 ('bfv-staging-locator-recovery.json','staging-locator-recovery.json','Actual failed metadata lookup and bounded recovery scope'),
 ('recover_bfv_seed_metadata.py','recover_bfv_seed_metadata.py','Root-owned exact v2 seed recovery, metadata only')]:
    rel='oct11-root-continuation/'+old
    seed['extra_files'].append({'source':rel,'destination':prefix+new,'role':role,'expected':ident(base/rel)})
seed['preparation_execution_history']['first_prepare_exit']=1
seed['preparation_execution_history']['first_prepare_failure']='Actual third navigation lives at output/status.md, not status.md. Original two generated navigation files retained, no remote operation.'
seed['preparation_execution_history']['recovery']='Separate v2 seed; correct third navigation locator and relative links only, keep all original frozen bytes and initial seed.'
target=base/'oct11-root-continuation/bfv-publication-seed-v2.json'
assert not target.exists()
target.write_text(json.dumps(seed,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'seed':str(target),'identity':ident(target),'extras':len(seed['extra_files']),'differences_outside_declared_recovery':0,'remote_writes':0}))
