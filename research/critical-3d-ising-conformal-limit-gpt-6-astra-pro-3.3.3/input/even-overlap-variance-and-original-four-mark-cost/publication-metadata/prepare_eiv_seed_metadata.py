"""Root-owned EIV additive staging seed; identity and navigation metadata only."""
from pathlib import Path
import hashlib
import json

ROOT = Path("/workspace/scratch/028fc82c1e64")
BASE = ROOT / "oct11-root-continuation"
UNIT = "research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3"
PACKAGE = "input/even-overlap-variance-and-original-four-mark-cost"
REPORT = "continuation-even-overlap-variance-and-original-four-mark-cost-2026-10-12.md"
mapping = json.loads((BASE / "eiv-root-intake/original-binding-publication-map.json").read_bytes())
assert mapping["original_binding_count"] == 304
assert mapping["resident_extras_count"] == 177
assert mapping["all_identity_and_fileset_differences"] == 0


def identity(path):
    body = path.read_bytes()
    body.decode("utf-8", errors="strict")
    return dict(bytes=len(body), LF=body.count(b"\n"), CR=body.count(b"\r"),
                final_LF=body.endswith(b"\n"), sha256=hashlib.sha256(body).hexdigest(),
                git_blob=hashlib.sha1(b"blob " + str(len(body)).encode() + b"\0" + body).hexdigest())


rid = identity(BASE / "eiv-root-intake/reception-freeze.json")
assert rid["sha256"] == "cedd715edf2d3107724af8dfb22ab99e561c38a1f31a7c9b4f4c35cbc8b287e8"
groups = [dict(source_directory="oct11-root-continuation/eiv-root-intake",
               freeze="reception-freeze.json", expected_sha256=rid["sha256"],
               destination=PACKAGE + "/root",
               role="Root complete EIV reception and304 original-binding map;23 bound;0 new proof or independent review votes")]
extras = list(mapping["publication_extra_files"])


def extra(source, destination, role):
    extras.append(dict(source=source, destination=destination, role=role, expected=identity(ROOT / source)))


extra("oct11-selected-spin-route/next-original-colored-variance-comparison/even-overlap-variance-and-the-original-four-mark-cost.md",
      "work/even-overlap-variance-and-the-original-four-mark-cost.md",
      "Exact canonical EIV sole-author main324, all26 formulas and original pending-at-formation header")
extra("oct11-source-response-route/eiv-review/complete-independent-review.md",
      "work/review-even-overlap-variance-and-the-original-four-mark-cost.md",
      "Exact canonical complete EIV nonauthor review116; one stated-scope PASS,0 repairs")
extra("oct11-root-continuation/eiv-continuation-report.md", "output/" + REPORT,
      "Current full EIV adoption and mathematical-scope report; original problem OPEN")
extra("oct11-root-continuation/eiv-package-index.md", PACKAGE + "/index.md",
      "Full mathematical and original-packet reading entry")
for name in ("prepare_additive_batch.py", "assemble_batch.py"):
    extra("oct11-root-continuation/plb-tools/" + name, PACKAGE + "/publication-metadata/" + name,
          "Root's own staging metadata helper, fully read before use; no mathematical program")
extra("oct11-root-continuation/prepare_eiv_seed_metadata.py",
      PACKAGE + "/publication-metadata/prepare_eiv_seed_metadata.py",
      "Root's own EIV seed generation source; metadata only")
extra("oct11-root-continuation/discover_eiv_mapping_metadata.py",
      PACKAGE + "/publication-metadata/discover_eiv_mapping_metadata.py",
      "Root's own exact-original-path mapping discovery source; metadata only")
assert len(extras) == 185

entry = "**EIV 偶重叠方差与原四标记成本接续（2026-10-12）**："
entry += "[报告](output/" + REPORT + ") · [完整包](" + PACKAGE + "/index.md)。"
entry += "逆相关偶测试的精确协方差、完整原四标记成本的空间判据和同H族的衰减方差下界；一票完整非作者PASS、作者接受、0修补。原一致空间比率及真实选中正响应未支付，原题OPEN。\n\n"
heading = "## EIV 接续：偶重叠方差与完整原四标记成本\n\n"
paragraph = "已完整接收EIV324 LF、26式及全部证明的独审与作者接受。原偶测试的平方成本等于完整四标记似然平方矩；全部实尺度有空间成本下界，同一H族有匹配上界及对数方差下界。同一尺度族上一致成本等价于原bubble比率有界，后者和真实选中正响应仍未支付。单票PASS，0必改/阻塞/未决/修补；原题OPEN。"
navigation = []
for destination, blob, anchor, insertion in (
    ("ENTRY.md", "f1abbff9255002c661040f054c4798e5044d4d9e",
     "**WPV 整个原池响应与完整 colored-FK 方差接续（2026-10-12）**：", entry),
    ("README.md", "13c2ff3fcd40d57415685cc45057c0c0b87bb7a6",
     "## WPV 接续：整个原池响应与完整 colored-FK 方差",
     heading + paragraph + "[报告](output/" + REPORT + ") · [完整包](" + PACKAGE + "/index.md)。\n\n"),
    ("output/status.md", "163b0e0fb9e390fb42d4331069bf4d33ab41ade5",
     "## WPV 接续：整个原池响应与完整 colored-FK 方差",
     heading + paragraph + "[报告](" + REPORT + ") · [完整包](../" + PACKAGE + "/index.md)。\n\n"),
):
    source = "oct12-wpv-publication-v1/" + UNIT + "/" + destination
    assert identity(ROOT / source)["git_blob"] == blob
    assert (ROOT / source).read_text().count(anchor) == 1
    navigation.append(dict(destination=destination, baseline_source=source,
                           expected_baseline_blob=blob, anchor=anchor, insertion=insertion))

seed = dict(workspace=str(ROOT), unit_prefix=UNIT,
            batch="EIV-v1 even overlap variance and complete original four-mark cost",
            fixed_research_commit="d7713db95404c390b69b6c474307a1be682eceeb",
            current_preparation_note="Actual main d771/root655b/research0894; own095f unchanged from actual WPV receipt134df. Complete own-map has11882 blob leaves;26 old exact original-path references checked. Use fresh actual parent before CAS; old backend full-stop UNKNOWN.",
            roles_and_adoption={
                "EIV": dict(author="/root/selected_spin_route", reviewer="/root/source_response_route",
                            complete_review="PASS within stated scope", independent_votes=1,
                            mandatory=0, blockers=0, unresolved=0, candidate_repairs=0,
                            actual_complete_author_acceptance_received=True),
                "root": "Complete reception, source and identity checks, coordination and sole publisher;0 EIV proof contributions or independent votes.",
                "original_freezes": "54 author +66 preparation +154 review +30 author acceptance =304 immutable original bindings;266 current and38 old references. Separate23-binding root freeze.",
                "resident_extras": "44 author +51 preparation +73 review +9 acceptance =177 exact resident files. All original mixed/absolute external manifests retained unchanged and resolved by explicit map.",
                "source_scope": "One new exact GCV freeze copy is chronology-only; no child binding or GCV mathematics adoption by this EIV package.",
                "scope": "Full main324,26 formulas,15 continuous unnumbered groups,10 requests. Original priors, integer records, actual common even law and complete cost. All-real lower/spatial criterion; same-H upper/log estimate.",
                "history": "All formation-time pending headers and author/reviewer/root contact and recovery histories unchanged. Later full author acceptance is separately received; no retrospective GCV/EIV reading.",
                "remaining": "Uniform original spatial ratio and genuine selected centered response remain unpaid; no optimal Gaussian prediction upper bound or original continuum conclusion.",
                "original_problem": "OPEN"},
            generated_directory="oct11-root-continuation/eiv-generated",
            output_directory="oct12-eiv-publication-v1",
            remote_source_manifest=PACKAGE + "/source-manifest.json",
            frozen_groups=groups, extra_files=extras, navigation=navigation)
target = BASE / "eiv-publication-seed.json"
assert not target.exists()
target.write_text(json.dumps(seed, ensure_ascii=False, indent=2) + "\n")
print(json.dumps(dict(seed=str(target), identity=identity(target), native_groups=len(groups),
                      extras=len(extras), navigation=len(navigation), remote_mutations=0,
                      mathematical_program=False)))
