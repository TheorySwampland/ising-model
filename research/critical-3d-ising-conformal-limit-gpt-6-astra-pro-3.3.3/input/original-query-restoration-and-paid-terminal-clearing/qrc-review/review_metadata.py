"""Reviewer-written finite-file identity and coverage metadata only."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import sys

BASE = Path("/workspace/scratch/028fc82c1e64/oct12-qrc-complete-review")
SPEC = BASE / "receive-specification.json"
FREEZE = BASE / "review-freeze.json"

def now():
    return datetime.now(timezone.utc).isoformat()

def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))

def identify(path):
    data = Path(path).read_bytes()
    data.decode("utf-8")
    return {"bytes": len(data), "LF": data.count(b"\n"), "CR": data.count(b"\r"),
            "final_LF": data.endswith(b"\n"),
            "sha256": hashlib.sha256(data).hexdigest(),
            "git_blob": hashlib.sha1(b"blob " + str(len(data)).encode("ascii") + b"\0" + data).hexdigest()}

def resident_files(directory):
    directory = Path(directory)
    return sorted(str(p.relative_to(directory)) for p in directory.rglob("*") if p.is_file())

def create_json(path, value):
    with Path(path).open("x", encoding="utf-8", newline="\n") as out:
        out.write(json.dumps(value, ensure_ascii=False, indent=2) + "\n")

def receive():
    spec = read_json(SPEC)
    rows = []
    differences = []
    checks = []
    for item in spec["objects"]:
        actual = identify(item["path"])
        good = all(actual[key] == value for key, value in item["expected_identity"].items())
        rows.append({"path": item["path"], "identity": actual, "roles": item["roles"],
                     "expected_fields": list(item["expected_identity"]), "matches_expected": good})
        checks.append({"object": item["path"], "equal": good})
        if not good:
            differences.append({"path": item["path"], "expected": item["expected_identity"], "actual": actual})
    sets = []
    for kind in ("candidate", "preparation"):
        actual = resident_files(spec[kind + "_directory"])
        expected = spec[kind + "_resident_files"]
        good = actual == expected
        sets.append({"kind": kind, "actual_files": actual, "expected_files": expected, "equal": good})
        checks.append({"object": kind + " resident set", "equal": good})
        if not good:
            differences.append({"kind": kind + " resident set"})
    fixed_rows = []
    for row in spec["fixed_remote_identity_metadata"]:
        path = Path(spec["candidate_directory"]) / row["relative_path"]
        actual = identify(path)
        good = actual == row["identity"] and actual["git_blob"] == row["expected_git_blob"]
        fixed_rows.append({"relative_path": row["relative_path"], "fixed_ref": row["fixed_ref"],
                           "identity": actual, "equals_handed_fixed_identity": good,
                           "new_remote_get": False})
        checks.append({"object": "handed fixed identity: " + row["relative_path"], "equal": good})
        if not good:
            differences.append({"kind": "handed fixed identity", "path": str(path)})
    return {"actor": spec["actor"], "checked_at_utc": now(), "scope": spec["scope"],
            "unique_objects": rows, "unique_object_count": len(rows), "resident_sets": sets,
            "fixed_identity_rows": fixed_rows, "checks": checks, "check_count": len(checks),
            "differences": differences, "received_program_operations": 0, "mathematical_programs": 0}

def seal():
    if FREEZE.exists():
        raise RuntimeError("Refusing to alter a completed review freeze")
    direct = receive()
    if direct["differences"]:
        raise RuntimeError("An external object changed before seal")
    required = {"opening-and-contact.md", "receive-specification.json", "review_metadata.py",
                "direct-reception-verification.json", "complete-independent-review.md",
                "formula-and-request-coverage.json", "source-and-object-coverage.json",
                "source-reading-and-contributions.md", "execution-and-final-readback.md"}
    actual = set(resident_files(BASE))
    if actual != required:
        raise RuntimeError("Unexpected review resident files")
    coverage = read_json(BASE / "formula-and-request-coverage.json")
    if len(coverage["numbered_formulas"]) != 33 or len(coverage["request_groups"]) != 10:
        raise RuntimeError("Incomplete declared coverage structure")
    if coverage["verdict"] == "UNDECIDED":
        raise RuntimeError("No final review disposition")
    bound = [{"path": str(BASE / name), "identity": identify(BASE / name), "residency": "resident"}
             for name in sorted(required)]
    bound += [{"path": row["path"], "identity": row["identity"], "residency": "external"}
              for row in direct["unique_objects"]]
    packet = {"reviewer": "/root/blc_adoption_recovery", "unit": "Ising 3.3.3",
              "candidate": "QRC-v1", "verdict": coverage["verdict"],
              "independent_review_votes_added": 1, "ancestor_votes_added": 0,
              "frozen_at_utc": now(), "original_goal": "OPEN",
              "bound_object_count": len(bound), "bound_objects": bound,
              "resident_files_including_freeze": len(required) + 1,
              "resident_files": sorted(required | {"review-freeze.json"}),
              "seal_reverification": {"checked_at_utc": direct["checked_at_utc"],
                                      "unique_objects": direct["unique_object_count"],
                                      "check_count": direct["check_count"],
                                      "differences": direct["differences"]},
              "reading_scope": "Whole main and necessary proof/source records; exact own reading is recorded separately from metadata",
              "execution_scope": "Only reviewer-written fully read metadata via uv; received programs inert"}
    create_json(FREEZE, packet)
    return {"freeze_path": str(FREEZE), "identity": identify(FREEZE),
            "frozen_at_utc": packet["frozen_at_utc"], "bound_objects": len(bound),
            "resident_files_including_freeze": len(required) + 1}

def check_seal():
    packet = read_json(FREEZE)
    differences = []
    for row in packet["bound_objects"]:
        actual = identify(row["path"])
        if actual != row["identity"]:
            differences.append({"path": row["path"], "expected": row["identity"], "actual": actual})
    actual_files = resident_files(BASE)
    if actual_files != packet["resident_files"]:
        differences.append({"kind": "review resident set", "actual": actual_files})
    return {"checked_at_utc": now(), "freeze_path": str(FREEZE), "freeze_identity": identify(FREEZE),
            "bound_objects_checked": len(packet["bound_objects"]),
            "resident_files_including_freeze": len(actual_files), "differences": differences}

mode = sys.argv[1]
if mode == "receive":
    result = receive()
    create_json(BASE / "direct-reception-verification.json", result)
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
