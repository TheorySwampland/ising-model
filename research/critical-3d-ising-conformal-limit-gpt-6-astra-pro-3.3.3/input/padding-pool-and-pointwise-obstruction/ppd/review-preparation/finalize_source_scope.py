"""Own PPD old-source metadata only: identities, actual scope and copy readback.
No mathematical computation and no received code execution/import.
"""
from pathlib import Path
import collections
import datetime
import hashlib
import json

OWN = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route')
HERE = OWN/'ppd-review-preparation'

def identity(path):
    data = path.read_bytes()
    return {'bytes': len(data), 'LF': data.count(b'\n'), 'CR': data.count(b'\r'),
            'final_LF': data.endswith(b'\n'), 'sha256': hashlib.sha256(data).hexdigest(),
            'git_blob': hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()}

def readj(rel):
    return json.loads((HERE/rel).read_text())

first = readj('initial-source-receipt.json')
reuse = readj('own-source-reconciliation.json')
last = readj('fcc-review-intake.json')
prior = readj('own-history/mce-preparation-source-scope.json')

received_checks = []
for row in (first['FCC_rows']+[first['FCC_manifest']]+first['SP_rows']+
            [r for r in first['own_history_rows'] if r.get('copy_path')]+
            reuse['core_old_full_read_reuse']+reuse['extra_exact_retained_copies']+
            last['bound_objects']+[last['manifest_identity']]):
    src = Path(row.get('original_path') or row['source_path'])
    dst = Path(row['copy_path'])
    a = identity(src)
    assert identity(dst) == a, (src, dst)
    for k,v in a.items():
        assert k not in row or row[k] == v, (src, k)
    received_checks.append({'original': str(src), 'copy': str(dst.relative_to(HERE)),
                            'sha256': a['sha256'], 'match': True})

same_agent_extras = []
for a,b in [('source/AGENTS.md','received-fcc/sources/root-agents.md'),
            ('source/input/problem.md','received-fcc/sources/own-problem.md'),
            ('mce-review-preparation/received-mpc/candidate/mpc-source-manifest.json',
             'received-fcc/sources/mpc-source-manifest.json')]:
    old = OWN/a
    now = HERE/b
    assert identity(old) == identity(now)
    same_agent_extras.append({'own_original': str(old), 'copy': b, **identity(now), 'match': True})

full = {
 'source-reuse/SP.md': [[1,278]], 'source-reuse/SP-review.md': [[1,239]],
 'received-fcc/sources/gm-main.md': [[1,201]],
 'received-fcc/sources/gm-review.md': [[1,114]],
 'received-fcc/sources/npf-main.md': [[1,136]],
 'received-fcc/sources/npf-review.md': [[1,67]],
 'received-fcc/sources/root-agents.md': [[1,30]],
 'received-fcc/sources/own-problem.md': [[1,18]],
 'received-fcc/sources/ssg-roles.md': [[1,36]],
 'source-reuse/mpc-author-acceptance.md': [[1,15]],
 'source-reuse/mpc-source-clarification.md': [[1,23]],
 'own-history/mce-review-source-scope.md': [[1,86]],
 'received-fcc/augmentation-certificate-decay-and-four-component-pool-response.md': [[1,301]],
 'received-fcc/fcc-source-reading-and-contributions.md': [[1,49]],
 'received-fcc/fcc-complete-independent-review-request.md': [[1,25]],
 'received-fcc/fcc-author-readback.md': [[1,13]],
 'received-fcc/fcc-source-manifest.json': [[1,539]],
 'received-fcc/fcc-text-checks.json': [[1,82]],
 'received-fcc/fcc-freeze.json': [[1,381]],
 'received-fcc/fcc_metadata.py': [[1,159]],
 'received-fcc-review/complete-independent-review.md': [[1,288]],
 'received-fcc-review/source-reading-and-scope.md': [[1,93]],
 'received-fcc-review/contact-and-execution.md': [[1,52]],
 'received-fcc-review/final-readback-record.md': [[1,28]],
 'received-fcc-review/opening-contact.json': [[1,39]],
 'received-fcc-review/pre-freeze-integrity.json': [[1,75]],
 'received-fcc-review/review-freeze.json': [[1,754]],
 'received-fcc-review/formula-and-request-coverage.json': [[1,260],[261,519]],
 'received-fcc-review/source-object-coverage.json': [[1,530],[531,1060],[1061,1590]],
 'received-fcc-review/repository-locator-addendum.json': [[1,281]],
 'received-fcc-review/retained-own-evidence/fcc-preparation/independent-source-preparation.md': [[1,167]],
 'received-fcc-review/retained-own-evidence/fcc-preparation/contact-and-execution.md': [[1,50]],
 'received-fcc-review/retained-own-evidence/fcc-preparation/primary-source-provenance.json': [[1,97]],
}
targeted = {
 'received-fcc/sources/ssg-main.md': [[1,145],[347,421]],
 'received-fcc/sources/mpc-main.md': [[1,39],[124,232],[259,281]],
 'source-reuse/mpc-final-review.md': [[1,37],[105,191],[274,298]],
 'received-fcc/sources/cfk-main.md': [[1,36],[185,350]],
 'received-fcc/sources/cfk-review.md': [[1,27],[99,164],[189,211]],
 'source-reuse/IH.md': [[1,65],[97,146],[207,273]],
 'source-reuse/OC.md': [[1,124],[235,245]],
}

prior_by_sha = {}
for r in prior['MPC_bound_objects']:
    if r.get('personally_full_read_this_phase') or r.get('prior_personal_full_read_reused'):
        prior_by_sha[r['sha256']] = {
          'anchor': 'own-history/mce-preparation-source-scope.json#MPC_bound_objects',
          'old_local_path': r['local_path'],
          'old_phase_actual_ranges': r['current_read_ranges'],
          'old_phase_own_full_reuse': r['prior_personal_full_read_reused'],
          'note': 'These fields belong to the same reader\u2019s earlier MCE preparation, not current PPD rereading.'}
for r in reuse['core_old_full_read_reuse']:
    prior_by_sha[r['sha256']] = {
      'anchor': 'own-source-reconciliation.json#core_old_full_read_reuse',
      'name': r['name'], 'old_freeze': r['prior_freeze'],
      'scope': r['actual_prior_read_scope']}
for rel in ['source-reuse/mpc-final-review.md','source-reuse/mpc-review-source-scope.md',
            'source-reuse/mpc-review-execution.md','source-reuse/mpc-review-formula-coverage.json',
            'source-reuse/mpc-review-source-coverage.json','source-reuse/mpc-review-freeze.json']:
    prior_by_sha[identity(HERE/rel)['sha256']] = {
      'anchor': 'own-history/mce-preparation-source-scope.json#MPC_final_review_scope_record',
      'scope': 'Entire exact MPC final report and each formally requested scope/coverage/execution object personally read in the prior MCE preparation; no new vote.'}
for rel in ['source-reuse/mpc-author-acceptance.md','source-reuse/mpc-acceptance-freeze.json',
            'source-reuse/mpc-source-clarification.md','source-reuse/mpc-clarification-freeze.json',
            'source-reuse/actual-readback-and-integrity.json','source-reuse/source-identities.json']:
    prior_by_sha[identity(HERE/rel)['sha256']] = {
      'anchor': 'own-history/mce-review-source-scope.md#4',
      'scope': 'Own exact prior MCE postpreparation acceptance/clarification uptake; current extra displays are listed separately.'}

prior_by_sha[identity(HERE/'received-fcc/sources/mpc-author-freeze.json')['sha256']] = {
  'anchor': 'own-history/mce-preparation-source-scope.json#MPC_manifest_full_read_LF',
  'scope': 'Entire581-LF MPC author freeze was personally read in the prior MCE preparation; no current full redisplay.'}

retained = sorted(p for group in ['received-fcc','source-reuse','own-history','received-fcc-review']
                  for p in (HERE/group).rglob('*') if p.is_file())
by_sha = collections.defaultdict(list)
for p in retained:
    by_sha[identity(p)['sha256']].append(p)
canon = []
for sha,paths in sorted(by_sha.items(),key=lambda item: str(item[1][0])):
    rels = [str(p.relative_to(HERE)) for p in paths]
    displays = [{'path': r, 'ranges': full[r], 'kind': 'current_complete'} for r in rels if r in full]
    displays += [{'path': r, 'ranges': targeted[r], 'kind': 'current_targeted'} for r in rels if r in targeted]
    ident = identity(paths[0])
    for d in displays:
        for lo,hi in d['ranges']:
            assert 1 <= lo <= hi <= ident['LF'], (d,ident['LF'])
        if d['kind'] == 'current_complete':
            covered = {i for lo,hi in d['ranges'] for i in range(lo,hi+1)}
            assert len(covered) == ident['LF'], d
    if any(d['kind']=='current_complete' for d in displays):
        category = 'current_complete_semantic_read'
    elif displays:
        category = 'prior_own_complete_with_current_targeted_reread'
        assert sha in prior_by_sha, rels
    elif sha in prior_by_sha:
        category = 'prior_own_complete_reused_no_current_full_reread'
    else:
        category = 'retained_identity_only_no_current_full_semantic_claim'
    canon.append({'canonical_path': rels[0], 'same_byte_aliases': rels[1:], **ident,
                  'current_category': category, 'actual_current_body_displays': displays,
                  'earlier_same_reader_complete_scope': prior_by_sha.get(sha),
                  'alias_reading_rule': 'Same-byte aliases are identity reuse, not additional body displays.',
                  'received_helper_execution_or_import': False})

for rel in full | targeted:
    assert (HERE/rel).is_file(), rel

extra_notes = {
 'root_instruction_and_problem_display_paths': [str(OWN/'source/AGENTS.md'),str(OWN/'source/input/problem.md')],
 'root_instruction_display_note': 'Current full reads occurred at these own original paths; exact FCC aliases independently compared in this script.',
 'FCC_review_manifest_display_path': str(Path('/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/fcc-review/review-freeze.json')),
 'FCC_review_manifest_note': 'Complete original manifest was displayed before copying; identical current copy is the retained scope target.',
 'current_structured_own_history_reads': [
  'All16 core rows and keys in the old MCE scope, followed by the7 exact MPC-source/SSG/CMS/QAC rows by SHA; old scope fields remain phase-relative.',
  'Current source reconciliation and receipts parsed for every copy identity. First100LF of initial receipt and450–601 (request450–620 stopped at actual EOF601); first110LF of own reconciliation; first115LF of old MCE scope; first120LF of old MCE old-source-reuse displayed as metadata context, not complete body reads.'
 ],
 'FCC_review_metadata_not_whole_read': [
  'intake-receipt.json3861LF: independent byte receipt only; no literal full-display claim',
  'retained-own-evidence/fcc-preparation/source-reading-coverage.json961LF and freeze440LF: identity only; relevant role/source scope was personally read in its complete167LF preparation,50LF execution,97LF primary provenance and current1590LF object coverage',
  'intake_metadata.py158, review_coverage_metadata.py214, seal_metadata.py151: byte-bound only, not semantically read or executed',
  'retained-own-evidence/mpc-review/fixed-get-provenance.json196LF: identity only in this preparation'
 ],
 'directly_unread_mathematical_bodies': reuse['FCC_mathematical_source_bodies_not_directly_read'],
 'unread_mathematical_rule': 'These6 SWQ/SCPP/RP bodies are not adopted as direct sources. Neither author nor FCC reviewer reading is inherited.',
 'FCC_review_readback_EOF_note': 'Their table requested execution39–55; actual EOF52, actual response39–52 and later full52 read. This reader personally read the complete52-LF execution; no nonexistent53–55 counted.',
 'new_primary_GETs': 0,
 'primary_body_PDF_images_saved': False,
 'primary_scope': 'No new primary adoption. Own prior DSS finite signed-field/Cor1.3 proof scope; Newman printed pp1–3; DCP old observed setup/MMS-IR/Def1.1/Thm1.3 through(1.19) only. FCC reviewer HJK reading stays theirs.'}

scope = {
 'kind': 'Independent PPD old-source preparation after actual FCC final review and before any PPD candidate',
 'reader': '/root/source_response_route',
 'recorded_at_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
 'retained_file_count': len(retained), 'distinct_byte_object_count': len(canon),
 'reading_categories': dict(collections.Counter(r['current_category'] for r in canon)),
 'canonical_reading_records': canon, 'scope_notes': extra_notes,
 'old_history_freezes': [first['own_history_rows'][0],first['own_history_rows'][2]],
 'SP_fixed_identity_evidence': first['SP_rows'],
 'source_stage_boundary': {'initial_old_author_receipt_utc': first['receipt_at_utc'],
   'final_FCC_review_receipt_utc': last['review_receipt_utc'],
   'FCC_review_status_now': 'Actual complete final review288LF PASS within stated scope,0 mandatory/blocker/repair; one main_frontier_audit vote,0 votes by this preparer.',
   'PPD_body_formulas_or_mass_gate_or_LPO_contact': False,
   'earlier_pending_stage_files_preserved': True},
 'new_proof_contributions': [], 'new_candidate_or_ancestor_votes': 0,
 'mathematical_programs': False, 'received_helpers_executed': False,
 'new_remote_GETs': 0, 'original_problem': 'OPEN'}
for name,obj in [
 ('source-scope.json',scope),
 ('final-source-integrity.json',{'checked_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
   'copy_comparison_rows':received_checks,'copy_comparison_count':len(received_checks),
   'additional_same_agent_comparisons':same_agent_extras,'differences':0,
   'SP_fixed_tree_identity_unchanged':
     all(identity(Path(first['fixed_tree_identity']['path']))[k]==first['fixed_tree_identity'][k]
         for k in ['bytes','LF','CR','sha256','git_blob']),
   'old_full_freeze_member_sets_not_reaudited_here':True,
   'metadata_is_not_mathematical_validation':True})]:
    out=HERE/name
    assert not out.exists(), out
    out.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')

print(json.dumps({'retained_files':len(retained),'distinct_byte_objects':len(canon),
 'current_complete_distinct_objects':sum(r['current_category']=='current_complete_semantic_read' for r in canon),
 'comparison_rows':len(received_checks),'same_agent_extra_comparisons':len(same_agent_extras),'differences':0,
 'source_scope_LF':identity(HERE/'source-scope.json')['LF']},ensure_ascii=False))
