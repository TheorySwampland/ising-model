"""Reviewer-written text/identity metadata only. No candidate code or mathematics."""
from pathlib import Path
import datetime
import hashlib
import json

HERE = Path("/workspace/scratch/028fc82c1e64/oct11-source-response-route/ppd-review")


def identity_bytes(data):
    return {
        "bytes": len(data), "LF": data.count(b"\n"), "CR": data.count(b"\r"),
        "final_LF": data.endswith(b"\n"),
        "sha256": hashlib.sha256(data).hexdigest(),
        "git_blob": hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest(),
    }


def identity(path):
    return identity_bytes(path.read_bytes())


receipt = json.loads((HERE / "intake-receipt.json").read_text())
new_sources = [
    ("swq-main.md", [[1, 170], [171, 327]], "historical coordinating /root; no identity inherited by current root or reviewer"),
    ("swq-review.md", [[1, 80], [81, 153]], "historical review_native_initial_cost (NI); no new SWQ review vote"),
    ("scpp-main.md", [[1, 125], [126, 241]], "historical retained_profile_continuation and root; neither role inherited"),
    ("scpp-review.md", [[1, 115], [116, 220]], "historical review_native_initial_cost; no new PT review vote"),
]
new_rows = []
for name, ranges, roles in new_sources:
    path = HERE / "received/sources" / name
    row = next(r for r in receipt["bound_objects"] if r["local_path"] == "received/sources/" + name)
    assert row["prior_own_preparation_exact_object"] is not None
    new_rows.append({
        "path": str(path.relative_to(HERE)), **identity(path),
        "actual_current_full_read_ranges": ranges,
        "previous_frozen_preparation_body_reading": "Direct mathematical body unread; bytes/scope only. This is post-preparation full semantic intake.",
        "role_boundary": roles,
        "use": "Verify PPD source/information comparison; not a new proof premise or a new independent source review.",
    })

checks = []
for name, expected in [
    ("swq-main.md", {
        "bytes": 25262, "LF": 325,
        "sha256": "d1a43e393ab8afa39f037f1109affaf322f99566ede8da975ba8918669410ae6",
        "git_blob": "c5f5b7bd89f056db77ddceb8922a30c146722456",
    }),
    ("scpp-main.md", {
        "bytes": 19059, "LF": 239,
        "sha256": "c8e49e17f82e952a9693588193f6479296861c0274294dc6c27efd0097e6350d",
        "git_blob": "35a8b8beaaf9bb1e5438150a7f4255c41a0e41b0",
    }),
]:
    path = HERE / "received/sources" / name
    lines = path.read_bytes().splitlines(keepends=True)
    assert lines[3] == b"\n"
    reconstructed = b"".join(lines[:2] + lines[4:])
    actual = identity_bytes(reconstructed)
    assert all(actual[k] == v for k, v in expected.items()), name
    checks.append({
        "published_path": str(path.relative_to(HERE)),
        "operation": "In memory remove exactly published navigation LF3 and following blank LF4; no source file edited.",
        "expected_reviewed_original_identity": expected,
        "actual_identity_after_removing_navigation": actual,
        "differences": 0,
    })

out = {
    "candidate": "PPD-v1",
    "reviewer": "/root/source_response_route",
    "completed_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "formal_handoff_preceded_all_four_semantic_reads": True,
    "new_semantic_source_count": 4,
    "full_new_semantic_LF": sum(r["LF"] for r in new_rows),
    "new_remote_GETs": 0,
    "new_primary_reading": None,
    "new_source_reads": new_rows,
    "review_target_navigation_checks": checks,
    "received_helpers_executed_or_imported": False,
    "mathematical_programs": False,
    "root_mass_gate_LPO_IRM_J_contact": False,
    "candidate_verdict": None,
}
dest = HERE / "posthandoff-source-intake.json"
with dest.open("x") as handle:
    handle.write(json.dumps(out, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({
    "new_semantic_source_count": 4, "new_full_LF": out["full_new_semantic_LF"],
    "reviewed_original_navigation_checks": 2, "differences": 0,
    "completed_utc": out["completed_utc"],
}))
for row in receipt["bound_objects"]:
    old = row["prior_own_preparation_exact_object"]
    print(json.dumps({
        "path": row["local_path"], "LF": row["LF"],
        "prior_prep_category": None if old is None else old["current_category_in_prior_prep"],
        "prior_own_full_scope": None if old is None else old["earlier_same_reader_complete_scope"],
        "prior_prep_displays": None if old is None else old["actual_prior_prep_displays"],
    }, ensure_ascii=False))
