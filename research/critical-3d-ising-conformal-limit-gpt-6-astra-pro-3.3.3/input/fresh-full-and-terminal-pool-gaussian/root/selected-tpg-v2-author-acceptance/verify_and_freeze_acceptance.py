"""Self-authored metadata checks only; no mathematical computation."""
from pathlib import Path
import datetime
import hashlib
import json

HERE = Path(__file__).resolve().parent
BASE = HERE.parents[1]
V1 = BASE / "oct11-selected-spin-route/next-native-comparison"
REVIEW = BASE / "oct11-source-response-route/tpg-review"
V2 = BASE / "oct11-root-continuation/tpg-attribution-v2"

def ident(path):
    data = path.read_bytes()
    return {"path": str(path), "bytes": len(data), "LF": data.count(b"\n"),
            "CR": data.count(b"\r"), "sha256": hashlib.sha256(data).hexdigest(),
            "git_blob": hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()}

def verify(root, name, key):
    path = root / name
    manifest = json.loads(path.read_bytes())
    failures = []
    for expected in manifest[key]:
        actual = ident(root / expected["path"])
        for field in ("bytes", "LF", "CR", "sha256", "git_blob"):
            if field in expected and actual[field] != expected[field]:
                failures.append({"path": expected["path"], "field": field,
                                 "expected": expected[field], "actual": actual[field]})
    assert not failures, failures
    return {"manifest": ident(path), "bound_files_checked": len(manifest[key]), "differences": failures}

checks = [verify(V1, "tpg-freeze.json", "bound_files"),
          verify(REVIEW, "review-freeze.json", "bound_files"),
          verify(V2, "tpg-v2-freeze.json", "files")]
expected_changes = {
    "fresh-terminal-gaussian-strength-and-natural-comparison.md": [3, 366],
    "tpg-source-reading-and-contributions.md": [1, 3, 55],
}
diff_checks = []
for name, expected in expected_changes.items():
    old = (V1 / name).read_bytes().splitlines(keepends=True)
    new = (V2 / name).read_bytes().splitlines(keepends=True)
    assert len(old) == len(new)
    changed = [i + 1 for i, (a, b) in enumerate(zip(old, new)) if a != b]
    assert changed == expected, (name, changed)
    diff_checks.append({"name": name, "old_LF": ident(V1/name)["LF"],
                        "new_LF": ident(V2/name)["LF"], "changed_lines": changed})
old_manifest = json.loads((V1 / "tpg-freeze.json").read_bytes())
unchanged = []
for expected in old_manifest["bound_files"]:
    name = expected["path"]
    if name not in expected_changes:
        assert (V1/name).read_bytes() == (V2/name).read_bytes(), name
        unchanged.append(name)
assert len(unchanged) == 36
ssg_ledger = BASE / "oct11-selected-spin-route/contribution-and-execution-ledger.md"
assert ident(ssg_ledger)["sha256"] == "860840f6d4bfbdf1d9c6d4a661465392cd31640702d352a4bc070f8c00791bba"
result = {
    "kind": "TPG-v2 selected coauthor acceptance metadata verification",
    "completed_at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "author": "/root/selected_spin_route", "mathematical_programs": False,
    "received_helpers_executed": False, "old_objects_modified": False,
    "manifest_checks": checks, "actual_line_comparisons": diff_checks,
    "other_v1_bound_copies_unchanged": unchanged,
    "exact_SSG_author_ledger": ident(ssg_ledger),
    "full_read_bodies": [ident(REVIEW/"complete-independent-review.md"),
                         ident(REVIEW/"execution-and-contact.md"),
                         ident(V2/"fresh-terminal-gaussian-strength-and-natural-comparison.md"),
                         ident(V2/"tpg-source-reading-and-contributions.md"),
                         ident(V2/"tpg-v2-author-correction.md"),
                         ident(V2/"tpg-v2-complete-review-request.md"),
                         ident(V2/"attribution-only.diff")],
    "metadata_is_not_semantic_reading": True,
}
(HERE/"acceptance-verification.json").write_text(json.dumps(result, ensure_ascii=False, indent=2)+"\n")
response = HERE/"selected-coauthor-acceptance.md"
if response.exists():
    frozen = {
        "kind": "TPG-v2 selected coauthor acceptance freeze",
        "frozen_at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "author": "/root/selected_spin_route", "new_independent_votes": 0,
        "v1_verdict": "REVISE: attribution R1 only; no mathematical correction or blocker",
        "v2_independent_verdict_at_this_acceptance": "pending; none entered",
        "author_disposition": "accept v2 correction and complete stated-scope manuscript; no objections",
        "original_problem": "OPEN",
        "bound_files": [ident(p) | {"path": p.name} for p in
                        [response, HERE/"acceptance-verification.json", Path(__file__).resolve()]],
    }
    (HERE/"acceptance-freeze.json").write_text(json.dumps(frozen, ensure_ascii=False, indent=2)+"\n")
print(json.dumps({"checked": [x["bound_files_checked"] for x in checks],
                  "differences": 0, "line_changes": diff_checks,
                  "unchanged_other_v1_objects": len(unchanged),
                  "frozen": response.exists()}, ensure_ascii=False))
