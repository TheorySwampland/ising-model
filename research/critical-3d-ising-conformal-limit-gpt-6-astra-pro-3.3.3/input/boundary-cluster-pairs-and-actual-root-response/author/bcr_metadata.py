"""Self-authored byte/locator bookkeeping only; no mathematical computation."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import re
import sys

OWN = Path("/workspace/scratch/028fc82c1e64/oct11-selected-spin-route")
BASE = OWN / "next-native-conditional-source-response"
RPF = OWN / "next-irm-minimum-hit-response"
FNC = OWN / "next-hv-weighted-variance-response"
PPD = OWN / "next-four-component-pool"
FCC = OWN / "next-augmentation-pool-observation"
AUDIT = Path("/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit")
MAIN = BASE / "boundary-cluster-pairs-in-the-actual-root-response.md"

SOURCES = {
    "root-agents.md": RPF / "sources/root-agents.md",
    "own-problem.md": RPF / "sources/own-problem.md",
    "cfk-main.md": RPF / "sources/cfk-main.md",
    "cfk-review.md": RPF / "sources/cfk-review.md",
    "ssg-main.md": RPF / "sources/ssg-main.md",
    "ssg-review.md": RPF / "sources/ssg-review.md",
    "ssg-roles.md": RPF / "sources/ssg-roles.md",
    "cms-main.md": RPF / "sources/cms-main.md",
    "cms-review.md": RPF / "sources/cms-review.md",
    "sp-main.md": RPF / "sources/sp-main.md",
    "sp-review.md": RPF / "sources/sp-review.md",
    "gm-main.md": RPF / "sources/gm-main.md",
    "gm-review.md": RPF / "sources/gm-review.md",
    "mpc-main.md": RPF / "sources/mpc-main.md",
    "mpc-review.md": RPF / "sources/mpc-review.md",
    "mpc-roles.md": RPF / "sources/mpc-roles.md",
    "ppd-main.md": RPF / "sources/ppd-main.md",
    "ppd-roles.md": RPF / "sources/ppd-roles.md",
    "ppd-review.md": FNC / "sources/ppd-review.md",
    "ppd-author-acceptance.md": OWN / "ppd-review-author-acceptance/selected-author-acceptance.md",
    "ppd-acceptance-freeze.json": OWN / "ppd-review-author-acceptance/acceptance-freeze.json",
    "fcc-main.md": FCC / "augmentation-certificate-decay-and-four-component-pool-response.md",
    "fcc-review.md": AUDIT / "fcc-review/complete-independent-review.md",
    "fcc-author-acceptance.md": OWN / "fcc-review-author-acceptance/selected-author-acceptance.md",
    "fcc-acceptance-freeze.json": OWN / "fcc-review-author-acceptance/acceptance-freeze.json",
    "lh-main.md": RPF / "sources/lh-main.md",
    "lh-review.md": RPF / "sources/lh-review.md",
    "irm-main.md": RPF / "sources/irm-main.md",
    "irm-review.md": RPF / "sources/irm-review.md",
    "rpf-main.md": RPF / "root-fusion-and-parity-measurable-irm-pool-response.md",
    "rpf-roles.md": RPF / "source-reading-and-contributions.md",
    "rpf-freeze.json": RPF / "rpf-freeze.json",
    "rpf-source-manifest.json": RPF / "source-manifest.json",
    "fnc-main.md": FNC / "first-current-fk-completion-and-native-variance-comparison.md",
    "fnc-roles.md": FNC / "source-reading-and-contributions.md",
    "fnc-freeze.json": FNC / "fnc-freeze.json",
    "fnc-source-manifest.json": FNC / "comparison-source-manifest.json",
}
MANIFEST_INPUTS = [
    RPF / "source-manifest.json",
    FNC / "comparison-source-manifest.json",
    PPD / "ppd-source-manifest.json",
]
OLD_FREEZES = [
    RPF / "rpf-freeze.json",
    FNC / "fnc-freeze.json",
    PPD / "ppd-freeze.json",
    FCC / "fcc-freeze.json",
    OWN / "ppd-review-author-acceptance/acceptance-freeze.json",
    OWN / "fcc-review-author-acceptance/acceptance-freeze.json",
]

def stamp():
    return datetime.now(timezone.utc).isoformat()

def identity(path):
    b = path.read_bytes()
    return {
        "bytes": len(b),
        "LF": b.count(b"\n"),
        "CR": b.count(b"\r"),
        "final_LF": b.endswith(b"\n"),
        "sha256": hashlib.sha256(b).hexdigest(),
        "git_blob": hashlib.sha1(
            b"blob " + str(len(b)).encode() + b"\0" + b
        ).hexdigest(),
    }

def write_new_or_same(path, payload):
    b = (json.dumps(payload, ensure_ascii=False, indent=2) + "\n").encode()
    if path.exists():
        if path.read_bytes() != b:
            raise RuntimeError("refuse differing overwrite: " + str(path))
    else:
        path.write_bytes(b)

def bound_rows(data):
    for key in ("bound_objects", "bound_files", "files"):
        if key in data:
            return key, data[key]
    raise KeyError("no bound-row key")

def check_freeze(path):
    data = json.loads(path.read_text())
    schema, rows = bound_rows(data)
    out = []
    for row in rows:
        rel = row.get("path", row.get("local_path"))
        if rel is None:
            raise KeyError("missing path in bound row")
        p = Path(rel)
        if not p.is_absolute():
            p = path.parent / p
        expected = row.get("identity", row)
        actual = identity(p)
        mismatches = {
            key: {"expected": expected[key], "actual": actual[key]}
            for key in actual if key in expected and actual[key] != expected[key]
        }
        out.append({"path": str(p), "actual": actual, "mismatches": mismatches})
    if any(row["mismatches"] for row in out):
        raise RuntimeError("old freeze mismatch: " + str(path))
    return {
        "freeze_path": str(path), "freeze_identity": identity(path),
        "schema": schema, "bound_count": len(out),
        "mismatch_count": 0, "records": out,
    }

def inherited_locators():
    result = {}
    for path in MANIFEST_INPUTS:
        d = json.loads(path.read_text())
        for row in d.get("records", d.get("sources", [])):
            ident = row.get("identity", {})
            sha = ident.get("sha256")
            if not sha:
                continue
            locs = list(row.get("inherited_fixed_source_locators", []))
            if row.get("repository_ref") and row.get("repository_path"):
                locs.append({
                    "repository_ref": row["repository_ref"],
                    "repository_path": row["repository_path"],
                    "recorded_in": str(path),
                    "status": "inherited immutable binding; no BCR GET",
                })
            if locs:
                bucket = result.setdefault(sha, [])
                for loc in locs:
                    if loc not in bucket:
                        bucket.append(loc)
    return result

def prepare():
    if (BASE / "bcr-freeze.json").exists():
        raise RuntimeError("candidate already frozen")
    missing = [str(p) for p in SOURCES.values() if not p.is_file()]
    if missing:
        raise FileNotFoundError(json.dumps(missing))
    locs = inherited_locators()
    srcdir = BASE / "sources"
    srcdir.mkdir(exist_ok=True)
    records = []
    for name, origin in SOURCES.items():
        target = srcdir / name
        b = origin.read_bytes()
        if target.exists():
            if target.read_bytes() != b:
                raise RuntimeError("different existing source copy: " + name)
        else:
            target.write_bytes(b)
        ident = identity(target)
        records.append({
            "copied_path": str(target.relative_to(BASE)),
            "original_readonly_path": str(origin),
            "identity": ident,
            "exact_copy_mismatches": 0,
            "inherited_fixed_source_locators": locs.get(ident["sha256"], []),
            "source_note": (
                "Exact author-frozen source; pending independent review at BCR formation."
                if name.startswith(("rpf-", "fnc-"))
                else "Read-only earlier source or later formally received review/acceptance; see scope ledger."
            ),
        })
    old = [check_freeze(p) for p in OLD_FREEZES]
    manifest = {
        "candidate": "BCR-v1", "author": "/root/selected_spin_route",
        "created_utc": stamp(), "source_count": len(records),
        "records": records, "new_repository_GETs": 0, "new_primary_GETs": 0,
        "MGC_body_or_review_read": False, "MCE_read": False, "RG_read_or_adopted": False,
        "mathematical_programs": 0, "received_helpers_executed_or_imported": False,
        "remote_writes": 0, "nested_packet_scope": (
            "Copied bodies and manifests are exact subsets. Nested freezes still refer "
            "to their unchanged original directories; this is not a claim that every "
            "member of every nested package is copied or newly semantically read."
        ),
    }
    write_new_or_same(BASE / "source-manifest.json", manifest)
    write_new_or_same(BASE / "old-object-integrity.json", {
        "created_utc": stamp(), "author": "/root/selected_spin_route",
        "role": "byte verification only, not a new semantic review",
        "old_freeze_count": len(old),
        "old_bound_count": sum(x["bound_count"] for x in old),
        "mismatch_count": 0, "checks": old,
    })
    print(json.dumps({
        "source_copies": len(records),
        "old_freezes": len(old), "old_bound": sum(x["bound_count"] for x in old),
        "mismatches": 0, "main_identity": identity(MAIN),
    }))

def verify():
    manifest = json.loads((BASE / "source-manifest.json").read_text())
    checks = []
    for row in manifest["records"]:
        p = BASE / row["copied_path"]
        same = identity(p) == row["identity"]
        same_origin = p.read_bytes() == Path(row["original_readonly_path"]).read_bytes()
        if not same or not same_origin:
            raise RuntimeError("source identity mismatch: " + str(p))
        checks.append(row["copied_path"])
    old = [check_freeze(p) for p in OLD_FREEZES]
    tags = re.findall(r"\\tag\{(BCR\d+)\}", MAIN.read_text())
    expected = ["BCR" + str(i) for i in range(1, 29)]
    if tags != expected:
        raise RuntimeError("unexpected textual formula tags: " + repr(tags))
    for name in [
        "source-reading-and-contributions.md", "complete-independent-review-request.md",
        "author-readback.md", "execution-record.md",
    ]:
        if not (BASE / name).is_file():
            raise FileNotFoundError(name)
    out = {
        "source_copies_checked": len(checks),
        "old_freezes_checked": len(old),
        "old_bound_checked": sum(x["bound_count"] for x in old),
        "mismatches": 0, "main_identity": identity(MAIN),
        "textual_formula_tags": tags,
    }
    print(json.dumps(out))
    return out

def freeze():
    path = BASE / "bcr-freeze.json"
    if path.exists():
        raise RuntimeError("refuse to modify frozen candidate")
    check = verify()
    rows = []
    for p in sorted(BASE.rglob("*")):
        if p.is_file() and p != path:
            rows.append({"path": str(p.relative_to(BASE)), **identity(p)})
    data = {
        "candidate": "BCR-v1",
        "author": "/root/selected_spin_route",
        "frozen_at_utc": stamp(),
        "independent_verdicts": [],
        "RPF_independent_review_received": False,
        "FNC_independent_review_received": False,
        "complete_review_request_groups": 10,
        "formula_tags": check["textual_formula_tags"],
        "main": {"path": str(MAIN.relative_to(BASE)), **identity(MAIN)},
        "bound_count": len(rows),
        "bound_objects": rows,
        "old_bound_verified": check["old_bound_checked"],
        "old_bound_mismatches": 0,
        "original_problem": "OPEN",
        "root_only_remote_publication": True,
        "mathematical_programs": 0,
        "received_helpers_executed_or_imported": False,
        "MGC_body_review_MCE_and_RG_unread": True,
        "new_repository_GETs": 0,
        "remote_writes": 0,
    }
    write_new_or_same(path, data)
    post = check_freeze(path)
    print(json.dumps({
        "freeze_identity": identity(path),
        "bound_count": post["bound_count"], "post_freeze_mismatches": 0,
        "main_identity": identity(MAIN),
    }))

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    if mode == "prepare":
        prepare()
    elif mode == "verify":
        verify()
    elif mode == "freeze":
        freeze()
    else:
        raise SystemExit("Use prepare, verify or freeze; metadata only.")
