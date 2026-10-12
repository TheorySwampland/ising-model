"""Self-authored read-only provenance verification and own acceptance freeze."""
from pathlib import Path
import datetime
import hashlib
import json

HERE = Path(__file__).resolve().parent
BASE = HERE.parents[1]

def identity(path):
    b = path.read_bytes()
    return {"path": str(path), "bytes": len(b), "LF": b.count(b"\n"), "CR": b.count(b"\r"),
            "sha256": hashlib.sha256(b).hexdigest(),
            "git_blob": hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()}

specs = [
    ("oct11-source-response-route/tpg-v2-review", "review-freeze.json", "bound_files"),
    ("oct11-root-continuation/tpg-attribution-v2", "tpg-v2-freeze.json", "files"),
    ("oct11-selected-spin-route/tpg-v2-author-acceptance", "acceptance-freeze.json", "bound_files"),
    ("oct11-source-response-route/tpg-review", "review-freeze.json", "bound_files"),
    ("oct11-selected-spin-route/next-native-comparison", "tpg-freeze.json", "bound_files"),
]
checks = []
for dirname, filename, key in specs:
    root = BASE/dirname
    manifest = root/filename
    rows = json.loads(manifest.read_bytes())[key]
    for row in rows:
        actual = identity(root/row["path"])
        for field in ("bytes", "LF", "CR", "sha256", "git_blob"):
            if field in row:
                assert row[field] == actual[field], (dirname, row["path"], field)
    checks.append({"manifest": identity(manifest), "checked_bound_files": len(rows), "differences": 0})

review = BASE/"oct11-source-response-route/tpg-v2-review"
expected_review = "6374a07fa7e5a6f341ae2d05908af4709fe6aff5a022e90416b97d21272a388b"
assert identity(review/"complete-continuing-review.md")["sha256"] == expected_review
assert identity(review/"review-freeze.json")["sha256"] == "9b53b3dcbda3429137dc77ae10c0ed2d0128f4b347886edf9f5f41ec54cc2ddb"
verification = {
    "kind": "TPG-v2 post-verdict coauthor acceptance exact-object checks",
    "author": "/root/selected_spin_route",
    "checked_at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "manifest_checks": checks,
    "full_new_reading": [identity(review/"complete-continuing-review.md"),
                         identity(review/"execution-and-contact.md"),
                         identity(review/"review-freeze.json")],
    "previous_personal_main_review_reading": "See immutable prior author acceptance; no source reading or reviewer vote inherited.",
    "received_helpers_executed": False,
    "mathematical_programs": False,
    "old_files_modified": False,
    "additional_independent_votes": 0,
}
(HERE/"verification.json").write_text(json.dumps(verification, ensure_ascii=False, indent=2)+"\n")
response = HERE/"selected-post-verdict-acceptance.md"
if response.exists():
    freeze = {
        "kind": "TPG-v2 post-verdict selected coauthor acceptance",
        "frozen_at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "author": "/root/selected_spin_route",
        "disposition": "Accept complete continuing review, resolved R1 and identified v2; no author objections",
        "current_review_verdict": "PASS within stated scope, continuing same independent review",
        "additional_independent_votes": 0,
        "historical_v1_verdict": "REVISE — provenance only; immutable",
        "historical_pending_author_acceptance": "Preserved unchanged; current event is a separate object",
        "original_problem": "OPEN",
        "bound_files": [identity(p) | {"path": p.name} for p in
                        (response, HERE/"verification.json", Path(__file__).resolve())],
    }
    (HERE/"post-verdict-acceptance-freeze.json").write_text(json.dumps(freeze, ensure_ascii=False, indent=2)+"\n")
print(json.dumps({"verified_counts": [c["checked_bound_files"] for c in checks],
                  "differences": 0, "frozen": response.exists()}))
