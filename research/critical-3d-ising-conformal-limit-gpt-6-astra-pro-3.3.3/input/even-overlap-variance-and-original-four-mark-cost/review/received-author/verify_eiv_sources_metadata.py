"""Author-written EIV metadata only: exact source bytes, paths, hashes and read identity."""
from pathlib import Path
import hashlib
import json
from datetime import datetime, timezone

BASE = Path(__file__).resolve().parent
PRIOR = BASE.parent / "next-whole-pool-colored-variance"

def identity(data):
    data.decode("utf-8")
    return {
        "bytes": len(data),
        "lf": data.count(b"\n"),
        "cr": data.count(b"\r"),
        "sha256": hashlib.sha256(data).hexdigest(),
        "git_blob": hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest(),
    }

locators = json.loads((BASE / "old-source-locators.json").read_text())
expected = {}
for row in locators["sources"]:
    for kind in ("main", "review"):
        expected[row["id"].lower() + "-" + kind] = {
            "path": row[kind]["path"],
            "blob": row[kind]["blob"],
        }

fresh = []
for receipt in sorted((BASE / "source-get").glob("*.json")):
    record = json.loads(receipt.read_text())
    name = receipt.stem
    source = BASE / "sources" / (name + ".md")
    data = source.read_bytes()
    ident = identity(data)
    assert record["ref"] == locators["ref"]
    assert record["sha"] == expected[name]["blob"] == ident["git_blob"], name
    assert record["content"].encode("utf-8") == data, name
    assert record["display_url"].endswith("/" + expected[name]["path"]), name
    fresh.append({
        "id": name,
        "source": str(source),
        "receipt": str(receipt),
        "repository_path": expected[name]["path"],
        **ident,
        "returned_sha_and_complete_content_match": True,
    })

reused = []
for name in ("cfk-main", "cfk-review", "ccs-main", "ccs-review", "irm-main", "irm-review"):
    original = PRIOR / "sources" / (name + ".md")
    destination = BASE / "sources" / (name + ".md")
    data = original.read_bytes()
    ident = identity(data)
    assert ident["git_blob"] == expected[name]["blob"], name
    if destination.exists():
        assert destination.read_bytes() == data, name
    else:
        destination.write_bytes(data)
    reused.append({
        "id": name,
        "original": str(original),
        "source": str(destination),
        "repository_path": expected[name]["path"],
        **ident,
        "exact_prior_copy": True,
        "reading_status": "Earlier complete personal main/review read retained; no new ancestor review or old helper execution.",
    })

sui = (BASE / "sources/sui-main.md").read_bytes()
unprefixed = b"\n".join(sui.split(b"\n")[2:])
sui_history = {
    "operation": "Remove exactly the first two publication-status lines; metadata comparison only.",
    "result": identity(unprefixed),
    "expected_reviewed_sha256": "81d136da0475ebafe88b26b8bbd295252b6eba0b967bea6612b82e99d000261d",
    "expected_reviewed_blob": "4799efb01bfae7358963d76dbc23d8c866fe4149",
}
assert sui_history["result"]["sha256"] == sui_history["expected_reviewed_sha256"]
assert sui_history["result"]["git_blob"] == sui_history["expected_reviewed_blob"]

out = {
    "kind": "EIV exact metadata verification; no mathematical computation",
    "verified_utc": datetime.now(timezone.utc).isoformat(),
    "repository": locators["repository"],
    "fixed_ref": locators["ref"],
    "fresh_complete_source_get_count": len(fresh),
    "exact_prior_source_copy_count": len(reused),
    "sources": fresh + reused,
    "sui_publication_header_mapping": sui_history,
    "failures": [],
    "mathematical_programs": 0,
    "received_helpers_executed_imported_or_sourced": 0,
    "remote_or_peer_writes": 0,
}
target = BASE / "source-identity-verification.json"
assert not target.exists(), target
target.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({k: v for k, v in out.items() if k not in ("sources", "sui_publication_header_mapping")}, ensure_ascii=False))
print(json.dumps({"output": str(target), **identity(target.read_bytes())}, ensure_ascii=False))
