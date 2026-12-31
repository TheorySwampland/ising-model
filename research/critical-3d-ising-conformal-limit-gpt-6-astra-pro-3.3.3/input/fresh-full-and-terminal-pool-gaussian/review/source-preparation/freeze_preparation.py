"""Own metadata-only source-preparation sealer; no received or mathematical code."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

PREP = Path(__file__).resolve().parent
AGENT = PREP.parent
REF = "4629abec4329d61616b606f8f42e7eaa2b36010b"
KEYS = ("bytes", "LF", "CR", "sha256", "git_blob")


def identity(path):
    raw = path.read_bytes()
    return {
        "bytes": len(raw), "LF": raw.count(b"\n"), "CR": raw.count(b"\r"),
        "sha256": hashlib.sha256(raw).hexdigest(),
        "git_blob": hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest(),
    }


def check(path, expected):
    actual = identity(path)
    for key in KEYS:
        if key in expected:
            assert actual[key] == expected[key], (str(path), key, expected[key], actual[key])
    return actual


def load(path):
    return json.loads(path.read_text())


def write_new(path, data):
    with path.open("x") as handle:
        json.dump(data, handle, ensure_ascii=False, indent=2)
        handle.write("\n")


for name in ("preparation-freeze.json", "source-identities.json", "prior-freezes-verified.json"):
    assert not (PREP / name).exists(), ("Refuse to replace preparation output", name)
evidence = load(PREP / "fixed-tree-evidence.json")
assert evidence["commit"] == REF
trees = {row["kind"]: row for row in evidence["trees"]}
assert evidence["commit_root_tree"] == trees["root"]["sha"]
root_research = next(x for x in trees["root"]["selected_entries"] if x["path"] == "research")
assert root_research["sha"] == trees["research"]["sha"]
for kind, unit_path in (
    ("own", "critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3"),
    ("peer334", "critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4"),
    ("ancestor", "critical-3d-ising-conformal-limit-gpt-6-astra-pro"),
):
    unit = next(x for x in trees["research"]["selected_entries"] if x["path"] == unit_path)
    assert unit["sha"] == trees[kind + "_unit"]["sha"]
    work = next(x for x in trees[kind + "_unit"]["selected_entries"] if x["path"] == "work")
    work_kind = "ancestor_work_reused_cache" if kind == "ancestor" else kind + "_work"
    assert work["sha"] == trees[work_kind]["sha"]
own_input = next(x for x in trees["own_unit"]["selected_entries"] if x["path"] == "input")
assert own_input["sha"] == trees["own_input"]["sha"]

specs = load(PREP / "new-source-specifications.json")
new_sources = []
for row in specs:
    path = Path(row["local_path"])
    assert path.is_relative_to(PREP / "source")
    actual = identity(path)
    assert actual["git_blob"] == row["tool_sha"] == row["leaf"]["sha"]
    assert actual["bytes"] == row["leaf"]["size"] and actual["LF"] == row["LF"]
    assert actual["CR"] == 0
    tree_row = next(x for x in trees["peer334_work"]["selected_entries"] if x["path"] == row["name"])
    assert tree_row == row["leaf"]
    new_sources.append({
        "name": row["name"], "path": str(path.relative_to(PREP)),
        "repository_path": row["repo_path"], "read_ref": REF, "url": row["url"],
        **actual, "fixed_leaf": row["leaf"],
        "actual_read_scope": row["actual_read_scope"],
        "current_actor_role": "old-source reader; no inherited historical authorship or review vote",
    })
assert len(new_sources) == 7 and sum(x["LF"] for x in new_sources) == 1245

old_reuse = load(AGENT / "cms-review-preparation/source-reuse.json")
names = {
    "NFK", "NFK-review", "IH", "IH-review", "OC", "OC-review",
    "LH", "LH-review", "NPF", "NPF-review",
}
reuse_specs = [x for x in old_reuse["records"] if x["name"] in names]
assert len(reuse_specs) == 10
ssg_source_dir = AGENT / "ssg-review-preparation"
ssg_sources = load(ssg_source_dir / "source-identities.json")["source_objects"]
eg_names = {"complete-posterior-energy-comparison.md", "review-complete-posterior-energy-comparison.md"}
eg_rows = [x for x in ssg_sources if Path(x["repo_path"]).name in eg_names]
assert len(eg_rows) == 2
for row in eg_rows:
    reuse_specs.append({
        "name": "EG-review" if Path(row["repo_path"]).name.startswith("review-") else "EG",
        "repo_path": row["repo_path"],
        "existing_local_path": str(ssg_source_dir / row["local_path"]),
        **{key: row[key] for key in KEYS},
        "actual_prior_read_scope": row["read_scope"],
        "prior_freeze": {
            "path": str(ssg_source_dir / "preparation-freeze.json"),
            "sha256": "32e648002bc31e9b394ca5d24044cd7f9bce3bb5c9d6cfef5eef5d4c6ece4bb6",
        },
    })
reused = []
for row in reuse_specs:
    path = Path(row["existing_local_path"])
    actual = check(path, row)
    kind = "ancestor_work_reused_cache" if row["name"].split("-")[0] in {"IH", "OC"} else "own_work"
    leaf = next(x for x in trees[kind]["selected_entries"] if x["path"] == Path(row["repo_path"]).name)
    assert leaf["sha"] == actual["git_blob"] and leaf["size"] == actual["bytes"]
    reused.append({
        "name": row["name"], "existing_local_path": str(path),
        "repository_path": row["repo_path"], "current_identity_ref": REF,
        **actual, "fixed_leaf": leaf, "prior_freeze": row["prior_freeze"],
        "actual_read_scope": row["actual_prior_read_scope"],
        "reading_mode": "Reuse of this actor's complete prior reading; not a fresh body GET",
        "new_local_redisplay": "LF1–129 and LF282–321" if row["name"] == "EG" else "None claimed as a fresh full reread in this preparation",
    })
assert len(reused) == 12 and sum(x["LF"] for x in reused) == 2288

controls = []
for filename, kind in [("AGENTS.md", "root"), ("problem.md", "own_input")]:
    leaf = next(x for x in trees[kind]["selected_entries"] if x["path"] == filename)
    path = AGENT / ("source/AGENTS.md" if filename == "AGENTS.md" else "source/input/problem.md")
    actual = identity(path)
    assert actual["git_blob"] == leaf["sha"] and actual["bytes"] == leaf["size"]
    controls.append({
        "path": str(path), **actual, "fixed_ref": REF, "fixed_leaf": leaf,
        "actual_scope": "Complete 30-LF reread in this preparation" if filename == "AGENTS.md" else "Own earlier complete 18-LF reading reused",
    })

cms_review_path = AGENT / "cms-review/review-freeze.json"
cms_review_id = check(cms_review_path, {
    "sha256": "80a142932b273196f508094ad2bbf6afdc689364954cc400cc6ce552d40b845b",
    "git_blob": "6077a8160536fd7c3cd2fc4af2834a85547f0046", "bytes": 8454, "LF": 261,
})
cms_review = load(cms_review_path)
prior_rows = load(AGENT / "cms-review/final-integrity.json")["prior_packages_unchanged"]
extras = [
    {"label": "CMS_nonauthor_preparation", **cms_review["reviewer_preparation"], "unchanged_bound_files": 5},
    {"label": "CMS_complete_nonauthor_review", "path": str(cms_review_path), **cms_review_id, "unchanged_bound_files": 22},
    {"label": "CMS_author_candidate", **cms_review["reviewed_candidate_freeze"], "unchanged_bound_files": 12},
]
prior_checks = []
for row in prior_rows + extras:
    path = Path(row["path"])
    actual = check(path, row)
    doc = load(path)
    members = doc["bound_files"] if "bound_files" in doc else doc["files"]
    base = AGENT if row["label"] == "MSB_author_candidate" else path.parent
    for member in members:
        check(base / member["path"], member)
    assert len(members) == row["unchanged_bound_files"]
    prior_checks.append({
        "label": row["label"], "path": str(path), **actual,
        "unchanged_bound_files": len(members),
    })
assert len(prior_checks) == 8

ssg_review = load(AGENT / "ssg-review/review-freeze.json")
prior_current = []
for name, path, expected, role in [
    ("SSG-v1 main", AGENT / "ssg-review/received/selected-physical-spins-and-gaussian-observations.md",
     ssg_review["reviewed_main"], "Earlier complete nonauthor review of this candidate"),
    ("Own complete SSG review", AGENT / "ssg-review/complete-independent-review.md",
     ssg_review["main_review"], "Own earlier frozen complete review; no inherited vote"),
]:
    actual = check(path, expected)
    prior_current.append({
        "name": name, "existing_local_path": str(path), **actual,
        "actual_read_scope": "Complete prior reading, reused without a new full display",
        "current_actor_role": role,
        "fixed_ref_publication_asserted": False,
        "identity_basis": "Existing exact SSG candidate and review freezes",
    })
assert sum(x["LF"] for x in prior_current) == 682

primary = load(PREP / "primary-reading.json")
assert primary["url"] == "https://arxiv.org/html/2107.09243v3"
assert len(primary["direct_current_session_opens"]) == 2
assert primary["full_induction_proof_or_whole_paper_claimed"] is False
for key in ("primary_full_text_saved", "primary_PDF_saved", "primary_images_saved", "primary_raw_saved"):
    assert primary[key] is False
assert "new candidate verdict remains null" in (PREP / "preparation.md").read_text()

now = datetime.now(timezone.utc).isoformat()
source_record = {
    "kind": "Fresh-Gaussian preparation actual source identities and reading modes",
    "reviewer": "/root/source_response_route",
    "repository": "TheorySwampland/ising-model", "fixed_ref": REF,
    "new_complete_repository_bodies": new_sources,
    "new_complete_repository_body_count": 7, "new_complete_repository_LF": 1245,
    "reused_complete_repository_bodies": reused,
    "reused_complete_repository_body_count": 12, "reused_complete_repository_LF": 2288,
    "prior_current_SSG_bodies": prior_current, "prior_current_SSG_LF": 682,
    "control_bodies": controls,
    "primary_reading_record": "primary-reading.json",
    "new_primary_full_text_assets": 0,
    "old_deeper_source_reads_inherited": False,
    "new_candidate_body_formula_or_path_received": False,
    "new_candidate_verdict": None,
}
write_new(PREP / "source-identities.json", source_record)
integrity = {
    "kind": "Fresh-Gaussian preparation preservation and source-byte checks",
    "checked_at_utc": now, "prior_packages": prior_checks,
    "new_source_leaf_matches": 7, "reused_repository_leaf_matches": 12,
    "control_leaf_matches": 2, "reused_SSG_body_identities": 2,
    "new_commit_metadata_GETs": 1, "new_tree_metadata_GETs": 8,
    "new_repository_body_GETs": 7, "new_official_primary_opens": 2,
    "primary_raw_or_full_text_assets_saved": 0,
    "mathematical_programs": 0, "received_helpers_executed": 0,
    "python_invocation": "uv run --no-project freeze_preparation.py",
    "repository_mutations": 0, "old_frozen_object_mutations": 0,
}
write_new(PREP / "prior-freezes-verified.json", integrity)
bound = []
for path in sorted(PREP.rglob("*")):
    if path.is_file() and path.name != "preparation-freeze.json":
        bound.append({"path": str(path.relative_to(PREP)), **identity(path)})
freeze = {
    "kind": "Old-source preparation before successor Gaussian/terminal-fresh candidate",
    "reviewer": "/root/source_response_route",
    "frozen_at_utc": now,
    "repository": "TheorySwampland/ising-model", "fixed_ref": REF,
    "prospective_candidate_authors": ["/root/selected_spin_route", "/root"],
    "known_topic": "Original completed Gaussian observation and terminal fresh-observer comparison boundary",
    "prior_current_roles": ["MSB author", "SSG nonauthor reviewer", "CMS nonauthor reviewer"],
    "zero_topic_blindness_claimed": False,
    "successor_candidate_body_or_formulas_received": False,
    "successor_candidate_path_received": False,
    "successor_candidate_proof_contribution": False,
    "successor_candidate_verdict": None,
    "new_complete_repository_bodies": 7, "new_complete_repository_LF": 1245,
    "reused_complete_repository_bodies": 12, "reused_complete_repository_LF": 2288,
    "prior_current_SSG_bodies": 2, "prior_current_SSG_LF": 682,
    "official_primary_scope": "DSS v3 required setup/statements and both Corollary1.3 proofs; no whole induction-proof claim",
    "official_primary_raw_assets_included": 0,
    "mathematical_programs": 0, "received_helpers_executed": 0,
    "old_freezes_unchanged": True, "original_problem_status": "OPEN",
    "files": bound,
}
write_new(PREP / "preparation-freeze.json", freeze)
print(json.dumps({
    "preparation_main": identity(PREP / "preparation.md"),
    "preparation_freeze": identity(PREP / "preparation-freeze.json"),
    "bound_files": len(bound), "new_complete_sources": 7, "new_source_LF": 1245,
    "reused_fixed_sources": 12, "reused_fixed_source_LF": 2288,
    "prior_SSG_bodies": 2, "prior_SSG_LF": 682,
    "prior_packages_unchanged": [(x["label"], x["unchanged_bound_files"]) for x in prior_checks],
    "new_candidate_verdict": None, "new_candidate_contact": False,
}, indent=2))
