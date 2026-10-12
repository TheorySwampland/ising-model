from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import re

# Selected-spin author metadata only: no mathematical program or received helper.
owner = Path("/workspace/scratch/028fc82c1e64/oct11-selected-spin-route")
base = owner / "next-native-comparison"
target = base / "tpg-freeze.json"
assert not target.exists(), "TPG freeze already exists; refusing replacement"

def identity(path):
    data = path.read_bytes()
    return {
        "bytes": len(data),
        "LF": data.count(b"\n"),
        "CR": data.count(b"\r"),
        "sha256": hashlib.sha256(data).hexdigest(),
        "git_blob": hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest(),
    }

def checked(path, expected):
    actual = identity(path)
    for key in ("bytes", "LF", "CR", "sha256", "git_blob"):
        if key in expected:
            assert actual[key] == expected[key], (str(path), key, actual[key], expected[key])
    return {"path": str(path), **actual, "unchanged": True}

prep_path = owner / "preparation-freeze.json"
checked(prep_path, {"sha256": "5d97b7bb72a6f7d739c57ed82dd6a694e37040b1abd37eb71e6e2b7668026630"})
prep = json.loads(prep_path.read_text())
old_sources = [checked(owner / "sources" / row["path"], row) for row in prep["sources"]]
assert len(old_sources) == 22

old_specs = [
    ("SSG", owner / "candidate-freeze.json", "4d6dc803306d6cfb89b36951f99f6a196eaf8199b1819e59dc97fcd43b95e4aa", 14),
    ("CMS", owner / "next-selected-moment/cms-freeze.json", "c3bca6df4a40f6b659123d8dea4921503a2633c237ecd11ac41de848f3500711", 12),
    ("QAC", owner / "next-selected-moment/next-quantitative-small-ball/qac-freeze.json", "a4061d41947759f12c3702c35935831610282cad8db339228aa0b7823a84ec8b", 5),
]
old_packets = {}
for label, path, digest, count in old_specs:
    manifest_id = checked(path, {"sha256": digest})
    manifest = json.loads(path.read_text())
    objects = [checked(path.parent / row["path"], row) for row in manifest["bound_files"]]
    assert len(objects) == count
    old_packets[label] = {"manifest": manifest_id, "objects": objects}

sources = json.loads((base / "source-identities-verified.json").read_text())
current_sources = []
for row in sources["source_records"]:
    expect = {"bytes": row["bytes"], "LF": row["LF"], "CR": row["cr"], "sha256": row["sha256"], "git_blob": row["git_blob"]}
    current_sources.append({**row, "verified": checked(base / row["local_path"], expect)})
assert len(current_sources) == 13

ffb_dir = Path("/workspace/scratch/028fc82c1e64/oct11-root-continuation/fresh-full-baseline")
ffb_freeze = ffb_dir / "candidate-freeze.json"
ffb_manifest_id = checked(ffb_freeze, {"sha256": "555dd8643458c01cf8d030c91035a7ea63fe7e80a8a938516c0a8a9d9a2c4520"})
ffb_manifest = json.loads(ffb_freeze.read_text())
ffb_original = [checked(ffb_dir / row["path"], row) for row in ffb_manifest["files"]]
for row in ffb_manifest["files"]:
    checked(base / "current-author-ffb" / row["path"], row)
checked(base / "current-author-ffb/candidate-freeze.json", ffb_manifest_id)
assert len(ffb_original) == 12

review_specs = [
    ("SSG", Path("/workspace/scratch/028fc82c1e64/oct11-source-response-route/ssg-review/complete-independent-review.md"), "3b92cd170dcd642d126bf001fb3acae5c2e4d08d86e67019bb0a1c12975c1088", 261),
    ("CMS", Path("/workspace/scratch/028fc82c1e64/oct11-source-response-route/cms-review/complete-independent-review.md"), "56f5cf1684a9a3ab1e0cfc35e7759b2d7086f75e674bac5aae387470b77139ee", 207),
    ("QAC", Path("/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/antic-review/qac-complete-independent-review.md"), "b2a84cf62bb66f10856a4816f9a96a10c13f1c86a40095ee200ae1242a955c15", 225),
]
read_reviews = {label: checked(path, {"sha256": digest, "LF": count}) for label, path, digest, count in review_specs}

main_name = "fresh-terminal-gaussian-strength-and-natural-comparison.md"
main_path = base / main_name
main_id = identity(main_path)
assert main_id["LF"] == 371
tags = re.findall(r"\\tag\{(TPG\d+)\}", main_path.read_text())
assert tags == [f"TPG{i}" for i in range(1, 28)], tags

self_check = {
    "main": {"path": main_name, **main_id},
    "authors": ["/root/selected_spin_route", "/root"],
    "current_reader": "/root/selected_spin_route",
    "author_reading": {
        "initial_complete_main_ranges": ["1-95", "96-190", "191-285", "286-369"],
        "initial_main_LF": 369,
        "subsequent_clarification": "threshold epsilon separated from reference eta; exact old chi ratios and c4 made explicit",
        "changed_section_reread": "final LF237-292, complete untruncated Section 8",
        "final_text_complete_coverage": True,
        "all_formula_labels": tags,
        "unnumbered_proofs_and_limits": "all read and analytically checked",
    },
    "FFB_current_author_source": {"main_LF": 163, "request_LF": 25, "roles_LF": 31, "adopted_branch": "tanh", "independent_verdict_inherited": False},
    "independent_TPG_verdict": None,
    "mathematical_programs": 0,
    "received_helpers_executed": 0,
}
self_path = base / "author-self-check.json"
assert not self_path.exists(), "Author check exists; refusing replacement"
with self_path.open("x") as stream:
    json.dump(self_check, stream, indent=2)
    stream.write("\n")

bound = []
for path in sorted(base.rglob("*")):
    if path.is_file() and path != target:
        bound.append({"path": str(path.relative_to(base)), **identity(path)})
freeze = {
    "unit": "Ising 3.3.3",
    "candidate": "TPG-v1",
    "authors": ["/root/selected_spin_route", "/root"],
    "frozen_at_utc": datetime.now(timezone.utc).isoformat(),
    "status": "complete author candidate; no TPG nonauthor verdict",
    "original_problem_status": "OPEN",
    "root_only_publication": True,
    "fixed_repository_ref": "4629abec4329d61616b606f8f42e7eaa2b36010b",
    "old_source_ref": "10ca00b79a25321da9d5e850f9a72963e11e7dde",
    "main": {"path": main_name, **main_id},
    "formula_tags": tags,
    "complete_review_groups": 10,
    "review_verdicts": [],
    "bound_files": bound,
    "current_fixed_sources": current_sources,
    "old_preparation": checked(prep_path, {"sha256": "5d97b7bb72a6f7d739c57ed82dd6a694e37040b1abd37eb71e6e2b7668026630"}),
    "old_sources_unchanged": old_sources,
    "predecessor_packets_unchanged": old_packets,
    "current_root_FFB_unchanged": {"manifest": ffb_manifest_id, "objects": ffb_original},
    "actual_full_predecessor_reviews": read_reviews,
    "DSS_primary": {
        "url": "https://arxiv.org/html/2107.09243v3",
        "actual_read_scope": "finite setup (1.1), Theorem 1.1/(1.3), Corollary 1.3/(1.4), complete two Corollary 1.3 proofs in Section 3",
        "full_paper_or_induction_read": False,
        "raw_primary_copies": 0,
    },
    "execution": {
        "math": "analytic only",
        "mathematical_programs": 0,
        "received_helpers_executed": 0,
        "self_authored_python": "uv run; byte/JSON/hash copying and exclusive metadata freeze only",
        "source_hash_mismatches": 0,
        "old_object_changes": 0,
        "remote_mutations": 0,
        "other_unit_edits": 0,
        "editing_navigation_history": "disclosed in complete provenance; no after-freeze repair",
    },
}
with target.open("x") as stream:
    json.dump(freeze, stream, indent=2)
    stream.write("\n")
for row in bound:
    checked(base / row["path"], row)
print(json.dumps({"main": freeze["main"], "freeze": identity(target), "bound_files": len(bound), "fixed_sources": len(current_sources), "old_sources": len(old_sources), "SSG": 14, "CMS": 12, "QAC": 5, "root_FFB": 12, "mismatches": 0, "TPG_verdicts": 0}))

