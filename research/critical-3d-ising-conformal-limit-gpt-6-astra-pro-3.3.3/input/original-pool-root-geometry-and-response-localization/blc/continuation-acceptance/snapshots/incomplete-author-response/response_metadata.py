import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

BASE = Path("/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/blc-review-author-response")
REVIEW = Path("/workspace/scratch/028fc82c1e64/oct11-selected-spin-route/blc-review")
AUTHOR = Path("/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/post-bpt-branching-response-route")
PREP = Path("/workspace/scratch/028fc82c1e64/oct11-selected-spin-route/branching-review-preparation")
BPT = Path("/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/bpt-review-author-response/response-freeze.json")
RCE = Path("/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/rce-review-author-response/response-freeze.json")
MAIN = "local-plaquette-abundance-and-the-original-pool-response.md"
KEYS = ("bytes", "LF", "CR", "final_LF", "sha256", "git_blob")
DOCUMENTS = {
    "freeze": REVIEW / "review-freeze.json",
    "verification": REVIEW / "candidate-and-source-verification.json",
    "author": AUTHOR / "candidate-freeze.json",
    "register": AUTHOR / "source-reading-register.json",
    "prep": PREP / "source-and-personal-verification.json",
    "prep_freeze": PREP / "preparation-freeze.json",
    "own": BASE / "reception-verification.json",
}


def now():
    return datetime.now(timezone.utc).isoformat()


def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def identity(path):
    raw = Path(path).read_bytes()
    raw.decode("utf-8")
    return {
        "bytes": len(raw), "LF": raw.count(b"\n"), "CR": raw.count(b"\r"),
        "final_LF": raw.endswith(b"\n"), "sha256": hashlib.sha256(raw).hexdigest(),
        "git_blob": hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest(),
    }


def row_path(row):
    if "path" in row:
        return row["path"]
    if "absolute_path" in row:
        return row["absolute_path"]
    return row["identity"]["absolute_path"]


def row_identity(row):
    data = row.get("identity", row)
    return {key: data[key] for key in KEYS}


def bound_rows(value):
    if "bound_objects" in value:
        return value["bound_objects"]
    return value["bindings"]


def normalized_rows(rows):
    return {row_path(row): row_identity(row) for row in rows}


def canonical_hash(value):
    data = json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()
    return hashlib.sha256(data).hexdigest()


def new_json(name, value):
    with (BASE / name).open("x", encoding="utf-8", newline="\n") as stream:
        stream.write(json.dumps(value, ensure_ascii=False, indent=2) + "\n")


def verify():
    review = read_json(DOCUMENTS["freeze"])
    evidence = read_json(DOCUMENTS["verification"])
    author = read_json(DOCUMENTS["author"])
    register = read_json(DOCUMENTS["register"])
    prep_freeze = read_json(DOCUMENTS["prep_freeze"])
    prep = read_json(DOCUMENTS["prep"])
    checks = []

    def check(label, condition, detail=None):
        checks.append({"label": label, "equal": bool(condition), "detail": detail})

    for path, digest in (
        (DOCUMENTS["freeze"], "d651d458e140e627ba652aa26e41e22e6fb3d11998d19ecdb426c4a9eded27c5"),
        (REVIEW / "complete-independent-review.md", "3684d4aab29d3d6448a7b6c1b50594e408dec0e0ce7869c058c3f6943ed0244a"),
        (DOCUMENTS["author"], "ed09cfcc87983b1cc5635f3d162dbfd817b748b8d2e2fcc263a3047d9a007daa"),
        (AUTHOR / MAIN, "db063f9ce5fbc0d0134ffdde37240fef8272bc5f993780e86fa416a17f5f48e8"),
        (BPT, "1f8b4b3bc3c09fc608d84866fbde87c46d6062165fc7de61b90c388a044a95d5"),
        (RCE, "c35ca80207734efc6e30f75f067b92ff07424ceaad9d3fa9533a3dd0133c2e18"),
    ):
        check("formal handoff or phase anchor " + str(path), identity(path)["sha256"] == digest)

    review_rows = bound_rows(review)
    for row in review_rows:
        check("current review binding " + row_path(row), identity(row_path(row)) == row_identity(row))
    actual_review_files = sorted(str(path) for path in REVIEW.rglob("*") if path.is_file())
    declared_review_files = sorted(
        [row_path(row) for row in review_rows if Path(row_path(row)).is_relative_to(REVIEW)]
        + [str(DOCUMENTS["freeze"])]
    )
    check("exact review fileset", actual_review_files == declared_review_files)
    check("85 review bindings and 10 files", len(review_rows) == 85 and len(actual_review_files) == 10)

    author_rows = bound_rows(author)
    for row in author_rows:
        check("current author binding " + row_path(row), identity(row_path(row)) == row_identity(row))
    author_files = sorted(str(path.relative_to(AUTHOR)) for path in AUTHOR.rglob("*") if path.is_file())
    check("exact author fileset", author_files == sorted(author["resident_relative_paths_excluding_freeze"] + ["candidate-freeze.json"]))
    check("52 author bindings and 30 files", len(author_rows) == 52 and len(author_files) == 30)
    check("reviewer's author projection is exact", normalized_rows(evidence["author_bound"]) == normalized_rows(author_rows))
    check("reviewer's preparation projection is exact", normalized_rows(evidence["preparation_bound"]) == normalized_rows(bound_rows(prep_freeze)))
    check("reviewer's candidate identity", identity(evidence["candidate_freeze"]["path"]) == row_identity(evidence["candidate_freeze"]))
    check("reviewer's preparation identity", identity(evidence["own_preparation_freeze"]["path"]) == row_identity(evidence["own_preparation_freeze"]))

    author_sources = {row["id"]: (index, row) for index, row in enumerate(register["sources"])}
    prep_sources = {row["id"]: (index, row) for index, row in enumerate(prep["source_objects"])}
    current_sources = evidence["source_objects"]
    check("all three source ID sets", set(author_sources) == set(prep_sources) == {row["id"] for row in current_sources})
    check("21 exact source records", len(current_sources) == len(author_sources) == len(prep_sources) == 21)
    source_connections = []
    for index, row in enumerate(current_sources):
        source_id = row["id"]
        author_index, author_row = author_sources[source_id]
        prep_index, prep_row = prep_sources[source_id]
        direct_equal = (
            row_path(row) == row_path(author_row) == row_path(prep_row)
            and identity(row_path(row)) == row_identity(row) == row_identity(author_row) == row_identity(prep_row)
        )
        projection_equal = (
            row["own_preparation_record"] == str(DOCUMENTS["prep"])
            and row["own_preparation_reading"] == prep_row["current_reading"]
            and row["own_preparation_personal_reuse"] == prep_row["personal_reuse"]
            and row["source_locator_provenance"] == prep_row["locator_provenance"]
        )
        check("source original/author/reviewer/preparation identity " + source_id, direct_equal)
        check("source exact prior semantic projection " + source_id, projection_equal)
        source_connections.append({
            "id": source_id, "original_path": row_path(row), "identity": row_identity(row),
            "author_register_index_zero_based": author_index, "author_register_record_sha256": canonical_hash(author_row),
            "reviewer_current_record_index_zero_based": index, "reviewer_current_record_sha256": canonical_hash(row),
            "reviewer_preparation_index_zero_based": prep_index, "reviewer_preparation_record_sha256": canonical_hash(prep_row),
            "direct_identity_equal": direct_equal, "exact_prior_projection_equal": projection_equal,
            "no_reading_or_vote_inheritance": True,
        })

    context = AUTHOR / "peer338-context"
    commit = read_json(context / "peer338-fixed-commit.json")
    trees = {name: read_json(context / ("peer338-" + name + "-tree.json")) for name in ("root", "research", "unit", "work", "msg")}
    check("captured fixed commit", commit["sha"] == "a55f101d6bedfb2343391a50de0b8e6659af19f8")
    check("captured commit/root tree link", commit["tree"]["sha"] == trees["root"]["sha"])
    tree_links = []
    for parent, child in (("root", "research"), ("research", "unit"), ("unit", "work"), ("unit", "msg")):
        matches = [row for row in trees[parent]["tree"] if row["type"] == "tree" and row["sha"] == trees[child]["sha"]]
        check("captured tree link " + parent + "/" + child, len(matches) == 1 and not trees[parent].get("truncated", False))
        tree_links.append({"parent": parent, "child": child, "matching_rows": matches, "child_tree_sha": trees[child]["sha"]})
    for row in evidence["captured_selected_leaves"]:
        matches = [item for item in trees[row["tree"]]["tree"] if item["path"] == row["path"]]
        valid = (
            len(matches) == 1 and matches[0] == row["selected_tree_row"]
            and identity(row["local"]) == row_identity(row)
            and matches[0]["sha"] == row_identity(row)["git_blob"]
            and matches[0]["size"] == row_identity(row)["bytes"]
        )
        check("captured exact Markdown leaf " + row["path"], valid)
    check("five captured Markdown leaves", len(evidence["captured_selected_leaves"]) == 5)

    main_text = (AUTHOR / MAIN).read_text(encoding="utf-8")
    labels = re.findall(r"\\tag\{(BLC\d+)(?:,[^}]*)?\}", main_text)
    check("thirty exact main labels", labels == ["BLC" + str(i) for i in range(1, 31)])
    coverage = (REVIEW / "formula-body-request-coverage.md").read_text(encoding="utf-8")
    check("thirty display coverage headings", re.findall(r"^## (BLC\d+)$", coverage, re.M) == labels)
    request = (AUTHOR / "complete-independent-review-request.md").read_text(encoding="utf-8")
    check("ten original request groups", re.findall(r"^(\d+)\. \*\*", request, re.M) == [str(i) for i in range(1, 11)])
    return {
        "kind": "BLC original-author current limited reception verification",
        "actor": "/root/main_frontier_audit", "checked_utc": now(), "additional_review_votes": 0,
        "review_freeze": {"path": str(DOCUMENTS["freeze"]), "identity": identity(DOCUMENTS["freeze"])},
        "candidate_freeze": {"path": str(DOCUMENTS["author"]), "identity": identity(DOCUMENTS["author"])},
        "reviewer_preparation": {"freeze_path": str(DOCUMENTS["prep_freeze"]), "freeze_identity": identity(DOCUMENTS["prep_freeze"]),
                                 "source_record_path": str(DOCUMENTS["prep"]), "source_record_identity": identity(DOCUMENTS["prep"])},
        "direct_review_bindings": len(review_rows), "review_resident_file_count": len(actual_review_files),
        "direct_author_bindings": len(author_rows), "author_resident_file_count": len(author_files),
        "source_connections": source_connections, "captured_tree_links": tree_links,
        "checks": checks, "check_count": len(checks), "differences": [row for row in checks if not row["equal"]],
        "scope": "Direct received-review and author byte identities, exact projected source links, selected captured leaves and text labels only. No inherited reading, old recursive guards, received-helper execution or mathematical program.",
    }


def show(label, fields, start=None, stop=None):
    value = read_json(DOCUMENTS[label])
    if fields == "structure":
        return {key: {"type": type(item).__name__, "count": len(item) if isinstance(item, (list, dict)) else None} for key, item in value.items()}
    if fields == "header":
        return {key: item for key, item in value.items() if not isinstance(item, list)}
    selected = {key: value[key] for key in fields.split(",")}
    if start is not None:
        if len(selected) != 1:
            raise ValueError("Slice exactly one field")
        key = next(iter(selected))
        selected[key] = selected[key][start:stop]
    return selected


def current_files():
    return sorted(path for path in BASE.rglob("*") if path.is_file() and path.name != "response-freeze.json")


def freeze_response(decision):
    if decision not in ("accept-within-stated-scope", "author-objections-recorded"):
        raise ValueError("Explicit completed author judgment required")
    verification = read_json(DOCUMENTS["own"])
    if verification["differences"]:
        raise ValueError("Unresolved reception differences")
    for name in ("author-response.md", "source-and-reception-scope.md", "execution-and-contact.md", "final-readback.md"):
        if not (BASE / name).is_file():
            raise ValueError("Missing response document: " + name)
    external = sorted(set(
        [path for path in REVIEW.iterdir() if path.is_file()]
        + [AUTHOR / name for name in (MAIN, "candidate-freeze.json", "complete-independent-review-request.md",
           "analytic-selfcheck.md", "source-reading-register.json", "source-reading-and-contributions.md",
           "execution-and-failure-notes.md", "analytic-formation-checkpoint.md")]
        + [BPT, RCE]
    ))
    resident = current_files()
    records = [{"path": str(path), "identity": identity(path), "residency": "resident" if path.is_relative_to(BASE) else "external"}
               for path in resident + external]
    value = {
        "kind": "BLC original-author response freeze", "actor": "/root/main_frontier_audit", "frozen_utc": now(),
        "author_decision": decision, "reviewer": "/root/selected_spin_route", "additional_independent_votes": 0,
        "original_problem": "OPEN", "bound_count": len(records), "resident_bound_count": len(resident),
        "external_bound_count": len(external),
        "resident_files_including_freeze": [str(path.relative_to(BASE)) for path in resident] + ["response-freeze.json"],
        "bound_objects": records,
        "scope": "Original candidate/review/source and earlier phases unchanged. Personal reading and execution are explicitly separated. No received helper or mathematical program was executed.",
    }
    new_json("response-freeze.json", value)
    return {"freeze": {"path": str(BASE / "response-freeze.json"), "identity": identity(BASE / "response-freeze.json")},
            "bound_count": len(records), "resident_bound_count": len(resident), "external_bound_count": len(external)}


def readback():
    path = BASE / "response-freeze.json"
    value = read_json(path)
    differences = [row_path(row) for row in value["bound_objects"] if identity(row_path(row)) != row_identity(row)]
    actual_files = sorted(str(item.relative_to(BASE)) for item in BASE.rglob("*") if item.is_file())
    if actual_files != sorted(value["resident_files_including_freeze"]):
        differences.append("resident fileset")
    return {"checked_utc": now(), "bound_count": len(value["bound_objects"]), "resident_file_count": len(actual_files),
            "differences": differences, "freeze": {"path": str(path), "identity": identity(path)},
            "documents": [{"path": str(item), "identity": identity(item)} for item in current_files() if item.suffix == ".md"]}


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "show":
        args = sys.argv[2:]
        result = show(args[0], args[1], int(args[2]) if len(args) > 2 else None, int(args[3]) if len(args) > 3 else None)
        print(json.dumps(result, ensure_ascii=False, separators=(",", ":")))
    elif mode == "verify":
        result = verify()
        new_json("reception-verification.json", result)
        print(json.dumps({"checked_utc": result["checked_utc"], "check_count": result["check_count"],
                          "differences": result["differences"], "identity": identity(DOCUMENTS["own"])}))
    elif mode == "freeze":
        print(json.dumps(freeze_response(sys.argv[2])))
    elif mode == "readback":
        print(json.dumps(readback()))
    else:
        raise ValueError("Use show, verify, freeze or readback")
