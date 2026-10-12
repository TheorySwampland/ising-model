"""Own old-contract preparation: finite files, literal text, JSON and identities."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import sys

ROOT = Path("/workspace/scratch/028fc82c1e64")
BASE = ROOT / "oct12-all-real-matrix-review-preparation"
P70 = ROOT / "oct12-p70-source-recovery"
WD = ROOT / "oct12-peer336-wd-root-source-intake"
CQA = ROOT / "oct12-conditional-color-complete-review/review-freeze.json"
MAP = P70 / "metadata/literal-mapping-verification.json"
REPORT = BASE / "direct-source-reception.json"
FREEZE = BASE / "preparation-freeze.json"
PATHS = [P70 / "sources/f5-main.md", P70 / "sources/f5-review.md",
         P70 / "provenance/f5-author-acceptance.json",
         P70 / "sources/fqe-main.md", P70 / "sources/fqe-review.md",
         P70 / "provenance/fqe-author-acceptance.json",
         WD / "source-main.md", WD / "source-review.md",
         WD / "source-writing-author-acceptance.md",
         WD / "source-author-acceptance-identity.json",
         WD / "root-source-freeze.json", WD / "remote-sources.json",
         WD / "root-reception.md", MAP, CQA]

def utc():
    return datetime.now(timezone.utc).isoformat()

def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))

def byte_identity(raw):
    raw.decode("utf-8")
    return {"bytes": len(raw), "LF": raw.count(b"\n"), "CR": raw.count(b"\r"),
            "final_LF": raw.endswith(b"\n"), "sha256": hashlib.sha256(raw).hexdigest(),
            "git_blob": hashlib.sha1(b"blob " + str(len(raw)).encode("ascii") + b"\0" + raw).hexdigest()}

def identity(path):
    return byte_identity(Path(path).read_bytes())

def write_new(path, value):
    with Path(path).open("x", encoding="utf-8", newline="\n") as handle:
        handle.write(json.dumps(value, ensure_ascii=False, indent=2) + "\n")

def receive():
    rows = [{"path": str(path), "identity": identity(path)} for path in PATHS]
    by_path = {row["path"]: row["identity"] for row in rows}
    comparisons, differences, maps = [], [], []
    def compare(label, actual, expected):
        same = all(actual[key] == value for key, value in expected.items())
        entry = {"label": label, "expected": expected, "matched": same}
        comparisons.append(entry)
        if not same:
            differences.append({**entry, "actual": actual})
    compare("Own just-frozen CQA reading provenance", by_path[str(CQA)],
            {"bytes": 25693, "LF": 739, "CR": 0, "final_LF": True,
             "sha256": "749e21b2fdbf30d8678a35e0d3594d1daadc35a461c6329c57fc23e57520f27f",
             "git_blob": "1244b9557af107b936aead35ae4c1198216a2106"})
    previous = {row["path"]: row["identity"] for row in read_json(CQA)["bound_objects"]}
    for path in PATHS[3:6] + [MAP]:
        compare("Prior own complete reading: " + str(path), by_path[str(path)], previous[str(path)])
    wd_freeze = read_json(WD / "root-source-freeze.json")
    for row in wd_freeze["bound_objects"]:
        if row["path"] in by_path:
            compare("WD declared source: " + row["path"], by_path[row["path"]], row["identity"])
    for entry in read_json(MAP):
        if entry["canonical_path"] not in {str(PATHS[0]), str(PATHS[3])}:
            continue
        canonical_path = entry["canonical_path"]
        compare("Mapped canonical: " + canonical_path, by_path[canonical_path], entry["canonical_identity"])
        raw = Path(canonical_path).read_bytes()
        occurrences = []
        for change in entry["literal_mappings"]:
            old, new = change["old"].encode("utf-8"), change["new"].encode("utf-8")
            count = raw.count(new)
            occurrences.append({"declared": change, "actual_new_occurrences": count})
            if count != change["occurrences"]:
                differences.append({"kind": "literal occurrence", "path": canonical_path, "change": change, "actual": count})
            raw = raw.replace(new, old)
        recovered = byte_identity(raw)
        compare("Recovered reviewed raw: " + canonical_path, recovered, entry["raw_identity"])
        maps.append({"canonical_path": canonical_path, "raw_locator": entry["raw_locator"],
                     "literal_mappings": occurrences, "recovered_raw_identity": recovered,
                     "scope": "Inverse literal mapping in memory only; no raw old path read or written."})
    wd_acceptance = read_json(WD / "source-author-acceptance-identity.json")
    selected = {
        "whole-pool-weak-dose-investigation/actual-whole-pool-weak-dose-coefficient.md": WD / "source-main.md",
        "whole-pool-weak-dose-review/independent-review.md": WD / "source-review.md",
        "whole-pool-weak-dose-investigation/author-review-acceptance.md": WD / "source-writing-author-acceptance.md"}
    for row in wd_acceptance["bound_current_objects"]:
        if row["path"] in selected:
            expected = {key: row[key] for key in ("bytes", "LF", "CR", "sha256", "git_blob")}
            compare("WD actual acceptance target: " + row["path"], by_path[str(selected[row["path"]])], expected)
    result = {"actor": "/root/blc_adoption_recovery", "unit": "Ising 3.3.3",
              "checked_at_utc": utc(), "purpose": "Old contracts only; no candidate mathematics or review vote",
              "direct_object_count": len(rows), "direct_objects": rows,
              "comparison_count": len(comparisons), "comparisons": comparisons,
              "literal_identity_mappings": maps, "differences": differences,
              "candidate_votes": 0, "ancestor_votes_added": 0, "original_goal": "OPEN",
              "execution": "Own fully read finite metadata only; no received program operation"}
    write_new(REPORT, result)
    return result

def inventory():
    return sorted(str(path.relative_to(BASE)) for path in BASE.rglob("*") if path.is_file())

def seal():
    required = {"opening-and-role.md", "preparation_metadata.py", "direct-source-reception.json",
                "old-source-contracts.md", "source-reading-and-role-ledger.json", "execution-and-final-readback.md"}
    if FREEZE.exists() or set(inventory()) != required:
        raise RuntimeError("Already frozen or unexpected preparation inventory")
    external = read_json(REPORT)["direct_objects"]
    for row in external:
        if identity(row["path"]) != row["identity"]:
            raise RuntimeError("Old source changed: " + row["path"])
    bound = [{"path": str(BASE / name), "identity": identity(BASE / name), "residency": "resident"}
             for name in sorted(required)]
    bound += [{**row, "residency": "external"} for row in external]
    packet = {"actor": "/root/blc_adoption_recovery", "unit": "Ising 3.3.3",
              "role": "Old-contract preparation only", "candidate_review_votes": 0,
              "ancestor_votes_added": 0, "new_mathematical_conclusions": 0,
              "original_goal": "OPEN", "frozen_at_utc": utc(),
              "bound_object_count": len(bound), "bound_objects": bound,
              "resident_files": sorted(required | {"preparation-freeze.json"}),
              "resident_files_including_freeze": len(required) + 1,
              "seal_external_checks": len(external), "seal_differences": [],
              "execution": "Only own fully read finite metadata; received helpers inert"}
    write_new(FREEZE, packet)
    return {"path": str(FREEZE), "identity": identity(FREEZE), "frozen_at_utc": packet["frozen_at_utc"],
            "bound_object_count": len(bound), "resident_files_including_freeze": len(required) + 1}

def check():
    packet = read_json(FREEZE)
    differences = []
    for row in packet["bound_objects"]:
        actual = identity(row["path"])
        if actual != row["identity"]:
            differences.append({"path": row["path"], "expected": row["identity"], "actual": actual})
    if inventory() != packet["resident_files"]:
        differences.append({"kind": "inventory", "actual": inventory()})
    return {"checked_at_utc": utc(), "freeze_identity": identity(FREEZE),
            "bound_objects_checked": len(packet["bound_objects"]),
            "resident_files_including_freeze": len(inventory()), "differences": differences}

mode = sys.argv[1]
if mode == "receive":
    result = receive()
elif mode == "seal":
    result = seal()
elif mode == "check":
    result = check()
else:
    raise ValueError("Unknown metadata mode")
print(json.dumps(result, ensure_ascii=False))
if result.get("differences"):
    raise SystemExit(1)
