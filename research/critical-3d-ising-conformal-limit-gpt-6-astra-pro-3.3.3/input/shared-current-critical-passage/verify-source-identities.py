"""Verify the frozen CP source packet as data; no numerical mathematics."""

from pathlib import Path
import hashlib
import json
import re


BASE = Path(__file__).resolve().parent


def identity(data):
    decoded = data.decode("utf-8")
    return {
        "bytes": len(data),
        "raw_LF": data.count(b"\n"),
        "raw_CR": data.count(b"\r"),
        "universal_newline_LF": decoded.replace("\r\n", "\n").replace("\r", "\n").count("\n"),
        "sha256": hashlib.sha256(data).hexdigest(),
        "git_blob": hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest(),
    }


archive = json.loads((BASE / "source-strings.json").read_bytes())
manifest = json.loads((BASE / "source-read-scope.json").read_bytes())
rows = []
for entry in archive["records"]:
    actual = identity(entry["content"].encode("utf-8"))
    assert actual == entry["identity"], entry["id"]
    assert actual["git_blob"] == entry["expected_git_blob"], entry["id"]
    bound = next(row for row in manifest["inputs"] if row["id"] == entry["id"])
    assert actual == bound["identity"], entry["id"]
    assert entry["ranges"] == bound["ranges"], entry["id"]
    rows.append({"id": entry["id"], **actual, "expected_blob_matched": True})

assert identity((BASE / "source-strings.json").read_bytes()) == manifest["archive_identity"]
proof_bytes = (BASE / manifest["proof"]["path"]).read_bytes()
proof_identity = identity(proof_bytes)
for key, value in proof_identity.items():
    assert manifest["proof"][key] == value, key
proof = proof_bytes.decode("utf-8")
controls = [(i, ord(c)) for i, c in enumerate(proof) if ord(c) < 32 and c not in "\n\t"]
assert not controls
labels = re.findall(r"\\tag\{(CP\d+)\}", proof)
assert labels == [f"CP{i}" for i in range(1, 30)]
assert proof.count(r"\[") == proof.count(r"\]") == 29

report = {
    "schema": "ising333-critical-passage-identity-report-v1",
    "proof": proof_identity,
    "source_records": rows,
    "all_source_identities_verified": True,
    "all_scope_bindings_verified": True,
    "proof_control_characters": controls,
    "proof_display_labels": labels,
    "verification_scope": "Text and byte identities only; not mathematical tests or independent proof review.",
    "frozen_input_line_endings": archive["frozen_SC_VS_line_endings"],
}
(BASE / "identity-verification.json").write_text(
    json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
)
print(json.dumps({
    "source_records": len(rows),
    "proof_blob": proof_identity["git_blob"],
    "proof_sha256": proof_identity["sha256"],
    "all_identities_verified": True,
    "mathematical_test_count": 0,
}))
