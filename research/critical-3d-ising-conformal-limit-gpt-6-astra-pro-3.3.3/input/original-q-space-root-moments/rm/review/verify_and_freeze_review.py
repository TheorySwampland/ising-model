"""Self-authored metadata-only RM review binding. No mathematical test."""
from pathlib import Path
import hashlib
import json
import difflib
import re
from datetime import datetime, timezone

BASE = Path("/workspace/scratch/028fc82c1e64")
OUT = BASE / "proper-q-root-moment-continuation-review"
assert not (OUT / "freeze.json").exists()

def ident(data):
    return {"bytes": len(data), "LF": data.count(b"\n"), "CR": data.count(b"\r"),
            "sha256": hashlib.sha256(data).hexdigest(),
            "git_blob": hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()}

def check(path, expected):
    actual = ident(path.read_bytes())
    for k in ("bytes", "LF", "CR", "sha256", "git_blob"):
        if k in expected:
            assert actual[k] == expected[k], (str(path), k, actual[k], expected[k])
    return actual

def write_json(path, obj):
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n")

packets = [
    ("author-v1", BASE / "proper-q-root-moment-followup",
     "9e162e5f5d447217d64c3a2510dcf8d26c04a6b0f61d01f209e62ee5365e5eb7", 42),
    ("author-v2", BASE / "proper-q-root-moment-followup-v2",
     "7944036eebc1cc2e97e381ed998512f237ea2241ee5b8e20c06f7a47549fee4a", 5),
    ("source-preparation", BASE / "proper-q-root-moment-review/source-preparation",
     "064f2e32e902faed3e1d4340a1d5d67c6e4fd9732032603f48302f4a10ff60c8", 24),
]
bindings = []
for label, source, pin, count in packets:
    freeze_id = check(source / "freeze.json", {"sha256": pin})
    obj = json.loads((source / "freeze.json").read_text())
    files = obj["objects"]
    assert len(files) + 1 == count
    listed = {r["path"] for r in files} | {"freeze.json"}
    actual = {str(p.relative_to(source)) for p in source.rglob("*") if p.is_file()}
    assert listed == actual, (label, listed ^ actual)
    for row in files:
        check(source / row["path"], row)
    for rel in sorted(listed):
        dst = OUT / label / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        data = (source / rel).read_bytes()
        if dst.exists():
            assert dst.read_bytes() == data
        else:
            dst.write_bytes(data)
    bindings.append({"label": label, "original_path": str(source), "freeze": freeze_id,
                     "packet_files": count, "bound_files": count - 1, "unchanged": True})

v1 = (OUT / "author-v1/proper-q-root-mass-second-moment.md").read_text()
v2 = (OUT / "author-v2/proper-q-root-mass-second-moment.md").read_text()
lines1, lines2 = v1.splitlines(keepends=True), v2.splitlines(keepends=True)
assert len(lines1) == len(lines2) == 267
changes = [(i+1, a, b) for i, (a,b) in enumerate(zip(lines1,lines2)) if a != b]
assert len(changes) == 3
assert changes[0][0] == 3 and "RM-v1" in changes[0][1] and "RM-v2" in changes[0][2]
assert changes[1][1].startswith("After RM1–17") and changes[2][1].startswith("The constant")
assert re.findall(r"\\\[(.*?)\\\]", v1, re.S) == re.findall(r"\\\[(.*?)\\\]", v2, re.S)
actual_diff = "".join(difflib.unified_diff(lines1, lines2,
    fromfile="RM-v1/proper-q-root-mass-second-moment.md",
    tofile="RM-v2/proper-q-root-mass-second-moment.md"))
assert actual_diff == (OUT / "author-v2/v1-to-v2.diff").read_text()

author_sources = json.loads((OUT / "author-v1/source-identities-and-reading.json").read_text())["sources"]
assert len(author_sources) == 19
for row in author_sources:
    check(OUT / "author-v1" / row["path"], row)

# Independent bounded verification of the three saved immutable responses and actual tree leaves.
snapshot = json.loads((OUT / "author-v1/own110-intake/fixed-snapshot-binding.json").read_text())
assert snapshot["fixed_ref"] == "5529b376b2298f489d2c5f0fec5fdd0cb1dcb665"
assert snapshot["true_tree"] == "2c28e1be622da361be74f93caf60731efd8a400f"
assert snapshot["commit"]["tree"]["sha"] == snapshot["true_tree"]
check(Path(snapshot["snapshot_original_path"]), snapshot["snapshot_identity"])
tree_leaves = {r["path"]:r for r in snapshot["selected_leaves"]}
for label in ("PCC", "PCC-review", "PCC-report"):
    row = next(r for r in author_sources if r["label"] == label)
    saved = json.loads((OUT / "author-v1" / row["acquisition_response"]).read_text())
    assert saved["ref"] == snapshot["fixed_ref"] and saved["path"] == row["repository_path"]
    result = saved["result"]["structuredContent"]
    assert result["content"].encode() == (OUT / "author-v1" / row["path"]).read_bytes()
    leaf = tree_leaves[row["repository_path"]]
    assert result["sha"] == row["git_blob"] == leaf["sha"]
    assert row["bytes"] == leaf["size"]
maps = json.loads((OUT / "author-v1/own110-intake/canonical-raw-mapping.json").read_text())
for item in maps:
    data = (OUT / "author-v1" / item["canonical"]).read_bytes()
    raw = (OUT / "author-v1" / item["raw"]).read_bytes()
    lines = data.splitlines(keepends=True)
    assert item["removed_canonical_LF"] == [3,4]
    assert b"".join(lines[:2]+lines[4:]) == raw
    assert b"".join(raw.splitlines(keepends=True)[:2]+lines[2:4]+raw.splitlines(keepends=True)[2:]) == data
    check(OUT / "author-v1" / item["raw"], item)

prep = json.loads((OUT / "source-preparation/source-identities-and-reading.json").read_text())
prep_scope = {}
for row in prep["sources"]:
    prep_scope[row["label"]] = row["reading"]["LF_ranges"]
    check(OUT / "source-preparation" / row["local_path"], row["identity"])
    match = [r for r in author_sources if r["label"] == row["label"]]
    if match:
        assert match[0]["sha256"] == row["identity"]["sha256"]

fresh_full = {"OQ":[[1,192]],"FF":[[1,230]],"CT":[[1,243]],
              "PCC":[[1,384]],"PCC-review":[[1,137]],"PCC-report":[[1,127]]}
fresh_selected = {"CT-review":[[1,150]],"GW":[[76,205]],"GW-review":[[43,85]]}
def covered(ranges):
    return {n for a,b in ranges for n in range(a,b+1)}
union_scope = {key:covered(ranges) for key,ranges in prep_scope.items()}
for mapping in (fresh_full,fresh_selected):
    for key,ranges in mapping.items():
        union_scope.setdefault(key,set()).update(covered(ranges))
assert sum(len(covered(r)) for r in fresh_full.values()) == 1313
assert sum(len(covered(r)) for r in fresh_selected.values()) == 323
assert sum(len(v) for v in union_scope.values()) == 3371
reading = {
    "schema":"RM-independent-review-source-reading-v2",
    "prior_preparation_freeze_sha256": packets[2][2],
    "preparation_fresh_full_repo_LF":1440,"preparation_fresh_selected_repo_LF":653,
    "preparation_scope":prep_scope,
    "candidate_phase_fresh_full":fresh_full,"candidate_phase_fresh_selected":fresh_selected,
    "candidate_phase_fresh_full_LF":1313,"candidate_phase_fresh_selected_LF":323,
    "distinct_repo_LF_across_preparation_and_review":3371,
    "candidate_main_full_LF":267,
    "candidate_v2_scope":"Complete v1 body plus exact exhaustive three-line mapping; all unchanged bytes verified",
    "retained_historical_only":[{"label":"FF-review","ranges":[[1,145]],
        "note":"Reviewer's own completed prior full review; no new vote or fresh LF claim"}],
    "primary":{"source":"https://arxiv.org/html/1912.07973v4",
        "scope":"Retained independent prep Appendix A.1/A.2 parse L1404–1486",
        "parse_lines":83,"whole_paper_read":False,"new_browsing_in_review":False},
    "deeper_ancestors_not_newly_full_read":["XC","KS","P39 FW/VW","CT primary MMS/sliding proofs"],
    "author_reading_not_inherited":True,
}
write_json(OUT / "source-reading.json", reading)
evidence = {
    "schema":"RM-complete-nonauthor-review-evidence-v2",
    "reviewer":"/root/foundation_audit","author":"/root/new_unit_intake",
    "verdict":"PASS","outstanding_mandatory_revisions":0,
    "resolved_revision":{
        "type":"PCC deficit normalization attribution",
        "raised_by":"/root/foundation_audit",
        "formula_changes":False,"changed_lines":[r[0] for r in changes],
        "exhaustive_diff_verified":True,"PCC_delta":"(3-c)/2","RM_delta":"3-c"},
    "packets":bindings,"all_author_v1_v2_and_old_prep_unchanged":True,
    "source_objects_verified":19,"PCC_saved_immutable_GETs_verified":3,
    "PCC_canonical_raw_maps_verified":2,"new_remote_GETs":0,
    "bounded_tree_binding":snapshot["true_tree"],
    "mathematical_programs":0,"received_helpers_executed":0,
    "metadata_successful_invocations":1,"metadata_failed_invocations":0,
    "command":"uv run --no-project python proper-q-root-moment-continuation-review/verify_and_freeze_review.py",
    "read_only_navigation_events":[
        "Nonexistent source-ledger.json requested once; actual source-identities-and-reading.json located.",
        "Aggregate ledger+PCC output truncated; complete PCC then read in bounded 1–200 and 201–384 ranges.",
        "Saved-response preview truncated due to embedded body; complete semantic source separately already read."],
    "analytical_check_groups":["RM1–3 law/roots","RM4–6 component factorization","RM7–10 source switching/contraction",
        "RM11–13 second moments","RM14–17 actual target and history transfer",
        "RM18 PCC convention/escape","RM19–21 potential/Schur/local count",
        "RM22–24 high-core tail","finite/free/source/observer/prefix limits"],
    "independence":"Old source preparation frozen before candidate access. No prefreeze RM proof contribution. One postfreeze attribution correction identified and resolved.",
    "upstream_roles":["DH/CO/CK/DG author","UG coauthor","CP/FF nonauthor reviewer","posterior-source author/reviewer"],
    "new_RM_review_votes":1,"new_ancestor_review_votes":0,
    "repo_or_remote_writes":False,
}
write_json(OUT / "verification-evidence.json", evidence)
# Recheck originals after every copy and metadata operation.
for _,source,pin,_ in packets:
    check(source/"freeze.json",{"sha256":pin})
    for row in json.loads((source/"freeze.json").read_text())["objects"]:
        check(source/row["path"],row)
objects=[]
for p in sorted(OUT.rglob("*")):
    if p.is_file():
        objects.append({"path":str(p.relative_to(OUT)),**ident(p.read_bytes())})
main = OUT / "review-proper-q-root-mass-second-moment.md"
freeze = {"schema":"RM-complete-independent-review-freeze-v2",
          "created_utc":datetime.now(timezone.utc).isoformat(),
          "unit":"Ising 3.3.3","reviewer":"/root/foundation_audit","status":"PASS",
          "accepted_author_main":ident((OUT/"author-v2/proper-q-root-mass-second-moment.md").read_bytes()),
          "main":{"path":main.name,**ident(main.read_bytes())},
          "resolved_attribution_revisions":1,"outstanding_mandatory_revisions":0,
          "new_RM_review_votes":1,"new_ancestor_review_votes":0,
          "mathematical_programs":0,"received_helpers_executed":0,
          "bound_count":len(objects),"packet_count":len(objects)+1,"objects":objects}
write_json(OUT/"freeze.json",freeze)
print(json.dumps({"main":freeze["main"],"freeze":ident((OUT/"freeze.json").read_bytes()),
                  "bound_count":len(objects),"packet_count":len(objects)+1},indent=2))
