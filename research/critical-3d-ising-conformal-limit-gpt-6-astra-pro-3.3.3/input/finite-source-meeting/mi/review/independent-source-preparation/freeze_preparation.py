from pathlib import Path
import hashlib
import json
import shutil

ROOT = Path(__file__).resolve().parent
BASE = ROOT.parents[1]
U = BASE / "ising-model/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3"

def identity(p, relative=None):
    b = p.read_bytes()
    return {"path": relative or p.name, "bytes": len(b), "LF": b.count(b"\n"),
            "CR": b.count(b"\r"), "sha256": hashlib.sha256(b).hexdigest(),
            "git_blob": hashlib.sha1(b"blob " + str(len(b)).encode() + b"\0" + b).hexdigest()}

def save_json(p, data):
    p.parent.mkdir(parents=True, exist_ok=True)
    assert not p.exists(), p
    p.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")

def copy_exact(source, relative):
    target = ROOT / relative
    target.parent.mkdir(parents=True, exist_ok=True)
    assert not target.exists(), target
    shutil.copyfile(source, target)
    assert source.read_bytes() == target.read_bytes()
    return identity(target, relative)

def bound_by(p, freeze_path, relative):
    ledger = json.loads(freeze_path.read_text())
    rows = ledger["objects"]
    item = next(x for x in rows if x["path"] == relative)
    actual = identity(p)
    for k in ("bytes","LF","CR","sha256","git_blob"):
        if k in item:
            assert item[k] == actual[k], (p, k)
    return {"freeze_origin": str(freeze_path.relative_to(BASE)), "freeze_identity": identity(freeze_path), "bound_path": relative}

ar_dir = BASE / "averaged-current-return-followup"
ar_review = BASE / "averaged-current-return-review"
gm_dir = BASE / "iic-root-mass-followup"
gm_review = BASE / "iic-root-mass-continuation-review"
bi_dir = BASE / "iic-intersection-bubble-followup"
bi_review = BASE / "iic-intersection-bubble-continuation-review"
specs = [
    ("CT",ar_dir/"sources/CT.md", "af683cb597eceaf8fd0f9831100f8cd7b74166b2605d811bdd69bd948ba1336c", [[1,243]],[], ar_dir/"freeze.json","sources/CT.md"),
    ("CT-review",ar_dir/"sources/CT-review.md", "2b4700ef53b23f7350392178c01fcad697ed5434e224d39924759f26ed3a6b14",[[1,296]],[],ar_dir/"freeze.json","sources/CT-review.md"),
    ("AR",ar_dir/"short-source-switching-and-gaussian-return.md","4bc147439dd2156c94c8ab8127ba003992215674924ab32c3617e0108fbfa1cf",[[1,197]],[],ar_dir/"freeze.json","short-source-switching-and-gaussian-return.md"),
    ("AR-review",ar_review/"review-short-source-switching-and-gaussian-return.md","d68be8eba93252372ea3044214759e40ac590792e47d08425095336d404c431a",[[1,116]],[],ar_review/"freeze.json","review-short-source-switching-and-gaussian-return.md"),
    ("AR-correction",BASE/"averaged-current-return-postfreeze-reading-correction/reading-and-handoff-correction.md","68ed343cd8dd9cbecec2be5c9533107aeca3c155afdbe0bebfed9990ebca0cdc",[[1,12]],[],None,None),
    ("SC",U/"work/shared-current-avoidance-affinity.md","0dce98dc5bc7e6174e3ba8b22f69d5aba3c743c474be4af007871c2b437b1e2f",[[1,265]],[],None,None),
    ("SC-review",U/"work/review-shared-current-avoidance-affinity.md","ef7f2f138b29c85fbd991a0c1df0997f1a054106df060e8175f6f22000ba6a17",[[1,240]],[],None,None),
    ("GWI",U/"work/growing-window-pair-source-iic.md","ff8fcd45dc523acdc4581e2adb498ae5eb9e6d551aece1de61c13374e69c0a3c",[[1,646]],[],None,None),
    ("GWI-review",U/"work/review-growing-window-pair-source-iic.md","9a4d4c7ea645f4ecc56a68f328878232dba9c720266673ed4d4b97cc4ce9f237",[[1,488]],[],None,None),
    ("OQ",BASE/"core-tail-followup/original-query-occupation-and-polynomial-core-cost.md","9635c93c3c9b855ee8ef9eb42ad56d8fd0046ffec8933602226b1cce67744d6e",[[1,80]],[],BASE/"core-tail-followup/freeze.json","original-query-occupation-and-polynomial-core-cost.md"),
    ("GM",gm_dir/"gaussian-root-mass-in-the-original-current-iic.md","5e7706540675a77c3a7ebb157c943d22cadf7fc04ff8a1060f62268e34814d75",[],[[1,201]],gm_dir/"freeze.json","gaussian-root-mass-in-the-original-current-iic.md"),
    ("GM-review",gm_review/"review-gaussian-root-mass-in-the-original-current-iic.md","6e42e23f22367fd1d088e56fc25f2bd38ac19e47baed7baebf5e4b36fb001493",[],[[1,114]],gm_review/"freeze.json","review-gaussian-root-mass-in-the-original-current-iic.md"),
    ("BI",bi_dir/"independent-iic-intersections-and-bubble-growth.md","4079e82b41685ae7c4fc2bcb6356f08527218278f3b8d6cdd0c9f3f7b01011d4",[],[[1,224]],bi_dir/"freeze.json","independent-iic-intersections-and-bubble-growth.md"),
    ("BI-review",bi_review/"review-independent-iic-intersections-and-bubble-growth.md","b957a6ea058cf8c44396ec52ae5f958af1ed5d1850e04f5267507e7a10c2a2ba",[],[[1,102]],bi_review/"freeze.json","review-independent-iic-intersections-and-bubble-growth.md"),
]
snapshot_path = BASE / "iic-regression-preparation-parent.json"
snapshot = json.loads(snapshot_path.read_text())
assert snapshot["head"] == "632d3f605c360a20b414d7b67dc3151c57e766d4"
assert snapshot["tree"]["sha"] == "360e87d085e0b42a38bc40d5496a8d487b38c7d8"
assert snapshot["tree"]["truncated"] is False
leaves = {x["path"]:x for x in snapshot["tree"]["tree"]}
selected_leaves = []
sources = []
originals_before = {}
for tag,p,expected,fresh,retained,freeze,bound in specs:
    old = identity(p)
    assert old["sha256"] == expected, (tag, old)
    originals_before[str(p)] = old
    obj = copy_exact(p, "sources/" + tag + ".md")
    row = {"id": tag, "origin": str(p.relative_to(BASE)), **obj,
           "fresh_ranges":fresh,"retained_ranges":retained,
           "complete_read": (fresh or retained) == [[1,old["LF"]]]}
    if freeze is not None:
        row["binding"] = bound_by(p, freeze, bound)
    if tag in ("CT","CT-review","SC","SC-review","GWI","GWI-review"):
        name = {"CT":"component-containment-and-reflected-hilbert-tails.md",
                "CT-review":"review-component-containment-and-reflected-hilbert-tails.md"}.get(tag,p.name)
        remote = U.relative_to(BASE/"ising-model").as_posix()+"/work/"+name
        leaf = leaves[remote]
        assert leaf["sha"] == old["git_blob"]
        assert leaf["size"] == old["bytes"]
        row["snapshot_binding"] = {"head":snapshot["head"],"true_tree":snapshot["tree"]["sha"],"leaf":leaf}
        selected_leaves.append(leaf)
    sources.append(row)
assert (BASE/"shared-avoidance-review/review-shared-current-avoidance-affinity.md").read_bytes() == (U/"work/review-shared-current-avoidance-affinity.md").read_bytes()

raw = BASE/"averaged-transport-application/shared-current-avoidance-affinity.md"
assert identity(raw)["sha256"] == "8b85a05b6cff24a4d761ff90407b378e1bcc5ad4ce1d3c40348785e6073fa5cd"
assert identity(raw)["CR"] == 1
raw_copy = copy_exact(raw, "originals/SC-raw-frozen.md")
archive_path = U/"input/shared-current-avoidance-frozen-manuscripts.json"
archive = json.loads(archive_path.read_text())
entry = next(x for x in archive["manuscripts"] if x["filename"] == "shared-current-avoidance-affinity.md")
assert entry["exact_frozen_text"].encode() == raw.read_bytes()
old_token = bytes.fromhex(entry["mapping"]["old_hex"])
new_token = bytes.fromhex(entry["mapping"]["new_hex"])
assert raw.read_bytes().count(old_token) == entry["mapping"]["occurrences"] == 1
assert raw.read_bytes().replace(old_token,new_token) == (U/"work/shared-current-avoidance-affinity.md").read_bytes()
sc_projection = {k:v for k,v in entry.items() if k != "exact_frozen_text"}
sc_projection.update({"archive_identity":identity(archive_path),"raw_source_copy":raw_copy,
                      "exact_frozen_text_bytes_verified":True,"declared_mapping_verified":True})
save_json(ROOT/"bindings/SC-typography-projection.json", sc_projection)
copy_exact(BASE/"averaged-transport-application/shared-current-avoidance-affinity.freeze.json","bindings/SC-original-freeze.json")
for label,path in [
    ("AR-author",ar_dir/"freeze.json"),("AR-review",ar_review/"freeze.json"),
    ("AR-correction",BASE/"averaged-current-return-postfreeze-reading-correction/freeze.json"),
    ("GM-author",gm_dir/"freeze.json"),("GM-review",gm_review/"freeze.json"),
    ("BI-author",bi_dir/"freeze.json"),("BI-review",bi_review/"freeze.json"),
    ("OQ-author",BASE/"core-tail-followup/freeze.json"),
]:
    copy_exact(path,"bindings/"+label+"-freeze.json")
copy_exact(bi_review/"reading-scope.json","bindings/retained-BI-reading-scope.json")
save_json(ROOT/"bindings/snapshot-projection.json",{
    "origin":str(snapshot_path.relative_to(BASE)),"snapshot_identity":identity(snapshot_path),
    "head":snapshot["head"],"true_tree":snapshot["tree"]["sha"],"truncated":False,
    "exact_selected_leaves":selected_leaves,"fresh_remote_GET":False
})
fresh = sum(b-a+1 for x in sources for a,b in x["fresh_ranges"])
retained = sum(b-a+1 for x in sources for a,b in x["retained_ranges"])
assert fresh == 2583 and retained == 641
save_json(ROOT/"source-identities-and-reading.json",{
    "reader":"foundation_audit","candidate_opened":False,"candidate_formulas_received":False,
    "source_count":len(sources),"sources":sources,
    "fresh_repository_LF":fresh,"retained_complete_repository_LF":retained,
    "raw_SC_additional_text_read_claimed":False,
    "primary_new_reading":0,"primary_cache_copied":False,
    "primary_antecedents":[
        {"url":"https://arxiv.org/html/2406.15243v1","version":"v1","role":"GWI's attributed regular-scale and local-IIC input; not freshly reopened"},
        {"url":"https://arxiv.org/html/2406.15243v2","version":"v2","role":"AR's local-IIC input and prior BI law comparison; retained scopes only"},
        {"url":"https://arxiv.org/html/1912.07973v4","version":"v4","role":"GWI two-hit and prior BI Fourier contract; not freshly reopened"},
        {"url":"https://arxiv.org/html/2404.05700v2","version":"v2","role":"AR old two-point bounds and prior BI bubble input; not freshly reopened"}
    ],
    "reviewer_roles":["old SC author","source-history/core/geometry and posterior author or coauthor","BI and RM reviewer"],
    "old_GWI_review_role":"targeted collaborative checks before old author freeze explicitly disclosed; no relabeling",
    "new_review_votes":0,"new_ancestor_votes":0,
    "mathematical_programs":0,"received_helpers_executed":0,
    "self_written_metadata_invocations":1,
    "truncation_disclosure":"Broad locators truncated; one combined mathematical display truncated AR-review, then AR-review fully redisplayed separately. Large SC JSON used only via exact semantic projection."
})
for name,old in originals_before.items():
    assert identity(Path(name)) == old
save_json(ROOT/"metadata-evidence.json",{
    "all_source_hashes_verified":True,"source_copies":len(sources),
    "SC_raw_copy":True,"SC_mapping_and_review_equality":True,
    "snapshot_selected_leaves_verified":len(selected_leaves),
    "original_sources_unchanged":True,"candidate_access":False,
    "math_programs":0,"received_helpers_executed":0,"uv_metadata_invocations":1,
    "repository_remote_mutations":False,
    "external_entire_papers_or_images_archived":False
})
objects = [identity(p,p.relative_to(ROOT).as_posix()) for p in sorted(ROOT.rglob("*"))
           if p.is_file() and p != ROOT/"freeze.json"]
save_json(ROOT/"freeze.json",{
    "schema":"original-Gaussian-pair-IIC-pre-candidate-source-preparation",
    "reader":"foundation_audit","candidate_opened":False,"candidate_formulas_received":False,
    "status":"Independent old-source preparation frozen before candidate access",
    "new_review_votes":0,"new_ancestor_votes":0,"mathematical_programs":0,
    "received_helpers_executed":0,"metadata_invocations":1,
    "bound_file_count":len(objects),"total_packet_file_count":len(objects)+1,"objects":objects
})
print(json.dumps({"status":"preparation frozen","total_files":len(objects)+1,"bound_files":len(objects),
                  "fresh_LF":fresh,"retained_LF":retained,
                  "main":identity(ROOT/"source-preparation.md"),
                  "freeze":identity(ROOT/"freeze.json")},ensure_ascii=False,indent=2))
