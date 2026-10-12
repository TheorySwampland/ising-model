"""Independent preparation: finite text/JSON identities only."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import sys

BASE = Path("/workspace/scratch/028fc82c1e64/oct12-conditional-color-review-preparation")
SPEC = BASE / "source-specification.json"
VERIFIED = BASE / "direct-source-verification.json"
FREEZE = BASE / "preparation-freeze.json"

def utc():
    return datetime.now(timezone.utc).isoformat()

def decode_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))

def identity(path):
    raw = Path(path).read_bytes()
    raw.decode("utf-8")
    return {"bytes": len(raw), "LF": raw.count(b"\n"), "CR": raw.count(b"\r"),
            "final_LF": raw.endswith(b"\n"),
            "sha256": hashlib.sha256(raw).hexdigest(),
            "git_blob": hashlib.sha1(b"blob " + str(len(raw)).encode("ascii") + b"\0" + raw).hexdigest()}

def write_new(path, value):
    with Path(path).open("x", encoding="utf-8", newline="\n") as target:
        target.write(json.dumps(value, ensure_ascii=False, indent=2) + "\n")

def inventory():
    return sorted(str(p.relative_to(BASE)) for p in BASE.rglob("*") if p.is_file())

def measure():
    specification = decode_json(SPEC)
    rows = []
    mismatches = []
    comparison_count = 0
    for source in specification["objects"]:
        actual = identity(source["path"])
        expected = source["expected_identity"]
        comparison = expected is not None
        same = None
        if comparison:
            comparison_count += 1
            same = all(actual[k] == v for k, v in expected.items())
            if not same:
                mismatches.append({"label": source["label"], "expected": expected, "actual": actual})
        rows.append({"label": source["label"], "path": source["path"], "identity": actual,
                     "comparison_performed": comparison, "expected_fields": list(expected or {}),
                     "matches_expected": same})
    return {"actor": specification["actor"], "checked_at_utc": utc(), "objects": rows,
            "object_count": len(rows), "expected_identity_comparisons": comparison_count,
            "mismatches": mismatches, "mathematical_execution": 0, "received_program_operations": 0}

def seal():
    if FREEZE.exists():
        raise RuntimeError("Preparation is already frozen")
    current = measure()
    earlier = decode_json(VERIFIED)
    baseline = {r["path"]: r["identity"] for r in earlier["objects"]}
    changes = [{"path": r["path"], "earlier": baseline.get(r["path"]), "current": r["identity"]}
               for r in current["objects"] if baseline.get(r["path"]) != r["identity"]]
    if current["mismatches"] or changes or len(baseline) != current["object_count"]:
        raise RuntimeError("A source identity changed or failed its expectation")
    required = {"opening-and-role.md", "source-specification.json", "preparation_metadata.py",
                "direct-source-verification.json", "old-contracts-and-interfaces.md",
                "source-reading-and-contributions.md", "execution-and-final-readback.md"}
    if set(inventory()) != required:
        raise RuntimeError("Unexpected preparation file set")
    bound = [{"path": str(BASE / name), "identity": identity(BASE / name), "residency": "resident"}
             for name in sorted(required)]
    bound.extend({"path": r["path"], "identity": r["identity"], "residency": "external"}
                 for r in current["objects"])
    packet = {"actor": "/root/blc_adoption_recovery", "unit": "Ising 3.3.3",
              "status": "Old contracts prepared; future candidate not received",
              "candidate_review_verdict": None, "candidate_review_votes": 0, "ancestor_votes_added": 0,
              "original_goal": "OPEN", "frozen_at_utc": utc(),
              "bound_object_count": len(bound), "bound_objects": bound,
              "resident_files": sorted(required | {"preparation-freeze.json"}),
              "resident_files_including_freeze": len(required) + 1,
              "seal_reverification": {"checked_at_utc": current["checked_at_utc"],
                  "expected_identity_comparisons": current["expected_identity_comparisons"],
                  "direct_baseline_comparisons": len(baseline), "mismatches": [], "changes": []},
              "scope": "Whole old mains and paired reviews at the separately declared depth; metadata is not a proof check",
              "execution": "Own fully read metadata only; no mathematical or received-program execution"}
    write_new(FREEZE, packet)
    return {"path": str(FREEZE), "identity": identity(FREEZE), "frozen_at_utc": packet["frozen_at_utc"],
            "bound_objects": len(bound), "resident_files_including_freeze": len(required) + 1}

def check():
    packet = decode_json(FREEZE)
    differences = [{"path": r["path"], "actual": identity(r["path"]), "expected": r["identity"]}
                   for r in packet["bound_objects"] if identity(r["path"]) != r["identity"]]
    if inventory() != packet["resident_files"]:
        differences.append({"kind": "resident set", "actual": inventory()})
    return {"checked_at_utc": utc(), "freeze_path": str(FREEZE), "freeze_identity": identity(FREEZE),
            "bound_objects_checked": len(packet["bound_objects"]),
            "resident_files_including_freeze": len(inventory()), "differences": differences}

mode = sys.argv[1]
if mode == "receive":
    result = measure()
    write_new(VERIFIED, result)
    print(json.dumps(result, ensure_ascii=False))
    if result["mismatches"]:
        raise SystemExit(1)
elif mode == "seal":
    print(json.dumps(seal(), ensure_ascii=False))
elif mode == "check":
    result = check()
    print(json.dumps(result, ensure_ascii=False))
    if result["differences"]:
        raise SystemExit(1)
else:
    raise ValueError("Unknown metadata mode")
