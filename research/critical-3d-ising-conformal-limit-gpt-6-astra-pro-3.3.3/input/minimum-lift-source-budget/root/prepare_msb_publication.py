"""Root-owned publication metadata/assembly setup; no mathematical computation."""

import hashlib
import json
from pathlib import Path

ROOT = Path("/workspace/scratch/028fc82c1e64")
OWN = ROOT / "oct11-root-continuation"
UNIT = "research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3"
PACKAGE = "input/minimum-lift-source-budget"


def identity(path):
    data = path.read_bytes()
    return {
        "bytes": len(data), "LF": data.count(b"\n"), "CR": data.count(b"\r"),
        "sha256": hashlib.sha256(data).hexdigest(),
        "git_blob": hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest(),
    }


def save_new(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists() and path.read_bytes() != data:
        raise ValueError("Refuse replacement of differing bytes: " + str(path))
    if not path.exists():
        path.write_bytes(data)


groups = [
    {
        "source_directory": "oct11-source-response-route",
        "freeze": "preparation-freeze.json",
        "expected_sha256": "9a500ec0c3605f82747002ab804fbe3b9da241c80d605922bfed131dd14412fc",
        "destination": PACKAGE + "/author",
        "role": "Author independently frozen old-source preparation",
    },
    {
        "source_directory": "oct11-source-response-route",
        "freeze": "candidate/candidate-freeze.json",
        "expected_sha256": "ba0d522c7389bee910c657de8f697c1a00e92eb82f25f4cf03bf91f620858238",
        "destination": PACKAGE + "/author",
        "role": "Exact frozen MSB-v1 author package",
    },
    {
        "source_directory": "oct11-main-frontier-audit/review-preparation",
        "freeze": "freeze.json",
        "expected_sha256": "5e11dea2cc23e9b2dc3f0514499270e055f466c31c5e3b0e1c3a4812e622180f",
        "destination": PACKAGE + "/review/preparation",
        "role": "Current nonauthor reviewer independently frozen old-source preparation",
    },
    {
        "source_directory": "oct11-main-frontier-audit/msb-review",
        "freeze": "review-freeze.json",
        "expected_sha256": "124ea4dbd710abcceea004c8b64d5659272c05f2d9b574da35b36fb16f652a3f",
        "destination": PACKAGE + "/review/candidate",
        "role": "Exact complete current independent nonauthor review",
    },
]

extras = []


def extra(source, destination, role):
    extras.append({
        "source": source, "destination": destination, "role": role,
        "expected": identity(ROOT / source),
    })


extra("oct11-source-response-route/candidate/minimum-lift-source-budget-and-response-denominator.md",
      "work/minimum-lift-source-budget-and-response-denominator.md", "Exact canonical frozen author body")
extra("oct11-main-frontier-audit/msb-review/complete-independent-review.md",
      "work/review-minimum-lift-source-budget-and-response-denominator.md", "Exact canonical complete review")

for source, target in [
    ("msb-output-report.md", "output/continuation-minimum-lift-source-budget-2026-10-11.md"),
    ("msb-source-audit.md", "input/minimum-lift-source-budget-source-audit.md"),
    ("msb-package-readme.md", PACKAGE + "/README.md"),
]:
    extra("oct11-root-continuation/" + source, target, "Current root editorial record")

for name in [
    "resumption-checkpoint.json", "initial-source-responses.json",
    "concurrency-observation-1.json", "concurrency-observation-2.json",
    "concurrency-observation-3.json", "recovery-observation.md",
    "four-cycle-prediction-contrast.md", "ising3-mass-intake.md",
    "ising3-mass-intake-sources.json", "late-peer-intake.md",
    "late-peer-source-manifest.json", "root-review-bytecheck.json",
    "author-acceptance-observation.json", "metadata_support.py",
    "assemble_batch.py", "prepare_msb_publication.py",
]:
    extra("oct11-root-continuation/" + name, PACKAGE + "/root/" + name,
          "Root current source, recovery, contribution or metadata record")

for name in ["main-frontier-audit.md", "audit-sources.json"]:
    extra("oct11-main-frontier-audit/" + name, PACKAGE + "/root/" + name,
          "Fixed-main fourteen-unit intake, exact bytes and actual reading scope")
for path in sorted((OWN / "late-peer-sources").glob("*.md")):
    extra(path.relative_to(ROOT).as_posix(), PACKAGE + "/root/late-peer-sources/" + path.name,
          "Exact concurrent peer source copy; scope in root late-peer intake")

native_rows = []
group_records = []
for group in groups:
    base = ROOT / group["source_directory"]
    frozen_path = base / group["freeze"]
    fid = identity(frozen_path)
    if fid["sha256"] != group["expected_sha256"]:
        raise ValueError("Changed freeze")
    record = json.loads(frozen_path.read_bytes())
    rows = record.get("files", record.get("bound_files"))
    if rows is None:
        raise ValueError("Unsupported actual MSB freeze schema")
    for row in rows:
        rel = row["path"]
        actual = identity(base / rel)
        for key, value in actual.items():
            if key in row and row[key] != value:
                raise ValueError("Frozen body mismatch: " + rel)
        native_rows.append({
            "path": group["destination"] + "/" + rel,
            "source_native_base": group["source_directory"],
            "source_relative_path": rel, "role": group["role"], **actual,
        })
    native_rows.append({
        "path": group["destination"] + "/" + group["freeze"],
        "source_native_base": group["source_directory"],
        "source_relative_path": group["freeze"], "role": group["role"] + ": freeze", **fid,
    })
    group_records.append({**group, "bound_files": len(rows), "freeze_identity": fid})

entry_insert = r"""MSB 接续采用 [minimum-lift-source-budget-and-response-denominator](work/minimum-lift-source-budget-and-response-denominator.md) 与其 [当前完整非作者审查](work/review-minimum-lift-source-budget-and-response-denominator.md)：在同一最小命中完成测度上证明 \(\int g_{H_k}(W)^2\,d\mathfrak F_R\le\delta_R\)，固定 \(1_A\xi\le K\) 后同时有 terminal full-pool 预算 \(K\delta_R/p\)。保留原始两个先验、真实第二残余源、回答后递减及普通未来；NPF 的池仍为 \(\{a,b\}\cup V(F_\tau)\)，IRM 仍限原 corridor 与 \(\Lambda_u=\delta_u^{-\vartheta}\) 日程。raw Gaussian response／cemetery TV 已付，弱源分母和 earlier-graph 正对比仍未付；有限四环反例不自动转成实际 NS 反例。528 LF 主文及 276 LF 当前独立审查原字节归档，当前非作者一票、祖先新增零票；root 四环贡献按作者侧记录。全文和 14 unit 接续 intake 见 [2026-10-11 MSB 报告](output/continuation-minimum-lift-source-budget-2026-10-11.md)、[source audit](input/minimum-lift-source-budget-source-audit.md) 与 [原生冻结包](input/minimum-lift-source-budget/README.md)。原始非 Gaussian 共形极限问题仍 OPEN。

"""
readme_insert = r"""## MSB 接续：同测度源平方预算与未付归一化分母

2026-10-11，Ising 3.3.3 正式采用 [MSB 主文](work/minimum-lift-source-budget-and-response-denominator.md) 与 [完整非作者审查](work/review-minimum-lift-source-budget-and-response-denominator.md)。精确 minimum-lift 投影保留完整外部平方和 source 分母，以 GKS 得到 \(\int g_{H_k}(W)^2\,d\mathfrak F_R\le\delta_R\)；在固定初始 sector \(1_A\xi\le K\) 上，同一测度还满足 \(\int(\ell_\tau+q_\tau^{\rm full})\,d\mathfrak F_R\le K\delta_R/p\)。原输入 IRM corridor 若另假定 deficit collapse，其已有正 hit 质量同时集中于弱源和小 fresh terminal prediction。原 corridor 域、cap 日程、ordinary completion、真实第二源和原观察池均保持。

DSS 支持的 raw response 和 cemetery-TV 得到当前完整重建与核验；\(g_H(S)^{-1}\) 对弱源的放大、earlier-graph 正方差对比与实际 native upper 仍未支付。四环反例否定通用系数一预测比较，但不宣称实际 NS 实现。全部 528 LF 正文和十项请求已有一份当前完整独立非作者审查（276 LF，PASS within stated scope，0 必改）；root 是四环共同作者，不增加审稿票。冻结时正文中的未审时态原样保留，由本节及完整 review 记录后来采用。

本批同时只读核对全部 14 个平等 unit 的实际入口与选定来源，并记录后续 peer 并发；不修改其他 unit，不把 metadata 或标签当作证明。详见 [MSB 接续报告](output/continuation-minimum-lift-source-budget-2026-10-11.md)、[source audit](input/minimum-lift-source-budget-source-audit.md)、[冻结包入口](input/minimum-lift-source-budget/README.md)。SSG 选中物理自旋稿在独立审查中，本批不预记通过。原题全部量词保留，状态 **OPEN**。

"""
status_insert = readme_insert.replace("(work/", "(../work/").replace("(output/", "(").replace("(input/", "(../input/")
nav_specs = [
    ("ENTRY.md", "IC 接续采用", entry_insert, "cc48a55ce42d6164102f10c40f203bfe58752f08"),
    ("README.md", "## IC 接续：原输入保留费与 native 预测差值", readme_insert,
     "98258a16a2aac4d9b7ffa9cb4677282cfc05e435"),
    ("output/status.md", "## IC 接续：原输入保留费与 native 预测差值", status_insert,
     "fdb4b2113faa3ffc10b47f4de7081356908f6718"),
]
nav_records = []
for name, anchor, insertion, expected_blob in nav_specs:
    source = OWN / "navigation-baseline" / name
    old = source.read_bytes()
    if identity(source)["git_blob"] != expected_blob:
        raise ValueError("Unexpected navigation baseline")
    token = anchor.encode()
    if old.count(token) != 1:
        raise ValueError("Non-unique navigation anchor: " + name)
    added = insertion.encode()
    new = old.replace(token, added + token, 1)
    if new.replace(added, b"", 1) != old or new.count(added) != 1:
        raise ValueError("Non-reversible navigation insertion")
    target = OWN / "navigation-msb" / name
    save_new(target, new)
    extra(target.relative_to(ROOT).as_posix(), name, "Reversible additive navigation insertion")
    nav_records.append({"path": name, "before": identity(source), "after": identity(target),
                        "anchor": anchor, "inserted_bytes": len(added),
                        "removing_exact_single_insert_restores_original_bytes": True})

manifest = {
    "unit": "Ising 3.3.3", "batch": "MSB-v1",
    "original_problem": "OPEN",
    "fixed_research_commit": "10ca00b79a25321da9d5e850f9a72963e11e7dde",
    "own_unit_baseline_tree": "0bc162c63006f0d174c227e2cc7eedb50042cc85",
    "native_groups": group_records, "native_files_including_freezes": native_rows,
    "editorial_and_canonical_files": [
        {"path": e["destination"], "source": e["source"], "role": e["role"], **e["expected"]}
        for e in extras if e["destination"] not in [n[0] for n in nav_specs]
    ],
    "navigation": nav_records,
    "manifest_self_excluded_from_bound_file_list": True,
    "current_complete_nonauthor_reviews": 1, "new_ancestor_reviews": 0,
    "root_substantive_coauthor": True,
    "canonical_candidate_frozen_status_line": "Unchanged statement at author freeze time; later review is recorded in wrapper and complete review.",
    "publication_scope": "Declared paths only within current unit, latest actual root tree and nonforce expected-parent update; no success pre-recorded.",
}
manifest_path = OWN / "msb-source-manifest.json"
save_new(manifest_path, (json.dumps(manifest, ensure_ascii=False, indent=2) + "\n").encode())
extra(manifest_path.relative_to(ROOT).as_posix(), "input/minimum-lift-source-budget-source-manifest.json",
      "Exact native mappings and root current metadata manifest")

config = {
    "workspace": str(ROOT), "output_directory": "oct11-msb-publication-v1",
    "unit_prefix": UNIT, "batch": "MSB-v1", "frozen_groups": groups, "extra_files": extras,
}
config_path = OWN / "msb-assembly-config.json"
save_new(config_path, (json.dumps(config, ensure_ascii=False, indent=2) + "\n").encode())

old_tree = json.loads((OWN / "fixed-unit-tree.json").read_bytes())
old_rows = old_tree["tree"]
old_paths = {r["path"] for r in old_rows}
planned = [r["path"] for r in native_rows] + [e["destination"] for e in extras]
duplicates = len(planned) - len(set(planned))
allowed_existing = {n[0] for n in nav_specs}
collisions = sorted({x for x in planned if x in old_paths} - allowed_existing)
if duplicates or collisions:
    raise ValueError(json.dumps({"duplicate_destinations": duplicates, "collisions": collisions}))

print(json.dumps({
    "config": str(config_path), "manifest": str(manifest_path),
    "native_count_including_freezes": len(native_rows),
    "extra_files": len(extras), "planned_files": len(planned),
    "new_files": len(planned) - len(allowed_existing),
    "changed_navigation": len(allowed_existing),
    "duplicate_destinations": duplicates, "unexpected_existing_collisions": collisions,
    "all_navigation_insertions_reversible": True,
    "remote_mutations": 0, "mathematical_program": False,
}, ensure_ascii=False))
