"""Root-authored ARB navigation and exact-byte publication seed; no mathematics."""
from pathlib import Path
import hashlib
import json

W = Path("/workspace/scratch/028fc82c1e64")
D = W / "oct12-arb-publication-preparation"
U = "research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3"
P = "input/all-real-bounded-density-whole-matrix"
REPORT = "output/continuation-all-real-bounded-density-whole-matrix-2026-10-12.md"
M = json.loads((D / "original-binding-publication-map.json").read_bytes())
A = json.loads((D / "publication-map-attachment.json").read_bytes())
G = json.loads((W / "oct12-cwm-publication-v1/staging-manifest.json").read_bytes())
C = json.loads((D / "actual-source-chain-closure.json").read_bytes())

def identity(path):
    raw = path.read_bytes()
    raw.decode("utf-8")
    return {"bytes": len(raw), "LF": raw.count(b"\n"), "CR": raw.count(b"\r"),
            "final_LF": raw.endswith(b"\n"), "sha256": hashlib.sha256(raw).hexdigest(),
            "git_blob": hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()}

def save(path, text):
    with path.open("x", encoding="utf-8") as stream:
        stream.write(text)

assert M["package"] == P and M["all_identity_and_fileset_differences"] == 0
assert M["original_binding_count"] == 207 and M["original_objects"] == 94
assert A["map_identity"] == identity(D / "original-binding-publication-map.json")
assert C["actual_author_acceptance_received"] and C["root_independent_votes"] == 0
assert C["whole_independent_votes"] == 1 and C["original_problem"] == "OPEN"
brief = "原始全池第五矩在固定有界真实 precolor 行类上支付三个联合成本，给出每个实半径的整个条件矩阵、原标量 J 与实际弱观察响应比较；保留完整方差余项。一份完整非作者整审和实际作者接受已完成。正原 J、无界密度端点与原非高斯共形联合目标仍 OPEN。"
lines = ["# ARB：全实半径的有界密度原全矩阵响应\n\n",
         "**Ising 3.3.3 · 2026-10-12 UTC · 原始问题 OPEN。**\n\n", brief + "\n\n",
         "[研究报告](../../" + REPORT + ") · [完整原稿](author/all-real-bounded-density-whole-matrix.md) · [完整独立审稿](review/complete-independent-review.md) · [实际作者接受](author-acceptance/actual-author-acceptance.md)\n\n",
         "## 原冻结包与实际角色\n\n",
         "| 原包 | 原文件数（含 freeze） | 原直接绑定数 | 角色 |\n",
         "| --- | ---: | ---: | --- |\n"]
roles = {"author": "当前 root 的唯一新应用稿，0 独审票",
         "review-preparation": "审者看候选前的 F5/FQE/WD 纯旧源准备，0 票",
         "wmj-source-preparation": "审者看候选前的 WMJ 实际完成来源准备，0 票",
         "review": "一份覆盖整稿的完整非作者审查",
         "author-acceptance": "原写作作者实际接受，0 新独审票",
         "root-reception": "两份原准备与后到真实接受的接续记录，0 票"}
assert set(roles) == {row["label"] for row in M["packet_counts"]}
for row in M["packet_counts"]:
    label = row["label"]
    freeze = Path(row["freeze_path"]).name
    lines.append(f"| [{label}]({label}/{freeze}) | {row['resident_files']} | {row['binding_count']} | {roles[label]} |\n")
map_target = A["map_target"].get("reconstruction_index", A["map_target"].get("destination")).removeprefix(P + "/")
lines.extend([
    "\nARB 新应用作者为 /root，完整非作者审查为 /root/blc_adoption_recovery。作者的实际接受已在独立目录完成并冻结；旧 pending 头保持原样，不倒填。F5/FQE、WMJ、WD 的原作者、完整审稿及真实接受保持各自角色，没有祖先票累计。\n\n",
    "## 原对象与真实源深度\n\n",
    "本批保持六个原冻结包、52 个原 resident 文件、207 项显式原直接绑定、42 条包外原路径，共 94 条原对象路径。全部原身份和原集合核对零差异。原稿、原字段和原路径不重写，收到的 helpers 保持惰性。仅解析规格列出的直接数组，保存旧 freeze 不等于当前 actor 已读或重审其全部祖先。\n\n",
    f"[完整原绑定映射的重建索引]({map_target})：{A['map_identity']['bytes']} B，SHA256 {A['map_identity']['sha256']}；将两段原 UTF-8 字节按顺序无分隔拼接，恢复整份原映射。其逻辑整文件路径未创建。94 条原对象路径的完整字节均直接保存，未分片。\n\n",
    "[原解析规格](publication-metadata/original-packet-specification.json) · [映射附着](publication-metadata/publication-map-attachment.json) · [真实闭合记录](root/actual-source-chain-closure.json) · [源到发布清单](root/source-manifest.json)\n\n",
    "## 并发与实际发布\n\n",
    "开场 main 为 cf09d8c9e46da446d1a0f46d942821e50f7dd16e，本 unit 保持 CWM 回执后树 6fa9e40dc425361962049c15ac406a1e915ed4af。旧后台完全停止仍 UNKNOWN；未确认旧续接不记成果。发布前重新读最新 main 和本 unit 全树，按 actual expected_sha 且 force false 接续，只写本 unit，保留十三个 peer 及共享树。\n\n",
    "[前批 CWM 实际结束观察](root/previous-cwm-receipt-publication-observation.json)保留全部真实回执、后续读回和并发恢复事实。本批的实际研究提交、全文件读回及保护范围由随后生成的 root/publication-receipt.json 记录，不预填成功。\n"
])
save(D / "index.md", "".join(lines))
extras = list(M["publication_extra_files"]) + list(A["files"])

def extra(path, destination, role):
    assert path.is_relative_to(W)
    extras.append({"source": path.relative_to(W).as_posix(), "destination": destination,
                   "role": role, "expected": identity(path)})

for name in ["publication-map-attachment.json", "original-packet-specification.json"]:
    extra(D / name, P + "/publication-metadata/" + name, "Exact native mapping specification and reconstruction")
extra(W / "oct12-cwm-publication-preparation/map_frozen_packets_v4.py",
      P + "/publication-metadata/map_frozen_packets_v4.py", "Unchanged own fully read native mapping source")
extra(D / "index.md", P + "/index.md", "Reader index and actual role boundaries")
extra(D / "report.md", REPORT, "All-real bounded-row research report; original goal OPEN")
for name in ["opening-remote-and-concurrency-observation.json", "actual-source-chain-closure.json",
             "root-packet-specification.json", "prepare_seed.py", "prepublication-execution.md"]:
    extra(D / name, P + "/root/" + name, "Actual root preparation or own inert metadata source")
extra(W / "oct12-cwm-publication-preparation/seal_root_packets.py",
      P + "/root/seal_root_packets.py", "Unchanged own fully read root seal source")
for name in ["prepare_additive_batch.py", "assemble_batch.py"]:
    extra(W / "oct11-root-continuation/plb-tools" / name, P + "/root/" + name,
          "Unchanged own fully read finite text assembly source")
extra(W / "oct12-geo-transport-recovery/read_staged_batch.py",
      P + "/root/read_staged_batch.py", "Unchanged own finite exact UTF-8 transport source")
extra(W / "oct12-cwm-receipt-publication-observation.json",
      P + "/root/previous-cwm-receipt-publication-observation.json", "Actual previous CWM receipt completion")
extra(W / "oct12-cwm-publication-preparation/receipt_metadata.py",
      P + "/root/previous-cwm-receipt-metadata.py", "Actual prior root-owned finite receipt metadata source")
extras.append({"source": "oct12-arb-publication-preparation/publication-seed.json",
               "destination": P + "/root/publication-seed.json",
               "role": "Own seed, exact identity supplied by subsequent source manifest"})
expected = {"ENTRY.md": "12a0e04f52894eb688817fb0c88185235e939f58",
            "README.md": "e193e487533512a5e26543ea529db5f551b62d16",
            "output/status.md": "450629f12ed30b69239490526dea1d365d952e48"}
navigation = []
for name, blob in expected.items():
    rows = [r for r in G["files"] if r["unit_path"] == name]
    assert len(rows) == 1 and rows[0]["git_blob"] == blob
    source = Path(rows[0]["local_stage"])
    assert identity(source)["git_blob"] == blob
    links = f"[完整批次]({P}/index.md) · [报告]({REPORT})"
    if name == "output/status.md":
        links = f"[完整批次](../{P}/index.md) · [报告]({Path(REPORT).name})"
    if name == "ENTRY.md":
        anchor = "**CWM 原条件颜色与全矩阵原池系数接续（2026-10-12）**："
        insertion = "**ARB 全实半径有界密度全矩阵接续（2026-10-12）**：" + brief + " " + links + "\n\n"
    else:
        anchor = "## CWM 接续：原条件颜色与全矩阵原池系数"
        insertion = "## ARB 接续：全实半径的有界密度原全矩阵响应\n\n" + brief + "\n\n" + links + "\n\n"
    navigation.append({"baseline_source": source.relative_to(W).as_posix(), "destination": name,
                       "expected_baseline_blob": blob, "anchor": anchor, "insertion": insertion})
seed = {"workspace": str(W), "unit_prefix": U, "batch": "ARB all-real bounded-density original whole-matrix response",
        "fixed_research_commit": M["fixed_preparation_main"],
        "current_preparation_note": "Six original frozen packets; actual author acceptance complete; freshly guard same unit before remote update.",
        "roles_and_adoption": {"author": "/root", "whole_reviewer": "/root/blc_adoption_recovery",
                              "whole_independent_votes": 1, "root_independent_votes": 0,
                              "ancestor_votes_added": 0, "original_problem": "OPEN"},
        "generated_directory": "oct12-arb-publication-preparation/generated",
        "output_directory": "oct12-arb-publication-v1", "remote_source_manifest": P + "/root/source-manifest.json",
        "frozen_groups": [], "extra_files": extras, "navigation": navigation}
save(D / "publication-seed.json", json.dumps(seed, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({"index": identity(D / "index.md"), "seed": identity(D / "publication-seed.json"),
                  "extra_paths": len(extras), "navigation_paths": len(navigation)}))
