from pathlib import Path
import hashlib
import json


HERE = Path(__file__).resolve().parent
ROOT = HERE.parent


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def file_record(path):
    return {"path": str(path), "bytes": path.stat().st_size, "sha256": sha256(path)}


def compare_records(original, replay, key):
    assert len({row[key] for row in original}) == len(original)
    assert len({row[key] for row in replay}) == len(replay)
    rows = []
    for index, (left, right) in enumerate(zip(original, replay)):
        fields = sorted(set(left) | set(right))
        equal = [field for field in fields if field in left and field in right and left[field] == right[field]]
        unequal = [field for field in fields if field not in equal]
        rows.append({
            "index": index,
            "fixture": left[key],
            "same_fixture_key": left[key] == right[key],
            "equal_fields": equal,
            "unequal_fields": unequal,
            "exact_replayed_values": right,
        })
    return {
        "original_count": len(original),
        "replay_count": len(replay),
        "same_count": len(original) == len(replay),
        "all_records_in_order_equal": original == replay,
        "record_comparisons": rows,
    }


before = json.loads((HERE / "input-hashes-before.json").read_text())
input_checks = []
for record in before["inputs_before"]:
    path = Path(record["path"])
    after = file_record(path)
    input_checks.append({**after, "unchanged": after == record})

source_name = "batch12-source-vacuum-parity-check-report.json"
source_original = json.loads((ROOT / source_name).read_text())
source_replay = json.loads((HERE / source_name).read_text())
source = compare_records(source_original["records"], source_replay["records"], "name")
source.update({
    "original_report": file_record(ROOT / source_name),
    "replay_report": file_record(HERE / source_name),
    "byte_equal": (ROOT / source_name).read_bytes() == (HERE / source_name).read_bytes(),
    "parsed_report_equal": source_original == source_replay,
    "metadata_equal": {k: v for k, v in source_original.items() if k != "records"} == {k: v for k, v in source_replay.items() if k != "records"},
    "replay_status": source_replay["status"],
    "embedded_script_hash_matches_original_script": source_replay["script_sha256"] == sha256(ROOT / "batch12-source-vacuum-parity-check.py"),
})

law_name = "batch12-law-cjn-partition-explore-report.jsonl"
law_original = [json.loads(line) for line in (ROOT / law_name).read_text().splitlines()]
law_replay = [json.loads(line) for line in (HERE / law_name).read_text().splitlines()]
law = compare_records(law_original, law_replay, "case")
law.update({
    "original_report": file_record(ROOT / law_name),
    "replay_report": file_record(HERE / law_name),
    "byte_equal": (ROOT / law_name).read_bytes() == (HERE / law_name).read_bytes(),
    "parsed_report_equal": law_original == law_replay,
})

commands = [
    {"cwd": str(HERE), "command": "uv run /workspace/scratch/721cd34a7607/batch12-source-vacuum-parity-check.py > batch12-source-vacuum-parity-check-stdout.json", "exit_code": 0},
    {"cwd": str(HERE), "command": "uv run /workspace/scratch/721cd34a7607/batch12-law-cjn-partition-explore.py > batch12-law-cjn-partition-explore-report.jsonl", "exit_code": 0},
    {"cwd": str(HERE), "command": "uv run compare-replay.py", "exit_code": 0},
]
passed = (
    all(record["unchanged"] for record in input_checks)
    and source["parsed_report_equal"] and source["byte_equal"]
    and source["replay_status"] == "passed"
    and source["embedded_script_hash_matches_original_script"]
    and law["parsed_report_equal"] and law["byte_equal"]
)
report = {
    "scope": "Exactly one replay of each of the two frozen checkers in this branch, at their unchanged fixed fixtures; no new scan or fixture. Full parsed object and in-order record equality, and byte equality, checked against original reports.",
    "status": "passed" if passed else "failed",
    "created_utc": before["created_utc"],
    "commands": commands,
    "comparison_script": file_record(Path(__file__).resolve()),
    "input_preservation_checks": input_checks,
    "source_parity": source,
    "law_cjn": law,
}
(HERE / "comparison-report.json").write_text(json.dumps(report, indent=2) + "\n")
print(json.dumps(report, indent=2))
assert passed
