"""Self-authored byte and document-coverage recheck, not a mathematical program."""
from pathlib import Path
import datetime
import hashlib
import json

HERE = Path(__file__).resolve().parent
KEYS = ("bytes", "LF", "CR", "final_LF", "sha256", "git_blob")


def identity(path):
    data = path.read_bytes()
    return {"bytes": len(data), "LF": data.count(b"\n"), "CR": data.count(b"\r"),
            "final_LF": data.endswith(b"\n"), "sha256": hashlib.sha256(data).hexdigest(),
            "git_blob": hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()}


def check(path, expected):
    actual = identity(path)
    for key in KEYS:
        if key in expected and actual[key] != expected[key]:
            raise RuntimeError(f"{path}: {key} differs")
    return actual


receipt = json.loads((HERE / "intake-receipt.json").read_text())
old_prep_path = Path(receipt["old_preparation"]["path"])
old_prep_identity = check(old_prep_path, receipt["old_preparation"])
old_prep = json.loads(old_prep_path.read_text())
for row in old_prep["bound_files"]:
    check(old_prep_path.parent / row["path"], row)

candidate_manifest_row = receipt["candidate_manifest"]
manifest_identity = check(Path(candidate_manifest_row["original_path"]), candidate_manifest_row)
check(HERE / candidate_manifest_row["local_path"], candidate_manifest_row)
candidate_rows = []
for row in receipt["candidate_bound_files"]:
    actual = check(Path(row["original_path"]), row)
    check(HERE / row["local_path"], row)
    candidate_rows.append({"path": row["original_path"], **actual, "both_original_and_received_match": True})

source_reconciliation = json.loads((HERE / "source-identity-reconciliation.json").read_text())
for row in source_reconciliation["candidate_sources"]:
    check(Path(row["original_source_path"]), row)
    check(HERE / row["received_path"], row)
    for relative in row["same_byte_paths_in_own_147_bound_preparation"]:
        check(old_prep_path.parent / relative, row)

notes_count = 0
for packet in source_reconciliation["external_post_preparation_note_packets"]:
    for row in packet["bound_objects"]:
        check(Path(row["original_path"]), row)
        check(HERE / row["local_path"], row)
        notes_count += 1

reuse = json.loads((HERE / "old-source-reuse.json").read_text())
for row in reuse["objects"]:
    check(Path(row["original_path"]), row)
    check(HERE / row["local_path"], row)

formula = json.loads((HERE / "formula-and-request-coverage.json").read_text())
objects = json.loads((HERE / "source-object-coverage.json").read_text())
assert formula["formula_count"] == 27 and formula["request_group_count"] == 10
assert formula["all_main_lines_covered"] and formula["actual_main_LF"] == 307
assert len(objects["candidate_bound_objects"]) == 30
assert objects["classification_counts"] == {
    "current_author_objects_full": 9, "own_prior_source_objects_full_reused": 17,
    "new_post_preparation_source_objects_full": 4, "author_freeze_full": 1}
report = (HERE / "complete-independent-review.md").read_text()
assert "PASS within the exact stated scope" in report
assert "必改 0" in report and "候选修补 0" in report
for group in range(1, 11):
    assert f"请求第 {group} 组" in report

result = {
    "kind": "Actual pre-seal integrity of candidate, old preparation and exact sources",
    "checked_at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "reviewer": "/root/source_response_route",
    "candidate_manifest": {"path": candidate_manifest_row["original_path"], **manifest_identity},
    "candidate_bound_count": len(candidate_rows),
    "candidate_original_and_received_objects": candidate_rows,
    "old_preparation": {"path": str(old_prep_path), **old_prep_identity,
                        "bound_count": len(old_prep["bound_files"]), "all_bound_rechecked": True},
    "candidate_source_original_paths_rechecked": len(source_reconciliation["candidate_sources"]),
    "new_note_packet_bound_objects_rechecked": notes_count,
    "old_support_original_and_copy_objects_rechecked": len(reuse["objects"]),
    "formula_tags": 27, "request_groups": 10, "whole_main_LF": 307,
    "all_differences": [],
    "semantic_review_is_not_inferred_from_hash_or_tag_checks": True,
    "mathematical_program": False, "received_helpers_executed": 0,
    "FCC_main_or_recursive_FCC_packet_opened": False,
    "old_objects_or_repository_modified": False,
    "scope": "This checks only the named original packets and explicitly copied support. It does not turn nested FCC metadata references into direct body reading or a new verification of that packet.",
}
with (HERE / "final-integrity.json").open("x", encoding="utf-8", newline="\n") as stream:
    json.dump(result, stream, indent=2, ensure_ascii=False)
    stream.write("\n")
print(json.dumps({"candidate_bound": len(candidate_rows),
                  "old_prep_bound": len(old_prep["bound_files"]),
                  "source_originals": len(source_reconciliation["candidate_sources"]),
                  "note_bindings": notes_count, "old_support": len(reuse["objects"]),
                  "mismatches": 0, "mathematical_program": False}))
