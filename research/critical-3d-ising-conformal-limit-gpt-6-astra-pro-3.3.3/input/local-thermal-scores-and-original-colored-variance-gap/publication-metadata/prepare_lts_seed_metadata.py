"""Root-owned LTS additive staging seed: exact identities and navigation."""
from pathlib import Path
import hashlib
import json

W=Path('/workspace/scratch/028fc82c1e64')
D=W/'oct11-root-continuation'
U='research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3'
P='input/local-thermal-scores-and-original-colored-variance-gap'
REPORT='continuation-local-thermal-scores-and-original-colored-variance-gap-2026-10-12.md'
mapping=json.loads((D/'lts-root-intake/original-binding-publication-map.json').read_bytes())
assert mapping['original_binding_count']==275 and mapping['resident_extras_count']==70
assert mapping['all_identity_and_fileset_differences']==0

def identity(path):
    b=Path(path).read_bytes()
    b.decode('utf-8')
    return dict(bytes=len(b),LF=b.count(b'\n'),CR=b.count(b'\r'),final_LF=b.endswith(b'\n'),
        sha256=hashlib.sha256(b).hexdigest(),
        git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())

root_id=identity(D/'lts-root-intake/reception-freeze.json')
assert root_id['sha256']=='d1b60f29239bc2a5279a9e0242e16aa4d603799852f71ffbeeba1fa0cb4a1179'
groups=[dict(source_directory='oct11-root-continuation/lts-root-intake',freeze='reception-freeze.json',
    expected_sha256=root_id['sha256'],destination=P+'/root',
    role='Root complete LTS reception and275-binding map;24 bound/25 files; no new proof or vote')]
extras=list(mapping['publication_extra_files'])

def extra(source,destination,role):
    extras.append(dict(source=source,destination=destination,role=role,expected=identity(W/source)))

extra('oct11-main-frontier-audit/next-actual-geometry-variance-gap/local-thermal-scores-and-the-original-colored-variance-gap.md',
    'work/local-thermal-scores-and-the-original-colored-variance-gap.md',
    'Exact canonical LTS275 sole-author main with29 formulas and all original formation retained')
extra('oct11-selected-spin-route/lts-review/complete-independent-review.md',
    'work/review-local-thermal-scores-and-the-original-colored-variance-gap.md',
    'Exact complete LTS189 nonauthor review; one scoped PASS,0 mandatory or optional changes and0 proof repairs')
extra('oct11-root-continuation/lts-continuation-report.md','output/'+REPORT,
    'Complete LTS adoption, paid nearest-neighbor noise and unpaid actual thermal/observer gap report')
extra('oct11-root-continuation/lts-package-index.md',P+'/index.md','Complete original packet and exact source entry')
for name in ('prepare_additive_batch.py','assemble_batch.py'):
    extra('oct11-root-continuation/plb-tools/'+name,P+'/publication-metadata/'+name,
        'Root-owned staging metadata helper completely read before use')
for name in ('prepare_lts_seed_metadata.py','discover_lts_mapping_metadata.py',
             'finalize_lts_mapping_metadata.py','verify_lts_preparation_metadata.py','lts-packet-specs.json'):
    extra('oct11-root-continuation/'+name,P+'/publication-metadata/'+name,
        'Root-owned LTS exact publication configuration or metadata source')
assert len(extras)==81

entry='**LTS 局部热得分与原始着色方差缺口接续（2026-10-12）**：'
entry+='[报告](output/'+REPORT+') · [完整包]('+P+'/index.md)。'
entry+='原始局部倾斜得分、q投影与物理投影下界已获完整非作者PASS并由作者接受；实际近邻噪声O(R³)已支付，正热响应及原池观测桥仍待证明。原题OPEN。\n\n'
heading='## LTS 接续：局部热得分与原始着色方差缺口\n\n'
summary='完整接收LTS275 LF、29式、全部未编号证明、完整独审及作者接受。有限局部Radon–Nikodym得分、精确4Q噪声和物理投影损失均保留；确定线性类的矩阵优化不扩张到所有观察。实际近邻Q=O(R³)已证，同族正热响应与噪声比消失仍为条件。单票PASS、0候选修补；原题OPEN。'
nav=[]
for destination,blob,anchor,insertion in (
    ('ENTRY.md','4504b012fc761f31c9d5f943695c2b1128ed13e9',
     '**QPF 原始 q 前缀反馈与完整终末池响应定位接续（2026-10-12）**：',entry),
    ('README.md','87469272edf7265527ddf9a585a7f4526a0e559f',
     '## QPF 接续：原始 q 前缀反馈与完整终末池响应定位',
     heading+summary+'[报告](output/'+REPORT+') · [完整包]('+P+'/index.md)。\n\n'),
    ('output/status.md','b0aa3875b37fb2ae841f8de9ffba524f6e23d9f7',
     '## QPF 接续：原始 q 前缀反馈与完整终末池响应定位',
     heading+summary+'[报告]('+REPORT+') · [完整包](../'+P+'/index.md)。\n\n'),
):
    source='oct12-qpf-publication-v1/'+U+'/'+destination
    assert identity(W/source)['git_blob']==blob
    assert (W/source).read_text().count(anchor)==1
    nav.append(dict(destination=destination,baseline_source=source,expected_baseline_blob=blob,
                    anchor=anchor,insertion=insertion))

seed=dict(workspace=str(W),unit_prefix=U,batch='LTS-v1 local thermal scores and original colored variance gap',
    fixed_research_commit='93a401730c0d8262bf7eeeee05d8dd5cc145657a',
    current_preparation_note='Actual fixed main and six small frames,32 complete old UTF-8 source responses checked; own6eaf3ef444 unchanged from QPF receipt. Fresh actual parent and nonforce publication still required; old backend fully stopped UNKNOWN.',
    roles_and_adoption=dict(
        LTS=dict(author='/root/main_frontier_audit',reviewer='/root/selected_spin_route',
            independent_votes=1,complete_review='PASS within stated scope',mandatory=0,optional_requested_revisions=0,
            blockers=0,unresolved_mathematical_objections=0,candidate_repairs=0,
            actual_complete_author_acceptance_received=True),
        root='Complete reception and actual direct identity/source/projection checks, integration and sole publication; no new LTS proof or independent vote.',
        originals='Four unchanged packets:40+39+91+105=275 bindings;16+11+30+13=70 resident files. Root24 bindings/25 files.',
        mapping='162 current references and113 unchanged published references;32 exact old paths;four standalone exact external copies with original roles preserved.',
        scope='Full LTS275/29 displays,9 continuous review sections,17 unnumbered topics and10 complete requests; fixed actual base probability and local finite tilts.',
        direct_sources='CFK/CCS/SSG/BFV, WPV/GCV/FCC in exact disclosed source and role scopes; physical h density and nonnested fields preserved.',
        history='Original author exploration and LTS/ACW/QPF/PCR interruptions retained. Phase-specific root and author metadata failures/clipping recovered;0 candidate repairs.',
        consequence='Exact local score/noise/response identities and conditional full-colored, overlap-gap and physical-spin lower certificates; actual nearest-neighbor noise O(R^3).',
        remaining='Same-family critical thermal-response floor, negligible noise/energy ratio and original terminal-pool observer response remain unpaid; original full-real-mesh conformal problem OPEN.',
        original_problem='OPEN'),
    generated_directory='oct11-root-continuation/lts-generated',output_directory='oct12-lts-publication-v1',
    remote_source_manifest=P+'/source-manifest.json',frozen_groups=groups,extra_files=extras,navigation=nav)
target=D/'lts-publication-seed.json'
with target.open('x',encoding='utf-8') as f:
    f.write(json.dumps(seed,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(dict(path=str(target),identity=identity(target),frozen_groups=1,extras=len(extras),navigation=len(nav),differences=0)))
