"""Self-written metadata: truthful source scope and direct binding checks only."""
from pathlib import Path
from datetime import datetime, timezone
import json, hashlib

HERE = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/acw-review-preparation')
intake = json.loads((HERE/'old-source-intake.json').read_bytes())
projection = json.loads((HERE/'direct-evidence-projection.json').read_bytes())
verification = json.loads((HERE/'direct-source-verification.json').read_bytes())

def identity(b):
    b.decode('utf-8')
    return dict(bytes=len(b), LF=b.count(b'\n'), CR=b.count(b'\r'),
                final_LF=b.endswith(b'\n'), sha256=hashlib.sha256(b).hexdigest(),
                git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())

full_ranges = {
 1:[[1,182]],2:[[1,186],[187,372]],3:[[1,146]],4:[[1,106],[107,211]],
 5:[[1,214],[215,427]],6:[[1,93],[94,185]],7:[[1,140],[141,280]],
 8:[[1,94],[95,187]],9:[[1,185],[186,369]],10:[[1,69],[70,137]],
 12:[[1,72],[73,143]]
}
selected_ranges = {11:[[1,73],[138,264],[268,360]],13:[[1,66],[150,179],[203,280]],14:[[148,176]]}
tags = {1:'PRT main',2:'OPRM main',3:'PRT complete review',4:'OPRM complete review',
        5:'ICT main',6:'ICT complete review',7:'RGT main',8:'RGT complete review',
        9:'GRC canonical main',10:'GRC complete review',11:'WPV main',
        12:'WPV complete review',13:'PPD main',14:'Own PPD complete review'}
contracts = {
 1:("Same explicit E_eta supplies original-P root moments plus initial likelihood and actual attachment Lq cost; strict eta/s/r compatibility; fixed eta=13/10 example and actual gate/sine application.",
     "No positive original J; no uniform kappa; no all-real high moments; no arbitrary collapse-family intersection; no rewrites of RGT historical conditional status."),
 2:("Original sourced-plus-vacuum P, full Gaussian ordered generating/target priors; physical fixed-source visits and exterior square; odd-observer one-open-path/even-cycle moments; on-site/collision and microscopic-cutoff handling; all fixed-source/witness/Gaussian limit arguments.",
     "Proper Q is not substituted; no one-family all-orders or endpoint moment; no conditional-history or adaptive-hole covariance contract."),
 3:("Entire PRT source/role and proof review; exact old main identity; same-family parameter and cost checks; all old reviewer execution/ancestry limitations read as that actor's report.",
     "Old scoped PASS is one frontier_review vote, not ours. Its full source/primary metadata checks are not reexecuted or inherited."),
 4:("Entire OPRM proof, original-prior cancellation, formal-slot pairings, masked even-cycle contractions, tail/layer integration, critical witness limits and role review.",
     "One old frontier_review vote only; no inheritance of its deeper CET/GRC/GM raw-body checks or primary reading."),
 5:("Original crossed-pair size-bias involution and inverse-pair UI criterion; actual attachment j_F and squared cost; same-law event transfer; GRC selected-scale xi moments; optional quoted raw-current/physical moment consequences with costs.",
     "Mark swap does not swap conditional currents; xi is not mean one; no original all-real UI from fixed-R integrability; optional MCE quotes are indirect source contact only in this stage."),
 6:("Entire ICT independent review, including normalization, support, finite path calibration, cost factors, raw-moment log interpolation and limits/roles.",
     "One old frontier_review vote; old reviewer MCE/direct-source or MGC-report reading is not ours newly."),
 7:("Conditional same-P root r moment with r>q'; actual unselected parity padding; Holder/exponential weighted mass-gate tail; original Lq-density sine and energy construction; cost-varying and endpoint calibrations.",
     "Root moment is a formation-time hypothesis; no positive J; abstract two-atom examples are not Ising events; no automatic all-real or unbounded-cost conclusion."),
 8:("Entire RGT complete review; conditional theorem checked without importing later OPRM; explicit reviewer older OPRM/AGO/AD2 roles; true Gaussian units and integrability.",
     "One peer explore_occupation RGT vote; that older OPRM coauthorship does not fill frozen RGT hypotheses or become our author role."),
 9:("Exact strict record selector extended to eta<3/2; distinct positive upper/lower logarithmic densities; radius-one on-site term; original homogeneous upper/lower covariance envelope; initial p moment, proper-Q root theorem application, exact completed-clock error and limits.",
     "GRC Q root moments are not P root moments; completed NWA approximation error is not original response; no prescribed-family intersection, endpoint, stronger all-scale susceptibility or primary-paper full reading by us."),
 10:("Entire historical TGT GRC review, raw367 main identity and parameter/limit/source-role checks. Canonical publication prefix independently removed in memory to match exactly.",
      "Historical TGT source and primary executions remain its own; zero new GRC or ancestor votes."),
 11:("Exact personal entire393 prior EIV-context math reading reused; current directed same-j/two-residual-source, base rho, full-field factorial moments, source-biased absolute J bound/log strengthening, GM/SP pool units, m and Gaussian certificate direction.",
      "Not a WPV independent review by us; WPV current authors root+selected remain separate from SSG/PPD author history; no Lq-for-Linfinity replacement, optimal predictor upper bound or positive J."),
 12:("Entire first formally delivered WPV complete nonauthor review143; all34 formula and unnumbered scopes, true pool/normalization/source-bias, finite/all-real limits and actual role/late-BFV records read.",
      "One main_frontier_audit WPV vote, not ours; no inheritance of its 87 bindings/179 or deeper checks/primary reading; selected matching metadata inspected only."),
 13:("Exact personal entire296 earlier independent PPD mathematical review target; current directed genuine padding/coarse field, fixed physical GM6 exterior square, original full pool moments and legal unit-noise J/gate/energy/limit contracts.",
      "No conditional resampling after integer selection; no IIC/adaptive GM marks; unscaled certificate decay does not bound optimal prediction; reciprocal W_E retained."),
 14:("Exact own complete197 frozen PPD report reused; current LF148–176 covers complete-record limits, N1 coordinate-versus-sample countability and historical source/late-FCC role precision.",
      "This is our existing one PPD vote, not a second vote; FCC/MPC review ownership and earlier unread SWQ/SCPP followed by actual posthandoff full readings retain their original times.")
}
roles = {
 1:"Peer334 packet root sole PRT author; source roles OPRM and RGT remain earlier.",
 2:"Peer334 packet root + explore_occupation OPRM proof authors.",
 3:"Peer334 frontier_review complete PRT reviewer; no PRT proof contribution recorded.",
 4:"Peer334 frontier_review complete OPRM reviewer.",
 5:"Peer334 packet root + explore_activation ICT proof authors.",
 6:"Peer334 frontier_review complete ICT reviewer; older AD2 review not ICT authorship.",
 7:"Peer334 explore_activation + packet root RGT proof authors; OPRM not yet received at formation.",
 8:"Peer334 explore_occupation RGT nonauthor reviewer, with separately disclosed old OPRM/AGO/AD2 author roles.",
 9:"Historical Ising333 packet /root sole GRC author; no identity inheritance from that root name.",
 10:"Historical /root/tgt_independent_review (TGT) GRC reviewer; its earlier NWA/SIE roles stay source-specific.",
 11:"Current /root + /root/selected_spin_route WPV proof authors; us earlier EIV context reader, not WPV reviewer.",
 12:"Current /root/main_frontier_audit sole complete WPV nonauthor reviewer; one old scoped vote.",
 13:"/root/selected_spin_route PPD author; root direction/scope coordination not proof author; us original complete PPD reviewer.",
 14:"/root/source_response_route own old PPD complete nonauthor report; N1 nonblocking precision retained."
}
reused_anchor_names = {11:'WPV_context_main',13:'PPD_main',14:'PPD_own_review'}
anchor_by_id = {r['id']:r for r in intake['personal_reuse_identity_checks']}
canonical = []
for r in intake['records']:
    rid = r['id']
    row = dict(canonical_id=rid,original_path=r['original_locator']['absolute_path'],
               local_copy=r['local_copy'],identity=r['identity'],handed_locator=r['original_locator'],
               current_identity_check='Both initial reception and direct recheck: exact original/copy bytes and identity fields, zero differences.',
               current_retrieval='Authorized local exact-object read; no own current network GET or full fixed-tree reconstruction.',
               actual_other_actor_reading_inherited=False,old_objects_modified=False)
    if rid.startswith('sources-'):
        i = int(rid.split('-')[1])
        reused = i in selected_ranges
        ranges = selected_ranges[i] if reused else full_ranges[i]
        row.update(tag=tags[i],object_type='mathematical main or complete mathematical review',
                   current_complete_body_read=not reused,
                   current_body_ranges=ranges,
                   current_selected_LF=sum(b-a+1 for a,b in ranges),
                   prior_personal_complete_body_read=reused,
                   prior_personal_complete_identity_anchor=anchor_by_id[reused_anchor_names[i]] if reused else None,
                   complete_personal_mathematical_scope_LF=r['identity']['LF'],
                   retained_mathematical_contract=contracts[i][0],
                   excluded_claims_and_role_expansions=contracts[i][1],
                   existing_author_reviewer_roles=roles[i],
                   current_own_new_review_votes=0,
                   underlying_external_primary_contact='No new primary-paper GET. Complete source/review arguments and their explicitly scoped quoted theorems are read, not all linked primary/ancestor bodies.',
                   complete_actual_reading_before_ACW_candidate=True)
    elif rid == 'evidence-01':
        row.update(tag='Root AGENTS exact30',object_type='instruction',
                   current_complete_body_read=True,current_body_ranges=[[1,30]],
                   current_selected_LF=30,retained_scope='Complete root instructions; no AGENTS2 or Forum original read.',
                   mathematical_body=False)
    else:
        ranges = projection['raw_evidence_ranges_actually_displayed'][rid]
        projected = {
          'evidence-02':'All noncollection headers and source_records 11 and12, exactly in direct-evidence-projection.json coverage_header/coverage_WPV_PPD_rows.',
          'evidence-03':'All noncollection headers and the three authorized matching PPD-main/PPD-review/root-AGENTS external rows.',
          'evidence-04':'All noncollection headers and seven matching directly authorized bound rows, including candidate main identity and complete-review identity.'
        }[rid]
        row.update(tag={'evidence-02':'WPV source coverage selected identity','evidence-03':'WPV external bindings selected identity','evidence-04':'WPV review freeze selected identity'}[rid],
                   object_type='identity/evidence only',mathematical_body=False,
                   current_complete_raw_body_read=False,current_raw_ranges=ranges,
                   current_semantic_projection=projected,projection_complete_read_LF=453,
                   projection_reading_is_shared_not_three_distinct_453_line_reads=True,
                   projection_file=str(HERE/'direct-evidence-projection.json'),
                   excluded_scope='No semantic claim for all unselected descendant records; no reexecution of all child bindings; no inherited source reading or votes.')
    canonical.append(row)

full_new = [r for r in canonical if r['canonical_id'].startswith('sources-') and r['current_complete_body_read']]
reuse = [r for r in canonical if r['canonical_id'].startswith('sources-') and r['prior_personal_complete_body_read']]
assert len(full_new)==11 and sum(r['identity']['LF'] for r in full_new)==2639
assert len(reuse)==3 and sum(r['identity']['LF'] for r in reuse)==886
assert sum(r['current_selected_LF'] for r in reuse)==496
role_anchors=[]
for r in intake['personal_reuse_identity_checks']:
    actual=identity(Path(r['path']).read_bytes())
    assert actual==r['identity']
    role_anchors.append(dict(**r,final_current_identity_matches=True))

scope = dict(kind='ACW independent old-source preparation: actual entire and selected reading only',
             actor='/root/source_response_route',created_utc=datetime.now(timezone.utc).isoformat(),
             own_UV_metadata_ordinal=4,opening_utc='2026-10-12T08:41:10.991058+00:00',
             candidate_received=False,candidate_body_formula_role_request_contact=False,topic_blind=False,
             source_locator=str(HERE/'old-source-preparation-locators.json'),
             canonical_count=len(canonical),mathematical_objects=14,instruction_objects=1,identity_only_objects=3,
             new_complete_mathematical_objects=11,new_complete_mathematical_LF=2639,
             personally_reused_complete_mathematical_objects=3,personally_reused_complete_mathematical_LF=886,
             current_directed_reuse_LF=496,total_personal_complete_mathematical_LF=3525,
             pure_locator_entire_read_LF=203,root_AGENTS_entire_read_LF=30,
             canonical_records=canonical,own_prior_role_identity_anchors=role_anchors,
             old_pair_identity_relation_file=str(HERE/'direct-source-verification.json'),
             selected_WPV_evidence_projection_file=str(HERE/'direct-evidence-projection.json'),
             selected_projection_actual_entire_read_LF=453,
             historical_boundary=[
              "The preceding peer audit did not read these four peer334 pairs. Their current full reading is new ACW preparation and does not backfill that audit.",
              "WPV393 was personally read in EIV context; the complete WPV143 review first formally arrived in these ACW old locators.",
              "PPD296 and our197 review are exact personal old reading; its formation-time FCC pending and later reviewed state remain distinct.",
              "RGT formation kept root moments conditional and had not received OPRM; PRT is the later same-family application.",
              "Author/past reviewer names across units and historical packets are not automatically the current parent or this agent.",
              "Our prior A1–A3 auxiliary ordinary-FK bounded-density transport is our own unreviewed proof, not a peer result or ACW contribution."
             ],
             forbidden_or_unopened_current_objects=[
              "ACW candidate main/formulas/conclusions/roles/request; no directory listing beyond the explicitly handed locator or sources.",
              "OV/root OV seed, MCE/MGC original or new bodies, RG original bodies and every unlisted new candidate remain unopened in this stage.",
              "Allowed ICT/RGT sources contain old MCE/MGC references/formulas; indirect contact is acknowledged. Older personal MCE/MGC review roles are not erased.",
              "No original Forum or AGENTS2; no received helper executed, imported or sourced."
             ],
             execution=dict(current_own_UV_metadata_runs_at_scope_creation=4,
                            current_navigation_display_clipping=1,clipping_recovered=True,
                            current_tool_orchestration_parse_failure=1,parse_failure_before_any_mutation=True,
                            shell_or_UV_command_failures=0,mathematical_programs=0,
                            received_helper_execution_import_source=0,current_network_GET=0,
                            remote_writes=0,old_object_writes=0),
             readiness='Old-source preparation only, pending immutable freeze and root actual intake. No ACW verdict or contribution.',
             original_problem='OPEN')
with (HERE/'source-scope.json').open('x',encoding='utf-8') as f:
    f.write(json.dumps(scope,ensure_ascii=False,indent=2)+'\n')
summary=dict(completed_utc=scope['created_utc'],own_UV_metadata_ordinal=4,
             canonical_count=len(canonical),math_full_new_count=11,math_full_new_LF=2639,
             math_prior_complete_count=3,math_prior_complete_LF=886,directed_LF=496,
             source_scope_identity=identity((HERE/'source-scope.json').read_bytes()),
             own_prior_identity_anchor_count=len(role_anchors),direct_relations=len(verification['direct_evidence_relations']),
             raw_GRC_prefix_bytes=verification['canonical_GRC_raw_relation']['removed_prefix_identity']['bytes'],
             differences=0,candidate_contact=False)
with (HERE/'scope-build-verification.json').open('x',encoding='utf-8') as f:
    f.write(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(summary,ensure_ascii=False))
