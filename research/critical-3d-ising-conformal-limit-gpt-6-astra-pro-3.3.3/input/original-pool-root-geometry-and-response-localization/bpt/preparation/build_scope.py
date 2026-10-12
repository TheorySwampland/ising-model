from pathlib import Path
from datetime import datetime, timezone
import json

# Self-written scope assembly only. No mathematical computation or received code.
OUT = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/bpt-review-preparation')
def read(name):
    return json.loads((OUT / name).read_text(encoding='utf-8'))

locator = read('old-source-locators.json')
intake = read('initial-intake.json')
personal = read('personal-reading-projection.json')
ledger = read('peer-ledger-requested-projection.json')
copies = {r['id']: r for r in intake['copies']}
relations = {r['id']: r for r in intake['authority_relations']}
prior = {r['source_id']: r for r in personal['records']}
identity_fields = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')

reads = {
 'agents': ([[1, 30]], ['27875f']),
 'original-problem': ([[1, 18]], ['fcfe30']),
 'bcr-main': ([[39, 94], [95, 167]], ['b3c58f', 'ce6f0b']),
 'bcr-review': ([], []),
 'rpc-main': ([[1, 155], [156, 298]], ['6af98c', '7aee30']),
 'rpc-review': ([[1, 136]], ['d04db4']),
 'bco-main': ([[13, 139], [286, 303]], ['ddcb83', '24be4d']),
 'bco-review': ([], []),
 'peer334-current-AGENTS': ([[1, 30]], ['768c87']),
 'peer334-current-ENTRY': ([[1, 40]], ['d9bd02']),
 'peer334-peer334-report': ([[1, 120], [121, 230]], ['2acbd0', '71eb44']),
 'peer334-peer334-ledger': ([], []),
 'peer334-ER': ([[1, 47]], ['551fdc']),
 'peer334-TR': ([[1, 70]], ['a4fcd8']),
 'peer334-GS': ([[1, 50]], ['655e1a']),
 'peer334-ARE-check': ([[1, 103]], ['15ebb5']),
 'peer334-ARE-author-acceptance': ([[1, 29]], ['850b25']),
 'peer334-DE': ([[1, 106]], ['56f90d']),
 'peer334-DE-check': ([[1, 62]], ['f32ff0']),
 'peer334-DE-author-clarification': ([[1, 49]], ['93c2eb'])
}
contracts = {
 'agents': 'Complete repository guide: read actual problem; autonomous natural mathematical work; equal read-only peer status; no AGENTS2. Current task permits only old-source preparation and local writes.',
 'original-problem': 'Original critical nearest-neighbor free zero-field Z3, fixed pure power normalization, unique all-positive-real-mesh random field, all real Schwartz mixed moments, same-field non-Gaussianity, OS including clustering and full admissible conformal covariance. OPEN.',
 'bcr-main': 'Full-root internal integer record plus double-zero boundary and all four original marks permits true exterior double-vacuum factorization. Specified original parity selectors remain measurable; conditional physical-kernel response retains common root color and exterior joint colors, outer V, lambda_B, original priors and complete-component passage.',
 'bcr-review': 'Complete matching BCR review retains finite/critical scope, real second residual source before full-root conditioning, both original priors, original Gaussian observer and all-real limits. Its historical main_frontier vote is not this reader\'s vote.',
 'rpc-main': 'Exact original internal parity reference, tanh(J)^2 double-even occupation before connectivity, normalized connected conditional weighting and root-geometry integral. Connection normalizer, p0(D), source weights, gate and j remain; pointwise support or finite-root positivity does not pay scale-uniform joint mass.',
 'rpc-review': 'Complete matching RPC review of all conditional normalizers, source/root weights, same selector, full physical kernel, fixed-hole critical passage and all-real family. The historical peer334 root review is nonauthor but explicitly had prefreeze mathematical contact.',
 'bco-main': 'Correct conditional antiferromagnetic exterior component-color law given uncolored graph; finite union cut flip odds and their local critical extension. Three probabilities p_D/p1/p2 and original j, lambda_B, mass, observer, priors stay distinct; fixed-cut lower bound is sufficient and not a whole-pool upper bound.',
 'bco-review': 'Complete matching BCO review preserves coefficient/cut factors, finite versus infinite local-flip construction, full current and source contracts and unpaid scale costs. Historical peer334 occupation vote is not this reader\'s vote.',
 'peer334-current-AGENTS': 'Complete current guide is byte-identical to handed agents30; no inherited peer reading and no AGENTS2.',
 'peer334-current-ENTRY': 'Navigation LF1-40 only. Reports already published ARE/DE and prior neighboring batches. Titles/summaries do not constitute underlying PRA/FCL/VAR or other peer proof reading.',
 'peer334-peer334-report': 'Complete published ARE/DE synthesis with accepted postfreeze GS coarse-threshold calibration and DE selected-measure clarification. Actual original augmentation kernel, same pre-color j and unpaid critical expectations remain. Comparison context, zero formal candidate votes.',
 'peer334-peer334-ledger': 'Only eighteen requested top-level identity/math/role/program fields and eight exact core publication mappings are read as structured fields. Old five-field mappings omit final_LF; current source final_LF separately checked. No remaining deep guard or full-ledger semantic reading inherited.',
 'peer334-ER': 'Exact edge-revelation squared-root-mass increment under the same original physical coins, with the whole current outside component. Auxiliary proof enumeration is not an extra actual observer clock. Same pre-color j is retained; no scale expectation is paid.',
 'peer334-TR': 'Finite quotient-tree color/coin probabilities factor exactly; minimal connecting tree and nonnegative arm enlargement give a tripod upper budget. No independent Bernoulli quotient, no product of correlated path events, no assumed path-sum finiteness.',
 'peer334-GS': 'Fine gate cost and two coarse deterministic-Gamma costs remain distinct formulas. The last-line gap and total-variance coarse costs have the same vanishing threshold only after the stated infinite critical positive-source calibration; fine joint cost not identified with them.',
 'peer334-ARE-check': 'Complete bounded paper check contributes the infinite-critical neighbor calibration and finite two-vertex zero-exterior-weight fixture after ARE freeze. The fixture is not a strictly positive Gaussian critical counterexample; no new formal candidate vote.',
 'peer334-ARE-author-acceptance': 'Complete historical activation author reception accepts the postfreeze coarse GS threshold calibration without rewriting frozen ARE. The fine joint expectation is kept separate; paper-check scope and contribution chronology remain.',
 'peer334-DE': 'Clipped one-endpoint path and distinct-endpoint tree probabilities bound the actual conditional augmentation excess, with diagonal terms handled separately. Budget is weakly at most the old global minimum, not necessarily strictly smaller. Original frozen selected-LHS measure notation is read with later clarification.',
 'peer334-DE-check': 'Complete bounded checker record finds the selected left expectation must be on barP=P K_G, while right raw budget is on P. It confirms weak comparison and two-component conditional exactness without paying actual critical budget or supplying a formal candidate vote.',
 'peer334-DE-author-clarification': 'Complete author acceptance keeps frozen DE untouched and states E_barP[j(augmented root square minus raw root square)] <= E_P[j B0], with the same pre-color j and truncation for unbounded nonnegative j. No automatic finite selected cost or new vote.'
}
roles = {
 'agents': 'Repository instruction source; current recipient full reader.',
 'original-problem': 'Original user problem; current recipient full reader, no replacement goal.',
 'bcr-main': 'Current-thread selected_spin_route source author; main_frontier_audit historical complete reviewer. Recipient previously read BCR as source and reviewed BFV, not BCR.',
 'bcr-review': 'main_frontier_audit BCR reviewer; recipient complete old-source reader only. Earlier pending state in personal preparation is preserved.',
 'rpc-main': 'Historical peer334 /root/explore_activation proof author, also historical BCO author; names do not transfer to current actors.',
 'rpc-review': 'Historical peer334 /root complete nonauthor reviewer with disclosed prefreeze contact; not current parent root and not recipient.',
 'bco-main': 'Historical peer334 /root/explore_activation sole new author; recipient first read full BCO in own CMU preparation.',
 'bco-review': 'Historical peer334 /root/explore_occupation complete reviewer; current recipient source reader only.',
 'peer334-current-AGENTS': 'Repository instruction source; current recipient full reader.',
 'peer334-current-ENTRY': 'Historical peer334 navigation; limited current reader, not review evidence.',
 'peer334-peer334-report': 'Historical peer334 root synthesis/DE author; ARE activation author, occupation postfreeze calibration, check_excess_budget notation finding retain their separate roles. Current recipient receives old comparison context.',
 'peer334-peer334-ledger': 'Historical peer334 source/formation record; every described remote action, actor reading and guard remains theirs.',
 'peer334-ER': 'Historical peer334 /root/explore_activation exploration author; no current BPT contribution.',
 'peer334-TR': 'Historical peer334 /root/explore_activation exploration author; no current BPT contribution.',
 'peer334-GS': 'Historical peer334 /root/explore_activation exploration author; later calibration credited to occupation separately.',
 'peer334-ARE-check': 'Historical peer334 /root/explore_occupation postfreeze bounded checker and calibration author; zero formal candidate votes.',
 'peer334-ARE-author-acceptance': 'Historical peer334 /root/explore_activation author reception, not a reviewer vote.',
 'peer334-DE': 'Historical peer334 /root DE exploration author, distinct from current parent root; no recipient proof contribution.',
 'peer334-DE-check': 'Historical peer334 /root/check_excess_budget bounded postfreeze checker and measure-notation finding author, not formal independent candidate vote.',
 'peer334-DE-author-clarification': 'Historical peer334 /root DE author acceptance of checker finding, not a new vote.'
}

records = []
for index, source in enumerate(locator['source_objects']):
    sid = source['id']
    ranges, returns = reads[sid]
    is_prior = sid in prior
    is_partial = sid in ('peer334-current-ENTRY', 'peer334-peer334-ledger')
    category = ('own_prior_complete_with_current_targeted_read' if is_prior and ranges
                else 'own_prior_complete_exact_reuse' if is_prior
                else 'current_required_limited_scope' if is_partial
                else 'current_complete_body')
    personal_ref = None
    if is_prior:
        p = prior[sid]
        personal_ref = {k: p[k] for k in ('family', 'scope_path', 'record_index_zero_based',
                         'record_canonical_sha256', 'personal_copy_path', 'copy_member_index_zero_based')}
        personal_ref['projection_file'] = 'personal-reading-projection.json'
        personal_ref['old_current_fields_are_historical_not_current_BPT_reading'] = True
    structured = None
    if sid == 'peer334-peer334-ledger':
        structured = {'projection': 'peer-ledger-requested-projection.json',
                      'full_projection_read': {'LF': 300, 'tool_chunk': 'ed9654'},
                      'top_level_keys': list(ledger['top_level_requested_fields']),
                      'mapping_ids': [r['id'] for r in ledger['mappings']],
                      'old_mapping_identity_fields': ['bytes', 'LF', 'CR', 'sha256', 'git_blob'],
                      'full_104_line_ledger_read_claimed': False}
    source_record = {
        'index_one_based': index + 1,
        'id': sid,
        'original_path': source['absolute_path'],
        'identity': {k: source[k] for k in identity_fields},
        'handed_locator': source.get('locator'),
        'use_class': source.get('use_class'),
        'reading_requirement': source['reading_requirement'],
        'category': category,
        'current_literal_body_ranges': ranges,
        'current_body_tool_chunks_in_range_order': returns,
        'current_structured_scope': structured,
        'own_exact_prior_complete_reading': personal_ref,
        'complete_personal_body_scope': [] if is_partial else [[1, source['LF']]],
        'reading_requirement_met': True,
        'retained_contract': contracts[sid],
        'roles_and_temporal_boundary': roles[sid],
        'current_exact_copy': copies.get(sid, {}).get('copy_path'),
        'direct_old_authority_relation': relations.get(sid),
        'source_metadata_provenance': ('Handed existing normalized full UTF8 body; Git blob recomputed locally from that body, not a new GET or server-returned blob field.' if index >= 8 else 'Handed existing old body with direct old frozen member; fixed ref is retained only where actually supplied in handed_locator; no new remote GET in this preparation.'),
        'no_other_actor_reading_or_vote_inherited': True,
        'new_source_review_votes': 0
    }
    records.append(source_record)

result = {
 'actor': '/root/source_response_route',
 'task': 'BPT candidate-before independent old-source preparation',
 'created_utc': datetime.now(timezone.utc).isoformat(),
 'locator': intake['locator'],
 'record_count': len(records),
 'classification': {'current_complete_body': 14, 'own_prior_complete_with_current_targeted_read': 2,
                    'own_prior_complete_exact_reuse': 2, 'current_required_limited_scope': 2,
                    'complete_personal_source_bodies': 18, 'reading_requirements_met': 20},
 'records': records,
 'handed_identity_anchors': [r for r in intake['objects'] if r['id'] in ('peer-intake', 'RPF-preparation')],
 'handed_anchor_scope': 'Current six-field identities and eight exact source members only; headers read at peer-intake LF1-70 and RPF-preparation LF1-55. No descendant guard or actor reading is adopted.',
 'personal_scope_anchors': personal['anchors'],
 'personal_scope_projection': {'path': 'personal-reading-projection.json', 'records': 4,
                              'complete_current_projection_read': {'LF': 294, 'tool_chunk': '4c0410'},
                              'deep_ancestor_guards_replayed': False},
 'current_metadata_readback': {
    'initial_intake': {'LF': 947, 'ranges': [[1, 320], [321, 640], [641, 947]], 'tool_chunks': ['3b070d', '0d0191', 'b8683c']},
    'opening': {'LF': 29, 'tool_chunk': '8b58fc'}
 },
 'phase_boundary': 'FEP response frozen and delivered before BPT directory opening; no BPT candidate handoff or candidate-directory listing in this stage.',
 'indirect_contact': 'Navigation/report mentions prior PRA/FCL/VAR and neighboring peer3310/peer338 batches; these are only indirect summaries here, not newly opened proof bodies or adopted premises.',
 'mathematical_work': 'Only understanding and retention of identified old proofs and accepted old clarifications. No new BPT formula, candidate conclusion, proof contribution or verdict.',
 'BPT_candidate_contact': False,
 'BPT_verdict': None,
 'new_BPT_votes': 0,
 'mathematical_programs': 0,
 'received_helper_execution_import_source_adaptation': 0,
 'new_remote_GETs': 0,
 'other_unit_or_old_object_writes': 0,
 'remote_writes': 0,
 'original_problem': 'OPEN'
}
path = OUT / 'source-scope.json'
with path.open('x', encoding='utf-8') as stream:
    stream.write(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({'created_utc': result['created_utc'], 'records': len(records),
                  'classification': result['classification'], 'BPT_candidate_contact': False}, ensure_ascii=False))
