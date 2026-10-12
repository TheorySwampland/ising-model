from pathlib import Path
import hashlib
import json
import re
from datetime import datetime, timezone

BASE = Path("/workspace/scratch/028fc82c1e64")
OUT = BASE / "oct11-root-continuation/lqp-root-intake"
AUTHOR = BASE / "oct11-source-response-route/lq-original-pool-prediction-route"
PREP = BASE / "oct11-selected-spin-route/lq-pool-review-preparation"
OLD = BASE / "oct11-source-response-route/p64-lq-prediction-intake"
PERSONAL = BASE / "oct11-selected-spin-route/next-peer331-p62-intake"
FIELDS = ("bytes", "LF", "CR", "final_LF", "sha256", "git_blob")
checks = []

def read(path):
    return json.loads(Path(path).read_text())

def identity(path):
    data = Path(path).read_bytes()
    return {"path": str(path), "bytes": len(data), "LF": data.count(b"\n"),
            "CR": data.count(b"\r"), "final_LF": data.endswith(b"\n"),
            "sha256": hashlib.sha256(data).hexdigest(),
            "git_blob": hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()}

def check(label, actual, expected):
    checks.append({"label": label, "actual": actual, "expected": expected, "equal": actual == expected})

def resolved(rec, folder):
    obj = dict(rec)
    p = Path(obj["path"])
    obj["path"] = str(p if p.is_absolute() else folder / p)
    return obj

def check_identity(label, rec):
    actual = identity(rec["path"])
    expected = {k: rec[k] for k in ("path",) + FIELDS if k in rec}
    check(label, {k: actual[k] for k in expected}, expected)

def member(label, rec, manifest):
    obj = read(manifest)
    raw = obj["bound_files"] if "bound_files" in obj else obj["bound_objects"]
    matches = [resolved(r, Path(manifest).parent) for r in raw
               if resolved(r, Path(manifest).parent)["path"] == rec["path"]]
    check(label, len(matches) == 1 and all(matches[0][k] == rec[k] for k in FIELDS if k in rec), True)

def pointer(obj, ptr):
    for key in ptr.strip("/").split("/"):
        obj = obj[int(key)] if isinstance(obj, list) else obj[key.replace("~1", "/").replace("~0", "~")]
    return obj

specs = [(AUTHOR, "candidate-freeze.json", "3984837b559599836ad6e3d0f7c974eb850507979ac9f1769411be5e1dc05eda", 38, 15),
         (PREP, "preparation-freeze.json", "70af141a51bea6059b2888ff3d6bc82f9c8385a3534b26b94e8116b1ef49a6ae", 60, 9)]
for folder, name, digest, count, files in specs:
    path = folder / name
    freeze = read(path)
    check(name + ": actual SHA256", identity(path)["sha256"], digest)
    raw = freeze["bound_files"] if "bound_files" in freeze else freeze["bound_objects"]
    records = [resolved(r, folder) for r in raw]
    check(name + ": bound count", len(records), count)
    for n, rec in enumerate(records):
        check_identity(name + ": binding " + str(n), rec)
    expected = {str(path)} | {r["path"] for r in records if Path(r["path"]).is_relative_to(folder)}
    actual = {str(p) for p in folder.rglob("*") if p.is_file()}
    check(name + ": exact resident set", sorted(actual), sorted(expected))
    check(name + ": resident file count", len(actual), files)

scope = read(AUTHOR / "source-scope.json")
locator = read(AUTHOR / "old-source-locators.json")
locators = {r["identity"]["path"]: r for r in locator["objects"]}
for n, row in enumerate(scope["source_records"]):
    rec = row["identity"]
    check_identity("author source " + str(n), rec)
    offered = locators[rec["path"]]
    check("author source " + str(n) + ": locator identity", all(rec[k] == v for k, v in offered["identity"].items()), True)
    old_record = pointer(read(row["personal_anchor_path"]), row["personal_anchor_pointer"])
    check("author source " + str(n) + ": exact source identity", old_record["identity"], rec)
    projected = {k: v for k, v in old_record.items() if k != "identity"}
    check("author source " + str(n) + ": complete historical projection", projected, row["prior_record_projection_without_identity"])
    member("author source " + str(n) + ": actual old member", rec, OLD / "intake-freeze.json")
for n, rec in enumerate(scope["old_source_anchors"]):
    check_identity("author anchor " + str(n), rec)
for n, row in enumerate(scope["old_provenance_records"]):
    check_identity("author old provenance " + str(n), row["identity"])
    member("author old provenance member " + str(n), row["identity"], OLD / "intake-freeze.json")

prep = read(PREP / "source-reading-records.json")
personal = {r["key"]: r for r in read(PERSONAL / "source-identities.json")["objects"]}
for n, row in enumerate(prep["records"]):
    rec = {"path": row["path"], **row["identity"]}
    check_identity("preparation source " + str(n), rec)
    member("preparation source " + str(n) + ": actual old member", rec, OLD / "intake-freeze.json")
    if row["same_actor_prior_reading_reused"]:
        copy = {"path": row["personal_copy"], **row["personal_identity"]}
        check_identity("preparation own prior copy " + str(n), copy)
        check("preparation own prior bytes " + str(n), Path(rec["path"]).read_bytes() == Path(copy["path"]).read_bytes(), True)
        member("preparation own frozen prior member " + str(n), copy, PERSONAL / "intake-freeze.json")
        prior = personal[row["personal_source_record"]["key"]]
        check("preparation complete own-history projection " + str(n), prior, row["personal_source_record"])
        check("preparation prior record path " + str(n), str(PERSONAL / prior["identity"]["path"]), copy["path"])
for n, row in enumerate(read(PREP / "metadata-verification.json")["guarded_objects"]):
    check_identity("preparation previously guarded object " + str(n), {"path": row["path"], **row["identity"]})

inventory = read(AUTHOR / "prefreeze-inventory.json")
for n, rec in enumerate(inventory["current_resident_files_before_inventory_and_author_readback"]):
    check_identity("author actual prefreeze object " + str(n), rec)
freeze = read(AUTHOR / "candidate-freeze.json")
main = Path(freeze["main"]["path"]).read_text()
check("all formula tags, document coverage only", re.findall(r"\\tag\{(LQP\d+)\}", main), freeze["formula_tags_in_text_order"])
request = Path(freeze["complete_request"]["path"]).read_text()
check("complete review request groups", len(re.findall(r"^\d+\. ", request, re.MULTILINE)), 10)
check("preparation before present handoff without verdict", read(PREP / "preparation-freeze.json")["new_candidate_verdict"], None)
check("PGR accepted before prep opening", read(PREP / "opening-contact.json")["PGR_author_acceptance_preceded_this_stage"]["frozen_utc"]
      < read(PREP / "opening-contact.json")["created_utc"], True)
result = {"actor": "/root", "verified_utc": datetime.now(timezone.utc).isoformat(),
          "kind": "Root self-written metadata-only complete candidate and preparation reception",
          "checks_count": len(checks), "differences": [r for r in checks if not r["equal"]],
          "checks": checks, "mathematical_programs": 0, "received_helper_execution_import_source": 0,
          "new_independent_votes": 0, "new_candidate_verdict": None,
          "scope": "38 author and 60 preparation bindings; exact resident sets; 19 author sources and historical projections; 29 reviewer-preparation sources, 14 personal copy/history joins, 52 guards, 12 prefreeze objects. No author mathematical helper or deeper proof execution."}
(OUT / "intake-verification.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({"checks": len(checks), "differences": len(result["differences"]),
                  "result": identity(OUT / "intake-verification.json")}, ensure_ascii=False))
if result["differences"]:
    raise SystemExit(1)
