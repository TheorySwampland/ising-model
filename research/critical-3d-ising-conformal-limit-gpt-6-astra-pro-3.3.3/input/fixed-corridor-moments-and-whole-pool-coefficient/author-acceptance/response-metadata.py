"""Self-written CMU author-response metadata only; no mathematical evaluation."""
from pathlib import Path
from datetime import datetime, timezone
import argparse
import hashlib
import json

BASE = Path("/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/cmu-review-author-response")
REVIEW = Path("/workspace/scratch/028fc82c1e64/oct11-source-response-route/cmu-review")
AUTHOR = Path("/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/post-qsr-original-pool-response-route")
BPT = Path("/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/post-rce-parity-connectivity-response-route/candidate-freeze.json")
MAIN_NAME = "fixed-corridor-moments-and-uncapped-whole-pool-coefficient.md"
FIELDS = ("bytes", "LF", "CR", "final_LF", "sha256", "git_blob")
EXPECTED = {
    str(REVIEW / "review-freeze.json"): "cca7bbe6b03f1b0f924f0fb2642798943381bf845e42b60b1038d95b584619d5",
    str(REVIEW / "complete-independent-review.md"): "ec5962c8f04728bdd62c86def02219c51c521018b4bb303136600b65faff6d2c",
    str(AUTHOR / "candidate-freeze.json"): "701239da61f62792c7fac5063afd94c59cdf39ca6e3fe23a2b484ff63866e2cd",
    str(AUTHOR / MAIN_NAME): "20dc507f687c4f4af6f3132ac1b58de68460a3e35dae6be264364dbc12cef2f3",
    str(BPT): "291e2a6740e7a19394c75d52cdd665e42bca3e0ebdcd169c3308a8069ab4db2c",
}


def now():
    return datetime.now(timezone.utc).isoformat()


def identity(path):
    data = Path(path).read_bytes()
    data.decode("utf-8")
    return {"bytes": len(data), "LF": data.count(b"\n"), "CR": data.count(b"\r"),
            "final_LF": data.endswith(b"\n"), "sha256": hashlib.sha256(data).hexdigest(),
            "git_blob": hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()}


def load(path):
    return json.loads(Path(path).read_text())


def delta(expected, actual):
    return {key: {"expected": expected.get(key), "actual": actual.get(key)}
            for key in FIELDS if key in expected and expected.get(key) != actual.get(key)}


def resolve_row(path, row):
    member = Path(row["path"])
    return str(member if member.is_absolute() else Path(path).parent / member)


def write_new(path, value):
    with Path(path).open("x") as handle:
        json.dump(value, handle, ensure_ascii=False, indent=2)
        handle.write("\n")


def show(section, first, last):
    coverage = load(REVIEW / "source-and-object-coverage.json")
    author = load(AUTHOR / "source-register.json")
    if section == "headers":
        print(json.dumps({"review_coverage": {key: value for key, value in coverage.items()
                                              if key not in ("source_records", "author_objects")},
                          "author_register": {key: value for key, value in author.items()
                                              if key != "source_records"}},
                         ensure_ascii=False, indent=2))
        return
    groups = {"reviewer_sources": coverage["source_records"],
              "author_objects": coverage["author_objects"],
              "own_prior_sources": author["source_records"]}
    rows = groups[section]
    print(json.dumps({"section": section, "total": len(rows), "one_based_range": [first, last],
                      "projection": "Complete selected records; no fields suppressed; no source-body reading inferred."}))
    for index in range(first - 1, min(last, len(rows))):
        print(json.dumps({"position": index + 1, "record": rows[index]}, ensure_ascii=False))


def verify():
    start = now()
    cache = {}
    checks = []

    def actual(path):
        path = str(path)
        if path not in cache:
            cache[path] = identity(path)
        return cache[path]

    def check(group, name, expected, observed):
        checks.append({"group": group, "name": name, "match": expected == observed,
                       **({} if expected == observed else {"expected": expected, "actual": observed})})

    for path, sha in EXPECTED.items():
        check("handoff_identity", path, sha, actual(path)["sha256"])
    review_path = REVIEW / "review-freeze.json"
    review = load(review_path)
    direct = []
    for index, row in enumerate(review["bound_objects"], 1):
        path = resolve_row(review_path, row)
        observed = actual(path)
        differences = delta(row, observed)
        direct.append({"position": index, "path": path, "kind": row["kind"],
                       "actual_identity": observed, "differences": differences})
        check("review_direct_binding", path, {}, differences)
    check("review_counts", "bound objects", 106, len(direct))
    resident = {str(REVIEW / "review-freeze.json")}
    resident.update(row["path"] for row in direct if Path(row["path"]).is_relative_to(REVIEW))
    observed_files = {str(path) for path in REVIEW.rglob("*") if path.is_file()}
    check("review_fileset", "33 resident files including freeze", sorted(resident), sorted(observed_files))
    check("review_counts", "resident file number", 33, len(observed_files))
    author_path = AUTHOR / "candidate-freeze.json"
    author = load(author_path)
    author_rows = {resolve_row(author_path, row): row for row in author["bound_objects"]}
    reviewed = {row["path"]: row for row in direct}
    author_joins = []
    for path, row in author_rows.items():
        differences = delta(row, actual(path))
        found = path in reviewed
        check("author_in_review_binding", path, True, found and not differences)
        author_joins.append({"path": path, "is_direct_review_member": found, "differences": differences})
    check("author_counts", "original bound objects", 66, len(author_rows))
    author_files = sorted(path for path in AUTHOR.rglob("*") if path.is_file())
    expected_author_files = sorted([Path(path) for path in author_rows if Path(path).is_relative_to(AUTHOR)]
                                   + [author_path])
    check("author_fileset", "unchanged original resident files", [str(path) for path in expected_author_files],
          [str(path) for path in author_files])
    copies = []
    for path in author_files:
        target = REVIEW / "received" / path.relative_to(AUTHOR)
        equal = path.read_bytes() == target.read_bytes()
        check("received_copy", str(target), True, equal)
        copies.append({"original": str(path), "received": str(target), "equal": equal})
    check("copy_fileset", "17 received copies", [str(Path(row["received"])) for row in copies],
          sorted(str(path) for path in (REVIEW / "received").rglob("*") if path.is_file()))
    formula = load(REVIEW / "formula-prose-request-coverage.json")
    lines = (AUTHOR / MAIN_NAME).read_text().splitlines()
    check("literal_coverage", "complete main identity", {}, delta(formula["main_identity"], actual(AUTHOR / MAIN_NAME)))
    check("literal_coverage", "formula tags", ["CMU" + str(number) for number in range(1, 28)],
          [row["tag"] for row in formula["formulas"]])
    for row in formula["formulas"]:
        first, last = row["display_lines"]
        check("literal_display", row["tag"], "\n".join(lines[first - 1:last]), row["exact_display_text"])
    covered = []
    for row in formula["continuous_main_groups"]:
        first, last = row["lines"]
        covered.extend(range(first, last + 1))
    check("literal_coverage", "continuous main lines exactly once", list(range(1, len(lines) + 1)), covered)
    check("literal_coverage", "continuous groups", 30, len(formula["continuous_main_groups"]))
    request = (AUTHOR / "complete-independent-review-request.md").read_text()
    check("literal_request", "complete request including header and ending", request, formula["complete_original_request_text"])
    original_requests = [line for line in request.splitlines() if line and line.split(".", 1)[0].isdigit()]
    check("literal_request", "all ten request texts", original_requests, [row["exact_request"] for row in formula["requests"]])
    coverage = load(REVIEW / "source-and-object-coverage.json")
    own_sources = load(AUTHOR / "source-register.json")["source_records"]
    own_map = {row["id"]: row for row in own_sources}
    source_joins = []
    for row in coverage["source_records"]:
        own = own_map[row["id"]]
        differences = delta(row["identity"], actual(row["path"]))
        same_path = row["path"] == own["absolute_path"]
        same_identity = row["identity"] == own["identity"]
        check("source_direct_join", row["id"], True, same_path and same_identity and not differences)
        source_joins.append({"id": row["id"], "path": row["path"], "identity_matches": not differences,
                             "same_own_author_source_path": same_path, "same_own_author_identity": same_identity,
                             "author_prior_full_read_claim": own["same_actor_prior_complete_body"],
                             "author_prior_scope": own["current_reread_scope"],
                             "reviewer_current_ranges": row["current_review_complete_displayed_ranges"],
                             "reading_identities_not_merged": True})
    check("source_counts", "same thirty source IDs", sorted(own_map),
          sorted(row["id"] for row in coverage["source_records"]))
    author_map = {**author_rows, str(author_path): actual(author_path)}
    object_joins = []
    for row in coverage["author_objects"]:
        path = row["path"]
        differences = delta(row["identity"], actual(path))
        in_author = path in author_map
        check("author_object_scope_join", path, True, in_author and not differences)
        object_joins.append({"index": row["index"], "path": path, "source_id": row.get("source_id"),
                             "category": row["category"], "identity_and_member_match": in_author and not differences})
    check("object_counts", "complete original object set including freeze", sorted(author_map),
          sorted(row["path"] for row in coverage["author_objects"]))
    result = {"actor": "/root/main_frontier_audit", "kind": "CMU author-response own direct metadata reception",
              "started_utc": start, "completed_utc": now(), "handed_review_identity": actual(review_path),
              "handed_main_identity": actual(REVIEW / "complete-independent-review.md"),
              "original_candidate_identity": actual(author_path), "original_main_identity": actual(AUTHOR / MAIN_NAME),
              "BPT_preceding_freeze_identity": actual(BPT), "review_direct_bindings": direct,
              "author_direct_member_joins": author_joins, "exact_received_copies": copies,
              "source_identity_and_reading_role_joins": source_joins, "author_object_scope_joins": object_joins,
              "checks": checks, "check_count": len(checks), "unique_direct_byte_paths": len(cache),
              "summary": {"review_bindings": len(direct), "review_files": len(observed_files),
                          "author_bound_joins": len(author_joins), "author_files": len(author_files),
                          "received_copies": len(copies), "sources": len(source_joins),
                          "author_objects_including_freeze": len(object_joins),
                          "literal_displays": len(formula["formulas"]),
                          "continuous_groups": len(formula["continuous_main_groups"]),
                          "request_groups": len(formula["requests"]),
                          "differences": sum(not row["match"] for row in checks)},
              "no_mathematical_evaluation": True, "received_helper_execution_import_source_adaptation": 0,
              "root_or_reviewer_checks_inherited": False,
              "old_transitive_binding_sets_rerun": False, "body_reading_not_inferred_from_hashing": True}
    write_new(BASE / "received-binding-verification.json", result)
    print(json.dumps({"completed_utc": result["completed_utc"], "summary": result["summary"],
                      "check_count": len(checks), "unique_direct_byte_paths": len(cache),
                      "differences": [row for row in checks if not row["match"]]}, ensure_ascii=False, indent=2))


def external_references():
    review_names = ["review-freeze.json", "complete-independent-review.md",
                    "formula-prose-request-coverage.json", "source-and-object-coverage.json",
                    "execution-and-contact.md", "final-readback.md", "failure-and-recovery.json",
                    "opening.json", "final-verification.json"]
    author_names = ["candidate-freeze.json", MAIN_NAME, "source-register.json",
                    "source-role-and-execution.md", "formation-and-retractions.md",
                    "complete-independent-review-request.md"]
    return [REVIEW / name for name in review_names] + [AUTHOR / name for name in author_names] + [BPT]


def freeze():
    path = BASE / "response-freeze.json"
    if path.exists():
        raise SystemExit("Response freeze already exists; no overwrite permitted.")
    for name in ("author-response.md", "author-decision.json", "reading-and-role-scope.md", "execution-and-contact.md", "final-readback.md"):
        if not (BASE / name).is_file():
            raise SystemExit("Missing completed response object: " + name)
    check = load(BASE / "received-binding-verification.json")
    if check["summary"]["differences"]:
        raise SystemExit("Unresolved direct reception differences.")
    decision = load(BASE / "author-decision.json")
    residents = sorted(item for item in BASE.rglob("*") if item.is_file())
    bindings = [{"path": str(item), "kind": "resident", **identity(item)} for item in residents]
    bindings += [{"path": str(item), "kind": "external immutable source identity", **identity(item)}
                 for item in external_references()]
    result = {"kind": "CMU immutable complete author response", "actor": "/root/main_frontier_audit",
              "frozen_utc": now(), "author_accepts_review_within_stated_scope": decision["accepts_review_within_stated_scope"],
              "author_mathematical_or_source_objections": decision["mathematical_or_source_objections"],
              "candidate_repairs": decision["candidate_repairs"],
              "additional_independent_votes": 0, "original_problem": "OPEN",
              "BPT_formation_finished_before_review_body_contact": True,
              "new_mathematical_programs": 0, "received_helper_execution_import_source_adaptation": 0,
              "remote_or_old_frozen_writes": 0, "freeze_excludes_itself": True,
              "bound_count": len(bindings), "resident_bound_count": len(residents),
              "external_bound_count": len(bindings) - len(residents),
              "resident_files_including_freeze": len(residents) + 1, "bound_objects": bindings}
    write_new(path, result)
    print(json.dumps({"freeze": {"path": str(path), **identity(path)},
                      "summary": {key: value for key, value in result.items() if key != "bound_objects"}},
                     ensure_ascii=False, indent=2))


def readback():
    path = BASE / "response-freeze.json"
    frozen = load(path)
    differences = []
    for row in frozen["bound_objects"]:
        found = delta(row, identity(row["path"]))
        if found:
            differences.append({"path": row["path"], "differences": found})
    expected = {row["path"] for row in frozen["bound_objects"] if row["kind"] == "resident"} | {str(path)}
    actual = {str(item) for item in BASE.rglob("*") if item.is_file()}
    if expected != actual:
        differences.append({"missing_files": sorted(expected - actual), "extra_files": sorted(actual - expected)})
    print(json.dumps({"readonly_checked_utc": now(), "freeze": identity(path),
                      "bound_count": len(frozen["bound_objects"]), "resident_files": len(actual),
                      "differences": differences, "writes": 0}, ensure_ascii=False, indent=2))
    if differences:
        raise SystemExit("Frozen response identity mismatch.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("show", "verify", "freeze", "readback"))
    parser.add_argument("--section", choices=("headers", "reviewer_sources", "author_objects", "own_prior_sources"),
                        default="headers")
    parser.add_argument("--first", type=int, default=1)
    parser.add_argument("--last", type=int, default=5)
    args = parser.parse_args()
    if args.mode == "show":
        show(args.section, args.first, args.last)
    else:
        {"verify": verify, "freeze": freeze, "readback": readback}[args.mode]()
