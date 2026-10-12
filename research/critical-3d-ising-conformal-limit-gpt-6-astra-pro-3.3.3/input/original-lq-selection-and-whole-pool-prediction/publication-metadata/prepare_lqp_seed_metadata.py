"""Root-owned LQP additive staging configuration; metadata only."""
from pathlib import Path
import hashlib
import json

W = Path('/workspace/scratch/028fc82c1e64')
D = W/'oct11-root-continuation'
U = 'research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3'
P = 'input/original-lq-selection-and-whole-pool-prediction'
REPORT = 'continuation-original-lq-selection-and-whole-pool-prediction-2026-10-12.md'
mapping = json.loads((D/'lqp-root-intake/original-binding-publication-map.json').read_bytes())
assert mapping['original_binding_count'] == 290 and mapping['resident_extras_count'] == 48
assert mapping['all_identity_and_fileset_differences'] == 0

def identity(path):
    b = Path(path).read_bytes()
    b.decode('utf-8', errors='strict')
    return dict(bytes=len(b), LF=b.count(b'\n'), CR=b.count(b'\r'), final_LF=b.endswith(b'\n'),
                sha256=hashlib.sha256(b).hexdigest(),
                git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())

root_id = identity(D/'lqp-root-intake/reception-freeze.json')
assert root_id['sha256'] == '420e91c0597bd3fa899ca5e3c36cb37e562fb7ecd4d74dabe0095506809fa35a'
root_freeze = json.loads((D/'lqp-root-intake/reception-freeze.json').read_bytes())
assert root_freeze['bound_count'] == 56 and root_freeze['resident_files_including_freeze'] == 57
groups = [dict(source_directory='oct11-root-continuation/lqp-root-intake',
               freeze='reception-freeze.json', expected_sha256=root_id['sha256'],
               destination=P+'/root',
               role='Complete root LQP reception and290-binding map;56 bound/57 files; no new proof or vote')]
extras = list(mapping['publication_extra_files'])

def extra(source, destination, role):
    extras.append(dict(source=source, destination=destination, role=role, expected=identity(W/source)))

extra('oct11-source-response-route/lq-original-pool-prediction-route/original-lq-selection-and-whole-pool-prediction.md',
      'work/original-lq-selection-and-whole-pool-prediction.md',
      'Exact LQP362 LF sole-author main;34 formulas, all unnumbered arguments and original formation retained')
extra('oct11-selected-spin-route/lqp-review/complete-independent-review.md',
      'work/review-original-lq-selection-and-whole-pool-prediction.md',
      'Exact complete LQP136 LF nonauthor review;one scoped PASS and0 candidate repairs')
extra('oct11-root-continuation/lqp-continuation-report.md', 'output/'+REPORT,
      'Complete LQP adoption, actual Lq densities and full original-pool prediction upper bounds with remaining costs')
extra('oct11-root-continuation/lqp-package-index.md', P+'/index.md',
      'Complete original packets, precise source scopes and exact290-binding map entry')
for name in ('prepare_additive_batch.py', 'assemble_batch.py'):
    extra('oct11-root-continuation/plb-tools/'+name, P+'/publication-metadata/'+name,
          'Root-owned staging metadata helper completely read before use')
for name in ('prepare_lqp_seed_metadata.py', 'discover_lqp_mapping_metadata.py',
             'finalize_lqp_mapping_metadata.py', 'verify_lqp_preparation_metadata.py',
             'lqp-packet-specs.json'):
    extra('oct11-root-continuation/'+name, P+'/publication-metadata/'+name,
          'Root-owned LQP publication metadata source or actual configuration; no mathematical execution')
extra('oct11-root-continuation/pcr-receipt-publication-observation.json',
      P+'/publication-metadata/pcr-receipt-publication-observation.json',
      'Actual completed preceding PCR receipt publication observation; original old receipt remains unchanged')
assert len(extras) == 60

entry = '**LQP 实际 Lq 选择密度与完整原池预测接续（2026-10-12）**：'
entry += '[报告](output/'+REPORT+') · [完整包]('+P+'/index.md)。'
entry += '保留原两先验、完整整数记录、完成池和真实物理核，证明着色前实际 Lq 密度下的完整最优预测上界；全 q 门控尾界和更强池矩下的 alpha 平方界分别保留。质量、cap、实际分配成本及各尺度族量词显式；完整非作者 PASS、作者接受，0候选修补；原题 OPEN。\n\n'
heading = '## LQP 接续：实际 Lq 选择与完整原池预测\n\n'
summary = '完成接收 LQP362 LF/34式、全部未编号证明、整篇独审及作者完整回应。实际 q>1 范数替代统一点态密度界；门控外尾项无 alpha 平方，真正的未截断 alpha 平方上界要求独立更强池矩条件。有限 cap 附着构造给出明确范数与成本接口，归一化保留选择质量，E13/10 与 E7/5 分别使用。正响应、可支付成本和全实网格非高斯共形极限仍待证明。单票 PASS、0候选修补；原题 OPEN。'
nav = []
for destination, blob, anchor, insertion in (
    ('ENTRY.md', 'f86095d7f8321df64c8669b87aa16c09bee03efe',
     '**PCR 原池碰撞与两个保留响应接续（2026-10-12）**：', entry),
    ('README.md', 'beffe671c354aff50d42e72cfc2dff644867d15b',
     '## PCR 接续：原池碰撞与两个保留响应',
     heading+summary+'[报告](output/'+REPORT+') · [完整包]('+P+'/index.md)。\n\n'),
    ('output/status.md', '9b3eface7e7715a843b3d154747ab2a9d9ce9591',
     '## PCR 接续：原池碰撞与两个保留响应',
     heading+summary+'[报告]('+REPORT+') · [完整包](../'+P+'/index.md)。\n\n'),
):
    source = 'oct12-pcr-publication-v1/'+U+'/'+destination
    assert identity(W/source)['git_blob'] == blob
    assert (W/source).read_text().count(anchor) == 1
    nav.append(dict(destination=destination, baseline_source=source, expected_baseline_blob=blob,
                    anchor=anchor, insertion=insertion))

seed = dict(workspace=str(W), unit_prefix=U,
    batch='LQP-v1 actual Lq selection and whole original Gaussian-pool optimal prediction',
    fixed_research_commit='1e65502c8c5b6bf57a2168e2866f05122307ddc8',
    current_preparation_note='Actual fixed main, six complete nonrecursive tree frames and15 complete old UTF-8 responses checked; own11a829e7 unchanged from completed PCR receipt. Fresh parent and nonforce publication remain required; old backend full stop UNKNOWN.',
    roles_and_adoption=dict(
        LQP=dict(author='/root/source_response_route', reviewer='/root/selected_spin_route',
                 independent_votes=1, complete_review='PASS within stated scope',
                 mandatory=0, blockers=0, unresolved_mathematical_objections=0,
                 candidate_repairs=0, actual_complete_author_acceptance_received=True,
                 optional_count='No separate optional-change count exists in the original review; none invented'),
        root='Complete candidate/preparation/review/acceptance reception, direct identities and290-binding mapping, integration and sole publication; no new LQP proof or vote.',
        originals='Four unchanged packets:38+60+89+103=290 bindings;15+9+12+12=48 resident files. Root56 bindings/57 files.',
        mapping='237 current binding references,53 unchanged published references;15 exact old paths;41 external original paths copied as38 exact standalone files. Original roles preserved.',
        scope='Full LQP362 LF,34 displays,all unnumbered arguments,22 continuous coverage blocks and10 requests; actual precolor Lq(P) density, original two priors and unchanged completed observer.',
        direct_sources='CFK original full physical kernel;SSG posterior and observable;WPV full colored variance, source marginals and moments;PPD coarse-parity pool padding;ACW/ICT actual capped attachment;P62/P64 original-P source and pool moments.',
        history='Original formations, historical pending texts, source-role scopes and phase-specific errors retained. Positive-response pause manifest is identity/formation only. Prior PCR acceptance keeps its completed reception scope. Reviewer old SSG/PPD authorship and WPV coauthorship remain explicit.',
        recovery='Root candidate display recovery, one read-only wrong guessed filename, and acceptance display recovery recorded;0 failed root LQP UV runs. Author/reviewer execution histories remain separate.0 candidate proof repairs.',
        further_readback='After immutable root freeze, root completely reread the unchanged author main in0eafef/e91b86 for report accuracy; report LF1-150 d2adad,151-EOF da7cf8, complete index04ec70. Frozen root records were not edited.',
        consequence='All fixed q>1 have a full original optimal-prediction gate/tail interface; tail is unscaled. Genuine untruncated alpha-squared estimates retain their stronger pool-moment range. Actual attachment norms expose cap, allocation and selected-mass costs.',
        remaining='No positive same-law whole-pool response, positive selection mass, affordable allocation, required variance collapse, full-real-mesh uniqueness or non-Gaussian conformal-limit theorem is newly proved.',
        original_problem='OPEN'),
    generated_directory='oct11-root-continuation/lqp-generated',
    output_directory='oct12-lqp-publication-v1',
    remote_source_manifest=P+'/source-manifest.json',
    frozen_groups=groups, extra_files=extras, navigation=nav)
target = D/'lqp-publication-seed.json'
with target.open('x', encoding='utf-8') as stream:
    stream.write(json.dumps(seed, ensure_ascii=False, indent=2)+'\n')
print(json.dumps(dict(path=str(target), identity=identity(target),
                     frozen_groups=1, extras=len(extras), navigation=len(nav), differences=0)))
