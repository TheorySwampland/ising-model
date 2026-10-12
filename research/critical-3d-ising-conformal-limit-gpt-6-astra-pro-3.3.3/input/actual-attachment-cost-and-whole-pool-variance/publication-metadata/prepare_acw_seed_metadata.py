"""Root-owned ACW exact additive staging seed; metadata only."""
from pathlib import Path
import hashlib
import json

W = Path('/workspace/scratch/028fc82c1e64')
D = W/'oct11-root-continuation'
U = 'research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3'
P = 'input/actual-attachment-cost-and-whole-pool-variance'
REPORT = 'continuation-actual-attachment-cost-and-whole-pool-variance-2026-10-12.md'
mapping = json.loads((D/'acw-root-intake/original-binding-publication-map.json').read_bytes())
assert mapping['original_binding_count'] == 217 and mapping['resident_extras_count'] == 126
assert mapping['all_identity_and_fileset_differences'] == 0

def identity(path):
    b = Path(path).read_bytes()
    b.decode('utf-8', errors='strict')
    return dict(bytes=len(b), LF=b.count(b'\n'), CR=b.count(b'\r'), final_LF=b.endswith(b'\n'),
        sha256=hashlib.sha256(b).hexdigest(),
        git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())

root_id = identity(D/'acw-root-intake/reception-freeze.json')
assert root_id['sha256'] == 'bc4d35f57a594cef3da962348dee933f99b125c0bcec21f1e32260b6e3a1d65e'
groups = [dict(source_directory='oct11-root-continuation/acw-root-intake',
    freeze='reception-freeze.json', expected_sha256=root_id['sha256'], destination=P+'/root',
    role='Root complete ACW reception and217-binding map;26 bound; no new proof/vote')]
extras = list(mapping['publication_extra_files'])

def extra(source, destination, role):
    extras.append(dict(source=source, destination=destination, role=role, expected=identity(W/source)))

extra('oct11-main-frontier-audit/next-original-p-response-frontier/actual-attachment-cost-and-whole-pool-variance.md',
      'work/actual-attachment-cost-and-whole-pool-variance.md',
      'Exact canonical ACW310 sole-author main,27 formulas; original formation header retained')
extra('oct11-source-response-route/acw-review/complete-independent-review.md',
      'work/review-actual-attachment-cost-and-whole-pool-variance.md',
      'Exact canonical complete ACW140 nonauthor review; one scoped PASS,0 revisions/repairs')
extra('oct11-root-continuation/acw-continuation-report.md', 'output/'+REPORT,
      'Responsible ACW mathematical adoption, actual cost and original-gap report')
extra('oct11-root-continuation/acw-package-index.md', P+'/index.md',
      'Complete packet and source reading entry')
for name in ('prepare_additive_batch.py', 'assemble_batch.py'):
    extra('oct11-root-continuation/plb-tools/'+name, P+'/publication-metadata/'+name,
          'Root-owned staging metadata helper fully read before use')
for name in ('prepare_acw_seed_metadata.py', 'discover_acw_mapping_metadata.py', 'acw-packet-specs.json'):
    extra('oct11-root-continuation/'+name, P+'/publication-metadata/'+name,
          'Root-owned ACW exact publication configuration and metadata source')
assert len(extras) == 135

entry = '**ACW 实际 attachment 成本与完整原池方差接续（2026-10-12）**：'
entry += '[报告](output/'+REPORT+') · [完整包]('+P+'/index.md)。'
entry += '原完成密度的有限Lq估计与同原P池矩给出两种真实成本约束；同族正归一化响应与方差坍缩才迫使成本增长。完整非作者PASS、作者逐项接受、0数学修补；原题OPEN。\n\n'
heading = '## ACW 接续：实际 attachment 成本与完整原池着色方差\n\n'
summary = '已完整接收ACW310 LF、27式、全证明、完整独审及作者接受。真实两原先验、整数completion、原池和全图kernel保持；源偏置Hölder估计扩展到有限Lq密度，两个成本版本保留不同cap依赖及实际m²归一化。正响应下界、完成质量、成本控制及全实网格原题仍待证明。单票PASS、0候选修订；原题OPEN。'
nav = []
for destination, blob, anchor, insertion in (
    ('ENTRY.md', 'a75235b067505ac37422a136c0da172b7c6b88fc',
     '**GCV 高斯磁化与完整着色 FK 方差缺口接续（2026-10-12）**：', entry),
    ('README.md', 'c8ed776946c8c3481cf2d532330d4ba9b3e1de48',
     '## GCV 接续：高斯磁化与完整着色 FK 方差缺口',
     heading+summary+'[报告](output/'+REPORT+') · [完整包]('+P+'/index.md)。\n\n'),
    ('output/status.md', 'df608c8dececd51e1da69f31b9b30f1b0b14ed3b',
     '## GCV 接续：高斯磁化与完整着色 FK 方差缺口',
     heading+summary+'[报告]('+REPORT+') · [完整包](../'+P+'/index.md)。\n\n'),
):
    source = 'oct12-gcv-publication-v1/'+U+'/'+destination
    assert identity(W/source)['git_blob'] == blob
    assert (W/source).read_text().count(anchor) == 1
    nav.append(dict(destination=destination, baseline_source=source,
        expected_baseline_blob=blob, anchor=anchor, insertion=insertion))

seed = dict(workspace=str(W), unit_prefix=U, batch='ACW-v1 actual attachment cost and whole-pool colored variance',
    fixed_research_commit='f96c15b9c16dc8977d615bac62d3fb0828b71c5e',
    current_preparation_note='Actual current main/root63a11/research61ba99/ownf024f9 checked; own unchanged from complete GCV receipt15ccee. Complete own14024 entries/12181 blobs and8 exact old original paths checked. Re-read actual latest main before nonforce expected-parent CAS; old backend full-stop UNKNOWN.',
    roles_and_adoption=dict(
        ACW=dict(author='/root/main_frontier_audit', reviewer='/root/source_response_route',
            independent_votes=1, complete_review='PASS within stated scope', mandatory=0,
            optional_requested_revisions=0, blockers=0, unresolved_mathematical_objections=0,
            candidate_repairs=0, actual_complete_author_acceptance_received=True),
        root='Full reception, actual direct identity/source checks, integration/publication; no new ACW proof or independent vote.',
        originals='Four unchanged frozen packets:34+56+93+34=217 bindings;28+34+54+10=126 resident files. Root freeze26 bindings/27 files.',
        mapping='195 current references and22 unchanged published references;8 exact old original paths;4 exact additional original copies retain their precise proof/evidence/contact roles.',
        scope='Complete ACW310/27 formulas,20 continuous prose groups,10 requests. Original law, two priors, integer completion and physical kernel; actual density and unselected pool norms; finite admitted attachment cost.',
        direct_sources='WPV/PPD/GRC and exact OPRM/PRT/ICT/RGT contracts, including full original-P root moments and actual allocation cost. Individual reading and direct source/returned-blob checks remain actor-specific.',
        history='Initial external aggregate-count correction and inverse source-scope label history preserved; author uptake label and recovered section description made precise before its freeze;0 proof repairs.',
        consequence='Same-family positive liminf of absolute original coefficient divided by actual mass plus colored/Binder collapse implies actual cost divided by mass squared diverges. No positive coefficient or mass is supplied.',
        remaining='Positive actual original-pool response, native Gaussian surplus, actual mass/cost control, original variance floor and full real-mesh conformal limit remain unpaid.',
        original_problem='OPEN'),
    generated_directory='oct11-root-continuation/acw-generated', output_directory='oct12-acw-publication-v1',
    remote_source_manifest=P+'/source-manifest.json', frozen_groups=groups, extra_files=extras, navigation=nav)
target = D/'acw-publication-seed.json'
with target.open('x') as f:
    f.write(json.dumps(seed, ensure_ascii=False, indent=2)+'\n')
print(json.dumps(dict(path=str(target), identity=identity(target),
    frozen_groups=1, extras=len(extras), navigation=len(nav), differences=0)))
