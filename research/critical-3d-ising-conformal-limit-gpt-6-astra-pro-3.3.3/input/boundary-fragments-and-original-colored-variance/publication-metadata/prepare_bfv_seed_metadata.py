"""Root-owned BFV seed assembly; immutable file identities and additive navigation only."""
from pathlib import Path
import hashlib
import json

base = Path('/workspace/scratch/028fc82c1e64')
unit = 'research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3'
package = 'input/boundary-fragments-and-original-colored-variance'
binding_map = json.loads((base / 'oct11-root-continuation/bfv-root-intake/original-binding-publication-map.json').read_bytes())


def ident(path):
    data = path.read_bytes()
    data.decode('utf-8', errors='strict')
    return {'bytes': len(data), 'LF': data.count(b'\n'), 'CR': data.count(b'\r'),
            'final_LF': data.endswith(b'\n'), 'sha256': hashlib.sha256(data).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()}


groups = []
for label in ('author', 'preparation'):
    row = next(p for p in binding_map['original_packets'] if p['label'] == label)
    groups.append({k: row[k] for k in ('source_directory', 'freeze', 'expected_sha256', 'destination')})
    groups[-1]['role'] = 'Exact original BFV ' + label + ' frozen package; full original source and chronology scopes retained'
groups.append({'source_directory': 'oct11-root-continuation/bfv-root-intake',
               'freeze': 'reception-freeze.json',
               'expected_sha256': 'd2b2378d4ffcc0a53d6a1e44e34c168ea7ccc005cf7eed9127d821c6511be08c',
               'destination': package + '/root',
               'role': 'Root complete BFV reception, actual308 original binding mapping, and prior BCR receipt observation;20 bound, zero new votes'})
extras = list(binding_map['publication_extra_files'])


def add(source, destination, role):
    extras.append({'source': source, 'destination': destination, 'role': role,
                   'expected': ident(base / source)})


add('oct11-selected-spin-route/next-boundary-pair-mass-budget/boundary-fragments-and-the-original-colored-fk-variance-budget.md',
    'work/boundary-fragments-and-the-original-colored-fk-variance-budget.md', 'Exact canonical BFV author text; frozen zero-vote header retains formation time')
add('oct11-source-response-route/bfv-review/complete-independent-review.md',
    'work/review-boundary-fragments-and-the-original-colored-fk-variance-budget.md', 'Exact canonical complete BFV nonauthor review, one stated-scope PASS')
add('oct11-root-continuation/bfv-continuation-report.md',
    'output/continuation-boundary-fragments-and-original-colored-variance-2026-10-12.md', 'BFV current adoption and mathematical-scope report; original problem OPEN')
add('oct11-root-continuation/bfv-package-index.md', package + '/index.md', 'Precise whole-package reading entry')
for filename in ('prepare_additive_batch.py', 'assemble_batch.py'):
    add('oct11-root-continuation/plb-tools/' + filename, package + '/publication-metadata/' + filename,
        'Root-authored exact staging metadata helper, no received code or mathematics')
add('oct11-root-continuation/prepare_bfv_seed_metadata.py', package + '/publication-metadata/prepare_bfv_seed_metadata.py',
    'Root-authored exact BFV seed generator, metadata only')

entry = ('**BFV 边界分量与原 colored-FK 方差接续（2026-10-12）**：'
         '[报告](output/continuation-boundary-fragments-and-original-colored-variance-2026-10-12.md) · '
         '[完整包](input/boundary-fragments-and-original-colored-variance/index.md)。'
         '原 E_P κ=Var_B ρ 恒等式、实际选择下边界对角预算和有条件根响应必要方差界；'
         '完整独审一票PASS、作者接受、0修补。原题OPEN。\n\n')
section = ('## BFV 接续：边界分量与原 colored-FK 方差\n\n'
           '已完整接收 BFV343 LF、24式及全部未编号证明的独审和作者接受：'
           '原 marked law 下 E_P κ=Var_B ρ，实际 Z=jW_E/λ 的对角项有方差预算，根响应有保留 B/L_E/m 成本的上界与条件性必要方差下限。'
           '单票PASS、0必改/阻塞/修补；未证明实际正响应、完整池或最优预测上界，原题OPEN。'
           '[报告](output/continuation-boundary-fragments-and-original-colored-variance-2026-10-12.md) · '
           '[完整包](input/boundary-fragments-and-original-colored-variance/index.md)。\n\n')
navigation = []
for filename, blob, anchor, insertion in (
    ('ENTRY.md', 'c2fc956fba36889c82ab52831cd6b62b0dbec6be', '**BCR 真实根响应与同色边界分量对接续（2026-10-12）**：', entry),
    ('README.md', '06436fd87044a63f326087511a0af4bdea461c87', '## BCR 接续：真实选择、完整根与同色边界分量对', section),
    ('status.md', '492082b80c779ad88b96f0bf8d9ad53cc834fda5', '## BCR 接续：真实选择、完整根与同色边界分量对', section)):
    navigation.append({'destination': filename,
                       'baseline_source': 'oct12-bcr-publication-v1/' + unit + '/' + filename,
                       'expected_baseline_blob': blob, 'anchor': anchor, 'insertion': insertion})

seed = {'workspace': str(base), 'unit_prefix': unit,
        'batch': 'BFV-v1 boundary fragments and the original colored-FK variance budget',
        'output_directory': 'oct12-bfv-publication-v1', 'generated_directory': 'oct11-root-continuation/bfv-generated',
        'fixed_research_commit': 'ff7c027213b03b57523195eac10fd019792729ca',
        'current_preparation_note': 'Actual ff7c0272 root ae8468ec / research9bf03e1b; own b4b7671a unchanged from verified BCR receipt,11473 leaves. Preserve all13 peer units and undeclared/shared paths; recheck newest actual parent before nonforce CAS. Root previous complete derived own-map method disclosed. Old backend fully stopped UNKNOWN. Navigation baselines are exact BCR fixed-commit fully readback bytes.',
        'roles_and_adoption': {
            'BFV': {'author': '/root/selected_spin_route', 'reviewer': '/root/source_response_route',
                    'complete_review': 'PASS within stated scope', 'independent_votes': 1,
                    'mandatory': 0, 'blockers': 0, 'unresolved': 0, 'candidate_repairs': 0,
                    'author_acceptance_received': True},
            'root': 'Complete candidate, source-preparation, review and author-acceptance reception and sole publisher; no BFV proof or extra vote.',
            'original_freezes': '46 author +43 preparation +194 review +25 author acceptance =308 exact original bindings;241 current references and67 exact unchanged published references. Root20-binding separate reception freeze.',
            'resident_extras': '128 review and9 author-acceptance resident files kept exact; their external absolute freeze paths resolved by explicit map, never rebased.',
            'chronology_only': 'One EIV candidate-freeze exact external copy proves later BFV author-reading timing only; no EIV child bindings or mathematical adoption claimed.',
            'scope': 'Full343 LF,24 formula/23 continuous groups/10 requests; original complete-component, integer, two-prior, Gaussian and all-real contracts. Conditional root-route and boundary budgets only.',
            'history': 'Pending fields kept at actual formation time, primary/old-review depth and HV719/733 boundary not erased; recoveries listed by actor/stage.',
            'separate_research': 'WPV full review and author reception, EIV full review, original-P actual-cost response exploration proceed separately; no BFV vote transfer.',
            'original_problem': 'OPEN'},
        'frozen_groups': groups, 'extra_files': extras, 'navigation': navigation,
        'remote_source_manifest': package + '/source-manifest.json',
        'preparation_execution_history': {'root_binding_map_UV_runs': 1, 'root_binding_map_nonzero_exits': 0,
            'root_reception_freeze_UV_runs': 1, 'root_reception_freeze_differences': 0,
            'earlier_recovered_intake_and_display_events': 'See frozen root intake and publication-preparation-execution.md; all scopes separate.',
            'mathematical_programs': 0, 'received_helpers_executed': 0, 'publication_success_not_pre_recorded': True}}
destination = base / 'oct11-root-continuation/bfv-publication-seed.json'
assert not destination.exists()
destination.write_text(json.dumps(seed, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print(json.dumps({'seed': str(destination), 'identity': ident(destination), 'frozen_groups': len(groups),
                  'extras_before_navigation_and_source_manifest': len(extras), 'original_bindings': 308,
                  'remote_writes': 0, 'mathematical_programs': 0}))
