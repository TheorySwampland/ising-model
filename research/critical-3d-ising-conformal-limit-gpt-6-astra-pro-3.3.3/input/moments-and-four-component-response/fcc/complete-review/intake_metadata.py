"""Independently authored FCC reviewer metadata only; no mathematical computation."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

HERE = Path(__file__).resolve().parent
BASE = HERE.parent.parent
OWN = HERE.parent
AUTHOR = BASE / "oct11-selected-spin-route"
FCC = AUTHOR / "next-augmentation-pool-observation"
CLAR = AUTHOR / "fcc-source-clarification"
ACCEPT = AUTHOR / "mpc-review-author-acceptance"
FIELDS = ("bytes", "LF", "CR", "final_LF", "sha256", "git_blob")


def identity(path):
    raw = path.read_bytes()
    raw.decode("utf-8")
    return {
        "bytes": len(raw), "LF": raw.count(b"\n"), "CR": raw.count(b"\r"),
        "final_LF": raw.endswith(b"\n"),
        "sha256": hashlib.sha256(raw).hexdigest(),
        "git_blob": hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest(),
    }


def compare(expected, actual, label):
    differences = {k: [expected[k], actual[k]] for k in FIELDS if k in expected and expected[k] != actual[k]}
    if differences:
        raise AssertionError({"path": str(label), "differences": differences})


def rows_of(data):
    for key in ("bound_files", "bound_objects", "files"):
        if key in data:
            return key, data[key]
    raise AssertionError({"unsupported_manifest_keys": list(data)})


def verify_manifest(path, expected_sha=None):
    manifest_id = identity(path)
    if expected_sha is not None:
        compare({"sha256": expected_sha}, manifest_id, path)
    data = json.loads(path.read_bytes())
    key, rows = rows_of(data)
    checked = []
    for row in rows:
        source = Path(row["path"])
        if not source.is_absolute():
            source = path.parent / source
        source_id = identity(source)
        compare(row, source_id, source)
        checked.append({"absolute_path": str(source), **source_id})
    return {"manifest": str(path), "manifest_identity": manifest_id,
            "binding_key": key, "bound_count": len(checked), "mismatches": [], "checked": checked}


def exact_copy(source, target):
    target.parent.mkdir(parents=True, exist_ok=True)
    raw = source.read_bytes()
    if target.exists():
        assert target.read_bytes() == raw, str(target)
    else:
        with target.open("xb") as stream:
            stream.write(raw)
    assert source.read_bytes() == target.read_bytes()
    return {"original_absolute_path": str(source), "received_copy": str(target.relative_to(HERE)),
            **identity(target), "raw_equality": True}


packets = [
    (FCC / "fcc-freeze.json", "53636ec53ffc3f69f36a94a0dcc3fb69e4179a064afbf7c893de079918155723", "received-fcc"),
    (CLAR / "clarification-freeze.json", "c48ef3674267355b17f1a17c1f85551a77cabf75f33ee726742f3261620e54eb", "received-clarification"),
    (ACCEPT / "acceptance-freeze.json", "46c6b6adda0b3380cb0fa492a888dae56def742353ef076f1d6b75757f092432", "received-mpc-acceptance"),
]
packet_checks = []
copies = []
for manifest, expected_sha, target_dir in packets:
    checked = verify_manifest(manifest, expected_sha)
    packet_checks.append(checked)
    for row in checked["checked"]:
        source = Path(row["absolute_path"])
        relative = source.relative_to(manifest.parent)
        copies.append(exact_copy(source, HERE / target_dir / relative))
    copies.append(exact_copy(manifest, HERE / target_dir / manifest.name))

source_manifest = json.loads((FCC / "fcc-source-manifest.json").read_bytes())
source_pair_checks = []
for row in source_manifest["sources"]:
    original = Path(row["original_local_path"])
    candidate_copy = FCC / row["copied_path"]
    compare(row["identity"], identity(original), original)
    compare(row["identity"], identity(candidate_copy), candidate_copy)
    assert original.read_bytes() == candidate_copy.read_bytes()
    source_pair_checks.append({"original_absolute_path": str(original), "candidate_copy": str(candidate_copy),
                              **identity(original), "raw_equality": True})

old_manifests = [
    (OWN / "fcc-preparation/freeze.json", "81e6d22d32a7d1ee3a879156a16e67405258a77ed8751e71963079c3ae95239e"),
    (OWN / "mpc-review/review-freeze.json", "bea7b2c8b4c64db420866855a0e7090a790c581fb583ee89dc51fa47d4374c0b"),
    (AUTHOR / "next-terminal-natural-observation/mpc-freeze.json", "b5e847045fc7deebac854a9e8352cd2219c644747f5702ba22db4bbf7d4af192"),
    (AUTHOR / "candidate-freeze.json", "4d6dc803306d6cfb89b36951f99f6a196eaf8199b1819e59dc97fcd43b95e4aa"),
    (AUTHOR / "next-selected-moment/cms-freeze.json", "c3bca6df4a40f6b659123d8dea4921503a2633c237ecd11ac41de848f3500711"),
]
old_checks = [verify_manifest(path, sha) for path, sha in old_manifests]

clarification_source_checks = []
for row in json.loads((CLAR / "source-identities.json").read_bytes())["objects"]:
    source = Path(row["path"])
    compare(row, identity(source), source)
    clarification_source_checks.append({"absolute_path": str(source), **identity(source)})

own_sha_index = {}
for check in old_checks[:2]:
    for row in check["checked"]:
        own_sha_index.setdefault(row["sha256"], []).append(row["absolute_path"])
own_matches = []
for row in source_manifest["sources"]:
    own_matches.append({"candidate_source": row["copied_path"], "identity": row["identity"],
                        "same_byte_previous_own_bound_paths": own_sha_index.get(row["identity"]["sha256"], []),
                        "semantic_reading_not_inferred_from_hash": True})

evidence_paths = [
    "fcc-preparation/freeze.json",
    "fcc-preparation/independent-source-preparation.md",
    "fcc-preparation/contact-and-execution.md",
    "fcc-preparation/source-reading-coverage.json",
    "fcc-preparation/primary-source-provenance.json",
    "mpc-review/review-freeze.json",
    "mpc-review/complete-independent-review.md",
    "mpc-review/source-reading-and-scope.md",
    "mpc-review/source-object-coverage.json",
    "mpc-review/fixed-get-provenance.json",
]
evidence_copies = [exact_copy(OWN / relative, HERE / "retained-own-evidence" / relative) for relative in evidence_paths]

receipt = {
    "reviewer": "/root/main_frontier_audit", "candidate": "FCC-v1",
    "checked_utc": datetime.now(timezone.utc).isoformat(),
    "metadata_only": True, "received_helpers_executed": False, "mathematical_programs_executed": False,
    "new_remote_GETs": 0, "remote_writes": 0, "old_objects_modified": False,
    "packet_checks": packet_checks, "received_files": copies,
    "author_source_pairs": source_pair_checks, "own_and_old_manifest_checks": old_checks,
    "clarification_source_checks": clarification_source_checks,
    "candidate_sources_vs_own_previous_bytes": own_matches,
    "retained_own_evidence_copies": evidence_copies,
    "semantic_scope": "Hashes and whole UTF-8 checks establish object identity only; exact personal reading ranges are recorded separately.",
}
destination = HERE / "intake-receipt.json"
assert not destination.exists(), "Do not overwrite an existing intake receipt"
destination.write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({"packet_bound_counts": [r["bound_count"] for r in packet_checks],
                  "received_copies_including_freezes": len(copies), "source_pairs": len(source_pair_checks),
                  "own_and_old_bound_counts": [r["bound_count"] for r in old_checks],
                  "clarification_source_objects": len(clarification_source_checks),
                  "retained_own_evidence_copies": len(evidence_copies),
                  "mismatches": 0, "receipt": identity(destination)}, ensure_ascii=False))
