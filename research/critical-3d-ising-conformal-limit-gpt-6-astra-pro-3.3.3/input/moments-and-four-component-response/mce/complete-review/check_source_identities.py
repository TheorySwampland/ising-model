"""Self-authored MCE review metadata only; never import any received helper."""
from pathlib import Path
import datetime
import hashlib
import json

HERE = Path(__file__).resolve().parent
PREP = HERE.parent / "mce-review-preparation"
RECEIVED = HERE / "received"
KEYS = ("bytes", "LF", "CR", "final_LF", "sha256", "git_blob")


def identity(path):
    data = path.read_bytes()
    return {
        "bytes": len(data), "LF": data.count(b"\n"),
        "CR": data.count(b"\r"), "final_LF": data.endswith(b"\n"),
        "sha256": hashlib.sha256(data).hexdigest(),
        "git_blob": hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest(),
    }


def compare(path, expected):
    actual = identity(path)
    differences = {key: {"expected": expected[key], "actual": actual[key]}
                   for key in KEYS if key in expected and expected[key] != actual[key]}
    if differences:
        raise RuntimeError(f"Identity mismatch: {path}: {differences}")
    return actual


def save_new(path, value):
    with path.open("x", encoding="utf-8", newline="\n") as stream:
        json.dump(value, stream, indent=2, ensure_ascii=False)
        stream.write("\n")


prep = json.loads((PREP / "preparation-freeze.json").read_text())
by_sha = {}
for row in prep["bound_files"]:
    by_sha.setdefault(row["sha256"], []).append(row["path"])
inventory = json.loads((RECEIVED / "final-source-inventory.json").read_text())
sources = []
for row in inventory["sources"]:
    original = Path(row["original_path"])
    copied = RECEIVED / row["path"]
    actual = compare(original, row)
    compare(copied, row)
    prep_paths = by_sha.get(row["sha256"], [])
    for path in prep_paths:
        compare(PREP / path, row)
    sources.append({
        "candidate_source_path": row["path"],
        "received_path": str(copied.relative_to(HERE)),
        "original_source_path": str(original),
        **actual,
        "same_byte_paths_in_own_147_bound_preparation": prep_paths,
        "source_intake_stage": "post-preparation new note/manifest" if row["path"] in {
            "sources/mpc-author-acceptance.md", "sources/mpc-acceptance-freeze.json",
            "sources/mpc-source-clarification.md", "sources/mpc-clarification-freeze.json"
        } else "reuse of this reviewer's actual prior complete reading, with exact identity rechecked",
        "copying_or_hashing_implies_body_reading": False,
        "mismatches": 0,
    })

notes_dir = HERE / "post-preparation-source-notes"
notes_dir.mkdir(exist_ok=False)
external_notes = []
for manifest_name in ("mpc-acceptance-freeze.json", "mpc-clarification-freeze.json"):
    manifest_path = RECEIVED / "sources" / manifest_name
    manifest = json.loads(manifest_path.read_text())
    bound = []
    for row in manifest["bound_objects"]:
        original = Path(row["path"])
        actual = compare(original, row)
        if original.suffix == ".json":
            destination = notes_dir / original.name
            with destination.open("xb") as stream:
                stream.write(original.read_bytes())
            compare(destination, row)
            local = str(destination.relative_to(HERE))
        else:
            matches = [source["received_path"] for source in sources if source["sha256"] == actual["sha256"]]
            assert len(matches) == 1
            local = matches[0]
        bound.append({"original_path": str(original), "local_path": local, **actual,
                      "actual_body_read": "full, including the metadata; after preparation freeze",
                      "mismatches": 0})
    external_notes.append({"manifest_path": str(manifest_path.relative_to(HERE)),
                           "manifest_identity": identity(manifest_path),
                           "bound_count": len(bound), "bound_objects": bound,
                           "scope": "Only this two-object disposition/locator packet. No FCC body or its 41-object package was opened or checked by this reviewer."})

result = {
    "kind": "This reviewer's exact original/copy/prior-preparation source reconciliation",
    "checked_at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "reviewer": "/root/source_response_route",
    "candidate_sources": sources,
    "source_count": len(sources),
    "sources_with_same_bytes_in_own_147_bound_preparation": sum(bool(row["same_byte_paths_in_own_147_bound_preparation"]) for row in sources),
    "external_post_preparation_note_packets": external_notes,
    "new_note_metadata_files_copied": 2,
    "all_differences": [],
    "received_helpers_executed": 0,
    "mathematical_programs_executed": 0,
    "new_primary_GET_or_asset_copy": False,
    "FCC_or_new_pool_main_bodies_opened": False,
    "candidate_old_source_or_repository_mutations": 0,
    "MCE_final_verdict": None,
}
save_new(HERE / "source-identity-reconciliation.json", result)
print(json.dumps({"sources_checked": len(sources),
                  "same_bytes_in_own_preparation": result["sources_with_same_bytes_in_own_147_bound_preparation"],
                  "new_note_packets": len(external_notes), "new_metadata_copies": 2,
                  "mismatches": 0, "mathematical_program": False}, ensure_ascii=False))
