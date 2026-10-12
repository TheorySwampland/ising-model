"""Own PCR preparation metadata and prose reading records; no received code or mathematics is run."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

DEST = Path('/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/pcr-review-preparation')
LTS = Path('/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/lts-review-author-acceptance')
FIELDS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')


def identity(path):
    path = Path(path)
    data = path.read_bytes()
    data.decode('utf-8')
    return {'bytes': len(data), 'LF': data.count(b'\n'), 'CR': data.count(b'\r'),
            'final_LF': data.endswith(b'\n'), 'sha256': hashlib.sha256(data).hexdigest(),
            'git_blob': hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()}


def write_new(name, value):
    with (DEST/name).open('x', encoding='utf-8') as stream:
        json.dump(value, stream, ensure_ascii=False, indent=2)
        stream.write('\n')


pause = json.loads((DEST/'pause-for-lts-author-response.json').read_text())
for item in pause['all_current_files_before_this_pause']:
    assert item['identity'] == identity(item['path'])
lts_freeze_id = identity(LTS/'acceptance-freeze.json')
assert lts_freeze_id['sha256'] == 'da083bb0310030f8cf4317f22439b4663706e83a82ffa76adc46ae7439d6dc60'
lts_freeze = json.loads((LTS/'acceptance-freeze.json').read_text())
resume = {
    'actor': '/root/main_frontier_audit',
    'resumed_utc': datetime.now(timezone.utc).isoformat(),
    'stage': 'PCR independent old-source preparation only, after completed LTS author response handoff',
    'prior_pause': {'path': str(DEST/'pause-for-lts-author-response.json'), 'identity': identity(DEST/'pause-for-lts-author-response.json')},
    'paused_11_file_identities_newly_rechecked': 11,
    'paused_file_differences': 0,
    'paused_records_modified': False,
    'completed_LTS_acceptance_freeze': {'path': str(LTS/'acceptance-freeze.json'), 'identity': lts_freeze_id},
    'LTS_formal_handoff_to_root_completed_before_resumption': True,
    'LTS_own_actual_role': 'Sole proof author; complete independent review read and accepted; zero extra review vote',
    'LTS_full_review_received_during_pause': True,
    'LTS_new_body_or_proof_repairs': 0,
    'LTS_acceptance_deep_binding_checks_not_reexecuted_here': True,
    'LTS_frozen_acceptance_scope': lts_freeze['author_decision'],
    'LTS_is_contact_history_not_additional_PCR_proof_input': True,
    'PCR_current_full_old_body_reads_precede_pause': {'new_QPF_objects': 3, 'LF': 649, 'exact_same_person_reuses': 16, 'reused_LF': 3688},
    'PCR_preparation67_and_execution25_first_full_readback_after_resumption': {'preparation_tool_chunk': 'b205fc', 'execution_tool_chunk': '6c508f'},
    'PCR_semantic_coverage_first_created_after_this_resumption': True,
    'historical_wording_clarification': 'The pre-pause execution draft used past tense for semantic coverage. The coverage file did not then exist: the actual pause and 11-file inventory correctly recorded it as pending. This new coverage is the first creation; the earlier draft remains unchanged.',
    'PCR_new_main_formulas_request_formation_freeze_read': False,
    'root_PCR_candidate_intake_read': False,
    'PCR_verdict': None, 'new_PCR_votes': 0, 'new_ancestor_votes': 0,
    'mathematical_programs': 0, 'received_helpers_executed_imported_sourced': 0,
    'current_PCR_failed_commands': 0, 'current_PCR_clipped_displays': 0,
    'other_stage_LTS_metadata_recoveries_not_reclassified_as_PCR': True,
    'original_problem': 'OPEN',
}
write_new('resume-after-lts-author-response.json', resume)

intake = json.loads((DEST/'source-intake-verification.json').read_text())
reuse = json.loads((DEST/'own-reuse-verification.json').read_text())
by_label = {item['label']: item for item in reuse['reuse_records']}
contracts = {
    1: ('Full exact root instruction reused from own frozen PGR source reading; uv-only Python, no mathematical or received-helper execution, peer/remote scope restrictions.', 'Governing source only; not a mathematical premise or a new instruction lookup.'),
    2: ('Original critical free nearest-neighbor Z3 target, fixed pure power, unique full-real-mesh S-prime limit, all Schwartz mixed moments, OS/clustering, non-Gaussianity and full conformal obligations.', 'Every original obligation remains OPEN; no source tail or completed-selector result closes it.'),
    3: ('Complete QPF1–33 and every unnumbered proof: original law and full initial current/mark/record/coin field; fair raw-color scan; signed mixed term versus nonnegative averaged feedback plus terminal pair; exact inclusive conditional potential; one source-bias factorial/exponential budget; both prefix cutoffs; finite-horizon terminal closure and Fatou; response-law finite/infinity marks; original unit-noise observer; complete critical and same-real-family order.', 'No positive J from retained mass, no stage/spatial confinement, no replacement of the original observer or selection, no pointwise identification of the signed mixed sample with the positive feedback sum.'),
    4: ('Complete 185-LF source_response independent review of QPF; all formulas, conditional fields, crossing-increment convention, terminal closure, constants, original Gaussian inputs, limits and source attribution.', 'One prior QPF scoped vote belongs to source_response. N1 is nonblocking immediate-source credit precision retaining MPC ancestry through FCC; no requested repair and no new QPF vote here.'),
    5: ('Complete QPF reviewer source/role scope, exact finite/direct-critical domains, initial versus later source stages and reported PT/RT/MH/NI/CM/B17 histories.', 'These accounts are indirect contact with the named ancestors, not new complete readings of their bodies or a replay of the reviewer formation. No old pending history is overwritten.'),
    6: ('Original natural sourced-plus-vacuum current-to-colored-FK/physical kernel, marked versus hidden source densities, complete rooted current counts and zero boundary, separate complete FK passage, and fixed summable-source restoration.', 'The base and augmentation kernels, full graph and actual residual sources remain distinct; no nonlocal connection passage from cylinder convergence alone.'),
    7: ('Complete old CFK review211 retained at its exact identity; precise parameters, marked/rooted versus unselected density scope and finite/critical/summable-source passage.', 'Old source proof scope is used; its PASS is neither a proof replacement nor a new reviewer vote.'),
    8: ('Complete personally reviewed FCC mixed first-sign expansion, raw-color coordinate monotonicity, nonnegative averaged coefficient, and distinction between current certificates and actual same-pool physical response.', 'A fixed full colored/coin sample may have signed mixed response. No raw-current certificate lower bound is reversed into an upper bound on actual prediction. MPC ancestry is retained.'),
    9: ('Own earlier complete nonauthor FCC review288; all 29 formulas, same original physical law, complete critical passage and observation/selector boundary.', 'Same continuing actor prior reading only, not a second current FCC review or another person reading inheritance.'),
    10: ('Complete PPD main296: genuine pool padding at its actual coarse field, original first/second pool moments, original target and unit-noise Gaussian statistic, untranslated Gaussian and full-real-scale restrictions.', 'The unselected homogeneous pool L2 bound is not an arbitrary finite-graph bound. Insert the selector cap only after the legitimate coarse conditioning/Jensen/integration argument.'),
    11: ('Complete PPD review197 read by this actor after its earlier LPO freeze, retained at the exact own PGR source path and identity.', 'The source_response reviewer owns its vote. Old LPO pending descriptions remain unchanged. Finite-record countability precision is not a probability-space identification for all infinite samples.'),
    12: ('Complete RPF main294: root-fusion coefficient rather than unjustified cluster-square monotonicity, actual IRM whole-hit/minimum-hit selection, both original priors and residual sectors, parity-field padding, ordinary-record measurability and cap restrictions.', 'No independent padding after conditioning on a richer integer-sensitive field; no improper deletion or replacement of true ordinary future.'),
    13: ('Own complete nonauthor RPF review200, with every displayed and unnumbered source/kernel/parity/critical/pool contract retained at exact identity.', 'No new RPF vote or reexecution of its entire old ancestor collection.'),
    14: ('Complete WPV main393: whole original response versus complete colored-FK variance, full-field moment proof with true replicas, costs and original j, and fixed-scale critical source restoration.', 'The whole-response-to-variance inequality remains in its proved direction; no converse or fixed-colored-sample positivity is assumed.'),
    15: ('Own complete nonauthor WPV review143, including its real late BFV review uptake and original law/observer/limit restrictions.', 'Prior exact personal understanding and one old vote only; no current independent WPV vote or inherited deep verification.'),
    16: ('Own complete ACW main310 and proof formation: whole-response bridge under actual attachment cost, original law/source bias/actual completed j, general Lq version and distinct cap-paid moment version.', 'A cost tail does not pay positive original J, positive selected mass or variance collapse. General Lq and cap-paid hypotheses must remain separate and on the same family.'),
    17: ('Complete source_response ACW review140, formally read and accepted earlier by this actor as sole ACW proof author.', 'The review belongs to its nonauthor reviewer; this actor is not that reviewer. Its scoped PASS and this preparation add no extra ACW or PCR vote.'),
    18: ('Complete SP main278 on ordinary completion, genuine padding, retained original integer answers, and the exact coarse parity conditioning used to pay padding.', 'The original count-sensitive selector is measurable on its own record, but no independent-padding claim is made after conditioning on every finer history field.'),
    19: ('Complete SP combined review239 retained from this same actor own earlier full source reading and exact PGR member join.', 'The combined review retains its actual versions and scope; its length and constituent topics do not create separate review votes.'),
}
new_reads = {
    3: {'full_LF': [[1,150],[151,280],[281,371]], 'tool_chunks': ['9b7ef5','c9c56b','c6ed75']},
    4: {'full_LF': [[1,185]], 'tool_chunks': ['a8387b']},
    5: {'full_LF': [[1,93]], 'tool_chunks': ['976828']},
}
records = []
for source in intake['source_records']:
    n = source['record']
    assert source['identity'] == identity(source['path'])
    if source['copy']:
        assert source['identity'] == identity(source['copy'])
    is_new = n in new_reads
    old = None if is_new else by_label[source['label']]
    records.append({
        'record': n, 'label_as_received': source['label'], 'path': source['path'],
        'identity': source['identity'], 'exact_copy': source['copy'],
        'old_authority': source['old_direct_authority'],
        'authority_member_pointer': '/source_records/'+str(n-1)+'/selected_original_binding in source-intake-verification.json',
        'same_actor_complete_body_understanding': True,
        'new_complete_read_in_this_PCR_preparation': is_new,
        'new_full_read_before_LTS_pause': new_reads.get(n),
        'prior_complete_LF_reused': None if is_new else source['identity']['LF'],
        'prior_same_person_exact_reading_join': old,
        'current_post_LTS_full_old_body_reread': False,
        'proof_or_governing_contract': contracts[n][0],
        'boundary_and_unpaid_inputs': contracts[n][1],
        'source_reader_or_prior_actual_role': 'New complete source reader; not QPF reviewer' if is_new else old['own_actual_role'],
        'body_reading_not_inferred_from_hash': True,
        'other_actor_reading_or_deep_checks_inherited': False,
        'new_ancestor_votes': 0,
        'PCR_new_candidate_not_used': True,
    })
coverage = {
    'actor': '/root/main_frontier_audit',
    'recorded_utc': datetime.now(timezone.utc).isoformat(),
    'stage': 'Actual completed old-source reading before any PCR candidate handoff',
    'formal_pure_locator_identity': intake['locator_identity'],
    'pure_locator_complete_read_LF': 245,
    'pure_locator_full_read_tool': '7386c4',
    'records': records, 'record_count': 19,
    'new_complete_source_objects': 3, 'new_complete_LF': 649,
    'same_person_prior_complete_objects': 16, 'prior_complete_LF_reused': 3688,
    'selected_old_authority_members': 19, 'old_authority_identities': 3,
    'own_prior_freeze_and_scope_pairs': 5,
    'role_labels_own_review_are_author_locator_labels_not_this_actor': True,
    'QPF_source_reader_not_an_independent_QPF_reviewer': True,
    'LTS_acceptance_pause_resumption_separate': True,
    'LTS_reception_not_a_PCR_proof_premise': True,
    'initial_pending_labels_preserved': True,
    'no_new_primary_or_repository_GET': True,
    'no_complete_replay_of_old_136_93_159_binding_sets': True,
    'proof_level': 'Read exact old source-level proofs; no new independent ancestor-primary audit',
    'PCR_new_main_formulas_request_formation_freeze_read': False,
    'root_PCR_candidate_intake_read': False,
    'PCR_verdict': None, 'new_PCR_review_votes': 0, 'PCR_proof_contributions': 0,
    'mathematical_programs': 0, 'received_helpers_executed_imported_sourced': 0,
    'original_problem': 'OPEN',
}
write_new('source-reading-coverage.json', coverage)
print(json.dumps({'resumed_utc': resume['resumed_utc'], 'pause_files_unchanged': 11,
                  'coverage_records': len(records), 'new_full_objects': 3, 'reused_full_objects': 16,
                  'differences': 0, 'PCR_candidate_contact': False}, ensure_ascii=False))
