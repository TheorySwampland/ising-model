"""Own CMU metadata verification and freeze only; no mathematical evaluation."""
from pathlib import Path
from datetime import datetime, timezone
from collections import Counter
import hashlib
import json
import re
import sys

BASE = Path("/workspace/scratch/028fc82c1e64/oct11-source-response-route/cmu-review")
PREP = BASE.parent / "cmu-review-preparation"
AUTHOR = Path("/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/post-qsr-original-pool-response-route")
MAIN_NAME = "fixed-corridor-moments-and-uncapped-whole-pool-coefficient.md"
FIELDS = ("bytes", "LF", "CR", "final_LF", "sha256", "git_blob")
PREP_NAMES = (
    "preparation-freeze.json", "source-scope.json", "preparation.md",
    "execution-and-contact.md", "final-readback.md", "personal-reading-projection.json",
    "opening.json"
)

def identity(path):
    data = Path(path).read_bytes()
    data.decode("utf-8")
    return {
        "bytes": len(data), "LF": data.count(b"\n"), "CR": data.count(b"\r"),
        "final_LF": data.endswith(b"\n"), "sha256": hashlib.sha256(data).hexdigest(),
        "git_blob": hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
    }

def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))

def write_new(path, obj):
    with Path(path).open("x", encoding="utf-8", newline="\n") as stream:
        stream.write(json.dumps(obj, ensure_ascii=False, indent=2) + "\n")

def declared(record):
    source = record.get("identity", record)
    return {key: source[key] for key in FIELDS}

mode = sys.argv[1]
assert mode in ("verify", "freeze", "postcheck")
author_freeze = load(AUTHOR / "candidate-freeze.json")
author_records = author_freeze["bound_objects"]
author_paths = {row["path"] for row in author_records} | {str(AUTHOR / "candidate-freeze.json")}
prep_paths = {str(PREP / name) for name in PREP_NAMES}
assert len(author_records) == 66 and len(author_paths) == 67
assert len(prep_paths) == 7

if mode == "verify":
    assert not (BASE / "review-freeze.json").exists()
    checks = []
    def check(group, label, ok):
        checks.append({"group": group, "label": label, "pass": bool(ok)})
        assert ok, (group, label)

    check("authority", "author freeze SHA", identity(AUTHOR / "candidate-freeze.json")["sha256"] == "701239da61f62792c7fac5063afd94c59cdf39ca6e3fe23a2b484ff63866e2cd")
    check("authority", "own preparation freeze SHA", identity(PREP / "preparation-freeze.json")["sha256"] == "d12a688118d874cb39c930e2750213ecc8718821952ca1fc0d814cd36c3d8235")
    for row in author_records:
        check("author_direct_identity", row["path"], identity(row["path"]) == declared(row))
    expected_author_set = {Path(row["path"]).relative_to(AUTHOR).as_posix() for row in author_records if row["kind"] == "resident"} | {"candidate-freeze.json"}
    actual_author_set = {path.relative_to(AUTHOR).as_posix() for path in AUTHOR.rglob("*") if path.is_file()}
    actual_copy_set = {path.relative_to(BASE / "received").as_posix() for path in (BASE / "received").rglob("*") if path.is_file()}
    check("filesets", "author 17 files", len(expected_author_set) == 17 and actual_author_set == expected_author_set)
    check("filesets", "received 17 files", actual_copy_set == expected_author_set)
    for name in sorted(expected_author_set):
        check("resident_copy", name, (AUTHOR / name).read_bytes() == (BASE / "received" / name).read_bytes())

    prep_freeze = load(PREP / "preparation-freeze.json")
    prep_members = {}
    for row in prep_freeze["bound_files"]:
        path = Path(row["path"])
        if not path.is_absolute():
            path = PREP / path
        prep_members[str(path)] = row
    for path in sorted(prep_paths - {str(PREP / "preparation-freeze.json")}):
        check("own_preparation_member", path, path in prep_members and identity(path) == declared(prep_members[path]))

    coverage = load(BASE / "formula-prose-request-coverage.json")
    scope = load(BASE / "source-and-object-coverage.json")
    relations = load(BASE / "source-relation-verification.json")
    main_lines = (AUTHOR / MAIN_NAME).read_text(encoding="utf-8").splitlines()
    check("coverage", "main identity", coverage["main_identity"] == identity(AUTHOR / MAIN_NAME))
    check("coverage", "27 unique tags", [row["tag"] for row in coverage["formulas"]] == ["CMU" + str(i) for i in range(1,28)])
    for row in coverage["formulas"]:
        low, high = row["display_lines"]
        check("literal_display", row["tag"], row["exact_display_text"] == "\n".join(main_lines[low-1:high]))
    body_lines = [line for row in coverage["continuous_main_groups"] for line in range(row["lines"][0], row["lines"][1]+1)]
    check("coverage", "all 280 prose lines once", body_lines == list(range(1,281)))
    request = (AUTHOR / "complete-independent-review-request.md").read_text(encoding="utf-8")
    check("coverage", "complete request text", coverage["complete_original_request_text"] == request)
    request_rows = [line for line in request.splitlines() if re.match(r"^\d+\.\s", line)]
    check("coverage", "all ten original requests", [row["exact_request"] for row in coverage["requests"]] == request_rows and len(request_rows) == 10)
    check("coverage", "decision and zero issues", coverage["verdict"] == "PASS within stated scope" and all(coverage[key] == 0 for key in ("required","optional","blocking","unresolved","repairs")))
    old_projection = {row["id"]: row for row in relations["30_personal_source_projections"]}
    check("source_scope", "all 30 source IDs", {row["id"] for row in scope["source_records"]} == set(old_projection))
    for row in scope["source_records"]:
        old = old_projection[row["id"]]
        check("source_projection", row["id"], all(row[key] == value for key,value in old.items()))
        check("source_identity", row["id"], identity(row["path"]) == row["identity"])
        check("source_ranges", row["id"], all(1 <= low <= high <= row["identity"]["LF"] for low,high in row["current_review_complete_displayed_ranges"]))
    math_displayed = sum(high-low+1 for row in scope["source_records"] if row["id"] != "agents" for low,high in row["current_review_complete_displayed_ranges"])
    check("source_scope", "1834 current source lines", math_displayed == 1834)
    check("object_scope", "exact 67 author paths", {row["path"] for row in scope["author_objects"]} == author_paths and len(scope["author_objects"]) == 67)
    for row in scope["author_objects"]:
        check("object_identity", str(row["index"]), identity(row["path"]) == row["identity"])
        if row["copy_path"]:
            check("object_copy", str(row["index"]), Path(row["copy_path"]).read_bytes() == Path(row["path"]).read_bytes())
    category_counts = dict(Counter(row["category"] for row in scope["author_objects"]))
    check("object_scope", "complete six-category classification", category_counts == {
        "author resident": 16, "registered exact old source": 30,
        "author exploration-only context or equal-body alias": 9,
        "old direct binding authority": 7, "old reading evidence": 4,
        "whole author freeze identity and binding manifest": 1
    })
    preserved_reports = {
        "candidate-reception-verification.json": "9b1eaf7e7bd15ef45c64fa22739cf271766200c5caed6b268405cd6660e4407b",
        "source-relation-verification.json": "3b5ef28c650c22148a501a57e7aed2bd2314f52a876346bd1a28d864bf56c774",
        "author-reading-evidence-projection.json": "6a5e4329fcf7e25529e7c6a6d24b169b2e56d025f1f906c8dc09f885eb6cb031"
    }
    for name, sha in preserved_reports.items():
        check("own_evidence_identity", name, identity(BASE / name)["sha256"] == sha)
    failure = load(BASE / "failure-and-recovery.json")
    check("execution", "two needed display recoveries and zero unresolved", failure["current_display_clips"] == 2 and failure["unresolved_failures"] == 0 and all(row["needed_ranges_fully_recovered"] for row in failure["incidents"]))
    core_names = [
        "complete-independent-review.md", "formula-prose-request-coverage.json",
        "source-and-object-coverage.json", "execution-and-contact.md",
        "failure-and-recovery.json", "opening.json", "build-review-coverage.py",
        "receive-candidate-metadata.py", "verify-source-relations.py", "finalize-review-metadata.py"
    ]
    report = {
        "actor": "/root/source_response_route", "kind": "Fresh final direct CMU metadata checks only",
        "completed_utc": datetime.now(timezone.utc).isoformat(),
        "check_count": len(checks), "group_counts": dict(Counter(row["group"] for row in checks)),
        "differences": [], "difference_count": 0,
        "author_bound_count": 66, "author_and_copy_files_each": 17,
        "author_objects_with_freeze": 67, "own_preparation_files_including_freeze": 7,
        "source_projection_count": 30, "formula_count": 27, "main_body_groups": 30,
        "main_lines": 280, "complete_requests": 10, "source_current_math_lines": math_displayed,
        "author_object_category_counts": category_counts,
        "checked_external_objects": [{"path": path, **identity(path)} for path in sorted(prep_paths)],
        "core_own_objects": [{"path": str(BASE / name), **identity(BASE / name)} for name in core_names],
        "previous_direct_source_relation_checks": 300,
        "old_transitive_binding_sets_rerun": False, "no_source_or_root_reading_inherited": True,
        "mathematical_evaluation": False, "received_helper_execution_import_source_or_adaptation": 0,
        "old_or_remote_writes": 0, "original_problem": "OPEN"
    }
    write_new(BASE / "final-verification.json", report)
    print(json.dumps({"check_count": len(checks), "differences": 0, "report": identity(BASE / "final-verification.json"), "completed_utc": report["completed_utc"]}, indent=2))

elif mode == "freeze":
    assert not (BASE / "review-freeze.json").exists()
    assert (BASE / "final-readback.md").is_file()
    verification = load(BASE / "final-verification.json")
    assert verification["difference_count"] == 0
    for row in verification["core_own_objects"]:
        assert identity(row["path"]) == declared(row), row["path"]
    scope = load(BASE / "source-and-object-coverage.json")
    for row in scope["author_objects"]:
        assert identity(row["path"]) == row["identity"], row["path"]
    resident_paths = sorted(path for path in BASE.rglob("*") if path.is_file())
    external_paths = sorted(author_paths | prep_paths)
    bound = [{"kind": "resident", "path": str(path), **identity(path)} for path in resident_paths]
    bound += [{"kind": "external unchanged author/preparation object", "path": path, **identity(path)} for path in external_paths]
    assert len({row["path"] for row in bound}) == len(bound)
    freeze = {
        "title": "CMU-v1 complete independent nonauthor review freeze",
        "actor": "/root/source_response_route", "frozen_utc": datetime.now(timezone.utc).isoformat(),
        "verdict": "PASS within stated scope", "required": 0, "optional": 0, "blocking": 0,
        "unresolved": 0, "reviewer_repairs": 0, "new_CMU_independent_votes": 1, "new_ancestor_votes": 0,
        "new_proof_author": "/root/main_frontier_audit", "root_new_proof_or_repair": 0,
        "author_acceptance_or_publication_prefilled": False, "original_problem": "OPEN",
        "review_main": str(BASE / "complete-independent-review.md"),
        "reviewed_author_main": str(AUTHOR / MAIN_NAME),
        "reviewed_author_freeze": str(AUTHOR / "candidate-freeze.json"),
        "own_prior_preparation": str(PREP / "preparation-freeze.json"),
        "coverage": "All 280 LF, 27 tagged displays, every unnumbered proof, 30 continuous groups and all ten original requests; actual source/object scope explicit.",
        "binding_policy": "Absolute paths; direct exact UTF-8 identities. This freeze excludes itself. No permission to execute a helper is conferred. External old collections are not recursively cloned or rechecked.",
        "resident_bound_count": len(resident_paths), "resident_files_including_freeze": len(resident_paths)+1,
        "external_bound_count": len(external_paths), "bound_count": len(bound),
        "final_direct_check_count": verification["check_count"], "final_direct_differences": 0,
        "current_review_display_clips": 2, "all_needed_clips_recovered": True,
        "math_programs": 0, "received_helper_execution_import_source_or_adaptation": 0,
        "remote_GET_or_writes": 0, "old_objects_modified": 0, "bound_objects": bound
    }
    write_new(BASE / "review-freeze.json", freeze)
    print(json.dumps({"freeze": identity(BASE / "review-freeze.json"), "frozen_utc": freeze["frozen_utc"], "bound_count": len(bound), "resident_files": len(resident_paths)+1, "external": len(external_paths)}, indent=2))

else:
    freeze = load(BASE / "review-freeze.json")
    for row in freeze["bound_objects"]:
        assert identity(row["path"]) == declared(row), row["path"]
    expected = {row["path"] for row in freeze["bound_objects"] if row["kind"] == "resident"} | {str(BASE / "review-freeze.json")}
    actual = {str(path) for path in BASE.rglob("*") if path.is_file()}
    assert actual == expected
    print(json.dumps({
        "postfreeze_checked_utc": datetime.now(timezone.utc).isoformat(),
        "bound_count": len(freeze["bound_objects"]), "resident_files": len(actual),
        "differences": 0, "exact_resident_fileset": True,
        "freeze": identity(BASE / "review-freeze.json"),
        "review_main": identity(BASE / "complete-independent-review.md"),
        "readback": identity(BASE / "final-readback.md"),
        "no_write_performed": True, "original_problem": "OPEN"
    }, indent=2))
