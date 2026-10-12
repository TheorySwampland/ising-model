"""Own MGC final byte/coverage seal. No mathematics; no received helper imports."""
from pathlib import Path
import datetime
import hashlib
import json

HERE = Path("/workspace/scratch/028fc82c1e64/oct11-source-response-route/mgc-review")
WORKSPACE = HERE.parent.parent
AUTHOR = WORKSPACE / "oct11-root-continuation/pool-response-mass-gate"
KEYS = ("bytes", "LF", "CR", "final_LF", "sha256", "git_blob")
OUT = HERE / "review-freeze.json"
assert not OUT.exists(), "Refuse to overwrite a review freeze"


def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()


def ident(path):
    assert path.resolve().is_relative_to(WORKSPACE), str(path)
    assert path.is_file() and not path.is_symlink(), str(path)
    raw = path.read_bytes()
    raw.decode("utf-8")
    return {
        "bytes": len(raw), "LF": raw.count(b"\n"), "CR": raw.count(b"\r"),
        "final_LF": raw.endswith(b"\n"), "sha256": hashlib.sha256(raw).hexdigest(),
        "git_blob": hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest(),
    }


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def check(path, row):
    actual = ident(path)
    assert all(actual[k] == row[k] for k in KEYS), (str(path), actual, row)
    return actual


def check_manifest(path, expected, count):
    check(path, expected)
    data = read_json(path)
    rows = data.get("bound_files", data.get("bound_objects", data.get("files")))
    assert isinstance(rows, list) and len(rows) == count, str(path)
    for row in rows:
        member = Path(row["path"])
        if not member.is_absolute():
            member = path.parent / member
        check(member, row)
    return {"path": str(path), **ident(path), "bound_checked": len(rows), "differences": 0}


intake = read_json(HERE / "intake-receipt.json")
history = read_json(HERE / "source-identity-and-history.json")
coverage = read_json(HERE / "formula-and-request-coverage.json")
objects = read_json(HERE / "source-object-coverage.json")
stage = read_json(HERE / "coverage-stage-receipt.json")

assert len(intake["objects"]) == len(objects["objects"]) == 37
for row in intake["objects"]:
    check(Path(row["original_author_path"]), row)
    check(HERE / row["received_path"], row)
author_paths = {p.relative_to(AUTHOR).as_posix() for p in AUTHOR.rglob("*") if p.is_file()}
expected_author_paths = {str(Path(row["original_author_path"]).relative_to(AUTHOR)) for row in intake["objects"]}
assert author_paths == expected_author_paths and len(author_paths) == 37
assert ident(AUTHOR / "candidate-freeze.json")["sha256"] == "a51b98ec0fc296609f2eac1e47bcfbbc6e83826604730386f115a00d1fb66233"

assert len(history["sources"]) == 26
for row in history["sources"]:
    check(Path(row["original_source_path"]), row)
    check(HERE / row["received_path"], row)
    for match in row["earlier_exact_byte_matches"]:
        check(Path(match), row)
assert len(history["extra_evidence_copies"]) == 13
for row in history["extra_evidence_copies"]:
    check(Path(row["original_path"]), row)
    check(HERE / row["retained_path"], row)

old_checks = [check_manifest(Path(row["original_manifest"]), row, row["bound_objects_checked"])
              for row in history["old_original_freezes"]]
assert sum(row["bound_checked"] for row in old_checks) == 212
own_prior_checks = [check_manifest(Path(row["manifest"]), row, row["bound_checked"])
                    for row in intake["prior_integrity"]]
assert [row["bound_checked"] for row in own_prior_checks] == [51, 74]
for row in history["source_history_clarification"]["SWQ_SCPP_actual_four_bodies"]:
    check(Path(row["actual_earlier_PPD_review_source"]), row)

assert len(coverage["formulas"]) == 27
assert len(coverage["complete_request_groups"]) == 10
assert len(coverage["all_unnumbered_main_text_partitions"]) == 16
assert len(history["historical_note_formula_locations"]) == 12
assert len(objects["extra_prior_evidence"]) == 13
assert coverage["mandatory_corrections"] == coverage["blocking_issues"] == coverage["candidate_repairs"] == 0
assert coverage["MGC_votes"] == 1 and coverage["new_ancestor_votes"] == 0
assert objects["identity_differences"] == 0

drafting_changes = []
for row in stage["files"]:
    actual = ident(HERE / row["path"])
    if any(actual[k] != row[k] for k in KEYS):
        assert row["path"] == "complete-independent-review.md"
        assert actual["LF"] == row["LF"] == 193
        drafting_changes.append({
            "path": row["path"], "stage_identity": {k: row[k] for k in KEYS},
            "final_identity": actual,
            "reason": "Only reviewer report LF60 exponent typography clarified after drafting-stage receipt; no candidate change.",
        })
assert len(drafting_changes) == 1

expected_lines = {
    "complete-independent-review.md": 193,
    "source-reading-and-scope.md": 62,
    "contact-and-execution.md": 56,
    "formula-and-request-coverage.json": 612,
    "source-object-coverage.json": 1110,
    "source-identity-and-history.json": 871,
    "intake-receipt.json": 523,
    "coverage-stage-receipt.json": 88,
}
for name, lines in expected_lines.items():
    raw = (HERE / name).read_bytes()
    assert raw.count(b"\n") == lines and raw.endswith(b"\n") and b"\r" not in raw
    assert not any(value < 32 and value not in (9, 10) for value in raw), name

bound = []
for path in sorted(HERE.rglob("*")):
    if path.is_file():
        assert path != OUT
        bound.append({"path": path.relative_to(HERE).as_posix(), **ident(path)})
assert len(bound) == 63, len(bound)
frozen = {
    "candidate": "MGC-v1",
    "review_type": "One complete independent nonauthor review of the full current object, not an incremental or inherited vote",
    "reviewer": "/root/source_response_route",
    "sole_new_proof_author": "/root",
    "frozen_utc": now(),
    "verdict": "PASS within exact stated scope",
    "mandatory_corrections": 0, "blocking_issues": 0, "candidate_repairs": 0,
    "MGC_independent_votes": 1, "new_ancestor_votes": 0,
    "original_problem": "OPEN",
    "scope": [
        "Actual original completed law; original Gaussian profile and integer records retained",
        "General fixed q>2 response-tail budget and bounded-j fixed gate",
        "Same-pool unit-noise sine and alpha-squared finite-measure energy, conditional on a true positive J_R floor",
        "Original V-squared mixed-pool moment and density-cost bounds using genuine-padding barX and MCE moments",
        "L2 endpoint obstruction only as an abstract norm example; no Ising realization claimed",
        "No positive J_R theorem, native comparison, Binder floor or solution of the original field problem",
    ],
    "reviewed_author_manifest": {"path": str(AUTHOR / "candidate-freeze.json"), **ident(AUTHOR / "candidate-freeze.json")},
    "reviewed_main": {"path": str(AUTHOR / "uniform-pool-response-mass-gate-and-density-cost.md"), **ident(AUTHOR / "uniform-pool-response-mass-gate-and-density-cost.md")},
    "author_objects": 37, "author_bound_files": 36, "source_objects": 26,
    "candidate_object_reading_categories": objects["candidate_object_reading_categories"],
    "source_reading_categories": objects["source_categories"],
    "extra_prior_evidence_count": 13,
    "original_old_manifest_checks": old_checks,
    "original_old_bindings_total": 212,
    "own_prior_manifest_checks": own_prior_checks,
    "identity_differences_before_freeze": 0,
    "main_formulas": 27, "complete_main_partitions": 16, "historical_note_formulas": 12, "complete_request_groups": 10,
    "history": {
        "formal_candidate_contact_after_own_preparation": True,
        "PPD_pending_at_author_formation_retained": True,
        "later_own_PPD_review_disposition": "One existing scoped PASS; no added PPD vote; author acceptance not received or opened",
        "SWQ_SCPP": "Unread at old PPD prep, subsequently personally full-read four941LF in PPD review, already read by MGC prep; old bytes unchanged",
        "RP": "Two bodies still directly unread; no theorem adopted",
        "MCE_author_acceptance": "Whole19LF first current formal post-preparation source intake",
        "root_old_preparation_intake_clipping": "Root reported initial clipping followed by complete recovery; not reviewer execution and not zero clipping",
        "current_review_clipping_or_navigation_failures": 0,
    },
    "execution": {
        "own_uv_metadata_invocations_including_this_seal": 4,
        "programs": ["receive_candidate.py", "check_sources.py", "build_coverage.py", "seal_review.py"],
        "kind": "Own metadata only; hashing, JSON/copy inventories, literal coverage serialization and structural sealing",
        "mathematical_programs": False, "received_helpers_executed_imported_or_sourced": False,
        "new_remote_or_primary_GETs": 0, "remote_writes": 0,
        "old_objects_modified": False, "candidate_modified": False,
        "selected_LPO_RPF_HV_IRM_J_or_root_followon_routes_read": False,
        "subagents_spawned": False,
    },
    "drafting_stage_identity_note": drafting_changes,
    "actual_final_readback_record": "final-readback.md",
    "bound_file_count": len(bound), "total_files_including_this_manifest": len(bound) + 1,
    "bound_paths_relative_to": str(HERE),
    "bound_files": bound,
}
with OUT.open("x", encoding="utf-8") as target:
    target.write(json.dumps(frozen, ensure_ascii=False, indent=2) + "\n")
for row in bound:
    check(HERE / row["path"], row)
actual_set = {path.relative_to(HERE).as_posix() for path in HERE.rglob("*") if path.is_file()}
assert actual_set == {row["path"] for row in bound} | {OUT.name}
print(json.dumps({
    "frozen_utc": frozen["frozen_utc"], "post_freeze_recheck_utc": now(),
    "bound_files": len(bound), "total_files": len(actual_set), "post_freeze_differences": 0,
    "old_original_bindings_checked": 212, "own_prior_bindings_checked": [51, 74],
    "author_objects_checked": 37, "source_originals_checked": 26, "extra_old_evidence_checked": 13,
    "verdict": frozen["verdict"], "mandatory_corrections": 0, "blocking_issues": 0, "candidate_repairs": 0,
    "own_uv_metadata_invocations": 4,
    "identities": [{"path": path.name, **ident(path)} for path in
                   [OUT, HERE / "complete-independent-review.md", HERE / "source-reading-and-scope.md",
                    HERE / "contact-and-execution.md", HERE / "final-readback.md",
                    HERE / "formula-and-request-coverage.json", HERE / "source-object-coverage.json"]],
}, ensure_ascii=False, indent=2))
