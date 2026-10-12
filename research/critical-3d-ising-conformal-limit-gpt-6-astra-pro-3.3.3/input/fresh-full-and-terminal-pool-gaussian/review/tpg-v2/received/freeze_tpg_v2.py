"""Root-owned exact revision freeze; metadata only."""

import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

BASE = Path(__file__).resolve().parent
WORKSPACE = BASE.parents[1]


def identity(path):
    raw = path.read_bytes()
    return {"bytes": len(raw), "LF": raw.count(b"\n"), "CR": raw.count(b"\r"),
            "sha256": hashlib.sha256(raw).hexdigest(),
            "git_blob": hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()}


def write_new(name, data):
    with (BASE / name).open("x", encoding="utf-8") as stream:
        json.dump(data, stream, ensure_ascii=False, indent=2)
        stream.write("\n")


def main():
    assert not (BASE / "tpg-v2-freeze.json").exists()
    old = WORKSPACE / "oct11-selected-spin-route/next-native-comparison"
    review = WORKSPACE / "oct11-source-response-route/tpg-review"
    checked = []
    for directory, filename, expected in (
        (old, "tpg-freeze.json", "63b894da36d746e8d6fee4589d86957e8a43ab823ee51ae43bdac33ff580c8d2"),
        (review, "review-freeze.json", "473ac5eb3da549d9382c490585c26ee69694ca131d2673f06693617742641351"),
    ):
        assert identity(directory / filename)["sha256"] == expected
        value = json.loads((directory / filename).read_bytes())
        rows = value.get("files", value.get("bound_files"))
        for row in rows:
            path = directory / row.get("path", row.get("relative_path"))
            actual = identity(path)
            assert all(actual[key] == row[key] for key in actual if key in row)
        checked.append({"directory": str(directory), "freeze": filename, "bound_unchanged": len(rows), "identity": identity(directory / filename)})
    expected_differences = {"fresh-terminal-gaussian-strength-and-natural-comparison.md": [3,366], "tpg-source-reading-and-contributions.md": [1,3,55]}
    old_value = json.loads((old / "tpg-freeze.json").read_bytes())
    old_rows = old_value.get("files", old_value.get("bound_files"))
    for row in old_rows:
        name = row.get("path", row.get("relative_path"))
        before = (old / name).read_bytes()
        after = (BASE / name).read_bytes()
        if name in expected_differences:
            left, right = before.splitlines(keepends=True), after.splitlines(keepends=True)
            assert len(left) == len(right)
            assert [n for n,(a,b) in enumerate(zip(left,right),1) if a != b] == expected_differences[name]
        else:
            assert before == after, name
    write_new("root-author-self-read.json", {
        "at_utc": datetime.now(timezone.utc).isoformat(), "role": "current TPG author /root; no independent vote",
        "actual_v2_main_read": [[1,126],[127,250],[251,371]], "actual_v2_ledger_read": [1,88],
        "actual_complete_correction_request_and_diff_read": True,
        "actual_prior_full_review_read_LF": 230, "coverage_LF": 1430, "execution_LF": 92,
        "source_reuse_LF": 290, "primary_scope_LF": 59,
        "exact_changed_lines": expected_differences, "unchanged_other_v1_bound_copies": 36,
        "predecessors_checked": checked, "mathematical_changes": 0, "mathematical_programs": 0,
        "received_helper_executions": 0, "review_verdict": "pending continuing complete nonauthor review",
        "prefreeze_metadata_retry": "First sealer attempt stopped at a files/bound_files schema KeyError after old package verification and before writing self-read or freeze; root corrected the unfrozen own helper to accept the actual bound_files schema and reran. No old or new mathematical body changed.",
        "old_backend_completely_stopped": "UNKNOWN; old checkout untouched; isolated revision only", "original_problem": "OPEN"})
    members = sorted(p for p in BASE.rglob("*") if p.is_file())
    assert all(not p.is_symlink() for p in members)
    write_new("tpg-v2-freeze.json", {"kind": "TPG-v2 attribution-only complete author revision freeze",
        "frozen_at_utc": datetime.now(timezone.utc).isoformat(), "authors": ["/root/selected_spin_route", "/root"],
        "revision_prepared_by": "/root", "unit": "Ising 3.3.3", "original_problem": "OPEN",
        "old_v1_verdict": "REVISE — one provenance R1, zero mathematical corrections, zero mathematical blockers",
        "current_v2_verdict": "pending continuing complete nonauthor review",
        "no_extra_independent_vote": True,
        "files": [{"path": str(p.relative_to(BASE)), **identity(p)} for p in members]})
    print(json.dumps({"freeze": identity(BASE / "tpg-v2-freeze.json"), "bound_files": len(members), "old_packages_unchanged": [38,63], "exact_differences": expected_differences}))


if __name__ == "__main__":
    main()
