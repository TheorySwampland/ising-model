import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

BASE = Path("/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/bpt-review-author-response")
REVIEW = Path("/workspace/scratch/028fc82c1e64/oct11-source-response-route/bpt-review")
AUTHOR = Path("/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/post-rce-parity-connectivity-response-route")
MAIN = "bridge-conditioning-and-exponential-tails-of-original-path-roots.md"
RCE = Path("/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/rce-review-author-response/response-freeze.json")
BLC = Path("/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/post-bpt-branching-response-route/candidate-freeze.json")
KEYS = ("bytes", "LF", "CR", "final_LF", "sha256", "git_blob")
DOCUMENTS = {
    "freeze": REVIEW / "review-freeze.json",
    "scope": REVIEW / "source-and-object-scope.json",
    "prior": REVIEW / "prior-source-reading.json",
    "wrapper": REVIEW / "prior-projection-current-readback.json",
    "initial": REVIEW / "initial-candidate-reception.json",
    "verification": REVIEW / "direct-verification.json",
    "own": BASE / "reception-verification.json",
}


def now():
    return datetime.now(timezone.utc).isoformat()


def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def identity(path):
    data = Path(path).read_bytes()
    data.decode("utf-8")
    return {
        "bytes": len(data),
        "LF": data.count(b"\n"),
        "CR": data.count(b"\r"),
        "final_LF": data.endswith(b"\n"),
        "sha256": hashlib.sha256(data).hexdigest(),
        "git_blob": hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest(),
    }


def expected(row):
    value = row.get("identity", row)
    return {key: value[key] for key in KEYS}


def new_json(name, value):
    path = BASE / name
    with path.open("x", encoding="utf-8", newline="\n") as stream:
        stream.write(json.dumps(value, ensure_ascii=False, indent=2) + "\n")


def verify():
    freeze = read_json(DOCUMENTS["freeze"])
    scope = read_json(DOCUMENTS["scope"])
    prior = read_json(DOCUMENTS["prior"])
    initial = read_json(DOCUMENTS["initial"])
    old_scope = read_json(prior["scope_path"])
    author_manifest = read_json(AUTHOR / "candidate-freeze.json")
    checks = []

    def check(label, condition, detail=None):
        checks.append({"label": label, "equal": bool(condition), "detail": detail})

    for path, digest in (
        (DOCUMENTS["freeze"], "789b4d4b646ccaa6a278ebf555b45bb8db00b71137fb3cf83277c4d0d379ea60"),
        (REVIEW / "complete-independent-review.md", "d38b1d16e928283573e596a3c47dbbe1b8f62ca8b4ef71c991934ef5e8595336"),
        (AUTHOR / "candidate-freeze.json", "291e2a6740e7a19394c75d52cdd665e42bca3e0ebdcd169c3308a8069ab4db2c"),
        (AUTHOR / MAIN, "28d02076cbe0e32aaccfeef87c8d0be01bc3703fa4bc21dc804597b68b695b75"),
        (RCE, "c35ca80207734efc6e30f75f067b92ff07424ceaad9d3fa9533a3dd0133c2e18"),
        (BLC, "ed09cfcc87983b1cc5635f3d162dbfd817b748b8d2e2fcc263a3047d9a007daa"),
    ):
        check("exact handoff or phase anchor " + str(path), identity(path)["sha256"] == digest)

    for row in freeze["bound_objects"]:
        check("current direct review binding " + row["path"], identity(row["path"]) == expected(row))
    actual_files = sorted(str(path) for path in REVIEW.rglob("*") if path.is_file())
    declared_files = sorted(
        [row["path"] for row in freeze["bound_objects"] if Path(row["path"]).is_relative_to(REVIEW)]
        + [str(DOCUMENTS["freeze"])]
    )
    check("exact received review fileset", actual_files == declared_files, actual_files)
    check("87 review bindings and 45 resident files", len(freeze["bound_objects"]) == 87 and len(actual_files) == 45)

    for row in author_manifest["bound_objects"]:
        check("current original candidate binding " + row["path"], identity(row["path"]) == expected(row))
    check("39 original candidate bindings", len(author_manifest["bound_objects"]) == 39)
    for row in initial["copies"]:
        check(
            "received copy joins original " + row["copy_path"],
            identity(row["copy_path"]) == identity(row["original_path"]) == expected(row),
        )
    check("30 received author copies", len(initial["copies"]) == 30)

    for label, row in (
        ("scope author manifest", scope["author_manifest"]),
        ("scope preparation manifest", scope["prior_preparation_freeze"]),
        ("prior preparation manifest", prior["prior_freeze"]),
    ):
        check(label, identity(row["path"]) == expected(row))
    check("direct old source-scope identity", identity(prior["scope_path"]) == prior["scope_identity"])
    check("current source-scope identity agreement", scope["prior_scope_identity"] == prior["scope_identity"])

    for row in scope["objects"]:
        check("current covered direct object " + row["path"], identity(row["path"]) == expected(row))
    check("all 40 directly covered objects", len(scope["objects"]) == 40)

    prior_by_id = {row["id"]: row for row in prior["records"]}
    for row in scope["source_records"]:
        item = prior_by_id[row["id"]]
        exact = item["exact_own_record"]
        old_item = old_scope["records"][item["own_record_index_zero_based"]]
        check("exact reviewer prior record " + row["id"], exact == old_item)
        check(
            "current 20-source connection " + row["id"],
            row["original_path"] == exact["original_path"]
            and expected(row) == expected(exact) == identity(row["original_path"])
            and row["exact_prior_record_index_zero_based"] == item["own_record_index_zero_based"]
            and row["exact_prior_record_canonical_sha256"] == item["canonical_sha256"]
            and row["complete_personal_body_scope"] == exact["complete_personal_body_scope"],
        )
    check("all 20 prior and current source records", len(prior_by_id) == len(scope["source_records"]) == 20)

    main = (AUTHOR / MAIN).read_text(encoding="utf-8")
    labels = re.findall(r"\\tag\{(BPT\d+)(?:,[^}]*)?\}", main)
    required = ["BPT" + str(index) for index in range(1, 30)]
    check("29 exact formula tags including credits", labels == required, labels)
    coverage = (REVIEW / "formula-and-request-coverage.md").read_text(encoding="utf-8")
    check("29 individually covered displays", all("| " + label + " |" in coverage for label in required))
    request = (AUTHOR / "complete-independent-review-request.md").read_text(encoding="utf-8")
    check("ten complete original request headings", re.findall(r"^## (\d+)\.", request, re.M) == [str(i) for i in range(1, 11)])
    return {
        "actor": "/root/main_frontier_audit",
        "kind": "BPT author's current limited reception verification",
        "checked_utc": now(),
        "role": "Original author; zero additional independent votes",
        "review_freeze": {"path": str(DOCUMENTS["freeze"]), "identity": identity(DOCUMENTS["freeze"])},
        "review_bound_objects": freeze["bound_objects"],
        "checks": checks,
        "check_count": len(checks),
        "differences": [row for row in checks if not row["equal"]],
        "scope": "Current direct review/candidate/copy identities, 40 object and 20 exact personal-record connections, literal text labels and frozen phase anchors only. No old descendant guards, inherited body reading, mathematical program or received-helper execution.",
    }


def show(label, field, start=None, stop=None):
    data = read_json(DOCUMENTS[label])
    if field == "header":
        return {key: value for key, value in data.items() if not isinstance(value, list)}
    result = {key: data[key] for key in field.split(",")}
    if start is not None:
        if len(result) != 1:
            raise ValueError("Slice exactly one list field")
        key = next(iter(result))
        result[key] = result[key][start:stop]
    return result


def resident_files():
    return sorted(path for path in BASE.rglob("*") if path.is_file() and path.name != "response-freeze.json")


def freeze_response():
    verified = read_json(BASE / "reception-verification.json")
    if verified["differences"]:
        raise ValueError("Reception differences unresolved")
    for name in ("author-response.md", "source-and-reception-scope.md", "execution-and-contact.md", "final-readback.md"):
        if not (BASE / name).is_file():
            raise ValueError("Missing final response object: " + name)
    external = sorted(set(
        [path for path in REVIEW.iterdir() if path.is_file()]
        + [AUTHOR / MAIN, AUTHOR / "candidate-freeze.json", AUTHOR / "complete-independent-review-request.md",
           AUTHOR / "analytical-selfcheck.md", RCE, BLC]
    ))
    local = resident_files()
    rows = [{"path": str(path), "identity": identity(path),
             "residency": "resident" if path.is_relative_to(BASE) else "external"} for path in local + external]
    value = {
        "kind": "BPT original-author response freeze",
        "actor": "/root/main_frontier_audit",
        "frozen_utc": now(),
        "response": "Accept complete review within its original stated scope; no candidate revision",
        "reviewer": "/root/source_response_route",
        "additional_independent_votes": 0,
        "original_problem": "OPEN",
        "bound_count": len(rows),
        "resident_bound_count": len(local),
        "external_bound_count": len(external),
        "resident_files_including_freeze": [str(path.relative_to(BASE)) for path in local] + ["response-freeze.json"],
        "bound_objects": rows,
        "scope": "No original candidate, received review, old source or prior phase was modified. Helpers from others remain inert. Source and execution scopes are not inherited across actors.",
    }
    new_json("response-freeze.json", value)
    return {"path": str(BASE / "response-freeze.json"), "identity": identity(BASE / "response-freeze.json"),
            "bound_count": len(rows), "resident_bound_count": len(local), "external_bound_count": len(external)}


def readback():
    path = BASE / "response-freeze.json"
    frozen = read_json(path)
    differences = [row["path"] for row in frozen["bound_objects"] if identity(row["path"]) != expected(row)]
    actual = sorted(str(item.relative_to(BASE)) for item in BASE.rglob("*") if item.is_file())
    if actual != sorted(frozen["resident_files_including_freeze"]):
        differences.append("response resident fileset")
    return {
        "checked_utc": now(), "bound_count": len(frozen["bound_objects"]), "resident_file_count": len(actual),
        "differences": differences, "freeze": {"path": str(path), "identity": identity(path)},
        "documents": [{"path": str(item), "identity": identity(item)} for item in resident_files() if item.suffix == ".md"],
    }


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "verify":
        result = verify()
        new_json("reception-verification.json", result)
        print(json.dumps({"checked_utc": result["checked_utc"], "check_count": result["check_count"],
                          "differences": result["differences"], "identity": identity(BASE / "reception-verification.json")}))
    elif mode == "show":
        args = sys.argv[2:]
        print(json.dumps(show(args[0], args[1], int(args[2]) if len(args) > 2 else None,
                              int(args[3]) if len(args) > 3 else None), ensure_ascii=False, separators=(",", ":")))
    elif mode == "freeze":
        print(json.dumps(freeze_response()))
    elif mode == "readback":
        print(json.dumps(readback()))
    else:
        raise ValueError("Expected verify, show, freeze or readback")
