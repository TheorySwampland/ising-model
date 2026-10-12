"""Selected's new reception metadata only; never execute or import received code."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import re

ROOT = Path("/workspace/scratch/028fc82c1e64")
AUTHOR = ROOT / "oct11-selected-spin-route/next-original-colored-variance-comparison"
REVIEW = ROOT / "oct11-source-response-route/eiv-review"
HERE = ROOT / "oct11-selected-spin-route/eiv-review-author-acceptance"
AUTHOR_FREEZE = AUTHOR / "candidate-freeze.json"
REVIEW_FREEZE = REVIEW / "review-freeze.json"
AUTHOR_SHA = "f33d1f2eeb51eb16b17a3a7cd1c5163f435d358d745c5c885c317440b4eb51b6"
REVIEW_SHA = "5e0a2d25b19a474e887600e8cb0b5cde843de0615b9db31390a66ee9f5225678"
GCV_FREEZE = ROOT / "oct11-selected-spin-route/next-even-variance-actual-selector/gcv-freeze.json"
GCV_SHA = "f9158946ffa6c761921ca0bdaef31a95b37d03459cc162a423adf075c332ba47"

def identity_bytes(data):
    data.decode("utf-8")
    return {"bytes": len(data), "LF": data.count(b"\n"), "CR": data.count(b"\r"),
            "final_LF": data.endswith(b"\n"),
            "sha256": hashlib.sha256(data).hexdigest(),
            "git_blob": hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()}

def identity(path):
    return identity_bytes(path.read_bytes())

def compare_identity(actual, expected):
    fields = []
    for key, value in actual.items():
        names = [key]
        if key in ("LF", "CR", "final_LF"):
            names.append(key.lower())
        present = [name for name in names if name in expected]
        if key == "final_LF" and not present:
            continue  # The older author manifest does not bind a final-newline field.
        assert present, ("missing identity field", key)
        for name in present:
            assert expected[name] == value, (name, expected[name], value)
            fields.append(name)
    return fields

def check(path, expected):
    actual = identity(path)
    fields = compare_identity(actual, expected)
    return {"path": str(path), "compared_fields": fields, **actual}

def resolve_member(freeze_path, record):
    p = Path(record["path"])
    return p if p.is_absolute() else freeze_path.parent / p

def verify_packet(freeze_path, expected_sha, bound_key, file_set_key):
    actual = identity(freeze_path)
    assert actual["sha256"] == expected_sha, ("freeze", str(freeze_path))
    obj = json.loads(freeze_path.read_text())
    rows = [check(resolve_member(freeze_path, row), row) for row in obj[bound_key]]
    expected_set = sorted(obj[file_set_key])
    found = sorted(str(p.relative_to(freeze_path.parent)) for p in freeze_path.parent.rglob("*") if p.is_file())
    assert found == expected_set, ("file set", str(freeze_path.parent))
    return obj, {"freeze_path": str(freeze_path), "freeze_identity": actual,
                 "binding_count": len(rows), "resident_file_count": len(found),
                 "all_binding_identities": rows, "exact_file_set_matches": True, "differences": []}

def verify():
    assert not (HERE / "identity-verification.json").exists(), "Never overwrite a reception result"
    review, review_result = verify_packet(REVIEW_FREEZE, REVIEW_SHA, "bound_objects", "resident_file_set_including_freeze")
    author, author_result = verify_packet(AUTHOR_FREEZE, AUTHOR_SHA, "bound", "complete_resident_file_set_including_freeze")
    assert len(review["bound_objects"]) == 154 and len(author["bound"]) == 54
    scope = json.loads((REVIEW / "source-object-coverage.json").read_text())
    relations = json.loads((REVIEW / "direct-source-relations.json").read_text())
    intake = json.loads((REVIEW / "candidate-intake.json").read_text())
    final_stage = json.loads((REVIEW / "final-verification.json").read_text())

    retained = []
    for row in scope["records"]:
        p, q = Path(row["original_path"]), Path(row["retained_path"])
        check(p, row["identity"])
        check(q, row["identity"])
        assert p.read_bytes() == q.read_bytes(), ("retained pair", str(p))
        retained.append({"original": str(p), "retained": str(q), "sha256": row["identity"]["sha256"]})
    assert len(retained) == 55
    assert intake["author_freeze_original"] == str(AUTHOR_FREEZE)
    check(AUTHOR_FREEZE, intake["author_freeze_identity"])
    for received, original in zip(intake["bound_verifications"], author["bound"], strict=True):
        assert received["author_record"] == original
        assert Path(received["original_path"]) == resolve_member(AUTHOR_FREEZE, original)
        check(Path(received["original_path"]), received["actual"])
        check(Path(received["retained_path"]), received["actual"])
        assert not received["differences"]

    prep_path = Path(relations["own_preparation_freeze"]["path"])
    check(prep_path, relations["own_preparation_freeze"]["identity"])
    prep = json.loads(prep_path.read_text())
    prep_index = {str(resolve_member(prep_path, r).resolve()): r for r in prep["bound_objects"]}
    prep_checked = set()
    triples = []
    by_id = {r["source_id"]: r for r in intake["same_reader_source_pairs"]}
    for row in relations["same_reader_source_relations"]:
        paths = [Path(row[k]) for k in ("original_author_path", "retained_author_path", "own_preparation_path")]
        for p in paths:
            check(p, row["identity"])
        assert paths[0].read_bytes() == paths[1].read_bytes() == paths[2].read_bytes()
        check(paths[2], prep_index[str(paths[2].resolve())])
        prep_checked.add(str(paths[2].resolve()))
        pair = by_id[row["source_id"]]
        assert pair["author_original"] == str(paths[0])
        assert pair["author_retained"] == str(paths[1])
        assert pair["own_preparation_source"] == str(paths[2])
        compare_identity(identity(paths[0]), pair["identity"])
        triples.append({"source_id": row["source_id"], "paths": [str(p) for p in paths],
                        "sha256": row["identity"]["sha256"]})
    assert len(triples) == 18

    for row in relations["own_preparation_direct_evidence"]:
        p = Path(row["path"])
        check(p, row["identity"])
        check(p, prep_index[str(p.resolve())])
        prep_checked.add(str(p.resolve()))
    assert len(prep_checked) == 25

    older_copy_triples = []
    for row in intake["six_author_prior_copy_equalities"]:
        paths = [Path(row[k]) for k in ("external_original", "external_retained", "resident_source")]
        assert paths[0].read_bytes() == paths[1].read_bytes() == paths[2].read_bytes()
        older_copy_triples.append([str(p) for p in paths])
    assert len(older_copy_triples) == 6

    source_decodes = []
    for row in intake["author_saved_get_decodes"]:
        p = Path(row["receipt_path"])
        payload = json.loads(p.read_text())
        assert payload["encoding"] == "utf-8"
        body = payload["content"].encode("utf-8")
        actual = identity_bytes(body)
        compare_identity(actual, row["decoded_identity"])
        assert actual["git_blob"] == payload["sha"]
        assert body == Path(row["source_path"]).read_bytes()
        assert {k: v for k, v in payload.items() if k != "content"} == row["saved_receipt_fields_except_body"]
        source_decodes.append({"receipt": str(p), "source": row["source_path"],
                               "decoded_identity": actual, "returned_blob_matches": True})
    assert len(source_decodes) == 12

    contact_decodes = []
    for row in relations["nonpremise_receipts"]:
        p = Path(row["receipt_path"])
        payload = json.loads(p.read_text())
        body_part = payload["structuredContent"]
        assert body_part["encoding"] == "utf-8"
        actual = identity_bytes(body_part["content"].encode("utf-8"))
        compare_identity(actual, row["decoded_identity"])
        assert actual["git_blob"] == body_part["sha"]
        clean = dict(payload)
        clean["structuredContent"] = {k: v for k, v in body_part.items() if k != "content"}
        assert clean == row["all_wrapper_and_return_fields_except_body"]
        contact_decodes.append({"receipt": str(p), "decoded_identity": actual,
                                "body_displayed_or_adopted_in_this_reception": False})
    assert len(contact_decodes) == 2

    context_checks = []
    for row in relations["context_main_member_relations"]:
        frozen_path = Path(row["retained_freeze"])
        main_path = Path(row["retained_main"])
        check(frozen_path, row["freeze_identity"])
        manifest = json.loads(frozen_path.read_text())
        matches = [r for r in manifest["bound_objects"] if r["path"] == row["original_main_binding"]["path"]]
        assert len(matches) == 1
        check(main_path, matches[0])
        check(main_path, row["actual_main_identity"])
        for key, value in row["original_main_binding"].items():
            assert matches[0][key] == value
        context_checks.append({"retained_freeze": str(frozen_path), "retained_main": str(main_path),
                               "main_sha256": identity(main_path)["sha256"]})
    assert len(context_checks) == 2
    prior_bfv = relations["own_BFV_original_reviewed_main"]
    check(Path(prior_bfv["path"]), prior_bfv["identity"])
    assert identity(Path(prior_bfv["path"]))["sha256"] == context_checks[0]["main_sha256"]

    sui = (AUTHOR / "sources/sui-main.md").read_bytes()
    historical = b"".join(sui.splitlines(keepends=True)[2:])
    compare_identity(identity_bytes(sui), intake["SUI_current_252_LF_to_historical_250_LF"]["current"])
    compare_identity(identity_bytes(historical), intake["SUI_current_252_LF_to_historical_250_LF"]["body_after_two_lines"])
    stage_core = [check(Path(r["path"]), r) for r in final_stage["core_outputs_at_verification"]]
    assert len(stage_core) == 13
    check(REVIEW / "final-verification.json", review["stage_five_verification"]["identity"])

    coverage = json.loads((REVIEW / "formula-and-request-coverage.json").read_text())
    text_main = (AUTHOR / author["main"]).read_text()
    tags = ["EIV" + x for x in re.findall(r"\\tag\{EIV([0-9]+)\}", text_main)]
    assert tags == [r["tag"] for r in coverage["formulas"]] == ["EIV" + str(i) for i in range(1, 27)]
    intervals = [r["main_range"] for r in coverage["complete_body_groups"]]
    assert intervals[0][0] == 1 and intervals[-1][1] == 324
    assert all(intervals[i][1] + 1 == intervals[i + 1][0] for i in range(len(intervals) - 1))
    assert [r["request_number"] for r in coverage["requests"]] == list(range(1, 11))
    assert len(coverage["complete_body_groups"]) == 15
    gcv_identity = identity(GCV_FREEZE)
    assert gcv_identity["sha256"] == GCV_SHA
    output = {
        "kind": "EIV author's freshly executed complete direct reception metadata",
        "actor": "/root/selected_spin_route",
        "completed_utc": datetime.now(timezone.utc).isoformat(),
        "packets": [review_result, author_result],
        "direct_binding_occurrences": 208,
        "original_retained_pairs": retained,
        "original_retained_pair_count": len(retained),
        "source_triples": triples,
        "source_triple_count": len(triples),
        "preparation_freeze": {"path": str(prep_path), **identity(prep_path)},
        "direct_preparation_members": sorted(prep_checked),
        "direct_preparation_member_count": len(prep_checked),
        "older_author_copy_triples": older_copy_triples,
        "source_GET_decodes": source_decodes,
        "nonpremise_contact_decodes": contact_decodes,
        "context_main_memberships": context_checks,
        "prior_BFV_reviewed_main_identity_checked": prior_bfv,
        "SUI_two_status_line_byte_identity_checked": True,
        "stage_five_core_identities": stage_core,
        "stage_five_core_count": len(stage_core),
        "coverage_counts": {"formula": 26, "body_groups": 15, "requests": 10},
        "GCV_before_first_review_reading": {"path": str(GCV_FREEZE), **gcv_identity},
        "differences": 0, "root_or_reviewer_verification_inherited": False,
        "all_old_preparation_or_ancestor_packages_reverified": False,
        "received_helpers_executed_imported_sourced": 0, "mathematical_programs": 0,
        "new_repository_or_primary_GET": 0, "remote_or_peer_writes": 0,
    }
    (HERE / "identity-verification.json").write_text(json.dumps(output, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps({"completed_utc": output["completed_utc"], "bindings": 208,
                      "file_sets": [review_result["resident_file_count"], author_result["resident_file_count"]],
                      "retained_pairs": 55, "source_triples": 18, "prep_members": 25,
                      "source_decodes": 12, "contact_decodes": 2, "old_copy_triples": 6,
                      "context_members": 2, "stage_core": 13, "differences": 0}))

if __name__ == "__main__":
    verify()
