"""Root-owned QPF additive staging seed; identities and navigation only."""
from pathlib import Path
import hashlib
import json

W=Path('/workspace/scratch/028fc82c1e64')
D=W/'oct11-root-continuation'
U='research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3'
P='input/actual-q-prefix-feedback-and-whole-pool-localization'
REPORT='continuation-actual-q-prefix-feedback-and-whole-pool-localization-2026-10-12.md'
mapping=json.loads((D/'qpf-root-intake/original-binding-publication-map.json').read_bytes())
assert mapping['original_binding_count']==399 and mapping['resident_extras_count']==247
assert mapping['all_identity_and_fileset_differences']==0

def identity(path):
    b=Path(path).read_bytes()
    b.decode('utf-8',errors='strict')
    return dict(bytes=len(b),LF=b.count(b'\n'),CR=b.count(b'\r'),final_LF=b.endswith(b'\n'),
        sha256=hashlib.sha256(b).hexdigest(),
        git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())

root_id=identity(D/'qpf-root-intake/reception-freeze.json')
assert root_id['sha256']=='019cb0764a36483d26fdf2ed08be7f1d376d749c923cbe44cc2e2fe2d7b3a64e'
groups=[dict(source_directory='oct11-root-continuation/qpf-root-intake',
    freeze='reception-freeze.json',expected_sha256=root_id['sha256'],destination=P+'/root',
    role='Root complete QPF reception and399-binding map;37 bound/38 files; no new proof/vote')]
extras=list(mapping['publication_extra_files'])

def extra(source,destination,role):
    extras.append(dict(source=source,destination=destination,role=role,expected=identity(W/source)))

extra('oct11-selected-spin-route/next-actual-fk-feedback-comparison/actual-q-prefix-feedback-and-whole-pool-localization.md',
    'work/actual-q-prefix-feedback-and-whole-pool-localization.md',
    'Exact canonical QPF371 sole-author main,33 formulas; full original formation retained')
extra('oct11-source-response-route/qpf-review/complete-independent-review.md',
    'work/review-actual-q-prefix-feedback-and-whole-pool-localization.md',
    'Exact complete QPF185 nonauthor review; one scoped PASS,0 mandatory changes or proof repairs')
extra('oct11-root-continuation/qpf-continuation-report.md','output/'+REPORT,
    'Responsible complete QPF adoption, actual original response and remaining-gap report')
extra('oct11-root-continuation/qpf-package-index.md',P+'/index.md','Complete original packet and source entry')
for name in ('prepare_additive_batch.py','assemble_batch.py'):
    extra('oct11-root-continuation/plb-tools/'+name,P+'/publication-metadata/'+name,
        'Root-owned staging metadata helper completely read before use')
for name in ('prepare_qpf_seed_metadata.py','discover_qpf_mapping_metadata.py',
             'finalize_qpf_mapping_metadata.py','qpf-packet-specs.json'):
    extra('oct11-root-continuation/'+name,P+'/publication-metadata/'+name,
        'Root-owned QPF exact publication configuration or metadata source')
assert len(extras)==257

entry='**QPF 原始 q 前缀反馈与完整终末池响应定位接续（2026-10-12）**：'
entry+='[报告](output/'+REPORT+') · [完整包]('+P+'/index.md)。'
entry+='完整原池平均响应的非负反馈/终端分解、实际尾部成本和相对响应停止已获完整非作者PASS并由作者接受；保留MPC/FCC及PT/RT来源信用。正响应下界仍缺，原题OPEN。\n\n'
heading='## QPF 接续：原始 q 前缀反馈与完整终末池响应定位\n\n'
summary='已完整接收QPF371 LF、33式、全部证明、完整独审及作者接受。原始两先验、真实整数completion、原池及物理Gaussian观察者保持；非负平均分解与两次截断给出实际B、池范数及m归一化成本。终端无穷标记不变成有限记录，正响应与native surplus仍待证明。单票PASS、0候选证明修补；原题OPEN。'
nav=[]
for destination,blob,anchor,insertion in (
    ('ENTRY.md','682599477043f108a84a2195f3c1b84728eada96',
     '**ACW 实际 attachment 成本与完整原池方差接续（2026-10-12）**：',entry),
    ('README.md','6ca0d85c2722c95eb70fe55b009a964a274ba11a',
     '## ACW 接续：实际 attachment 成本与完整原池着色方差',
     heading+summary+'[报告](output/'+REPORT+') · [完整包]('+P+'/index.md)。\n\n'),
    ('output/status.md','dd4e95ef0b5337a65547d8c2376a7e82fe28c773',
     '## ACW 接续：实际 attachment 成本与完整原池着色方差',
     heading+summary+'[报告]('+REPORT+') · [完整包](../'+P+'/index.md)。\n\n'),
):
    source='oct12-acw-publication-v1/'+U+'/'+destination
    assert identity(W/source)['git_blob']==blob
    assert (W/source).read_text().count(anchor)==1
    nav.append(dict(destination=destination,baseline_source=source,
        expected_baseline_blob=blob,anchor=anchor,insertion=insertion))

seed=dict(workspace=str(W),unit_prefix=U,batch='QPF-v1 actual q-prefix feedback and whole-pool localization',
    fixed_research_commit='f448e5b75fcc51c72009b23e40c09a26c3532a05',
    current_preparation_note='Mapping snapshot at actual f448e5b75 main: six small frames and46 exact old-file responses checked; own90f27fc705 unchanged from ACW receipt. Later main138771bd0623311841c4b16b6e0436b8aa64bab5 observed; fresh actual frames and conditional nonforce publication still required. Whole-own recursive GET transport error retained; old backend full-stop UNKNOWN.',
    roles_and_adoption=dict(
        QPF=dict(author='/root/selected_spin_route',reviewer='/root/source_response_route',
            independent_votes=1,complete_review='PASS within stated scope',mandatory=0,
            optional_requested_revisions=0,nonblocking_credit_note='N1 accepted: MPC earlier, FCC immediate complete source',
            blockers=0,unresolved_mathematical_objections=0,candidate_repairs=0,
            actual_complete_author_acceptance_received=True),
        root='Full reception, actual direct identity/source checks, integration/publication; no new QPF proof or independent vote.',
        originals='Four unchanged packets:109+120+136+34=399 bindings;85+52+103+7=247 resident files. Root37 bindings/38 files.',
        mapping='331 current references and68 unchanged published references;46 exact old paths;16 external originals covered by14 exact additional copies, with original proof/evidence roles preserved.',
        scope='Complete QPF371/33 tags,22 continuous prose blocks,10 requests. Nonnegative original average, actual source-biased tails, countable terminal closure, relative response law and mass costs.',
        direct_sources='Earlier MPC and immediate FCC mixed positivity; PT/RT templates on distinct probabilities; CFK/SSG, BFV, PPD/GM/SP, WPV in their exact recorded scopes.',
        history='pre-B17 formation and later RT uptake retained; actual phase-specific recovered incidents remain recorded; no proof repairs.',
        consequence='Original response can be localized with paid B,L_E,m costs, conditional on its existing positive mean; finite-prefix cancellation does not cover the terminal mark or beta-only law.',
        remaining='Positive original response/mass, finite spatial/stage localization, native surplus, original colored variance floor and full real-mesh conformal limit remain unpaid.',
        original_problem='OPEN'),
    generated_directory='oct11-root-continuation/qpf-generated',output_directory='oct12-qpf-publication-v1',
    remote_source_manifest=P+'/source-manifest.json',frozen_groups=groups,extra_files=extras,navigation=nav)
target=D/'qpf-publication-seed.json'
with target.open('x') as f:f.write(json.dumps(seed,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(dict(path=str(target),identity=identity(target),frozen_groups=1,extras=len(extras),navigation=len(nav),differences=0)))
