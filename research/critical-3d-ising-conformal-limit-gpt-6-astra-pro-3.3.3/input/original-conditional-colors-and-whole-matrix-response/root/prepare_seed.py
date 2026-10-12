"""Root-owned CWM index, reversible navigation and staging seed; metadata only."""
from pathlib import Path
import hashlib
import json

W = Path("/workspace/scratch/028fc82c1e64")
D = W / "oct12-cwm-publication-preparation"
U = "research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3"
P = "input/original-conditional-colors-and-whole-matrix-response"
REPORT = "output/continuation-original-conditional-colors-and-whole-matrix-response-2026-10-12.md"
M = json.loads((D / "original-binding-publication-map.json").read_bytes())
A = json.loads((D / "publication-map-attachment.json").read_bytes())
G = json.loads((W / "oct12-qrc-publication-v1/staging-manifest.json").read_bytes())
C = json.loads((D / "actual-source-chain-closure.json").read_bytes())

def identity(path):
    b = path.read_bytes()
    b.decode("utf-8")
    return dict(bytes=len(b), LF=b.count(b"\n"), CR=b.count(b"\r"),
                final_LF=b.endswith(b"\n"), sha256=hashlib.sha256(b).hexdigest(),
                git_blob=hashlib.sha1(b"blob " + str(len(b)).encode() + b"\0" + b).hexdigest())

def save_new(path, value):
    with path.open("x", encoding="utf-8") as stream:
        stream.write(value)

assert M["package"] == P and M["all_identity_and_fileset_differences"] == 0
assert A["map_identity"] == identity(D / "original-binding-publication-map.json")
assert C["CQA_actual_author_acceptance_received"] is True
assert C["WMJ_actual_author_acceptance_received"] is True
assert C["root_new_independent_votes"] == 0 and C["original_problem"] == "OPEN"
descriptions = {
    "cqa-author": "CQA 完整原稿、原直接来源、形成及自检",
    "cqa-review-preparation": "CQA 审者先行纯旧合同准备，0票",
    "cqa-review": "CQA 一张完整非作者审查票",
    "cqa-author-acceptance": "CQA 原作者真实接受，0新增独审票",
    "cqa-root-reception": "CQA root 实际接收，0票",
    "wmj-author": "WMJ 完整原稿、全部原形成及直接来源",
    "wmj-review-preparation": "WMJ 审者先行纯旧合同准备，0票",
    "wmj-display-note": "独立原显示修正；保留 CR-bearing 原件",
    "wmj-review": "WMJ 一张完整非作者审查票",
    "wmj-author-acceptance": "WMJ 原作者真实接受，0新增独审票",
    "wmj-root-reception": "WMJ root 实际接收，0票",
}
assert set(descriptions) == {r["label"] for r in M["packet_counts"]}
lines = [
    "# CWM：原条件颜色、方差余项与全矩阵原池系数\n\n",
    "**Ising 3.3.3 · 2026-10-12 UTC · 原始问题 OPEN。**\n\n",
    "CQA 给出原商图颜色条件律、接触及外部均值的真实方差身份，并支付小分量费用；大分量坏事件预算仍需证明。WMJ 将同一原标量 J 与整个条件矩阵及实际弱观察系数相连，覆盖正交余项；正 J 仍未证明。\n\n",
    "[研究报告](../../" + REPORT + ") · [CQA 完整主文](cqa-author/conditional-quotient-colors-and-the-original-variance-surplus.md) · [CQA 完整审查](cqa-review/complete-independent-review.md) · [WMJ 完整主文](wmj-author/actual-entry-positivity-and-whole-matrix-original-coefficient.md) · [WMJ 完整审查](wmj-review/complete-independent-review.md)\n\n",
    "## 冻结链与真实角色\n\n",
    "| 原包 | 文件数（含原freeze） | 原直接绑定数 | 角色 |\n",
    "| --- | ---: | ---: | --- |\n",
]
for row in M["packet_counts"]:
    label = row["label"]
    name = Path(row["freeze_path"]).name
    lines.append(f"| [{label}]({label}/{name}) | {row['resident_files']} | {row['binding_count']} | {descriptions[label]} |\n")
lines.append(
    "\nCQA 作者 /root/p70_source_recovery，完整非作者审查 /root/blc_adoption_recovery；"
    "WMJ 作者 /root/positive_response_recovery，完整非作者审查 /root/p70_source_recovery。"
    "两篇各有且仅有一张完整新审查票。WMJ 审者的旧 CQA checkpoint 贡献已披露，"
    "它不是 WMJ 证明前提；当前 root 仅接收，不增加票数。[真实闭合记录](root/actual-source-chain-closure.json)给出实际接受对象。\n\n"
)
lines.append(
    f"本批保留 {len(M['packet_counts'])} 个原冻结包、{M['resident_original_count']} 个原 resident 文件、"
    f"{M['original_binding_count']} 项所选原直接绑定及 {M['external_original_path_count']} 条包外原路径，"
    f"合计 {M['original_objects']} 条原对象路径。所有原身份与原文件集合核对为0差异。"
    "重复来源对象和重复审稿不产生新角色、证明或票。\n\n"
)
lines += [
    "## 原身份及可重建字节\n\n",
    "原冻稿、原元数据字段和原绝对路径不重写。五项原身份仍保留五项；root 另测的末尾 LF 不冒称原作者已声明。"
    "大对象只在 UTF-8 字符边界分片，按索引原顺序无分隔拼接即可恢复全部原字节；原逻辑整对象路径明确不声称存在。\n\n",
]
for row in M["original_object_registry"].values():
    target = row["publication_target"]
    if target["kind"] == "exact_ordered_utf8_fragments":
        dest = target["reconstruction_index"].removeprefix(P + "/")
        lines.append(f"- [{Path(row['original_path']).name} 的重建索引]({dest})：{row['identity']['bytes']:,} B，SHA256 {row['identity']['sha256']}。\n")
target = A["map_target"]
map_dest = target.get("reconstruction_index", target.get("destination")).removeprefix(P + "/")
lines += [
    f"- [完整原绑定映射]({map_dest})：{A['map_identity']['bytes']:,} B，SHA256 {A['map_identity']['sha256']}。\n\n",
    "[映射附着](publication-metadata/publication-map-attachment.json)、[原包解析规格](publication-metadata/original-packet-specification.json)"
    "和[源到发布清单](root/source-manifest.json)保留每个原绑定与实际发布目标。只解析显式指定的直接数组，"
    "保存某个旧 freeze 不等于重新审查其全部祖先。收到的 helpers 保持惰性。\n\n",
    "## 并发与实际发布\n\n",
    "开场与追加只读观察各保留当时事实。本 unit 在这些观察中保持前批 QRC 回执后树，其他 unit 有真实并发提交。"
    "旧后台是否完全停止仍 UNKNOWN；未确认旧续接没有计入成果。发布前再次检查最新 main 与本 unit 全树，"
    "按实际期望前置提交更新，只写 Ising 3.3.3，并保留其余十三个 unit 及共享树。\n\n",
    "[前批 QRC 实际结束观察](root/previous-qrc-receipt-publication-observation.json)随本批保留。"
    "本批提交和全叶完整 UTF-8 读回只由随后实际生成的 root/publication-receipt.json 声明，不预填成功。"
    "原纯幂、唯一全实网格场及同场非高斯共形联合目标仍 OPEN。\n",
]
save_new(D / "index.md", "".join(lines))

extras = M["publication_extra_files"] + A["files"]
def extra(source, destination, role):
    source = Path(source)
    assert source.is_relative_to(W)
    extras.append(dict(source=source.relative_to(W).as_posix(), destination=destination,
                       role=role, expected=identity(source)))

for name in ("publication-map-attachment.json", "original-packet-specification.json", "map_frozen_packets_v4.py"):
    extra(D / name, P + "/publication-metadata/" + name, "Exact root mapping declaration or inert own source")
extra(D / "index.md", P + "/index.md", "Reader navigation with actual roles and source scope")
extra(D / "report.md", REPORT, "CQA/WMJ research report, with unpaid hypotheses retained")
for name in ("opening-remote-and-concurrency-observation.json", "additional-readonly-observation.json",
             "actual-source-chain-closure.json", "prepare_seed.py", "seal_root_packets.py",
             "root-packet-specification.json", "inspect_reception_metadata.py", "prepublication-execution.md"):
    extra(D / name, P + "/root/" + name, "Actual root reception/preparation record or own inert metadata source")
for name in ("prepare_additive_batch.py", "assemble_batch.py"):
    extra(W / "oct11-root-continuation/plb-tools" / name, P + "/root/" + name, "Unchanged root-owned fully read text assembly source")
extra(W / "oct12-geo-transport-recovery/read_staged_batch.py", P + "/root/read_staged_batch.py", "Root-owned finite transport source")
extra(W / "oct12-qrc-receipt-publication-observation.json",
      P + "/root/previous-qrc-receipt-publication-observation.json", "Actual prior QRC receipt and complement observation")
extras.append(dict(source="oct12-cwm-publication-preparation/publication-seed.json",
                   destination=P + "/root/publication-seed.json",
                   role="Root preparation seed; identity supplied by later source manifest"))

brief = "CQA 明确原条件反铁磁颜色律、外部均值方差费用及已付小分量界，大分量坏事件预算仍未付；WMJ 以同一原标量 J 控制整个条件矩阵（含正交余项），并给同固定走廊的实际弱观察正下极限等价。两篇各有一份完整非作者审查及实际作者接受；正 J、方差消失族和原非高斯共形联合目标仍 OPEN。"
links = f"[完整批次]({P}/index.md) · [报告]({REPORT})"
block = "## CWM 接续：原条件颜色与全矩阵原池系数\n\n" + brief + "\n\n" + links + "\n\n"
expected = {
    "ENTRY.md": "26826a0b9ea1459b5e00ce8e00e5d0a460da6c32",
    "README.md": "f77ae9fcafa998b9030b641ce57cd5b81f583f04",
    "output/status.md": "b9c934d9f6d272f60f957eecba160548ce509393",
}
navigation = []
for name, blob in expected.items():
    rows = [row for row in G["files"] if row["unit_path"] == name]
    assert len(rows) == 1 and rows[0]["git_blob"] == blob
    base = Path(rows[0]["local_stage"])
    assert identity(base)["git_blob"] == blob
    entry = name == "ENTRY.md"
    anchor = "**QRC 原查询恢复与已支付终端清除接续（2026-10-12）**：" if entry else "## QRC 接续：原查询恢复与已支付终端清除"
    insertion = "**CWM 原条件颜色与全矩阵原池系数接续（2026-10-12）**：" + brief + " " + links + "\n\n" if entry else block
    if name == "output/status.md":
        local_links = f"[完整批次](../{P}/index.md) · [报告]({Path(REPORT).name})"
        insertion = "## CWM 接续：原条件颜色与全矩阵原池系数\n\n" + brief + "\n\n" + local_links + "\n\n"
    navigation.append(dict(baseline_source=base.relative_to(W).as_posix(), destination=name,
                           expected_baseline_blob=blob, anchor=anchor, insertion=insertion))
seed = dict(workspace=str(W), unit_prefix=U, batch="CWM original conditional colors and whole-matrix response",
            fixed_research_commit=M["fixed_preparation_main"],
            current_preparation_note="Two complete separate manuscripts/reviews/actual author acceptances. Fresh remote own-tree guard required before update.",
            roles_and_adoption={"CQA_author":"/root/p70_source_recovery", "CQA_reviewer":"/root/blc_adoption_recovery",
                                "WMJ_author":"/root/positive_response_recovery", "WMJ_reviewer":"/root/p70_source_recovery",
                                "new_whole_review_votes":2, "root_new_independent_votes":0,
                                "ancestor_votes_added":0, "original_problem":"OPEN"},
            generated_directory="oct12-cwm-publication-preparation/generated",
            output_directory="oct12-cwm-publication-v1",
            remote_source_manifest=P + "/root/source-manifest.json",
            frozen_groups=[], extra_files=extras, navigation=navigation)
save_new(D / "publication-seed.json", json.dumps(seed, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({"index": identity(D / "index.md"), "seed": identity(D / "publication-seed.json"),
                  "extra_paths": len(extras), "navigation_paths": 3}))
