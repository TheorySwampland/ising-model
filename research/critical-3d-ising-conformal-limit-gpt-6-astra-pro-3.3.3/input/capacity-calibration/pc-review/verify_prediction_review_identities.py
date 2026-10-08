"""Verify PC review source identities and preserve the earlier PL review freeze.

This is byte/metadata evidence and contributes zero mathematical fixtures.
"""

from pathlib import Path
import difflib
import hashlib
import json


def identity(raw):
    return {"bytes": len(raw), "raw_LF": raw.count(b"\n"), "raw_CR": raw.count(b"\r"),
            "sha256": hashlib.sha256(raw).hexdigest(),
            "git_blob": hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()}


root = Path(__file__).parent
archive = json.loads((root / "source-strings.json").read_bytes())
ledger = json.loads((root / "source-read-scope.json").read_bytes())
rows = {row["id"]: row for row in archive["entries"]}
scopes = {row["id"]: row for row in ledger["entries"]}
pins = json.loads(rows["prior-independent-remote-pins"]["utf8"])
remote = {(snapshot["commit"], row["path"]): row["sha"]
          for snapshot in pins["snapshots"] for row in snapshot["selected_rows"]}
results = []
for name, row in rows.items():
    raw = row["utf8"].encode("utf-8")
    measured = identity(raw)
    assert measured == row["identity"], name
    assert scopes[name] == {key: value for key, value in row.items() if key != "utf8"}
    local = Path(row["local_path"])
    if local.exists():
        assert local.read_bytes() == raw, name
    if "repository_path" in row:
        assert remote[row["ref"], row["repository_path"]] == measured["git_blob"], name
    results.append({"id": name, "archive_replay": "PASS",
                    "local_bytes": "PASS" if local.exists() else "not available",
                    "selected_remote_tree_match": "PASS" if "repository_path" in row else "not applicable",
                    "identity": measured})

for version in ("v1", "v2"):
    frozen = json.loads(rows["PC-" + version + "-freeze"]["utf8"])
    measured = rows["PC-" + version]["identity"]
    assert measured["bytes"] == frozen["bytes"]
    assert measured["raw_LF"] == frozen["lf"]
    assert measured["sha256"] == frozen["sha256"]
    assert measured["git_blob"] == frozen["git_blob"]
v1, v2 = rows["PC-v1"]["utf8"], rows["PC-v2"]["utf8"]
assert v1.replace(
    "has vanishing averaged full prediction and vanishing averaged actual",
    "has vanishing averaged normalized full prediction E[𝒫(T)/V] and vanishing averaged actual"
) == v2
diff = "".join(difflib.unified_diff(
    v1.splitlines(keepends=True), v2.splitlines(keepends=True),
    fromfile="positive-tree-full-prediction.v1.md",
    tofile="positive-tree-full-prediction.v2.md"))
assert (root / "author-v1-v2.diff").read_bytes() == diff.encode("utf-8")
assert [i + 1 for i, (a, b) in enumerate(zip(v1.split("\n"), v2.split("\n"))) if a != b] == [340]

pl_freeze = json.loads(rows["PL-CI-review-freeze"]["utf8"])
preservation = []
for row in pl_freeze["reviewer_objects"]:
    local = Path(row["path"])
    if local.exists():
        measured = identity(local.read_bytes())
        assert measured == {key: value for key, value in row.items() if key != "path"}
        preservation.append({"path": str(local), "status": "unchanged"})
    else:
        preservation.append({"path": str(local), "status": "local file not available"})
correction = json.loads(rows["author-tree-label-correction"]["utf8"])
assert correction["correct_value"] == pins["snapshots"][0]["tree_sha"]

report = {
    "schema": "ising333-pc-independent-identities-v1",
    "scope": "Metadata replay only; zero mathematical fixtures or ancestor review votes.",
    "archived_objects": len(results),
    "adopted_remote_sources": sum("repository_path" in row for row in rows.values()),
    "PC_v1_preserved": True,
    "PC_v2_single_changed_body_line": 340,
    "all_numbered_PC_formulas_unchanged": True,
    "prior_PL_CI_reviewer_objects_preservation": preservation,
    "all_passed": True,
    "results": results,
}
(root / "identity-verification.json").write_bytes(
    (json.dumps(report, ensure_ascii=False, indent=2) + "\n").encode("utf-8"))
print(json.dumps({key: report[key] for key in [
    "archived_objects", "adopted_remote_sources", "PC_v1_preserved",
    "PC_v2_single_changed_body_line", "all_numbered_PC_formulas_unchanged", "all_passed"
]}))
