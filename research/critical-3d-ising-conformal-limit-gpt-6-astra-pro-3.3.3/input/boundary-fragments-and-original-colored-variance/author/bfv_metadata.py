"""Self-authored BFV metadata only: bytes, copies, immutable identities and tags.

No mathematical calculation, received helper, import from an older packet,
network access, or publication.  Invoke with uv run --no-project python.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import re
import sys

HERE = Path(__file__).resolve().parent
OWN = HERE.parent
ROOT = OWN.parent
BCR = OWN / "next-native-conditional-source-response"
FNC = OWN / "next-hv-weighted-variance-response"
RPF = OWN / "next-irm-minimum-hit-response"
PPD = OWN / "next-four-component-pool"
RREVIEW = ROOT / "oct11-main-frontier-audit/rpf-review"
PREVIEW = ROOT / "oct11-source-response-route/ppd-review"
RACCEPT = OWN / "rpf-review-author-acceptance"
PACCEPT = OWN / "ppd-review-author-acceptance"


def now():
    return datetime.now(timezone.utc).isoformat()


def identity(path):
    data = path.read_bytes()
    data.decode("utf-8")
    return {
        "bytes": len(data), "LF": data.count(b"\n"),
        "CR": data.count(b"\r"), "final_LF": data.endswith(b"\n"),
        "sha256": hashlib.sha256(data).hexdigest(),
        "git_blob": hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest(),
    }


def exclusive_json(path, value):
    with path.open("x", encoding="utf-8", newline="\n") as out:
        out.write(json.dumps(value, ensure_ascii=False, indent=2) + "\n")


def old_rows(doc):
    for key in ("bound_objects", "bound_files", "files"):
        if isinstance(doc.get(key), list):
            return doc[key]
    raise ValueError("No supported explicit bound-object inventory")


OLD = [
    (RPF / "rpf-freeze.json", 37, "cbac80213f3db59e26ab2149b2abc5474ad92699416eab46453a30d7aab3bcd6"),
    (FNC / "fnc-freeze.json", 32, "a28d7e3ed4529daed9501e030d50216c6b850642803e66d0cdc408730edbcddb"),
    (BCR / "bcr-freeze.json", 46, "c28cac06c457b13d7eb4cc006bd7e2f0765fc19eba6594b0f96cf4f689b5378e"),
    (RREVIEW / "review-freeze.json", 62, "787ac448776afc2f5b2e779edd7792481b82dccb86e0570ee657047b3b18cf32"),
    (RACCEPT / "acceptance-freeze.json", 13, "403c23c25930216f14596ab9999b7da2b7c27b5b76b6634cdbe1cd479fa92469"),
    (PPD / "ppd-freeze.json", 48, None),
    (PREVIEW / "review-freeze.json", 74, "f319eb7c27e230637e725b731011b8f632e4814703a25fa85f5513246c2598fd"),
    (PACCEPT / "acceptance-freeze.json", 2, "5c4cf1a46efb42b57cd0f5a6eb48cde1a632d1642644e611d5f85707b337d3af"),
]


def verify_old():
    records = []
    by_path = {}
    for freeze, expected_count, expected_sha in OLD:
        fid = identity(freeze)
        if expected_sha is not None and fid["sha256"] != expected_sha:
            raise ValueError(f"Original freeze changed: {freeze}")
        if freeze == PPD / "ppd-freeze.json":
            if freeze.read_bytes() != (RPF / "sources/ppd-author-freeze.json").read_bytes():
                raise ValueError("PPD original freeze differs from the RPF-bound historical copy")
        doc = json.loads(freeze.read_text(encoding="utf-8"))
        rows = old_rows(doc)
        if len(rows) != expected_count:
            raise ValueError(f"Unexpected bound count: {freeze}: {len(rows)}")
        checks = []
        for row in rows:
            raw_path = row.get("path", row.get("local_path"))
            if raw_path is None:
                raise ValueError(f"Missing path in {freeze}")
            path = Path(raw_path)
            if not path.is_absolute():
                path = freeze.parent / path
            path = path.resolve()
            got = identity(path)
            wanted = row.get("identity", row)
            differences = {k: [wanted[k], got[k]] for k in got if k in wanted and wanted[k] != got[k]}
            if differences:
                raise ValueError(f"Changed old bound {path}: {differences}")
            checks.append({"path": str(path), "identity": got, "mismatches": 0})
            by_path[str(path)] = {"freeze": str(freeze), "identity": got}
        by_path[str(freeze.resolve())] = {"freeze": str(freeze), "identity": fid}
        records.append({"freeze_path": str(freeze), "freeze_identity": fid,
                        "bound_count": len(rows), "mismatches": 0, "checks": checks})
    return records, by_path


def locator_index():
    index = {}
    for manifest in (BCR / "source-manifest.json", FNC / "comparison-source-manifest.json", RPF / "source-manifest.json"):
        doc = json.loads(manifest.read_text(encoding="utf-8"))
        for row in doc["records"]:
            ident = row["identity"]
            historical = list(row.get("inherited_fixed_source_locators", []))
            if row.get("repository_ref"):
                historical.append({k: row[k] for k in ("repository_ref", "repository_path", "source_origin") if k in row})
            for loc in historical:
                rec = dict(loc)
                if "repository_ref" not in rec and "ref" in rec:
                    rec["repository_ref"] = rec["ref"]
                marker = "/blob/" + rec.get("repository_ref", "") + "/"
                if "repository_path" not in rec and marker in rec.get("url", ""):
                    rec["repository_path"] = rec["url"].split(marker, 1)[1]
                rec["inherited_via_manifest"] = str(manifest)
                rec["BFV_scope"] = "Historical fixed-object locator only; no BFV GET or inherited semantic reading."
                index.setdefault(ident["sha256"], []).append(rec)
    return index


def refresh_locators():
    if (HERE / "bfv-freeze.json").exists():
        raise FileExistsError("Cannot refresh metadata after BFV freeze")
    path = HERE / "source-manifest.json"
    doc = json.loads(path.read_text(encoding="utf-8"))
    locators = locator_index()
    for row in doc["records"]:
        if identity(HERE / row["copied_path"]) != row["identity"]:
            raise ValueError("Source changed while refreshing locator metadata")
        row["inherited_fixed_source_locators"] = locators.get(row["identity"]["sha256"], [])
    doc["locator_metadata_refreshed_utc"] = now()
    doc["locator_fields"] = "Preserves nested legacy ref/url and direct repository_ref/repository_path fields from the verified historical records."
    path.write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"source_rows": len(doc["records"]), "source_bytes_changed": 0,
                      "manifest_identity": identity(path)}, indent=2))


SOURCES = []
for name in ("root-agents.md", "own-problem.md", "cfk-main.md", "cfk-review.md",
             "sp-main.md", "sp-review.md", "gm-main.md", "gm-review.md",
             "ppd-main.md", "ppd-review.md", "ppd-roles.md",
             "ppd-author-acceptance.md", "ppd-acceptance-freeze.json",
             "lh-main.md", "lh-review.md", "irm-main.md", "irm-review.md"):
    SOURCES.append((name, BCR / "sources" / name))
for name in ("ccs-main.md", "ccs-review.md"):
    SOURCES.append((name, RPF / "sources" / name))
SOURCES += [
    ("rpf-main.md", RPF / "root-fusion-and-parity-measurable-irm-pool-response.md"),
    ("rpf-roles.md", RPF / "source-reading-and-contributions.md"),
    ("rpf-author-freeze.json", RPF / "rpf-freeze.json"),
    ("rpf-review.md", RREVIEW / "complete-independent-review.md"),
    ("rpf-review-scope.md", RREVIEW / "source-reading-and-scope.md"),
    ("rpf-review-contact.md", RREVIEW / "contact-and-execution.md"),
    ("rpf-review-readback.md", RREVIEW / "final-readback.md"),
    ("rpf-review-freeze.json", RREVIEW / "review-freeze.json"),
    ("rpf-author-acceptance.md", RACCEPT / "selected-author-acceptance.md"),
    ("rpf-acceptance-freeze.json", RACCEPT / "acceptance-freeze.json"),
    ("bcr-main.md", BCR / "boundary-cluster-pairs-in-the-actual-root-response.md"),
    ("bcr-roles.md", BCR / "source-reading-and-contributions.md"),
    ("bcr-author-freeze.json", BCR / "bcr-freeze.json"),
    ("fnc-main.md", FNC / "first-current-fk-completion-and-native-variance-comparison.md"),
    ("fnc-roles.md", FNC / "source-reading-and-contributions.md"),
    ("fnc-author-freeze.json", FNC / "fnc-freeze.json"),
    ("hv-main.md", FNC / "sources/history-variance-loss.md"),
    ("hv-review.md", FNC / "sources/history-variance-loss-review.md"),
]


def prepare():
    if (HERE / "sources").exists():
        raise FileExistsError("BFV sources already exists; preparation will not overwrite it")
    records, verified = verify_old()
    locators = locator_index()
    original_checks = []
    for name, old in SOURCES:
        old = old.resolve()
        if str(old) not in verified:
            raise ValueError(f"Source lacks a verified explicit old bound: {old}")
        original_checks.append((name, old, identity(old)))
    (HERE / "sources").mkdir()
    copies = []
    for name, old, ident in original_checks:
        target = HERE / "sources" / name
        with target.open("xb") as out:
            out.write(old.read_bytes())
        if target.read_bytes() != old.read_bytes():
            raise ValueError(f"Copy mismatch: {name}")
        copies.append({"copied_path": str(target.relative_to(HERE)),
                       "original_readonly_path": str(old), "identity": ident,
                       "exact_copy_mismatches": 0,
                       "checked_original_binding": verified[str(old)],
                       "inherited_fixed_source_locators": locators.get(ident["sha256"], []),
                       "semantic_scope": "See source-reading-and-contributions.md; byte verification is not a semantic or independent review claim."})
    exclusive_json(HERE / "source-manifest.json", {
        "candidate": "BFV-v1", "author": "/root/selected_spin_route",
        "created_utc": now(), "source_count": len(copies), "new_GET": 0,
        "copied_freezes_keep_original_roots": True, "records": copies,
    })
    exclusive_json(HERE / "old-object-integrity.json", {
        "candidate": "BFV-v1", "created_utc": now(),
        "verification_type": "Self-authored byte metadata, not semantic reading or mathematics",
        "old_freezes_checked": len(records),
        "old_bound_objects_checked": sum(r["bound_count"] for r in records),
        "old_object_mismatches": 0, "old_objects_written": 0, "records": records,
    })
    print(json.dumps({"source_copies": len(copies), "copy_mismatches": 0,
                      "old_freezes": len(records), "old_bound_objects": sum(r["bound_count"] for r in records),
                      "old_mismatches": 0, "main_identity": identity(HERE / "boundary-fragments-and-the-original-colored-fk-variance-budget.md")}, indent=2))


def inventory():
    for path in sorted(HERE.iterdir()):
        if path.is_file():
            print(json.dumps({"path": path.name, **identity(path)}, ensure_ascii=False))
    main = (HERE / "boundary-fragments-and-the-original-colored-fk-variance-budget.md").read_text(encoding="utf-8")
    print(json.dumps({"formula_tags": re.findall(r"\\tag\{(BFV\d+)\}", main)}))


def freeze():
    if (HERE / "bfv-freeze.json").exists():
        raise FileExistsError("BFV already frozen")
    required = ["boundary-fragments-and-the-original-colored-fk-variance-budget.md",
                "source-reading-and-contributions.md", "complete-independent-review-request.md",
                "execution-record.md", "author-readback.md", "opening-contact.json",
                "source-manifest.json", "old-object-integrity.json", "bfv_metadata.py"]
    for name in required:
        if not (HERE / name).is_file():
            raise FileNotFoundError(name)
    old, _ = verify_old()
    manifest = json.loads((HERE / "source-manifest.json").read_text(encoding="utf-8"))
    for row in manifest["records"]:
        current = HERE / row["copied_path"]
        original = Path(row["original_readonly_path"])
        if current.read_bytes() != original.read_bytes() or identity(current) != row["identity"]:
            raise ValueError(f"Changed BFV source: {current}")
    main = (HERE / required[0]).read_text(encoding="utf-8")
    tags = re.findall(r"\\tag\{(BFV\d+)\}", main)
    if tags != [f"BFV{k}" for k in range(1, 25)]:
        raise ValueError("Unexpected formula inventory")
    paths = [HERE / n for n in required] + [HERE / row["copied_path"] for row in manifest["records"]]
    bound = [{"path": str(p.relative_to(HERE)), **identity(p)} for p in sorted(paths)]
    exclusive_json(HERE / "bfv-freeze.json", {
        "candidate": "BFV-v1", "author": "/root/selected_spin_route", "frozen_at_utc": now(),
        "status": "AUTHOR_FROZEN_UNREVIEWED", "independent_review_verdicts": [],
        "new_proof_contributors": ["/root/selected_spin_route"],
        "root_contribution": "Formation-stage recipient and scope-check requester; no new BFV proof step or vote.",
        "original_problem_status": "OPEN", "RPF_final_review_received_and_author_accepted": True,
        "FNC_and_BCR_final_review_received": False, "MGC_MCE_RG_bodies_read": False,
        "main": {"path": required[0], **identity(HERE / required[0])},
        "formula_tags": tags, "complete_review_request_groups": 10,
        "source_count": len(manifest["records"]), "source_copy_mismatches": 0,
        "old_freezes_verified": len(old), "old_bound_objects_verified": sum(r["bound_count"] for r in old),
        "old_object_mismatches": 0, "mathematical_programs": 0,
        "received_helpers_executed_or_imported": 0, "new_repository_GET": 0, "new_primary_GET": 0,
        "remote_writes": 0, "other_unit_writes": 0, "bound_count": len(bound), "bound_objects": bound,
    })
    doc = json.loads((HERE / "bfv-freeze.json").read_text(encoding="utf-8"))
    for row in doc["bound_objects"]:
        if identity(HERE / row["path"]) != {k: row[k] for k in identity(HERE / row["path"])}:
            raise ValueError(f"Post-freeze mismatch: {row['path']}")
    print(json.dumps({"freeze_identity": identity(HERE / "bfv-freeze.json"),
                      "bound_count": len(bound), "post_freeze_mismatches": 0,
                      "main_identity": identity(HERE / required[0])}, indent=2))


if __name__ == "__main__":
    {"prepare": prepare, "refresh_locators": refresh_locators, "inventory": inventory, "freeze": freeze}[sys.argv[1]]()
