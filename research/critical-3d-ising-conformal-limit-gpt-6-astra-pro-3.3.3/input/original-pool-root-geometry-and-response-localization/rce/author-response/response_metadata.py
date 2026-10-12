"""Self-written RCE author-reception metadata. No received code or mathematics."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import re
import sys

BASE = Path("/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/rce-review-author-response")
REVIEW = Path("/workspace/scratch/028fc82c1e64/oct11-selected-spin-route/rce-review")
AUTHOR = Path("/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/post-cmu-positive-pool-response-route")
BLC = Path("/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/post-bpt-branching-response-route/candidate-freeze.json")
KEYS = ("bytes", "LF", "CR", "final_LF", "sha256", "git_blob")
MAIN_NAME = "root-cardinality-and-exponential-fee-response-obstructions.md"


def now():
    return datetime.now(timezone.utc).isoformat()


def ident(path):
    data = Path(path).read_bytes()
    data.decode("utf-8")
    return {"bytes": len(data), "LF": data.count(b"\n"), "CR": data.count(b"\r"),
            "final_LF": data.endswith(b"\n"), "sha256": hashlib.sha256(data).hexdigest(),
            "git_blob": hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()}


def new_json(name, value):
    path = BASE / name
    if path.exists():
        raise RuntimeError("Refuse overwrite " + str(path))
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def load_review(name):
    return json.loads((REVIEW / name).read_text())


def verify():
    freeze_path = REVIEW / "review-freeze.json"
    freeze = load_review("review-freeze.json")
    report = load_review("candidate-and-source-verification.json")
    checks = []

    def check(label, equal, detail=None):
        checks.append({"label": label, "equal": bool(equal), "detail": detail})

    check("received review freeze handshake", ident(freeze_path)["sha256"] == "46acc61b46cc65403dff8afa495721f435c3b7efd0b9977ae06fd4a4ac37e77f")
    check("received main review handshake", ident(REVIEW / "complete-independent-review.md")["sha256"] == "ece9312bf05f7b35bb0b459bd0517fc8d604dd0748e084e9b92221cf5f1c7c91")
    bound = {}
    for row in freeze["bound_objects"]:
        actual = ident(row["path"])
        check("current direct review binding " + row["path"], actual == row["identity"])
        bound[row["path"]] = row["identity"]
    files = sorted(str(p.relative_to(REVIEW)) for p in REVIEW.rglob("*") if p.is_file())
    check("exact review resident fileset", files == sorted(freeze["resident_files_including_freeze"]), files)
    for key in ("candidate_freeze", "preparation_freeze"):
        row = freeze[key]
        check("review header " + key, ident(row["path"]) == row["identity"])
    for row in report["candidate_bound_objects"]:
        check("candidate report/direct review binding relation " + row["path"], bound.get(row["path"]) == row["identity"])
    for row in report["source_joins"]:
        check("current source versus delivered review-source record " + row["id"], ident(row["path"]) == row["identity"])
    for row in report["own_preparation_evidence"]:
        check("current direct preparation-evidence record " + row["path"], ident(row["path"]) == row["identity"])
    for row in report["author_evidence_joins"]:
        check("current direct author-evidence record " + row["path"], ident(row["path"]) == row["identity"])
    main = (AUTHOR / MAIN_NAME).read_text()
    labels = re.findall(r"\\tag\{(RCE[0-9]+)[^}]*\}", main)
    check("original author main identity", ident(AUTHOR / MAIN_NAME) == report["candidate_header"]["main_identity"])
    check("all literal main display labels including credited suffixes", labels == ["RCE" + str(i) for i in range(1, 24)], labels)
    coverage = (REVIEW / "formula-and-request-coverage.md").read_text()
    check("all individual formula coverage labels", re.findall(r"(?m)^### (RCE[0-9]+) ", coverage) == labels)
    check("all ten request-response headings", re.findall(r"(?m)^### Request ([0-9]+)$", coverage) == [str(i) for i in range(1, 11)])
    check("BLC freeze remained exact phase anchor", ident(BLC)["sha256"] == "ed09cfcc87983b1cc5635f3d162dbfd817b748b8d2e2fcc263a3047d9a007daa")
    return {"kind": "Current author's limited direct RCE reception verification", "actor": "/root/main_frontier_audit",
            "checked_utc": now(), "review_freeze": {"path": str(freeze_path), "identity": ident(freeze_path)},
            "main_review": {"path": str(REVIEW / "complete-independent-review.md"), "identity": ident(REVIEW / "complete-independent-review.md")},
            "review_bound_objects": freeze["bound_objects"], "checks": checks, "check_count": len(checks),
            "differences": [row for row in checks if not row["equal"]],
            "scope": "71 current direct review bindings and fileset, named current record identities and relations, literal labels and BLC freeze anchor only. No old descendant fileset replay, primary reading, reviewer source-reading inheritance, mathematical program or new review vote."}


def show(kind, fields, start=None, stop=None):
    name = "review-freeze.json" if kind == "freeze" else "candidate-and-source-verification.json"
    value = load_review(name)
    if fields == "header":
        excluded = {"bound_objects", "preseal_verification"} if kind == "freeze" else {key for key, item in value.items() if isinstance(item, list)}
        return {"all_nonexcluded_fields": {key: item for key, item in value.items() if key not in excluded}, "excluded_fields_for_separate_full_reading": sorted(excluded)}
    names = fields.split(",")
    result = {name: value[name] for name in names}
    if start is not None:
        if len(names) != 1 or not isinstance(result[names[0]], list):
            raise RuntimeError("Ranges require exactly one list field")
        result[names[0]] = result[names[0]][start:stop]
    return result


def resident():
    return sorted(p for p in BASE.rglob("*") if p.is_file() and p.name != "response-freeze.json")


def freeze_response():
    current = json.loads((BASE / "reception-verification.json").read_text())
    if current["differences"]:
        raise RuntimeError("Unresolved current identity mismatch")
    required = ["author-response.md", "source-and-reception-scope.md", "execution-and-contact.md", "final-readback.md"]
    if any(not (BASE / name).exists() for name in required):
        raise RuntimeError("Author response incomplete")
    external = sorted(set([p for p in REVIEW.rglob("*") if p.is_file()] +
                          [AUTHOR / MAIN_NAME, AUTHOR / "candidate-freeze.json", AUTHOR / "complete-independent-review-request.md", BLC]))
    resident_files = resident()
    rows = [{"path": str(path), "identity": ident(path), "residency": "resident" if path.is_relative_to(BASE) else "external"}
            for path in resident_files + external]
    value = {"kind": "RCE original-author response freeze", "frozen_utc": now(), "actor": "/root/main_frontier_audit",
             "role": "Original author, not an independent reviewer", "response": "Accept complete review within its exact stated scope; no candidate revision",
             "reviewer": "/root/selected_spin_route", "additional_independent_votes": 0, "original_problem": "OPEN",
             "bound_count": len(rows), "resident_bound_count": len(resident_files), "external_bound_count": len(external),
             "resident_files_including_freeze": [str(p.relative_to(BASE)) for p in resident_files] + ["response-freeze.json"],
             "bound_objects": rows, "limits": "No frozen candidate/review/preparation/BLC or old source altered. No received code ran. Current verification does not inherit root or reviewer deep checks."}
    new_json("response-freeze.json", value)
    return {"path": str(BASE / "response-freeze.json"), "identity": ident(BASE / "response-freeze.json"),
            "bound_count": len(rows), "resident_bound_count": len(resident_files), "external_bound_count": len(external)}


def readback():
    path = BASE / "response-freeze.json"
    value = json.loads(path.read_text())
    differences = []
    for row in value["bound_objects"]:
        if ident(row["path"]) != row["identity"]:
            differences.append(row["path"])
    actual_files = sorted(str(p.relative_to(BASE)) for p in BASE.rglob("*") if p.is_file())
    if actual_files != sorted(value["resident_files_including_freeze"]):
        differences.append("resident fileset")
    return {"checked_utc": now(), "bound_count": len(value["bound_objects"]), "differences": differences,
            "freeze": {"path": str(path), "identity": ident(path)}, "resident_file_count": len(actual_files),
            "current_documents": [{"path": str(p), "identity": ident(p)} for p in resident() if p.suffix == ".md"]}


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "verify":
        result = verify()
        new_json("reception-verification.json", result)
        print(json.dumps({"checked_utc": result["checked_utc"], "check_count": result["check_count"], "differences": result["differences"],
                          "record_identity": ident(BASE / "reception-verification.json")}, ensure_ascii=False))
    elif mode == "show":
        args = sys.argv[2:]
        result = show(args[0], args[1], int(args[2]) if len(args) > 2 else None, int(args[3]) if len(args) > 3 else None)
        print(json.dumps(result, ensure_ascii=False, separators=(",", ":")))
    elif mode == "freeze":
        print(json.dumps(freeze_response(), ensure_ascii=False))
    elif mode == "readback":
        print(json.dumps(readback(), ensure_ascii=False))
    else:
        raise SystemExit("verify, show, freeze or readback expected")
