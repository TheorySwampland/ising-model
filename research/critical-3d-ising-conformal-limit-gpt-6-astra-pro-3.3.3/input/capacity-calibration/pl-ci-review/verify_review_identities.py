"""Replay frozen-source byte identities; no mathematical tests are counted here."""

from pathlib import Path
import hashlib
import json


def identity(raw):
    return {
        "bytes": len(raw),
        "raw_LF": raw.count(b"\n"),
        "raw_CR": raw.count(b"\r"),
        "sha256": hashlib.sha256(raw).hexdigest(),
        "git_blob": hashlib.sha1(
            b"blob " + str(len(raw)).encode() + b"\0" + raw
        ).hexdigest(),
    }


root = Path(__file__).parent
archive = json.loads((root / "source-strings.json").read_bytes())
ledger = json.loads((root / "source-read-scope.json").read_bytes())
pins = json.loads((root / "remote-source-pins.json").read_bytes())
remote_rows = {
    (snapshot["commit"], row["path"]): row["sha"]
    for snapshot in pins["snapshots"]
    for row in snapshot["selected_rows"]
}
assert all(
    snapshot["commit"] == snapshot["commit_response_sha"]
    and snapshot["tree_sha"] == snapshot["tree_response_sha"]
    and snapshot["truncated"] is False
    for snapshot in pins["snapshots"]
)
read_entries = {row["id"]: row for row in ledger["entries"]}
results = []
for row in archive["entries"]:
    raw = row["utf8"].encode("utf-8")
    calculated = identity(raw)
    assert calculated == row["identity"], row["id"]
    assert read_entries[row["id"]] == {
        key: value for key, value in row.items() if key != "utf8"
    }
    local = Path(row["local_path"])
    if local.exists():
        assert local.read_bytes() == raw, row["id"]
    if "expected_git_blob" in row:
        assert calculated["git_blob"] == row["expected_git_blob"], row["id"]
    if "repository_path" in row:
        assert remote_rows[row["ref"], row["repository_path"]] == calculated["git_blob"]
    results.append({
        "id": row["id"],
        "archive_replay": "PASS",
        "local_bytes": "PASS" if local.exists() else "not available",
        "remote_selected_tree_match": "PASS" if "repository_path" in row else "not applicable",
        "identity": calculated,
    })

metadata = {row["id"]: json.loads(row["utf8"]) for row in archive["entries"]
            if row["role"].startswith("metadata")}
original = metadata["source-manifest.json"]
correction = metadata["source-manifest-correction.json"]
assert original["tree_sha"] == correction["original_value"]
assert correction["correct_value"] == pins["snapshots"][0]["tree_sha"]
assert correction["correct_commit_sha"] == original["ref"]
frozen = metadata["positive-tree-capacity.freeze.json"]
for row in frozen["objects"]:
    name = "PL" if "positive-leaf-mass" in row["path"] else "CI"
    measured = read_entries[name]["identity"]
    assert measured["sha256"] == row["sha256"]
    assert measured["git_blob"] == row["git_blob"]
    assert measured["bytes"] == row["bytes"]
    assert measured["raw_LF"] == row["lf"]

report = {
    "schema": "ising333-pl-ci-independent-identities-v1",
    "scope": "Metadata/byte identity replay only. None of these checks is counted as a mathematical fixture, derivation, independent proof, or ancestor review vote.",
    "source_objects": len(results),
    "remote_selected_source_rows": len(remote_rows),
    "original_tree_label_error_preserved_and_corrected_separately": True,
    "all_passed": True,
    "results": results,
}
(root / "identity-verification.json").write_bytes(
    (json.dumps(report, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
)
print(json.dumps({key: report[key] for key in [
    "source_objects", "remote_selected_source_rows", "all_passed"
]}))
