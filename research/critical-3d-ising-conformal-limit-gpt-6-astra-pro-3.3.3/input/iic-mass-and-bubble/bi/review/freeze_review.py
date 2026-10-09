from pathlib import Path
import hashlib
import json
import shutil

ROOT = Path(__file__).resolve().parent
BASE = ROOT.parent
AUTHOR = BASE / "iic-intersection-bubble-followup"
PREP = BASE / "iic-next-interface-review/source-preparation"

def info(path, relative=None):
    data = path.read_bytes()
    return {
        "path": relative if relative is not None else path.name,
        "bytes": len(data), "LF": data.count(b"\n"), "CR": data.count(b"\r"),
        "sha256": hashlib.sha256(data).hexdigest(),
        "git_blob": hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest(),
    }

def verify_and_copy(source, target, expected_sha, expected_count):
    freeze_path = source / "freeze.json"
    assert info(freeze_path)["sha256"] == expected_sha
    ledger = json.loads(freeze_path.read_text())
    objects = ledger["objects"]
    actual_files = sorted(p.relative_to(source).as_posix() for p in source.rglob("*") if p.is_file())
    expected_files = sorted([item["path"] for item in objects] + ["freeze.json"])
    assert actual_files == expected_files
    assert len(actual_files) == expected_count
    for item in objects:
        actual = info(source / item["path"], item["path"])
        for key in ("bytes", "LF", "CR", "sha256", "git_blob"):
            assert actual[key] == item[key], (source, item["path"], key)
    copied = []
    for relative in actual_files:
        incoming, outgoing = source / relative, target / relative
        outgoing.parent.mkdir(parents=True, exist_ok=True)
        assert not outgoing.exists(), outgoing
        shutil.copyfile(incoming, outgoing)
        assert incoming.read_bytes() == outgoing.read_bytes()
        copied.append(info(outgoing, outgoing.relative_to(ROOT).as_posix()))
    return {
        "source_directory": str(source),
        "freeze": info(freeze_path),
        "file_count": len(copied),
        "all_bound_hashes_verified": True,
        "copy_byte_equality": True,
        "copied_objects": copied,
    }

author = verify_and_copy(AUTHOR, ROOT / "author-packet",
    "8fd4ff9e0c8336479f9ff5ae380b8153e415ea1e629bdabbd37b9a2ea4034230", 20)
prep = verify_and_copy(PREP, ROOT / "independent-source-preparation",
    "c414a9f089d917c564bbc446d6a77ae9d2d4e338dfaf94c96adc6513eefd53e2", 15)
main = AUTHOR / "independent-iic-intersections-and-bubble-growth.md"
assert info(main)["sha256"] == "4079e82b41685ae7c4fc2bcb6356f08527218278f3b8d6cdd0c9f3f7b01011d4"
assert (info(main)["bytes"], info(main)["LF"], info(main)["CR"]) == (14380, 224, 0)
for old, copied in (("GM.md","GM.md"), ("GM-review.md","GM-review.md"),
                    ("H2.md","H.md"), ("H2-review.md","H-review.md")):
    assert (PREP / "sources" / old).read_bytes() == (AUTHOR / "source-preparation/sources" / copied).read_bytes()
source_identities = []
scope = json.loads((ROOT / "reading-scope.json").read_text())
for source in scope["repository_sources"]:
    source_identities.append({"id": source["id"], **info(ROOT / source["file"], source["file"]),
                             "fresh_ranges": source["fresh_ranges"], "complete_read": source["complete"]})
evidence = {
    "operation": "Self-written metadata, copying and hashing only; no mathematical computation.",
    "successful_final_review_metadata_invocations": 1,
    "mathematical_programs": 0, "received_helpers_executed": 0,
    "candidate_result": "PASS", "mandatory_corrections": 0,
    "author_packet": author, "independent_preparation": prep,
    "source_identities": source_identities,
    "four_shared_source_copies_equal": True,
    "original_packets_modified": False,
    "repository_or_remote_mutations": False,
    "fresh_repository_source_LF": 793,
    "fresh_primary_adopted_renderer_lines": 220,
    "candidate_LF": 224,
}
(ROOT / "identity-verification.json").write_text(json.dumps(evidence, ensure_ascii=False, indent=2) + "\n")
objects = [info(p, p.relative_to(ROOT).as_posix()) for p in sorted(ROOT.rglob("*"))
           if p.is_file() and p != ROOT / "freeze.json"]
freeze = {
    "schema": "BI-v1-complete-independent-review",
    "reviewer": "foundation_audit",
    "verdict": "PASS", "mandatory_corrections": 0,
    "new_review_votes": 1, "new_ancestor_votes": 0,
    "mathematical_programs": 0, "received_helpers_executed": 0,
    "bound_file_count": len(objects),
    "total_packet_file_count": len(objects) + 1,
    "author_packet_unchanged": True, "pre_candidate_preparation_unchanged": True,
    "objects": objects,
}
(ROOT / "freeze.json").write_text(json.dumps(freeze, ensure_ascii=False, indent=2) + "\n")
for original in (author, prep):
    source = Path(original["source_directory"])
    assert info(source / "freeze.json") == original["freeze"]
    for record in json.loads((source / "freeze.json").read_text())["objects"]:
        assert info(source / record["path"], record["path"]) == record
print(json.dumps({
    "verdict": "PASS", "mandatory_corrections": 0,
    "total_files": len(objects) + 1, "bound_files": len(objects),
    "review": info(ROOT / "review-independent-iic-intersections-and-bubble-growth.md"),
    "freeze": info(ROOT / "freeze.json"),
    "author_original_count": author["file_count"],
    "prior_independent_preparation_count": prep["file_count"],
    "math_programs": 0, "received_helpers": 0
}, ensure_ascii=False, indent=2))
