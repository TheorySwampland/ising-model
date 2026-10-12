from pathlib import Path
import hashlib
import json
import re
import sys
from datetime import datetime, timezone

ROOT = Path("/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit")
OUT = ROOT / "post-cmu-positive-pool-response-route"
MAIN = OUT / "root-cardinality-and-exponential-fee-response-obstructions.md"
FREEZE = OUT / "candidate-freeze.json"
MODE = sys.argv[1]
assert MODE in ("verify", "freeze", "readback")

def identity(path):
    body = path.read_bytes()
    body.decode("utf-8")
    return {"bytes": len(body), "LF": body.count(b"\n"), "CR": body.count(b"\r"),
            "final_LF": body.endswith(b"\n"), "sha256": hashlib.sha256(body).hexdigest(),
            "git_blob": hashlib.sha1(b"blob " + str(len(body)).encode() + b"\0" + body).hexdigest()}

def check(path, expected):
    got = identity(path)
    differences = {key: [expected[key], got[key]] for key in got if key in expected and expected[key] != got[key]}
    assert not differences, (str(path), differences)
    return got

if MODE == "readback":
    frozen = json.loads(FREEZE.read_text())
    for record in frozen["bound_objects"]:
        check(Path(record["path"]), record["identity"])
    files = sorted(path.name for path in OUT.iterdir() if path.is_file())
    assert files == frozen["resident_files_including_freeze"]
    print(json.dumps({"readback_utc": datetime.now(timezone.utc).isoformat(),
                      "bindings": len(frozen["bound_objects"]), "resident_files": len(files),
                      "differences": 0, "freeze": identity(FREEZE), "main": identity(MAIN)}, indent=2))
    raise SystemExit(0)

assert not FREEZE.exists()
locator_path = OUT / "old-source-locators.json"
check(locator_path, {"sha256": "c756f5812baf6ef7e7778a6ac7cab92932f33ebf3be34df76c97b5a086b26920"})
locator = json.loads(locator_path.read_text())
register = json.loads((OUT / "source-reading-register.json").read_text())
verification = json.loads((OUT / "source-identity-verification.json").read_text())
context = json.loads((OUT / "additional-context.json").read_text())
external = {}

def add(path, expected):
    got = check(path, expected)
    external[str(path)] = got
    return got

for source, scope in zip(locator["source_objects"], register["source_records"], strict=True):
    assert source["id"] == scope["id"]
    assert source["absolute_path"] == scope["absolute_path"]
    got = add(Path(source["absolute_path"]), source)
    assert got == scope["identity"]
for anchor in locator["old_identity_anchors"]:
    add(Path(anchor["absolute_path"]), anchor)
for evidence in register["own_prior_evidence"]:
    add(Path(evidence["path"]), evidence["identity"])
for item in context["objects"]:
    add(Path(item["path"]), item["identity"])
add(Path(verification["input_locator"]["path"]), verification["input_locator"]["identity"])
prior = json.loads((OUT / "opening-contact.json").read_text())["prior_candidate"]
add(Path(prior["path"]), prior)

def at_json_path(value, location):
    for key, index in re.findall(r"\.([A-Za-z_]\w*)|\[(\d+)\]", location):
        value = value[key] if key else value[int(index)]
    return value

joins = verification["source_joins"] + [
    {"path": item["path"], "authority": item["authority"], "explicit_member_locations": item["selected_member_locations"]}
    for item in register["own_prior_evidence"]
]
for join in joins:
    authority = Path(join["authority"])
    frozen = json.loads(authority.read_text())
    for location in join["explicit_member_locations"]:
        member = at_json_path(frozen, location)
        expected = member.get("identity", member)
        assert external[join["path"]]["sha256"] == expected["sha256"]
        paths = []
        for key in ("path", "absolute_path", "relative_path", "file"):
            value = member.get(key)
            if isinstance(value, str):
                path = Path(value)
                paths.append((path if path.is_absolute() else authority.parent / path).resolve())
        assert Path(join["path"]).resolve() in paths

body = MAIN.read_text()
tags = re.findall(r"\\tag\{(RCE\d+)(?:,|\})", body)
assert tags == ["RCE" + str(number) for number in range(1, 24)]
for target in re.findall(r"\]\(([^)]+)\)", body):
    assert (OUT / target).resolve().is_file(), target
request = (OUT / "complete-independent-review-request.md").read_text()
assert re.findall(r"^(\d+)\. ", request, flags=re.M) == [str(number) for number in range(1, 11)]
for path in OUT.iterdir():
    assert path.is_file(), str(path)
    if path.suffix == ".json":
        json.loads(path.read_text())
main_id = identity(MAIN)
assert main_id["CR"] == 0 and main_id["final_LF"]
assert body.count(r"\[") == body.count(r"\]") == 23
assert body.count(r"\(") == body.count(r"\)")
current = [record for record in register["source_records"] if record["actual_reading_mode"].startswith("full current")]
reused = [record for record in register["source_records"] if record["actual_reading_mode"].startswith("same-actor")]
facts = {"verified_utc": datetime.now(timezone.utc).isoformat(), "main": main_id,
         "literal_display_tags": tags, "complete_request_groups": 10, "source_objects": len(locator["source_objects"]),
         "current_full_reread_objects": len(current), "current_full_reread_LF": sum(record["identity"]["LF"] for record in current),
         "same_actor_full_reuse_objects": len(reused), "same_actor_full_reuse_LF": sum(record["identity"]["LF"] for record in reused),
         "selected_source_and_evidence_member_joins": len(joins), "old_anchor_identities": len(locator["old_identity_anchors"]),
         "external_bound_objects": len(external), "differences": 0,
         "verification_kind": "UTF-8, JSON, bytes, hashes, exact old members, links, display/request labels and file metadata only; not a mathematical program.",
         "deep_ancestor_sets_replayed": False}
if MODE == "verify":
    path = OUT / "prefreeze-verification.json"
    assert not path.exists()
    path.write_text(json.dumps(facts, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps(facts, ensure_ascii=False, indent=2))
    raise SystemExit(0)

assert (OUT / "final-author-readback.md").is_file()
prefreeze = json.loads((OUT / "prefreeze-verification.json").read_text())
assert prefreeze["main"] == main_id
residents = sorted(path for path in OUT.iterdir() if path.is_file())
bound = [{"path": str(path), "identity": identity(path), "residency": "resident"} for path in residents]
bound += [{"path": path, "identity": expected, "residency": "external"} for path, expected in sorted(external.items())]
freeze = {"title": "RCE-v1 immutable complete author candidate", "frozen_utc": datetime.now(timezone.utc).isoformat(),
          "author": "/root/main_frontier_audit", "root_role": "Question, scope and coordination; no new proof or repair",
          "complete_independent_RCE_reviews": 0, "original_problem": "OPEN",
          "main_path": str(MAIN), "main_identity": main_id,
          "review_scope_requested": "Entire main, all RCE1-23 and every unnumbered proof, ten groups, source/role/execution/limit boundaries.",
          "source_status": "Exact old sources; no CMU/LTS mathematical premise or unhanded candidate adopted.",
          "source_summary": facts,
          "bound_objects": bound,
          "resident_files_including_freeze": sorted([path.name for path in residents] + [FREEZE.name]),
          "resident_bound_count": len(residents), "external_bound_count": len(external),
          "display_incidents_recovered": 2, "failed_metadata_patch_attempts_recovered": 1,
          "failed_UV_invocations": 0, "mathematical_programs": 0, "received_helper_executions": 0,
          "remote_GET": 0, "remote_writes": 0, "old_frozen_mutations": 0}
FREEZE.write_text(json.dumps(freeze, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({"freeze": identity(FREEZE), "main": main_id, "bindings": len(bound),
                  "resident_bound": len(residents), "external_bound": len(external),
                  "files_including_freeze": len(residents) + 1, "frozen_utc": freeze["frozen_utc"]}, indent=2))
