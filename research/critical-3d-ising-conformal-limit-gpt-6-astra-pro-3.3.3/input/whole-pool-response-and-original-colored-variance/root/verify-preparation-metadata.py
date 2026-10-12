"""Root-owned byte/JSON/path verification; no mathematical computations."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

ROOT = Path("/workspace/scratch/028fc82c1e64")
PREP = ROOT / "oct11-main-frontier-audit/wpv-review-preparation"
AUTHOR = ROOT / "oct11-selected-spin-route/next-boundary-pair-mass-budget"
OUT = ROOT / "oct11-root-continuation/wpv-root-intake/root-preparation-verification.json"
KEYS = ("bytes", "LF", "CR", "final_LF", "sha256", "git_blob")
START = datetime.now(timezone.utc).isoformat()

def identity(path):
    b = Path(path).read_bytes()
    b.decode("utf-8")
    return {
        "bytes": len(b), "LF": b.count(b"\n"), "CR": b.count(b"\r"),
        "final_LF": b.endswith(b"\n"), "sha256": hashlib.sha256(b).hexdigest(),
        "git_blob": hashlib.sha1(b"blob " + str(len(b)).encode() + b"\0" + b).hexdigest()
    }

def readj(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))

def ident_from(row):
    return row.get("identity", row)

def check(path, expected):
    actual = identity(path)
    assert all(actual[k] == expected[k] for k in KEYS), ("identity mismatch", str(path))
    return {"path": str(Path(path).resolve()), "identity": actual, "differences": 0}

def bound_rows(j):
    keys = [k for k, v in j.items() if isinstance(v, list) and v
            and all(isinstance(r, dict) and "path" in r
                    and all(q in ident_from(r) for q in KEYS) for r in v)]
    for preferred in ("bound_objects", "bound_files", "files", "objects"):
        if preferred in keys:
            return j[preferred]
    assert len(keys) == 1, ("ambiguous bound schema", keys)
    return j[keys[0]]

def resolved(freeze, row):
    p = Path(row["path"])
    return p.resolve() if p.is_absolute() else (Path(freeze).parent / p).resolve()

def verify_freeze(freeze, expected_count, resident_count):
    freeze = Path(freeze).resolve()
    rows = bound_rows(readj(freeze))
    assert len(rows) == expected_count
    actual = [check(resolved(freeze, r), ident_from(r)) for r in rows]
    resident = {str(resolved(freeze, r)) for r in rows
                if resolved(freeze, r).is_relative_to(freeze.parent)}
    resident.add(str(freeze))
    fileset = {str(p.resolve()) for p in freeze.parent.rglob("*") if p.is_file()}
    assert fileset == resident and len(fileset) == resident_count, ("fileset mismatch", str(freeze))
    return {"freeze": str(freeze), "freeze_identity": identity(freeze),
            "bound_checked": len(rows), "resident_files_with_freeze": len(fileset),
            "bindings": actual, "differences": 0}

def relation(path, freeze, expected):
    p, f = Path(path).resolve(), Path(freeze).resolve()
    check(p, expected)
    if p == f:
        return {"path": str(p), "freeze": str(f), "kind": "freeze itself; no self-bound claim", "differences": 0}
    matches = [r for r in bound_rows(readj(f)) if resolved(f, r) == p]
    assert len(matches) == 1, ("missing or duplicate explicit row", str(p), str(f))
    assert all(ident_from(matches[0])[k] == expected[k] for k in KEYS)
    return {"path": str(p), "freeze": str(f), "kind": "explicit original bound row", "differences": 0}

assert not OUT.exists(), "Refuse to overwrite an earlier reception record"
prep_freeze = PREP / "freeze.json"
assert identity(prep_freeze)["sha256"] == "2b9fcb31fa48e48b586f85e05b1a47765aede9de12e6746a7c5345e5d0e48500"
prep = verify_freeze(prep_freeze, 100, 22)
author = verify_freeze(AUTHOR / "bfv-freeze.json", 46, 47)
coverage = readj(PREP / "source-reading-coverage.json")
intake = readj(PREP / "source-intake.json")
verification = readj(PREP / "prefreeze-verification.json")
external = readj(PREP / "external-source-bindings.json")
sources = []
for r in coverage["BFV_source_records"]:
    check(r["path"], r["identity"])
    check(r["origin"], r["identity"])
    sources.append(relation(r["origin"], r["original_freeze"], r["identity"]))
assert len(sources) == 37
retained = []
for r in intake["retained_top"]:
    check(r["original"], r["identity"])
    retained.append(check(r["retained"], r["identity"]))
assert len(retained) == 10
old_headers = [check(r["path"], r["identity"]) for r in intake["old_freeze_header_identities_checked"]]
assert len(old_headers) == 8
external_checks = [check(r["path"], r["identity"]) for r in external["objects"]]
assert len(external_checks) == 79
prior_by_path = {r["path"]: r for r in coverage["own_frozen_evidence"]}
evidence_relations = [relation(r["path"], r["old_freeze"], prior_by_path[r["path"]]["identity"])
                      for r in verification["own25_evidence_checks"]]
assert len(evidence_relations) == 25
out = {
    "kind": "Root actual WPV candidate-before-reading preparation intake verification",
    "actor": "/root", "started_utc": START,
    "completed_utc": datetime.now(timezone.utc).isoformat(),
    "preparation": prep, "BFV_author": author,
    "source_origin_copy_original_binding_checks": sources,
    "retained_top_checks": retained, "old_freeze_header_checks": old_headers,
    "external_reference_checks": external_checks,
    "prior_personal_evidence_relations": evidence_relations,
    "direct_current_freeze_binding_count": 146,
    "all_identity_and_fileset_differences": 0,
    "old314_BCR88_prep89_RPF62_all_child_sets_reexecuted": False,
    "metadata_not_mathematics": True, "received_helper_execution_import_source": 0,
    "new_review_votes": 0, "root_WPV_role": "coauthor; no independent vote",
    "new_repository_GET_by_this_program": 0, "remote_mutations": 0,
    "original_problem": "OPEN"
}
OUT.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps({"output": str(OUT), "identity": identity(OUT),
                  "direct_bindings": 146, "prep_fileset": 22, "BFV_fileset": 47,
                  "source_pairs_and_relations": 37, "retained": 10,
                  "old_freeze_headers": 8, "external": 79, "prior_relations": 25,
                  "differences": 0}, ensure_ascii=False))
