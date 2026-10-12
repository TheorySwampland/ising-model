"""Root-owned GEO additive staging seed; received helpers remain inert."""
from pathlib import Path
import hashlib
import json

W = Path("/workspace/scratch/028fc82c1e64")
D = W / "oct12-geo-publication-recovery"
U = "research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3"
P = "input/original-pool-root-geometry-and-response-localization"
REPORT = "continuation-original-pool-root-geometry-and-response-localization-2026-10-12.md"

def identity(path):
    b = path.read_bytes()
    b.decode("utf-8")
    return dict(bytes=len(b), LF=b.count(b"\n"), CR=b.count(b"\r"),
        final_LF=b.endswith(b"\n"), sha256=hashlib.sha256(b).hexdigest(),
        git_blob=hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest())

mapping = json.loads((D / "original-binding-publication-map.json").read_bytes())
assert mapping["original_binding_count"] == 720
assert mapping["resident_original_count"] == 265
assert mapping["standalone_external_files"] == 82
assert mapping["all_identity_and_fileset_differences"] == 0
assert identity(D / "original-binding-publication-map.json")["sha256"] == "861cdb753c71fd1e392fd1f6f5b358b17fb641c078d8732ae771a269a88b0913"
extras = list(mapping["publication_extra_files"])

def extra(source, destination, role):
    extras.append(dict(source=source, destination=destination,
                       role=role, expected=identity(W / source)))

for name in ("packet-specs.json", "opening-remote-and-concurrency-observation.json",
             "prepare_seed.py", "split_large_metadata.py",
             "original-binding-publication-map-index.json"):
    extra(str((D / name).relative_to(W)), P + "/publication-metadata/" + name,
          "Root metadata and actual role/execution scope")
parts = json.loads((D / "original-binding-publication-map-index.json").read_bytes())
rejoined = b"".join((D / row["file"]).read_bytes() for row in parts["fragments"])
assert rejoined == (D / "original-binding-publication-map.json").read_bytes()
for row in parts["fragments"]:
    extra(str((D / row["file"]).relative_to(W)),
          P + "/publication-metadata/" + row["file"],
          "Exact ordered byte fragment of the whole root binding map; concatenate without separators")
for name in ("ref", "commit", "root", "research", "own"):
    extra(str((D / "remote" / (name + ".json")).relative_to(W)),
          P + "/publication-metadata/remote/" + name + ".json",
          "Current fixed-main plugin JSON-value reserialization, not server whitespace bytes")
old = W / "oct11-root-continuation/geo-publication-preparation"
for path in sorted(p for p in old.rglob("*") if p.is_file()):
    extra(str(path.relative_to(W)),
          P + "/publication-metadata/historical-opening/" + str(path.relative_to(old)),
          "Earlier GEO preparation observation, not the later publication parent")
for name in ("prepare_additive_batch.py", "assemble_batch.py"):
    extra("oct11-root-continuation/plb-tools/" + name,
          P + "/publication-metadata/" + name,
          "Root-owned additive byte staging helper, completely read before use")
extra("oct11-root-continuation/root-reception-tools/map_frozen_packets_v2.py",
      P + "/publication-metadata/map_frozen_packets_v2.py",
      "Root-owned explicit original path/absolute_path mapper, completely read before use")
extra("oct11-root-continuation/cmu-receipt-publication-observation.json",
      P + "/publication-metadata/cmu-receipt-publication-observation.json",
      "Actual complete preceding CMU receipt observation; prior receipt unchanged")
proofs = (
    ("oct11-main-frontier-audit/post-cmu-positive-pool-response-route",
     "root-cardinality-and-exponential-fee-response-obstructions.md",
     "oct11-selected-spin-route/rce-review"),
    ("oct11-main-frontier-audit/post-rce-parity-connectivity-response-route",
     "bridge-conditioning-and-exponential-tails-of-original-path-roots.md",
     "oct11-source-response-route/bpt-review"),
    ("oct11-main-frontier-audit/post-bpt-branching-response-route",
     "local-plaquette-abundance-and-the-original-pool-response.md",
     "oct11-selected-spin-route/blc-review"),
)
for folder, name, review in proofs:
    extra(folder + "/" + name, "work/" + name, "Exact original complete sole-author proof")
    extra(review + "/complete-independent-review.md", "work/review-" + name,
          "Exact complete nonauthor review; one vote for this candidate")
extra(str((D / "report.md").relative_to(W)), "output/" + REPORT,
      "Complete root mathematical adoption report, original problem OPEN")
extra(str((D / "index.md").relative_to(W)), P + "/index.md",
      "Complete fifteen-packet entry and direct source reconstruction")
assert "发布前更新" not in (D / "report.md").read_text()
ob = json.loads((D / "opening-remote-and-concurrency-observation.json").read_bytes())
assert ob["remote_observation"]["own_matches_prior_CMU_receipt"]
assert ob["remote_observation"]["own"] == "a4bbea5ee5162f1001373e28775de890e8e39325"
prior = json.loads((W / "oct12-cmu-publication-v1/staging-manifest.json").read_bytes())
oldrows = {r["unit_path"]: r for r in prior["files"]}
entry = "**GEO 原池根几何与响应定位接续（2026-10-12）**：[报告](output/" + REPORT + ") · [完整包](" + P + "/index.md)。RCE小根/粗指数证书界、BPT桥条件化与完整路径根尾、BLC局部正回路丰度及低丰度原贡献衰减。三篇各有完整独审；RCE/BPT原作者接受，BLC明确为续接接受且保留未完成旧回应。真实正响应与原题仍OPEN。\n\n"
heading = "## GEO 接续：原池根几何与响应定位\n\n"
summary = "完整接收三篇原证明、各自完整独审与实际处置，共十五个冻结包。小根、完整诱导路径根、低正局部回路密度根不能承载固定有界选择下的持续贡献；粗连通下界证书的消失不等于完整系数上界。大而回路丰富的原根仍须支付源权、选择及物理正响应；所有单位平等、原题OPEN。"
navigation = []
expected = {"ENTRY.md": "6c2e0d32bbf040fe794205bd4877889ac5266e76",
            "README.md": "eb0dd87024456cc84895a6cf10c459c3223dc689",
            "output/status.md": "089e4de17ac489b91e46a5bf5c889b30b9418cc0"}
for destination, anchor, insertion in (
    ("ENTRY.md", "**CMU 固定走廊原矩与完整同池系数接续（2026-10-12）**：", entry),
    ("README.md", "## CMU 接续：固定走廊原矩与完整同池系数",
     heading + summary + "[报告](output/" + REPORT + ") · [完整包](" + P + "/index.md)。\n\n"),
    ("output/status.md", "## CMU 接续：固定走廊原矩与完整同池系数",
     heading + summary + "[报告](" + REPORT + ") · [完整包](../" + P + "/index.md)。\n\n"),
):
    row = oldrows[destination]
    path = Path(row["local_stage"])
    assert identity(path)["git_blob"] == row["git_blob"] == expected[destination]
    assert path.read_text().count(anchor) == 1
    navigation.append(dict(destination=destination, baseline_source=str(path.relative_to(W)),
                           expected_baseline_blob=row["git_blob"], anchor=anchor, insertion=insertion))
seed = dict(workspace=str(W), unit_prefix=U,
    batch="GEO-v1 original-pool root geometry and response localization: RCE/BPT/BLC",
    fixed_research_commit=ob["remote_observation"]["main"],
    current_preparation_note="Five successful fixed-main plugin GETs, own a4bbea5 unchanged; old backend full stop UNKNOWN; fresh expected-parent required before publication.",
    roles_and_adoption=dict(author="/root/main_frontier_audit",
        reviewers={"RCE": "/root/selected_spin_route", "BPT": "/root/source_response_route", "BLC": "/root/selected_spin_route"},
        complete_independent_votes_per_candidate=1, additional_root_or_continuation_votes=0,
        candidate_repairs=0,
        RCE_BPT_author_acceptance="Complete original-author responses",
        BLC_acceptance="New continuation/integrator acceptance by /root/blc_adoption_recovery; original-author final response undelivered",
        original_bindings=720, original_resident_files=265, external_original_paths=87,
        standalone_external_files=82, mapping_format="Four exact ordered UTF-8 fragments plus reconstruction index",
        unproved="Same original-pool positive response and full prescribed non-Gaussian conformal limit",
        original_problem="OPEN"),
    generated_directory="oct12-geo-publication-recovery/generated",
    output_directory="oct12-geo-publication-v1",
    remote_source_manifest=P + "/source-manifest.json",
    frozen_groups=[], extra_files=extras, navigation=navigation)
target = D / "publication-seed.json"
with target.open("x", encoding="utf-8") as out:
    json.dump(seed, out, ensure_ascii=False, indent=2)
    out.write("\n")
print(json.dumps(dict(path=str(target), identity=identity(target), extras=len(extras),
                      navigation=len(navigation), original_bindings=720, differences=0)))
