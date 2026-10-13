from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import sys

packet = Path(__file__).resolve().parent
workspace = packet.parent
freeze_path = packet / "candidate-freeze.json"

def stamp():
    return datetime.now(timezone.utc).isoformat()

def identity(path):
    data = path.read_bytes()
    return {
        "bytes": len(data), "LF": data.count(b"\n"), "CR": data.count(b"\r"),
        "final_LF": data.endswith(b"\n"), "sha256": hashlib.sha256(data).hexdigest(),
        "git_blob": hashlib.sha1(b"blob " + str(len(data)).encode("ascii") + b"\0" + data).hexdigest()
    }

def write_document(path, body):
    lines = ["{"]
    pairs = list(body.items())
    for index, (key, value) in enumerate(pairs):
        comma = "," if index + 1 < len(pairs) else ""
        if isinstance(value, list) and value and all(isinstance(row, dict) for row in value):
            lines.append("  " + json.dumps(key) + ": [")
            for position, row in enumerate(value):
                lines.append("    " + json.dumps(row, ensure_ascii=False, separators=(",", ":")) + ("," if position + 1 < len(value) else ""))
            lines.append("  ]" + comma)
        else:
            lines.append("  " + json.dumps(key) + ": " + json.dumps(value, ensure_ascii=False, separators=(",", ":")) + comma)
    lines.append("}")
    with path.open("x", encoding="utf-8", newline="\n") as handle:
        handle.write("\n".join(lines) + "\n")

def compare(bindings):
    differences = []
    for row in bindings:
        path = Path(row["path"])
        if not path.resolve().is_relative_to(workspace):
            raise ValueError("Path outside the fixed workspace: " + str(path))
        current = identity(path)
        for key, expected in row["identity"].items():
            if current[key] != expected:
                differences.append({"path": str(path), "field": key, "expected": expected, "actual": current[key]})
    return differences

mode = sys.argv[1] if len(sys.argv) == 2 else ""
if mode == "sources":
    specification = json.loads((packet / "source-specification.json").read_text(encoding="utf-8"))
    rows = []
    mismatches = []
    for source in specification["objects"]:
        path = Path(source["path"])
        if not path.resolve().is_relative_to(workspace):
            raise ValueError("Source outside the fixed workspace")
        observed = identity(path)
        for key, expected in source["expected"].items():
            if observed[key] != expected:
                mismatches.append({"id": source["id"], "field": key, "expected": expected, "actual": observed[key]})
        rows.append({"id": source["id"], "path": str(path), "identity": observed, "expected_fields_checked": list(source["expected"]), "reading_mode": source["reading_mode"], "use": source["use"]})
    result = {"schema": "fpm-direct-source-identities-v1", "actor": "/root/blc_adoption_recovery", "UTC": stamp(), "method": "Own finite file/JSON/hash metadata; no received code execution or mathematical program.", "objects": rows, "objects_with_prior_expectations": sum(bool(row["expected"]) for row in specification["objects"]), "differences": mismatches}
    write_document(packet / "source-identities.json", result)
    print(json.dumps({"mode": mode, "objects": len(rows), "differences": mismatches, "identity": identity(packet / "source-identities.json")}, ensure_ascii=False))
elif mode == "seal":
    sources = json.loads((packet / "source-identities.json").read_text(encoding="utf-8"))
    if sources["differences"]:
        raise ValueError("Unresolved direct source difference")
    external = [{"path": row["path"], "identity": row["identity"]} for row in sources["objects"]]
    differences = compare(external)
    if differences:
        raise ValueError(json.dumps(differences))
    members = sorted(path for path in packet.rglob("*") if path.is_file() and path != freeze_path)
    if freeze_path.exists() or any(path.is_symlink() for path in members):
        raise ValueError("Freeze already exists or unexpected symlink")
    bindings = [{"path": str(path), "identity": identity(path)} for path in members]
    body = {"schema": "fpm-complete-author-candidate-freeze-v1", "actor": "/root/blc_adoption_recovery", "unit": "Ising 3.3.3", "UTC": stamp(), "status": "Complete author candidate; whole nonauthor review pending; original goal and all-real first-power endpoint OPEN.", "new_independent_votes": 0, "resident_files_including_freeze": len(members) + 1, "bound_objects": bindings, "direct_old_objects": external, "direct_old_object_recheck_count": len(external), "direct_old_object_recheck_differences": differences}
    write_document(freeze_path, body)
    print(json.dumps({"mode": mode, "UTC": body["UTC"], "resident_files_including_freeze": len(members) + 1, "old_object_rechecks": len(external), "differences": differences, "freeze_identity": identity(freeze_path)}, ensure_ascii=False))
elif mode == "check":
    frozen = json.loads(freeze_path.read_text(encoding="utf-8"))
    bindings = frozen["bound_objects"] + frozen["direct_old_objects"]
    differences = compare(bindings)
    expected = {row["path"] for row in frozen["bound_objects"]} | {str(freeze_path)}
    actual = {str(path) for path in packet.rglob("*") if path.is_file()}
    if expected != actual:
        differences.append({"resident_set_missing": sorted(expected - actual), "resident_set_extra": sorted(actual - expected)})
    print(json.dumps({"mode": mode, "UTC": stamp(), "direct_bindings_checked": len(bindings), "resident_set_checked": len(actual), "differences": differences, "freeze_identity": identity(freeze_path)}, ensure_ascii=False))
else:
    raise SystemExit("Use sources, seal or check")
