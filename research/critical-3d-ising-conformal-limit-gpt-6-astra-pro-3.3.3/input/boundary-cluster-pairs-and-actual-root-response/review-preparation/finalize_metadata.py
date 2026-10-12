"""Self-authored metadata-only validation, immutable binding, and read-only check.

No received helper is imported or executed. No mathematical calculation is run.
All writes are exclusive and confined to this new BCR preparation directory.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import sys


BASE = Path(__file__).resolve().parent
IDENTITY_KEYS = ("bytes", "LF", "CR", "final_LF", "sha256", "git_blob")
FORBIDDEN_PATH_PARTS = (
    "next-native-conditional-source-response",
    "retained-gram-response.md",
    "retained-gram-response-review.md",
    "AGENTS2",
)


def stamp():
    return datetime.now(timezone.utc).isoformat()


def allowed(path):
    path = Path(path)
    assert not any(part in str(path) for part in FORBIDDEN_PATH_PARTS), str(path)
    return path


def identity(path):
    data = allowed(path).read_bytes()
    data.decode("utf-8")
    return {
        "bytes": len(data),
        "LF": data.count(b"\n"),
        "CR": data.count(b"\r"),
        "final_LF": data.endswith(b"\n"),
        "sha256": hashlib.sha256(data).hexdigest(),
        "git_blob": hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest(),
    }


def load(path):
    return json.loads(allowed(path).read_text())


def write_new(name, value):
    path = BASE / name
    with path.open("x", encoding="utf-8", newline="\n") as handle:
        handle.write(json.dumps(value, ensure_ascii=False, indent=2) + "\n")
    return identity(path)


def expect(path, expected):
    actual = identity(path)
    mismatch = {key: {"expected": expected[key], "actual": actual[key]}
                for key in IDENTITY_KEYS if actual[key] != expected[key]}
    assert not mismatch, (str(path), mismatch)
    return actual


def validate():
    assert not (BASE / "freeze.json").exists()
    intake = load(BASE / "source-intake.json")
    coverage = load(BASE / "source-reading-coverage.json")
    acceptance = load(BASE / "post-intake-rpf-author-acceptance.json")
    external = load(BASE / "external-source-bindings.json")
    copies = intake["copied_objects"] + acceptance["objects"]
    assert len(copies) == 14
    copy_checks = []
    for row in copies:
        local_path = BASE / row["retained_copy"]
        expect(local_path, row["identity"])
        expect(row["original_path"], row["identity"])
        assert local_path.read_bytes() == allowed(row["original_path"]).read_bytes()
        copy_checks.append({"copy": row["retained_copy"], "original_path": row["original_path"],
                            "sha256": row["identity"]["sha256"], "differences": 0})
    entries = external["entries"]
    assert len(entries) == external["count"] == 62
    assert len({row["path"] for row in entries}) == 62
    for row in entries:
        assert not Path(row["path"]).is_relative_to(BASE)
        expect(row["path"], row)
    previous_path = BASE.parent / "rpf-review-preparation/source-reading-coverage.json"
    previous = {row["id"]: row for row in load(previous_path)["records"]}
    reused = intake["same_person_old_source_reuse"]
    prior_records = [row for row in reused if "exact_prior_record" in row]
    assert len(prior_records) == 41
    for row in prior_records:
        assert row["exact_prior_record"] == previous[row["id"]]
    covered = {row["id"]: row for row in coverage["prior_same_person_source_reuse"]}
    assert len(reused) == len(covered) == 45
    for row in reused:
        cr = covered[row["id"]]
        assert cr["path"] == row["existing_frozen_path"]
        assert cr["identity"] == row["identity"]
        assert row["prior_personal_complete_body"] and cr["same_person_prior_complete"]
        assert row["current_body_read_ranges"] == cr["current_selected_body_ranges"] == []
        assert not row["new_review_vote"] and not cr["this_phase_new_vote"]
        assert not row["other_persons_reading_inherited"] and not cr["other_agents_reading_inherited"]
        expect(row["existing_frozen_path"], row["identity"])
    new_math = coverage["new_complete_mathematical_sources"]
    assert len(new_math) == 3
    assert sum(row["identity"]["LF"] for row in new_math) == 1499
    for row in new_math:
        assert row["current_first_personal_complete"]
        ranges = row["actual_complete_ranges"]
        assert ranges[0][0] == 1 and ranges[-1][1] == row["identity"]["LF"]
        assert all(b[0] == a[1] + 1 for a, b in zip(ranges, ranges[1:]))
    old_math = [row for row in reused if row["object_kind"] == "mathematical_main_or_complete_review"]
    assert len(old_math) == 38
    assert sum(row["identity"]["LF"] for row in old_math) == 8533
    assert coverage["BCR_candidate_body_formulas_roles_request_read"] is False
    assert coverage["BCR_verdict"] is None
    assert coverage["FNC_review_formally_received"] is False
    assert coverage["new_review_votes"] == 0
    assert coverage["current_display_clipping"] == 1
    assert coverage["current_mathematical_body_display_clipping"] == 0
    assert coverage["display_clipping_recovery"]["recovered"] is True
    report = {
        "kind": "BCR old-source preparation final metadata gate; not a mathematical checker",
        "preparer": "/root/main_frontier_audit",
        "validated_utc": stamp(),
        "retained_copy_pairs_checked": len(copy_checks),
        "copy_checks": copy_checks,
        "external_exact_identity_bindings_checked": len(entries),
        "external_rows_already_semantically_read": True,
        "unchanged_old_exact_prior_records_compared": 41,
        "old_wrapper_identity_scope_rows_compared": 45,
        "new_math_body_count": 3,
        "new_math_body_LF": 1499,
        "same_person_old_math_body_count": 38,
        "same_person_old_math_body_LF": 8533,
        "new_old_body_reread_LF": 0,
        "initial_207_raw_bound_checks_not_rerun_at_this_gate": True,
        "initial_FNC_23_source_pair_checks_not_rerun_at_this_gate": True,
        "root_HV_acquisition_and_freeze_metadata_bound_not_RG_bodies": True,
        "author_acceptance_entire_13_bound_not_rerun": True,
        "differences": 0,
        "shell_or_metadata_nonzero_exit_count_to_this_gate": 0,
        "display_clipping_events": 1,
        "metadata_display_recovery_complete": True,
        "mathematical_body_display_clipping": 0,
        "BCR_candidate_received_or_read": False,
        "BCR_verdict": None,
        "FNC_final_review_formally_received": False,
        "new_review_votes": 0,
        "mathematical_programs": 0,
        "received_helpers_executed_or_imported": 0,
    }
    ident = write_new("pre-freeze-validation.json", report)
    print(json.dumps({"gate": "complete", "identity": ident,
                      "validated_utc": report["validated_utc"],
                      "copy_pairs": 14, "external_bindings": 62,
                      "exact_prior_records": 41, "scope_rows": 45, "differences": 0}, ensure_ascii=False))


def freeze():
    assert not (BASE / "freeze.json").exists()
    assert (BASE / "final-readback.md").is_file()
    assert load(BASE / "pre-freeze-validation.json")["differences"] == 0
    external = load(BASE / "external-source-bindings.json")["entries"]
    local_paths = sorted(path for path in BASE.rglob("*") if path.is_file())
    local = [{"path": str(path), "local_relative_path": str(path.relative_to(BASE)),
              **identity(path), "binding_kind": "new_preparation_local_object"} for path in local_paths]
    for row in external:
        expect(row["path"], row)
    bound = local + external
    assert len({row["path"] for row in bound}) == len(bound)
    frozen = {
        "kind": "Immutable BCR candidate-before-handoff independent old-source preparation",
        "preparer": "/root/main_frontier_audit",
        "frozen_utc": stamp(),
        "path_semantics": "Every bound path is absolute. Existing external objects are read-only identity bindings, not duplicate local copies.",
        "local_bound_count": len(local),
        "external_bound_count": len(external),
        "bound_count": len(bound),
        "local_files_including_freeze": len(local) + 1,
        "bound_objects_including_freeze": len(bound) + 1,
        "bound_objects": bound,
        "new_retained_copies": 14,
        "new_complete_math_bodies": 3,
        "new_complete_math_LF": 1499,
        "same_person_old_source_role_records": 45,
        "same_person_old_math_bodies": 38,
        "same_person_old_math_LF": 8533,
        "old_math_body_current_reread_LF": 0,
        "BCR_candidate_body_formulas_roles_request_received_or_read": False,
        "BCR_verdict": None,
        "FNC_final_independent_review_formally_received": False,
        "RPF_late_author_acceptance_received_and_read": True,
        "topic_known_not_blind": True,
        "indirect_RG_and_BCR_metadata_contact_recorded": True,
        "forbidden_mathematical_body_contact": False,
        "new_review_votes": 0,
        "new_repository_GET": 0,
        "new_primary_GET": 0,
        "remote_or_peer_writes": 0,
        "mathematical_programs": 0,
        "received_helpers_executed_or_imported": 0,
        "old_frozen_objects_modified": False,
        "mathematical_body_display_clipping": 0,
        "metadata_display_clipping_events_recovered": 1,
        "original_problem": "OPEN",
    }
    ident = write_new("freeze.json", frozen)
    print(json.dumps({"frozen_utc": frozen["frozen_utc"], "freeze_identity": ident,
                      "local_bound_count": len(local), "external_bound_count": len(external),
                      "bound_count": len(bound), "local_files_including_freeze": len(local) + 1}, ensure_ascii=False))


def check():
    frozen = load(BASE / "freeze.json")
    for row in frozen["bound_objects"]:
        expect(row["path"], row)
    expected_local = {row["path"] for row in frozen["bound_objects"]
                      if row["binding_kind"] == "new_preparation_local_object"}
    actual_local = {str(path) for path in BASE.rglob("*") if path.is_file() and path.name != "freeze.json"}
    assert actual_local == expected_local
    print(json.dumps({"postfreeze_checked_utc": stamp(),
                      "bound_count_checked": len(frozen["bound_objects"]),
                      "local_files_including_freeze": len(actual_local) + 1,
                      "freeze_identity": identity(BASE / "freeze.json"),
                      "identity_differences": 0, "file_set_differences": 0,
                      "readonly_check_writes": 0}, ensure_ascii=False))


if __name__ == "__main__":
    assert len(sys.argv) == 2 and sys.argv[1] in {"validate", "freeze", "check"}
    {"validate": validate, "freeze": freeze, "check": check}[sys.argv[1]]()
