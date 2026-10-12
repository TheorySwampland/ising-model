"""Independent CQA review: finite UTF-8/JSON/hash metadata only."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import sys

ROOT = Path("/workspace/scratch/028fc82c1e64")
BASE = ROOT / "oct12-conditional-color-complete-review"
CAND = ROOT / "oct12-original-surplus-variance-route"
PREP = ROOT / "oct12-conditional-color-review-preparation/preparation-freeze.json"
RECEPTION = BASE / "candidate-reception.json"
FREEZE = BASE / "review-freeze.json"

def utc():
    return datetime.now(timezone.utc).isoformat()

def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))

def ident(path):
    raw = Path(path).read_bytes()
    raw.decode("utf-8")
    return {"bytes": len(raw), "LF": raw.count(b"\n"), "CR": raw.count(b"\r"),
            "final_LF": raw.endswith(b"\n"), "sha256": hashlib.sha256(raw).hexdigest(),
            "git_blob": hashlib.sha1(b"blob " + str(len(raw)).encode("ascii") + b"\0" + raw).hexdigest()}

def write_new(path, value):
    with Path(path).open("x", encoding="utf-8", newline="\n") as handle:
        handle.write(json.dumps(value, ensure_ascii=False, indent=2) + "\n")

def receive():
    rows, comparisons, problems = [], [], []
    def compare(label, actual, expected):
        same = all(actual[k] == v for k, v in expected.items())
        comparisons.append({"label": label, "expected": expected, "matched": same})
        if not same:
            problems.append({"label": label, "actual": actual, "expected": expected})
    freeze_path = CAND / "candidate-freeze.json"
    actual_freeze = ident(freeze_path)
    compare("Root-delivered candidate freeze", actual_freeze,
            {"bytes": 11267, "LF": 367, "sha256": "39cfb96a16b3bd2b2e9ef20b71393809ebf90120bc48eb4c8bc48732e51adcdd"})
    candidate = read_json(freeze_path)
    rows.append({"path": str(freeze_path), "identity": actual_freeze, "role": "candidate freeze"})
    for member in candidate["members"]:
        relative = Path(member["relative_path"])
        if relative.is_absolute() or ".." in relative.parts:
            raise ValueError("Nonresident candidate member")
        path = CAND / relative
        actual = ident(path)
        expected = {{"lf": "LF", "cr": "CR"}.get(k, k): v for k, v in member["identity"].items()}
        compare(str(relative), actual, expected)
        rows.append({"path": str(path), "identity": actual, "role": "candidate member",
                     "author_declared_fields": list(member["identity"])})
    main = next(r["identity"] for r in rows if r["path"] == str(CAND / candidate["main"]))
    compare("Root-delivered candidate main", main,
            {"bytes": 27672, "LF": 358, "sha256": "3af40800ed3d1c6608d70799a79c0496ea8a6ca0653ade4e808905656169f6e1",
             "git_blob": "b7d0cecd7c6680dfd25f72abae45b0544cd60eb2"})
    compare("Candidate main-header identity", main,
            {{"lf": "LF", "cr": "CR"}.get(k, k): v for k, v in candidate["main_identity"].items()})
    actual_set = sorted(str(p.relative_to(CAND)) for p in CAND.rglob("*") if p.is_file())
    expected_set = sorted([r["relative_path"] for r in candidate["members"]] + ["candidate-freeze.json"])
    if actual_set != expected_set or len(set(expected_set)) != candidate["listed_member_count"] + 1:
        problems.append({"kind": "candidate inventory", "actual": actual_set, "expected": expected_set})
    prep_actual = ident(PREP)
    compare("Own completed old preparation", prep_actual,
            {"bytes": 14171, "LF": 381, "CR": 0, "final_LF": True,
             "sha256": "6ae790a69e1b5369be78aa46765f9569ccb27bfce5003cd70353c81f09004f53",
             "git_blob": "fd1bd3058d27bfbbe355d0e928c37a00875bb8e2"})
    rows.append({"path": str(PREP), "identity": prep_actual, "role": "own prior preparation provenance"})
    prior = read_json(PREP)["bound_objects"]
    old_by_sha = {r["identity"]["sha256"]: r for r in prior}
    for row in rows[:35]:
        path = Path(row["path"])
        if path.parent == CAND / "sources" and path.stem in {
            "gcv-main", "gcv-review", "lts-main", "lts-review", "p64-main", "p64-review", "bfv-main", "bfv-review"}:
            old = old_by_sha.get(row["identity"]["sha256"])
            if old is None:
                problems.append({"kind": "Missing prepared source match", "path": str(path)})
            else:
                compare("Own completed reading reuse: " + path.name, row["identity"], old["identity"])
                row["prior_own_read_path"] = old["path"]
    for old in prior:
        if Path(old["path"]).name in {"CFK-main.md", "CFK-review.md"}:
            actual = ident(old["path"])
            compare("Prior own complete CFK: " + Path(old["path"]).name, actual, old["identity"])
            rows.append({"path": old["path"], "identity": actual, "role": "prior own full CFK contract"})
    result = {"actor": "/root/blc_adoption_recovery", "checked_at_utc": utc(),
              "candidate_directory": str(CAND), "candidate_resident_files": actual_set,
              "candidate_resident_file_count": len(actual_set), "direct_objects": rows,
              "direct_object_count": len(rows), "identity_comparisons": comparisons,
              "identity_comparison_count": len(comparisons), "differences": problems,
              "author_identity_policy": "Only original five declared fields attributed to author; final_LF measured independently here.",
              "mathematical_execution": 0, "received_program_operations": 0}
    write_new(RECEPTION, result)
    return result

def extra():
    supplied = read_json(CAND / "verification.json")
    selected = supplied["selected_previous_sources"] + supplied["previous_administrative_bindings"]
    rows, differences = [], []
    for source in selected:
        actual = ident(source["path"])
        expected = {{"lf": "LF", "cr": "CR"}.get(k, k): v for k, v in source["identity"].items()}
        same = all(actual[k] == v for k, v in expected.items())
        row = {"path": source["path"], "identity": actual, "expected": expected,
               "label": source.get("id", Path(source["path"]).name), "matched": same}
        rows.append(row)
        if not same:
            differences.append(row)
    published = (CAND / "sources/avc-main.md").read_bytes()
    reviewed = (CAND / "sources/avc-main-reviewed-body.md").read_bytes()
    lines = published.splitlines(keepends=True)
    mapped = b"".join(lines[:2] + lines[4:])
    mapping = {"operation": "Remove only publication LF3-4", "removed_lines": [x.decode("utf-8") for x in lines[2:4]],
               "matches_complete_reviewed_body": mapped == reviewed}
    if not mapping["matches_complete_reviewed_body"]:
        differences.append({"kind": "AV publication mapping", "details": mapping})
    result = {"actor": "/root/blc_adoption_recovery", "checked_at_utc": utc(),
              "direct_objects": rows, "direct_object_count": len(rows),
              "av_publication_mapping": mapping, "differences": differences,
              "scope": "Five declared identity fields compared; final_LF independently measured. No semantic or execution claim inherited."}
    write_new(BASE / "additional-source-verification.json", result)
    return result

def mapping():
    table_path = ROOT / "oct12-p70-source-recovery/metadata/literal-mapping-verification.json"
    target = ROOT / "oct12-p70-source-recovery/sources/fqe-main.md"
    entry = next(row for row in read_json(table_path) if row["canonical_path"] == str(target))
    raw = target.read_bytes()
    differences = []
    for pair in entry["literal_mappings"]:
        old, new = pair["old"].encode("utf-8"), pair["new"].encode("utf-8")
        if raw.count(new) != pair["occurrences"]:
            differences.append({"kind": "literal occurrence", "mapping": pair})
        raw = raw.replace(new, old)
    recovered = {"bytes": len(raw), "LF": raw.count(b"\n"), "CR": raw.count(b"\r"),
                 "final_LF": raw.endswith(b"\n"), "sha256": hashlib.sha256(raw).hexdigest(),
                 "git_blob": hashlib.sha1(b"blob " + str(len(raw)).encode("ascii") + b"\0" + raw).hexdigest()}
    expected = {"bytes": 25673, "LF": 270, "CR": 0, "final_LF": True,
                "sha256": "8ca828b8aedd9723b97510dc34a2172c7f687940e5a2fddb802bc5aac21f3021",
                "git_blob": "486d80c7e17b58d3671bbc92a34b4a11663a420e"}
    if recovered != expected or entry["raw_identity"] != expected or ident(target) != entry["canonical_identity"]:
        differences.append({"kind": "FQE raw/canonical identity", "recovered": recovered, "expected": expected})
    result = {"actor": "/root/blc_adoption_recovery", "checked_at_utc": utc(),
              "mapping_table": {"path": str(table_path), "identity": ident(table_path)},
              "canonical": {"path": str(target), "identity": ident(target)},
              "literal_mappings": entry["literal_mappings"], "recovered_raw_identity": recovered,
              "actual_review_and_acceptance_target": expected, "differences": differences,
              "scope": "Only two explicit link substitutions inverted in memory; original old scratch path was absent. No original file read, new proof, remote fetch or old-file write is claimed."}
    write_new(BASE / "fqe-reviewed-identity-mapping.json", result)
    return result

def own_inventory():
    return sorted(str(p.relative_to(BASE)) for p in BASE.rglob("*") if p.is_file())

def seal():
    if FREEZE.exists():
        raise RuntimeError("Review already frozen")
    required = {"opening-and-role.md", "review_metadata.py", "candidate-reception.json", "additional-source-verification.json", "fqe-reviewed-identity-mapping.json",
                "complete-independent-review.md", "coverage-matrix.json",
                "source-reading-and-contributions.md", "source-and-object-coverage.json",
                "execution-and-final-readback.md"}
    if set(own_inventory()) != required:
        raise RuntimeError("Unexpected review file set")
    intake = read_json(RECEPTION)
    scope = read_json(BASE / "source-and-object-coverage.json")
    external = intake["direct_objects"] + scope.get("extra_bindings", [])
    for row in external:
        if ident(row["path"]) != row["identity"]:
            raise RuntimeError("Changed external object: " + row["path"])
    bound = [{"path": str(BASE / n), "identity": ident(BASE / n), "residency": "resident"}
             for n in sorted(required)]
    bound += [{"path": r["path"], "identity": r["identity"], "residency": "external"} for r in external]
    coverage = read_json(BASE / "coverage-matrix.json")
    result = {"actor": "/root/blc_adoption_recovery", "unit": "Ising 3.3.3",
              "candidate": "conditional-quotient-colors-and-the-original-variance-surplus.md / CQA-v1",
              "role": "complete independent nonauthor review", "verdict": coverage["verdict"],
              "whole_review_votes": 1, "ancestor_votes_added": 0, "original_goal": "OPEN",
              "frozen_at_utc": utc(), "bound_object_count": len(bound), "bound_objects": bound,
              "resident_files": sorted(required | {"review-freeze.json"}),
              "resident_files_including_freeze": len(required) + 1,
              "seal_external_checks": len(external), "seal_differences": [],
              "execution": "Only own fully read finite metadata; no mathematical or received-program execution"}
    write_new(FREEZE, result)
    return {"path": str(FREEZE), "identity": ident(FREEZE), "frozen_at_utc": result["frozen_at_utc"],
            "bound_object_count": len(bound), "resident_files_including_freeze": len(required) + 1}

def check():
    packet = read_json(FREEZE)
    differences = []
    for row in packet["bound_objects"]:
        actual = ident(row["path"])
        if actual != row["identity"]:
            differences.append({"path": row["path"], "actual": actual, "expected": row["identity"]})
    if own_inventory() != packet["resident_files"]:
        differences.append({"kind": "resident inventory", "actual": own_inventory()})
    return {"checked_at_utc": utc(), "freeze_identity": ident(FREEZE),
            "bound_objects_checked": len(packet["bound_objects"]),
            "resident_files_including_freeze": len(own_inventory()), "differences": differences}

mode = sys.argv[1]
if mode == "receive":
    answer = receive()
elif mode == "extra":
    answer = extra()
elif mode == "mapping":
    answer = mapping()
elif mode == "seal":
    answer = seal()
elif mode == "check":
    answer = check()
else:
    raise ValueError("Unknown metadata mode")
print(json.dumps(answer, ensure_ascii=False))
if answer.get("differences"):
    raise SystemExit(1)

