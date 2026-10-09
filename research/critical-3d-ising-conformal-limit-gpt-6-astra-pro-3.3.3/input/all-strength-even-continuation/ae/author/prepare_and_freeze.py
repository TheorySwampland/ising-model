"""Author-written AE metadata only. Copy exact sources, bind scope and freeze.

Run using uv run --no-project python. No mathematical calculations or imports
of received helpers. This script changes only its own new packet directory.
"""
from pathlib import Path
import hashlib
import json

BASE = Path(__file__).resolve().parent
ROOT = BASE.parent

def identity(data):
    return {"bytes": len(data), "LF": data.count(b"\n"), "CR": data.count(b"\r"),
            "sha256": hashlib.sha256(data).hexdigest(),
            "git_blob": hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()}

def write_same(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        assert path.read_bytes() == data, f"conflicting existing bytes: {path}"
    else:
        path.write_bytes(data)

def json_bytes(value):
    return (json.dumps(value, indent=2, ensure_ascii=False) + "\n").encode()

specs = [
 ("AH", "posterior-hessian-continuation/all-strength-raw-hessian-via-innovations.md", "sources/AH.md", [], True, "AH18 centered-Hessian all-strength theorem; old paid input", None),
 ("AH-review", "posterior-hessian-continuation-review/review-all-strength-raw-hessian-via-innovations.md", "sources/AH-review.md", [], True, "Existing complete PASS, authored by this AE author in independent ancestor role", None),
 ("PAT", "posterior-hessian-continuation/sources/PAT.md", "sources/PAT.md", [[1,262]], True, "PAT20--21 polynomial and positive Gaussian envelope; precise same-SQ scope", "6fb14be0eb785d12b05c69701c805ce665f4586e"),
 ("PAT-review", "posterior-hessian-continuation/sources/PAT-review.md", "sources/PAT-review.md", [], True, "Existing complete independent review, retained reading", "6fb14be0eb785d12b05c69701c805ce665f4586e"),
 ("WS", "finite-deletion-geometry-followup/sources/WS.md", "sources/WS.md", [[1,115]], True, "WS4--5 all-real full Gaussian convolution and variance calibration", "ef6a2f7b264e1d87250f3a842d6bcb09d12ab6f2"),
 ("WS-review", "finite-deletion-geometry-followup/sources/WS-review.md", "sources/WS-review.md", [], True, "Existing independent review, retained full reading", "ef6a2f7b264e1d87250f3a842d6bcb09d12ab6f2"),
 ("RH", "raw-even-source-hessian-followup/raw-even-posterior-and-source-hessian.md", "sources/RH.md", [[1,155]], True, "RH6--7 exact arbitrary-real-field DSS scope and subGaussian derivation", None),
 ("RH-review", "raw-even-source-hessian-review/review-raw-even-posterior-and-source-hessian.md", "sources/RH-review.md", [], True, "Existing full independent review by this author in ancestor role", None),
 ("RG", "raw-gaussian-positive-time-interface/raw-gaussian-to-allocation-interface.md", "sources/RG.md", [[1,232]], True, "Raw even/odd quotient identities and original L2-squaring boundary", None),
 ("RG-review", "raw-gaussian-positive-time-interface-review/review-raw-gaussian-to-allocation-interface.md", "sources/RG-review.md", [], True, "Existing full independent review by this author in ancestor role", None),
 ("PAI", "raw-gaussian-positive-time-interface/interface-sources/PAI.md", "sources/PAI.md", [[1,206]], True, "PAI3--4 allocation-only kernel including source insertions; PAI12 old sign use", None),
 ("BS", "bulk-small-dose-quotient/bulk-small-dose-and-source-adapted-bsc.md", "sources/BS.md", [[1,217]], True, "Existing stronger restricted fixed-profile BSC budget; overlap only", None),
 ("BS-review", "bulk-small-dose-quotient-review/review-bulk-small-dose-and-source-adapted-bsc.md", "sources/BS-review.md", [], True, "Existing full independent review by this author in ancestor role", None),
]

sources = []
for label, origin, target, ranges, retained, use, ref in specs:
    data = (ROOT / origin).read_bytes()
    write_same(BASE / target, data)
    sources.append({"label": label, "path": target, "origin_local": str(ROOT/origin),
                    **identity(data), "fixed_ref": ref, "fresh_read_ranges_inclusive": ranges,
                    "retained_complete_read": retained, "use": use})

# These exact API copies already exist; verify every one against the immutable
# response before binding. The API objects are acquisition evidence, not helpers.
for acquisition in ["ut-acquisition.json", "own104-105-acquisition.json"]:
    rows = json.loads((BASE / acquisition).read_text())
    for row in rows:
        path = Path(row["path"])
        if not path.is_absolute():
            path = ROOT / path
        data = row["api_content_utf8"].encode()
        assert path.is_relative_to(BASE)
        assert path.read_bytes() == data
        assert identity(data)["git_blob"] == row["git_blob"]
        sources.append({"label": path.stem, "path": str(path.relative_to(BASE)),
                        **identity(data), "fixed_ref": row["ref"],
                        "true_tree": row["true_tree"], "display_url": row["display_url"],
                        "acquisition": acquisition,
                        "fresh_read_ranges_inclusive": [[1,data.count(b"\n")]],
                        "retained_complete_read": False,
                        "use": "UT5 paid odd input and full review" if acquisition.startswith("ut-") else "Full bounded own104/105 overlap intake; PQC18 original all-label Lebowitz use"})

for origin, target in [
 ("posterior-hessian-continuation/freeze.json", "provenance/AH-author-freeze.json"),
 ("posterior-hessian-continuation-review/freeze.json", "provenance/AH-review-freeze.json"),
]:
    data = (ROOT/origin).read_bytes()
    write_same(BASE/target, data)

ledger = {"unit":"Ising 3.3.3", "version":"AE-v1", "author":"foundation_audit",
          "source_objects":len(sources), "sources":sources,
          "fresh_full_source_LF":2270, "fresh_selected_source_LF":270,
          "reading_note":"Retained complete scopes are not counted again as fresh. Current complete read total excludes selected RH/WS. No new primary/deep-ancestor audit.",
          "mathematical_program_runs":0, "new_independent_review_votes":0,
          "remote_mutations":0, "current_remote_file_reads":6,
          "source_tree_status":"Tree IDs for immutable API sources retained from existing validated fixed snapshots; exact source content matched supplied Git blob locally."}
write_same(BASE/"sources-and-scope.json", json_bytes(ledger))

objects=[]
for path in sorted(BASE.rglob("*")):
    if path.is_file() and path.name != "freeze.json":
        objects.append({"path":str(path.relative_to(BASE)), **identity(path.read_bytes())})
main=next(row for row in objects if row["path"]=="all-strength-even-quadratic-prediction.md")
assert main["CR"]==0
freeze={"unit":"Ising 3.3.3", "version":"AE-v1", "date_utc":"2026-10-09",
        "author":"foundation_audit", "status":"AUTHOR_FROZEN_PENDING_COMPLETE_NONAUTHOR_REVIEW",
        "main":main["path"], "mathematical_program_runs":0, "new_independent_reviews":0,
        "source_objects":len(sources), "bound_files":len(objects), "total_files_including_freeze":len(objects)+1,
        "objects":objects}
write_same(BASE/"freeze.json",json_bytes(freeze))
print(json.dumps({"main":main,"freeze":identity((BASE/"freeze.json").read_bytes()),
                  "bound_files":len(objects),"total_files":len(objects)+1,
                  "source_objects":len(sources)},indent=2))
