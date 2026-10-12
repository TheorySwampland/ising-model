"""Root-owned QRC index, reversible navigation and staging seed; metadata only."""
from pathlib import Path
import hashlib
import json

W = Path("/workspace/scratch/028fc82c1e64")
D = W / "oct12-qrc-publication-recovery"
U = "research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3"
P = "input/original-query-restoration-and-paid-terminal-clearing"
M = json.loads((D / "original-binding-publication-map.json").read_bytes())
A = json.loads((D / "publication-map-attachment.json").read_bytes())
G = json.loads((W / "oct12-geo-publication-v1/staging-manifest.json").read_bytes())

def identity(path):
    b = path.read_bytes()
    b.decode("utf-8")
    return dict(bytes=len(b), LF=b.count(b"\n"), CR=b.count(b"\r"),
                final_LF=b.endswith(b"\n"), sha256=hashlib.sha256(b).hexdigest(),
                git_blob=hashlib.sha1(b"blob " + str(len(b)).encode() + b"\0" + b).hexdigest())

def save_new(path, text):
    with path.open("x", encoding="utf-8") as f:
        f.write(text)

assert len(M["packet_counts"]) == 9
assert M["original_binding_count"] == 219
assert M["resident_original_count"] == 136
assert M["external_original_path_count"] == 26
assert M["all_identity_and_fileset_differences"] == 0
assert A["map_identity"] == identity(D / "original-binding-publication-map.json")
descriptions = {
    "qrc-review-preparation": "纯旧合同准备；候选接触之前冻结，0票",
    "qrc-author": "QRC原主文、形成、直接来源与作者自检",
    "qrc-review": "完整非作者独审，一张整篇PASS票",
    "qrc-author-acceptance": "原作者实际完整接收；未改候选，0新增票",
    "qrc-root-reception": "root实际接收、直接字节核验；0新增票",
    "peer331-f5-fqe-source": "F5/FQE原文、配对审稿、实际接受及精确链接映射",
    "peer331-f5-fqe-root": "root对F5/FQE的实际来源接收与范围",
    "peer338-qf45-root": "QF45真空标签/新FK来源的明确条件核范围",
    "peer336-wd-root": "WD原池弱剂量正文、整审和实际作者接受",
}
lines = [
    "# QRC：原查询恢复与已支付终端清除\n\n",
    "**Ising 3.3.3 · 2026-10-12 UTC · 原始问题 OPEN。**\n\n",
    "完整原实验的查询恢复差保留符号；其负部和终端清除损失由原四阶缺损支付。恢复差正部给原根响应及实际高斯观察能量的下界，宏观正下界仍未证明。初始终端分量最大值证书的消失没有被误用为完整响应上界。\n\n",
    "先读[研究报告](../../output/continuation-original-query-restoration-and-paid-terminal-clearing-2026-10-12.md)，再读[完整主文](qrc-author/query-restoration-variance-and-paid-terminal-clearing.md)、[完整独审](qrc-review/complete-independent-review.md)、[实际作者接受](qrc-author-acceptance/author-response.md)和[root接收](qrc-root-reception/root-reception.md)。\n\n",
    "## 完整冻结对象及角色\n\n",
    "| 原包 | 文件数（含原freeze） | 原直接绑定数 | 实际角色 |\n",
    "| --- | ---: | ---: | --- |\n",
]
for row in M["packet_counts"]:
    label = row["label"]
    freeze_name = Path(row["freeze_path"]).name
    lines.append(f"| [{label}]({label}/{freeze_name}) | {row['resident_files']} | {row['binding_count']} | {descriptions[label]} |\n")
lines += [
    "\n九包共有136个原 resident 文件、219项原直接绑定；另有26条包外直接对象路径，共162条原对象路径。全部六项字节身份和原 resident 文件集合比较为0差异。相同身份的重复对象与重复审稿不增加角色或票数。F5/FQE、QF45、WD均按原来源范围接收，各unit地位平等。\n\n",
    "## 原字节保全及大对象\n\n",
    "原freeze、绝对绑定路径、正文和原形成记录均不改写。173个物理叶保存这些对象；其中两个较大原对象以有序UTF-8原字节片段加索引保存。每片仅在完整UTF-8字符边界分开；按顺序无分隔拼接后与原对象逐字节相等。被分片对象的原逻辑目标路径明确不声称存在。完整映射自身也用同样方式保存，不能将片段当作改写后的证明或新阅读。\n\n",
]
for row in M["original_object_registry"].values():
    target = row["publication_target"]
    if target["kind"] == "exact_ordered_utf8_fragments":
        dest = target["reconstruction_index"].removeprefix(P + "/")
        name = Path(row["original_path"]).name
        lines.append(f"- [{name} 的原字节重建索引]({dest})：{row['identity']['bytes']:,} B；原SHA256 `{row['identity']['sha256']}`。\n")
map_index = A["map_target"]["reconstruction_index"].removeprefix(P + "/")
lines += [
    f"- [完整219项绑定映射的重建索引]({map_index})：{A['map_identity']['bytes']:,} B；SHA256 `{A['map_identity']['sha256']}`。\n\n",
    "[映射附着声明](publication-metadata/publication-map-attachment.json)列明完整映射本身及三个物理叶；[原包规格](publication-metadata/original-packet-specification.json)限定解析的原字段，保留大小写不同的原身份表示。[源到发布清单](root/source-manifest.json)列出最终叶及三处精确可逆导航插入。收到的所有程序均为惰性文本，没有执行、导入、source或改用；仅执行root自行编写并完整阅读的有限元数据和文本装配程序。\n\n",
    "## 发布边界\n\n",
    "只修改本unit既有目录。发布前重新核对最新main、本unit的GEO回执后树及其他十三个unit；旧后台是否完全停止仍UNKNOWN。开场观察保留当时尚未完成审稿的历史状态；其后已经完成的独审、作者接受和root接收各有自己的实际冻结记录，未追写早期记录。\n\n",
    "[上一GEO回执的实际观察](root/previous-geo-receipt-publication-observation.json)保留前批完整结束证据。本批远端提交、全叶完整UTF-8读回与其他树保持情况只由随后实际生成的 `root/publication-receipt.json` 记载；当前准备不预填成功。原纯幂、唯一全实网格场律及非高斯共形联合目标仍OPEN。\n",
]
save_new(D / "index.md", "".join(lines))

extras = M["publication_extra_files"] + A["files"]
def extra(source, destination, role):
    source = Path(source)
    assert source.is_relative_to(W)
    extras.append(dict(source=source.relative_to(W).as_posix(), destination=destination,
                       role=role, expected=identity(source)))

for name in ("publication-map-attachment.json", "original-packet-specification.json", "map_frozen_packets_v3.py"):
    extra(D / name, P + "/publication-metadata/" + name, "Exact root-owned binding/attachment declaration or inert own mapping source")
extra(D / "index.md", P + "/index.md", "Reader navigation; original target and role boundaries")
extra(D / "report.md", "output/continuation-original-query-restoration-and-paid-terminal-clearing-2026-10-12.md", "QRC research report and exact peer-source scope")
extra(D / "opening-remote-and-concurrency-observation.json", P + "/root/opening-remote-and-concurrency-observation.json", "Actual historical opening; later review state is separate")
extra(D / "prepare_seed.py", P + "/root/prepare_seed.py", "Root-written fully read metadata/text preparation source")
for name in ("ref", "commit", "root", "research", "own"):
    extra(D / "remote" / (name + ".json"), P + "/root/opening-remote/" + name + ".json", "Original fixed-chain GitHub JSON-value capture; not original server whitespace")
for name in ("prepare_additive_batch.py", "assemble_batch.py"):
    extra(W / "oct11-root-continuation/plb-tools" / name, P + "/root/" + name, "Unchanged root-owned fully read additive text assembly source")
extra(W / "oct12-geo-transport-recovery/read_staged_batch.py", P + "/root/read_staged_batch.py", "Unchanged root-owned finite transport metadata source")
extra(W / "oct12-geo-receipt-publication-observation.json", P + "/root/previous-geo-receipt-publication-observation.json", "Actual prior GEO receipt full-byte readback and complement observation")
extras.append(dict(source="oct12-qrc-publication-recovery/publication-seed.json",
                   destination=P + "/root/publication-seed.json",
                   role="Root preparation seed; its identity is in the later source manifest, avoiding a self-hash cycle"))

brief = "固定有界原可测选择下，QRC 原查询恢复差的负部与完整终端清除已由 O(sqrt(delta)) 支付，原根响应由恢复差正部定位；初始分量最大值证书消失不控制最终完整响应。QRC已获一份完整非作者PASS和实际作者接受；F5/FQE、QF45、WD按各自原合同接收。正恢复下界、固定纯幂、唯一全实网格非高斯共形场仍OPEN。"
links = f"[完整批次]({P}/index.md) · [报告](output/continuation-original-query-restoration-and-paid-terminal-clearing-2026-10-12.md)"
block = "## QRC 接续：原查询恢复与已支付终端清除\n\n" + brief + "\n\n" + links + "\n\n"
expected = {
    "ENTRY.md": "f15f3452d4d637520e9c6a6c93e254d0680b8b07",
    "README.md": "cbc018b7332c4fcbd23794ca747e833c8bba64fc",
    "output/status.md": "a56d72e3284b0443c54a4f3c16d3bc2102f3249e",
}
navigation = []
for name, blob in expected.items():
    matches = [r for r in G["files"] if r["unit_path"] == name]
    assert len(matches) == 1 and matches[0]["git_blob"] == blob
    base = Path(matches[0]["local_stage"])
    assert identity(base)["git_blob"] == blob
    entry = name == "ENTRY.md"
    anchor = "**GEO 原池根几何与响应定位接续（2026-10-12）**：" if entry else "## GEO 接续：原池根几何与响应定位"
    insertion = "**QRC 原查询恢复与已支付终端清除接续（2026-10-12）**：" + brief + " " + links + "\n\n" if entry else block
    if name == "output/status.md":
        status_links = f"[完整批次](../{P}/index.md) · [报告](continuation-original-query-restoration-and-paid-terminal-clearing-2026-10-12.md)"
        insertion = "## QRC 接续：原查询恢复与已支付终端清除\n\n" + brief + "\n\n" + status_links + "\n\n"
    navigation.append(dict(baseline_source=base.relative_to(W).as_posix(), destination=name,
                           expected_baseline_blob=blob, anchor=anchor, insertion=insertion))
seed = dict(workspace=str(W), unit_prefix=U,
            batch="QRC original query restoration and paid terminal clearing; exact F5/FQE, QF45 and WD source reception",
            fixed_research_commit=M["fixed_preparation_main"],
            current_preparation_note="Nine immutable packets, 219 original bindings, one whole QRC review and actual author acceptance; newest main and own baseline must be reread before update.",
            roles_and_adoption={"QRC_author":"/root/positive_response_recovery", "whole_reviewer":"/root/blc_adoption_recovery", "whole_review_votes":1, "actual_author_acceptance":True, "root_new_independent_votes":0, "ancestor_votes_added":0, "original_problem":"OPEN"},
            generated_directory="oct12-qrc-publication-recovery/generated",
            output_directory="oct12-qrc-publication-v1",
            remote_source_manifest=P + "/root/source-manifest.json",
            frozen_groups=[], extra_files=extras, navigation=navigation)
save_new(D / "publication-seed.json", json.dumps(seed, ensure_ascii=False, indent=2) + "\n")
print(json.dumps(dict(index=identity(D / "index.md"), seed=identity(D / "publication-seed.json"),
                      extra_paths=len(extras), navigation_paths=len(navigation),
                      fragmented_originals=[r for r in M["original_object_registry"].values()
                                            if r["publication_target"]["kind"] == "exact_ordered_utf8_fragments"])))
