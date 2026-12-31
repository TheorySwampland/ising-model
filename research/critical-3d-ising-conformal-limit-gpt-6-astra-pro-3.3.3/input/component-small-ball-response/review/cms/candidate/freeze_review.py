"""Reviewer-owned CMS metadata sealer. No mathematical or received-helper execution."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import re

REVIEW = Path(__file__).resolve().parent
AGENT = REVIEW.parent
AUTHOR = Path("/workspace/scratch/028fc82c1e64/oct11-selected-spin-route/next-selected-moment")
RECEIVED = REVIEW / "received"
REF = "10ca00b79a25321da9d5e850f9a72963e11e7dde"
ID_KEYS = ("bytes", "LF", "CR", "sha256", "git_blob")


def identity(path):
    raw = path.read_bytes()
    return {
        "bytes": len(raw), "LF": raw.count(b"\n"), "CR": raw.count(b"\r"),
        "sha256": hashlib.sha256(raw).hexdigest(),
        "git_blob": hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest(),
    }


def check(path, expected):
    got = identity(path)
    for key in ID_KEYS:
        if key in expected:
            assert got[key] == expected[key], (str(path), key, expected[key], got[key])
    return got


def load(path):
    return json.loads(path.read_text())


def write_new(path, data):
    with path.open("x") as handle:
        json.dump(data, handle, ensure_ascii=False, indent=2)
        handle.write("\n")


assert not (REVIEW / "review-freeze.json").exists(), "Refuse to rewrite a frozen review."
assert not (REVIEW / "final-integrity.json").exists(), "Refuse to replace integrity output."
author_freeze_path = AUTHOR / "cms-freeze.json"
author_freeze_id = check(author_freeze_path, {
    "sha256": "d5000eeb8b636831bd9b3025bade29db239d32e3850701846ee535bddc059b17",
    "git_blob": "6459026bcfb495fef097cffd8ea0e14fbebcdc8c", "bytes": 23247, "LF": 577, "CR": 0,
})
manifest = load(author_freeze_path)
assert manifest["repository_read_ref"] == REF
assert manifest["authors"] == ["/root/selected_spin_route", "/root"]
assert len(manifest["bound_files"]) == 12
check(RECEIVED / "cms-freeze.json", author_freeze_id)
author_rows = []
for row in manifest["bound_files"]:
    rel = Path(row["path"])
    assert not rel.is_absolute() and ".." not in rel.parts
    got = check(AUTHOR / rel, row)
    assert check(RECEIVED / rel, row) == got
    assert (AUTHOR / rel).read_bytes() == (RECEIVED / rel).read_bytes()
    author_rows.append({"path": row["path"], **got, "unchanged": True, "received_exact_copy": True})
assert sum(r["LF"] for r in author_rows) == 2751

prep_path = AGENT / "cms-review-preparation/preparation-freeze.json"
prep_id = check(prep_path, {
    "sha256": "05f5265a8e9f2f1fa958bb9da9c4b5a6da79130abfa3ca9e84349ffe2a9d4349",
    "git_blob": "44ac96978a68a5c0c2a57913adc15b880014a161", "bytes": 2307, "LF": 76,
})
prep = load(prep_path)
assert len(prep["files"]) == 5
for row in prep["files"]:
    check(prep_path.parent / row["path"], row)
assert prep["CMS_candidate_body_or_formula_contact"] is False
assert prep["CMS_candidate_path_contact"] is False

prior_record = load(prep_path.parent / "prior-freezes-verified.json")
prior_checks = []
for package in prior_record["packages"]:
    path = Path(package["path"])
    got = check(path, package)
    doc = load(path)
    rows = doc["bound_files"] if "bound_files" in doc else doc["files"]
    base = AGENT if package["label"] == "MSB_author_candidate" else path.parent
    for row in rows:
        check(base / row["path"], row)
    assert len(rows) == package["unchanged_bound_files"]
    prior_checks.append({
        "label": package["label"], "path": str(path), **got,
        "unchanged_bound_files": len(rows),
    })

source_reuse = load(prep_path.parent / "source-reuse.json")
for row in source_reuse["records"] + source_reuse["control_sources"]:
    check(Path(row["existing_local_path"]), row)
assert len(source_reuse["records"]) == 16
assert sum(row["LF"] for row in source_reuse["records"]) == 3176

author_old = []
author_ssg = []
for field, out in [("old_sources_unchanged", author_old), ("ssg_bound_objects_unchanged", author_ssg)]:
    for row in manifest[field]:
        got = check(Path(row["path"]), row)
        out.append({"path": row["path"], **got, "unchanged": True})
assert len(author_old) == 22 and len(author_ssg) == 14
check(AUTHOR.parent / "preparation-freeze.json", manifest["old_preparation_identity"])
check(AUTHOR.parent / "candidate-freeze.json", manifest["unchanged_ssg_freeze_identity"])

post_sources = load(REVIEW / "post-preparation-source-identities.json")
assert post_sources["fixed_ref"] == REF
assert post_sources["new_metadata_GETs"] == 2
assert post_sources["new_source_body_GETs"] == 0
assert len(post_sources["old_source_records"]) == 6
for row in post_sources["old_source_records"]:
    got = check(RECEIVED / row["received_path"], row)
    assert row["leaf"]["type"] == "blob"
    assert got["git_blob"] == row["leaf"]["sha"]
    assert got["bytes"] == row["leaf"]["size"]
    matches = [x for x in manifest["new_old_source_reads"] if x["local_path"] == row["received_path"]]
    assert len(matches) == 1
    check(RECEIVED / row["received_path"], matches[0])
peer = post_sources["peer334_chain"]
assert peer["unit_leaf"]["sha"] == peer["unit_tree"]["sha"]
work_leaves = [x for x in peer["unit_tree"]["tree"] if x["path"] == "work"]
assert len(work_leaves) == 1 and work_leaves[0]["sha"] == peer["work_tree_sha"]

full = (RECEIVED / "old-sources/critical-fourth-lower-bound-attempt.md").read_bytes()
partial = (RECEIVED / "history/incomplete-critical-fourth-copy.md").read_bytes()
assert partial == full.decode("utf-8")[:20000].encode("utf-8")
assert full.startswith(partial)
assert len(partial) == 20022 and partial.count(b"\n") == 470
assert len(full) == 28536 and full.count(b"\n") == 657
history = load(REVIEW / "history-prefix-verification.json")
assert history["history_is_exact_first_20000_unicode_characters"] is True
assert history["history_is_exact_byte_prefix"] is True

main_path = RECEIVED / manifest["main"]["path"]
main_id = check(main_path, manifest["main"])
tags = re.findall(r"\\tag\{(CMS\d+)\}", main_path.read_text())
assert tags == [f"CMS{i}" for i in range(1, 20)]
request = (RECEIVED / "cms-complete-review-request.md").read_text()
request_groups = re.findall(r"(?m)^(\d+)\. \*\*", request)
assert request_groups == [str(i) for i in range(1, 11)]
coverage = load(REVIEW / "coverage.json")
assert len(coverage["groups"]) == 10 and len(coverage["formulas"]) == 19
assert coverage["complete_main_LF_read"] == 233
assert coverage["bound_package_LF_content_covered"] == 2751
assert coverage["mandatory_corrections"] == [] and coverage["blocking_findings"] == []
assert [x["tag"] for x in coverage["formulas"]] == tags
for row in coverage["bound_objects"]:
    check(REVIEW / row["received_path"], row)
review_text = (REVIEW / "complete-independent-review.md").read_text()
assert all(f"Request group {i}" in review_text for i in range(1, 11))
assert "Mandatory corrections: 0. Blocking findings: 0." in review_text
assert "OPEN" in review_text
assert "uv run" in (REVIEW / "execution-and-contact.md").read_text()

frozen_at = datetime.now(timezone.utc).isoformat()
integrity = {
    "kind": "CMS complete review final integrity; metadata only",
    "checked_at_utc": frozen_at,
    "reviewer": "/root/source_response_route",
    "candidate_author_manifest": {"path": str(author_freeze_path), **author_freeze_id},
    "candidate_objects_unchanged": author_rows,
    "candidate_bound_objects": 12, "received_exact_objects": 13,
    "candidate_bound_LF": 2751,
    "reviewer_preparation": {"path": str(prep_path), **prep_id, "unchanged_bound_files": 5},
    "prior_packages_unchanged": prior_checks,
    "reused_old_source_bodies_unchanged": 16, "reused_old_source_LF": 3176,
    "reused_control_objects_unchanged": 3,
    "author_old_sources_unchanged": author_old,
    "author_SSG_objects_unchanged": author_ssg,
    "six_new_old_source_leaves_match_fixed_commit": True,
    "history_copy_exact_prefix_verified": True,
    "main_literal_tag_count": len(tags), "request_literal_group_count": len(request_groups),
    "metadata_label_counts_are_not_mathematical_tests": True,
    "mathematical_programs": 0, "received_helpers_executed": 0,
    "python_invocation": "uv run --no-project freeze_review.py",
    "candidate_mandatory_corrections": 0, "candidate_replacements": 0,
}
write_new(REVIEW / "final-integrity.json", integrity)
bound = []
for path in sorted(REVIEW.rglob("*")):
    if path.is_file() and path.name != "review-freeze.json":
        bound.append({"path": str(path.relative_to(REVIEW)), **identity(path)})
report_id = identity(REVIEW / "complete-independent-review.md")
freeze = {
    "kind": "Complete CMS-v1 independent nonauthor review freeze",
    "reviewer": "/root/source_response_route",
    "manuscript_authors": manifest["authors"],
    "frozen_at_utc": frozen_at,
    "repository": "TheorySwampland/ising-model", "old_source_commit": REF,
    "reviewer_preparation": {"path": str(prep_path), **prep_id},
    "reviewed_candidate_freeze": {"path": str(author_freeze_path), **author_freeze_id},
    "reviewed_main": {"path": manifest["main"]["path"], **main_id},
    "main_review": {"path": "complete-independent-review.md", **report_id},
    "verdict": "PASS within stated scope",
    "mandatory_corrections": 0, "review_blockers": 0,
    "complete_main_LF_read": 233,
    "complete_formula_tags_checked": tags,
    "complete_review_request_groups": 10,
    "all_unnumbered_proofs_and_limits_checked": True,
    "candidate_bound_objects_content_covered": 12,
    "complete_author_manifest_LF_read": 577,
    "candidate_author_bytes_unchanged": True,
    "reviewer_preparation_before_candidate_body_formula_and_path_contact": True,
    "zero_topic_blindness_claimed": False,
    "reviewer_prior_current_roles": ["MSB author", "SSG complete nonauthor reviewer"],
    "reviewer_CMS_authorship_or_new_proof_repair": False,
    "mathematical_programs": 0, "received_helpers_executed": 0,
    "original_problem_status": "OPEN",
    "bound_files": bound,
}
write_new(REVIEW / "review-freeze.json", freeze)
print(json.dumps({
    "main_review": freeze["main_review"],
    "review_freeze": identity(REVIEW / "review-freeze.json"),
    "bound_files": len(bound),
    "verdict": freeze["verdict"], "mandatory_corrections": 0, "review_blockers": 0,
    "candidate_objects_unchanged": 12, "received_exact_objects": 13,
    "reviewer_preparation_unchanged": 5,
    "prior_packages_unchanged": [(p["label"], p["unchanged_bound_files"]) for p in prior_checks],
    "author_old_source_objects_unchanged": 22, "author_SSG_objects_unchanged": 14,
}, indent=2))
