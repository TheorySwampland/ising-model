"""Fresh BGR metadata-only capture/seal; no received helper is executed.

Read this entire saved file personally before its first uv invocation.
Only explicit text/JSON files are read. No source code is loaded as code.
The two modes create new JSON carriers exclusively and never modify inputs.
"""

from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import sys


ROOT = Path("/workspace/scratch/028fc82c1e64")
PACKAGE = ROOT / "oct13-post-ocm-original-positive-response"
SPEC_PATH = PACKAGE / "direct-source-specification.json"
CAPTURE_PATH = PACKAGE / "direct-source-identities.json"
FREEZE_PATH = PACKAGE / "candidate-freeze.json"
ACTOR = "/root/positive_response_recovery"


def utc():
    return datetime.now(timezone.utc).isoformat()


def checked_path(relative):
    path = ROOT / relative
    if path.is_symlink() or not path.is_file():
        raise RuntimeError("Not a regular nonsymlink file: " + relative)
    if not path.resolve().is_relative_to(ROOT.resolve()):
        raise RuntimeError("Path outside task root: " + relative)
    return path


def identity(data):
    data.decode("utf-8")
    header = b"blob " + str(len(data)).encode("ascii") + b"\0"
    return {
        "bytes": len(data),
        "LF": data.count(b"\n"),
        "CR": data.count(b"\r"),
        "final_LF": data.endswith(b"\n"),
        "sha256": hashlib.sha256(data).hexdigest(),
        "git_blob": hashlib.sha1(header + data).hexdigest(),
    }


def read_spec():
    return json.loads(SPEC_PATH.read_text(encoding="utf-8"))


def direct_check(spec):
    objects = []
    contents = {}
    identities = {}
    expected_field_checks = 0
    for row in spec["sources"]:
        source_id = row["id"]
        if source_id in identities:
            raise RuntimeError("Duplicate source ID: " + source_id)
        data = checked_path(row["path"]).read_bytes()
        found = identity(data)
        for field, expected in row["expected"].items():
            expected_field_checks += 1
            if found[field] != expected:
                raise RuntimeError("Source mismatch: " + source_id + " / " + field)
        contents[source_id] = data
        identities[source_id] = found
        objects.append({"id": source_id, "path": row["path"],
                        "role": row["role"], "identity": found})
    equality_checks = []
    for first, second in spec["literal_equalities"]:
        if contents[first] != contents[second]:
            raise RuntimeError("Literal equality failed: " + first + " / " + second)
        equality_checks.append({"first": first, "second": second, "equal": True})
    target_checks = []
    for pair in spec["review_target_checks"]:
        review = pair["review"]
        main = pair["main"]
        review_text = contents[review].decode("utf-8")
        for field in pair["fields"]:
            value = identities[main][field]
            if value not in review_text:
                raise RuntimeError("Review target literal absent: " + review + " / " + field)
            target_checks.append({"review": review, "main": main,
                                  "field": field, "literal_present": True})
    return {
        "source_objects": objects,
        "source_object_count": len(objects),
        "expected_field_checks": expected_field_checks,
        "literal_equalities": equality_checks,
        "review_target_literal_checks": target_checks,
        "differences": 0,
    }


def write_new_json(path, value):
    body = (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
    with path.open("xb") as stream:
        stream.write(body)
    saved = path.read_bytes()
    if saved != body:
        raise RuntimeError("Saved JSON readback mismatch")
    return identity(saved)


def capture():
    spec = read_spec()
    checked = direct_check(spec)
    carrier = {
        "schema": "bgr-direct-source-identities-v1", "actor": ACTOR,
        "UTC": utc(), "source_specification": identity(SPEC_PATH.read_bytes()),
        "scope": "Direct metadata checks only; no mathematical reading or review is inferred.",
        **checked,
        "received_helper_executions": 0, "mathematical_programs": 0,
        "remote_writes": 0, "historical_recursive_audits_replayed": 0,
    }
    saved_identity = write_new_json(CAPTURE_PATH, carrier)
    print(json.dumps({"mode": "capture", "UTC": carrier["UTC"],
                      "source_objects": checked["source_object_count"],
                      "expected_field_checks": checked["expected_field_checks"],
                      "literal_equalities": len(checked["literal_equalities"]),
                      "review_target_literals": len(checked["review_target_literal_checks"]),
                      "differences": 0, "saved_identity": saved_identity}))


def seal():
    if FREEZE_PATH.exists():
        raise RuntimeError("Freeze already exists")
    spec = read_spec()
    checked = direct_check(spec)
    previous = json.loads(CAPTURE_PATH.read_text(encoding="utf-8"))
    if previous["source_specification"] != identity(SPEC_PATH.read_bytes()):
        raise RuntimeError("Source specification changed after capture")
    if previous["source_objects"] != checked["source_objects"]:
        raise RuntimeError("Source identities changed after capture")
    members = []
    for path in sorted(PACKAGE.rglob("*")):
        if path.is_symlink():
            raise RuntimeError("Symlink in candidate: " + str(path))
        if path.is_dir():
            continue
        if not path.is_file() or path == FREEZE_PATH:
            raise RuntimeError("Unexpected candidate path: " + str(path))
        data = path.read_bytes()
        members.append({"path": str(path.relative_to(ROOT)), "identity": identity(data)})
    freeze = {
        "schema": "bgr-complete-author-candidate-freeze-v1", "actor": ACTOR,
        "UTC": utc(), "candidate": "BGR-v1", "status": "complete author candidate awaiting whole nonauthor review",
        "new_proof_authors": [ACTOR], "new_independent_review_votes": 0,
        "members_excluding_this_freeze": members, "member_count": len(members),
        "direct_source_check": checked,
        "execution_scope": {"own_saved_and_full_read_metadata_invocations_in_package": 3,
                            "earlier_failed_capture_due_to_own_SHA_transcription": 1,
                            "received_helper_executions": 0, "mathematical_programs": 0,
                            "remote_writes": 0, "historical_recursive_audits_replayed": 0},
        "open": ["original weighted positive response floor", "construction of the stipulated family",
                 "original unique all-real-mesh non-Gaussian conformal scaling limit"],
    }
    saved_identity = write_new_json(FREEZE_PATH, freeze)
    print(json.dumps({"mode": "seal", "UTC": freeze["UTC"], "members": len(members),
                      "files_including_freeze": len(members) + 1,
                      "source_objects": checked["source_object_count"], "differences": 0,
                      "freeze_identity": saved_identity}))


if len(sys.argv) != 2 or sys.argv[1] not in {"capture", "seal"}:
    raise SystemExit("Usage: uv run --no-project python bgr_metadata.py capture|seal")
if sys.argv[1] == "capture":
    capture()
else:
    seal()
