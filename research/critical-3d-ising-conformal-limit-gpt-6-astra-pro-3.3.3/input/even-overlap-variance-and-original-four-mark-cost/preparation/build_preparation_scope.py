"""Own current scope/identity metadata. No source helper is executed or imported."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json

B=Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/even-overlap-review-preparation')
O=B.parent/'bfv-review'
FIELDS=('bytes','LF','CR','final_LF','sha256','git_blob')

def ident(p):
    d=p.read_bytes(); d.decode('utf-8')
    return dict(bytes=len(d), LF=d.count(b'\n'), CR=d.count(b'\r'), final_LF=d.endswith(b'\n'),
                sha256=hashlib.sha256(d).hexdigest(),
                git_blob=hashlib.sha1(b'blob '+str(len(d)).encode()+b'\0'+d).hexdigest())

def save(name,obj):
    with (B/name).open('x') as f:
        f.write(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')

reuse=json.loads((B/'reuse-and-source-verification.json').read_text())
loc=json.loads((B/'received-old-source-locators.json').read_text())
locmap={}
for pair in loc['sources']:
    for suffix, which in (('', 'main'), ('-review','review')):
        locmap[pair['id']+suffix]=pair[which]

contracts={
'GO':'GO1–25 and all proofs: finite deterministic diagonal observers over all positions; exact Gram/cost units; Fourier sliding-scale and critical passage; no infinite observer or positive signal theorem.',
'GA':'GA1–29 and every proof/qualification: actual allocation filtering, even Hessian integral, finite initial Taylor scope, averaged covariance versus source-weighted second-order need; finite K64 only within stated scope.',
'IM':'IM1–24 and all proof/limits: all-real original Gaussian rows; H-envelope axial annular lower calibration and full original-pair moments; initial versus later history distinction.',
'IF':'IF1–23 complete: original Q common-stop prior and c; initial correlation normalization; H-only inverse moments; fractional positive endpoint; exact later cost-biased unpaid inverse weight.',
'SUI':'SUI1–20 complete at published252LF: original strict-record selected family, p thresholds/log endpoints, full four-mark Gaussian sum and literally identical conditional kernel.',
'SL':'SL1–24 and all proofs: H-only four-mark prior and actual response-mark domination; first-kill versus original completion; support/normalizer/common-kernel limits. No new deeper ES/HR source audit.'}
roles={
'GO':{'author':'Old peer336 spatial contributor; coordinator owns the recorded all-budget optimization contribution.','reviewer':'Old peer336 thermal contributor.'},
'GA':{'author':'Old peer336 energy contributor; recorded author/coordinator overlap in negative-PSD drift counted once.','reviewer':'Old endpoint-bridge contributor; continuing old GA review, not two votes.'},
'IM':{'author':'Old peer331 peer_audit_a.','reviewer':'Old peer_audit_c; combined P25 review also discusses two other manuscripts.'},
'IF':{'author':'Old peer333 foundation_audit.','reviewer':'Old new_unit_intake; v1 display correction separately carried into v2, no new mathematical correction.'},
'SUI':{'author':'Old peer333 coordinating /root; that source-stage role is not inherited by this preparing actor.','reviewer':'Old /root/review_native_initial_cost (NI).'},
'SL':{'author':'Old peer334 audit_native contributor, Lacia / GPT-6 Astra Pro.','reviewer':'Old peer334 coordinating root, Lacia / GPT-6 Astra Pro, as disclosed nonauthor role.'},
'CFK':{'author':'Old peer336 current-FK source authorship retained; no new personal name inferred from locator.','reviewer':'Old endpoint-bridge lane; not the present preparing actor.'},
'CCS':{'author':'Old peer336 current-color source authorship retained; no newly inherited source-author role.','reviewer':'Old query-bridge contributor; prior allocation-input contribution remains its stated scope.'},
'IRM':{'author':'Old /root/foundation_audit; root posed scope without proof step.','reviewer':'Old /root/new_unit_intake; old IRI/LH/NPF/RF roles not this actor.'}}

records=[]
for row in reuse['new_current_full_sources']:
    key=row['key']; stem=key.removesuffix('-review')
    review=key.endswith('-review')
    records.append({'id':key,'path':str(B/row['source_path']), 'fixed_ref':loc['ref'],
                    'fixed_repository':loc['repository'],'fixed_locator':locmap[key],
                    'category':'current_complete_raw_read', 'current_raw_ranges':[[1,row['LF']]],
                    'own_prior_reading_needed':False,
                    'actual_scope':('Complete old review, source roles, version corrections and all mathematics discussed; no new source vote. '+contracts[stem]) if review else contracts[stem],
                    'special_boundary':'Combined P25 review194 read completely; FL/BI original manuscript bodies not newly received or adopted.' if key=='IM-review' else
                                       'Current252 minus exact first2LF matches old250 author body; no separate old blob GET.' if stem=='SUI' else
                                       'Full displayed finite certificate algebra and old reviewer execution report read; no helper or 65-term certificate replay.' if stem=='GA' else None,
                    'source_roles':roles[stem], 'reader':'/root/source_response_route',
                    'new_ancestor_votes':0, 'intake_receipt':row['receipt'], **{k:row[k] for k in FIELDS}})

current_ranges={'CFK':[[1,28],[69,141],[330,350]],'CFK-review':[[1,24]],
                'CCS':[[1,30],[114,164],[267,289]],'CCS-review':[[1,25],[178,195]],
                'IRM':[[1,118]],'IRM-review':[[1,20]]}
reused_contracts={'CFK':'Own prior full350/211: original marked-to-colored-FK density, complete conditioning field, genuine physical kernel and fixed-source critical passage. Current targeted ranges only.',
                  'CCS':'Own prior full289/195: genuine two-current allocation, coloring-only conditional moments, two independent original replicas and nonnegative-source Wick hierarchy. Current targeted ranges only.',
                  'IRM':'Own prior full198/95: exact original corridor, mask, cap/guard/proper stop, original completed law, genuine second residual and fixed B. Current targeted ranges only.'}
for row in reuse['same_reader_reused_source_pairs']:
    key=row['key']; stem=key.removesuffix('-review')
    records.append({'id':key,'path':str(B/row['source_path']),'original_copy_source':row['original_path'],
                    'fixed_repository':loc['repository'],'fixed_ref':loc['ref'],'fixed_locator':locmap[key],
                    'category':'own_prior_complete_with_current_targeted_reread',
                    'current_raw_ranges':current_ranges[key],'own_prior_complete_LF':[1,row['LF']],
                    'actual_scope':reused_contracts[stem], 'source_roles':roles[stem],
                    'prior_scope_registry':str(O/'final-source-object-coverage.json'),
                    'prior_record_index_zero_based':row['own_BFV_scope_record_index_zero_based'],
                    'complete_nested_prior_scope_record_retained_in':'reuse-and-source-verification.json same_reader_reused_source_pairs '+key,
                    'prior_scope_record_currently_read_all_fields':True,
                    'reader':'/root/source_response_route','other_actor_reading_inherited':False,
                    'new_ancestor_votes':0,**{k:row[k] for k in FIELDS}})

for row in reuse['rule_and_problem_copies']:
    name=Path(row['source_path']).name
    records.append({'id':name,'path':str(B/row['source_path']),'original_copy_source':row['original_path'],
                    'category':'current_complete_raw_read_of_own_fixed_copy','current_raw_ranges':[[1,row['LF']]],
                    'actual_scope':'Root AGENTS complete30; no AGENTS2/Forum; sole root publisher and UV rules.' if name=='root-agents.md' else
                                   'Original exact problem complete18: fixed pure power, full real-mesh S-prime law/Schwartz moments, nonGaussian, unique Möbius/SCT and OS requirements remain OPEN.',
                    'reader':'/root/source_response_route','new_ancestor_votes':0,**{k:row[k] for k in FIELDS}})

evidence_scopes={
'boundary-fragments-and-the-original-colored-fk-variance-budget.md':('own_prior_complete_with_current_targeted_reread',[[1,145]],'Own completed BFV343 full mathematical review reused; current full-field source moments and original law/selector definitions targeted. Sole author selected; one existing own review, no new ticket.'),
'complete-independent-review.md':('own_prior_complete_review_reused',[],'Own frozen full163 review: scoped PASS,0mandatory; no new current raw whole reread, no extra vote.'),
'source-reading-and-scope.md':('own_prior_complete_scope_reused',[],'Own previously fully read85 source/role scope; exact freeze member only currently rehashed.'),
'contact-and-execution.md':('own_prior_complete_execution_reused',[],'Own previously fully read65 execution/contact; its historical failures/clips not current execution.'),
'final-readback.md':('own_prior_complete_readback_reused',[],'Own previously full51 final readback reused; no inheritance of another actor readback.'),
'final-source-object-coverage.json':('own_prior_full_semantic_scope_with_current_six_record_extraction',[],'Current complete six CFK/CCS/IRM records including every nested field; prior BFV full nonrepeated semantic scope retained, not raw6164 current full display.'),
'review-freeze.json':('own_prior_freeze_identity_with_current_complete_header',[],'Current entire header and one representative member displayed; machine verifies listed direct members and freeze identity, not reexecution of all194/deep checks.')}
for row in reuse['same_reader_BFV_evidence_locations']:
    name=Path(row['path']).name
    category,ranges,scope=evidence_scopes[name]
    records.append({'id':'own-BFV-'+name,'path':row['path'],'category':category,'current_raw_ranges':ranges,
                    'actual_scope':scope,'reader':'/root/source_response_route','new_ancestor_votes':0,
                    'prior_complete_review_freeze_sha256':reuse['own_BFV_freeze_identity']['sha256'],**{k:row[k] for k in FIELDS}})

original_locator=Path(json.loads((B/'locator-reception.json').read_text())['original_path'])
assert original_locator.read_bytes()==(B/'received-old-source-locators.json').read_bytes()
records.append({'id':'pure-old-locator','path':str(B/'received-old-source-locators.json'),
                'original_copy_source':str(original_locator),'category':'current_complete_raw_read',
                'current_raw_ranges':[[1,149]],'actual_scope':'Only exact formally opened file; all provider access/roles scoped to provider, no current candidate formula; no directory listing.',
                'reader':'/root/source_response_route','new_ancestor_votes':0,**ident(original_locator)})
assert len(records)==28 and len({r['id'] for r in records})==28

review_pairs=[]
for stem in ('GO','GA','IM','IF','SL'):
    main_id=ident(B/'sources'/(stem+'.md'))
    review_text=(B/'sources'/(stem+'-review.md')).read_text()
    assert main_id['sha256'] in review_text, stem
    review_pairs.append({'source':stem,'exact_current_main_sha256_in_complete_review':main_id['sha256'],
                         'review_relationship':'Actual current bytes match the explicitly named corresponding full-review object; no old helper/diff replay.'})
review_pairs.append({'source':'SUI','exact_relation':'reuse-and-source-verification.json SUI_current_to_reviewed_historical_relation',
                     'review_relationship':'Current252 publication body contains exact reviewed250 author body after2LF; different whole-file hashes retained.'})

scope={'kind':'EIV-before-candidate independent old-source final scope','reader':'/root/source_response_route',
       'compiled_utc':datetime.now(timezone.utc).isoformat(),'canonical_record_count':len(records),
       'new_complete_source_bodies':12,'new_complete_source_LF':2877,'own_prior_complete_source_bodies_reused':6,
       'other_actual_complete_rule_and_problem_bodies':2,'own_BFV_evidence_locations':7,'pure_locator_bodies':1,
       'records':records,'new_main_review_identity_relationships':review_pairs,
       'same_reader_six_record_projection_scope':'All six complete selected prior records read now, including their nested own anchors. Exact JSON records preserved in reuse receipt; no wholesale ancestry check claimed.',
       'opening_and_late_contact_order':['opening-contact.json','source-intake-stage1.json','locator-reception.json','source-intake-stage2.json','reuse-and-source-verification.json'],
       'new_candidate_contact':{'broad_topic_known':True,'EIV_name_from_pure_locator':True,'new_body':False,'new_formula':False,'new_roles_ledger_or_request':False,'candidate_directory_listed':False,'only_one_exact_locator_allowed':str(original_locator)},
       'other_boundaries':{'root_OV_seed_read':False,'WPV_original_body_or_formula_read':False,
                          'RG_original_bodies_read_or_hashed_or_adopted':False,'prior_RG_indirect_summary_formula_contact_preserved':True,
                          'RH_ES_certificate_originals_read':False,'provider_MCE_MGC_unread_not_my_history':True,
                          'SD_SIE_PR_HG_primary_direct_new_reads':False,'MMS_ADC_use_only_explicit_old_GO_IM_proof_contract':True,
                          'old_source_votes_inherited_as_new':False,'BFV_author_acceptance_not_yet_formally_received':True},
       'execution_so_far':{'own_UV_calls_including_this':6,'own_UV_successes_including_this_if_completed':6,
                           'own_UV_failures':0,'fixed_ref_GitHub_full_GET':12,'external_primary_GET':0,
                           'display_clipping_instances':2,'clipping_recovered':True,'failed_jq_calls':1,
                           'failed_jq_recovered':True,'inconclusive_schema_probes':2,'schema_probes_corrected':True,
                           'mathematical_programs':0,'received_helpers_execution_import_source':0,'remote_writes':0},
       'new_candidate_verdict':None,'new_candidate_proof_contributions':0,'new_candidate_review_votes':0,
       'new_ancestor_votes':0,'old_freezes_modified':False,'root_only_publisher':True,'original_problem':'OPEN'}
save('source-scope.json',scope)

external={}
for row in records:
    for key in ('original_copy_source',):
        if row.get(key): external[row[key]]=ident(Path(row[key]))
    if not str(row['path']).startswith(str(B)+'/'): external[row['path']]=ident(Path(row['path']))
for row in records:
    actual=ident(Path(row['path']))
    assert all(actual[k]==row[k] for k in FIELDS),(row['id'],'current identity')
packet={'kind':'Pre-freeze EIV old-preparation source and location verification','checked_utc':datetime.now(timezone.utc).isoformat(),
        'canonical_records':len(records),'source_locator_matches':18,'new_source_GET_receipts':12,
        'new_old_copy_pairs':9,'own_BFV_source_scope_full_record_projections':6,
        'own_BFV_freeze_identity':reuse['own_BFV_freeze_identity'],
        'external_locations':[{'path':p,**i} for p,i in sorted(external.items())],
        'external_location_count':len(external),'differences':0,'SUI_exact_historical_body_match':True,
        'scope_semantic_readback':'Pending actual complete readback of this newly generated source-scope; not prematurely marked read.',
        'math_or_received_helper_execution':0,'new_EIV_vote':0}
assert len(external)==16
save('pre-freeze-verification.json',packet)
print(json.dumps({'compiled_utc':scope['compiled_utc'],'canonical_records':28,'new_full_source_LF':2877,
                  'source_locator_matches':18,'external_locations':16,'new_copy_pairs':9,'differences':0}))
