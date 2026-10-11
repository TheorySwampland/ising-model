"""Self-written byte/provenance seal; no mathematical computation."""
from pathlib import Path
import hashlib
import json
from datetime import datetime, timezone

prep_dir = Path(__file__).resolve().parent
agent_dir = prep_dir.parent
seal_path = prep_dir / "preparation-freeze.json"
if seal_path.exists():
    raise RuntimeError("Preparation already frozen; do not overwrite.")

def measures(path):
    raw = path.read_bytes()
    blob = hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()
    return {
        "bytes": len(raw), "LF": raw.count(b"\n"), "CR": raw.count(b"\r"),
        "sha256": hashlib.sha256(raw).hexdigest(), "git_blob": blob,
    }

def verify_previous(relative, expected_sha, expected_count):
    path = agent_dir / relative
    ident = measures(path)
    assert ident["sha256"] == expected_sha, relative
    obj = json.loads(path.read_text())
    assert len(obj["files"]) == expected_count, relative
    for record in obj["files"]:
        actual = measures(agent_dir / record["path"])
        for key, value in actual.items():
            assert record[key] == value, (relative, record["path"], key)
    return {"path": relative, **ident, "all_bound_files_unchanged": expected_count}

old_prep = verify_previous(
    "preparation-freeze.json",
    "9a500ec0c3605f82747002ab804fbe3b9da241c80d605922bfed131dd14412fc", 32)
msb = verify_previous(
    "candidate/candidate-freeze.json",
    "ba0d522c7389bee910c657de8f697c1a00e92eb82f25f4cf03bf91f620858238", 8)
checkpoint_rel = "after-msb-weak-source/finite-cycle-terminal-source-checkpoint.md"
checkpoint = measures(agent_dir / checkpoint_rel)
assert checkpoint["sha256"] == "9e9fa274988fadb9ed22f47317b5b33bbc9489d21b77937e26a1ab8c58bb49e0"
assert checkpoint["git_blob"] == "8e6e86f9242d60a4ad4f0f90c0b316b81165df85"

expected = json.loads((prep_dir / "source-expected.json").read_text())
assert expected["commit"] == "10ca00b79a25321da9d5e850f9a72963e11e7dde"
assert len(expected["source_objects"]) == 20
identities = []
for entry in expected["source_objects"]:
    actual = measures(prep_dir / entry["local_path"])
    assert actual["git_blob"] == entry["sha"], entry["local_path"]
    assert actual["bytes"] == entry["tree_size"], entry["local_path"]
    assert actual["CR"] == 0, entry["local_path"]
    identities.append({**entry, **actual, "git_and_tree_bytes_match": True})

for name in ("source-identities.json", "prior-frozen-verification.json"):
    assert not (prep_dir / name).exists(), name
(prep_dir / "source-identities.json").write_text(json.dumps({
    "kind": "exact fixed-commit source identities; not a mathematical verdict",
    "repository": expected["repository"], "commit": expected["commit"],
    "source_objects": identities,
}, ensure_ascii=False, indent=2) + "\n")
(prior_path := prep_dir / "prior-frozen-verification.json").write_text(json.dumps({
    "old_preparation": old_prep,
    "MSB_author_package": msb,
    "separate_weak_source_checkpoint": {"path": checkpoint_rel, **checkpoint},
}, ensure_ascii=False, indent=2) + "\n")

frozen_files = []
for path in sorted(prep_dir.rglob("*")):
    if path.is_file() and path != seal_path:
        actual = measures(path)
        assert actual["CR"] == 0, str(path)
        frozen_files.append({"path": str(path.relative_to(prep_dir)), **actual})
seal = {
    "kind": "SSG independent nonauthor old-source preparation before candidate receipt",
    "agent": "/root/source_response_route",
    "frozen_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC"),
    "repository": expected["repository"], "commit": expected["commit"],
    "source_objects_fully_read": 20,
    "SSG_candidate_body_or_formula_contact": False,
    "SSG_candidate_verdict": "NOT YET REVIEWED; NONE RECORDED",
    "original_problem_status": "OPEN",
    "old_preparation_bound_files_unchanged": 32,
    "MSB_bound_files_unchanged": 8,
    "execution": {
        "self_written_identity_code_only": True,
        "python_invocation": "uv run --no-project freeze_preparation.py",
        "mathematical_programs": 0, "received_helpers_executed": 0,
        "remote_mutations": 0, "external_messages": 0,
    },
    "files": frozen_files,
}
seal_path.write_text(json.dumps(seal, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({
    "freeze": {"path": str(seal_path), **measures(seal_path)},
    "frozen_files": len(frozen_files), "source_objects": len(identities),
    "source_LF_total": sum(x["LF"] for x in identities),
    "old_preparation_unchanged": 32, "MSB_unchanged": 8,
    "preparation_body": measures(prep_dir / "preparation.md"),
}, ensure_ascii=False, indent=2))
