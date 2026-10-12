"""Newly selfwritten APQ metadata helper; no mathematics and no received code."""

import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path


ROOT = Path("/workspace/scratch/028fc82c1e64").resolve()
HERE = ROOT / "oct12-post-wmj-original-response-floor"
SPEC = HERE / "direct-source-spec.json"
CAPTURE = HERE / "source-identities.json"
FREEZE = HERE / "candidate-freeze.json"
HELPER = HERE / "apq_metadata.py"
MAIN = HERE / "actual-current-posterior-and-selected-quotient-colors.md"
IDENTITY_KEYS = ("bytes", "lf", "cr", "final_lf", "sha256", "git_blob")


def utc():
    return datetime.now(timezone.utc).isoformat()


def bytes_identity(data):
    data.decode("utf-8")
    return {
        "bytes": len(data),
        "lf": data.count(b"\n"),
        "cr": data.count(b"\r"),
        "final_lf": data.endswith(b"\n"),
        "sha256": hashlib.sha256(data).hexdigest(),
        "git_blob": hashlib.sha1(
            b"blob " + str(len(data)).encode("ascii") + b"\0" + data
        ).hexdigest(),
    }


def identity(path):
    path = Path(path).resolve()
    path.relative_to(ROOT)
    if not path.is_file():
        raise RuntimeError("Missing ordinary source file: " + str(path))
    return {"path": str(path), **bytes_identity(path.read_bytes())}


def load_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def write_json(path, value):
    text = json.dumps(value, ensure_ascii=False, indent=2) + "\n"
    Path(path).write_text(text, encoding="utf-8", newline="\n")


def equal_identity(expected):
    got = identity(expected["path"])
    for key in IDENTITY_KEYS:
        if got[key] != expected[key]:
            raise RuntimeError("Identity mismatch: " + expected["path"] + " " + key)
    return got


def narrow_nfk_mapping(spec):
    item = next(row for row in spec["sources"] if row["id"] == "NFK-main")
    original = (ROOT / item["path"]).read_bytes()
    parts = original.split(b"\n", 4)
    if len(parts) != 5:
        raise RuntimeError("NFK publication prefix lacks four LF boundaries")
    derived = bytes_identity(parts[4])
    expected = spec["narrow_version_mapping"]["NFK"]
    checks = {
        "bytes": expected["reviewed_body_bytes"],
        "lf": expected["reviewed_body_lf"],
        "sha256": expected["reviewed_body_sha256"],
        "git_blob": expected["reviewed_body_git_blob"],
    }
    for key, value in checks.items():
        if derived[key] != value:
            raise RuntimeError("NFK reviewed-body mapping mismatch: " + key)
    return {
        "operation": expected["operation"],
        "derived_identity": derived,
        "compared_fields": list(checks),
        "mismatches": 0,
    }


def capture_sources():
    if FREEZE.exists() or CAPTURE.exists():
        raise RuntimeError("Refusing to replace an existing capture or freeze")
    spec = load_json(SPEC)
    if Path(spec["base"]).resolve() != ROOT:
        raise RuntimeError("Unexpected source base")
    entries = []
    seen = set()
    for item in spec["sources"]:
        rec = identity(ROOT / item["path"])
        if rec["path"] in seen:
            raise RuntimeError("Duplicate direct source")
        seen.add(rec["path"])
        if rec["sha256"] != item["sha256"]:
            raise RuntimeError("Supplied SHA256 mismatch: " + item["id"])
        entries.append({
            "id": item["id"],
            **rec,
            "supplied_pin_compared": True,
            "actual_reading_scope": item["scope"],
        })
    for number, relative in enumerate(spec["ancillary_actual_reading"], 1):
        rec = identity(ROOT / relative)
        if rec["path"] in seen:
            raise RuntimeError("Duplicate ancillary source")
        seen.add(rec["path"])
        entries.append({
            "id": "CQA-ancillary-" + str(number),
            **rec,
            "supplied_pin_compared": False,
            "actual_reading_scope": "Fully actually read; newly observed metadata pin, not a supplied-hash comparison.",
        })
    result = {
        "candidate": "APQ-v1",
        "captured_utc": utc(),
        "author": "/root/positive_response_recovery",
        "metadata_only": True,
        "spec_identity": identity(SPEC),
        "selfwritten_helper_identity": identity(HELPER),
        "external_objects": entries,
        "supplied_sha256_checks": len(spec["sources"]),
        "newly_observed_ancillary_pins": len(spec["ancillary_actual_reading"]),
        "nfk_reviewed_body_mapping": narrow_nfk_mapping(spec),
        "ccs_cfk_mapping_scope": "Only the complete paired reviews' stated canonical-version mapping; unavailable earlier files were not compared.",
        "mismatches": 0,
        "native_descendant_manifest_replay": False,
        "new_review_votes": 0,
    }
    write_json(CAPTURE, result)
    equal_identity(identity(CAPTURE))
    return {
        "mode": "capture",
        "external_objects": len(entries),
        "supplied_sha256_checks": len(spec["sources"]),
        "nfk_derived_field_checks": 4,
        "newly_observed_ancillary_pins": len(spec["ancillary_actual_reading"]),
        "mismatches": 0,
        "capture_identity": identity(CAPTURE),
    }


def recheck_capture():
    captured = load_json(CAPTURE)
    equal_identity(captured["spec_identity"])
    equal_identity(captured["selfwritten_helper_identity"])
    for item in captured["external_objects"]:
        equal_identity(item)
    current_mapping = narrow_nfk_mapping(load_json(SPEC))
    if current_mapping != captured["nfk_reviewed_body_mapping"]:
        raise RuntimeError("NFK mapping changed after source capture")
    return captured


def resident_members():
    members = []
    for path in sorted(HERE.rglob("*")):
        if path.is_symlink():
            raise RuntimeError("Unexpected symlink in author candidate")
        if path.is_file() and path != FREEZE:
            members.append(identity(path))
    return members


def seal_candidate():
    if FREEZE.exists():
        raise RuntimeError("Refusing to replace a frozen candidate")
    captured = recheck_capture()
    members = resident_members()
    required = {str(MAIN), str(HERE / "execution-record.md"), str(HERE / "final-author-readback.md")}
    if not required.issubset({row["path"] for row in members}):
        raise RuntimeError("Missing complete main, execution record or final author readback")
    result = {
        "candidate": "APQ-v1",
        "unit": "Ising 3.3.3",
        "author": "/root/positive_response_recovery",
        "created_utc": utc(),
        "state": "Author-frozen complete candidate awaiting full nonauthor review",
        "original_problem": "OPEN; no positive original J or adaptive cumulative rank payment",
        "metadata_only_helper": True,
        "new_review_votes": 0,
        "main": identity(MAIN),
        "members": members,
        "external_bindings": [
            {"id": row["id"], **{key: row[key] for key in ("path",) + IDENTITY_KEYS}}
            for row in captured["external_objects"]
        ],
        "source_recheck_before_freeze": {
            "external_objects": len(captured["external_objects"]),
            "own_spec_and_helper_objects": 2,
            "nfk_derived_field_checks": 4,
            "mismatches": 0,
        },
        "source_capture_created_utc": captured["captured_utc"],
        "native_source_descendant_manifest_replay": False,
        "freeze_self_identity": "Emitted after writing; not recursively embedded.",
    }
    write_json(FREEZE, result)
    freeze_sha = identity(FREEZE)["sha256"]
    return verify_candidate(freeze_sha, mode="seal_and_immediate_readback")


def verify_candidate(expected_sha, mode="verify"):
    freeze_id = identity(FREEZE)
    if freeze_id["sha256"] != expected_sha:
        raise RuntimeError("Frozen manifest does not match the specified SHA256")
    frozen = load_json(FREEZE)
    actual_members = resident_members()
    if {row["path"] for row in actual_members} != {row["path"] for row in frozen["members"]}:
        raise RuntimeError("Candidate resident membership differs")
    for row in frozen["members"] + frozen["external_bindings"]:
        equal_identity(row)
    equal_identity(frozen["main"])
    captured = recheck_capture()
    if len(captured["external_objects"]) != len(frozen["external_bindings"]):
        raise RuntimeError("External source count differs")
    return {
        "mode": mode,
        "verified_utc": utc(),
        "resident_members_plus_freeze": len(frozen["members"]) + 1,
        "external_bindings": len(frozen["external_bindings"]),
        "identity_fields_per_object": len(IDENTITY_KEYS),
        "membership_checks": 1,
        "nfk_derived_field_checks": 4,
        "mismatches": 0,
        "main": frozen["main"],
        "freeze": freeze_id,
        "new_review_votes": 0,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=("capture", "seal", "verify"))
    parser.add_argument("--expected-freeze-sha")
    args = parser.parse_args()
    if args.mode == "capture":
        result = capture_sources()
    elif args.mode == "seal":
        result = seal_candidate()
    else:
        if not args.expected_freeze_sha:
            raise RuntimeError("Verify requires the exact frozen SHA256")
        result = verify_candidate(args.expected_freeze_sha)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
