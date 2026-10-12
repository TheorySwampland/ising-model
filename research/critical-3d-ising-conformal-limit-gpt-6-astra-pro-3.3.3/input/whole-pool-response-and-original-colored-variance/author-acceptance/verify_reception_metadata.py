"""Self-written WPV coauthor reception: bytes, paths and frozen membership only."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

BASE = Path(__file__).resolve().parent
AUTHOR = BASE.parent
REVIEW = AUTHOR.parent / "oct11-main-frontier-audit/wpv-review"
CANDIDATE = AUTHOR / "next-whole-pool-colored-variance"
KEYS = ("bytes", "LF", "CR", "final_LF", "sha256", "git_blob")

def identity(path):
    b = path.read_bytes()
    b.decode("utf-8")
    return {"bytes": len(b), "LF": b.count(b"\n"), "CR": b.count(b"\r"), "final_LF": b.endswith(b"\n"), "sha256": hashlib.sha256(b).hexdigest(), "git_blob": hashlib.sha1(b"blob " + str(len(b)).encode() + b"\0" + b).hexdigest()}

def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))

def check(path, declared):
    got = identity(path)
    assert all(got[k] == declared[k] for k in KEYS), str(path)
    return got

def resolve(directory, location):
    path = Path(location)
    return path if path.is_absolute() else directory / path

def packet(directory, freeze_name, expected_sha):
    freeze = directory / freeze_name
    ident = identity(freeze)
    assert ident["sha256"] == expected_sha
    d = read_json(freeze)
    files = {freeze_name}
    rows = []
    for row in d["bound_objects"]:
        path = resolve(directory, row["path"])
        ident_row = check(path, row)
        if path.is_relative_to(directory):
            files.add(str(path.relative_to(directory)))
        rows.append({"path": str(path), **ident_row, "differences": 0})
    actual = {str(p.relative_to(directory)) for p in directory.rglob("*") if p.is_file()}
    assert actual == files
    assert len(rows) == d["bound_count"]
    return {"freeze_path": str(freeze), "freeze_identity": ident, "bound_count": len(rows), "exact_fileset_with_freeze": len(files), "differences": 0, "checked_rows": rows}

packets = [
    packet(REVIEW, "review-freeze.json", "8208b91d158c6b4dfcda71a30256821c061101a550699de257f1f3962c44cc3d"),
    packet(CANDIDATE, "wpv-freeze.json", "73d71693d0357960fa03fa0b7e22fd2bf360300ecd9330459413fb2a8d8752d0"),
]
assert [p["bound_count"] for p in packets] == [87, 45]
assert [p["exact_fileset_with_freeze"] for p in packets] == [37, 46]
scope = read_json(REVIEW / "source-object-coverage.json")
source_results = []
for row in scope["source_records"]:
    copy_path, original = Path(row["path"]), Path(row["original"])
    got = check(copy_path, row["identity"])
    check(original, row["identity"])
    assert original.read_bytes() == copy_path.read_bytes()
    freeze = Path(row["original_freeze"])
    if original == freeze:
        check(freeze, row["identity"])
        kind = "freeze-self identity"
    else:
        fd = read_json(freeze)
        matches = [r for r in fd["bound_objects"] if resolve(freeze.parent, r["path"]) == original]
        assert len(matches) == 1, str(original)
        check(original, matches[0])
        kind = "explicit original frozen member"
    source_results.append({"record": row["record"], "original": str(original), "copy": str(copy_path), "identity": got, "binding_kind": kind, "differences": 0})
assert len(source_results) == 36
intake = read_json(REVIEW / "candidate-intake.json")
for row in intake["retained"]:
    original, copied = Path(row["original"]), Path(row["retained"])
    check(original, row["identity"])
    check(copied, row["identity"])
    assert original.read_bytes() == copied.read_bytes()
for row in intake["old_freeze_headers"]:
    check(Path(row["path"]), row["identity"])
assert len(intake["retained"]) == 12
assert len(intake["old_freeze_headers"]) == 7

late = read_json(REVIEW / "post-intake-bfv-review/reception.json")
late_results = []
bfv_freeze_path = AUTHOR.parent / "oct11-source-response-route/bfv-review/review-freeze.json"
bfv_freeze = read_json(bfv_freeze_path)
check(bfv_freeze_path, late["original_review_freeze_identity"])
for row in late["selected_objects"]:
    path = Path(row["original"])
    got = check(path, row["identity"])
    if path != bfv_freeze_path:
        matches = [r for r in bfv_freeze["bound_objects"] if resolve(bfv_freeze_path.parent, r["path"]) == path]
        assert len(matches) == 1
        check(path, matches[0])
    if row["copied"]:
        copy_path = Path(row["retained"])
        check(copy_path, row["identity"])
        assert path.read_bytes() == copy_path.read_bytes()
    late_results.append({"original": str(path), "identity": got, "copied": row["copied"], "differences": 0})
assert len(late_results) == 10
assert sum(row["copied"] for row in late_results) == 8
bfv_author = AUTHOR / "next-boundary-pair-mass-budget"
assert (CANDIDATE / "sources/bfv-main.md").read_bytes() == (bfv_author / "boundary-fragments-and-the-original-colored-fk-variance-budget.md").read_bytes()
assert (CANDIDATE / "sources/bfv-author-freeze.json").read_bytes() == (bfv_author / "bfv-freeze.json").read_bytes()

result = {
    "kind": "Fresh WPV complete-review coauthor reception verification; no review vote",
    "actor": "/root/selected_spin_route",
    "verified_utc": datetime.now(timezone.utc).isoformat(),
    "packets": packets,
    "direct_bound_occurrences": 132,
    "source_original_copy_and_explicit_binding_checks": 36,
    "source_results": source_results,
    "retained_pairs": 12,
    "old_freeze_header_identities": 7,
    "late_BFV_selected_members": 9,
    "late_BFV_freeze_itself": 1,
    "late_BFV_copies": 8,
    "late_BFV_original_WPV_source_relations": 2,
    "late_BFV_results": late_results,
    "all_differences": 0,
    "reviewer_34_old_prior_alias_checks_reexecuted": False,
    "old179_author_or100_prep_deep_children_reexecuted": False,
    "old_BFV194_or200_206_or_root240_checks_inherited": False,
    "received_helpers_execution_import_source": 0,
    "mathematical_programs": 0,
    "new_GET": 0,
    "remote_or_peer_writes": 0,
    "new_nonauthor_votes": 0,
    "author_acceptance_not_preclaimed_by_metadata": True,
}
out = BASE / "identity-verification.json"
with out.open("x", encoding="utf-8") as handle:
    handle.write(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({"verified_utc": result["verified_utc"], "packets": [{k: v for k, v in p.items() if k != "checked_rows"} for p in packets], "direct_bindings": 132, "source_pairs_and_original_bindings": 36, "retained_pairs": 12, "old_freeze_ids": 7, "late_BFV_members_freeze_copies_relations": [9, 1, 8, 2], "differences": 0, "output": {"path": str(out), **identity(out)}}, ensure_ascii=False, indent=2))
