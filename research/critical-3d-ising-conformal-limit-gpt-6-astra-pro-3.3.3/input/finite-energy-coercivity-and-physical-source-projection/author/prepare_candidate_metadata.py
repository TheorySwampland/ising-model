"""Fresh FEP author metadata only; no mathematics or received-helper imports."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import re

HERE = Path(__file__).resolve().parent
ROUTE = HERE.parent
ACTOR_ROOT = ROUTE.parent
CLOSURE = ROUTE / 'source-completion-after-lqp'

def identity(path):
    data = Path(path).read_bytes()
    data.decode('utf-8')
    return {'bytes': len(data), 'LF': data.count(b'\n'), 'CR': data.count(b'\r'),
            'final_LF': data.endswith(b'\n'), 'sha256': hashlib.sha256(data).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()}

def projection_equal(actual, old):
    return all(actual.get(k) == v for k, v in old.items() if k in actual)

def canonical_digest(value):
    data = json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()
    return hashlib.sha256(data).hexdigest()

locator_path = CLOSURE / 'old-source-locators.json'
scope_path = CLOSURE / 'completed-source-scope.json'
closure_path = CLOSURE / 'preparation-freeze.json'
locator = json.loads(locator_path.read_text())
scope = json.loads(scope_path.read_text())
closure = json.loads(closure_path.read_text())
scope_by = {r['path']: (i, r) for i, r in enumerate(scope['records'], 1)}
member_by = {r['path']: (i, r) for i, r in enumerate(closure['bound_files'], 1)}
checks = []

def check(kind, label, equal):
    checks.append({'kind': kind, 'label': label, 'equal': bool(equal)})

anchors = {
    closure_path: '78f2df5520ff8dc97d63f10d3e60a34b0721c427b24d408479b27d25a662f2c2',
    locator_path: 'b66f86e7b29f4dc32b2122f6a4307797aa0992fabfdfd781cec07e156019c35c',
    scope_path: '250610c14b72afbf932e0789f08680416c8f9bb678d27bd18fa7837c3b5b4d45',
    ROUTE / 'pause-for-pcr-review/pause-freeze.json': '6b5ba9e113088725ecf4e053623b0dbb226bb63d29138ca63422f6392a2d35a7',
    ROUTE / 'pause-for-lqp-review/pause-freeze.json': 'ffb026c6dd18537a81f050116ca5a0687792194d31aff7135e5e9ff676336b48',
    ACTOR_ROOT / 'pcr-review-author-response/acceptance-freeze.json': 'a9c2242a7c8c6d7c3c24401610019d1eec014dccb3e502fb416ea14968691cc1',
    ACTOR_ROOT / 'lqp-review-author-response/acceptance-freeze.json': 'b26f94538aac6ce26fce56203520e2545488471e9c42e29b06ae7b50c7975656',
}
for path, expected in anchors.items():
    check('explicit frozen identity', str(path), identity(path)['sha256'] == expected)
for item in closure['bound_files']:
    check('source-closure direct member bytes', item['path'], projection_equal(identity(item['path']), item))

def source_family(label):
    if label.startswith('peer338-b23'):
        return 'B23'
    if label.startswith('peer338-b25'):
        return 'B25'
    if label in ('agents', 'original-problem'):
        return 'authority'
    return label.split('-')[0].split(' ')[0].upper()

uses = {
    'LTS': 'Adopt exact original local score, coin-noise, conditional-q witness, energy error and critical homogeneous budget; retain its proof ownership.',
    'GCV': 'Bounded dedup and maximal-projection priority only; no complete-graph theorem is a nearest-neighbor proof premise.',
    'CFK': 'Adopt exact complete current/colored-output construction, prescribed critical/full-source passage and nonnegative-source Wick contract.',
    'CCS': 'Adopt current-color source normalization and two-replica moment calculation before CC15; underlying coupling remains credited there.',
    'SSG': 'Adopt exact original physical h density, both prior/current/residual/completion laws and existing full unselected Gaussian signal for dedup.',
    'BFV': 'Adopt original full colored moment and physical projection scope, through exact old source identities.',
    'WPV': 'Adopt original complete colored variance and source moment scope; do not replace the actual selected law or kernel.',
    'EIV': 'Retain old original four-mark/even-overlap source scope and nonconclusions; no new EIV vote.',
    'B23': 'Complete bounded comparison and role/prefix history; ordinary independent FK and its decaying single-history floor are not FEP theorem premises.',
    'B25': 'Complete bounded comparison and role/prefix history; retained-outside additivity and six-query boundary are not FEP theorem premises.',
    'authority': 'Original governing instructions and OPEN problem scope, not a mathematical theorem.',
}
roles = {
    'LTS': 'main_frontier_audit proof author; selected_spin_route complete reviewer; this actor published-source reader, zero new vote.',
    'GCV': 'selected_spin_route proof author; main_frontier_audit complete reviewer; this actor bounded published-source reader, zero vote.',
    'CFK': 'Historical peer3.3.6 manuscript and endpoint-bridge complete reviewer; this actor earlier complete reader, not either original role.',
    'CCS': 'Historical peer3.3.6 manuscript and query-bridge complete reviewer; this actor earlier complete reader, not either original role.',
    'SSG': 'selected_spin_route proof author, earlier unavailable SCL priority retained; this actor old complete reviewer, root coordination only.',
    'BFV': 'selected_spin_route proof author; this actor old complete reviewer, no new vote.',
    'WPV': 'root and selected_spin_route proof authors; main_frontier_audit complete reviewer; this actor old complete reader.',
    'EIV': 'selected_spin_route proof author; this actor old complete reviewer, no new vote.',
    'B23': 'Historical peer338 root/linear_response author and root/Lacia reviewer; not current thread root; this actor reader, zero vote.',
    'B25': 'Historical peer338 root/linear_response author and root/b18_report reviewer; not current thread root; this actor reader, zero vote.',
    'authority': 'Governing or original problem object; no assigned proof role.',
}
rereads = {
    'CFK main': [[145, 170], [1, 32]],
    'CFK complete review': [[1, 32]],
    'CCS main': [[137, 184], [1, 32]],
    'CCS complete review': [[1, 32]],
    'SSG main': [[1, 76]],
}
records = []
for i, obj in enumerate(locator['objects'], 1):
    path = obj['path']
    actual = identity(path)
    si, old_record = scope_by[path]
    mi, member = member_by[path]
    check('locator current identity', obj['label'], projection_equal(actual, obj['identity']))
    check('canonical source current identity', obj['label'], projection_equal(actual, old_record['identity']))
    check('direct closure membership', obj['label'], projection_equal(actual, member))
    family = source_family(obj['label'])
    records.append({
        'index': i, 'label': obj['label'], 'family': family, 'path': path, 'identity': actual,
        'repository_ref': obj.get('repository_ref'), 'repository_path': obj.get('repository_path'),
        'old_closure_record_index': si, 'old_closure_record_canonical_sha256': canonical_digest(old_record),
        'old_closure_direct_member_index': mi,
        'exact_old_actual_read_scope': old_record['actual_mathematical_or_metadata_scope'],
        'old_stage': old_record['stage'],
        'personal_anchor': old_record.get('personal_anchor'),
        'personal_anchor_pointer': old_record.get('personal_anchor_pointer'),
        'additional_current_direct_ranges': rereads.get(obj['label'], []),
        'current_use': uses[family], 'roles': roles[family],
        'current_independent_source_votes': 0,
        'reading_not_inherited_from_another_actor': True,
    })

closure_evidence = [CLOSURE / name for name in [
    'old-source-locators.json', 'completed-source-scope.json', 'source-reading-completion.md',
    'final-readback.md', 'preparation-freeze.json', 'resumption.json']]
history_paths = [
    ROUTE / 'source-completion-after-pcr/formation-before-peer338.md',
    ROUTE / 'pause-for-pcr-review/pause-checkpoint.md',
    ROUTE / 'pause-for-pcr-review/pause-freeze.json',
    ROUTE / 'pause-for-lqp-review/pause-checkpoint.md',
    ROUTE / 'pause-for-lqp-review/pause-freeze.json',
    ROUTE / 'pause-for-lqp-review/formation-prefix-verification.json',
    ROUTE / 'source-preparation/own-reuse-projection.json',
    ACTOR_ROOT / 'pcr-review-author-response/acceptance-freeze.json',
    ACTOR_ROOT / 'lqp-review-author-response/acceptance-freeze.json',
]
history = [{'path': str(p), 'identity': identity(p), 'use': 'Immutable author formation, pause, personal-scope or response chronology only; no new mathematical premise and no deep descendant verification claim.'} for p in history_paths]
external_paths = sorted(set([o['path'] for o in locator['objects']] + [str(p) for p in closure_evidence + history_paths]))
external = [{'path': p, 'identity': identity(p)} for p in external_paths]
main = HERE / 'finite-energy-coercivity-and-original-physical-source-projection.md'
tags = re.findall(r'\\tag\{(FEP\d+)\}', main.read_text())
check('numbered text tags', main.name, tags == ['FEP' + str(i) for i in range(1, 29)])
now = datetime.now(timezone.utc).isoformat()
inventory = {
    'actor': '/root/source_response_route', 'created_utc': now,
    'kind': 'FEP-v1 direct old-source identity and actual personal reading scope',
    'source_closure': {'path': str(closure_path), 'identity': identity(closure_path)},
    'pure_old_locator': {'path': str(locator_path), 'identity': identity(locator_path)},
    'record_count': len(records), 'records': records,
    'new_source_body_GETs_after_closure': 0,
    'earlier_primary_scope': 'Only the exact old abstract/HTML ranges already recorded in the frozen closure; no full-paper proof reading or new primary theorem adoption.',
    'later_peer338_scope': 'B26-B29 titles/leaves only at fixed001942733d5887afa1094a05bf6793fb791b2a8a; no mathematical body use or global novelty claim.',
    'root_PCR_publication': 'Message-only; no current author GET of89bafaa4 or a83ffde3.',
    'source_closure_evidence': [{'path': str(p), 'identity': identity(p)} for p in closure_evidence],
    'history_objects': history,
    'external_binding_plan': external,
    'external_binding_count': len(external),
    'deep_ancestor_reruns_claimed': False,
    'mathematical_programs': 0, 'received_helper_execution_import_source': 0,
    'new_FEP_review_count': 0, 'new_FEP_verdict': 'not assigned', 'original_problem': 'OPEN',
}
verification = {
    'actor': '/root/source_response_route', 'verified_utc': now,
    'kind': 'Author metadata prefreeze, not proof or independent review',
    'main': {'path': str(main), 'identity': identity(main)},
    'numbered_text_tags': tags,
    'source_record_count': len(records), 'closure_direct_members_rehashed': len(closure['bound_files']),
    'explicit_frozen_anchors': len(anchors), 'external_binding_plan_count': len(external),
    'checks': checks, 'check_count': len(checks),
    'differences': [c for c in checks if not c['equal']],
    'source_scope_projection_policy': 'Exact frozen record digests plus complete own old read scopes and current new fields; no wholesale ancestor reading claim.',
    'old_source_or_remote_mutations': 0, 'mathematical_programs': 0,
}
for name, body in [('source-identity-and-scope.json', inventory), ('prefreeze-verification.json', verification)]:
    (HERE / name).write_text(json.dumps(body, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({'source_records': len(records), 'closure_members': len(closure['bound_files']),
                  'checks': len(checks), 'differences': len(verification['differences']),
                  'external_binding_count': len(external), 'main': identity(main)}, ensure_ascii=False))
if verification['differences']:
    raise SystemExit('metadata differences require explicit resolution')
