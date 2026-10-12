"""Root-owned GCV additive staging seed; metadata only."""
from pathlib import Path
import hashlib
import json

W=Path('/workspace/scratch/028fc82c1e64')
D=W/'oct11-root-continuation'
U='research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3'
P='input/curie-weiss-gaussian-and-colored-fk-variance-gap'
REPORT='continuation-curie-weiss-gaussian-and-colored-fk-variance-gap-2026-10-12.md'
mapping=json.loads((D/'gcv-root-intake/original-binding-publication-map.json').read_bytes())
assert mapping['original_binding_count']==178 and mapping['resident_extras_count']==55
assert mapping['all_identity_and_fileset_differences']==0

def ident(path):
    b=Path(path).read_bytes()
    b.decode('utf-8',errors='strict')
    return dict(bytes=len(b),LF=b.count(b'\n'),CR=b.count(b'\r'),final_LF=b.endswith(b'\n'),
        sha256=hashlib.sha256(b).hexdigest(),
        git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())

root_id=ident(D/'gcv-root-intake/reception-freeze.json')
assert root_id['sha256']=='553e70c7112b895e2d8ab8d39e305737a97f909f6860e7ab6da4063fc52d481a'
groups=[dict(source_directory='oct11-root-continuation/gcv-root-intake',
    freeze='reception-freeze.json',expected_sha256=root_id['sha256'],
    destination=P+'/root',role='Root complete GCV reception and178-binding map;21 bound; no new proof/vote')]
extras=list(mapping['publication_extra_files'])

def extra(source,destination,role):
    extras.append(dict(source=source,destination=destination,role=role,expected=ident(W/source)))

extra('oct11-selected-spin-route/next-even-variance-actual-selector/curie-weiss-gaussian-field-and-colored-variance-gap.md',
      'work/curie-weiss-gaussian-field-and-colored-variance-gap.md',
      'Exact canonical GCV236 sole-author main with22 formulas and formation-time header')
extra('oct11-main-frontier-audit/gcv-review/complete-independent-review.md',
      'work/review-curie-weiss-gaussian-field-and-colored-variance-gap.md',
      'Exact canonical complete GCV167 nonauthor review; one scoped PASS,0 mathematical repairs')
extra('oct11-root-continuation/gcv-continuation-report.md','output/'+REPORT,
      'Responsible GCV mathematical adoption, source and original-gap report')
extra('oct11-root-continuation/gcv-package-index.md',P+'/index.md',
      'Complete packet and source reading entry')
for name in ('prepare_additive_batch.py','assemble_batch.py'):
    extra('oct11-root-continuation/plb-tools/'+name,P+'/publication-metadata/'+name,
          'Root-owned staging metadata helper fully read before use')
for name in ('prepare_gcv_seed_metadata.py','discover_gcv_mapping_metadata.py','gcv-packet-specs.json'):
    extra('oct11-root-continuation/'+name,P+'/publication-metadata/'+name,
          'Root-owned GCV exact publication configuration and metadata source')
assert len(extras)==64

entry='**GCV 高斯磁化与完整着色 FK 方差缺口接续（2026-10-12）**：'
entry+='[报告](output/'+REPORT+') · [完整包]('+P+'/index.md)。'
entry+='真实有限 Curie–Weiss 族中磁化及全部固定阶矩趋于高斯、较小颜色方差消失而完整方差趋于1；排除一般铁磁图上的无额外几何比较。一份完整非作者PASS、作者接受、0数学修补；原题OPEN。\n\n'
heading='## GCV 接续：高斯磁化与完整着色 FK 方差缺口\n\n'
text='已完整接收GCV236 LF、22式、全证明、完整独审及作者接受。真实两原先验和自然kernel保持；有限完全图的高斯磁化、消失重叠方差与趋于1的完整着色方差并存，含指定源输出距离与有限Gaussian限制源稳定性。原最近邻三维几何及真实选中正响应仍待证明。单票PASS、0数学异议或候选修补；精确时序说明独立保留，原题OPEN。'
nav=[]
for destination,blob,anchor,insertion in (
    ('ENTRY.md','924cd33a3af6a82d0a8d4f661042ef41c4d6d095',
     '**EIV 偶重叠方差与原四标记成本接续（2026-10-12）**：',entry),
    ('README.md','a34c65c43d17e53c1557a78a8321bf3844447edc',
     '## EIV 接续：偶重叠方差与完整原四标记成本',
     heading+text+'[报告](output/'+REPORT+') · [完整包]('+P+'/index.md)。\n\n'),
    ('output/status.md','a47e915bb5a12620392e062b6e728c4e286ab9b4',
     '## EIV 接续：偶重叠方差与完整原四标记成本',
     heading+text+'[报告]('+REPORT+') · [完整包](../'+P+'/index.md)。\n\n'),
):
    source='oct12-eiv-publication-v1/'+U+'/'+destination
    assert ident(W/source)['git_blob']==blob
    assert (W/source).read_text().count(anchor)==1
    nav.append(dict(destination=destination,baseline_source=source,
        expected_baseline_blob=blob,anchor=anchor,insertion=insertion))

seed=dict(workspace=str(W),unit_prefix=U,batch='GCV-v1 Gaussian magnetization and complete colored-FK variance gap',
    fixed_research_commit='f1c2534a665ed02c2f17a0fa83840830832c4842',
    current_preparation_note='Actual f1c2534 main/root179560/researchcad25; own67be unchanged from fully checked EIV receipt a51e6. Complete owned map12093 blob leaves/13926 entries;32 exact old original paths checked. Use fresh actual main before CAS; backend full-stop UNKNOWN.',
    roles_and_adoption=dict(
        GCV=dict(author='/root/selected_spin_route',reviewer='/root/main_frontier_audit',
            independent_votes=1,complete_review='PASS within stated scope',
            mandatory=0,blockers=0,unresolved_mathematical_objections=0,candidate_repairs=0,
            actual_complete_author_acceptance_received=True,separate_sequencing_note_received=True),
        root='Full reception, actual source/identity checks, integration and publication; no new GCV proof or independent vote.',
        originals='Five unchanged frozen packages:50+28+69+25+6=178 bindings;23+12+11+7+2=55 resident files. Root freeze has21 bindings/22 files.',
        mapping='106 current references and72 unchanged published references;32 exact old original paths; one QPF freeze copy solely for chronology.',
        scope='Complete GCV236/22 formulas,11 continuous prose groups,10 requests. Actual finite complete-graph Ising/current/kernel family and exact marginal source densities; finite flat-source stability.',
        primary='Only Nachmias–Peres Theorem2 first maximum-component assertion; distinct actual author/reviewer/root full returned-paper reading and access limits retained.',
        history='Existing reversed category remains with explicit actual source-before-candidate chronology. Author final11LF readback model receipt was post-freeze, clarified in separate immutable note;17LF acceptance/43LF ledger and review read before judgment.',
        remaining='Original nearest-neighbor geometry, completed-density positive response, native Gaussian surplus and full conformal limit remain unpaid.',
        original_problem='OPEN'),
    generated_directory='oct11-root-continuation/gcv-generated',output_directory='oct12-gcv-publication-v1',
    remote_source_manifest=P+'/source-manifest.json',frozen_groups=groups,extra_files=extras,navigation=nav)
out=D/'gcv-publication-seed.json'
with out.open('x') as f:
    f.write(json.dumps(seed,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(dict(path=str(out),identity=ident(out),frozen_groups=1,extras=len(extras),navigation=len(nav),differences=0)))
