"""Root-authored WPV staging seed: source identity and additive navigation only."""
from pathlib import Path
import hashlib
import json

ROOT = Path('/workspace/scratch/028fc82c1e64')
BASE = ROOT / 'oct11-root-continuation'
UNIT = 'research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3'
PACKAGE = 'input/whole-pool-response-and-original-colored-variance'
REPORT = 'continuation-whole-pool-response-and-original-colored-variance-2026-10-12.md'
mapping = json.loads((BASE / 'wpv-root-intake/original-binding-publication-map.json').read_bytes())
assert mapping['original_binding_count'] == 263
assert mapping['resident_extras_count'] == 68
assert mapping['all_identity_and_fileset_differences'] == 0


def identity(path):
    body = path.read_bytes()
    body.decode('utf-8', errors='strict')
    return {'bytes': len(body), 'LF': body.count(b'\n'), 'CR': body.count(b'\r'),
            'final_LF': body.endswith(b'\n'), 'sha256': hashlib.sha256(body).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(body)).encode() + b'\0' + body).hexdigest()}


groups = []
for group in mapping['original_packets']:
    if group['label'] == 'author':
        groups.append({k: group[k] for k in ('source_directory', 'freeze', 'expected_sha256', 'destination')})
        groups[-1]['role'] = 'Exact original WPV joint-author packet, including immutable zero-vote formation header and source chronology'
root_freeze = 'oct11-root-continuation/wpv-root-intake/reception-freeze.json'
rid = identity(ROOT / root_freeze)
assert rid['sha256'] == 'd487263e1696f92f5fc0bb7f2478eea493db5d6892c630fe40457e73ad7d6626'
groups.append({'source_directory': 'oct11-root-continuation/wpv-root-intake',
               'freeze': 'reception-freeze.json', 'expected_sha256': rid['sha256'],
               'destination': PACKAGE + '/root',
               'role': 'Root complete WPV coauthor reception and actual263 original binding mapping,22 bound; zero new independent votes'})

extras = list(mapping['publication_extra_files'])


def extra(source, destination, role):
    extras.append({'source': source, 'destination': destination, 'role': role,
                   'expected': identity(ROOT / source)})


extra('oct11-selected-spin-route/next-whole-pool-colored-variance/whole-pool-response-and-colored-fk-variance.md',
      'work/whole-pool-response-and-colored-fk-variance.md',
      'Exact canonical WPV joint-author main393; immutable formation header')
extra('oct11-main-frontier-audit/wpv-review/complete-independent-review.md',
      'work/review-whole-pool-response-and-colored-fk-variance.md',
      'Exact canonical complete WPV nonauthor review143, one stated-scope PASS')
extra('oct11-root-continuation/wpv-continuation-report.md', 'output/' + REPORT,
      'Current complete WPV adoption and mathematical-scope report; original problem OPEN')
extra('oct11-root-continuation/wpv-package-index.md', PACKAGE + '/index.md',
      'Precise full-packet reading entry')
for name in ('prepare_additive_batch.py', 'assemble_batch.py'):
    extra('oct11-root-continuation/plb-tools/' + name, PACKAGE + '/publication-metadata/' + name,
          'Root-authored exact staging metadata helper; no received-code execution or mathematical program')
extra('oct11-root-continuation/prepare_wpv_seed_metadata.py',
      PACKAGE + '/publication-metadata/prepare_wpv_seed_metadata.py',
      'Root-authored exact WPV seed generator; metadata only')
extra('oct11-root-continuation/discover_wpv_mapping_metadata.py',
      PACKAGE + '/publication-metadata/discover_wpv_mapping_metadata.py',
      'Root-authored prior exact-path publication discovery; metadata only, original helper bytes')
extra('oct11-root-continuation/wpv-staging-reference-display-recovery.json',
      PACKAGE + '/publication-metadata/staging-reference-display-recovery.json',
      'Actual post-root-freeze reference metadata clipping and complete intended-scope recovery; root freeze unchanged')
assert len(extras) == 77

entry = '**WPV 整个原池响应与完整 colored-FK 方差接续（2026-10-12）**：'
entry += '[报告](output/' + REPORT + ') · [完整包](' + PACKAGE + '/index.md)。'
entry += '原完整池系数的四符号恒等式、保留源偏置的上界及对数加强；一票完整非作者PASS、两位共同作者接受、0修补。实际正响应与固定质量等前提未支付，原题OPEN。\n\n'
paragraph = '已完整接收 WPV393 LF、34式及全部证明的独审，root/selected 两位共同作者均接受。整个原池系数由原完整着色方差与 Binder 缺陷控制，给出对数加强及条件性必要方差下限；原两prior、整数记录、实际密度和全部实尺度保持。单票PASS，0必改/阻塞/修补；未得到正响应、固定质量或最优预测上界，原题OPEN。'
heading = '## WPV 接续：整个原池响应与完整 colored-FK 方差\n\n'
navigation = []
for destination, blob, anchor, insertion in (
    ('ENTRY.md', 'd6ab8003d55530f0c68eeb59eb9113e067d15263',
     '**BFV 边界分量与原 colored-FK 方差接续（2026-10-12）**：', entry),
    ('README.md', '09d47fbfd7ab9c4c65943a5f0983c6c69acf8a20',
     '## BFV 接续：边界分量与原 colored-FK 方差',
     heading + paragraph + '[报告](output/' + REPORT + ') · [完整包](' + PACKAGE + '/index.md)。\n\n'),
    ('output/status.md', '6403022c4de1ed36961ae716a7d67e50d98b09f8',
     '## BFV 接续：边界分量与原 colored-FK 方差',
     heading + paragraph + '[报告](' + REPORT + ') · [完整包](../' + PACKAGE + '/index.md)。\n\n'),
):
    source = 'oct12-bfv-publication-v1/' + UNIT + '/' + destination
    assert identity(ROOT / source)['git_blob'] == blob
    assert (ROOT / source).read_text().count(anchor) == 1
    navigation.append({'destination': destination, 'baseline_source': source,
                       'expected_baseline_blob': blob, 'anchor': anchor, 'insertion': insertion})

seed = {'workspace': str(ROOT), 'unit_prefix': UNIT,
        'batch': 'WPV-v1 whole original pool response and complete colored-FK variance',
        'fixed_research_commit': 'c031a127d3637bc8b8a22c0dfd7d52843f11534f',
        'current_preparation_note': 'Actual main/root/research observation c031a127 and unchanged owned250cb41, with derived complete owned-map and 86 exact old external leaves checked; fresh actual parent/tree required before publication. No old backend full-stop claim.',
        'roles_and_adoption': {
            'WPV': {'authors': ['/root', '/root/selected_spin_route'],
                    'reviewer': '/root/main_frontier_audit', 'complete_review': 'PASS within stated scope',
                    'independent_votes': 1, 'mandatory': 0, 'blockers': 0, 'unresolved': 0,
                    'candidate_repairs': 0, 'both_actual_coauthor_acceptances_received': True},
            'root': 'Proof coauthor, complete reception and sole publisher; zero independent WPV votes.',
            'original_freezes': '45 author +100 preparation +87 review +31 selected acceptance =263 immutable original bindings;87 old-published and176 current-batch references. Root separate22-binding freeze.',
            'resident_extras': '22 preparation +37 review +9 author-acceptance files retained exactly; original absolute bindings are resolved by explicit map, never rebased.',
            'source_scope': 'Three exact original freeze copies retain their original contextual or authority roles; copying does not newly adopt child bindings or mathematics.',
            'scope': 'Full main393,34 formulas,13 continuous unnumbered ranges,10 requests. Actual complete components, two original priors, integer records, source bias, selected density, original Gaussian observer and all-real scales.',
            'history': 'All old pending-at-formation fields and actor-specific source readings and recoveries retained; later BFV publication and author acceptance are separate actual events.',
            'separate_research': 'EIV, ACW, GCV and current peer frontier audit keep separate authorship and actual pending/review state; no WPV vote transfer.',
            'original_problem': 'OPEN'},
        'generated_directory': 'oct11-root-continuation/wpv-generated',
        'output_directory': 'oct12-wpv-publication-v1',
        'remote_source_manifest': PACKAGE + '/source-manifest.json',
        'frozen_groups': groups, 'extra_files': extras, 'navigation': navigation}
target = BASE / 'wpv-publication-seed.json'
assert not target.exists()
target.write_bytes((json.dumps(seed, ensure_ascii=False, indent=2) + '\n').encode())
print(json.dumps({'seed': str(target), 'identity': identity(target),
                  'native_groups': len(groups), 'extras': len(extras), 'navigation': len(navigation),
                  'remote_mutations': 0, 'mathematical_program': False}))
