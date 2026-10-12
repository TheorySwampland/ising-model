"""Self-written WPV metadata only; no mathematical calculation or received import."""
from pathlib import Path
from datetime import datetime, timezone
import argparse
import hashlib
import json
import re

WORKSPACE = Path("/workspace/scratch/028fc82c1e64")
OWN = WORKSPACE / "oct11-selected-spin-route"
HERE = OWN / "next-whole-pool-colored-variance"
BFV = OWN / "next-boundary-pair-mass-budget"
RPF = OWN / "next-irm-minimum-hit-response"
ROOT = WORKSPACE / "oct11-root-continuation"
MAIN = "whole-pool-response-and-colored-fk-variance.md"
FREEZES = [
    (ROOT / "whole-pool-variance-formation-freeze.json",
     "a4117a5f01846c04c292ea84b65d26840850bd18671144e9895c078f010a628a"),
    (BFV / "bfv-freeze.json",
     "3eefcfb2f639cd24a95e95e844b513cd96c31a25eca2934c5f9d57a00935bc16"),
    (RPF / "rpf-freeze.json",
     "cbac80213f3db59e26ab2149b2abc5474ad92699416eab46453a30d7aab3bcd6"),
    (WORKSPACE / "oct11-main-frontier-audit/rpf-review/review-freeze.json",
     "787ac448776afc2f5b2e779edd7792481b82dccb86e0570ee657047b3b18cf32"),
    (OWN / "rpf-review-author-acceptance/acceptance-freeze.json",
     "403c23c25930216f14596ab9999b7da2b7c27b5b76b6634cdbe1cd479fa92469"),
    (OWN / "fnc-review-author-acceptance/acceptance-freeze.json",
     "87f0a8b072d5a4a7550d1dcbbb54d9d0a1b97f3ab0776365f720bb4815e6c337"),
    (OWN / "ppd-review-author-acceptance/acceptance-freeze.json",
     "5c4cf1a46efb42b57cd0f5a6eb48cde1a632d1642644e611d5f85707b337d3af"),
]


def now():
    return datetime.now(timezone.utc).isoformat()


def identity(path):
    raw = path.read_bytes()
    return {
        "bytes": len(raw),
        "LF": raw.count(b"\n"),
        "CR": raw.count(b"\r"),
        "final_LF": raw.endswith(b"\n"),
        "sha256": hashlib.sha256(raw).hexdigest(),
        "git_blob": hashlib.sha1(
            b"blob " + str(len(raw)).encode() + b"\0" + raw
        ).hexdigest(),
    }


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def write_new(name, value):
    with (HERE / name).open("x", encoding="utf-8", newline="\n") as stream:
        json.dump(value, stream, ensure_ascii=False, indent=2)
        stream.write("\n")


def verify_old():
    output, index = [], {}
    for path, expected_sha in FREEZES:
        fid = identity(path)
        if fid["sha256"] != expected_sha:
            raise RuntimeError(f"Old freeze identity differs: {path}")
        doc = load(path)
        key = "bound_objects" if "bound_objects" in doc else "bound_files"
        rows = []
        index[str(path)] = {"identity": fid, "bound_in": str(path)}
        for record in doc[key]:
            item = Path(record["path"])
            actual_path = item if item.is_absolute() else path.parent / item
            got = identity(actual_path)
            expected = {k: record[k] for k in got if k in record}
            differences = {k: [v, got[k]] for k, v in expected.items() if got[k] != v}
            if differences:
                raise RuntimeError(f"Old binding differs: {actual_path}: {differences}")
            rows.append({"original_path": str(actual_path), **got, "differences": {}})
            index[str(actual_path)] = {"identity": got, "bound_in": str(path)}
        output.append({
            "original_freeze": str(path),
            "identity": fid,
            "binding_key": key,
            "bound_count": len(rows),
            "records": rows,
            "mismatches": 0,
        })
    return output, index


def compact_locators(record):
    found = {}
    for item in record.get("inherited_fixed_source_locators", []):
        ref = item.get("repository_ref")
        path = item.get("repository_path")
        if ref and path:
            found[(ref, path)] = {
                "repository_ref": ref,
                "repository_path": path,
                "status": "Inherited fixed-object locator; no WPV GET or inherited reading.",
            }
    return list(found.values())


def stage():
    old_checks, verified = verify_old()
    manifests = {
        BFV: load(BFV / "source-manifest.json"),
        RPF: load(RPF / "source-manifest.json"),
    }
    records_by_name = {}
    for folder, doc in manifests.items():
        for row in doc["records"]:
            relative = row.get("copied_path", row.get("local_path"))
            records_by_name[(folder, Path(relative).name)] = row
    shared = [
        "root-agents.md", "own-problem.md",
        "cfk-main.md", "cfk-review.md", "ccs-main.md", "ccs-review.md",
        "sp-main.md", "sp-review.md", "gm-main.md", "gm-review.md",
        "ppd-main.md", "ppd-review.md", "ppd-roles.md",
        "ppd-author-acceptance.md", "ppd-acceptance-freeze.json",
        "lh-main.md", "lh-review.md", "irm-main.md", "irm-review.md",
        "rpf-main.md", "rpf-review.md", "rpf-roles.md",
        "rpf-author-freeze.json", "rpf-review-freeze.json",
        "rpf-author-acceptance.md", "rpf-acceptance-freeze.json",
    ]
    specifications = [(name, BFV / "sources" / name, BFV) for name in shared]
    specifications += [
        ("ssg-main.md", RPF / "sources/ssg-main.md", RPF),
        ("ssg-review.md", RPF / "sources/ssg-review.md", RPF),
        ("ssg-roles.md", RPF / "sources/ssg-roles.md", RPF),
        ("bfv-main.md", BFV / "boundary-fragments-and-the-original-colored-fk-variance-budget.md", None),
        ("bfv-roles.md", BFV / "source-reading-and-contributions.md", None),
        ("bfv-author-freeze.json", BFV / "bfv-freeze.json", None),
        ("root-formation.md", ROOT / "whole-pool-variance-formation.md", None),
        ("root-formation-freeze.json", ROOT / "whole-pool-variance-formation-freeze.json", None),
        ("fnc-author-acceptance.md", OWN / "fnc-review-author-acceptance/selected-author-acceptance.md", None),
        ("fnc-acceptance-freeze.json", OWN / "fnc-review-author-acceptance/acceptance-freeze.json", None),
    ]
    source_dir = HERE / "sources"
    source_dir.mkdir(exist_ok=False)
    copies = []
    for name, original, previous_folder in specifications:
        bound = verified[str(original)]
        original_id = identity(original)
        if original_id != bound["identity"]:
            raise RuntimeError(f"Original changed during staging: {original}")
        target = source_dir / name
        with target.open("xb") as stream:
            stream.write(original.read_bytes())
        if target.read_bytes() != original.read_bytes():
            raise RuntimeError(f"Source copy differs: {target}")
        previous = records_by_name.get((previous_folder, original.name), {})
        row = {
            "copied_path": str(target.relative_to(HERE)),
            "original_readonly_path": str(original),
            "identity": original_id,
            "original_binding": bound["bound_in"],
            "source_copy_mismatches": 0,
            "upstream_readonly_path": previous.get("original_readonly_path"),
            "inherited_fixed_source_locators": compact_locators(previous),
            "prior_manifest": str(previous_folder / "source-manifest.json") if previous_folder else None,
            "semantic_scope": "Per-object actual personal reading and roles are in source-reading-and-contributions.md.",
        }
        if name.endswith("freeze.json"):
            originals = [p for p, _ in FREEZES if identity(p) == original_id]
            row["freeze_original_root"] = str(originals[0].parent) if originals else None
            row["copied_freeze_not_rebased"] = True
        copies.append(row)
    write_new("source-manifest.json", {
        "candidate": "WPV-v1",
        "proof_authors": ["/root", "/root/selected_spin_route"],
        "created_utc": now(),
        "source_count": len(copies),
        "new_repository_GET": False,
        "new_primary_GET": False,
        "records": copies,
        "copied_freezes_keep_original_roots": True,
        "byte_verification_is_not_semantic_reading_or_review": True,
    })
    write_new("old-object-integrity.json", {
        "candidate": "WPV-v1",
        "checked_utc": now(),
        "self_written_metadata_only": True,
        "freezes_verified": len(old_checks),
        "bound_objects_verified": sum(x["bound_count"] for x in old_checks),
        "mismatches": 0,
        "received_helpers_executed_or_imported": False,
        "mathematical_programs": False,
        "checks": old_checks,
    })
    print(json.dumps({
        "source_count": len(copies),
        "old_freezes_verified": len(old_checks),
        "old_bound_verified": sum(x["bound_count"] for x in old_checks),
        "mismatches": 0,
        "main": identity(HERE / MAIN),
    }, ensure_ascii=False, indent=2))


def freeze():
    manifest = load(HERE / "source-manifest.json")
    for row in manifest["records"]:
        copied = HERE / row["copied_path"]
        original = Path(row["original_readonly_path"])
        if identity(copied) != row["identity"] or identity(original) != row["identity"]:
            raise RuntimeError(f"Source changed before freeze: {copied}")
    for path, expected_sha in FREEZES:
        if identity(path)["sha256"] != expected_sha:
            raise RuntimeError(f"Old freeze changed before WPV freeze: {path}")
    tags = re.findall(r"\\tag\{WPV(\d+)\}", (HERE / MAIN).read_text())
    if tags != [str(i) for i in range(1, 35)]:
        raise RuntimeError(f"Unexpected formula-label metadata: {tags}")
    required = [
        "source-reading-and-contributions.md",
        "complete-independent-review-request.md",
        "execution-record.md",
        "author-readback.md",
    ]
    for name in required:
        if not (HERE / name).is_file():
            raise RuntimeError(f"Missing own record: {name}")
    bound = [
        {"path": str(p.relative_to(HERE)), **identity(p)}
        for p in sorted(HERE.rglob("*")) if p.is_file()
    ]
    prior = load(HERE / "old-object-integrity.json")
    write_new("wpv-freeze.json", {
        "candidate": "WPV-v1",
        "unit": "Ising 3.3.3",
        "frozen_utc": now(),
        "proof_authors": ["/root", "/root/selected_spin_route"],
        "status": "Author candidate; complete independent review requested.",
        "independent_review_verdicts": 0,
        "root_role": "Coauthor: frozen four-sign reduction and source-biased Cauchy chain; not reviewer.",
        "selected_role": "Coauthor: full expansion, sign calibration, logarithmic strengthening and limits; not reviewer.",
        "original_problem_status": "OPEN",
        "BFV_review_status_at_initial_contact": "Independent preparation underway; no final review.",
        "late_BFV_preparation_freeze": "Reported by root after draft; no WPV or BFV review verdict adopted.",
        "FNC_late_publication": "Reported by root: 85bf7251f13083d5a2e9e1cdb3b36008f74c8020; no new WPV GET.",
        "MCE_MGC_RG_bodies_read": False,
        "main": {"path": MAIN, **identity(HERE / MAIN)},
        "formula_tags": ["WPV" + t for t in tags],
        "complete_review_request_groups": 10,
        "source_count": manifest["source_count"],
        "source_copy_mismatches": 0,
        "old_freezes_verified": prior["freezes_verified"],
        "old_bound_objects_verified": prior["bound_objects_verified"],
        "old_object_mismatches": 0,
        "received_helpers_executed_or_imported": False,
        "mathematical_programs": False,
        "new_repository_GET": False,
        "new_primary_GET": False,
        "remote_writes": False,
        "other_unit_writes": False,
        "bound_count": len(bound),
        "bound_objects": bound,
    })
    print(json.dumps({
        "main": identity(HERE / MAIN),
        "freeze": identity(HERE / "wpv-freeze.json"),
        "bound_count": len(bound),
    }, ensure_ascii=False, indent=2))


def verify():
    doc = load(HERE / "wpv-freeze.json")
    for row in doc["bound_objects"]:
        path = HERE / row["path"]
        if identity(path) != {k: row[k] for k in identity(path)}:
            raise RuntimeError(f"New frozen object differs: {path}")
    actual_set = {str(p.relative_to(HERE)) for p in HERE.rglob("*") if p.is_file()}
    expected_set = {x["path"] for x in doc["bound_objects"]} | {"wpv-freeze.json"}
    if actual_set != expected_set:
        raise RuntimeError("Frozen WPV file-set difference")
    print(json.dumps({
        "verified_bound": len(doc["bound_objects"]),
        "files_including_freeze": len(actual_set),
        "mismatches": 0,
        "freeze": identity(HERE / "wpv-freeze.json"),
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=["stage", "freeze", "verify"])
    arguments = parser.parse_args()
    {"stage": stage, "freeze": freeze, "verify": verify}[arguments.mode]()
