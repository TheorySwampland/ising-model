"""Self-written identity/copy metadata only. No mathematical computation."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

ROOT = Path("/workspace/scratch/028fc82c1e64")
AUTHOR = ROOT / "oct11-selected-spin-route"
HERE = AUTHOR / "next-even-variance-actual-selector"

def identity(path):
    data = path.read_bytes()
    data.decode("utf-8")
    return {
        "bytes": len(data), "LF": data.count(b"\n"), "CR": data.count(b"\r"),
        "final_LF": data.endswith(b"\n"),
        "sha256": hashlib.sha256(data).hexdigest(),
        "git_blob": hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest(),
    }

frozen_specs = {
    "WPV": (AUTHOR / "next-whole-pool-colored-variance/wpv-freeze.json",
            "73d71693d0357960fa03fa0b7e22fd2bf360300ecd9330459413fb2a8d8752d0"),
    "BFV": (AUTHOR / "next-boundary-pair-mass-budget/bfv-freeze.json",
            "3eefcfb2f639cd24a95e95e844b513cd96c31a25eca2934c5f9d57a00935bc16"),
    "BFV-review": (ROOT / "oct11-source-response-route/bfv-review/review-freeze.json",
                   "9adba01d39697c21c5a9aab1c3b15d7c4c5af6970e5ec7dab5ae37ba3d51a995"),
    "BFV-acceptance": (AUTHOR / "bfv-review-author-acceptance/acceptance-freeze.json",
                       "fb9e7ed902f3cecdeb3701df2ce40eae1b9a9bb7b353c846e8b69c40e3b8c8d9"),
    "WPV-acceptance": (AUTHOR / "wpv-review-author-acceptance/acceptance-freeze.json",
                       "76fbc4830edb809cb3da4b31868f9e7141ff55a19009b1502829d416a028a4f3"),
    "EIV": (AUTHOR / "next-original-colored-variance-comparison/candidate-freeze.json",
            "f33d1f2eeb51eb16b17a3a7cd1c5163f435d358d745c5c885c317440b4eb51b6"),
}
frozen = {}
freeze_checks = []
for label, (path, expected) in frozen_specs.items():
    actual = identity(path)
    assert actual["sha256"] == expected, (label, "freeze identity")
    frozen[label] = (path, json.loads(path.read_text()))
    freeze_checks.append({"label": label, "path": str(path), **actual, "differences": []})

def checked_member(label, source):
    path, manifest = frozen[label]
    matched = []
    rows = manifest["bound"] if label == "EIV" else manifest["bound_objects"]
    for row in rows:
        candidate = Path(row["path"])
        if not candidate.is_absolute():
            candidate = path.parent / candidate
        if candidate.resolve() == source.resolve():
            matched.append(row)
    assert len(matched) == 1, (label, str(source), "unique frozen member")
    actual = identity(source)
    compared_fields = []
    for key, value in actual.items():
        bound_key = {"LF": "lf", "CR": "cr"}.get(key, key) if label == "EIV" else key
        if label == "EIV" and key == "final_LF":
            continue  # This older manifest does not bind this derived metadata field.
        assert matched[0][bound_key] == value, (label, str(source), key)
        compared_fields.append(bound_key)
    return {"authority": label, "authority_freeze": str(path), "original_path": str(source),
            "original_frozen_member": matched[0]["path"], "compared_bound_fields": compared_fields,
            **actual, "differences": []}

copies = []
wpv_source = AUTHOR / "next-whole-pool-colored-variance/sources"
for stem in ("cfk", "ccs", "ssg"):
    for kind in ("main", "review"):
        copies.append((f"{stem}-{kind}.md", wpv_source / f"{stem}-{kind}.md", "WPV"))
copies.extend([
    ("bfv-main.md", AUTHOR / "next-boundary-pair-mass-budget/boundary-fragments-and-the-original-colored-fk-variance-budget.md", "BFV"),
    ("bfv-review.md", ROOT / "oct11-source-response-route/bfv-review/complete-independent-review.md", "BFV-acceptance"),
    ("root-agents.md", wpv_source / "root-agents.md", "WPV"),
    ("own-problem.md", wpv_source / "own-problem.md", "WPV"),
])
assert not (HERE / "sources").exists(), "Do not replace an existing source directory"
checked = []
for name, source, label in copies:
    row = checked_member(label, source)
    row["copy_path"] = "sources/" + name
    checked.append(row)
investigated = []
for name, source, label, scope in [
    ("RPF", wpv_source / "rpf-main.md", "WPV", "Full 294 LF reread in this stage; original completion boundary, not a new proof premise."),
    ("LH", wpv_source / "lh-main.md", "WPV", "Full 209 LF reread in this stage; terminal-score obstruction, not a new proof premise."),
    ("GA", AUTHOR / "next-original-colored-variance-comparison/sources/ga-main.md", "EIV", "New targeted reread LF234-327; old full main/review reading predates EIV. Distinct 64-vertex posterior-covariance calibration; no certificate executed."),
    ("WPV-main", AUTHOR / "next-whole-pool-colored-variance/whole-pool-response-and-colored-fk-variance.md", "WPV", "Previously authored and fully received with independent review; motivation and scope only."),
]:
    row = checked_member(label, source)
    row.update({"label": name, "actual_reading_scope": scope, "mathematical_premise_of_GCV_limit": False})
    investigated.append(row)

(HERE / "sources").mkdir()
for row in checked:
    source = Path(row["original_path"])
    target = HERE / row["copy_path"]
    target.write_bytes(source.read_bytes())
    assert identity(target) == identity(source)
report = {
    "kind": "GCV source identity and exact-copy preparation, metadata only",
    "actor": "/root/selected_spin_route",
    "executed_utc": datetime.now(timezone.utc).isoformat(),
    "copies": checked, "copy_count": len(checked),
    "investigated_not_new_math_premises": investigated,
    "freeze_identity_checks": freeze_checks,
    "direct_member_checks": len(checked) + len(investigated),
    "old_full_manifests_reverified": False,
    "ancestor_verification_inherited": False,
    "identity_differences": 0,
    "new_remote_GET": 0, "received_helpers_execution_import_source": 0,
    "mathematical_programs": 0, "remote_or_peer_writes": 0,
}
(HERE / "source-identities.json").write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n")
print(json.dumps({"copies": len(checked), "direct_members": report["direct_member_checks"],
                  "freeze_identities": len(freeze_checks), "differences": 0,
                  "executed_utc": report["executed_utc"]}))
