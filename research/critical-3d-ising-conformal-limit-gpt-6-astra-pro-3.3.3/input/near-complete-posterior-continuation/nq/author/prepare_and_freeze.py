"""New NQ metadata only; never executes or modifies an old helper or packet."""
from pathlib import Path
import hashlib
import json
from datetime import datetime, timezone

BASE = Path("/workspace/scratch/028fc82c1e64")
OUT = BASE / "near-complete-quadratic-followup"

def pin(data):
    return {"bytes": len(data), "LF": data.count(b"\n"), "CR": data.count(b"\r"),
            "sha256": hashlib.sha256(data).hexdigest(),
            "git_blob": hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()}

def js(obj):
    return (json.dumps(obj, ensure_ascii=False, indent=2) + "\n").encode()

def put(name, data):
    p = OUT / name
    p.parent.mkdir(parents=True, exist_ok=True)
    if p.exists():
        assert p.read_bytes() == data, name
    else:
        p.write_bytes(data)

assert not (OUT / "freeze.json").exists()
nc = BASE / "near-complete-hessian-followup"
nc_ledger = json.loads((nc / "sources-and-scope.json").read_text())
nc_rows = {x["label"]: x for x in nc_ledger["sources"]}
spec = [
    ("NC", nc / "near-complete-windows-and-centered-hessian.md", "retained_full", None),
    ("NC-review", BASE / "near-complete-hessian-continuation-review/review-near-complete-windows-and-centered-hessian.md", "fresh_full", None),
    ("UT-review", BASE / "all-strength-even-followup/sources/UT-review.md", "retained_full", None),
]
for label in ["AE", "AE-review", "UT", "WS", "WS-review", "PAT", "PAT-review", "WTC", "WTC-review", "SQ"]:
    mode = "fresh_full" if label == "UT" else "retained_full"
    ranges = None
    if label == "SQ":
        mode, ranges = "retained_selected", [[108, 155]]
    spec.append((label, nc / nc_rows[label]["path"], mode, ranges))
binds = {
    "NC": (nc / "freeze.json", "near-complete-windows-and-centered-hessian.md"),
    "NC-review": (BASE / "near-complete-hessian-continuation-review/freeze.json", "review-near-complete-windows-and-centered-hessian.md"),
    "UT-review": (BASE / "all-strength-even-followup/freeze.json", "sources/UT-review.md"),
}
rows, data_rows = [], []
for label, src, mode, ranges in spec:
    data, ident = src.read_bytes(), pin(src.read_bytes())
    if label in binds:
        manifest, p = binds[label]
        f = json.loads(manifest.read_text())
        match = [x for x in f["objects"] if x["path"] == p]
        assert len(match) == 1
        binding = {"freeze_path": str(manifest), "freeze_identity": pin(manifest.read_bytes()), "bound_path": p}
        expected = match[0]
    else:
        expected = nc_rows[label]
        binding = {"inherited_exact_NC_source_row": expected}
    assert all(ident[k] == expected[k] for k in ident), (label, ident, expected)
    row = {"label": label, "path": f"sources/{label}.md", "copied_from": str(src),
           **ident, "reading": mode, "selected_ranges": ranges, "binding": binding}
    rows.append(row)
    data_rows.append((row["path"], data))
for name, data in data_rows:
    put(name, data)
for name, path in [
    ("NC-author-freeze.json", nc / "freeze.json"),
    ("NC-review-freeze.json", BASE / "near-complete-hessian-continuation-review/freeze.json"),
    ("NC-sources-and-scope.json", nc / "sources-and-scope.json"),
    ("AE-author-freeze.json", BASE / "all-strength-even-followup/freeze.json"),
    ("AE-review-freeze.json", BASE / "all-strength-even-continuation-review/freeze.json"),
]:
    put("provenance/" + name, path.read_bytes())
totals = {
    "fresh_full_source_LF": sum(x["LF"] for x in rows if x["reading"] == "fresh_full"),
    "retained_full_source_LF": sum(x["LF"] for x in rows if x["reading"] == "retained_full"),
    "retained_selected_source_LF": sum(b-a+1 for x in rows if x["reading"] == "retained_selected" for a, b in x["selected_ranges"]),
}
assert totals == {"fresh_full_source_LF": 423, "retained_full_source_LF": 2069, "retained_selected_source_LF": 48}, totals
put("sources-and-scope.json", js({
    "unit": "Ising 3.3.3", "author": "foundation_audit", "source_objects": len(rows),
    "source_status": "NC and AE complete independent PASS retained; no new ancestor vote",
    "reading_totals": totals, "sources": rows,
}))
put("search-scope.json", js({
    "purpose": "Exploratory inverse covariance / coefficient sign route; not a premise",
    "calls": [
        {"engine": "system2", "queries": ["ferromagnetic Ising inverse covariance matrix M matrix linear regression coefficients nonnegative",
                                         "MTP2 inverse covariance matrix not M matrix discrete distribution"],
         "result_refs_examples": ["turn89search24", "turn89search25", "turn89academia33"]},
        {"engine": "system1", "queries": ['"Ising" "inverse covariance" "negative"',
                                         '"MTP2" "covariance matrix" "inverse M-matrix" non Gaussian'],
         "result_refs_examples": ["turn90search0", "turn90search2", "turn90search9"]},
    ],
    "actual_scope": "Search result snippets only; no external paper body opened or fully read",
    "external_theorems_adopted": [], "M_matrix_or_coefficient_sign_assumed": False,
}))
put("execution-ledger.json", js({
    "mathematical_programs": 0, "received_helper_executions": 0, "remote_mutations": 0,
    "old_packet_mutations": 0, "new_independent_reviews": 0, "new_ancestor_review_votes": 0,
    "public_search_calls": 2, "primary_paper_full_reads": 0,
    "metadata_script_successful_calls": 1, "metadata_script_failed_calls": 0,
    "keyword_output_truncated": "One short rg output over already retained complete bodies; no extra reading scope",
    "metadata_operations": ["read JSON", "compare bytes", "copy exact old source objects", "SHA256", "Git blob hash", "LF/CR counts"],
}))
objects = [{"path": str(p.relative_to(OUT)), **pin(p.read_bytes())}
           for p in sorted(OUT.rglob("*")) if p.is_file() and p.name != "freeze.json"]
freeze = {
    "unit": "Ising 3.3.3", "version": "NQ-v1", "author": "foundation_audit",
    "main": "supported-source-quadratics-in-near-complete-records.md",
    "status": "AUTHOR_FROZEN_PENDING_COMPLETE_NONAUTHOR_REVIEW",
    "created_utc": datetime.now(timezone.utc).isoformat(), "source_objects": len(rows),
    "bound_files": len(objects), "total_files_including_freeze": len(objects)+1,
    "new_independent_review_votes": 0, "new_ancestor_review_votes": 0,
    "mathematical_programs": 0, "received_helper_executions": 0,
    "reading_totals": totals, "objects": objects,
}
put("freeze.json", js(freeze))
print(json.dumps({"main": pin((OUT / freeze["main"]).read_bytes()),
                  "freeze": pin((OUT / "freeze.json").read_bytes()),
                  "bound_files": len(objects), "total_files": len(objects)+1,
                  "reading_totals": totals}, ensure_ascii=False, indent=2))
