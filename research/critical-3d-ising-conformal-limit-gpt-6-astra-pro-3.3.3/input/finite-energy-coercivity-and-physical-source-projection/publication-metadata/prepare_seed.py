"""Root-owned FEP additive staging seed; all source bodies treated as inert bytes."""
from pathlib import Path
import hashlib
import json

W = Path("/workspace/scratch/028fc82c1e64")
D = W / "oct11-root-continuation/fep-publication-preparation"
U = "research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3"
P = "input/finite-energy-coercivity-and-physical-source-projection"
REPORT = "continuation-finite-energy-coercivity-and-physical-source-projection-2026-10-12.md"
def identity(path):
    b = path.read_bytes()
    b.decode("utf-8")
    return dict(bytes=len(b), LF=b.count(b"\n"), CR=b.count(b"\r"),
                final_LF=b.endswith(b"\n"), sha256=hashlib.sha256(b).hexdigest(),
                git_blob=hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest())
mapping = json.loads((D / "original-binding-publication-map.json").read_bytes())
assert mapping["original_binding_count"] == 397
assert mapping["resident_original_count"] == 97 and mapping["standalone_external_files"] == 90
assert mapping["all_identity_and_fileset_differences"] == 0
assert identity(D/"original-binding-publication-map.json")["sha256"] == "eda1461d4ab7a5793089e2b1555d2c59fe639c04d24fd994bfb8286361376a02"
extras = list(mapping["publication_extra_files"])
def extra(source, destination, role):
    extras.append(dict(source=source, destination=destination, role=role, expected=identity(W/source)))
for name in ("original-binding-publication-map.json", "packet-specs.json",
             "opening-remote-observation.json", "prepare_seed.py"):
    extra(str((D/name).relative_to(W)), P+"/publication-metadata/"+name,
          "Root publication metadata; exact identities and actual scope, no mathematical execution")
for name in ("ref", "commit", "root", "research", "own"):
    extra(str((D/"remote"/(name+".json")).relative_to(W)),
          P+"/publication-metadata/remote/"+name+".json", "Exact saved fixed-main connector metadata response")
for name in ("metadata.py", "history/metadata_first_executed.py", "execution-observation.md",
             "freeze_root_receptions.py", "map_frozen_packets.py"):
    extra("oct11-root-continuation/author-acceptance-tools/"+name,
          P+"/author-acceptance-tools/"+name, "Root-owned acceptance metadata or preserved execution history")
for name in ("prepare_additive_batch.py", "assemble_batch.py"):
    extra("oct11-root-continuation/plb-tools/"+name, P+"/publication-metadata/"+name,
          "Root-owned additive staging helper, fully read before use")
extra("oct11-root-continuation/lqp-receipt-publication-observation.json",
      P+"/publication-metadata/lqp-receipt-publication-observation.json",
      "Actual completed preceding LQP receipt observation; old published receipt unchanged")
extra("oct11-source-response-route/original-positive-response-route/finite-energy-projection-candidate/finite-energy-coercivity-and-original-physical-source-projection.md",
      "work/finite-energy-coercivity-and-original-physical-source-projection.md", "Exact original337-LF sole-author main")
extra("oct11-selected-spin-route/fep-review/complete-independent-review.md",
      "work/review-finite-energy-coercivity-and-original-physical-source-projection.md", "Exact original140-LF complete nonauthor review")
extra(str((D/"report.md").relative_to(W)), "output/"+REPORT, "Complete root adoption report; original problem OPEN")
extra(str((D/"index.md").relative_to(W)), P+"/index.md", "Complete packet, exact sources and role/scope entry")
ob = json.loads((D/"opening-remote-observation.json").read_bytes())
assert ob["current_own_unchanged"] and ob["fixed_own"] == "ec0a5af6c649135ca08309111357eac94fda750c"
prior = json.loads((W/"oct12-lqp-publication-v1/staging-manifest.json").read_bytes())
old = {r["unit_path"]:r for r in prior["files"]}
entry = "**FEP 最近邻强制性与原物理源投影接续（2026-10-12）**：[报告](output/"+REPORT+") · [完整包]("+P+"/index.md)。原最近邻模型支付确定有限能量方差与币噪声常数；同一原联合律给出物理投影、源均值和 TV 比较，受限共同 q 选择保留真实归一化。正热比、一般选择成本及原终端高斯捕获仍缺。整篇非作者 PASS、作者接受、0候选修补；原题 OPEN。\n\n"
heading = "## FEP 接续：最近邻强制性与原物理源投影\n\n"
summary = "完整接收337 LF/28式、全部未编号论证、整篇独审及作者接受。81诱导匹配支付原最近邻方差下界及有限噪声比；物理方差、共同 q 缺口、H 响应与 TV 界保留同一原两先验/整数/物理核和尺度族。噪声比无需消失的条件物理分离结论不证明正热比，不替代终端池高斯观察。独立11/13读数附注保留，0候选修补；原题 OPEN。"
nav = []
for destination, anchor, insertion in (
    ("ENTRY.md", "**LQP 实际 Lq 选择密度与完整原池预测接续（2026-10-12）**：", entry),
    ("README.md", "## LQP 接续：实际 Lq 选择与完整原池预测",
     heading+summary+"[报告](output/"+REPORT+") · [完整包]("+P+"/index.md)。\n\n"),
    ("output/status.md", "## LQP 接续：实际 Lq 选择与完整原池预测",
     heading+summary+"[报告]("+REPORT+") · [完整包](../"+P+"/index.md)。\n\n"),
):
    row = old[destination]
    path = Path(row["local_stage"])
    assert identity(path)["git_blob"] == row["git_blob"]
    assert path.read_text().count(anchor) == 1
    if destination == "ENTRY.md":
        assert row["git_blob"] == "21cfbd79832b4ec3311acd686b6252bb7a1ac8dc"
    if destination == "README.md":
        assert row["git_blob"] == "b2c1bf859372ea5945e4326f03483e0262330b4b"
    nav.append(dict(destination=destination, baseline_source=str(path.relative_to(W)),
                    expected_baseline_blob=row["git_blob"], anchor=anchor, insertion=insertion))
seed = dict(
    workspace=str(W), unit_prefix=U,
    batch="FEP-v1 original NN finite-energy coercivity and physical source projection",
    fixed_research_commit=ob["fixed_main"],
    current_preparation_note="Five successful fixed-main GETs, complete nonrecursive root/research/own frames, unchanged own ec0a5af6; old backend full stop UNKNOWN. Refresh expected parent before nonforce publication.",
    roles_and_adoption=dict(
        author="/root/source_response_route", reviewer="/root/selected_spin_route",
        independent_votes=1, review="PASS within stated scope",
        required_changes=0, mathematical_blockers=0, unresolved_objections=0, candidate_repairs=0,
        author_acceptance="Complete author response accepted; no candidate edits",
        root="Reception, source/identity mapping, report and publication; zero new proof, repair or vote",
        packet_mapping="397 original bindings,97 resident originals,97 external original paths in90 exact standalone files",
        complete_scope="337 LF,28 formulas,16 continuous main blocks,10 requests; full independent140-LF review and separate postfreeze13-LF precision note",
        paid="Original deterministic finite-c NN coercivity and finite noise ratio; nonnested physical projections, source-mean/TV bounds and restricted common-Q selection",
        unproved="Positive growing-source thermal ratio; arbitrary completed-j mass/cost and physical-to-terminal-Gaussian capture; original full conformal target",
        original_problem="OPEN",
    ),
    generated_directory="oct11-root-continuation/fep-publication-preparation/generated",
    output_directory="oct12-fep-publication-v1",
    remote_source_manifest=P+"/source-manifest.json",
    frozen_groups=[], extra_files=extras, navigation=nav,
)
target = D/"publication-seed.json"
with target.open("x", encoding="utf-8") as stream:
    json.dump(seed, stream, ensure_ascii=False, indent=2)
    stream.write("\n")
print(json.dumps(dict(path=str(target), identity=identity(target), extras=len(extras),
                      navigation=len(nav), original_bindings=397, differences=0)))

