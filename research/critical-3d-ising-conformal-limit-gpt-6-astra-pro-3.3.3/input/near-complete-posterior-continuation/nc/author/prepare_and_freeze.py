"""NC provenance only: exact local copies, identity binding, immutable final freeze."""
from pathlib import Path
import hashlib
import json
from datetime import datetime, timezone

BASE = Path("/workspace/scratch/028fc82c1e64")
OUT = BASE / "near-complete-hessian-followup"
REF = "9d7a97e419f894315d7f5bdb63cc441cda47dfc8"
TREE = "9658c00a29cbe8fb988defb3e9c86efb1c2a1e2e"
PREFIX = "research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/"

def identity(data):
    return {
        "bytes": len(data), "LF": data.count(b"\n"), "CR": data.count(b"\r"),
        "sha256": hashlib.sha256(data).hexdigest(),
        "git_blob": hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest(),
    }

def put(relative, data):
    path = OUT / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        assert path.read_bytes() == data, f"Existing new-packet path differs: {relative}"
    else:
        path.write_bytes(data)

def as_json(obj):
    return (json.dumps(obj, ensure_ascii=False, indent=2) + "\n").encode()

assert not (OUT / "freeze.json").exists(), "Already frozen; do not rerun over frozen packet"
snapshot = json.loads((BASE / "posterior-strength-preparation-parent.json").read_text())
assert snapshot["head"] == REF and snapshot["commit"]["sha"] == REF
assert snapshot["commit"]["tree"]["sha"] == TREE and snapshot["tree"]["sha"] == TREE
tree_entries = {x["path"]: x for x in snapshot["tree"]["tree"]}
old = BASE / "own106-107-posterior-intake/sources/work"
spec = [
    ("IFP", old / "innovation-flow-poincare-and-centered-source-variance.md", "fresh_full", None),
    ("IFP-review", old / "review-innovation-flow-poincare-and-centered-source-variance.md", "fresh_full", None),
    ("WTC", old / "source-tail-posterior-tensors-in-partial-windows.md", "fresh_full", None),
    ("WTC-review", old / "review-source-tail-posterior-tensors-in-partial-windows.md", "fresh_full", None),
    ("AH", BASE / "posterior-hessian-continuation/all-strength-raw-hessian-via-innovations.md", "fresh_full", None),
    ("AH-review", BASE / "posterior-hessian-continuation-review/review-all-strength-raw-hessian-via-innovations.md", "retained_full", None),
    ("PAT", BASE / "posterior-hessian-continuation/sources/PAT.md", "fresh_full", None),
    ("PAT-review", BASE / "posterior-hessian-continuation/sources/PAT-review.md", "retained_full", None),
    ("WS", BASE / "all-strength-even-followup/sources/WS.md", "fresh_full", None),
    ("WS-review", BASE / "all-strength-even-followup/sources/WS-review.md", "retained_full", None),
    ("AE", BASE / "all-strength-even-followup/all-strength-even-quadratic-prediction.md", "fresh_full", None),
    ("AE-review", BASE / "all-strength-even-continuation-review/review-all-strength-even-quadratic-prediction.md", "fresh_full", None),
    ("UT", BASE / "all-strength-even-followup/sources/UT.md", "fresh_selected", [[1, 65]]),
    ("SQ", BASE / "mixed-field-followup/sources/SQ.md", "fresh_selected", [[108, 155]]),
]
expected = {
    "IFP": "4fbe96bc9e137d058ed846ba102dbbdb9a2b87fc022aee203594513779c1f128",
    "IFP-review": "1e5b644450e392558a497ba14380e84a1f8a95d3f53bfe2c5e658bfcf1bacfd5",
    "WTC": "c11d36a21448c5e5eb0ac1cae7ca120daf0666bd36d631aa3b43a690bb395c6f",
    "WTC-review": "58b272b3e97e17dac95f994f3608657b5a885ff6ac2f777a802f59320ed06092",
    "AH": "477b8c99a1fd291dcf8ce47311d298c621587ac685204bcb4b134bfce04e231e",
    "AH-review": "17d1319623eb1c9c2302475b8b2c3fcb1cca3737cdd4edd491dc9bdd8b073e7b",
    "PAT": "2bcef9e5eb2b63e111bb9baa602de86ac69db05c0c228ab5c81aa9ea6a9fc535",
    "PAT-review": "bbf0a0690e3534f1b88ce795af2a633c10c83ca46e0198e185c3a1856bdec969",
    "WS": "0fbd8b4b89148c296f70a4780185a1bfe14edff27be1926a6e76e501030b7939",
    "WS-review": "9f716f2aa443b06befd520da0cdf11da5aa355d69c7453b791b64223445186e8",
    "AE": "d4d13349a6a5b51f2ac2a12702a672446cd151fa2db4f7cd2aa6cee8341b06be",
    "AE-review": "dddd80d2614a90219da5d62e37c4214c783556d3f705d1d1aab8daedeb967baf",
    "UT": "183c3a24ff5d04baad8e7856f3f1b027f83b025edce0eacc9c72ff5a95de623c",
}
# This exact input is also bound by the independently fetched own106 intake.
own_manifest = json.loads((BASE / "own106-107-posterior-intake/source-identities.json").read_text())
own_map = {x["git_blob"]: x for x in own_manifest["sources"]}
provenance = [
    ("own106-source-identities.json", BASE / "own106-107-posterior-intake/source-identities.json"),
    ("AH-author-freeze.json", BASE / "posterior-hessian-continuation/freeze.json"),
    ("AH-review-freeze.json", BASE / "posterior-hessian-continuation-review/freeze.json"),
    ("AE-author-freeze.json", BASE / "all-strength-even-followup/freeze.json"),
    ("AE-review-freeze.json", BASE / "all-strength-even-continuation-review/freeze.json"),
]
data_rows = []
for label, source, reading, ranges in spec:
    data = source.read_bytes()
    pin = identity(data)
    if label in expected:
        assert pin["sha256"] == expected[label], (label, pin)
    matches = [p for p, x in tree_entries.items() if x.get("sha") == pin["git_blob"] and x.get("type") == "blob"]
    row = {"label": label, "path": f"sources/{label}.md", "copied_from": str(source), **pin,
           "reading": reading, "fresh_selected_ranges": ranges}
    if matches:
        row.update({"fixed_ref": REF, "true_tree": TREE, "matching_repository_paths": matches})
    elif label not in {"AH", "AH-review", "AE", "AE-review"}:
        raise AssertionError(f"Source has no actual fixed-tree match: {label}")
    else:
        row["binding"] = "Exact original author/review freeze; publication readback not asserted"
    if label in {"IFP", "IFP-review", "WTC", "WTC-review"}:
        assert pin["git_blob"] in own_map
        assert all(pin[k] == own_map[pin["git_blob"]][k] for k in pin)
        assert tree_entries[PREFIX + source.name]["sha"] == pin["git_blob"]
    data_rows.append((row, data))

# Check that the existing author/review freezes really bind the four raw bodies.
for label, dirname, filename in [
    ("AH", "posterior-hessian-continuation", "all-strength-raw-hessian-via-innovations.md"),
    ("AH-review", "posterior-hessian-continuation-review", "review-all-strength-raw-hessian-via-innovations.md"),
    ("AE", "all-strength-even-followup", "all-strength-even-quadratic-prediction.md"),
    ("AE-review", "all-strength-even-continuation-review", "review-all-strength-even-quadratic-prediction.md"),
]:
    f = json.loads((BASE / dirname / "freeze.json").read_text())
    match = [x for x in f["objects"] if x["path"] == filename]
    assert len(match) == 1
    pin = next(row for row, _ in data_rows if row["label"] == label)
    assert all(pin[k] == match[0][k] for k in ("bytes", "LF", "CR", "sha256", "git_blob"))

for row, data in data_rows:
    put(row["path"], data)
for target, source in provenance:
    put("provenance/" + target, source.read_bytes())
totals = {
    "fresh_complete_source_LF": sum(x["LF"] for x, _ in data_rows if x["reading"] == "fresh_full"),
    "retained_complete_source_LF": sum(x["LF"] for x, _ in data_rows if x["reading"] == "retained_full"),
    "fresh_selected_source_LF": sum(b-a+1 for x, _ in data_rows if x["reading"] == "fresh_selected" for a, b in x["fresh_selected_ranges"]),
}
assert totals == {"fresh_complete_source_LF": 1744, "retained_complete_source_LF": 582, "fresh_selected_source_LF": 113}, totals
put("sources-and-scope.json", as_json({
    "unit": "Ising 3.3.3", "authors": ["coordinating root", "foundation_audit"],
    "source_count": len(data_rows), "reading_totals": totals,
    "source_status": "Existing complete reviews retained; no new ancestor review vote",
    "fixed_tree_scope": "Metadata supplied by root, local bytes matched; no new remote GET",
    "reported_AH_AE_publication": "ee1e5b9c87276eb9dbf8924e49caebc50942ad61",
    "publication_receipt_claimed": False,
    "sources": [x for x, _ in data_rows],
}))
put("execution-ledger.json", as_json({
    "mathematical_program_executions": 0, "received_helper_executions": 0,
    "new_remote_reads": 0, "remote_mutations": 0, "existing_packet_mutations": 0,
    "new_proof_independent_reviews": 0, "new_ancestor_review_votes": 0,
    "preliminary_inline_metadata_uv_calls": 1, "new_prepare_script_successful_calls": 1,
    "prepare_script_failed_calls": 0,
    "prefreeze_patch_failure": "One incomplete-line apply_patch did not match while correcting the IFP source equation label; no file changed in that failed call, and the full-line replacement succeeded",
    "source_output_truncation": "One combined display; actual full/selected readings completed in subsequent bounded displays, as author ledger records",
    "metadata_only": ["JSON parse", "fixed-tree filename match", "byte copy", "SHA256", "Git blob hash", "LF/CR counts"],
}))
objects = []
for path in sorted(OUT.rglob("*")):
    if path.is_file() and path.name != "freeze.json":
        objects.append({"path": str(path.relative_to(OUT)), **identity(path.read_bytes())})
freeze = {
    "unit": "Ising 3.3.3", "version": "NC-v1", "authors": ["coordinating root", "foundation_audit"],
    "main": "near-complete-windows-and-centered-hessian.md",
    "status": "AUTHOR_FROZEN_PENDING_COMPLETE_NONAUTHOR_REVIEW",
    "created_utc": datetime.now(timezone.utc).isoformat(),
    "source_objects": len(data_rows), "bound_files": len(objects), "total_files_including_freeze": len(objects)+1,
    "mathematical_program_runs": 0, "received_helper_executions": 0,
    "new_independent_review_votes": 0, "new_ancestor_review_votes": 0,
    "reading_totals": totals, "objects": objects,
}
put("freeze.json", as_json(freeze))
print(json.dumps({
    "main": identity((OUT / freeze["main"]).read_bytes()),
    "freeze": identity((OUT / "freeze.json").read_bytes()),
    "bound_files": len(objects), "total_files": len(objects)+1,
    "reading_totals": totals
}, ensure_ascii=False, indent=2))
