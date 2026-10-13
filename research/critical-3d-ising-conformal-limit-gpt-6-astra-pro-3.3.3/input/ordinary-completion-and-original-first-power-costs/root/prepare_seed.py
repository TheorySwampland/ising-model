"""Root-authored OCM/FPM exact seed and additive navigation; finite metadata only."""
from pathlib import Path
import hashlib
import json

W = Path('/workspace/scratch/028fc82c1e64')
D = W / 'oct13-ordinary-completion-first-power-publication-preparation'
U = 'research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3'
P = 'input/ordinary-completion-and-original-first-power-costs'
REPORT = 'output/continuation-ordinary-completion-and-original-first-power-costs-2026-10-13.md'
M = json.loads((D / 'original-binding-publication-map.json').read_bytes())
A = json.loads((D / 'publication-map-attachment.json').read_bytes())
C = json.loads((D / 'actual-source-chain-closure.json').read_bytes())
G = json.loads((W / 'oct12-apq-publication-v1/staging-manifest.json').read_bytes())

def identity(path):
    assert path.is_relative_to(W) and path.name != 'AGENTS2.md'
    raw = path.read_bytes()
    raw.decode('utf-8')
    return {'bytes': len(raw), 'LF': raw.count(b'\n'), 'CR': raw.count(b'\r'),
            'final_LF': raw.endswith(b'\n'), 'sha256': hashlib.sha256(raw).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(raw)).encode() + b'\0' + raw).hexdigest()}

def save(path, body):
    with path.open('x', encoding='utf-8') as stream:
        stream.write(body)

assert M['package'] == P and M['all_identity_and_fileset_differences'] == 0
assert A['map_identity'] == identity(D / 'original-binding-publication-map.json')
assert C['ocm_actual_author_acceptance_received'] and C['fpm_actual_author_acceptance_received']
assert C['whole_reviews'] == {'OCM': 1, 'FPM': 1}
assert C['root_independent_votes'] == 0 and C['original_problem'] == 'OPEN'
roles = {
    'ocm-author': 'OCM 唯一新应用作者，原冻结稿及形成史',
    'ocm-review': 'OCM 一份完整非作者审查',
    'ocm-author-acceptance': 'OCM 实际原作者后到完整接收及接受，0 新票',
    'fpm-author': 'FPM 唯一新应用作者，原冻结稿及形成史',
    'fpm-review': 'FPM 一份完整非作者审查',
    'fpm-author-acceptance': 'FPM 实际原作者后到完整接收及接受，0 新票',
    'adaptive-old-sources': 'SP/WD 等纯旧源准备，保留实际接受缺口，0 票',
    'peer336-b36': 'GRM/ATR/AW 的完整来源接收；root 自己读域另列',
    'all-real-old-sources': '审者自己的 GRM/ATR 旧源合同准备，0 票',
    'peer3310-b41': 'ICRL 有界来源接收；障碍律与原 current law 区分',
    'peer336-bsc': 'root 完整 BSC 主文/整审/实际接受的有界深度接收，0 票',
    'root-reception': 'root 实际接收、身份与来源深度记录，0 证明/票'
}
assert set(roles) == {r['label'] for r in M['packet_counts']}
brief = '真实 ordinary-completion 记录密度、原 Gaussian 输出共同质量与精确第二真空费用；原选择密度一次幂的原 root/field identities 及静态求和充分归约。两稿各一份整篇非作者审查及实际原作者接受完成。全实尺度一致费用、带符号正原 J 与原非高斯共形联合目标仍 OPEN。'
lines = ['# 真实普通完成记录与原一次幂费用\n\n',
         '**Ising 3.3.3 · 2026-10-13 UTC · 原始问题 OPEN。**\n\n', brief + '\n\n',
         '[研究报告](../../' + REPORT + ') · [OCM 主文](ocm-author/ordinary-completion-density-and-original-gaussian-common-mass.md) · [FPM 主文](fpm-author/original-first-power-marked-kernels-and-j-cost.md)\n\n',
         '[OCM 整审](ocm-review/complete-independent-review.md) · [FPM 整审](fpm-review/complete-independent-review.md) · [实际完整接收](root/actual-source-chain-closure.json)\n\n',
         '## 原冻结包与实际角色\n\n',
         '| 原包 | 原文件数含 freeze | 原显式直接绑定 | 实际角色 |\n',
         '| --- | ---: | ---: | --- |\n']
for row in M['packet_counts']:
    label = row['label']
    lines.append(f"| [{label}]({label}/{Path(row['freeze_path']).name}) | {row['resident_files']} | {row['binding_count']} | {roles[label]} |\n")
target = A['map_target'].get('reconstruction_index', A['map_target'].get('destination')).removeprefix(P + '/')
lines += [
    '\nOCM 作者 /root/positive_response_recovery、整审 /root/p70_source_recovery；FPM 作者 /root/blc_adoption_recovery、整审 /root/positive_response_recovery。既有 CQA/QRC/WMJ/APQ/OCM 来源角色全部披露，不称主题盲审；每稿一票，root 和来源接收均不增票。\n\n',
    '## 完整字节与实际来源深度\n\n',
    f"原包 {M['resident_original_count']} 个 resident 文件，{M['original_binding_count']} 条明确直接绑定；另保留 {M['external_original_path_count']} 条原外部路径，共 {M['original_objects']} 条原对象路径，身份与文件集合零差异。只遍历明列直接数组，不把 ancestor freeze 的保留视为递归全文阅读或重审。\n\n",
    f"[完整原绑定映射]({target})：{A['map_identity']['bytes']} B，SHA256 {A['map_identity']['sha256']}。分片对象按索引顺序无分隔拼接原 UTF-8；未改原 path、角色、历史状态或 helper 正文。\n\n",
    '[解析规格](publication-metadata/original-packet-specification.json) · [映射附着](publication-metadata/publication-map-attachment.json) · [精确发布清单](root/source-manifest.json)\n\n',
    'BSC 原主文/整审/实际接受由 root 完整接收，早期独立形成载体及全部祖先未继承；GRM/ATR/AW、ICRL 的各 actor 读域分别列明。SP 实际作者 integration 没有被改称 whole-author acceptance；NFK/CFK 旧 carrier 缺口保持真实范围。含 AGENTS2 正文的旧 peer337 整包排除。\n\n',
    '## 并发、前批回执及实际发布\n\n',
    '准备 main 4a2fa9db8b57b2f19580f3bb1c9721cb17beb668，本 unit 为前批 APQ 回执后的 fa61ea95ed2e0dac16449b4b0b50485c2a721aeb。十三 peer units 与共享路径只读，旧后台完全停止 UNKNOWN。发布使用即时 main 与 nonforce expected-head，研究后完整原 UTF-8 读回及独立回执另记。\n\n',
    '[前批 APQ 实际结束观察](root/previous-apq-receipt-publication-observation.json) · [本批开场只读核对](root/opening-remote-and-concurrency-observation.json)\n\n',
    '所有数学手推；只执行本人实际全文读过的 root 自写有限 metadata/text 程序，所收 helpers 惰性保存。两稿未宣称的全实费用、正 J、统一尾和原共形极限保持 OPEN。\n'
]
save(D / 'index.md', ''.join(lines))
extras = list(M['publication_extra_files']) + list(A['files'])

def extra(path, destination, role):
    extras.append({'source': path.relative_to(W).as_posix(), 'destination': destination,
                   'role': role, 'expected': identity(path)})

for name in ['publication-map-attachment.json', 'original-packet-specification.json']:
    extra(D / name, P + '/publication-metadata/' + name, 'Exact native mapping specification or attachment')
extra(W / 'oct12-cwm-publication-preparation/map_frozen_packets_v4.py',
      P + '/publication-metadata/map_frozen_packets_v4.py', 'Unchanged fully read root-owned native mapping source')
extra(D / 'index.md', P + '/index.md', 'Reader index and actual complete roles')
extra(D / 'report.md', REPORT, 'OCM/FPM report; original problem OPEN')
for name in ['opening-remote-and-concurrency-observation.json', 'actual-source-chain-closure.json',
             'root-packet-specification.json', 'prepare_seed.py', 'prepublication-execution.md']:
    extra(D / name, P + '/root/' + name, 'Actual root preparation or own inert metadata source')
extra(W / 'oct12-cwm-publication-preparation/seal_root_packets.py', P + '/root/seal_root_packets.py',
      'Unchanged fully read root-owned seal source')
for name in ['prepare_additive_batch.py', 'assemble_batch.py']:
    extra(W / 'oct11-root-continuation/plb-tools' / name, P + '/root/' + name,
          'Unchanged fully read root-owned finite assembly source')
extra(W / 'oct12-geo-transport-recovery/read_staged_batch.py', P + '/root/read_staged_batch.py',
      'Unchanged fully read root-owned exact UTF-8 transport source')
extra(W / 'oct12-apq-receipt-publication-observation.json',
      P + '/root/previous-apq-receipt-publication-observation.json', 'Actual previous APQ completion observation')
extra(W / 'oct12-apq-publication-preparation/receipt_metadata.py',
      P + '/root/previous-apq-receipt-metadata.py', 'Actual prior root-owned receipt metadata source')
extras.append({'source': str(D.relative_to(W) / 'publication-seed.json'),
               'destination': P + '/root/publication-seed.json',
               'role': 'Own seed; exact identity bound by later source manifest'})
expected = {'ENTRY.md': '7186b9fcfd455f7ed46e239ae3e13bbbaff7cfde',
            'README.md': 'cdd5c2ad7b4e1e071b0923cc357e0099f2a74b44',
            'output/status.md': '9dcf95e0ebed1b8a8c1f72b9875e4f99d4accb6d'}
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
        anchor = '**APQ 实际电流后验与原选择颜色接续（2026-10-12）**：'
        insertion = '**OCM/FPM 真实完成记录与原一次幂费用（2026-10-13）**：' + brief + ' ' + links + '\n\n'
    else:
        anchor = '## APQ 接续：实际电流后验与原选择颜色条件律'
        insertion = '## OCM/FPM 接续：真实普通完成记录与原一次幂费用\n\n' + brief + '\n\n' + links + '\n\n'
    navigation.append({'baseline_source': source.relative_to(W).as_posix(), 'destination': name,
                       'expected_baseline_blob': blob, 'anchor': anchor, 'insertion': insertion})
seed = {'workspace': str(W), 'unit_prefix': U, 'batch': 'OCM/FPM original completion and first-power costs',
        'fixed_research_commit': M['fixed_preparation_main'],
        'current_preparation_note': 'Two complete candidates, each one whole nonauthor review and actual author acceptance; newest own tree must match APQ receipt.',
        'roles_and_adoption': C['roles_and_adoption'],
        'generated_directory': str(D.relative_to(W) / 'generated'),
        'output_directory': 'oct13-ordinary-completion-first-power-publication-v1',
        'remote_source_manifest': P + '/root/source-manifest.json',
        'frozen_groups': [], 'extra_files': extras, 'navigation': navigation}
save(D / 'publication-seed.json', json.dumps(seed, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({'index': identity(D / 'index.md'), 'seed': identity(D / 'publication-seed.json'),
                  'extra_paths': len(extras), 'navigation_paths': len(navigation)}))
