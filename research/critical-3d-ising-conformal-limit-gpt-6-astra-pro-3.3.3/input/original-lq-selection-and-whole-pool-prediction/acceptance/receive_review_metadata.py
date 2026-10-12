from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import re

BASE = Path(__file__).resolve().parent
ROOT = BASE.parent.parent
REVIEW = ROOT / "oct11-selected-spin-route/lqp-review"
CANDIDATE = BASE.parent / "lq-original-pool-prediction-route"
PREP = ROOT / "oct11-selected-spin-route/lq-pool-review-preparation"
OUT = BASE / "intake-verification.json"
if OUT.exists():
    raise RuntimeError("do not overwrite completed intake")
KEYS = ("bytes", "LF", "CR", "final_LF", "sha256", "git_blob")
checks = []
guards = {}

def read_json(path):
    return json.loads(path.read_text())

def ident(path):
    data = path.read_bytes()
    data.decode("utf-8")
    return {"bytes": len(data), "LF": data.count(b"\n"), "CR": data.count(b"\r"),
            "final_LF": data.endswith(b"\n"), "sha256": hashlib.sha256(data).hexdigest(),
            "git_blob": hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()}

def check(group, label, condition, detail=None):
    row = {"group": group, "label": str(label), "equal": bool(condition)}
    if detail is not None:
        row["detail"] = detail
    checks.append(row)
    if not condition:
        raise AssertionError(row)

def canonical(value):
    return hashlib.sha256(json.dumps(value, ensure_ascii=False, sort_keys=True,
                                    separators=(",", ":")).encode()).hexdigest()

def pointer(obj, ptr):
    for key in ptr.strip("/").split("/"):
        obj = obj[int(key)] if isinstance(obj, list) else obj[key]
    return obj

def expect(path, expected, group):
    got = ident(path)
    check(group, path, all(got[k] == expected[k] for k in KEYS if k in expected))
    guards[str(path)] = got
    return got

packages = [
    (REVIEW / "review-freeze.json", "bound_objects", "45b591c137c41b1bf4851088b543742fd62b2fe0d79be306dfe09ce3c005f2cc", 89),
    (CANDIDATE / "candidate-freeze.json", "bound_files", "3984837b559599836ad6e3d0f7c974eb850507979ac9f1769411be5e1dc05eda", 38),
    (PREP / "preparation-freeze.json", "bound_objects", "70af141a51bea6059b2888ff3d6bc82f9c8385a3534b26b94e8116b1ef49a6ae", 60)
]
package_results = []
package_data = {}
for manifest, key, sha, count in packages:
    x = read_json(manifest)
    expect(manifest, {"sha256": sha}, "manifest_identity")
    check("binding_count", manifest, len(x[key]) == count)
    resident = {manifest.name}
    resolved = []
    for row in x[key]:
        p = Path(row["path"])
        if not p.is_absolute():
            p = manifest.parent / p
        expect(p, row, "direct_binding")
        resolved.append(str(p))
        if p.parent == manifest.parent:
            resident.add(p.name)
    actual = {p.name for p in manifest.parent.iterdir() if p.is_file()}
    check("resident_file_set", manifest.parent, actual == resident, {"count": len(actual)})
    package_results.append({"manifest": str(manifest), "identity": ident(manifest),
                            "bindings": count, "resident_files": sorted(resident),
                            "resolved_members": resolved})
    package_data[str(manifest)] = x

review_scope = read_json(REVIEW / "source-object-reading.json")
author_scope = read_json(CANDIDATE / "source-scope.json")
prepared_scope = read_json(PREP / "source-reading-records.json")
old_manifest_path = Path(author_scope["old_source_anchors"][1]["path"])
old_manifest = read_json(old_manifest_path)
check("current_object_count", "review39", len(review_scope["records"]) == 39)
for row in review_scope["records"]:
    expect(Path(row["path"]), row["identity"], "review_declared_object_identity")
expected_author_paths = set(package_results[1]["resolved_members"]) | {str(CANDIDATE / "candidate-freeze.json")}
check("review_candidate_object_set", "all39", {r["path"] for r in review_scope["records"]} == expected_author_paths)
inline_relations = [r["source_relation"] for r in review_scope["records"] if "source_relation" in r]
check("relation_duplicate_exactness", "19inline_vs_final", inline_relations == review_scope["direct_source_relations"])
check("source_counts", "author19_review19", len(author_scope["source_records"]) == len(inline_relations) == 19)
source_results = []
for i, (a, r) in enumerate(zip(author_scope["source_records"], inline_relations)):
    p = Path(a["identity"]["path"])
    got = expect(p, a["identity"], "own_source_actual_identity")
    check("source_order", i, a["label"] == r["label"] and str(p) == r["path"])
    check("source_review_identity", i, all(got[k] == r["identity"][k] for k in KEYS))
    prior = pointer(read_json(Path(a["personal_anchor_path"])), a["personal_anchor_pointer"])
    check("own_prior_digest", i, canonical(prior) == a["personal_anchor_record_sha256"] == r["author_prior_record_sha256"])
    check("own_prior_projection", i, {k: v for k, v in prior.items() if k != "identity"} == a["prior_record_projection_without_identity"])
    check("own_prior_complete_flag", i, a["own_prior_complete_reading"] is True)
    check("own_prior_identity", i, all(got[k] == prior["identity"][k] for k in KEYS))
    member_index = a["direct_identity_check"]["old_freeze_member_index"]
    member = old_manifest["bound_files"][member_index]
    check("old_direct_member", i, member["path"] == str(p) and all(got[k] == member[k] for k in KEYS))
    prepared = pointer(prepared_scope, r["own_preparation_pointer"])
    check("reviewer_prepared_digest", i, canonical(prepared) == r["own_preparation_record_sha256"])
    check("reviewer_prepared_identity", i, all(got[k] == prepared["identity"][k] for k in KEYS))
    check("reviewer_prepared_scope", i,
          prepared["reading_category"] == r["own_preparation_reading_category"] and
          prepared["actual_reading"] == r["own_preparation_actual_reading"] and
          prepared["semantic_scope"] == r["own_preparation_semantic_scope"])
    source_results.append({"index": i, "label": a["label"], "path": str(p), "identity": got,
                           "own_full_old_record": a, "reviewer_relation": r,
                           "own_prior_record_digest": canonical(prior),
                           "reviewer_prepared_record_digest": canonical(prepared),
                           "old_member_index": member_index, "all_direct_relations_match": True})

for a in author_scope["old_source_anchors"]:
    expect(Path(a["path"]), a, "own_old_anchor_identity")
for i, a in enumerate(author_scope["old_provenance_records"]):
    p = Path(a["identity"]["path"])
    got = expect(p, a["identity"], "own_provenance_identity")
    member = old_manifest["bound_files"][a["old_direct_member_index"]]
    check("own_provenance_member", i, member["path"] == str(p) and all(got[k] == member[k] for k in KEYS))

initial = read_json(REVIEW / "initial-identity-verification.json")
later = read_json(REVIEW / "metadata-verification.json")
check("reviewer_guard_duplicate_exactness", "78guards", initial["guarded_objects"] == later["guarded_objects"])
for row in later["guarded_objects"]:
    expect(Path(row["path"]), row["identity"], "reviewer_guard_actual_identity")
for name, x in [("initial102", initial), ("later420", later)]:
    check("received_check_status_readonly", name, all(r["equal"] is True for r in x["checks"]),
          {"record_count": len(x["checks"]), "not_reexecution_or_inherited_count": True})

main = (CANDIDATE / "original-lq-selection-and-whole-pool-prediction.md").read_text()
coverage = (REVIEW / "formula-and-request-coverage.md").read_text()
request = (CANDIDATE / "complete-independent-review-request.md").read_text()
tags = re.findall(r"\\tag\{(LQP\d+)\}", main)
check("formula_tags", "LQP1-34", tags == ["LQP" + str(i) for i in range(1, 35)])
coverage_tags = re.findall(r"^### (LQP\d+) — LF(\d+)$", coverage, flags=re.M)
check("review_formula_coverage", "all34", [r[0] for r in coverage_tags] == tags)
blocks = re.findall(r"^\| (B\d+) \| (\d+)–(\d+) \| (.+) \|$", coverage, flags=re.M)
covered = [j for _, lo, hi, _ in blocks for j in range(int(lo), int(hi) + 1)]
check("review_continuous_coverage", "22blocks", len(blocks) == 22 and covered == list(range(1, main.count("\n") + 1)))
request_lines = re.findall(r"^(\d+)\. \*\*(.+)$", request, flags=re.M)
review_answers = re.findall(r"^(\d+)\. \*\*(.+)$", coverage, flags=re.M)
check("complete_request_groups", "all10", [r[0] for r in request_lines] == [str(i) for i in range(1, 11)] == [r[0] for r in review_answers])
for tag, line in coverage_tags:
    check("literal_tag_line", tag, "\\tag{" + tag + "}" in main.splitlines()[int(line)-1])

review_manifest = package_data[str(REVIEW / "review-freeze.json")]
prep_manifest = package_data[str(PREP / "preparation-freeze.json")]
check("source_before_candidate_contact", "reviewer's_recorded_times",
      prep_manifest["frozen_utc"] < read_json(REVIEW / "opening-contact.json")["directory_created_utc"] < review_manifest["frozen_utc"])
result = {"actor": "/root/source_response_route", "checked_utc": datetime.now(timezone.utc).isoformat(),
          "kind": "author's independently written direct identity and relationship checks, not an independent vote or mathematical program",
          "packages": package_results, "checks": checks, "check_count": len(checks), "differences": [],
          "source_relations": source_results,
          "formula_metadata": {"tags": tags, "review_tag_lines": coverage_tags, "continuous_blocks": blocks,
                               "request_groups": request_lines, "review_answers": review_answers},
          "guarded_objects": [{"path": p, "identity": v} for p, v in sorted(guards.items())],
          "unique_guarded_count": len(guards),
          "source_reading_limit": "Exact own19 complete prior readings and current review scope are retained; byte access is not a new reading of all ancestor bodies.",
          "received_helpers_executed_imported_sourced": 0, "mathematical_programs": 0, "remote_writes": 0}
OUT.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({"file": str(OUT), "identity": ident(OUT), "checks": len(checks),
                  "package_bindings": [r["bindings"] for r in package_results],
                  "resident_sets": [len(r["resident_files"]) for r in package_results],
                  "source_relations": len(source_results), "guards": len(guards), "differences": []}, indent=2))
