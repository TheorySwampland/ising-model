"""Root-written PCR reception metadata; no mathematical or received-code execution."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib
import json
import re

W=Path('/workspace/scratch/028fc82c1e64')
D=W/'oct11-source-response-route/qpf-geometric-response-route'
OUT=W/'oct11-root-continuation/pcr-root-intake'
KEYS=('bytes','LF','CR','final_LF','sha256','git_blob')
checks=[]

def identity(path):
    b=Path(path).read_bytes()
    b.decode('utf-8',errors='strict')
    return dict(bytes=len(b),LF=b.count(b'\n'),CR=b.count(b'\r'),final_LF=b.endswith(b'\n'),
        sha256=hashlib.sha256(b).hexdigest(),
        git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())

def check(condition,label,**details):
    assert condition,label
    checks.append(dict(label=label,**details))

def verify(row,label,path=None):
    p=Path(path or row['path']).resolve()
    check(p.is_relative_to(W) and not p.is_symlink(),label+' scope',path=str(p))
    actual=identity(p)
    check(all(actual[k]==row[k] for k in KEYS),label+' exact identity',path=str(p),identity=actual)
    return actual

def read(path):
    return json.loads(Path(path).read_bytes())

fpath=D/'candidate-freeze.json'
freeze=read(fpath)
check(identity(fpath)['sha256']=='320862619ac0a8f44915dab2ffbc4772a7d2ac98978785ad9c646f800a5a951c','candidate freeze identity')
check(len(freeze['bound_objects'])==41 and freeze['bound_count']==41,'candidate binding count')
for row in freeze['bound_objects']:verify(row,'candidate binding')
resident=sorted(str(Path(r['path']).relative_to(D)) for r in freeze['bound_objects'] if Path(r['path']).is_relative_to(D))
actual_files=sorted(str(p.relative_to(D)) for p in D.rglob('*') if p.is_file())
check(len(resident)==19 and actual_files==sorted(resident+['candidate-freeze.json'])==sorted(freeze['resident_relative_paths_including_freeze']),'complete candidate resident set',files=actual_files)
for key in ('main','source_checkpoint','pure_old_source_locator','complete_review_request','source_scope','author_coverage','author_readback','final_direct_verification'):
    verify(freeze[key],'candidate named '+key)

prep=read(freeze['source_checkpoint']['path'])
check(len(prep['bound_objects'])==28 and prep['bound_count']==28,'source checkpoint count')
for row in prep['bound_objects']:verify(row,'source checkpoint binding')
pd=D/'source-preparation'
pr=sorted(str(Path(r['path']).relative_to(pd)) for r in prep['bound_objects'] if Path(r['path']).is_relative_to(pd))
check(len(pr)==5 and sorted(str(p.relative_to(pd)) for p in pd.rglob('*') if p.is_file())==sorted(pr+['preparation-freeze.json'])==sorted(prep['resident_files_including_freeze']),'source checkpoint resident set')

scope=read(freeze['source_scope']['path'])
locator=read(freeze['pure_old_source_locator']['path'])
check(len(scope['source_objects'])==len(locator['objects'])==19,'nineteen direct source records')
check(scope['authorities']==locator['old_authority_identities'] and len(scope['authorities'])==3,'three identical old authority records')
authorities={}
for row in scope['authorities']:
    verify(row,'old authority identity')
    authorities[str(Path(row['path']).resolve())]=read(row['path'])
member_relations=[]
for src,loc in zip(scope['source_objects'],locator['objects']):
    check(src['name']==loc['label'],'source order/label')
    sid=src['identity'];verify(sid,'direct source')
    check(all(sid[k]==loc[k] for k in ('path',)+KEYS),'scope/locator exact identity')
    ap=Path(src['own_direct_authority']).resolve()
    check(str(ap)==loc['old_direct_authority'] and src['direct_member_equal'] is True,'actual declared authority relation')
    ad=authorities[str(ap)]
    members=ad['bound_files'] if 'bound_files' in ad else ad['bound_objects']
    target=Path(sid['path']).resolve()
    matches=[]
    for member in members:
        p=Path(member['path'])
        p=(ap.parent/p).resolve() if not p.is_absolute() else p.resolve()
        if p==target:matches.append(member)
    check(len(matches)==1 and all(matches[0][k]==sid[k] for k in KEYS),'selected old direct member',source=src['name'],authority=str(ap),member_path=matches[0]['path'] if matches else None)
    member_relations.append(dict(name=src['name'],identity=sid,own_direct_authority=str(ap),actual_personal_reading=src['personal_reading'],actual_range=src['actual_range'],role_and_use=src['role_and_use'],member_equal=True))

coverage=read(freeze['author_coverage']['path'])
verify(coverage['main'],'coverage main')
lines=Path(coverage['main']['path']).read_text().splitlines()
check(len(lines)==310 and coverage['formula_count']==27 and len(coverage['formulas'])==27,'main/formula counts')
tags=re.findall(r'\\tag\{(PCR\d+)\}',Path(coverage['main']['path']).read_text())
check(tags==['PCR'+str(i) for i in range(1,28)],'actual text tags in order')
for i,row in enumerate(coverage['formulas'],1):
    actual='\n'.join(lines[row['start_LF']-1:row['end_LF']])
    check(row['tag']=='PCR'+str(i) and actual==row['actual_display'] and row['independent_verdict'] is None,'exact author formula display',tag=row['tag'],first=row['start_LF'],last=row['end_LF'])
end=0
for row in coverage['continuous_main_coverage']:
    check(row['start_LF']==end+1 and row['end_LF']>=row['start_LF'],'continuous author body block',first=row['start_LF'],last=row['end_LF'],section=row['section'])
    end=row['end_LF']
check(end==310 and len(coverage['continuous_main_coverage'])==10,'whole body continuous coverage')
verify(coverage['request'],'coverage request')
requests=re.findall(r'^(\d+)\.\s+(.*)$',Path(coverage['request']['path']).read_text(),re.M)
check(len(requests)==len(coverage['complete_requests'])==10,'complete request count')
for (group,body),row in zip(requests,coverage['complete_requests']):
    check(int(group)==row['group'] and body==row['full_request'],'exact complete request text',group=int(group))

final=read(D/'final-verification.json');phase=read(D/'prefreeze-verification.json')
verify(final['phase3_snapshot'],'phase3 immutable metadata identity')
check(final['differences']==[] and phase['differences']==[],'author recorded zero differences')
check(len(final['old_selected_direct_members'])==19,'final selected member count')
for row,src in zip(final['old_selected_direct_members'],scope['source_objects']):
    check(row['label']==src['name'] and row['sha256']==src['identity']['sha256'] and row['source_scope_and_locator_equal'] and row['own_old_direct_member_equal'],'author final direct source record')
check(len(phase['direct_old_sources_and_authorities'])==22,'phase3 direct identity count')
for row in phase['direct_old_sources_and_authorities']:verify(row,'phase3 still-current direct source or authority')
check(len(final['phase3_to_current_core'])==len(phase['candidate_core'])==6,'phase3 six core records')
for row,old in zip(final['phase3_to_current_core'],phase['candidate_core']):
    check(row['phase_identity']==old,'phase3 exact historical record')
    verify(row['current_identity'],'current core identity')
    if row['name']=='execution-and-contact.md':
        check(row['authorized_prefreeze_change'] and old['LF']==24 and row['current_identity']['LF']==27 and old['sha256']!=row['current_identity']['sha256'],'disclosed prefreeze execution expansion')
    else:check(not row['authorized_prefreeze_change'] and row['phase_identity']==row['current_identity'],'unchanged phase3 core')

result=dict(kind='Root PCR complete candidate direct metadata reception; not an independent mathematical verdict',
    actor='/root',checked_utc=datetime.now(timezone.utc).isoformat(),candidate_freeze=identity(fpath),
    candidate_bindings=41,candidate_files=20,source_checkpoint_bindings=28,source_checkpoint_files=6,
    direct_source_records=19,old_authority_identities=3,selected_old_direct_members=member_relations,
    all_27_formula_displays_exact=True,continuous_main_lines=[1,310],continuous_blocks=10,complete_requests=10,
    actual_phase3_change_preserved='Only execution24 to27 as declared; no historical identity rewritten',
    whole_ancestor_replay=False,new_root_proof=False,new_root_vote=False,original_problem='OPEN',
    mathematical_programs=0,received_helper_execute_import_source=0,checks=checks,differences=[])
target=OUT/'candidate-verification.json'
with target.open('x') as f:f.write(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(dict(path=str(target),identity=identity(target),checks=len(checks),differences=0,
    candidate_bindings=41,candidate_files=20,source_checkpoint_bindings=28,source_checkpoint_files=6,
    direct_sources=19,old_authorities=3,formulas=27,complete_requests=10)))
