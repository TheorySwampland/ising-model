from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import sys

WORK = Path("/workspace/scratch/028fc82c1e64")
HERE = WORK / "oct12-all-real-bounded-matrix-complete-review"
CANDIDATE = WORK / "oct12-all-real-bounded-matrix-route"
RECEIPT = HERE / "direct-candidate-and-source-reception.json"
FREEZE = HERE / "review-freeze.json"
RECEIPT_PIN = {
    "bytes": 32805,
    "LF": 866,
    "CR": 0,
    "final_LF": True,
    "sha256": "094e427ba335aaf6d31880c0feb4fb05f4492a3090bf02ee26bb96f1b5b16510",
    "git_blob": "826dc09514ba126b219c79e8a82f7d01c6c90e5a",
}
MEMBERS = [
    "complete-independent-review.md",
    "direct-candidate-and-source-reception.json",
    "execution-and-final-readback.md",
    "formula-and-request-coverage.json",
    "opening-and-independence.md",
    "review_freeze_metadata.py",
    "review_intake_metadata.py",
    "source-reading-and-scope.md",
]
IDENTITY_KEYS = {"bytes", "LF", "CR", "final_LF", "sha256", "git_blob"}


def file_identity(path):
    path = Path(path)
    if not path.is_relative_to(WORK) or path.is_symlink() or not path.is_file():
        raise ValueError("Not a regular in-workspace file: " + str(path))
    raw = path.read_bytes()
    return {
        "bytes": len(raw),
        "LF": raw.count(b"\n"),
        "CR": raw.count(b"\r"),
        "final_LF": raw.endswith(b"\n"),
        "sha256": hashlib.sha256(raw).hexdigest(),
        "git_blob": hashlib.sha1(
            b"blob " + str(len(raw)).encode("ascii") + b"\0" + raw
        ).hexdigest(),
    }


def exact_flat_files(directory, expected):
    actual = sorted(p.name for p in directory.iterdir())
    if actual != sorted(expected):
        raise ValueError("File set differs: " + str(directory))
    for name in expected:
        item = directory / name
        if item.is_symlink() or not item.is_file():
            raise ValueError("Unexpected directory or link: " + str(item))
    return {"path": str(directory), "file_count": len(actual), "differences": []}


def compare_objects(rows):
    paths = [row["path"] for row in rows]
    if len(paths) != len(set(paths)):
        raise ValueError("Repeated bound path")
    differences = []
    for row in rows:
        if set(row["identity"]) != IDENTITY_KEYS:
            raise ValueError("Unexpected identity fields: " + row["path"])
        actual = file_identity(row["path"])
        if actual != row["identity"]:
            differences.append(
                {"path": row["path"], "expected": row["identity"], "actual": actual}
            )
    if differences:
        raise ValueError(json.dumps(differences, ensure_ascii=False))
    return len(rows)


def output(value):
    print(json.dumps(value, ensure_ascii=False, indent=2))


if len(sys.argv) != 2 or sys.argv[1] not in {"seal", "check"}:
    raise SystemExit("Usage: review_freeze_metadata.py seal|check")
mode = sys.argv[1]
if mode == "seal":
    if FREEZE.exists():
        raise ValueError("Refusing to replace an existing review freeze")
    if file_identity(RECEIPT) != RECEIPT_PIN:
        raise ValueError("Own already-read intake receipt has changed")
    received = json.loads(RECEIPT.read_text(encoding="utf-8"))
    if (
        received["difference_count"] != 0
        or received["identity_comparison_count"] != 61
        or received["file_set_comparison_count"] != 1
        or received["distinct_object_count"] != 40
    ):
        raise ValueError("Unexpected own intake result")
    external = received["objects"]
    if len(external) != 40:
        raise ValueError("Unexpected external object count")
    external_comparisons = compare_objects(external)
    candidate_names = [
        Path(row["path"]).name
        for row in external
        if Path(row["path"]).parent == CANDIDATE
    ]
    if len(candidate_names) != 13:
        raise ValueError("Expected thirteen candidate files")
    candidate_set = exact_flat_files(CANDIDATE, candidate_names)
    resident_set = exact_flat_files(HERE, MEMBERS)
    resident = [
        {"path": str(HERE / name), "identity": file_identity(HERE / name)}
        for name in MEMBERS
    ]
    frozen = {
        "packet": "ARB-v1 complete nonauthor review",
        "actor": "/root/blc_adoption_recovery",
        "unit": "Ising 3.3.3",
        "role": "One complete independent nonauthor review of the formally delivered application",
        "sole_candidate_author": "/root",
        "frozen_utc": datetime.now(timezone.utc).isoformat(),
        "verdict": "PASS within the stated scope; unchanged ARB-v1",
        "complete_review_votes": 1,
        "source_or_preparation_votes_added": 0,
        "required_repairs": 0,
        "unresolved_mathematical_objections": 0,
        "new_proof_contributions": 0,
        "new_hypotheses": 0,
        "original_positive_J": "OPEN",
        "original_conformal_limit_problem": "OPEN",
        "mathematics": "Manual only; all received helpers inert",
        "candidate_main": str(CANDIDATE / "all-real-bounded-density-whole-matrix.md"),
        "candidate_freeze": str(CANDIDATE / "candidate-freeze.json"),
        "actual_reading_scope": str(HERE / "source-reading-and-scope.md"),
        "coverage": str(HERE / "formula-and-request-coverage.json"),
        "seal_reception": {
            "baseline_own_receipt_pin_checks": 1,
            "external_object_comparisons": external_comparisons,
            "file_set_comparisons": 2,
            "candidate_file_set": candidate_set,
            "resident_file_set_before_freeze": resident_set,
            "difference_count": 0,
        },
        "bound_objects": external + resident,
        "bound_object_count": len(external) + len(resident),
        "external_object_count": len(external),
        "resident_files_excluding_freeze": len(MEMBERS),
        "resident_files_including_freeze": len(MEMBERS) + 1,
        "resident_file_names_excluding_freeze": MEMBERS,
        "post_freeze_verification": (
            "A separate read-only check follows the actual whole freeze readback; "
            "its actual result is delivered with the handoff, not claimed in advance."
        ),
    }
    with FREEZE.open("x", encoding="utf-8", newline="\n") as target:
        target.write(json.dumps(frozen, ensure_ascii=False, indent=2) + "\n")
    output({
        "phase": "seal",
        "frozen_utc": frozen["frozen_utc"],
        "external_object_comparisons": external_comparisons,
        "baseline_own_receipt_pin_checks": 1,
        "file_set_comparisons": 2,
        "difference_count": 0,
        "bound_object_count": frozen["bound_object_count"],
        "resident_files_including_freeze": len(MEMBERS) + 1,
        "freeze": {"path": str(FREEZE), "identity": file_identity(FREEZE)},
    })
else:
    frozen = json.loads(FREEZE.read_text(encoding="utf-8"))
    if (
        frozen["bound_object_count"] != 48
        or frozen["external_object_count"] != 40
        or frozen["resident_files_excluding_freeze"] != 8
        or frozen["resident_files_including_freeze"] != 9
        or frozen["resident_file_names_excluding_freeze"] != MEMBERS
    ):
        raise ValueError("Unexpected final freeze counters")
    comparisons = compare_objects(frozen["bound_objects"])
    if comparisons != 48:
        raise ValueError("Wrong bound object count")
    candidate_names = [
        Path(row["path"]).name
        for row in frozen["bound_objects"]
        if Path(row["path"]).parent == CANDIDATE
    ]
    candidate_set = exact_flat_files(CANDIDATE, candidate_names)
    own_set = exact_flat_files(HERE, MEMBERS + [FREEZE.name])
    output({
        "phase": "post-freeze-check",
        "checked_utc": datetime.now(timezone.utc).isoformat(),
        "bound_object_comparisons": comparisons,
        "file_set_comparisons": 2,
        "candidate_file_set": candidate_set,
        "review_file_set": own_set,
        "difference_count": 0,
        "freeze": {"path": str(FREEZE), "identity": file_identity(FREEZE)},
    })
