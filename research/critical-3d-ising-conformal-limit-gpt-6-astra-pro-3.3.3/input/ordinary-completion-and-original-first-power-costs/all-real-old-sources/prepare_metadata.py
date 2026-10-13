from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import sys

# Written from scratch by /root/p70_source_recovery for finite file metadata only.
# Read this actual saved file completely before running it with uv.
HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
OLD = ROOT / "oct12-peer336-all-real-source-intake"
COMMIT = "b7b197ccdaaaeedafe16cce4d7114cac7a3e281c"

def ident(path):
    b = path.read_bytes()
    return {"bytes": len(b), "LF": b.count(b"\n"), "CR": b.count(b"\r"),
            "final_LF": b.endswith(b"\n"), "sha256": hashlib.sha256(b).hexdigest(),
            "git_blob": hashlib.sha1(b"blob " + str(len(b)).encode() + b"\0" + b).hexdigest()}

def load(path):
    return json.loads(path.read_text(encoding="utf-8"))

def save_new(path, value):
    # Compact one-record-per-line arrays keep the finite manifest fully readable.
    with path.open("x", encoding="utf-8", newline="\n") as f:
        f.write("{\n")
        items = list(value.items())
        for i, (key, val) in enumerate(items):
            f.write("  " + json.dumps(key) + ": ")
            if isinstance(val, list):
                f.write("[\n")
                for j, item in enumerate(val):
                    f.write("    " + json.dumps(item, ensure_ascii=False) + ("," if j + 1 < len(val) else "") + "\n")
                f.write("  ]")
            else:
                f.write(json.dumps(val, ensure_ascii=False))
            f.write(("," if i + 1 < len(items) else "") + "\n")
        f.write("}\n")

def compare(actual, expected, label):
    bad = {k: [v, actual.get(k)] for k, v in expected.items() if actual.get(k) != v}
    if bad:
        raise ValueError({"label": label, "differences": bad})

selected = [
    ("GRM-main", "received/work/batch36-all-real-moments/all-real-original-root-and-pool-moments.md"),
    ("GRM-review", "received/msg/batch36-all-real-moments/independent-review.md"),
    ("GRM-acceptance", "received/msg/batch36-all-real-moments/author-review-acceptance.md"),
    ("GRM-author-ledger", "received/work/batch36-all-real-moments/source-reading-ledger.md"),
    ("GRM-requests", "received/work/batch36-all-real-moments/review-requests.md"),
    ("GRM-reviewer-ledger", "received/msg/batch36-all-real-moments/source-reading-ledger.md"),
    ("GRM-author-freeze", "received/work/batch36-all-real-moments/author-freeze.json"),
    ("GRM-acceptance-identity", "received/msg/batch36-all-real-moments/author-review-acceptance-identity.json"),
    ("GRM-review-identity", "received/msg/batch36-all-real-moments/review-external-identity.json"),
    ("ATR-main", "received/work/batch36-all-real-response/all-real-thinned-original-pool-response.md"),
    ("ATR-review", "received/msg/batch36-all-real-response/independent-review.md"),
    ("ATR-acceptance", "received/msg/batch36-all-real-response/author-review-acceptance.md"),
    ("ATR-author-ledger", "received/work/batch36-all-real-response/source-ledger.md"),
    ("ATR-requests", "received/work/batch36-all-real-response/review-requests.md"),
    ("ATR-reviewer-ledger", "received/msg/batch36-all-real-response/source-reading-ledger.md"),
    ("ATR-author-freeze", "received/work/batch36-all-real-response/author-freeze.json"),
    ("ATR-acceptance-identity", "received/msg/batch36-all-real-response/author-review-acceptance-identity.json"),
    ("ATR-review-identity", "received/msg/batch36-all-real-response/review-external-identity.json"),
    ("ATR-GRM-adoption", "received/work/batch36-all-real-response/grm-source-adoption.md"),
    ("GRM-author-formation", "received/archive-extracts/all-real-root-pool-moments-investigation/author-prefreeze-finalization.json"),
    ("GRM-review-formation", "received/archive-extracts/all-real-root-pool-moments-review/formation/review-report-clarification.json"),
    ("GRM-primary-scope", "received/archive-extracts/all-real-root-pool-moments-review/primary-statement-reading.json"),
    ("ATR-author-stage01", "received/archive-extracts/all-real-thinned-response-investigation/author-prefreeze-stage-01.json"),
    ("ATR-author-stage02", "received/archive-extracts/all-real-thinned-response-investigation/author-prefreeze-stage-02.json"),
    ("ATR-review-stage01", "received/archive-extracts/all-real-thinned-response-review/formation/review-report-notation-clarification-stage-01.json"),
    ("ATR-review-formation", "received/archive-extracts/all-real-thinned-response-review/formation/review-report-notation-clarification.json"),
    ("earlier-intake-reading-roles", "actual-source-reading-and-roles.md"),
    ("earlier-intake-acquisition", "acquisition-and-scope.json"),
]

prior = [
    ("own-WD-main", "oct12-adaptive-comparison-old-source-preparation/sources/WD-main.md", "3fed7694aed64dcbc5adc8fbdf6c028bd225c50ed28e81731984e6004e5cabe5"),
    ("own-WD-review", "oct12-adaptive-comparison-old-source-preparation/sources/WD-review.md", "fc9428833ec7d92e37ec48059bf7c79ca2072ab18d81367ee53bdb1505ab886e"),
    ("own-WD-acceptance", "oct12-adaptive-comparison-old-source-preparation/sources/WD-author-acceptance.md", "7404099bb0eb46e235aee4a11a81411b9a3587b29cacdc8de5403fdaba993f4d"),
    ("own-CMU-main", "oct12-whole-matrix-review-preparation/sources/CMU-main.md", "20dc507f687c4f4af6f3132ac1b58de68460a3e35dae6be264364dbc12cef2f3"),
    ("own-CMU-review", "oct12-whole-matrix-review-preparation/sources/CMU-review.md", "ec5962c8f04728bdd62c86def02219c51c521018b4bb303136600b65faff6d2c"),
    ("own-CMU-acceptance", "oct12-whole-matrix-review-preparation/sources/CMU-author-acceptance.md", "43c25ddc06811c9a1643c0524f7f7c0772f62cafadded87e873541de87c540f2"),
    ("own-prior-identities", "oct12-adaptive-comparison-old-source-preparation/source-identities.json", "0e544c2981da834fc71f60b3ed26ed9592c84df7bd513e71e2ca46c499678647"),
    ("own-prior-reading-roles", "oct12-adaptive-comparison-old-source-preparation/reading-roles-and-execution.md", "0055ec23493bd8b601e4b9815ae6071298353244e6d7c4c9cf9236ca26eefd4f"),
    ("own-prior-freeze", "oct12-adaptive-comparison-old-source-preparation/preparation-freeze.json", "6570540e9e8aca0167f1ab06babf94e52e02ea9a3d772ca600a9f0ced5fc6c5d"),
]

def receive():
    anchor = OLD / "intake-freeze.json"
    frozen = load(anchor)
    assert frozen["source_commit"] == COMMIT
    expected = {x["path"]: x["identity"] for x in frozen["bound_objects"]}
    acq_path = OLD / "acquisition-and-scope.json"
    compare(ident(acq_path), expected[str(acq_path)], "old acquisition")
    acquisition = load(acq_path)
    assert acquisition["source_commit"] == COMMIT
    locators = {x["local_path"]: x for x in acquisition["source_objects"]}
    rows = []
    for name, rel in selected:
        path = OLD / rel
        actual = ident(path)
        compare(actual, expected[str(path)], name)
        locator = locators.get(str(path))
        if locator:
            compare(actual, {"git_blob": locator["git_blob"], "bytes": locator["expected_bytes"]}, name + " locator")
            if "fixed_commit" in locator:
                assert locator["fixed_commit"] == COMMIT
        rows.append({"id": name, "path": str(path), "identity": actual,
                     "comparison_anchor": str(anchor), "anchor_fields_all_equal": True,
                     "source_locator": locator})
    rows.append({"id": "earlier-intake-freeze", "path": str(anchor), "identity": ident(anchor),
                 "comparison_anchor": None, "scope": "Actual directly read current freeze; no supplied self-hash assumed."})
    for name, rel, sha in prior:
        path = ROOT / rel
        actual = ident(path)
        compare(actual, {"sha256": sha}, name)
        rows.append({"id": name, "path": str(path), "identity": actual,
                     "retained_same_actor_prior_sha256": sha, "prior_sha256_equal": True})
    by_id = {x["id"]: x for x in rows}
    relations = []
    for prefix in ("GRM", "ATR"):
        for carrier, target_names in [
            ("review", ["main"]), ("acceptance", ["main", "review"]),
            ("author-freeze", ["main"]), ("review-identity", ["main", "author-freeze", "review"]),
            ("acceptance-identity", ["main", "author-freeze", "review", "acceptance"]),
        ]:
            carrier_id = prefix + "-" + carrier
            body = Path(by_id[carrier_id]["path"]).read_text(encoding="utf-8")
            for suffix in target_names:
                target_id = prefix + "-" + suffix
                sha = by_id[target_id]["identity"]["sha256"]
                assert sha in body, (carrier_id, target_id)
                relations.append({"carrier": carrier_id, "target": target_id, "literal_target_sha256_present": True})
    copies = []
    (HERE / "sources").mkdir(exist_ok=True)
    for name in ("GRM-main", "GRM-review", "GRM-acceptance", "ATR-main", "ATR-review", "ATR-acceptance"):
        row = by_id[name]
        destination = HERE / "sources" / (name + ".md")
        with destination.open("xb") as f:
            f.write(Path(row["path"]).read_bytes())
        compare(ident(destination), row["identity"], name + " exact copy")
        copies.append({"source_id": name, "path": str(destination), "identity": ident(destination), "all_fields_equal": True})
    save_new(HERE / "source-identities.json", {
        "actor": "/root/p70_source_recovery", "created_utc": datetime.now(timezone.utc).isoformat(),
        "scope": "Finite direct file/JSON/hash reception; no math execution, new proof, review vote or inherited reading.",
        "source_commit": COMMIT, "records": rows, "direct_literal_relations": relations, "exact_core_copies": copies,
        "source_binding_count": len(rows), "literal_relations_count": len(relations), "exact_copy_count": len(copies),
        "differences": [], "remote_calls_by_this_actor_in_this_task": 0})
    print(json.dumps({"received_source_bindings": len(rows), "literal_relations": len(relations), "exact_copies": len(copies), "differences": 0}))

def freeze():
    data = load(HERE / "source-identities.json")
    for row in data["records"] + data["exact_core_copies"]:
        compare(ident(Path(row["path"])), row["identity"], row["path"])
    members = [{"path": str(p), "identity": ident(p)} for p in sorted(HERE.rglob("*")) if p.is_file()]
    assert not (HERE / "preparation-freeze.json").exists()
    save_new(HERE / "preparation-freeze.json", {
        "actor": "/root/p70_source_recovery", "frozen_at_utc": datetime.now(timezone.utc).isoformat(),
        "scope": "Complete bounded GRM/ATR old-source preparation, no future candidate review included.",
        "members": members, "external_bindings": [{"id": x["id"], "path": x["path"], "identity": x["identity"]} for x in data["records"]],
        "resident_files_including_freeze": len(members) + 1, "new_mathematics": 0, "new_votes": 0,
        "remote_writes": 0, "original_goal": "OPEN", "differences": [],
        "freeze_readback": "Actual complete read follows save; final handoff records its identity without changing this statement."})
    print(json.dumps({"freeze": ident(HERE / "preparation-freeze.json"), "members": len(members), "files_including_freeze": len(members) + 1}))

def check():
    path = HERE / "preparation-freeze.json"
    data = load(path)
    for row in data["members"] + data["external_bindings"]:
        compare(ident(Path(row["path"])), row["identity"], row["path"])
    actual = {str(p) for p in HERE.rglob("*") if p.is_file()}
    expected = {x["path"] for x in data["members"]} | {str(path)}
    assert actual == expected
    print(json.dumps({"freeze": ident(path), "members": len(data["members"]), "external_bindings": len(data["external_bindings"]), "files": len(actual), "differences": 0}))

if __name__ == "__main__":
    {"receive": receive, "freeze": freeze, "check": check}[sys.argv[1]]()
