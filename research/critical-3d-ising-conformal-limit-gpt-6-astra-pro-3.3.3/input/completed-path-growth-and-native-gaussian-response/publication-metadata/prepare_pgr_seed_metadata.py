"""Root-owned PGR exact additive staging configuration; metadata only."""
from pathlib import Path
import hashlib
import json

W = Path('/workspace/scratch/028fc82c1e64')
D = W/'oct11-root-continuation'
U = 'research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3'
P = 'input/completed-path-growth-and-native-gaussian-response'
REPORT = 'continuation-completed-path-growth-and-native-gaussian-response-2026-10-12.md'
mapping = json.loads((D/'pgr-root-intake/original-binding-publication-map.json').read_bytes())
assert mapping['original_binding_count'] == 330 and mapping['resident_extras_count'] == 130
assert mapping['all_identity_and_fileset_differences'] == 0

def identity(path):
    b = Path(path).read_bytes()
    b.decode('utf-8', errors='strict')
    return dict(bytes=len(b), LF=b.count(b'\n'), CR=b.count(b'\r'), final_LF=b.endswith(b'\n'),
                sha256=hashlib.sha256(b).hexdigest(),
                git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())

root_id = identity(D/'pgr-root-intake/reception-freeze.json')
assert root_id['sha256'] == '65f7a6e98ab07b8102c91f416af61934768a1b4b9ce06ae37fe8b6b96be748e3'
root_freeze = json.loads((D/'pgr-root-intake/reception-freeze.json').read_bytes())
assert root_freeze['bound_count'] == 27 and root_freeze['resident_files_including_freeze'] == 28
groups = [dict(source_directory='oct11-root-continuation/pgr-root-intake',
               freeze='reception-freeze.json', expected_sha256=root_id['sha256'],
               destination=P+'/root',
               role='Complete root PGR reception and330-binding map;27 bound/28 files; no new proof or vote')]
extras = list(mapping['publication_extra_files'])

def extra(source, destination, role):
    extras.append(dict(source=source, destination=destination, role=role, expected=identity(W/source)))

extra('oct11-selected-spin-route/next-actual-contact-growth-comparison/completed-path-growth-and-native-gaussian-response.md',
      'work/completed-path-growth-and-native-gaussian-response.md',
      'Exact PGR316 LF sole-author main;25 formulas, full unnumbered arguments and original formation retained')
extra('oct11-main-frontier-audit/pgr-review/complete-independent-review.md',
      'work/review-completed-path-growth-and-native-gaussian-response.md',
      'Exact complete PGR151 LF nonauthor review;one scoped PASS and0 candidate repairs')
extra('oct11-root-continuation/pgr-continuation-report.md', 'output/'+REPORT,
      'Complete PGR adoption, paid actual-pool finite-scale response and remaining original floor report')
extra('oct11-root-continuation/pgr-package-index.md', P+'/index.md',
      'Complete original packets, source scope and exact330-binding map entry')
for name in ('prepare_additive_batch.py', 'assemble_batch.py'):
    extra('oct11-root-continuation/plb-tools/'+name, P+'/publication-metadata/'+name,
          'Root-owned staging metadata helper completely read before use')
for name in ('prepare_pgr_seed_metadata.py', 'discover_pgr_mapping_metadata.py',
             'finalize_pgr_mapping_metadata.py', 'verify_pgr_preparation_metadata.py', 'pgr-packet-specs.json'):
    extra('oct11-root-continuation/'+name, P+'/publication-metadata/'+name,
          'Root-owned PGR exact publication metadata source or configuration')
assert len(extras) == 141

entry = '**PGR 完成路径增长与原池 Gaussian 响应接续（2026-10-12）**：'
entry += '[报告](output/'+REPORT+') · [完整包]('+P+'/index.md)。'
entry += '原始已回答路径块给出同一池系数与原 Gaussian 预测能量的显式正下界；固定正质量/有界密度族上的证书仍随尺度衰减。完整非作者PASS和作者接受，0候选修补；原题OPEN。\n\n'
heading = '## PGR 接续：完成路径增长与原池 Gaussian 响应\n\n'
summary = '完成接收PGR316 LF/25式、所有未编号证明、整篇独审及作者回应。实际current-dependent j的Bayes后验、原始padding和Gaussian剂量均保留；J及原池未归一化预测能量有显式有限尺度正证书，固定质量/密度条件下为1/(V lambda^(2/3))及alpha²/V²量级下界。统一正响应和原始族存在性仍待证明。单票PASS、0修补；原题OPEN。'
nav = []
for destination, blob, anchor, insertion in (
    ('ENTRY.md', '2974cdd870b9a5b9c373d8afaba7fd8ce92624b5',
     '**LTS 局部热得分与原始着色方差缺口接续（2026-10-12）**：', entry),
    ('README.md', '7365152ce5851e4b7a5b463fa0d0cc5286f8eca1',
     '## LTS 接续：局部热得分与原始着色方差缺口',
     heading+summary+'[报告](output/'+REPORT+') · [完整包]('+P+'/index.md)。\n\n'),
    ('output/status.md', 'bb36be8664095cef03c28992adcfeb591e348710',
     '## LTS 接续：局部热得分与原始着色方差缺口',
     heading+summary+'[报告]('+REPORT+') · [完整包](../'+P+'/index.md)。\n\n'),
):
    source = 'oct12-lts-publication-v1/'+U+'/'+destination
    assert identity(W/source)['git_blob'] == blob
    assert (W/source).read_text().count(anchor) == 1
    nav.append(dict(destination=destination, baseline_source=source, expected_baseline_blob=blob,
                    anchor=anchor, insertion=insertion))

seed = dict(workspace=str(W), unit_prefix=U,
    batch='PGR-v1 completed path growth and original Gaussian pool response',
    fixed_research_commit='6d6ea09d057b3b1418e4d7be1442cea269163f74',
    current_preparation_note='Actual fixed main, six small nontruncated tree frames and28 complete old UTF-8 responses checked; own91423fa75 unchanged from LTS receipt. Fresh parent and nonforce publication remain required; old backend full stop UNKNOWN.',
    roles_and_adoption=dict(
        PGR=dict(author='/root/selected_spin_route', reviewer='/root/main_frontier_audit',
                 independent_votes=1, complete_review='PASS within stated scope',
                 mandatory=0, optional_requested_revisions=0, blockers=0,
                 unresolved_mathematical_objections=0, candidate_repairs=0,
                 actual_complete_author_acceptance_received=True),
        root='Complete candidate/preparation/review/acceptance reception, direct identities and330-binding mapping, integration and sole publication; no new PGR proof or vote.',
        originals='Four unchanged packets:94+70+133+33=330 bindings;78+13+30+9=130 resident files. Root27 bindings/28 files.',
        mapping='290 current binding references,40 unchanged published references;28 exact old paths;8 standalone exact external copies. Original roles preserved.',
        scope='Full PGR316 LF,25 displays,all unnumbered arguments and10 requests;actual current-dependent precolor density and original observer.',
        direct_sources='CPG/GHSC original source geometry;SP/CFK completion and full physical kernel;MPC/SSG positivity and root prediction;PPD padding budget;IRM/LH conditional retained mass. Magnetic ghost-law contacts and optional infrared improvements not transplanted.',
        history='Original formations, pending openings, source role scopes and phase-specific metadata/display recoveries retained;0 candidate proof repairs.',
        consequence='Completed integer-record path block pays explicit positive J and original unnormalized Gaussian prediction lower certificates with exact mass,cap,pool and intensity costs.',
        remaining='Fixed-mass/bounded-cap certificates decay as1/(V lambda^(2/3)) andalpha²/V²;positive response floors,actual-family existence and original full-real-mesh conformal obligations remain unpaid.',
        original_problem='OPEN'),
    generated_directory='oct11-root-continuation/pgr-generated',
    output_directory='oct12-pgr-publication-v1',
    remote_source_manifest=P+'/source-manifest.json',
    frozen_groups=groups, extra_files=extras, navigation=nav)
target = D/'pgr-publication-seed.json'
with target.open('x', encoding='utf-8') as stream:
    stream.write(json.dumps(seed, ensure_ascii=False, indent=2)+'\n')
print(json.dumps(dict(path=str(target), identity=identity(target),
                     frozen_groups=1, extras=len(extras), navigation=len(nav), differences=0)))
