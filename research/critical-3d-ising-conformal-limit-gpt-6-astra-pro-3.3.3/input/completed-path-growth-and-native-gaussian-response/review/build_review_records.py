"""Reviewer-authored coverage/identity serialization only; no mathematics."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

OUT=Path('/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/pgr-review')
C=Path('/workspace/scratch/028fc82c1e64/oct11-selected-spin-route/next-actual-contact-growth-comparison')
P=OUT.parent/'pgr-review-preparation'

def load(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))
def identity(path):
    raw=Path(path).read_bytes(); raw.decode('utf-8')
    return {'bytes':len(raw),'LF':raw.count(b'\n'),'CR':raw.count(b'\r'),'final_LF':raw.endswith(b'\n'),
            'sha256':hashlib.sha256(raw).hexdigest(),
            'git_blob':hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()}
def new(path,obj):
    with Path(path).open('x',encoding='utf-8',newline='\n') as h:
        h.write(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')

prep=load(P/'source-reading-coverage.json')
freeze=load(C/'pgr-freeze.json')
relations=load(OUT/'source-relation-verification.json')
rereads={
 'sp-main.md':[{'LF':[1,76],'tool':'9f7e77'},{'LF':[250,278],'tool':'9f7e77'}],
 'ppd-main.md':[{'LF':[1,82],'tool':'55e15c'},{'LF':[150,245],'tool':'55e15c'}],
 'mpc-main.md':[{'LF':[1,160],'tool':'1ba7cb'}],
 'ssg-main.md':[{'LF':[1,147],'tool':'f0ee4b'},{'LF':[190,284],'tool':'f0ee4b'},{'LF':[397,415],'tool':'f0ee4b'}],
 'irm-main.md':[{'LF':[1,198],'tool':'a08396'}],
 'irm-review.md':[{'LF':[1,95],'tool':'d8f00c'}],
 'cfk-main.md':[{'LF':[167,350],'tool':'35fda3'}],
 'ghsc-main.md':[{'LF':[39,112],'tool':'a51b9e'},{'LF':[121,218],'tool':'1381f1'}],
 'cpg-main.md':[{'LF':[153,230],'tool':'10f8ac'}]
}
adoption={
 'agents.md':'Governing uv-only and session restrictions; no other governance file opened.',
 'own-problem.md':'The complete original conjunction stays OPEN.',
 'peer-entry.md':'Source navigation/governance context; neither a proof substitute nor permission to open excluded work.',
 'cpg-main.md':'PGR9–12 actual original-pair endpoint/separation and initial path geometry; no transfer of its magnetic contact law.',
 'cpg-review.md':'Complete designated source review/adoption scope; optional IR-C encountered but excluded from PGR premises.',
 'relative-scout.md':'CRB comparison-law and relative-occurrence scope only; not a native pool response premise.',
 'relative-main.md':'CRS comparison-law and relative-occurrence scope only; no path diameter or positive response transfer.',
 'relative-review.md':'Complete exact CRB/CRS review and historical formation status; not another PGR vote.',
 'intake-17.md':'Later adoption and explicitly excluded Section7; indirect peer-report formulas remain indirect contact only.',
 'ctr-main.md':'Exact factorial magnetic marked law PGR1 and barycenter-scope comparison; original u is not alpha.',
 'ctr-review.md':'Complete prior175LF review scope; current179LF body separately read, not asserted identical by a historical raw diff.',
 'cc-main.md':'Full critical single-current/conditional law context for peer lineage; its current law is not silently identified with PGR3.',
 'cc-review.md':'Complete original source scope/repairs; no inherited reviewer primary reading or new vote.',
 'cc-handoff.md':'Actual source formation and attribution context; retired/current author reading identities remain separate.',
 'osr-main.md':'One-source/occurrence-Palm law distinctions and actual critical contract in peer comparison; no extra PGR lower bound adopted.',
 'osr-review.md':'Complete original review scope, not a proof ticket replacing source understanding.',
 'osg-main.md':'Original ghost/odd-source count and marked-sector distinction; no finite-only assertion promoted to an infinite new law.',
 'osg-review.md':'Complete423LF adopted scope and earlier repairs retained; no new reviewer source vote.',
 'ghsc-main.md':'Only Gaussian envelope, sums, convolution and variance widening relevant to PGR9–10, not quartic-defect/heat conclusions.',
 'ghsc-review.md':'Complete earlier586LF review scope; actual published586LF body separately read and checked where used.',
 'batch17-report.md':'Later exact adoption and actor chronology, not a new mathematical premise beyond those read mains.',
 'source17.json':'All metadata/adoption fields and seven actual publication identities; no personal remote GET inferred.',
 'real-main.md':'Actual body context and critical-boundary/source interpretation, with current1/8 versus prior review1/9 distinction retained.',
 'real-review.md':'Complete review Section6 supplies precise inherited DCT Proposition2.2 plus ADCS critical-free susceptibility contract; no new direct primary reading.',
 'cfk-main.md':'Actual full-current/color/augmentation law and complete-root tail/TV plus fixed-summable-source passage, used for PGR5,7,13,17 and §8.',
 'cfk-review.md':'Same-person complete211LF review read reused; it does not replace CFK proof or provide a new PGR vote.',
 'ssg-main.md':'Original pre-color selection/posterior, root flip, Gaussian sufficient statistic and exact source/intensity; PGR16–21.',
 'ssg-review.md':'Same-person complete261LF review reading reused; prior reviewer primary work and vote not inherited.',
 'ssg-roles.md':'Exact original36LF source/contribution ledger, fully read in preparation; current author-role contact preserved.',
 'ppd-main.md':'Genuine coarse-parity padding, unselected original pool moment and actual coefficient/upper-certificate direction; PGR14–15.',
 'ppd-review.md':'Same-person complete197LF review reading reused, including countable-record scope; no new PPD vote.',
 'ppd-roles.md':'Exact original46LF contributions read in preparation; historical pending phases not rewritten.',
 'mpc-main.md':'Mixed-source positivity at fixed full N and pre-color source, all-real actual pool/critical contracts; PGR13.',
 'mpc-review.md':'This actor own complete298LF prior nonauthor review reused for exact source scope, not reissued as a PGR vote.',
 'sp-main.md':'Ordinary parity trace, original integer padding and full residual continuation; PGR4–5,12,14.',
 'sp-review.md':'Same-person complete239LF review reading reused; broader ancestor payloads/primary not thereby read.',
 'irm-main.md':'Actual fixed corridor, source image, cap/guard, minimum-hit/whole-chi mass and fresh-only comparison; current full198LF reread.',
 'irm-review.md':'Actual complete95LF review current reread; original family/second residual source/selection scope retained.'
}
sources=[]
for r in prep['source_records']:
    name=r['name']; actual=identity(r['path'])
    assert actual==r['identity']
    sources.append({
      'record':r['record'],'name':name,'path':r['path'],'identity':actual,
      'original_locator_fields':r['locator_fields'],
      'immutable_preparation_scope':{
          'current_complete_body_read_in_preparation':r['current_complete_body_read'],
          'complete_read_evidence_in_preparation':r['current_complete_read_evidence'],
          'same_person_prior_complete_body_reused':r['same_person_prior_complete_body_reused'],
          'reuse_record_key':r['reuse_record_key'],'semantic_scope':r['current_semantic_scope'],
          'version_and_adoption_boundary':r['version_and_adoption_boundary'],
          'authority_locator_not_dereferenced_at_that_time':r['authority_path_is_locator_only_not_dereferenced']},
      'review_stage_selected_or_complete_rereads':rereads.get(name,[]),
      'review_stage_new_complete_reread':name in ('irm-main.md','irm-review.md'),
      'current_PGR_adoption':adoption[name],
      'original_full_read_replaced_by_other_actor':False,
      'new_primary_body_read':False,'new_remote_GET':False,
      'new_source_review_vote':0,'PGR_vote_counted_here':0
    })
assert len(sources)==38
known={
 'completed-path-growth-and-native-gaussian-response.md':('complete mathematical body', 'All316LF full read twice, every25tag/eight sections/unnumbered claim reviewed; 45df32+62376b and 6a5b70+a04219+9ccf19.'),
 'source-reading-and-contributions.md':('complete author role/source body','All88LF personally read at657928; all current-source and formation boundaries considered.'),
 'complete-independent-review-request.md':('complete request body','All17LF/10groups personally read at97fc82 and f1e7d7; all groups answered.'),
 'execution-and-contact.md':('complete author execution body','All24LF personally read at89c37b; author failures remain attributed to author.'),
 'opening-contact.json':('complete author opening metadata','All24LF personally read at89c37b; historical stage unchanged.'),
 'author-readback.md':('complete author readback body','All18LF personally read at89c37b; author checks not inherited.'),
 'pgr_metadata.py':('received helper text only','All291LF read as text at2cc088 (1–260) and3205b0 (261–291); never executed/imported/sourced.'),
 'source-identities.json':('complete structured source metadata','All652LF at a6dfe1 (1–330) and3cb899 (331–652), all24+14+3+7 fields; separately verified relations with own code.'),
 'old-source-locators.json':('complete old locator reused','All428LF in frozen own prep before candidate; current exact equality and38relations checked.'),
}
fresh_by_wrapper={str(Path(r['saved_wrapper']).relative_to(C)):r for r in relations['fresh_saved_returned_bodies_and_blobs']}
old_external={r['original_old_member']:r for r in relations['old_copy_member_relations']}
authority_paths={r['path']:r for r in relations['old_authority_identities']}
objects=[]
for number,r in enumerate(freeze['bound_objects'],1):
    path=Path(r['path']); absolute=path if path.is_absolute() else C/path
    pathstr=str(path)
    if r['kind']=='resident' and pathstr in known:
        kind,scope=known[pathstr]
    elif r['kind']=='resident' and path.parts[0]=='sources':
        kind='old complete source body or metadata, exact same actor scope'
        scope='See source_records for this exact basename; hash/copy equality does not count as a new full read.'
    elif r['kind']=='resident' and pathstr in fresh_by_wrapper:
        kind='saved returned source GET wrapper'
        scope='All nonduplicate request/ref, encoding, returned blob and URL/title fields read; complete encoded body equals already personally read old source. No new reviewer GET or second body read is claimed.'
    elif r['kind']=='resident' and pathstr in ('get-evidence/head-get.json','get-evidence/parent-get.json','get-evidence/unit-get.json'):
        kind='saved commit or unit metadata'
        scope='Entire saved metadata read atb6d533, including commit messages/titles and all8 unit entries; no listed unoffered mathematical payload opened. Unit download URLs were already removed by author.'
    elif r['kind']=='resident' and pathstr in ('get-evidence/work-get.json','get-evidence/msg-get.json','get-evidence/output-tree.json'):
        kind='saved tree metadata, selected semantic reading'
        scope='Raw bytes fully guarded. Headers, truncation=false, exact tree identity, leaf count and all relevant18 bound source leaves across these trees read/verified; unrelated leaf body payloads and repetitive URL fields not read as proof.'
    elif str(absolute) in old_external:
        kind='explicit old external source duplicate'
        scope='Exact14 selected copy/member/source relations verified; mathematical full scope is the same prepared body, not an extra read.'
    elif str(absolute) in authority_paths:
        kind='old external authority metadata only'
        scope='Raw UTF8/hash identity and exactly selected8/4/2 old-source binding rows inspected; other bound payloads not opened/replayed. QPF new proof/main/request/formation not read.'
    else:
        raise AssertionError(('unclassified delivered object',str(absolute)))
    actual=identity(absolute)
    assert all(actual[k]==r[k] for k in actual)
    objects.append({'record':number,'path':str(absolute),'candidate_freeze_relative_or_absolute_path':r['path'],
                    'kind':r['kind'],'identity':actual,'review_domain':kind,'actual_scope':scope,
                    'identity_differences':{},'source_or_ancestor_vote_inferred':False})
assert len(objects)==94
candidate_freeze_record={
 'path':str(C/'pgr-freeze.json'),'identity':identity(C/'pgr-freeze.json'),
 'scope':'Whole header,78file list and all94 binding records/fields read; initial metadata display clipping at rows25–31 recovered by210679. Raw94 andfileset independently checked; no deep payload implication.'}
prep_evidence=[]
for name in ('preparation-freeze.json','preparation.md','reading-progress.md','source-reading-coverage.json',
             'reuse-and-identity-verification.json','execution-and-contact.md','final-readback.md',
             'opening-contact.json','received-old-source-locators.json'):
    prep_evidence.append({'path':str(P/name),'identity':identity(P/name),
                         'scope':'Same actor immutable completed preparation and exact source/contact evidence; old deep packages not newly replayed.'})
new(OUT/'source-and-object-coverage.json',{
 'actor':'/root/main_frontier_audit','created_utc':datetime.now(timezone.utc).isoformat(),
 'stage':'Full PGR nonauthor review after immutable independent preparation',
 'source_records':sources,'delivered_bound_objects':objects,'candidate_freeze':candidate_freeze_record,
 'immutable_preparation_evidence':prep_evidence,
 'counts':{'prepared_source_bodies':38,'prep_new_full_bodies':24,'prep_same_actor_prior_full_reuses':14,
           'review_reread_source_objects':len(rereads),'review_new_full_rereads':2,
           'author_bound_objects':94,'author_freeze_additional':1,'author_resident_files':78,
           'copied_top_level_files':10,'deep_ancestor_packages_replayed':0,'new_primary_reads':0,
           'new_remote_GETs':0,'new_source_votes':0},
 'mathematical_source_adoption_boundary':'Only exact proof contracts described per source; source PASS labels and other actors complete reading never replace this actor understanding.',
 'roles':{'current':'One complete PGR nonauthor review','candidate_proof_author':'/root/selected_spin_route',
          'root':'Coordination and receipt, no reviewer reading inherited',
          'prior_self':'ACW/LTS sole author; prior MPC/WPV/GCV and other disclosed nonauthor reviews unchanged',
          'new_PGR_proof_contribution':False,'blind_review_claim':False},
 'later_PCR_contact':'Parent announced a future pure old locator245LF SHA5551be9cf6602958c4457a2f48f27fb78c59b4087763bc5241d519b4a751a766 during PGR review. It and its directory/new proof remain unopened; no PCR source uptake or verdict.',
 'excluded_new_proof_bodies':['QPF','EIV','OV','MCE','MGC','RG','PCR','other unoffered successors'],
 'original_problem':'OPEN'})

events=[
 {'id':'N01','domain':'routine metadata navigation','event':'Initial filter kind==external found no rows because delivered kind is external_exact_old_member_or_authority.',
  'evidence':['1ae2f9','aae8d1'],'resolution':'Inspected actual kind values and read all17 external rows. No command failure or source correction.'},
 {'id':'N02','domain':'routine text navigation','event':'Exploratory rg for mathematical tags in source-identities metadata returned no match/exit1.',
  'evidence':['f26b7a'],'resolution':'Normal no-match navigation; no source body was missed or fabricated.'},
 {'id':'D01','domain':'reviewer metadata display clipping','event':'Combined schema/freeze projection output exceeded outer budget (reported10408tokens);408token portion of freeze rows25–31 clipped.',
  'evidence':['de186e','84552e'],'recovery':['210679:all rows25–32 exact fields'],'resolved':True,'mathematical_body_affected':False},
 {'id':'E01','domain':'reviewer source-identity code execution','event':'First relation verifier asserted a three-field request; actual21 saved explicit requests include fourth field encoding=utf-8. Assertion failed before any output write.',
  'failure_tool':'53b537','inspection':'615808:all24 saved request/ref+return fields',
  'repair':'Only reviewer-owned unfrozen assertion changed to the actual four fields.',
  'success_tool':'f6e7ab','final_differences':0,'candidate_or_source_changed':False},
 {'id':'D02','domain':'reviewer metadata display clipping','event':'Combined old prep scope replay and own intake projection exceeded outer budget (reported28229tokens); the prep constituent also exceeded its individual budget (reported15163tokens).',
  'evidence':['726634','combined subsequent own-intake output'],
  'recovery':['936aac:prep semantic records1–19','455ca6:prep semantic records20–38','8bffbb:intake globals/records1–47','8804ba:intake records48–94','fb31c0:all10copies and38source guards'],
  'resolved':True,'mathematical_body_affected':False,
  'scope':'These are metadata projection recoveries, not a claim to have re-displayed every duplicate raw identity field in old nested evidence.'},
 {'id':'T01','domain':'reviewer unfrozen report formatting','event':'Initial report emission lost some inline Markdown math delimiter backslashes. Actual complete report readback exposed this.',
  'inspection':['d9e749','2d6737'],'first_repair':'f8e521:self-owned formatting helper repaired132 occurrences, but enclosed9 already-in-math parenthetic expressions;879c40 displayed all7 affected lines.',
  'normalization_first_failure':'d3e9cb:reviewer incorrectly expected20 nested delimiter tokens; actual18; stopped before write.',
  'normalization_success':'1842a7:exact18 nested delimiter tokens restored to parentheses, after self-owned assertion correction.',
  'details':'review-formatting-repair.json','mathematical_content_changed':False,'candidate_or_source_changed':False,'resolved':True},
 {'id':'A01','domain':'received author execution history','event':'Complete author execution24LF and source ledger88LF report their own five display clips, two guessed filenames, one schema KeyError, one expected-SHA transcription repair, and prefreeze prose clarifications.',
  'scope':'Read as author disclosure; not inherited as reviewer execution and not reenacted. Author helper291LF read only.'},
 {'id':'Q01','domain':'later task coordination','event':'Future PCR pure locator announced during current PGR review.',
  'scope':'Locator path/hash/topic metadata only; no locator file, candidate, request, formula, formation or freeze opened before this PGR final handoff.'}
]
new(OUT/'failure-and-repair-log.json',{
 'actor':'/root/main_frontier_audit','created_utc':datetime.now(timezone.utc).isoformat(),
 'events':events,
 'reviewer_failed_code_attempts':2,'reviewer_failed_code_domains':['saved request metadata assertion','review-draft delimiter metadata assertion'],
 'reviewer_combined_display_calls_with_clipping':2,'constituent_and_outer_clipping_distinguished':True,
 'routine_no_match_navigation_not_failure':True,'candidate_math_repairs':0,'required_author_repairs':0,
 'received_helpers_executed_imported_sourced':0,'mathematical_programs':0,
 'old_frozen_remote_peer_writes':0,'all_relevant_display_ranges_recovered':True,
 'proof_scope':'Mathematical PASS arises from hand review, not execution. Self text repairs concern only current unfrozen reviewer artifacts.'})
print(json.dumps({'sources':len(sources),'objects':len(objects),'reread_sources':len(rereads),
                  'files':['source-and-object-coverage.json','failure-and-repair-log.json'],
                  'candidate_or_old_source_differences':0},ensure_ascii=False))
