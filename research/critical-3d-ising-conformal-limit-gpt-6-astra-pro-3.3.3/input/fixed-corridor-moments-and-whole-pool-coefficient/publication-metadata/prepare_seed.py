"""Root-owned CMU additive staging seed; all handed code remains inert bytes."""
from pathlib import Path
import hashlib
import json

W = Path('/workspace/scratch/028fc82c1e64')
D = W / 'oct11-root-continuation/cmu-publication-preparation'
U = 'research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3'
P = 'input/fixed-corridor-moments-and-whole-pool-coefficient'
REPORT = 'continuation-fixed-corridor-moments-and-whole-pool-coefficient-2026-10-12.md'

def identity(path):
    data = path.read_bytes()
    data.decode('utf-8')
    return dict(bytes=len(data), LF=data.count(b'\n'), CR=data.count(b'\r'),
                final_LF=data.endswith(b'\n'), sha256=hashlib.sha256(data).hexdigest(),
                git_blob=hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest())

mapping = json.loads((D / 'original-binding-publication-map.json').read_bytes())
assert mapping['original_binding_count'] == 297
assert mapping['resident_original_count'] == 92 and mapping['standalone_external_files'] == 82
assert mapping['all_identity_and_fileset_differences'] == 0
assert identity(D/'original-binding-publication-map.json')['sha256'] == 'a779181395ef60fbf9d2318d95dbb0430d09f7516870628417d3890e9bb24d88'
extras = list(mapping['publication_extra_files'])

def extra(source, destination, role):
    extras.append(dict(source=source, destination=destination, role=role, expected=identity(W/source)))

for name in ('original-binding-publication-map.json', 'packet-specs.json',
             'opening-remote-observation.json', 'prepare_seed.py'):
    extra(str((D/name).relative_to(W)), P+'/publication-metadata/'+name,
          'Root publication metadata and actual scope; no mathematical execution')
for name in ('ref', 'commit', 'root', 'research', 'own'):
    extra(str((D/'remote'/(name+'.json')).relative_to(W)),
          P+'/publication-metadata/remote/'+name+'.json', 'Exact saved fixed-main connector metadata object')
for name in ('metadata.py', 'history/metadata_first_executed.py', 'execution-observation.md',
             'freeze_root_receptions.py', 'map_frozen_packets.py'):
    extra('oct11-root-continuation/author-acceptance-tools/'+name,
          P+'/author-acceptance-tools/'+name, 'Root-owned acceptance metadata and preserved execution history')
for name in ('prepare_additive_batch.py', 'assemble_batch.py'):
    extra('oct11-root-continuation/plb-tools/'+name, P+'/publication-metadata/'+name,
          'Root-owned additive staging helper, fully read before use')
extra('oct11-root-continuation/fep-receipt-publication-observation.json',
      P+'/publication-metadata/fep-receipt-publication-observation.json',
      'Actual complete preceding FEP receipt observation; prior published receipt unchanged')
extra('oct11-main-frontier-audit/post-qsr-original-pool-response-route/fixed-corridor-moments-and-uncapped-whole-pool-coefficient.md',
      'work/fixed-corridor-moments-and-uncapped-whole-pool-coefficient.md', 'Exact280-LF sole-author main')
extra('oct11-source-response-route/cmu-review/complete-independent-review.md',
      'work/review-fixed-corridor-moments-and-uncapped-whole-pool-coefficient.md', 'Exact120-LF full nonauthor review')
extra(str((D/'report.md').relative_to(W)), 'output/'+REPORT, 'Complete root adoption report; original problem OPEN')
extra(str((D/'index.md').relative_to(W)), P+'/index.md', 'Complete packet and exact source/role/scope entry')
ob = json.loads((D/'opening-remote-observation.json').read_bytes())
assert ob['current_own_unchanged'] and ob['fixed_own'] == '9838e4e8134ae2a1a2586276100d31a8458e15a9'
prior = json.loads((W/'oct12-fep-publication-v1/staging-manifest.json').read_bytes())
old = {row['unit_path']: row for row in prior['files']}
entry = '**CMU 固定走廊原矩与完整同池系数接续（2026-10-12）**：[报告](output/'+REPORT+') · [完整包]('+P+'/index.md)。在同一固定 IRM 走廊支付任意固定有限阶根/池矩和二阶以下原似然矩；实际0≤j≤ξ的全池系数获得κ<1/2的色场方差/Binder缺陷上界与统一截断。给定塌缩家族的正质量与正响应分开，仍无正响应下界。整篇非作者PASS、作者接受、0候选修补；原题OPEN。\n\n'
heading = '## CMU 接续：固定走廊原矩与完整同池系数\n\n'
summary = '完整接收280 LF/27式、全部未编号论证、整篇独审及作者接受。IRM输入包络在原同走廊支付OPRM/GRC的实际矩假设，保持两原先验、真实整数/物理核与实际池；0≤j≤ξ无需固定逐点cap即可控制全池系数和固定似然/池截断。κ<1/2、固定D及各固定阶、实际m归一化保留。正响应/色场方差下界与原共形目标仍缺，0候选修补，原题OPEN。'
nav = []
for destination, anchor, insertion in (
    ('ENTRY.md', '**FEP 最近邻强制性与原物理源投影接续（2026-10-12）**：', entry),
    ('README.md', '## FEP 接续：最近邻强制性与原物理源投影',
     heading+summary+'[报告](output/'+REPORT+') · [完整包]('+P+'/index.md)。\n\n'),
    ('output/status.md', '## FEP 接续：最近邻强制性与原物理源投影',
     heading+summary+'[报告]('+REPORT+') · [完整包](../'+P+'/index.md)。\n\n'),
):
    row = old[destination]
    path = Path(row['local_stage'])
    assert identity(path)['git_blob'] == row['git_blob']
    assert path.read_text().count(anchor) == 1
    if destination == 'ENTRY.md':
        assert row['git_blob'] == 'a3ca66bb49a53a3511c9327a7346d8c3adce2e7b'
    if destination == 'README.md':
        assert row['git_blob'] == '675235a53a88d9e1999ca70a02a48e8f5627513f'
    nav.append(dict(destination=destination, baseline_source=str(path.relative_to(W)),
                    expected_baseline_blob=row['git_blob'], anchor=anchor, insertion=insertion))
seed = dict(
    workspace=str(W), unit_prefix=U,
    batch='CMU-v1 fixed-corridor original moments and uncapped whole-pool coefficient',
    fixed_research_commit=ob['fixed_main'],
    current_preparation_note='Five successful fixed-main plugin GETs; complete root/research/own frames, unchanged own9838e4e. Old backend full stop UNKNOWN. Refresh parent before nonforce publication.',
    roles_and_adoption=dict(
        author='/root/main_frontier_audit', reviewer='/root/source_response_route',
        independent_votes=1, review='PASS within stated full scope',
        required_changes=0, optional_changes=0, mathematical_blockers=0,
        unresolved_objections=0, candidate_repairs=0,
        author_acceptance='Complete author response accepts all ten groups; unchanged candidate',
        root='Reception, exact mapping, report and publication; zero new proof, repair or vote',
        packet_mapping='297 original bindings,92 resident originals,85 external original paths in82 exact standalone files',
        complete_scope='280LF,27 formulas,all continuous proofs,ten requests; complete120-LF nonauthor review',
        paid='Original-P root/pool fixed moments and likelihood orders below2 on same fixed IRM corridor; uncapped actual whole-pool coefficient and uniform cuts',
        unproved='Positive whole-pool response/full colored variance floor; optimal Gaussian predictor upper bound and original full conformal target',
        original_problem='OPEN',
    ),
    generated_directory='oct11-root-continuation/cmu-publication-preparation/generated',
    output_directory='oct12-cmu-publication-v1',
    remote_source_manifest=P+'/source-manifest.json',
    frozen_groups=[], extra_files=extras, navigation=nav,
)
target = D/'publication-seed.json'
with target.open('x', encoding='utf-8') as stream:
    json.dump(seed, stream, ensure_ascii=False, indent=2)
    stream.write('\n')
print(json.dumps(dict(path=str(target), identity=identity(target), extras=len(extras),
                      navigation=len(nav), original_bindings=297, differences=0)))
