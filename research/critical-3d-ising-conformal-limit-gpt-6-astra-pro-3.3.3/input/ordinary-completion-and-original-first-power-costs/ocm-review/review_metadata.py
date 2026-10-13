from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import sys

# New reviewer-written file/JSON/hash bookkeeping; no mathematics or received code.
HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
CANDIDATE = ROOT / "oct12-post-apq-adaptive-response-route"
FREEZE = CANDIDATE / "candidate-freeze.json"
PIN = {"bytes": 22356, "lf": 545, "cr": 0, "final_lf": True,
       "sha256": "94d4daad32e51d90e89466684e55cabea8727df6c179003ee985127d35d01615",
       "git_blob": "ebfbcdb47f70d338c658b12649a1b0d51288b758"}

def identity(path):
    assert "oct12-original-first-power-mixed-cost-route" not in str(path)
    assert "AGENTS2" not in path.name
    b = path.read_bytes()
    return {"path": str(path), "bytes": len(b), "lf": b.count(b"\n"), "cr": b.count(b"\r"),
            "final_lf": b.endswith(b"\n"), "sha256": hashlib.sha256(b).hexdigest(),
            "git_blob": hashlib.sha1(b"blob " + str(len(b)).encode() + b"\0" + b).hexdigest()}

def compare(actual, expected):
    differences = {k: [v, actual.get(k)] for k, v in expected.items() if actual.get(k) != v}
    if differences:
        raise ValueError({"path": actual["path"], "differences": differences})

def load(path):
    return json.loads(path.read_text(encoding="utf-8"))

def save_new(path, obj):
    with path.open("x", encoding="utf-8", newline="\n") as f:
        f.write("{\n")
        items = list(obj.items())
        for i, (key, val) in enumerate(items):
            f.write("  " + json.dumps(key) + ": ")
            if isinstance(val, list):
                f.write("[\n")
                for j, row in enumerate(val):
                    f.write("    " + json.dumps(row, ensure_ascii=False) + ("," if j + 1 < len(val) else "") + "\n")
                f.write("  ]")
            else:
                f.write(json.dumps(val, ensure_ascii=False))
            f.write(("," if i + 1 < len(items) else "") + "\n")
        f.write("}\n")

def receive():
    compare(identity(FREEZE), PIN)
    original = load(FREEZE)
    assert original["candidate"] == "OCM-v1"
    members = []
    for row in original["members"]:
        actual = identity(Path(row["path"]))
        compare(actual, row)
        members.append(actual)
    actual_files = {str(p) for p in CANDIDATE.rglob("*") if p.is_file()}
    expected_files = {r["path"] for r in members} | {str(FREEZE)}
    assert actual_files == expected_files
    assert len(members) == original["member_count"] == 12
    assert len(actual_files) == original["resident_files_including_freeze"] == 13
    sources = []
    for row in original["external_bindings"]:
        actual = identity(Path(row["actual"]["path"]))
        compare(actual, row["actual"])
        if row["supplied_sha256"] is not None:
            compare(actual, {"sha256": row["supplied_sha256"]})
        sources.append({"label": row["label"], "source_role": row["role"], "actual": actual})
    assert len(sources) == original["external_binding_count"] == 30
    save_new(HERE / "candidate-intake.json", {
        "reviewer": "/root/p70_source_recovery", "created_utc": datetime.now(timezone.utc).isoformat(),
        "scope": "Direct immutable candidate and original external-binding reception before proof reading; metadata only.",
        "candidate_freeze": identity(FREEZE), "candidate_members": members,
        "original_source_bindings": sources, "candidate_member_count": len(members),
        "candidate_files_including_freeze": len(actual_files), "original_source_binding_count": len(sources),
        "differences": [], "received_helpers_executed": False, "review_vote_before_reading": 0})
    print(json.dumps({"candidate_files": len(actual_files), "source_bindings": len(sources), "differences": 0}))

def frozen_records():
    intake = load(HERE / "candidate-intake.json")
    rows = intake["candidate_members"] + [intake["candidate_freeze"]]
    rows += [x["actual"] for x in intake["original_source_bindings"]]
    extra_path = HERE / "extra-bindings.json"
    if extra_path.exists():
        rows += load(extra_path)["objects"]
    distinct = {}
    for row in rows:
        actual = identity(Path(row["path"]))
        compare(actual, row)
        distinct[row["path"]] = row
    return list(distinct.values())

def freeze():
    sources = frozen_records()
    members = [identity(p) for p in sorted(HERE.rglob("*")) if p.is_file()]
    assert not (HERE / "review-freeze.json").exists()
    save_new(HERE / "review-freeze.json", {
        "reviewer": "/root/p70_source_recovery", "frozen_at_utc": datetime.now(timezone.utc).isoformat(),
        "scope": "Completed OCM-v1 whole review; verdict and precise boundaries are in the complete review.",
        "members": members, "external_bindings": sources, "member_count": len(members),
        "resident_files_including_freeze": len(members) + 1, "external_binding_count": len(sources),
        "differences": [], "remote_writes": 0, "received_program_execution": False,
        "self_readback": "The actual saved freeze is read after saving; final handoff reports that event without changing its bytes."})
    print(json.dumps({"freeze": identity(HERE / "review-freeze.json"), "member_count": len(members), "external_bindings": len(sources)}))

def check():
    path = HERE / "review-freeze.json"
    data = load(path)
    for row in data["members"] + data["external_bindings"]:
        compare(identity(Path(row["path"])), row)
    actual = {str(p) for p in HERE.rglob("*") if p.is_file()}
    expected = {r["path"] for r in data["members"]} | {str(path)}
    assert actual == expected
    print(json.dumps({"freeze": identity(path), "files": len(actual), "external_bindings": len(data["external_bindings"]), "differences": 0}))

if __name__ == "__main__":
    {"receive": receive, "freeze": freeze, "check": check}[sys.argv[1]]()
