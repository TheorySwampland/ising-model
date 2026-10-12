from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, re, sys

BASE=Path(__file__).resolve().parent
OWNER=BASE.parent
AUTHOR=OWNER.parent/'oct11-main-frontier-audit/next-actual-geometry-variance-gap'
PREP=OWNER/'lts-review-preparation'
COPY=BASE/'candidate'
FIELDS=('bytes','LF','CR','final_LF','sha256','git_blob')
def identity(p):
    p=Path(p);b=p.read_bytes()
    return {'path':str(p),'bytes':len(b),'LF':b.count(b'\n'),'CR':b.count(b'\r'),
      'final_LF':b.endswith(b'\n'),'sha256':hashlib.sha256(b).hexdigest(),
      'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}
def check(p,pin):
    got=identity(p)
    for k in FIELDS:
        if k in pin and pin[k]!=got[k]:raise RuntimeError(str(p)+': '+k+' differs')
    return got
def read(p):return json.loads(Path(p).read_text())
def write_new(p,obj):
    p=Path(p)
    if p.exists():raise RuntimeError('refusing existing output: '+str(p))
    p.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
def path_at(base,s):
    p=Path(s);return p if p.is_absolute() else base/p
def member_rows(d):
    r=d.get('bound_objects',d.get('files'))
    if r is None:raise RuntimeError('unrecognized existing manifest schema')
    return r
def exact_member(fp,p,pin):
    fp=Path(fp);p=Path(p);d=read(fp)
    matches=[r for r in member_rows(d) if path_at(fp.parent,r['path'])==p]
    if len(matches)!=1:raise RuntimeError('exact member count differs: '+str(p))
    check(p,matches[0]);check(p,pin)
    return {'authority':identity(fp),'member':matches[0],'actual':identity(p),'differences':0}
def verify_bundle(fp,sha,count):
    fp=Path(fp);f=check(fp,{'sha256':sha});d=read(fp)
    entries=member_rows(d)
    if len(entries)!=count:raise RuntimeError('bundle count differs')
    records=[];resident=[]
    for i,r in enumerate(entries):
        p=path_at(fp.parent,r['path']);got=check(p,r)
        records.append({'index':i+1,'declared':r,'actual':got})
        if r.get('residency')=='resident':resident.append(str(p.relative_to(fp.parent)))
    actual={str(p.relative_to(fp.parent)) for p in fp.parent.rglob('*') if p.is_file()}
    if actual!=set(resident)|{fp.name}:raise RuntimeError('actual bundle file set differs')
    if actual!=set(d['resident_files_including_freeze']):raise RuntimeError('declared bundle file set differs')
    return d,{'freeze':f,'binding_count':len(entries),'records':records,'resident_files':sorted(actual),'file_count':len(actual),'differences':0}
def intake():
    if COPY.exists():raise RuntimeError('candidate copy directory already exists')
    author,author_result=verify_bundle(AUTHOR/'lts-freeze.json','bbf4198a1572ebd7f7010e81ea5ba2b0d9ae63a1c655861abd4081333a66aeb5',40)
    prep,prep_result=verify_bundle(PREP/'preparation-freeze.json','771f37a0729325fa1ce89215e5e37f575f59e5bc86cd831ee823b88b36f64c9e',39)
    COPY.mkdir();copies=[]
    for r in author['bound_objects']:
        if r['residency']!='resident':continue
        p=Path(r['path']);rel=p.relative_to(AUTHOR);q=COPY/rel
        q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes(p.read_bytes());check(q,r)
        copies.append({'original':str(p),'copy':str(q),'identity':identity(q),'exact_bytes_equal':p.read_bytes()==q.read_bytes()})
    f=AUTHOR/'lts-freeze.json';(COPY/f.name).write_bytes(f.read_bytes())
    check(COPY/f.name,author_result['freeze'])
    copied_set={str(p.relative_to(COPY)) for p in COPY.rglob('*') if p.is_file()}
    if copied_set!=set(author['resident_files_including_freeze']):raise RuntimeError('copied file set differs')
    source=read(COPY/'source-identity-and-reuse.json')
    prepared=read(PREP/'metadata/source-object-verification.json')
    prep_by_path={r['identity']['path']:r for r in prepared['objects']}
    source_relations=[]
    for i,r in enumerate(source['source_records']):
        p=Path(r['absolute_path']);check(p,r['identity']);old=prep_by_path[str(p)]
        check(p,old['identity'])
        guard=r['selected_member_guard'];fp=Path(guard['freeze']);gp=path_at(fp.parent,guard['member_path'])
        if gp!=p:raise RuntimeError('source guard path differs')
        member=exact_member(fp,p,r['identity'])
        source_relations.append({'index':i+1,'label':r['label'],'path':str(p),'identity':identity(p),
          'author_record_pointer':'/source_records/'+str(i),'prepared_identity':old['identity'],
          'member':member,'author_adoption_scope':r['current_adoption_scope'],
          'reviewer_reading':'Own exact complete old reading frozen before candidate; do not inherit author reading',
          'differences':0})
    if len(source_relations)!=16:raise RuntimeError('source count differs')
    aliases=[]
    for r in source['actual_read_aliases']:
        p=Path(r['actual_current_full_read_path']);q=Path(r['canonical_bound_path'])
        check(p,r['identity']);check(q,r['identity'])
        if p.read_bytes()!=q.read_bytes():raise RuntimeError('old alias bytes differ')
        aliases.append({'alias':str(p),'canonical':str(q),'identity':identity(p),'differences':0})
    evidence=[]
    for r in source['reading_evidence_objects']:
        g=r['selected_member_guard'];p=Path(r['path']);fp=Path(g['freeze'])
        if path_at(fp.parent,g['member_path'])!=p:raise RuntimeError('evidence member path differs')
        evidence.append(exact_member(fp,p,r['identity']))
    old_freezes=[]
    for name,r in source['selected_old_freeze_identities'].items():old_freezes.append({'name':name,'identity':check(r['path'],r['identity'])})
    check(source['fixed_locator_metadata']['path'],source['fixed_locator_metadata']['identity'])
    loc=read(COPY/'old-source-locators.json');prep_loc=PREP/'old-source-locators.json'
    if (COPY/'old-source-locators.json').read_bytes()!=prep_loc.read_bytes():raise RuntimeError('candidate old locator differs from prepared offer')
    if [r['absolute_readonly_path'] for r in loc['objects']]!=[r['absolute_path'] for r in source['source_records']]:raise RuntimeError('source locator order differs')
    main=(COPY/'local-thermal-scores-and-the-original-colored-variance-gap.md').read_text()
    tags=re.findall(r'\\tag\{(LTS\d+)\}',main)
    if tags!=author['complete_formula_labels'] or tags!=['LTS'+str(i) for i in range(1,30)]:raise RuntimeError('formula labels differ')
    requests=re.findall(r'^([0-9]+)\. ',(COPY/'complete-independent-review-request.md').read_text(),re.M)
    if requests!=[str(i) for i in range(1,11)]:raise RuntimeError('request groups differ')
    result={'checked_utc':datetime.now(timezone.utc).isoformat(),'reviewer':'/root/selected_spin_route',
      'author_bundle':author_result,'own_preparation_bundle':prep_result,'candidate_copies':copies,
      'copied_author_freeze':identity(COPY/'lts-freeze.json'),'copied_files':sorted(copied_set),
      'source_relations':source_relations,'old_aliases':aliases,'selected_author_reading_evidence':evidence,
      'old_freeze_identities':old_freezes,'fixed_locator_identity':identity(source['fixed_locator_metadata']['path']),
      'candidate_old_locator_exactly_equals_own_preparation':True,'formula_labels':tags,'request_groups':requests,
      'differences':0,'verdict':None,'received_helper_execution':0,'mathematical_programs':0,
      'semantic_reading_not_inferred_from_checks':True,'whole_old_ancestor_collections_reverified':False}
    write_new(BASE/'metadata/candidate-intake.json',result)
    print(json.dumps({'checked_utc':result['checked_utc'],'author_bindings':40,'author_files':16,'own_prep_bindings':39,
      'own_prep_files':11,'body_copies':len(copies),'copy_files':len(copied_set),'sources':len(source_relations),
      'aliases':len(aliases),'selected_evidence_members':len(evidence),'old_freeze_ids':len(old_freezes),
      'formulas':len(tags),'requests':len(requests),'differences':0}))
def source_history():
    source=read(COPY/'source-identity-and-reuse.json')
    gcv=read(source['reading_evidence_objects'][0]['path'])
    fcc=read(source['reading_evidence_objects'][1]['path'])
    checked=[]
    for i,r in enumerate(source['source_records']):
        old=r['same_actor_prior_reading_record']
        if old is None:
            checked.append({'index':i+1,'label':r['label'],'prior_projection':None,
              'scope':'No previous reading projection claimed here; exact old complete review identity bound independently'})
            continue
        if 'object' in old:
            matches=[(k,a) for k,a in enumerate(gcv['candidate_objects']) if a['object']==old['object']]
            if len(matches)!=1:raise RuntimeError('GCV prior reading object count differs')
            k,original=matches[0];pointer='/candidate_objects/'+str(k)
            evidence=source['reading_evidence_objects'][0]['path']
        else:
            matches=[(k,a) for k,a in enumerate(fcc['received_records']) if a['received_copy']==old['received_copy']]
            if len(matches)!=1:raise RuntimeError('FCC prior reading object count differs')
            k,original=matches[0];pointer='/received_records/'+str(k)
            evidence=source['reading_evidence_objects'][1]['path']
        projected={key:original[key] for key in old}
        if projected!=old:raise RuntimeError('prior reading semantic projection differs: '+r['label'])
        checked.append({'index':i+1,'label':r['label'],'evidence':evidence,'exact_old_record_pointer':pointer,
          'prior_projection':projected,'identity_only_is_not_reading':True,'differences':0})
    resume=read(COPY/'resume-after-acw-author-acceptance.json')
    pause=read(COPY/'pause-for-acw-author-response.json')
    for key in ('old_geometry_notes_unchanged','immutable_pause_record_unchanged','completed_ACW_author_acceptance'):
        r=resume[key];check(r['path'],r)
    check(pause['current_geometry_draft']['path'],pause['current_geometry_draft'])
    acw=Path(resume['completed_ACW_author_acceptance']['path'])
    pause_original=Path(resume['immutable_pause_record_unchanged']['path'])
    pause_member=exact_member(acw,pause_original,resume['immutable_pause_record_unchanged'])
    candidate=read(COPY/'lts-freeze.json');pre=read(COPY/'prefreeze-verification.json')
    bypath={r['path']:r for r in candidate['bound_objects']}
    for r in pre['all_direct_objects']:
        if bypath.get(r['path'])!=r:raise RuntimeError('author prefreeze/direct final binding differs')
        check(r['path'],r)
    if len(pre['all_direct_objects'])!=38:raise RuntimeError('author prefreeze object count differs')
    readback=read(PREP/'metadata/qpf-resumption.json')
    result={'checked_utc':datetime.now(timezone.utc).isoformat(),'reviewer':'/root/selected_spin_route',
      'author_old_reading_projection_records':checked,'record_count':len(checked),
      'actual_nonnull_projection_count':sum(r['prior_projection'] is not None for r in checked),
      'ACW_pause_exact_member':pause_member,'author_prefreeze_to_final_direct_bindings':38,
      'old_formation_note_and_pause_remain_identical':True,
      'own_preparation_QPF_interruption_disclosure':readback['QPF_acceptance_freeze'],
      'scope':'Exact selected old reading fields and direct chronology; not inherited cognitive reading or reexecution of old complete packages',
      'differences':0,'mathematical_programs':0,'received_helper_execution':0}
    write_new(BASE/'metadata/source-history-verification.json',result)
    print(json.dumps({'checked_utc':result['checked_utc'],'source_scope_records':len(checked),
      'exact_prior_projections':result['actual_nonnull_projection_count'],'ACW_pause_member':1,
      'prefreeze_final_members':38,'differences':0}))
def coverage():
    notes=read(BASE/'review-coverage-notes.json')
    mp=COPY/'local-thermal-scores-and-the-original-colored-variance-gap.md'
    main=mp.read_text().splitlines();formulas=[]
    for i,line in enumerate(main):
        match=re.search(r'\\tag\{(LTS\d+)\}',line)
        if not match:continue
        tag=match.group(1);lo=i;hi=i
        while lo>=0 and main[lo].strip()!=r'\[':lo-=1
        while hi<len(main) and main[hi].strip()!=r'\]':hi+=1
        if lo<0 or hi>=len(main):raise RuntimeError('formula delimiters missing')
        formulas.append({'tag':tag,'tag_LF':i+1,'display_LF':[lo+1,hi+1],
          'exact_display':'\n'.join(main[lo:hi+1]),'reviewer_analytic_check':notes['formula_notes'][tag],
          'status':'Analytically verified in the complete scoped review; no independent per-formula vote'})
    if [r['tag'] for r in formulas]!=list(notes['formula_notes']):raise RuntimeError('formula notes do not cover exact ordered inventory')
    starts=[0]+[i for i,line in enumerate(main) if line.startswith('## ')]
    if len(starts)!=len(notes['continuous_section_notes']):raise RuntimeError('continuous section note count differs')
    sections=[]
    for i,start in enumerate(starts):
        end=starts[i+1] if i+1<len(starts) else len(main)
        sections.append({'section':i,'main_LF':[start+1,end],
          'heading':main[start],'complete_current_text_read':True,
          'all_unnumbered_text_included':True,'reviewer_analytic_check':notes['continuous_section_notes'][i]})
    unnumbered=[]
    for r in notes['unnumbered_proof_checks']:
        unnumbered.append({**r,'containing_complete_section_LF':sections[r['section']]['main_LF'],
          'locator_scope':'Containing section, not a claimed minimal paragraph range','status':'Analytically verified'})
    rp=COPY/'complete-independent-review-request.md';requests=[]
    for i,line in enumerate(rp.read_text().splitlines()):
        match=re.match(r'([0-9]+)\. (.*)',line)
        if not match:continue
        num=int(match.group(1));requests.append({'group':num,'request_LF':i+1,'verbatim_request':match.group(2),
          'reviewer_response':notes['request_notes'][num-1],'mandatory_changes':0,'blockers':0})
    if [r['group'] for r in requests]!=list(range(1,11)):raise RuntimeError('complete ten request inventory differs')
    d={'compiled_utc':datetime.now(timezone.utc).isoformat(),'reviewer':'/root/selected_spin_route',
      'candidate_main':identity(mp),'candidate_request':identity(rp),'reviewer_notes':identity(BASE/'review-coverage-notes.json'),
      'formulas':formulas,'continuous_main_sections':sections,'unnumbered_proof_checks':unnumbered,
      'request_groups':requests,'counts':{'formulas':len(formulas),'continuous_sections':len(sections),
        'unnumbered_checks':len(unnumbered),'requests':len(requests),'complete_main_LF':len(main)},
      'original_problem':'OPEN','method':'Manual analytic notes and exact textual locators; no mathematical computation'}
    write_new(BASE/'formula-and-request-coverage.json',d)
    print(json.dumps(d['counts']))
def object_scope():
    d=read(COPY/'lts-freeze.json');sources=read(COPY/'source-identity-and-reuse.json')
    source_map={r['absolute_path']:r for r in sources['source_records']}
    current_lengths={'opening-contact.json':21,'exploration-notes.md':161,'pause-for-acw-author-response.json':18,
      'resume-after-acw-author-acceptance.json':37,'local-thermal-scores-and-the-original-colored-variance-gap.md':275,
      'source-identity-and-reuse.json':939,'source-reading-and-contributions.md':58,
      'complete-independent-review-request.md':23,'author-analytic-readback.md':24,
      'execution-and-contact.md':41,'prefreeze-verification.json':606,'final-readback.md':15}
    records=[]
    for i,r in enumerate(d['bound_objects']):
        p=Path(r['path']);name=p.name
        if r['residency']=='resident':
            copy=COPY/p.relative_to(AUTHOR)
            if name in current_lengths:
                scope={'category':'complete current text','current_whole_body_read':True,
                  'current_LF':[[1,current_lengths[name]]],
                  'semantic_scope':'Entire actual text including mathematics or all provenance/role/execution fields, according to object kind'}
            elif name=='old-source-locators.json':
                scope={'category':'exact own pre-handoff complete locator reading reused','current_whole_body_read':False,
                  'prior_complete_LF':290,'semantic_scope':'Same bytes as the pure locator personally read fully before candidate handoff; no new formula or verdict in that locator'}
            else:
                if name not in ('build_source_records.py','freeze_lts.py'):raise RuntimeError('unclassified resident object')
                scope={'category':'inert author metadata helper','current_whole_body_read':False,
                  'semantic_scope':'Byte identity and bundle membership only; no proof or validation assertion adopted from code; never executed, imported or sourced'}
            copy_path=str(copy)
        elif str(p) in source_map:
            old=source_map[str(p)]
            scope={'category':'exact personally prepared old full source/review/governing object','current_whole_body_read':False,
              'prior_complete_LF':r['LF'],'own_preparation_frozen_before_candidate':True,
              'author_reported_adoption_scope':old['current_adoption_scope'],
              'semantic_scope':'Own complete reading retained at exact identity as declared in preparation; author and old reviewers reading are not inherited'}
            copy_path=None
        elif str(p) in {x['actual_current_full_read_path'] for x in sources['actual_read_aliases']}:
            scope={'category':'exact old source alias','current_whole_body_read':False,
              'semantic_scope':'Exact byte comparison with personally prepared complete canonical source; no second reading counted for the alias'};copy_path=None
        elif name=='acceptance-freeze.json':
            scope={'category':'separate ACW chronology','current_whole_body_read':False,
              'semantic_scope':'Identity, schema and exact bound pause member checked; no whole ACW acceptance or mathematical review reread claimed here'};copy_path=None
        elif name=='review-freeze.json':
            scope={'category':'old source authority identity','current_whole_body_read':False,
              'semantic_scope':'Pinned identity and relevant source/evidence members checked; no whole old bound collection reexecution'};copy_path=None
        elif name in ('source-and-object-coverage.json','source-object-coverage.json'):
            scope={'category':'selected old author reading evidence','current_whole_body_read':False,
              'semantic_scope':'Schema inspected; exact selected prior reading projections read in current939-LF source ledger and independently compared to original fields; no whole raw old ledger reading or cognitive inheritance'};copy_path=None
        elif name=='old-source-locators.json':
            scope={'category':'old fixed locator metadata','current_whole_body_read':False,
              'semantic_scope':'Exact identity and current inherited locator fields checked/read; no new primary retrieval or whole old locator reread in this review'};copy_path=None
        else:raise RuntimeError('unclassified external object '+str(p))
        records.append({'index':i+1,'author_binding_pointer':'/bound_objects/'+str(i),'original_path':str(p),
          'review_copy':copy_path,'identity':{k:r[k] for k in FIELDS},'author_residency':r['residency'],
          **scope,'received_helper_execution_import_source':0,'new_ancestor_votes':0})
    records.append({'index':41,'original_path':str(AUTHOR/'lts-freeze.json'),'review_copy':str(COPY/'lts-freeze.json'),
      'identity':identity(COPY/'lts-freeze.json'),'category':'complete current author freeze','current_whole_body_read':True,
      'current_LF':[[1,536]],'semantic_scope':'All header/status/source/formation/execution fields and all40 binding records read; all exact members independently verified'})
    result={'compiled_utc':datetime.now(timezone.utc).isoformat(),'reviewer':'/root/selected_spin_route',
      'own_preparation_freeze':identity(PREP/'preparation-freeze.json'),
      'candidate_freeze':identity(COPY/'lts-freeze.json'),'records':records,'record_count':len(records),
      'mathematical_reading_is_not_inferred_from_bytes':True,'author_reading_is_not_reviewer_reading':True,
      'old_votes_not_transferred':True,'current_received_helper_execution':0,'mathematical_programs':0,
      'original_problem':'OPEN'}
    write_new(BASE/'source-and-object-scope.json',result)
    print(json.dumps({'scope_records':len(records),'author_payload_records':40,'source_records':16,'helpers_inert':2}))
def intake_projection():
    d=read(BASE/'metadata/candidate-intake.json')
    def projected_bundle(b):
        return {'freeze':b['freeze'],'binding_count':b['binding_count'],
          'records':[{'index':r['index'],'path':r['actual']['path'],
            'declared_nonidentity_fields':{k:v for k,v in r['declared'].items() if k not in FIELDS and k!='path'},
            'actual_identity':{k:r['actual'][k] for k in FIELDS},
            'declared_identity_equals_actual':all(r['declared'].get(k,r['actual'][k])==r['actual'][k] for k in FIELDS)}
            for r in b['records']],
          'resident_files':b['resident_files'],'file_count':b['file_count'],'differences':b['differences']}
    out={k:v for k,v in d.items() if k not in ('author_bundle','own_preparation_bundle','candidate_copies','source_relations')}
    out['author_bundle']=projected_bundle(d['author_bundle'])
    out['own_preparation_bundle']=projected_bundle(d['own_preparation_bundle'])
    out['candidate_copies']=[{'original':r['original'],'copy':r['copy'],'identity':r['identity'],
      'exact_bytes_equal':r['exact_bytes_equal']} for r in d['candidate_copies']]
    out['source_relations']=[{'index':r['index'],'label':r['label'],'path':r['path'],
      'identity':r['identity'],'prepared_identity_equals_actual':all(r['prepared_identity'][k]==r['identity'][k] for k in FIELDS),
      'author_record_pointer':r['author_record_pointer'],'member':r['member'],
      'author_adoption_scope':r['author_adoption_scope'],'reviewer_reading':r['reviewer_reading'],
      'differences':r['differences']} for r in d['source_relations']]
    out['projection_scope']='All intake semantic/relationship fields; repeated identity dictionaries collapsed only where exact equality is explicitly recorded. Not a claim that raw3217LF were displayed.'
    write_new(BASE/'metadata/intake-reading-projection.json',out)
    print(json.dumps({'author_rows':len(out['author_bundle']['records']),
      'preparation_rows':len(out['own_preparation_bundle']['records']),
      'copy_rows':len(out['candidate_copies']),'source_rows':len(out['source_relations']),
      'projection':identity(BASE/'metadata/intake-reading-projection.json')}))
def final_verify():
    author,ar=verify_bundle(AUTHOR/'lts-freeze.json','bbf4198a1572ebd7f7010e81ea5ba2b0d9ae63a1c655861abd4081333a66aeb5',40)
    prep,pr=verify_bundle(PREP/'preparation-freeze.json','771f37a0729325fa1ce89215e5e37f575f59e5bc86cd831ee823b88b36f64c9e',39)
    initial=read(BASE/'metadata/candidate-intake.json');hist=read(BASE/'metadata/source-history-verification.json')
    if ar!=initial['author_bundle'] or pr!=initial['own_preparation_bundle']:
        raise RuntimeError('original candidate/preparation changed since independent intake')
    for r in initial['candidate_copies']:
        check(r['copy'],r['identity']);check(r['original'],r['identity'])
        if Path(r['copy']).read_bytes()!=Path(r['original']).read_bytes():raise RuntimeError('copied payload differs')
    check(COPY/'lts-freeze.json',initial['copied_author_freeze'])
    actual_copy={str(p.relative_to(COPY)) for p in COPY.rglob('*') if p.is_file()}
    if actual_copy!=set(initial['copied_files']):raise RuntimeError('copy file set differs')
    for r in initial['source_relations']:
        check(r['path'],r['identity']);check(r['path'],r['prepared_identity'])
        fresh=exact_member(r['member']['authority']['path'],r['path'],r['identity'])
        if fresh!=r['member']:raise RuntimeError('source authority/member relation changed')
    for r in initial['old_aliases']:
        check(r['alias'],r['identity']);check(r['canonical'],r['identity'])
        if Path(r['alias']).read_bytes()!=Path(r['canonical']).read_bytes():raise RuntimeError('source alias changed')
    for r in initial['selected_author_reading_evidence']:
        fresh=exact_member(r['authority']['path'],r['actual']['path'],r['actual'])
        if fresh!=r:raise RuntimeError('selected reading evidence member changed')
    for r in initial['old_freeze_identities']:check(r['identity']['path'],r['identity'])
    check(initial['fixed_locator_identity']['path'],initial['fixed_locator_identity'])
    for r in hist['author_old_reading_projection_records']:
        if r['prior_projection'] is None:continue
        obj=read(r['evidence'])
        for key in r['exact_old_record_pointer'].strip('/').split('/'):
            obj=obj[int(key)] if isinstance(obj,list) else obj[key]
        if {k:obj[k] for k in r['prior_projection']}!=r['prior_projection']:
            raise RuntimeError('old reading projection changed')
    acw=hist['ACW_pause_exact_member']
    if exact_member(acw['authority']['path'],acw['actual']['path'],acw['actual'])!=acw:
        raise RuntimeError('ACW pause membership changed')
    pre=read(COPY/'prefreeze-verification.json')
    bypath={r['path']:r for r in author['bound_objects']}
    if any(bypath.get(r['path'])!=r for r in pre['all_direct_objects']):
        raise RuntimeError('author prefreeze/final records changed')
    cov=read(BASE/'formula-and-request-coverage.json');notes=read(BASE/'review-coverage-notes.json')
    for key in ('candidate_main','candidate_request','reviewer_notes'):check(cov[key]['path'],cov[key])
    main=Path(cov['candidate_main']['path']).read_text().splitlines()
    if [r['tag'] for r in cov['formulas']]!=['LTS'+str(i) for i in range(1,30)]:raise RuntimeError('coverage inventory')
    for r in cov['formulas']:
        lo,hi=r['display_LF']
        if r['exact_display']!='\n'.join(main[lo-1:hi]):raise RuntimeError('formula display locator')
        if r'\tag{'+r['tag']+'}' not in main[r['tag_LF']-1]:raise RuntimeError('formula tag locator')
        if r['reviewer_analytic_check']!=notes['formula_notes'][r['tag']]:raise RuntimeError('manual formula note')
    last=0
    for i,r in enumerate(cov['continuous_main_sections']):
        lo,hi=r['main_LF']
        if r['section']!=i or lo!=last+1 or r['heading']!=main[lo-1]:raise RuntimeError('continuous coverage')
        if r['reviewer_analytic_check']!=notes['continuous_section_notes'][i]:raise RuntimeError('section note')
        last=hi
    if last!=275 or len(cov['continuous_main_sections'])!=9:raise RuntimeError('coverage EOF')
    if len(cov['unnumbered_proof_checks'])!=17:raise RuntimeError('unnumbered topic count')
    for r,n in zip(cov['unnumbered_proof_checks'],notes['unnumbered_proof_checks']):
        if any(r[k]!=v for k,v in n.items()):raise RuntimeError('unnumbered topic')
        if r['containing_complete_section_LF']!=cov['continuous_main_sections'][r['section']]['main_LF']:
            raise RuntimeError('unnumbered containing-section locator')
    request=Path(cov['candidate_request']['path']).read_text().splitlines()
    if len(cov['request_groups'])!=10:raise RuntimeError('request coverage')
    for i,r in enumerate(cov['request_groups']):
        if r['group']!=i+1 or request[r['request_LF']-1]!=str(i+1)+'. '+r['verbatim_request']:
            raise RuntimeError('verbatim request locator')
        if r['reviewer_response']!=notes['request_notes'][i]:raise RuntimeError('request response')
    scope=read(BASE/'source-and-object-scope.json')
    if len(scope['records'])!=41:raise RuntimeError('scope object count')
    for i,r in enumerate(scope['records']):
        check(r['original_path'],r['identity'])
        if r.get('review_copy'):check(r['review_copy'],r['identity'])
        if i<40 and (r['author_binding_pointer']!='/bound_objects/'+str(i) or r['original_path']!=author['bound_objects'][i]['path']):
            raise RuntimeError('scope original binding pointer')
        if r.get('current_whole_body_read') and r['current_LF']!=[[1,r['identity']['LF']]]:
            raise RuntimeError('scope actual whole EOF')
    projection=read(BASE/'metadata/intake-reading-projection.json')
    for bundle in ('author_bundle','own_preparation_bundle'):
        if any(not r['declared_identity_equals_actual'] for r in projection[bundle]['records']):
            raise RuntimeError('intake projection identity equality')
    required=('complete-independent-review.md','source-reading-and-scope.md','execution-and-contact.md',
      'review-coverage-notes.json','formula-and-request-coverage.json','source-and-object-scope.json',
      'review_metadata.py','metadata/opening-contact.json','metadata/candidate-intake.json',
      'metadata/source-history-verification.json','metadata/intake-reading-projection.json')
    own=[]
    for name in required:
        p=BASE/name;b=p.read_bytes();b.decode('utf-8')
        if any(c<32 and c not in (9,10) for c in b):raise RuntimeError('unexpected control byte: '+name)
        own.append(identity(p))
    report=(BASE/'complete-independent-review.md').read_text()
    if 'PASS within the stated scope' not in report or 'zero mandatory changes' not in report:
        raise RuntimeError('review disposition text changed')
    out={'checked_utc':datetime.now(timezone.utc).isoformat(),'reviewer':'/root/selected_spin_route',
      'author_bundle':{'freeze':ar['freeze'],'binding_count':40,'file_count':16,'all_original_records_unchanged':True},
      'own_preparation_bundle':{'freeze':pr['freeze'],'binding_count':39,'file_count':11,'all_original_records_unchanged':True},
      'copy_payloads':15,'copy_files':16,'source_relations':16,'old_aliases':2,
      'selected_evidence_members':2,'old_freeze_identities':3,'exact_old_reading_projections':14,
      'ACW_pause_member':1,'author_prefreeze_final_records':38,
      'textual_coverage':cov['counts'],'source_scope_objects':41,'new_review_text_bindings':own,
      'unexpected_control_bytes':0,'differences':0,'mathematical_programs':0,'received_helper_execution':0,
      'scope':'Exact bytes/sets/member/projection/text-locator checks only; mathematical reasoning is the separately read human review',
      'older_ancestor_collections_reexecuted':False,'original_problem':'OPEN'}
    write_new(BASE/'metadata/final-verification.json',out)
    print(json.dumps({k:v for k,v in out.items() if k!='new_review_text_bindings'}))
def make_freeze():
    fp=BASE/'review-freeze.json'
    if fp.exists():raise RuntimeError('review is already frozen')
    final=read(BASE/'metadata/final-verification.json')
    if final['differences']!=0:raise RuntimeError('final verification is not clean')
    for r in final['new_review_text_bindings']:check(r['path'],r)
    check(AUTHOR/'lts-freeze.json',final['author_bundle']['freeze'])
    check(PREP/'preparation-freeze.json',final['own_preparation_bundle']['freeze'])
    if not (BASE/'final-readback.md').is_file():raise RuntimeError('actual final readback is missing')
    residents=sorted(p for p in BASE.rglob('*') if p.is_file())
    bound=[{'residency':'resident','role':'inert exact received candidate' if p.is_relative_to(COPY) else 'new independent review record',
      **identity(p)} for p in residents]
    ext={}
    for anchor in (AUTHOR/'lts-freeze.json',PREP/'preparation-freeze.json'):
        ext[str(anchor)]={'roles':['unchanged author/preparation freeze anchor'],'identity':identity(anchor)}
        for r in member_rows(read(anchor)):
            p=path_at(anchor.parent,r['path']);check(p,r)
            item=ext.setdefault(str(p),{'roles':[],'identity':identity(p)})
            item['roles'].append('unchanged direct member of '+str(anchor))
    for p,r in sorted(ext.items()):
        if Path(p).is_relative_to(BASE):raise RuntimeError('external overlaps review directory')
        bound.append({'residency':'external','role':r['roles'],**r['identity']})
    if len({r['path'] for r in bound})!=len(bound):raise RuntimeError('duplicate review binding path')
    out={'title':'LTS-v1 complete independent nonauthor review freeze',
      'frozen_utc':datetime.now(timezone.utc).isoformat(),'reviewer':'/root/selected_spin_route',
      'sole_candidate_proof_author':'/root/main_frontier_audit','root_role':'question/topic report/coordination; no review vote',
      'verdict':'PASS within stated scope','independent_LTS_votes':1,'mandatory_changes':0,'blockers':0,
      'unresolved_mathematical_objections':0,'candidate_repairs':0,'new_ancestor_votes':0,
      'candidate_main':identity(COPY/'local-thermal-scores-and-the-original-colored-variance-gap.md'),
      'candidate_freeze':identity(COPY/'lts-freeze.json'),'own_preparation_freeze':identity(PREP/'preparation-freeze.json'),
      'main_review':identity(BASE/'complete-independent-review.md'),
      'coverage':{'numbered_formulas':29,'complete_main_LF':275,'continuous_sections':9,
        'explicit_unnumbered_topics':17,'complete_request_groups':10,'source_scope_objects':41},
      'mathematical_scope':'Original finite/direct-critical local score, conditional projection and noise bounds; same-real-family consequences retain their unproved thermal/noise hypotheses; no selected-pool J floor or original-problem solution',
      'execution_scope':{'self_written_metadata_only':True,'Python':'uv run --no-project python',
        'received_helper_execution_import_source':0,'mathematical_programs':0,'remote_operations':0,
        'candidate_or_old_frozen_edits':0,'current_review_failed_commands':0,'current_review_clipped_displays':0,
        'old_history_not_rewritten':True,'deep_old_collections_not_reaudited':True},
      'final_verification':identity(BASE/'metadata/final-verification.json'),
      'bound_objects':bound,'binding_count':len(bound),'resident_binding_count':len(residents),
      'external_binding_count':len(ext),
      'resident_files_including_freeze':sorted([str(p.relative_to(BASE)) for p in residents]+[fp.name]),
      'resident_file_count_including_freeze':len(residents)+1,
      'original_problem':'OPEN','freeze_excludes_its_own_hash':True}
    write_new(fp,out)
    print(json.dumps({'freeze':identity(fp),'bindings':len(bound),'resident_bindings':len(residents),
      'external_bindings':len(ext),'resident_files_including_freeze':len(residents)+1,'verdict':out['verdict']}))
def verify_review_freeze():
    fp=BASE/'review-freeze.json';d=read(fp)
    _,result=verify_bundle(fp,identity(fp)['sha256'],d['binding_count'])
    print(json.dumps({'verified_utc':datetime.now(timezone.utc).isoformat(),'review_freeze':result['freeze'],
      'bindings':result['binding_count'],'resident_files':result['file_count'],'differences':0,
      'old_or_received_helper_execution':0,'mathematical_programs':0}))
if __name__=='__main__':
    {'intake':intake,'source-history':source_history,'coverage':coverage,'object-scope':object_scope,
      'intake-projection':intake_projection,'final-verify':final_verify,'freeze':make_freeze,
      'verify-freeze':verify_review_freeze}[sys.argv[1]]()
