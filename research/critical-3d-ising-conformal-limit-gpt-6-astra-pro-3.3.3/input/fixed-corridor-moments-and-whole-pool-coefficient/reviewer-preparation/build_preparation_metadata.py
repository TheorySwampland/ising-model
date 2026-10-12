"""Fresh source_response_route metadata only. No mathematical execution."""
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

BASE = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route')
HERE = BASE / 'cmu-review-preparation'


def identity(path):
    raw = Path(path).read_bytes()
    raw.decode('utf-8')
    return {
        'bytes': len(raw), 'LF': raw.count(b'\n'), 'CR': raw.count(b'\r'),
        'final_LF': raw.endswith(b'\n'),
        'sha256': hashlib.sha256(raw).hexdigest(),
        'git_blob': hashlib.sha1(b'blob ' + str(len(raw)).encode() + b'\0' + raw).hexdigest(),
    }


def canonical_digest(value):
    raw = json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()
    return hashlib.sha256(raw).hexdigest()


def save(name, value):
    path = HERE / name
    if path.exists():
        raise FileExistsError(path)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n')


def declared_identity(record):
    source = record.get('identity', record)
    return {k: source[k] for k in ['bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob']}


def members(path):
    data = json.loads(Path(path).read_text())
    key = 'bound_files' if 'bound_files' in data else 'bound_objects'
    out = []
    for index, record in enumerate(data[key]):
        member_path = Path(record['path'])
        if not member_path.is_absolute():
            member_path = Path(path).parent / member_path
        out.append((index, member_path, record))
    return key, out


intake = json.loads((HERE / 'initial-intake.json').read_text())
checks = []
external = {}


def check(kind, label, value):
    checks.append({'kind': kind, 'id': label, 'equal': bool(value)})


def add_external(path, category):
    path = str(Path(path))
    if path not in external:
        external[path] = {'path': path, 'identity': identity(path), 'uses': []}
    if category not in external[path]['uses']:
        external[path]['uses'].append(category)


anchor_specs = {
    'ACW-personal-preparation': ('acw-review-preparation/source-scope.json', 'acw-review-preparation/preparation-freeze.json', 'canonical_records'),
    'FNC-personal-review': ('fnc-review/final-source-object-coverage.json', 'fnc-review/review-freeze.json', 'records'),
    'FNC-personal-preparation': ('fnc-review-preparation/source-scope.json', 'fnc-review-preparation/preparation-freeze.json', 'canonical_records'),
    'FEP-personal-source-record': ('original-positive-response-route/finite-energy-projection-candidate/source-identity-and-scope.json', 'original-positive-response-route/finite-energy-projection-candidate/candidate-freeze.json', 'records'),
}
anchors = []
anchor_data = {}
for label, (scope_rel, freeze_rel, key) in anchor_specs.items():
    scope_path, freeze_path = BASE / scope_rel, BASE / freeze_rel
    content = json.loads(scope_path.read_text())
    member_key, bound = members(freeze_path)
    found = [(i, row) for i, p, row in bound if p == scope_path]
    check('personal_scope_direct_frozen_member', label, len(found) == 1 and declared_identity(found[0][1]) == identity(scope_path))
    anchors.append({
        'id': label, 'scope_path': str(scope_path), 'scope_identity': identity(scope_path),
        'freeze_path': str(freeze_path), 'freeze_identity': identity(freeze_path),
        'scope_records_key': key, 'scope_direct_member_key': member_key,
        'scope_direct_member_index': found[0][0] if found else None,
        'scope_direct_member_index_base': 0,
        'use': 'Only this actor\'s explicitly selected old-source reading records. No new candidate proof or other actor reading is adopted.',
        'deep_ancestor_bindings_reexecuted': False,
    })
    anchor_data[label] = (scope_path, content, key)
    add_external(scope_path, 'personal_reading_scope')
    add_external(freeze_path, 'personal_scope_identity_authority')

fep_freeze = BASE / anchor_specs['FEP-personal-source-record'][1]
check('previous_formal_FEP_freeze_identity', 'FEP', identity(fep_freeze)['sha256'] == '5a265fbc88ceeb5200ae3d7eff412c4a8dc1ea898d0d7f1e73bffd6ab298ff81')

mapping = {}
for label, index in [('PRT-main',0),('OPRM-main',1),('PRT-review',2),('OPRM-review',3),('RGT-main',6),('RGT-review',7),('GRC-main',8),('GRC-review',9),('WPV-main',10),('WPV-own-review',11),('PPD-main',12),('PPD-complete-review',13),('agents',14)]:
    mapping[label] = ('ACW-personal-preparation', index)
for label, index in [('IRM-main',17),('IRM-review',18),('LH-main',19),('LH-review',20),('RPF-main',27),('RPF-own-review',50)]:
    mapping[label] = ('FNC-personal-review', index)
for label, index in [('MPC-main',23),('MPC-review',24)]:
    mapping[label] = ('FNC-personal-preparation', index)
for label, index in [('original-problem',5),('CFK-main',12),('CFK-review',13),('SSG-main',16),('SSG-review',17)]:
    mapping[label] = ('FEP-personal-source-record', index)

new_readings = {
    'bco-main': {'ranges': [[1,180],[181,328]], 'returns': ['babb90','f8f385']},
    'bco-review': {'ranges': [[1,163]], 'returns': ['7b4cda']},
    'qsr-main': {'ranges': [[1,258]], 'returns': ['468ccd']},
    'qsr-review': {'ranges': [[1,142]], 'returns': ['04c232']},
}
targeted = {label: [[1,32]] for label in ['LH-main','LH-review','IRM-main','IRM-review','MPC-main','MPC-review']}
targeted.update({'RPF-main': [[1,24]], 'RPF-own-review': [[1,24]], 'agents': [[1,30]], 'original-problem': [[1,18]]})

contracts = {
    'PRT': 'Same explicit E_eta family pays stated strict-range original-P moments and actual attachment Lq costs; no automatic uniform positive mass or response, no all-family intersection.',
    'OPRM': 'Original two ordered Gaussian priors and full physical kernel; collision-sensitive source moments in the stated strict ranges. No P-to-Q or arbitrary deleted-domain replacement.',
    'RGT': 'Conditional root-moment and original-density gate/response contracts keep r > q conjugate and all finite costs. Later OPRM input is not backdated into the original formation.',
    'GRC': 'Strict record-scale and proper-Q moment contracts, susceptibility envelopes and completed clock errors. Canonical 369-LF publication body retains its prior 335-byte prefix distinction from the older raw body.',
    'LH': 'Same completed late-chi measure; bounded-thinning minimal auxiliary hit; true second residual and external squared source weight; unchanged ordinary future. No positive native response theorem.',
    'IRM': 'Original input masks on the unchanged SQ corridor; bounded sector and whole-prior clauses have different precise assumptions. Positive retained completion mass is not a physical-variance excess.',
    'CFK': 'Exact current/colored physical kernel, source-biased two replicas, fixed finite then critical/full-source passage. Ordinary independently augmented FK is a different law.',
    'SSG': 'Original selected physical spins and original Gaussian observation with both priors and physical repeats. Full unselected signal does not automatically survive arbitrary selection.',
    'MPC': 'Mixed-source physical moments and legal same-pool Gaussian trial; raw current certificate decays under the stated bounded original completion density, without upper-bounding optimal prediction.',
    'PPD': 'Genuine integer padding under the specified parity condition, fixed original physical marks, GM external square, true K_G and unnormalized j. Pool units, zero W_E and all-real scope stay explicit.',
    'RPF': 'Specified parity-measurable IRM density and genuine padding pay a sufficient root-block route. Complete-root deletion keeps actual double-vacuum exterior only at that conditioning level. No inverse full-J bound.',
    'WPV': 'Full-pool response and source-biased colored variance with factorial moments; same original j and full physical kernel. Bounded selectors and actual observer units remain; no automatic Lq-to-pointwise upgrade.',
    'bco': 'True conditional antiferromagnetic component-color law, finite flip/cut certificate and actual-P weighted root response. Fixed-cut positive mass is unpaid; certificate equivalence is not a necessity for all pool response.',
    'qsr': 'For specified parity selectors with fixed 0 <= j <= B and uniform mass m0 > 0, one physical generating mark plus original pool moments gives a fixed-gate polynomial lower bound. The lower bound decays and pays no nonvanishing J.',
    'authority': 'Exact governing instructions or original problem only. Critical free nearest-neighbor Z3, fixed pure power, every real mesh, all Schwartz moments, unique non-Gaussian field and full conformal conclusion remain OPEN.',
}
roles = {
    'PRT': 'Historical peer334 /root proof author; historical frontier_review complete reviewer. This actor is a prior complete reader only.',
    'OPRM': 'Historical peer334 /root and explore_occupation proof authors; frontier_review complete reviewer. None of those old roles is inherited here.',
    'RGT': 'Historical peer334 explore_activation and /root proof authors; explore_occupation complete reviewer. This actor is a prior complete reader only.',
    'GRC': 'Historical Ising333 /root author and historical TGT reviewer as retained in the exact personal source record; neither is the current parent or this actor by name alone.',
    'LH': 'Historical /root/new_unit_intake sole new proof author; transport_review complete reviewer. Current root supplied no old proof step; this actor is a prior complete reader.',
    'IRM': 'Historical /root/foundation_audit sole author; /root/new_unit_intake complete reviewer. This actor does not inherit either historical role.',
    'CFK': 'Historical peer336 manuscript and endpoint-bridge complete reviewer. This actor is an earlier complete reader, not either original role.',
    'SSG': 'Current selected_spin_route sole new proof author with unavailable older SCL priority preserved; this actor old complete reviewer; root coordination only. The old vote is not multiplied.',
    'MPC': 'Current selected_spin_route sole new proof author; main_frontier_audit complete reviewer; root coordination and source/completeness work only. This actor is a prior complete source reader, not an MPC reviewer.',
    'PPD': 'Current selected_spin_route sole new proof author; this actor prior complete reviewer; root coordination only. Prior nonblocking N1 counting precision remains unchanged.',
    'RPF': 'Current selected_spin_route sole new proof author; main_frontier_audit complete reviewer; this actor earlier complete reader. Author/personal-preparation pending history precedes the later full review and acceptance.',
    'WPV': 'Current root and selected_spin_route proof coauthors; main_frontier_audit complete reviewer; this actor earlier complete main and review reader, zero new WPV vote.',
    'bco': 'Historical peer334 /root/explore_activation sole proof author; /root/explore_occupation complete reviewer. This stage is this actor\'s first complete direct reading, not an extra BCO vote.',
    'qsr': 'Historical peer334 /root sole proof author; /root/explore_occupation complete reviewer. Historical /root is not the current parent by label. This is a first complete source reading, not a QSR vote.',
    'authority': 'Governing instructions or original problem; no assigned mathematical proof or review role.',
}

records, projection = [], []
for source in intake['sources']:
    sid, path = source['id'], Path(source['original_path'])
    observed = identity(path)
    check('original_source_unchanged_since_initial_intake', sid, observed == source['identity'])
    add_external(path, 'handed_old_source')
    family = 'authority' if sid in ['agents','original-problem'] else sid.split('-')[0]
    row = {
        'id': sid, 'family': family, 'kind': 'instruction_or_problem' if family == 'authority' else 'old_mathematical_body_or_complete_review',
        'original_path': str(path), 'identity': observed, 'handed_locator': source['locator'],
        'authority': source['handed_authority'], 'direct_authority_member_index': source['direct_authority_member_index'],
        'direct_authority_member_index_base': 1,
        'retained_contract': contracts[family], 'exact_role_boundary': roles[family],
        'other_actor_reading_inherited': False, 'new_source_review_vote': 0,
        'current_targeted_old_body_ranges': targeted.get(sid, []),
    }
    if sid in new_readings:
        new = dict(new_readings[sid])
        copy = Path(source['new_local_copy'])
        check('new_source_copy_exact', sid, identity(copy) == observed)
        row.update({'current_category': 'first_complete_personal_mathematical_reading_in_this_preparation',
                    'current_complete_read': new, 'complete_personal_scope': [[1,observed['LF']]],
                    'new_local_copy': str(copy), 'personal_anchor': None})
    else:
        anchor_label, index = mapping[sid]
        scope_path, data, key = anchor_data[anchor_label]
        old = data[key][index]
        old_identity = declared_identity(old)
        if anchor_label == 'ACW-personal-preparation':
            copy = Path(old['local_copy'])
        elif anchor_label == 'FNC-personal-review':
            copy = scope_path.parent / old['retained_path']
        elif anchor_label == 'FNC-personal-preparation':
            copy = scope_path.parent / old['canonical_path']
        else:
            copy = Path(old['path'])
        if not copy.is_absolute():
            copy = scope_path.parent / copy
        check('personal_exact_prior_record_source_identity', sid, old_identity == observed)
        check('personal_exact_prior_body_copy', sid, identity(copy) == observed)
        add_external(copy, 'same_actor_prior_complete_body')
        pointer = f'/{key}/{index}'
        record_digest = canonical_digest(old)
        projection.append({'id': sid, 'anchor_id': anchor_label, 'scope_path': str(scope_path),
                           'pointer': pointer, 'canonical_record_sha256': record_digest, 'record': old})
        row.update({'current_category': 'prior_same_actor_complete_read_reused',
                    'current_complete_read': None, 'complete_personal_scope': [[1,observed['LF']]],
                    'new_local_copy': None,
                    'personal_anchor': {'id': anchor_label, 'scope_path': str(scope_path), 'pointer': pointer,
                                        'canonical_record_sha256': record_digest, 'exact_prior_copy': str(copy)},
                    'old_full_read_is_not_a_current_full_body_display': True})
    records.append(row)

for authority in intake['authorities']:
    path = Path(authority['path'])
    check('handed_old_authority_identity', authority['id'], identity(path) == authority['identity'])
    key, bound = members(path)
    by_path = {str(p):(i,row) for i,p,row in bound}
    for source in intake['sources']:
        if source['handed_authority'] == str(path):
            hit = by_path.get(source['original_path'])
            check('handed_source_direct_old_member', source['id'], hit is not None and declared_identity(hit[1]) == source['identity'])
    add_external(path, 'handed_identity_authority_direct_members_only')

locator_path = Path(json.loads((HERE / 'opening.json').read_text())['authorized_locator_original_path'])
check('pure_locator_original_exact_copy', 'locator', identity(locator_path) == identity(HERE / 'old-source-locators.json'))
add_external(locator_path, 'pure_old_locator_original')

differences = [r for r in checks if not r['equal']]
if differences:
    raise RuntimeError(json.dumps(differences, ensure_ascii=False))
now = datetime.now(timezone.utc).isoformat()
scope = {
    'actor': '/root/source_response_route', 'created_utc': now,
    'kind': 'CMU candidate-before-handoff independent old-source preparation',
    'CMU_author': '/root/main_frontier_audit', 'CMU_candidate_body_formula_roles_request_contact': False,
    'topic_blindness_claim': False, 'new_CMU_proof_contributions': 0, 'new_CMU_review_votes': 0, 'CMU_verdict': None,
    'old_locator_entire_LF_read': 593,
    'source_count': len(records), 'mathematical_object_count': sum(r['family'] != 'authority' for r in records),
    'prior_personal_complete_reused_objects': len(mapping),
    'prior_personal_complete_reused_mathematical_objects': sum(r['id'] in mapping and r['family'] != 'authority' for r in records),
    'new_complete_mathematical_objects': len(new_readings),
    'new_complete_mathematical_LF': sum(r['identity']['LF'] for r in records if r['id'] in new_readings),
    'current_targeted_prior_mathematical_LF': sum(b-a+1 for r in records if r['family'] != 'authority' for a,b in r['current_targeted_old_body_ranges']),
    'current_complete_prior_authority_LF': 48,
    'records': records, 'personal_reading_anchors': anchors,
    'projection_file': 'personal-reading-projection.json', 'projection_count': len(projection),
    'authority_scope': 'Five handed old freezes: exact current identity and only the 30 source-direct-member relations. No full unselected ancestor replay or inherited deep check.',
    'chronology': {
        'FEP_completed_frozen_and_formally_handed_before_CMU_opening': True,
        'FEP_scope_is_reading_evidence_only_not_a_new_unreviewed_CMU_mathematical_premise': True,
        'locator_own_main_or_review_language_refers_to_locator_author_not_this_actor': True,
        'old_RPF_pending_and_later_review_history_not_backfilled': True,
        'old_BCO_QSR_author_pending_headers_not_rewritten_from_later_reviews': True,
        'root_coordination_does_not_supply_or_replace_personal_old_reading': True,
    },
    'execution': {
        'mathematical_programs': 0, 'received_helper_execution_import_source_or_adaptation': 0,
        'remote_GET': 0, 'primary_GET': 0, 'remote_writes': 0, 'old_object_writes': 0,
        'own_metadata_command_failures': 0, 'orchestration_parse_failures': 1, 'display_clipping_episodes': 2,
        'adopted_semantic_fields_left_unrecovered': 0,
        'navigation_unneeded_487_path_inventory_not_claimed_read': True,
        'own_metadata_command_total_not_reconstructed_from_memory': True,
    },
    'original_problem': 'OPEN', 'external_binding_count': len(external),
    'external_bindings': sorted(external.values(), key=lambda r:r['path']),
}
save('personal-reading-projection.json', {'actor': '/root/source_response_route', 'created_utc': now,
    'canonicalization': 'UTF-8 JSON ensure_ascii=False, sorted keys, separators comma/colon',
    'kind': 'Exact 26 selected records from this actor\'s frozen old scopes; prior phases retained, no new old-source votes.',
    'record_count': len(projection), 'records': projection})
save('source-scope.json', scope)
save('preparation-verification.json', {'actor': '/root/source_response_route', 'verified_utc': now,
    'kind': 'Fresh text/path/hash and exact personal source projection checks only',
    'initial_intake_check_count': intake['check_count'], 'initial_intake_differences': intake['differences'],
    'check_count': len(checks), 'checks': checks, 'differences': differences,
    'full_ancestor_reexecution': False, 'mathematical_programs': 0,
    'received_helper_execution_import_source_or_adaptation': 0})
print(json.dumps({'source_count':len(records), 'own_prior_reuse':len(mapping), 'new_complete_math':len(new_readings),
 'new_complete_LF':scope['new_complete_mathematical_LF'], 'current_targeted_prior_math_LF':scope['current_targeted_prior_mathematical_LF'],
 'checks':len(checks), 'differences':differences, 'external_bindings':len(external), 'created_utc':now},ensure_ascii=False))
