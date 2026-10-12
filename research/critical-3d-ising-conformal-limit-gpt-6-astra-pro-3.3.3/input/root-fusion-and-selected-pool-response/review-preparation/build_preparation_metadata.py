"""Self-authored documentary scope metadata; no mathematical computation."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

BASE = Path('/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/rpf-review-preparation')


def identity(path):
    data = path.read_bytes()
    data.decode('utf-8')
    return {'bytes': len(data), 'LF': data.count(b'\n'), 'CR': data.count(b'\r'),
            'final_LF': data.endswith(b'\n'), 'sha256': hashlib.sha256(data).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()}


def output_new(name, value):
    with (BASE / name).open('x', encoding='utf-8') as out:
        out.write(json.dumps(value, ensure_ascii=False, indent=2) + '\n')


contracts = {
    'LH': 'Actual realized loss, genuine original-heavy continuation, auxiliary signed source S triangle X with auxiliary vacuum second current, minimum-hit thinning and exterior source factors. No physical-response payment from hit positivity.',
    'IRM': 'Exact retained SQ corridor, bounded separated image, unchanged source/target masks and late horizon, actual completion, cap schedule, fixed xi sector and fixed K bound; positive-mass scope retained.',
    'OC': 'Complete original ordinary future through tau; realized loss finite measure versus predictable compensation; retain nominal policy and actual source/count law. No separate complete OC review newly obtained.',
    'IH': 'Original fixed-policy and prospective proper stop, full integer factorization and actual two residual sources, pre-separation completion and critical trace construction. No separate complete IH review newly obtained.',
    'CD': 'Crossing/proper T/prospective guard/answer priority, j<=min(xi,Lambda), actual ordinary residual vacuum law, fresh terminal covariance and variance transfer with their own law.',
    'CGP': 'Complete geometry, Holder/initial Lp/retained-mass accounting and signed plus-pinned sector; its changed pinned measure is not the actual C_G(N) physical response.',
    'CFK': 'Finite joint plus typed-FK tail, full integer components with zero crossing boundaries, actual critical complete-kernel passage, natural spin density. Entire review is 211 LF.',
    'NFK': 'Original Gaussian pair prior, natural dual-spin density relative to eta and fixed physical kernel; no replacement prior or reference independence under selected law.',
    'CCS': 'Finite integer splitting and component-q counting identities; these alone do not establish critical complete-connectivity identities. Independent full CCS reading was first done in own FCC preparation.',
    'SSG': 'Actual C_G(N), completed density/record and residual law, natural L2 bound, monochromatic block Gaussian sufficient statistic, exact original profile, m and B/m, all-R lower convolution comparison. No selected response surplus.',
    'NPF': 'Full terminal pool including isolates, original record-measurable loss and fresh H spin/contact/prediction budgets; no identification with actual full-G physical kernel.',
    'CMS': 'Full actual N component-square theorem allows nonnegative current-only j. Ordinary residual-vacuum bubble/loss use additionally requires complete-record measurable j.',
    'GM': 'GM5 positive-spectrum convolution upper for original G; fixed physical-source GM6 including collisions and B_K=G-G_{G\\K} deletion loss; literal original-prior smearing only. No new IIC/relative-root transfer.',
    'SG': 'Original critical all-integer susceptibility bound, MMS/IR and precise DCP scope, then floor-R Gaussian comparison to all real R; strict refinement main remains unread.',
    'MPC': 'Actual full-source/full-component physical kernel, raw-current d decay, mixed source/pool moments, bounded-j use and all-real susceptibility passage; own complete independent review reused.',
    'FCC': 'Original augmentation certificate, nonnegative mixed physical polynomial and four-distinct original current-component subpolynomial; no free native-response conclusion.',
    'PPD': 'Genuine padding conditional on coarse parity/target field, remove full-current j via fixed B before unselected conditional Jensen, original pool mass and V-squared mixed moment upper, unit-noise response J and denominator; J positivity/decay and mass-sector response remain unpaid.',
    'LPO': 'Actual legal one-answer (1,0) count law, original second residual source/future, positive minimum-hit j and fixed-record eta domination, exact full-pool posterior/Q. Original two-prior mass vanishes and witness is outside IRM retained positive-mass family.',
    'SP': 'Whole SP1-18 and all proofs: exact original coarse trace law, genuine independent double-even padding only given parity record, marked connected core, fresh H clearing/prediction, one-sided p factor and critical full-component/source passage. Combined review EJ/SR main bodies are not thereby adopted.',
    'AGENTS': 'Repository exploration restriction, no AGENTS2 for exploration agents, all Python through uv.',
    'original': 'Original actual Z3 critical-free fixed-power full-real-mesh conformal-limit obligation remains OPEN.'
}

data = json.loads((BASE / 'source-intake-and-reuse.json').read_text())
same_pool = json.loads((BASE / 'own-prior-evidence/same-pool-physical-preparation/source-coverage.json').read_text())
same_rows = {row['id']: row for row in same_pool['sources']}
rows = []
for source in data['source_objects']:
    item_id = source['id']
    math = item_id not in ['AGENTS', 'original-problem'] and not item_id.endswith('role-ledger')
    first = item_id in ['SP-main', 'SP-review']
    current_ranges = source.get('actual_current_complete_ranges', [])
    if item_id == 'GM-main':
        current_ranges = [[1, 90], [191, 201]]
    elif item_id == 'GM-review':
        current_ranges = [[1, 52]]
    elif item_id in ['AGENTS', 'SSG-role-ledger', 'PPD-role-ledger', 'LPO-role-ledger']:
        current_ranges = [[1, source['LF']]]
    prior = source.get('prior_own_scope_record')
    locator = source.get('fixed_locator')
    if not locator and isinstance(prior, dict):
        locator = prior.get('locator', prior.get('fixed_source_binding'))
    locator_note = 'Exact prior binding reused; no current whole-file remote GET.'
    if item_id in ['CMS-main', 'CMS-review']:
        ancestor = same_rows[item_id]
        locator = {'repository_ref': same_pool['fixed_ref'], 'repository_path': ancestor['repository_path'],
                   'git_blob': ancestor['git_blob']}
        locator_note = 'Expanded from this same preparer retained same-pool source coverage. Prior intermediate null is preserved in source-intake-and-reuse.json.'
    elif first:
        locator_note = 'This preparer independently returned complete UTF-8 at fixed10ca in this preparation; both bytes exactly equal the first-read received old copy.'
    elif not locator or not locator.get('repository_path', locator.get('url')):
        locator_note = 'Exact retained local immutable body and blob; no invented current publication path/ref. Original prior metadata preserved.'
    group = item_id.split('-')[0]
    role = 'Old-source reader, not author or new independent reviewer of this source.'
    if item_id in ['MPC-main', 'MPC-review', 'FCC-main', 'FCC-own-review', 'LPO-main', 'LPO-own-review']:
        role = 'This preparer previously completed and froze one nonauthor whole-manuscript review of this source. Its prior vote is not a new RPF or ancestor vote.'
    if item_id in ['AGENTS', 'original-problem'] or item_id.endswith('role-ledger'):
        role = 'Instruction, original-task or role provenance only; not a mathematical review vote.'
    if group in ['SSG', 'MPC', 'FCC', 'PPD', 'LPO']:
        author_boundary = 'Current selected_spin_route is the source new-proof author; root coordinates/publishes. Exact source ledger history remains unchanged.'
    elif group == 'CMS':
        author_boundary = 'Root and selected_spin_route are CMS coauthors; source_response_route is its prior independent reviewer. This preparer is a source reader.'
    else:
        author_boundary = 'Historical source identities remain as in their actual frozen body/review; no same-name identity or proof contribution inherited.'
    cumulative = bool(source.get('prior_personal_full') or first)
    rows.append({'id': item_id, 'object_kind': 'mathematical_main_or_complete_review' if math else 'role_instruction_or_problem',
                 'retained_copy': source['retained_copy'], 'original_copy_path': source['original_path'],
                 **identity(BASE / source['retained_copy']), 'locator': locator, 'locator_scope': locator_note,
                 'prior_personal_complete': bool(source.get('prior_personal_full')),
                 'prior_own_reading_evidence': source.get('scope_record_origin'),
                 'prior_exact_record': 'source-intake-and-reuse.json#source_objects/id=' + item_id,
                 'current_first_personal_complete_body': first,
                 'current_actual_body_ranges': current_ranges,
                 'current_full_body_read': sum(b - a + 1 for a, b in current_ranges) == source['LF'],
                 'cumulative_personal_complete_body': cumulative,
                 'current_scope': contracts[group], 'role': role, 'source_authorship_boundary': author_boundary,
                 'hash_checks_are_not_semantic_reading': True, 'new_review_vote': False})

new = data['new_PPD_review_source']
rows.append({'id': 'PPD-complete-review', 'object_kind': 'mathematical_main_or_complete_review',
             'retained_copy': new['retained_copy'], 'original_copy_path': new['original_path'],
             **identity(BASE / new['retained_copy']), 'locator': {'local_original': new['original_path'], 'git_blob': new['git_blob']},
             'locator_scope': 'Formally delivered after own LPO freeze; actual other reviewer immutable source, not a new remote GET.',
             'prior_personal_complete': False, 'prior_own_reading_evidence': None,
             'current_first_personal_complete_body': True, 'current_actual_body_ranges': [[1, 105], [106, 197]],
             'current_full_body_read': True, 'cumulative_personal_complete_body': True,
             'current_scope': 'Entire197 LF: all proofs, constraints, 27 formulas and ten-request conclusions, N1 finite records versus countable-product configuration precision, selected full-current B before coarse Jensen, physical moments, unit-noise denominator and unpaid J.',
             'role': 'Actual complete reading of source_response_route independent review. Its one scoped PASS is not this preparer vote; its author/primary/source readings are not inherited.',
             'source_authorship_boundary': 'PPD sole new-proof author selected_spin_route, root coordination, independent reviewer source_response_route.',
             'source_verdict_reported_as_other_reviewers': 'PASS within stated scope; 0 mandatory, 0 blocker, 0 repair; N1 nonblocking wording precision.',
             'hash_checks_are_not_semantic_reading': True, 'new_review_vote': False})

metadata_scopes = {
    'complete-independent-review.md': 'Entire1-197 in two consecutive body ranges; same object also recorded as mathematical source, not an additional reading count.',
    'source-reading-and-scope.md': 'Entire1-80; source_response actual scopes read as provenance, not transferred.',
    'contact-and-execution.md': 'Entire1-59; actual other-reviewer role, contact and metadata failures read, not my executions.',
    'final-readback.md': 'Entire1-19; original final freeze/body identity, not a retrospective edit to earlier stage receipt.',
    'formula-and-request-coverage.json': 'Entire1-625 displayed: all27 formulas,10 requests,15 unnumbered blocks and each field.',
    'source-object-coverage.json': 'Every header/end field and all49 source records plus12 prior evidence records structurally read. Recovery of clipped36-46 performed. No claim of continuous1375-LF raw display.',
    'posthandoff-source-intake.json': 'Entire1-144; four new941-LF SWQ/PT reads are the original reviewer readings, not mine. Navigation-only source normalization checks preserved.',
    'coverage-stage-receipt.json': 'Entire1-46; historical pre-final prose identities differ from final frozen identities by design; not current source hash mismatches.',
    'review-freeze.json': 'All header/end fields and every74 bound row structurally read, actual original bound bytes checked; no continuous762-LF raw-display claim.'
}
ppd_evidence = [{**record, 'current_actual_read_scope': metadata_scopes[Path(record['retained_copy']).name],
                 'other_reviewer_identity_not_inherited': True} for record in data['retained_PPD_review_evidence']]
own_evidence = [{**record, 'role': 'Same current preparer immutable prior evidence; inherited full reading not a new current whole-body reread.',
                 'current_read_scope': 'Exact identities and relevant source/role/primary fields read as recorded in this current preparation; other preserved prior fields retain earlier own-reading scope.'}
                for record in data['own_prior_evidence']]
math_rows = [r for r in rows if r['object_kind'] == 'mathematical_main_or_complete_review']
new_math = [r for r in math_rows if r['current_first_personal_complete_body']]
current_math_lf = sum(sum(b-a+1 for a,b in r['current_actual_body_ranges']) for r in math_rows)
result = {'kind': 'RPF old-source preparation before any candidate body/formula/roles/request receipt',
          'preparer': '/root/main_frontier_audit', 'compiled_utc': datetime.now(timezone.utc).isoformat(),
          'RPF_candidate_received_or_read': False, 'topic_known': True, 'topic_blindness_claim': False,
          'source_records': len(rows), 'copied_sources_directory_objects': 40, 'mathematical_objects': len(math_rows),
          'prior_personal_complete_mathematical_objects': sum(r['prior_personal_complete'] for r in math_rows),
          'first_personal_complete_mathematical_objects': len(new_math),
          'first_personal_complete_mathematical_LF': sum(r['LF'] for r in new_math),
          'current_targeted_other_mathematical_LF': current_math_lf - sum(r['LF'] for r in new_math),
          'current_all_actual_mathematical_body_LF': current_math_lf,
          'current_full_role_and_AGENTS_LF': 36+46+43+30,
          'PPD_review_contact_after_own_LPO_freeze': True,
          'PPD_review_preexisted_own_LPO_freeze_but_not_then_formally_received': True,
          'records': rows, 'new_PPD_review_metadata': ppd_evidence,
          'retained_own_prior_evidence': own_evidence,
          'immutable_freeze_checks': data['immutable_freeze_checks'],
          'actual_current_remote_operations': {'profile_identity': 1, 'whole_fixed_UTF8_source_GET': 2,
                                              'fixed_directory_metadata_GET': 1, 'retry': 0, 'network_failure': 0,
                                              'primary_GET': 0, 'remote_write': 0},
          'current_failures_and_recoveries': [
              'GM broad rg navigation clipped; exact needed main1-90/191-201 and review1-52 recovered; no other current full-read claim.',
              'Nested directory metadata diagnostic expanded and clipped; safe identity and two exact OC/IH locator rows recovered; raw URLs/profile expansion not archived.',
              'PPD source coverage aggregate clipped records36-46; every missing record field explicitly redisplayed before final structural coverage claim.',
              'AGENTS cat process creation failed because workdir used oct11-main_frontier_audit; correct oct11-main-frontier-audit then returned complete30LF. No write or failed mathematical check.',
              'First build_preparation_metadata.py invocation assumed old same-pool JSON field records; actual field is sources. KeyError occurred before any output file. Schema inspected and corrected in this unfrozen own script; no source edit or mathematical failure.'
          ],
          'primary_scope': {'new_primary_reading': False,
                            'same_person_DCP_provenance': 'own-prior-evidence/lpo-review-preparation/prior-primary-scope-clarification.json',
                            'scope': 'Own earlier DCP semantic33-141: setup/MMS/IR/Definition1.1/Theorem1.2 statement and full printed Theorem1.3 derivation through1.19. Not full paper or Theorem1.2 proof.',
                            'raw_primary_full_text_or_page_images_saved': False},
          'not_read_or_not_adopted': [
              'RPF candidate body, formulas, roles, review request; selected next-irm-minimum-hit-response and next-hv-weighted-variance-response; root MGC/MCE/mass-gate.',
              'Standalone full OC/IH reviews newly obtained this phase: none claimed. Their full main contracts plus actual complete LH/CD/CGP source reviews are the adopted scope.',
              'EJ/SR complete main bodies, despite reading combined P21 review; no theorem uptake from review alone.',
              'SP full recursive HP/NS/P17 ancestry newly audited: none claimed; direct source proof and original reviewed contract scopes only.',
              'SG strict-refinement main, full DCP Theorem1.2 proof and critical-continuity ancestry; no new full HJK/ADC/CT/Panis/Newman paper reading.',
              'Arbitrary full infinite configuration TV or padding independence after full-current selection.',
              'Any response positivity, RPF verdict or closure of original conformal-limit problem.'
          ], 'new_review_votes': 0, 'received_helpers_executed_or_imported': False,
          'mathematical_programs': 0, 'hashing_is_semantic_reading': False,
          'original_problem': 'OPEN'}
assert len(rows)==41 and len(math_rows)==36 and len(new_math)==3
assert result['prior_personal_complete_mathematical_objects']==33
assert result['first_personal_complete_mathematical_LF']==714
assert result['current_targeted_other_mathematical_LF']==153
output_new('source-reading-coverage.json', result)
print(json.dumps({k:v for k,v in result.items() if k in ['compiled_utc','source_records','mathematical_objects','prior_personal_complete_mathematical_objects','first_personal_complete_mathematical_objects','first_personal_complete_mathematical_LF','current_targeted_other_mathematical_LF','current_all_actual_mathematical_body_LF']},ensure_ascii=False))
