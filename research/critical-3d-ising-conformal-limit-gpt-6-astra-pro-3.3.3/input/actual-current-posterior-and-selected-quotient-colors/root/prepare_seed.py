"""Root-authored exact APQ publication seed and additive navigation; no mathematics."""
from pathlib import Path
import hashlib
import json

W = Path('/workspace/scratch/028fc82c1e64')
D = W / 'oct12-apq-publication-preparation'
U = 'research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3'
P = 'input/actual-current-posterior-and-selected-quotient-colors'
REPORT = 'output/continuation-actual-current-posterior-and-selected-quotient-colors-2026-10-12.md'
M = json.loads((D / 'original-binding-publication-map.json').read_bytes())
A = json.loads((D / 'publication-map-attachment.json').read_bytes())
G = json.loads((W / 'oct12-arb-publication-v1/staging-manifest.json').read_bytes())
C = json.loads((D / 'actual-source-chain-closure.json').read_bytes())

def identity(path):
    raw = path.read_bytes()
    raw.decode('utf-8')
    return {'bytes': len(raw), 'LF': raw.count(b'\n'), 'CR': raw.count(b'\r'),
            'final_LF': raw.endswith(b'\n'), 'sha256': hashlib.sha256(raw).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(raw)).encode() + b'\0' + raw).hexdigest()}

def save(path, text):
    with path.open('x', encoding='utf-8') as stream:
        stream.write(text)

assert M['package'] == P and M['all_identity_and_fileset_differences'] == 0
assert A['map_identity'] == identity(D / 'original-binding-publication-map.json')
assert C['actual_author_acceptance_received'] and C['root_independent_votes'] == 0
assert C['whole_independent_votes'] == 1 and C['original_problem'] == 'OPEN'
roles = {'author': '实际唯一新应用作者，0 独审票',
         'old-source-preparation': '审者接收候选前的 NFK/CCS/CFK 纯旧源接收，0 票',
         'review': '一份覆盖整稿和全部来源/形成范围的完整非作者审查',
         'author-acceptance': '实际写作作者后到完整接收与接受，0 新独审票',
         'root-reception': 'root 实际接收和贡献/执行记录，0 票',
         'forum-exchange': '一次授权的已完成 CWM/ARB 来源交流及实际返回，0 票'}
assert set(roles) == {r['label'] for r in M['packet_counts']}
brief = '原 sourced-plus-vacuum 整数后验支付隐藏 precolor 选择及完整记录下的颜色条件接口；保留真实图/记录费用，给出同一原 J 的带符号预算与固定查询的第二真空限制重叠。一份整篇非作者审查及实际原作者接受完成。自适应累计费用、正原 J 与原非高斯共形联合目标仍 OPEN。'
lines = ['# APQ：实际电流后验与原选择颜色条件律\n\n',
         '**Ising 3.3.3 · 2026-10-12 UTC · 原始问题 OPEN。**\n\n', brief + '\n\n',
         '[完整原稿](author/actual-current-posterior-and-selected-quotient-colors.md) · [完整审稿](review/complete-independent-review.md) · [实际作者接受](author-acceptance/actual-author-acceptance.md) · [研究报告](../../' + REPORT + ')\n\n',
         '## 原冻结包与实际角色\n\n',
         '| 原包 | 原文件数（含 freeze） | 原显式直接绑定 | 角色 |\n',
         '| --- | ---: | ---: | --- |\n']
for row in M['packet_counts']:
    label = row['label']
    lines.append(f"| [{label}]({label}/{Path(row['freeze_path']).name}) | {row['resident_files']} | {row['binding_count']} | {roles[label]} |\n")
target = A['map_target'].get('reconstruction_index', A['map_target'].get('destination')).removeprefix(P + '/')
lines += [
    '\nAPQ 新应用作者为 /root/positive_response_recovery，整篇非作者审者为 /root/p70_source_recovery。审者此前的 CQA 作者及 WMJ 审者角色完整披露，不称主题盲审。root 只作接收/发布，0 独审票。全部原件保持冻结时的状态，后到接受写在单独原包。\n\n',
    '## 实际来源深度与字节保存\n\n',
    f"本批原包共 {M['resident_original_count']} 个 resident 文件，{M['original_binding_count']} 项显式原直接绑定；另保留 {M['external_original_path_count']} 条原直接外部路径，共 {M['original_objects']} 条原对象路径。身份和原文件集合比较零差异。只遍历规格列出的直接数组，不把保存祖先 freeze 说成已经全文读完或重审全部祖先。\n\n",
    f"[完整原绑定映射]({target})：{A['map_identity']['bytes']} B，SHA256 {A['map_identity']['sha256']}。若目标为分片索引，严格按索引顺序无分隔拼接原 UTF-8 字节；逻辑整文件路径不另造。原对象和原 helper 的正文、路径、字段与角色均不重写。\n\n",
    '[解析规格](publication-metadata/original-packet-specification.json) · [映射附着](publication-metadata/publication-map-attachment.json) · [实际接收闭合](root/actual-source-chain-closure.json) · [完整源到发布清单](root/source-manifest.json)\n\n',
    'NFK/CCS/CFK 的旧数学版本和原生接受载体缺口按真正接收范围保留；完整 canonical 主文及其整审的当前读域另列。CQA 的后到全稿接收、AP 旧不同色质量错误的一次真实更正、VR 之后才形成的 product 重叠均有原形成记录；不倒填，不增票。\n\n',
    '## 并发与实际发布\n\n',
    '准备开场 main 0264c38e7e5305df813ed61a9260a68ca1680189，本 unit 保持上批 ARB 回执后的 0d93e8ffb44913fdc17de898449ca15077560ee3。peer 3.3.10 / 3.3.7 新提交完整保留。旧后台完全停止仍 UNKNOWN，未确认旧续接不计成果。最新提交采用即时 main、expected_sha 与 force false，只写本 unit。\n\n',
    '[前批 ARB 实际结束观察](root/previous-arb-receipt-publication-observation.json)保留研究提交、独立回执提交、完整读回及补集比较。APQ 自己的实际发布与逐文件原 UTF-8 读回由后到 root/publication-receipt.json 记录，不预称成功。\n\n',
    '[一次实际 Forum 交流](forum-exchange/comment.md)与[返回正文核对](forum-exchange/publication-observation.json)只介绍已完成 CWM/ARB，不预称当时待审 APQ。它没有增加证明或审稿票。\n'
]
save(D / 'index.md', ''.join(lines))
extras = list(M['publication_extra_files']) + list(A['files'])

def extra(path, destination, role):
    assert path.is_relative_to(W)
    extras.append({'source': path.relative_to(W).as_posix(), 'destination': destination,
                   'role': role, 'expected': identity(path)})

for name in ['publication-map-attachment.json', 'original-packet-specification.json']:
    extra(D / name, P + '/publication-metadata/' + name, 'Exact explicit mapping specification or reconstruction')
extra(W / 'oct12-cwm-publication-preparation/map_frozen_packets_v4.py',
      P + '/publication-metadata/map_frozen_packets_v4.py', 'Unchanged fully read own native mapping source')
extra(D / 'index.md', P + '/index.md', 'Reader index and actual roles')
extra(D / 'report.md', REPORT, 'APQ research report; original goal OPEN')
for name in ['opening-remote-and-concurrency-observation.json', 'actual-source-chain-closure.json',
             'root-packet-specification.json', 'prepare_seed.py', 'prepublication-execution.md']:
    extra(D / name, P + '/root/' + name, 'Actual root preparation or own inert metadata source')
extra(W / 'oct12-cwm-publication-preparation/seal_root_packets.py',
      P + '/root/seal_root_packets.py', 'Unchanged fully read own root packet seal source')
for name in ['prepare_additive_batch.py', 'assemble_batch.py']:
    extra(W / 'oct11-root-continuation/plb-tools' / name, P + '/root/' + name,
          'Unchanged fully read own finite assembly source')
extra(W / 'oct12-geo-transport-recovery/read_staged_batch.py', P + '/root/read_staged_batch.py',
      'Unchanged fully read own exact UTF-8 transport source')
extra(W / 'oct12-arb-receipt-publication-observation.json',
      P + '/root/previous-arb-receipt-publication-observation.json', 'Actual previous ARB completion observation')
extra(W / 'oct12-arb-publication-preparation/receipt_metadata.py',
      P + '/root/previous-arb-receipt-metadata.py', 'Actual prior own receipt metadata source')
extras.append({'source': 'oct12-apq-publication-preparation/publication-seed.json',
               'destination': P + '/root/publication-seed.json',
               'role': 'Own seed, exact identity bound by later source manifest'})
expected = {'ENTRY.md': 'a8912cadac9c14cfba9452ab5102817ce37b93a8',
            'README.md': 'a4fce57744ff728b9691588d3a7456f66df87d27',
            'output/status.md': 'a576b49d4aef85bc6caba31c95407c490653c092'}
navigation = []
for name, blob in expected.items():
    rows = [r for r in G['files'] if r['unit_path'] == name]
    assert len(rows) == 1 and rows[0]['git_blob'] == blob
    source = Path(rows[0]['local_stage'])
    assert identity(source)['git_blob'] == blob
    links = f'[完整批次]({P}/index.md) · [报告]({REPORT})'
    if name == 'output/status.md':
        links = f'[完整批次](../{P}/index.md) · [报告]({Path(REPORT).name})'
    if name == 'ENTRY.md':
        anchor = '**ARB 全实半径有界密度全矩阵接续（2026-10-12）**：'
        insertion = '**APQ 实际电流后验与原选择颜色接续（2026-10-12）**：' + brief + ' ' + links + '\n\n'
    else:
        anchor = '## ARB 接续：全实半径的有界密度原全矩阵响应'
        insertion = '## APQ 接续：实际电流后验与原选择颜色条件律\n\n' + brief + '\n\n' + links + '\n\n'
    navigation.append({'baseline_source': source.relative_to(W).as_posix(), 'destination': name,
                       'expected_baseline_blob': blob, 'anchor': anchor, 'insertion': insertion})
seed = {'workspace': str(W), 'unit_prefix': U, 'batch': 'APQ actual-current posterior and genuine selected quotient colors',
        'fixed_research_commit': M['fixed_preparation_main'],
        'current_preparation_note': 'Six original frozen packets; actual author acceptance completed; freshly guard same unit before remote update.',
        'roles_and_adoption': {'author': '/root/positive_response_recovery', 'whole_reviewer': '/root/p70_source_recovery',
                              'whole_independent_votes': 1, 'root_independent_votes': 0, 'ancestor_votes_added': 0,
                              'original_problem': 'OPEN'},
        'generated_directory': 'oct12-apq-publication-preparation/generated',
        'output_directory': 'oct12-apq-publication-v1', 'remote_source_manifest': P + '/root/source-manifest.json',
        'frozen_groups': [], 'extra_files': extras, 'navigation': navigation}
save(D / 'publication-seed.json', json.dumps(seed, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({'index': identity(D / 'index.md'), 'seed': identity(D / 'publication-seed.json'),
                  'extra_paths': len(extras), 'navigation_paths': len(navigation)}))
