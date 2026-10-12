from pathlib import Path
import hashlib
import json
from datetime import datetime, timezone

BASE = Path("/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit")
OUT = BASE / "post-bpt-branching-response-route"
CTX = OUT / "peer338-context"
CHECK = OUT / "additional-source-verification.json"
ADDENDUM = OUT / "old-source-locator-addendum.json"
if CHECK.exists() or ADDENDUM.exists():
    raise SystemExit("Refusing overwrite of source verification or locator addendum.")

def identity(path):
    body = Path(path).read_bytes()
    body.decode("utf-8")
    return {
        "absolute_path": str(path), "bytes": len(body),
        "LF": body.count(b"\n"), "CR": body.count(b"\r"),
        "final_LF": body.endswith(b"\n"),
        "sha256": hashlib.sha256(body).hexdigest(),
        "git_blob": hashlib.sha1(b"blob " + str(len(body)).encode() + b"\0" + body).hexdigest(),
    }

def api_body(name):
    return json.loads((CTX / (name + ".json")).read_text())

ref = "a55f101d6bedfb2343391a50de0b8e6659af19f8"
commit = api_body("peer338-fixed-commit")
root_tree = api_body("peer338-root-tree")
research_tree = api_body("peer338-research-tree")
unit_tree = api_body("peer338-unit-tree")
work_tree = api_body("peer338-work-tree")
msg_tree = api_body("peer338-msg-tree")
unit = "critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8"
def entry(tree, name):
    return next(row for row in tree["tree"] if row["path"] == name)

relations = [
    ("commit", commit["sha"], ref),
    ("commit/root", commit["tree"]["sha"], root_tree["sha"]),
    ("root/research", entry(root_tree, "research")["sha"], research_tree["sha"]),
    ("research/unit", entry(research_tree, unit)["sha"], unit_tree["sha"]),
    ("unit/work", entry(unit_tree, "work")["sha"], work_tree["sha"]),
    ("unit/msg", entry(unit_tree, "msg")["sha"], msg_tree["sha"]),
]
checks = []
for name, got, expected in relations:
    if got != expected:
        raise SystemExit("Tree-chain mismatch: " + name)
    checks.append({"check": name, "actual": got, "expected": expected, "result": "match"})
for tree in (root_tree, research_tree, unit_tree, work_tree, msg_tree):
    if tree["truncated"]:
        raise SystemExit("Unexpected truncated tree")

leaf_specs = [
    ("peer338-agents.md", root_tree, "AGENTS.md", "AGENTS.md"),
    ("peer338-entry.md", unit_tree, "ENTRY.md", "research/" + unit + "/ENTRY.md"),
    ("peer338-b36-main.md", work_tree, "parity-cluster-matching-response-batch-36.md", "research/" + unit + "/work/parity-cluster-matching-response-batch-36.md"),
    ("peer338-b36-review.md", msg_tree, "review-parity-cluster-matching-batch-36.md", "research/" + unit + "/msg/review-parity-cluster-matching-batch-36.md"),
    ("peer338-b36-formation.md", msg_tree, "formation-parity-cluster-matching-batch-36.md", "research/" + unit + "/msg/formation-parity-cluster-matching-batch-36.md"),
]
leaves = []
for filename, tree, name, repo_path in leaf_specs:
    record = identity(CTX / filename)
    expected = entry(tree, name)
    if record["git_blob"] != expected["sha"] or record["bytes"] != expected["size"]:
        raise SystemExit("Captured Markdown leaf differs from fixed tree: " + filename)
    record["fixed_ref"] = ref
    record["repository_path"] = repo_path
    record["actual_reading"] = "Complete returned body read this phase; matching fixed-tree byte identity independently verified."
    record["role"] = "Published comparison context or governance. No mathematical premise of this phase is imported from peer338 B36; no new peer review vote or inherited ancestry."
    leaves.append(record)
    checks.append({"check": filename, "actual_blob": record["git_blob"], "expected_blob": expected["sha"], "result": "match"})

source_pairs = [
    ("PPD-main", BASE / "rpf-review-preparation/sources/PPD-main.md",
     "eb13635412e7194c5d1d54364a6fbca56bdd77b300900bb41cc97b85dc6626d1",
     "Entire existing PPD main, particularly its original nominal pool, genuine queried parity padding, original Gaussian source/root moment and unit-noise coefficient contracts. This actor's exact earlier full reading is reused; current LF 130–245 has also been reread."),
    ("PPD-review", BASE / "rpf-review-preparation/received-PPD-review/complete-independent-review.md",
     "5c52c1cca49f39895d3eb5f5d04ea7d9e24fc878ceda582d95b816cdb4a607ad",
     "Entire exact complete PPD review and its finite-record/infinite-space and conditional-kernel boundaries. Reuse only the recipient's own exact full reading; otherwise read it fully."),
]
additional = []
for source_id, path, expected_sha, requirement in source_pairs:
    record = identity(path)
    if record["sha256"] != expected_sha:
        raise SystemExit("PPD source mismatch: " + source_id)
    record["id"] = source_id
    record["fixed_ref"] = None
    record["old_identity_authority"] = str(BASE / "rpf-review-preparation/freeze.json")
    record["reading_requirement"] = requirement
    record["role"] = "Old operative source or its full existing review. No later candidate or additional vote."
    additional.append(record)
    checks.append({"check": source_id, "result": "exact supplied old SHA matched"})

authority = identity(BASE / "rpf-review-preparation/freeze.json")
authority_data = json.loads(Path(authority["absolute_path"]).read_text())
def dictionaries(value):
    if isinstance(value, dict):
        yield value
        for child in value.values():
            yield from dictionaries(child)
    elif isinstance(value, list):
        for child in value:
            yield from dictionaries(child)
for record in additional:
    matches = [row for row in dictionaries(authority_data) if row.get("sha256") == record["sha256"]]
    if not matches:
        raise SystemExit("No direct old member for " + record["id"])
    checks.append({"check": "old direct member " + record["id"], "matching_rows": len(matches), "result": "match; no nested paths opened"})

for record in leaves[2:]:
    record = dict(record)
    record["reading_requirement"] = "Full exact old published body if adopting the stated comparison. This is limited overlap/formation context, not an operative theorem of this phase or a new review vote."
    additional.append(record)

addendum = {
    "kind": "Pure old-source locator addendum. No new manuscript formula, proof, result, request or proposed verdict.",
    "created_utc": datetime.now(timezone.utc).isoformat(),
    "actor": "/root/main_frontier_audit",
    "earlier_locator_immutable": identity(OUT / "old-source-locators.json"),
    "additional_old_objects": additional,
    "old_identity_authority": authority,
    "peer338_fixed_tree_authority": {"commit": ref, "commit_tree": root_tree["sha"], "unit_tree": unit_tree["sha"], "work_tree": work_tree["sha"], "msg_tree": msg_tree["sha"]},
    "limits": "The two PPD bodies are existing own-read contracts. Three peer338 bodies are newly read published comparison context, with no deep ancestor adoption. The earlier locator is unchanged.",
}
ADDENDUM.write_text(json.dumps(addendum, ensure_ascii=False, indent=2) + "\n")
verification = {
    "checked_utc": datetime.now(timezone.utc).isoformat(),
    "actor": "/root/main_frontier_audit",
    "checks": checks,
    "fixed_remote_GETs": 11,
    "remote_failures": 0, "remote_retries": 0,
    "all_captured_markdown_leaves": leaves,
    "source_addendum_identity": identity(ADDENDUM),
    "differences": [],
    "limits": "Metadata-only checks. No mathematical or received-helper execution; no transitive peer-source verification; the API JSON captures merely have a local final LF."
}
CHECK.write_text(json.dumps(verification, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({"addendum": identity(ADDENDUM), "verification": identity(CHECK), "checks": len(checks), "differences": []}, indent=2))
