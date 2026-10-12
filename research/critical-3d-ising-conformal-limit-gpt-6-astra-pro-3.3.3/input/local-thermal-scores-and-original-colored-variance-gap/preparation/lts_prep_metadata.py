from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, sys

BASE=Path(__file__).resolve().parent
OWNER=BASE.parent
def identity(path):
    p=Path(path);b=p.read_bytes()
    return {'path':str(p),'bytes':len(b),'LF':b.count(b'\n'),'CR':b.count(b'\r'),
      'final_LF':b.endswith(b'\n'),'sha256':hashlib.sha256(b).hexdigest(),
      'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}
def check(path,pin):
    got=identity(path)
    for k in ('bytes','LF','CR','final_LF','sha256','git_blob'):
        if k in pin and got[k]!=pin[k]:raise RuntimeError(str(path)+': '+k+' mismatch')
    return got
def write_new(path,obj):
    p=Path(path)
    if p.exists():raise RuntimeError('refusing existing output: '+str(p))
    p.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
def verify_sources():
    loc=json.loads((BASE/'old-source-locators.json').read_text())
    authority_pins={
      '/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/gcv-review/review-freeze.json':'b99c854f3d57625a247e65891c9555451bc50c1d5524bcc8b6c59bbceb4fb434',
      '/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/fcc-review/review-freeze.json':'6d7914c52cb99a86d88768ea86bb82194520a5d32a8961341032def6f766c9b3'}
    authorities={}
    for path,sha in authority_pins.items():
        got=check(path,{'sha256':sha});doc=json.loads(Path(path).read_text())
        authorities[path]={'identity':got,'doc':doc}
    objects=[]
    for r in loc['objects']:
        p=Path(r['absolute_readonly_path']);got=check(p,r['identity'])
        a=authorities[r['existing_authority_freeze']]
        matches=[]
        authority_rows=a['doc'].get('bound_objects',a['doc'].get('files'))
        if authority_rows is None:raise RuntimeError('missing known authority member array')
        for row in authority_rows:
            q=Path(row['path'])
            if not q.is_absolute():q=Path(r['existing_authority_freeze']).parent/q
            if q.resolve()==p.resolve():matches.append(row)
        if len(matches)!=1:raise RuntimeError(r['label']+': exact authority member count '+str(len(matches)))
        check(p,matches[0])
        objects.append({'label':r['label'],'identity':got,'authority_identity':a['identity'],
          'member_pin':matches[0],'reading_requirement':r['reading_requirement'],
          'inherited_repository_locators':r['inherited_fixed_repository_locators']})
    proof_evidence=[]
    evidence=[
      OWNER/'next-peer331-p62-intake/source-identities.json',
      OWNER/'next-peer331-p62-intake/author-readback.md',
      OWNER/'next-peer331-p62-intake/intake-freeze.json',
      OWNER/'bfv-review-author-acceptance/selected-author-acceptance.md',
      OWNER/'gcv-review-author-acceptance/selected-author-acceptance.md',
      OWNER/'fcc-review-author-acceptance/selected-author-acceptance.md']
    for p in evidence:proof_evidence.append(identity(p))
    write_new(BASE/'metadata/source-object-verification.json',{
      'checked_utc':datetime.now(timezone.utc).isoformat(),'objects':objects,
      'source_count':len(objects),'authority_count':len(authorities),'differences':0,
      'personal_reading_evidence_identities':proof_evidence,
      'authority_full_bound_collections_reverified':False,
      'scope':'Only16 offered old body pins, exact membership in2 old authority manifests, and current6 personal-reading evidence identities. No old helper or mathematics execution.'})
    print(json.dumps({'source_count':len(objects),'authority_count':len(authorities),'exact_members':len(objects),'personal_reading_evidence':len(proof_evidence),'differences':0}))
def record_resumption():
    qpf=OWNER/'qpf-review-author-acceptance'
    freeze=check(qpf/'acceptance-freeze.json',{'sha256':'de854435808f30d2d4e9a4987b0d1a506ca20ea9d613e72b2d8c540289e5f806'})
    main=check(qpf/'selected-author-acceptance.md',{'sha256':'de792fadaf85e6eca80570182c4585ed8809d4d16f8297b639e9177f6f7072f6'})
    controls=[]
    for name in ('source-reading-and-roles.md','old-mathematical-scope.md','execution-and-contact.md'):
        p=BASE/name;b=p.read_bytes()
        bad=[i for i,c in enumerate(b) if c<32 and c not in (9,10)]
        if bad:raise RuntimeError(name+': unintended control bytes remain')
        controls.append({'identity':identity(p),'unintended_control_bytes':0})
    write_new(BASE/'metadata/qpf-resumption.json',{
      'recorded_utc':datetime.now(timezone.utc).isoformat(),'actor':'/root/selected_spin_route',
      'event':'Resumption after actual formal QPF author review acceptance, before LTS old-source preparation freeze',
      'QPF_acceptance_freeze':freeze,'QPF_acceptance_main':main,
      'QPF_own_reading_scope':'Actual complete review185/scope93/execution54/readback29/opening31; coverage1300/projection1968; full details in separate acceptance',
      'LTS_candidate_main_formulas_request_formation_freeze_opened':False,
      'current_prose_control_byte_checks':controls,
      'draft_text_recovery':'Two carriage-return rho strings and one backspace beta string in new unfrozen mathematical note were restored by a literal text substitution, without changing mathematics or old files',
      'LTS_verdict':None,'new_independent_votes':0})
    print(json.dumps({'recorded_utc':datetime.now(timezone.utc).isoformat(),'QPF_acceptance_freeze':freeze['sha256'],
      'prose_control_checks':len(controls),'unintended_control_bytes':0,'LTS_verdict':None}))
def freeze():
    target=BASE/'preparation-freeze.json'
    if target.exists():raise RuntimeError('preparation already frozen')
    for name in ('author-readback.md','metadata/qpf-resumption.json'):
        if not (BASE/name).is_file():raise RuntimeError('missing completed preparation object: '+name)
    verification=json.loads((BASE/'metadata/source-object-verification.json').read_text())
    if verification['differences']!=0:raise RuntimeError('unresolved source differences')
    external={}
    def add(p,pin=None):
        d=check(p,pin) if pin else identity(p)
        external[str(Path(p))]=d
    for r in verification['objects']:
        add(r['identity']['path'],r['identity'])
        add(r['authority_identity']['path'],r['authority_identity'])
    for r in verification['personal_reading_evidence_identities']:add(r['path'],r)
    original=OWNER.parent/'oct11-main-frontier-audit/next-actual-geometry-variance-gap/old-source-locators.json'
    add(original,{'sha256':'2248c2a8165e114ac4352bde4c417054d5bc56c50ea290dde62ba9157aabc0fa'})
    if original.read_bytes()!=(BASE/'old-source-locators.json').read_bytes():raise RuntimeError('offered old locator differs')
    qpf=OWNER/'qpf-review-author-acceptance'
    for name in ('acceptance-freeze.json','selected-author-acceptance.md','author-reading-and-execution.md','author-readback.md'):add(qpf/name)
    resumption=json.loads((BASE/'metadata/qpf-resumption.json').read_text())
    for key in ('QPF_acceptance_freeze','QPF_acceptance_main'):
        r=resumption[key];check(r['path'],r)
    resident=sorted(p for p in BASE.rglob('*') if p.is_file())
    bound=[]
    for p in resident:
        b=p.read_bytes()
        if p.suffix in ('.md','.py','.json') and any(c<32 and c not in (9,10) for c in b):raise RuntimeError('unintended control byte: '+str(p))
        d=identity(p);d['path']=str(p.relative_to(BASE));d['residency']='resident';bound.append(d)
    for p,d in sorted(external.items()):d['residency']='external';bound.append(d)
    doc={'frozen_utc':datetime.now(timezone.utc).isoformat(),'preparer':'/root/selected_spin_route',
      'prospective_author':'/root/main_frontier_audit',
      'stage':'Actual independent old-source preparation before any LTS new candidate handoff',
      'candidate_body_formulas_request_formation_freeze_opened':False,'verdict':None,'independent_votes':0,
      'original_problem':'OPEN','offered_source_count':16,
      'source_reading':'All16 exact old main/review/governing objects have complete personal reading; current whole CFK350, CCS289, BFV343 and governing30/18 plus explicitly retained same-person exact older full reading',
      'intervening_contact':'Actual QPF formal review author acceptance completed and frozen before this preparation resumed; disclosed in separate metadata and prose',
      'bound_objects':bound,'binding_count':len(bound),'resident_binding_count':len(resident),'external_binding_count':len(external),
      'resident_files_including_freeze':sorted([str(p.relative_to(BASE)) for p in resident]+[target.name]),
      'old_authority_full_collections_reverified':False,
      'execution':'Self-written metadata via uv and one literal new-prose text repair; no mathematical program, received helper execution, remote write or peer edit',
      'recoveries':'One known old-JSON-schema KeyError recovered before source verification output; three malformed escapes in a new unfrozen preparation note restored before its final readback',
      'immutable_history':'All previous author/source/review/preparation freezes remain unchanged; source verdicts and authorship are not transferred'}
    write_new(target,doc)
    print(json.dumps({'freeze':identity(target),'bindings':len(bound),'resident':len(resident),'external':len(external),'files':len(resident)+1},ensure_ascii=False))
def verify_freeze():
    p=BASE/'preparation-freeze.json';d=json.loads(p.read_text())
    for r in d['bound_objects']:
        q=Path(r['path']);q=q if q.is_absolute() else BASE/q
        check(q,r)
    actual={str(p.relative_to(BASE)) for p in BASE.rglob('*') if p.is_file()}
    if actual!=set(d['resident_files_including_freeze']):raise RuntimeError('preparation file set differs')
    if len(d['bound_objects'])!=d['binding_count']:raise RuntimeError('preparation binding count differs')
    print(json.dumps({'verified_utc':datetime.now(timezone.utc).isoformat(),'freeze':identity(p),
      'bindings':len(d['bound_objects']),'files':len(actual),'differences':0},ensure_ascii=False))
if __name__=='__main__':
    {'verify_sources':verify_sources,'resumption':record_resumption,'freeze':freeze,'verify-freeze':verify_freeze}[sys.argv[1]]()
