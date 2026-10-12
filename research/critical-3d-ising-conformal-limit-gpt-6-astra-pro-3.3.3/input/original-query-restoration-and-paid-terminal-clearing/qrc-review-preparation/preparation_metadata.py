"""Own metadata only: exact identities, source reception and preparation seal."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import sys

BASE = Path("/workspace/scratch/028fc82c1e64/oct12-response-restoration-review-preparation")
SPEC = BASE / "source-reading-scope.json"
FREEZE = BASE / "preparation-freeze.json"

def stamp():
    return datetime.now(timezone.utc).isoformat()

def identity(path):
    data = Path(path).read_bytes()
    data.decode("utf-8")
    return {
        "bytes": len(data), "LF": data.count(b"\n"), "CR": data.count(b"\r"),
        "final_LF": data.endswith(b"\n"),
        "sha256": hashlib.sha256(data).hexdigest(),
        "git_blob": hashlib.sha1(b"blob " + str(len(data)).encode("ascii") + b"\0" + data).hexdigest(),
    }

def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))

def emit_file(path, value):
    with Path(path).open("x", encoding="utf-8", newline="\n") as stream:
        stream.write(json.dumps(value, ensure_ascii=False, indent=2) + "\n")

def receive():
    spec = read_json(SPEC)
    rows = []
    differences = []
    for item in spec["old_sources"] + spec["own_prior_evidence"]:
        actual = identity(item["path"])
        ok = actual == item["identity"]
        rows.append({"label": item["label"], "path": item["path"], "identity": actual, "matches_expected": ok})
        if not ok:
            differences.append({"path": item["path"], "expected": item["identity"], "actual": actual})
    live_locator = Path(spec["original_locator_path"])
    snapshot = BASE / spec["locator_snapshot"]
    locator_equal = live_locator.read_bytes() == snapshot.read_bytes()
    if not locator_equal:
        differences.append({"kind": "locator snapshot differs from the exact delivered locator"})
    return {
        "actor": spec["actor"], "checked_at_utc": stamp(),
        "scope": "Whole-byte metadata only; no mathematical check or received-code execution",
        "objects": rows,
        "locator_reception": {
            "original_path": str(live_locator), "snapshot_path": str(snapshot),
            "snapshot_identity": identity(snapshot), "exact_byte_match": locator_equal,
            "binding_policy": "Only snapshot is frozen; active author's locator remains external unfrozen reception origin",
        },
        "whole_object_checks": len(rows), "locator_snapshot_checks": 1,
        "differences": differences,
    }

def seal():
    if FREEZE.exists():
        raise RuntimeError("Refusing to rewrite an existing freeze")
    check = receive()
    if check["differences"]:
        raise RuntimeError("Source changed before seal")
    spec = read_json(SPEC)
    required = {
        "opening-and-role.md", "received-old-source-locators.json",
        "source-reading-scope.json", "preparation_metadata.py",
        "direct-source-verification.json", "old-mathematical-contracts.md",
        "execution-and-readback.md",
    }
    residents = {str(p.relative_to(BASE)) for p in BASE.rglob("*") if p.is_file()}
    if residents != required:
        raise RuntimeError("Unexpected preparation resident files")
    bound = [
        {"path": str(BASE / name), "identity": identity(BASE / name), "residency": "resident"}
        for name in sorted(required)
    ]
    bound += [
        {"path": row["path"], "identity": row["identity"], "residency": "external"}
        for row in check["objects"]
    ]
    packet = {
        "actor": spec["actor"], "unit": spec["unit"], "frozen_at_utc": stamp(),
        "role": spec["role"], "candidate_contact": "NONE before this freeze",
        "review_votes_added": 0, "original_goal": "OPEN",
        "fresh_whole_read_objects": 8, "fresh_whole_read_LF": 1732,
        "reused_same_actor_main_LF": 1036, "reused_same_actor_AGENTS_LF": 30,
        "resident_files_including_freeze": len(required) + 1,
        "resident_files": sorted(required | {"preparation-freeze.json"}),
        "bound_object_count": len(bound), "bound_objects": bound,
        "seal_reverification": {
            "checked_at_utc": check["checked_at_utc"],
            "whole_object_checks": check["whole_object_checks"],
            "locator_snapshot_checks": check["locator_snapshot_checks"],
            "differences": check["differences"],
        },
        "limits": spec["limits"],
        "reading_boundary": "Exact scopes in source-reading-scope.json and execution-and-readback.md; hashes do not constitute semantic reading",
    }
    emit_file(FREEZE, packet)
    return {"freeze_path": str(FREEZE), "identity": identity(FREEZE),
            "frozen_at_utc": packet["frozen_at_utc"],
            "bound_object_count": len(bound), "resident_files_including_freeze": len(required) + 1}

def check_seal():
    packet = read_json(FREEZE)
    differences = []
    for row in packet["bound_objects"]:
        actual = identity(row["path"])
        if actual != row["identity"]:
            differences.append({"path": row["path"], "expected": row["identity"], "actual": actual})
    actual_files = sorted(str(p.relative_to(BASE)) for p in BASE.rglob("*") if p.is_file())
    if actual_files != packet["resident_files"]:
        differences.append({"kind": "resident set", "actual": actual_files})
    return {"checked_at_utc": stamp(), "freeze_path": str(FREEZE), "freeze_identity": identity(FREEZE),
            "bound_objects_checked": len(packet["bound_objects"]),
            "resident_files_including_freeze": len(actual_files), "differences": differences}

mode = sys.argv[1]
if mode == "verify":
    result = receive()
    emit_file(BASE / "direct-source-verification.json", result)
    print(json.dumps(result, ensure_ascii=False))
    if result["differences"]:
        raise SystemExit(1)
elif mode == "seal":
    print(json.dumps(seal(), ensure_ascii=False))
elif mode == "check":
    result = check_seal()
    print(json.dumps(result, ensure_ascii=False))
    if result["differences"]:
        raise SystemExit(1)
else:
    raise ValueError("Unknown metadata mode")
