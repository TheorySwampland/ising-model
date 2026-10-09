from pathlib import Path
import json,hashlib
ROOT=Path(__file__).resolve().parent
BASE=ROOT.parent
assert not (ROOT/'freeze.json').exists()
def ident(p):
 b=p.read_bytes();return {'path':str(p.relative_to(ROOT)),'bytes':len(b),'LF':b.count(b'\n'),'CR':b.count(b'\r'),'sha256':hashlib.sha256(b).hexdigest(),'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}
def write(name,obj):
 p=ROOT/name;assert not p.exists();p.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
checks=[]
for key,folder in [('author','fixed-mark-natural-kernel-followup'),('independent-preparation','fixed-mark-natural-kernel-review/source-preparation')]:
 src=BASE/folder;arc=ROOT/'archive'/key
 paths=sorted(p.relative_to(src) for p in src.rglob('*') if p.is_file())
 assert paths==sorted(p.relative_to(arc) for p in arc.rglob('*') if p.is_file())
 for rel in paths:assert (src/rel).read_bytes()==(arc/rel).read_bytes(),rel
 fr=json.loads((arc/'freeze.json').read_text())
 for row in fr['objects']:
  got=ident(arc/row['path']);assert all(got[k]==row[k] for k in ['bytes','LF','CR','sha256','git_blob'])
 checks.append({'key':key,'files':len(paths),'all_originals_unchanged_from_initial_archive':True,'all_original_freeze_rows_match':True,'freeze':ident(arc/'freeze.json')})

source_rows=[]
source_specs=[('NFK','source-preparation/sources/NFK.md',[],[[1,246]]),('NFK-review','source-preparation/sources/NFK-review.md',[],[[1,108]]),('MPK','source-preparation/sources/MPK.md',[],[[1,154]]),('MPK-review','source-preparation/sources/MPK-review.md',[],[[1,146]]),('PCC','sources/PCC.md',[],[[1,118]]),('PCC-review','sources/PCC-review.md',[],[[1,77]]),('NA','sources/NA.md',[[1,201]],[]),('NA-review','sources/NA-review.md',[[1,107]],[]),('WS','sources/WS.md',[[1,210]],[]),('WS-review','sources/WS-review.md',[[1,104]],[]),('GW','sources/GW.md',[[1,110]],[]),('GW-review','sources/GW-review.md',[[1,125]],[])]
for key,path,fresh,retained in source_specs:
 p=ROOT/'archive/author'/path
 source_rows.append(ident(p)|{'key':key,'review_fresh_ranges_inclusive':fresh,'retained_from_own_prefreeze_preparation_ranges_inclusive':retained,'fresh_LF':sum(b-a+1 for a,b in fresh),'retained_LF':sum(b-a+1 for a,b in retained),'scope':'Only declared ranges are credited; copied remainder is not a fresh complete read.'})
p=ROOT/'archive/independent-preparation/sources/IH.md'
source_rows.append(ident(p)|{'key':'IH','review_fresh_ranges_inclusive':[],'retained_from_own_prefreeze_preparation_ranges_inclusive':[[1,145]],'fresh_LF':0,'retained_LF':145,'scope':'IH proper fixed-mark terminal contract selected; its success-conditioned Q is different from proper Q.'})
fresh=sum(x['fresh_LF'] for x in source_rows);retained=sum(x['retained_LF'] for x in source_rows)
assert (fresh,retained)==(857,994)
write('read-scope-and-source-identities.json',{'candidate':ident(ROOT/'archive/author/whole-record-natural-input-deficiency.md'),'candidate_read':'all 171 LF, all FKM1-16 and all prose','request_read':'complete ten numbered items','author_metadata_read':['complete author-history-and-execution.md','complete source-ledger.json'],'old_sources':source_rows,'review_fresh_unique_LF':fresh,'own_independent_preparation_retained_unique_LF':retained,'combined_distinct_source_LF':fresh+retained,'new_primary_article_read':False,'NA_timing':'NA PASS notification arrived after independent preparation freeze; NA main and complete review first read after FKM handoff, with no retroactive edit of preparation.','source_depth':'NFK/MPK/NA/WS complete old main/review; PCC/IH/GW actual ranges only. No inherited fresh reading of other authors or complete CFK/FG/KS/primary ancestor audit.','no_ancestor_new_votes':True})

risks=[
 {'request':1,'claims':'FKM1; sections 1 and 5','check':'Proper finite terminal record probabilities, conditional r/r0 with r0=1/g, actual nominal policy, source-independent magnitudes and final-answer priority.','result':'PASS; UI and finite lifetime used from actual IH/PCC/NFK contracts, not inferred from local martingale.'},
 {'request':2,'claims':'FKM2-3','check':'Visible complete FK connection partitions beta into g alpha and its complement; explicit piecewise constant kernel.','result':'PASS; sufficiency only with the declared connection bit retained, not arbitrary preprocessing.'},
 {'request':3,'claims':'FKM4-6','check':'Hahn masses h=1-g+d, nu-minus<=gP, both probability normalizers and disjoint signed corrections.','result':'PASS; g in (0,1), d=0 and onsite g=1 branch separately handled; exact TV convention preserved.'},
 {'request':4,'claims':'FKM7-9','check':'Piecewise output kernel gives exact error segment; intersect intervals for budgets and optimize weighted/minimax objectives.','result':'PASS; minima attained including zero weights, budgets are upper bounds rather than arbitrary exact coordinates.'},
 {'request':5,'claims':'FKM4 finite-horizon statement','check':'Conditional Jensen monotonicity, actual terminal measurability, L1 martingale convergence and Lipschitz positive part.','result':'PASS; complete record limit occurs after proper terminal-law construction.'},
 {'request':6,'claims':'FKM10-12','check':'Six conditional independent eligible-edge coins, local closed-star lower event, s=g/zeta, strict minimax separation algebra.','result':'PASS; actual spin projection gets lower bound only, strict when d_g>0, no exact spin optimum or scale-uniform claim.'},
 {'request':7,'claims':'FKM13-14','check':'Original p_ab and q_ab, g_ab kept inside sum, endpoint threshold g_ab=1/c, countable measurable optimizer and zero onsite cost.','result':'PASS; no normalization onto D and no control of D complement.'},
 {'request':8,'claims':'FKM15-16','check':'Input-ignoring desired proper Q record; all-label fourth sign and exact repeated cumulant; square completion, shifted sums and WS variance.','result':'PASS; restricted error<=delta and <=C/R^3; inherited NA repeated-defect input credited.'},
 {'request':9,'claims':'section 5 and all limiting prose','check':'Fixed marks/free critical construction before complete summable Gaussian mixing and scale limit; Borel complete connection and countable kernel family.','result':'PASS; no causal algorithm, mean lifetime, selected spin, common arbitrary support ordering or simultaneous moving-box limit claimed.'},
 {'request':10,'claims':'provenance, role, source and execution ledgers','check':'Original31 plus independentprep22 identities; reviewer ordering; late NA adoption; thread-specific roles.','result':'PASS; zero corrections, zero ancestor votes, no received helpers or mathematical programs.'}
]
write('analytic-evidence-map.json',{'verdict':'PASS','mandatory_corrections':0,'numbered_displays_covered':'FKM1-FKM16 inclusive','all_unnumbered_prose_and_limits_covered':True,'requests':risks,'evidence_type':'independent analytic reconstruction; no numerical or symbolic test','mathematical_programs':0,'original_packet_checks':checks})
write('execution-and-role-ledger.json',{'reviewer':'/root/new_unit_intake','author':'foundation_audit','verdict':'PASS','new_FKM_vote':1,'new_ancestor_votes':0,'reviewer_candidate_proof_contributions':0,'root_candidate_proof_contributions':'0 as author ledger and handoff state; not used as review evidence','old_roles':'CP/HC/RM and other historical author roles; AR/GM/UC/CK and other historical reviewer roles. Same source-thread actor names do not merge identities.','independent_preparation_sha256':'8d71cecb947a21b49f2ba8c4d738034a4e1583fbd405350cbcdd07d683d0b558','author_freeze_sha256':'999c43b7cbf92158c93628a539b4978dff0f3fb96c748b3bf267a106a4ae20ab','actual_sequence':['independent old-source preparation freeze','root late NA PASS notice; no NA reading yet','formal frozen FKM handoff','complete main/request/source-role reading and first analytic reconstruction','first selfwritten uv metadata identity/archive verification','fresh NA main/full review and required WS/GW source reading','complete analytic review and evidence formation','second selfwritten uv metadata final preservation verification and review freeze'],'selfwritten_uv_metadata_successes':2,'commands':['uv run --no-project python fixed-mark-natural-kernel-continuation-review/verify-input-identities.py','uv run --no-project python fixed-mark-natural-kernel-continuation-review/finalize-review.py'],'metadata_failures':0,'mathematical_programs':0,'simulations_or_enumerations':0,'received_helpers_executed':0,'new_remote_GETs_in_review':0,'new_external_primary_requests':0,'repository_remote_or_old_packet_writes':0,'author_source_scripts_copied_but_not_executed':True,'display_truncation_this_review':'None counted; preparation historical repaired display issue preserved verbatim.','scope_note':'Actual source sums and inequalities reconstructed analytically; byte/hash identity operations are not mathematics tests.'})
objects=[ident(p) for p in sorted(ROOT.rglob('*')) if p.is_file() and p!=ROOT/'freeze.json']
write('freeze.json',{'format':'complete-nonauthor-review-exact-byte-v1','verdict':'PASS','new_review_votes':1,'ancestor_votes':0,'mandatory_corrections':0,'bound_count':len(objects),'objects':objects})
print(json.dumps({'files':len(objects)+1,'bound':len(objects),'review':ident(ROOT/'review-whole-record-natural-input-deficiency.md'),'freeze':ident(ROOT/'freeze.json'),'fresh_sources':fresh,'retained_own_preparation':retained},indent=2))
