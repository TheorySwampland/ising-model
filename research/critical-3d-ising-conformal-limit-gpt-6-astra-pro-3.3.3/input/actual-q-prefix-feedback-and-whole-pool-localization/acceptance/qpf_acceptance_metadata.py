from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, re, sys

BASE=Path(__file__).resolve().parent
OWNER=BASE.parent
REVIEW=OWNER.parent/'oct11-source-response-route/qpf-review'
AUTHOR=OWNER/'next-actual-fk-feedback-comparison'
COPY=REVIEW/'candidate'
FIELDS=('bytes','LF','CR','final_LF','sha256','git_blob')
def ident_bytes(b):
    return {'bytes':len(b),'LF':b.count(b'\n'),'CR':b.count(b'\r'),'final_LF':b.endswith(b'\n'),
      'sha256':hashlib.sha256(b).hexdigest(),'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}
def identity(p):return {'path':str(Path(p)),**ident_bytes(Path(p).read_bytes())}
def check(p,pin):
    got=identity(p)
    for k in FIELDS:
        if k in pin and got[k]!=pin[k]:raise RuntimeError(str(p)+': '+k+' mismatch')
    return got
def eq_fields(a,b):
    for k in FIELDS:
        if k in a and k in b and a[k]!=b[k]:raise RuntimeError('identity field mismatch: '+k)
def read(p):return json.loads(Path(p).read_text())
def resolved(base,path):
    p=Path(path)
    return p if p.is_absolute() else base/p
def rows(doc):
    value=doc.get('bound_objects',doc.get('files'))
    if value is None:raise RuntimeError('unsupported old manifest schema')
    return value
def pointer(doc,ptr):
    x=doc
    for key in ptr.strip('/').split('/'):
        x=x[int(key)] if isinstance(x,list) else x[key]
    return x
def write_new(p,obj):
    p=Path(p)
    if p.exists():raise RuntimeError('existing output: '+str(p))
    p.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
def verify_members(fp,sha):
    fp=Path(fp);freeze=check(fp,{'sha256':sha});doc=read(fp)
    checked=[];resident=[]
    for r in rows(doc):
        p=resolved(fp.parent,r['path']);got=check(p,r)
        checked.append({'declared_path':r['path'],'actual_identity':got})
        if p.is_relative_to(fp.parent):resident.append(str(p.relative_to(fp.parent)))
    actual={str(p.relative_to(fp.parent)) for p in fp.parent.rglob('*') if p.is_file()}
    expected=set(resident)|{fp.name}
    if actual!=expected:raise RuntimeError(str(fp)+': bound fileset mismatch')
    return doc,{'freeze':freeze,'bindings':checked,'binding_count':len(checked),'resident_file_count':len(actual),'resident_files':sorted(actual),'differences':0}
def verify():
    rdoc,review_result=verify_members(REVIEW/'review-freeze.json','35faabd675ee8a1c492b55ec5f97d7b98485fb03876baa963c2840c6cd730a92')
    adoc,author_result=verify_members(AUTHOR/'qpf-freeze.json','9365a7fbf2d5fcc443e64dd1b84cf21dce2cd5599a008db9145720cf2e8c11ee')
    copies=[]
    for r in adoc['bound_objects']:
        if r['residency']=='resident':
            original=AUTHOR/r['path'];copied=COPY/r['path']
            check(copied,r)
            if original.read_bytes()!=copied.read_bytes():raise RuntimeError('candidate copy differs')
            copies.append(r['path'])
    check(COPY/'qpf-freeze.json',author_result['freeze'])
    expected=set(copies)|{'qpf-freeze.json'}
    actual={str(p.relative_to(COPY)) for p in COPY.rglob('*') if p.is_file()}
    if actual!=expected:raise RuntimeError('candidate copy fileset mismatch')
    if actual!=set(adoc['resident_files_including_freeze']):raise RuntimeError('declared author fileset differs')
    if set(review_result['resident_files'])!=set(rdoc['resident_relative_paths_including_freeze']):raise RuntimeError('declared review fileset differs')

    scope=read(REVIEW/'source-object-coverage.json');projection=read(REVIEW/'scope-readback-projection.json')
    header={k:v for k,v in scope.items() if k not in ('old_source_records','objects')}
    if header!=projection['full_nonrecord_header']:raise RuntimeError('scope nonrecord projection differs')
    old_omit=set(projection['exact_omissions']['old_source_records']);obj_omit=set(projection['exact_omissions']['objects'])
    if old_omit!={'identity','exact_preparation_copy','own_frozen_preparation_scope'}:raise RuntimeError('unexpected old-source omission')
    if obj_omit!={'identity','original_path','review_copy','author_residency','byte_check'}:raise RuntimeError('unexpected object omission')
    sources=[]
    for i,(r,p) in enumerate(zip(scope['old_source_records'],projection['source_records'])):
        expected={k:v for k,v in r.items() if k not in old_omit}
        expected['full_record_pointer']='/old_source_records/'+str(i)
        expected['own_preparation_scope_pointer']=r['own_frozen_preparation_scope']['json_pointer']
        if p!=expected:raise RuntimeError('source semantic projection differs: '+str(i))
        current=COPY/r['candidate_relative_path'];old=Path(r['exact_preparation_copy'])
        check(current,r['identity']);check(old,r['identity'])
        if current.read_bytes()!=old.read_bytes():raise RuntimeError('prepared/current source difference')
        source_scope=read(r['own_frozen_preparation_scope']['path'])
        prior=pointer(source_scope,r['own_frozen_preparation_scope']['json_pointer'])
        eq_fields(prior['identity'],r['identity'])
        if Path(prior['retained_copy'])!=old:raise RuntimeError('old personal source path differs')
        if prior['category']!=r['prior_category']:raise RuntimeError('prior category differs')
        sources.append({'index':i+1,'candidate_path':str(current),'prepared_path':str(old),
          'identity':identity(current),'scope_path':r['own_frozen_preparation_scope']['path'],
          'scope_pointer':r['own_frozen_preparation_scope']['json_pointer'],'exact_source_and_scope_equal':True})
    if len(sources)!=35 or len(projection['source_records'])!=35:raise RuntimeError('source count differs')

    object_checks=[]
    intake=read(REVIEW/'candidate-intake.json')
    for i,(r,p) in enumerate(zip(scope['objects'],projection['object_records'])):
        expected={k:v for k,v in r.items() if k not in obj_omit}
        if i<109:
            ar=adoc['bound_objects'][i];binding_path=ar['path'];original=resolved(AUTHOR,binding_path)
            ir=intake['objects'][i]
            if ir['author_record']!=ar or Path(ir['original_path'])!=original:raise RuntimeError('intake original binding differs')
            eq_fields(ir['actual'],r['identity'])
        else:binding_path='qpf-freeze.json';original=AUTHOR/binding_path
        expected['binding_path']=binding_path;expected['full_record_pointer']='/objects/'+str(i)
        if p!=expected:raise RuntimeError('object semantic projection differs: '+str(i))
        if Path(r['original_path'])!=original:raise RuntimeError('scope original path differs')
        check(original,r['identity'])
        if r.get('review_copy'):check(r['review_copy'],r['identity'])
        object_checks.append({'index':i+1,'binding_path':binding_path,'original_path':str(original),
          'review_copy':r.get('review_copy'),'identity':r['identity'],'semantic_projection_equal':True})
    if len(object_checks)!=110 or len(projection['object_records'])!=110:raise RuntimeError('object count differs')
    for r in intake['own_preparation_source_matches']:
        check(r['own_preparation_copy'],r['identity']);check(r['candidate_copy'],r['identity'])
        if Path(r['own_preparation_copy']).read_bytes()!=Path(r['candidate_copy']).read_bytes():raise RuntimeError('intake source copy differs')

    direct=read(REVIEW/'direct-source-verification.json');gets=[]
    for r in direct['saved_GET_body_checks']:
        wrapper=read(COPY/r['evidence']);payload=wrapper['structuredContent']
        if payload['encoding'] not in ('utf-8','utf8'):raise RuntimeError('unexpected source encoding')
        b=payload['content'].encode('utf-8');got=ident_bytes(b)
        eq_fields(got,r['identity']);check(COPY/r['copy'],r['identity'])
        if b!=(COPY/r['copy']).read_bytes() or got['git_blob']!=payload['sha'] or payload['sha']!=r['returned_blob']:raise RuntimeError('saved GET body/blob differs')
        if payload['display_url']!=r['display_url']:raise RuntimeError('saved GET display URL differs')
        gets.append({'copy':r['copy'],'wrapper':r['evidence'],'identity':got,'returned_blob':payload['sha'],'equal':True})
    authorities=[]
    for r in direct['authority_identity_checks']:authorities.append(check(r['path'],r['identity']))
    members=[]
    for r in direct['old_direct_member_checks']:
        fp=Path(r['authority_freeze']);d=read(fp);member=resolved(fp.parent,r['actual_member']['path'])
        if member!=Path(r['original']):raise RuntimeError('direct original member path differs')
        found=[a for a in d[r['actual_member_key']] if resolved(fp.parent,a['path'])==member]
        if found!=[r['actual_member']]:raise RuntimeError('exact old member differs')
        check(member,r['actual_member']);check(COPY/r['copy'],r['identity'])
        if member.read_bytes()!=(COPY/r['copy']).read_bytes():raise RuntimeError('old source copy differs')
        members.append({'copy':r['copy'],'original':r['original'],'authority':str(fp),'exact_member_and_copy_equal':True})

    final=read(REVIEW/'final-state-verification.json');prep=Path(final['own_preparation_freeze']['path'])
    check(prep,final['own_preparation_freeze']);prep_doc=read(prep);prep_members=[]
    for r in final['direct_own_preparation_members']:
        p=Path(r['path']);check(p,r['identity'])
        found=[a for a in rows(prep_doc) if resolved(prep.parent,a['path'])==p]
        if len(found)!=1:raise RuntimeError('preparation exact member count')
        check(p,found[0]);prep_members.append(identity(p))
    wpv=read(REVIEW/'wpv-locator-verification.json');wpv_doc=read(wpv['original_path'])
    check(wpv['original_path'],wpv['identity']);wpv_records=[]
    for r in wpv['selected_records']:
        original=pointer(wpv_doc,r['original_json_pointer'])
        selected={k:original[k] for k in r['selected_fields']}
        if selected!=r['selected_fields']:raise RuntimeError('WPV locator fields differ')
        wpv_records.append({'pointer':r['original_json_pointer'],'selected_fields':selected,'equal':True})

    coverage=read(REVIEW/'formula-and-request-coverage.json')
    main=(AUTHOR/'actual-q-prefix-feedback-and-whole-pool-localization.md').read_text().splitlines()
    observed=[]
    for row in coverage['formulas']:
        if '\\tag{'+row['tag']+'}' not in main[row['tag_LF']-1]:raise RuntimeError('formula label locator differs')
        lo,hi=row['display_LF']
        if main[lo-1].strip()!='\\[' or main[hi-1].strip()!='\\]':raise RuntimeError('formula display endpoints differ')
        observed.append(row['tag'])
    actual_tags=re.findall(r'\\tag\{(QPF\d+)\}', '\n'.join(main))
    if observed!=actual_tags or observed!=adoc['main_tags']:raise RuntimeError('complete formula inventory differs')
    next_line=1
    for row in coverage['continuous_text_blocks']:
        lo,hi=row['main_LF']
        if lo!=next_line or hi<lo:raise RuntimeError('noncontiguous body coverage')
        next_line=hi+1
    if next_line!=len(main)+1:raise RuntimeError('body coverage missing end')
    request=(AUTHOR/'complete-independent-review-request.md').read_text().splitlines()
    for row in coverage['request_groups']:
        text=re.sub(r'^\d+\.\s+','',request[row['request_LF']-1])
        if text!=row['verbatim_request']:raise RuntimeError('request text differs')
    if [len(gets),len(members),len(authorities),len(prep_members),len(wpv_records)]!=[20,19,5,7,14]:raise RuntimeError('direct source check counts differ')
    result={'checked_utc':datetime.now(timezone.utc).isoformat(),'checker':'/root/selected_spin_route',
      'review':review_result,'author':author_result,'resident_candidate_copy_relations':copies,
      'candidate_freeze_copy_equal':True,'copy_files':sorted(actual),'sources':sources,'object_projection_checks':object_checks,
      'projection_nonrecord_and_every_semantic_field_equal':True,'saved_GET_checks':gets,'old_direct_members':members,
      'old_authority_identities':authorities,'preparation_freeze':identity(prep),'preparation_members':prep_members,
      'WPV_selected_locator_fields':wpv_records,'coverage_counts':{'formulas':len(observed),'contiguous_blocks':len(coverage['continuous_text_blocks']),'requests':len(coverage['request_groups']),'main_LF':len(main)},
      'differences':0,'old_whole_ancestor_packages_reverified':False,
      'tree_to_commit_ancestry_reconstructed_here':False,
      'execution':'Self-written metadata only through uv; no received helper or mathematical computation.'}
    write_new(BASE/'metadata/author-verification.json',result)
    print(json.dumps({'checked_utc':result['checked_utc'],'review_bindings':review_result['binding_count'],'review_files':review_result['resident_file_count'],
      'author_bindings':author_result['binding_count'],'author_files':author_result['resident_file_count'],'candidate_copies':len(copies),
      'source_relations':len(sources),'semantic_object_records':len(object_checks),'saved_GETs':len(gets),'old_members':len(members),
      'old_authorities':len(authorities),'preparation_members':len(prep_members),'WPV_locators':len(wpv_records),
      'coverage':result['coverage_counts'],'differences':0}))
def freeze():
    target=BASE/'acceptance-freeze.json'
    if target.exists():raise RuntimeError('acceptance already frozen')
    verification=read(BASE/'metadata/author-verification.json')
    if verification['differences']!=0:raise RuntimeError('unresolved verification difference')
    external=[REVIEW/name for name in (
      'review-freeze.json','complete-independent-review.md','source-reading-and-scope.md',
      'execution-and-contact.md','final-readback.md','opening-contact.json',
      'formula-and-request-coverage.json','scope-readback-projection.json',
      'source-object-coverage.json','candidate-intake.json','direct-source-verification.json',
      'final-state-verification.json','wpv-locator-verification.json')]
    external += [AUTHOR/name for name in (
      'qpf-freeze.json','actual-q-prefix-feedback-and-whole-pool-localization.md',
      'source-reading-and-contributions.md','complete-independent-review-request.md',
      'sources/fcc-main.md','sources/ppd-main.md','pre-b17-formation.md','pre-b17-formation-freeze.json')]
    p62=OWNER/'next-peer331-p62-intake'
    external += [p62/name for name in (
      'intake-freeze.json','source-identities.json','source-reading-and-role-ledger.md','author-readback.md')]
    external += [Path(verification['preparation_freeze']['path']),
      Path(verification['sources'][0]['scope_path']),
      OWNER/'next-whole-pool-colored-variance/source-manifest.json']
    if len(set(external))!=len(external):raise RuntimeError('duplicate external binding')
    for section in ('review','author'):
        check(verification[section]['freeze']['path'],verification[section]['freeze'])
    check(p62/'intake-freeze.json',{'sha256':'a54eab5126552f611a9e6c26fff95576875a320c86cd3933c095f0a7f75a41c7'})
    resident=sorted(p for p in BASE.rglob('*') if p.is_file())
    if not (BASE/'author-readback.md').is_file():raise RuntimeError('author readback not yet written')
    bound=[]
    for p in resident:
        d=identity(p);d['path']=str(p.relative_to(BASE));d['residency']='resident';bound.append(d)
    for p in external:
        d=identity(p);d['residency']='external';bound.append(d)
    doc={'frozen_utc':datetime.now(timezone.utc).isoformat(),
      'actor':'/root/selected_spin_route','role':'QPF proof author, not independent reviewer',
      'status':'Author accepts delivered complete scoped PASS with nonblocking N1 clarification; no manuscript amendment',
      'existing_independent_QPF_vote_count':1,'independent_reviewer':'/root/source_response_route',
      'new_independent_votes':0,'mandatory_revisions':0,'blockers':0,'unresolved_objections':0,'candidate_repairs':0,
      'original_problem':'OPEN','bound_objects':bound,'binding_count':len(bound),
      'resident_binding_count':len(resident),'external_binding_count':len(external),
      'resident_files_including_freeze':sorted([str(p.relative_to(BASE)) for p in resident]+[target.name]),
      'actual_verification':{'checked_utc':verification['checked_utc'],'review_bindings':136,'review_files':103,
        'author_bindings':109,'author_files':85,'differences':0},
      'scope':'Exact author reception, current complete semantic review reading and explicitly retained same-person old reading; no new proof or inherited vote',
      'immutable_history':'Original QPF, preparation, review, old sources and earlier pending/formation states are unchanged',
      'execution':'Only self-written metadata via uv; no mathematical program, received helper, remote write or peer edit'}
    write_new(target,doc)
    print(json.dumps({'freeze':identity(target),'binding_count':len(bound),'resident_bindings':len(resident),
      'external_bindings':len(external),'resident_files':len(resident)+1},ensure_ascii=False))
def verify_freeze():
    p=BASE/'acceptance-freeze.json';d=read(p)
    for r in d['bound_objects']:check(resolved(BASE,r['path']),r)
    actual={str(p.relative_to(BASE)) for p in BASE.rglob('*') if p.is_file()}
    if actual!=set(d['resident_files_including_freeze']):raise RuntimeError('new acceptance fileset changed')
    if len(d['bound_objects'])!=d['binding_count']:raise RuntimeError('binding count differs')
    print(json.dumps({'verified_utc':datetime.now(timezone.utc).isoformat(),'freeze':identity(p),
      'binding_count':len(d['bound_objects']),'resident_files':len(actual),'differences':0},ensure_ascii=False))
if __name__=='__main__':
    {'verify':verify,'freeze':freeze,'verify-freeze':verify_freeze}[sys.argv[1]]()
