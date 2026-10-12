"""Self-authored review metadata: copy only explicitly identified old support."""
from pathlib import Path
import datetime
import hashlib
import json

HERE = Path(__file__).resolve().parent
PREP = HERE.parent / "mce-review-preparation"
DEST = HERE / "source-reuse"
DEST.mkdir(exist_ok=False)
KEYS = ("bytes", "LF", "CR", "final_LF", "sha256", "git_blob")


def identity(path):
    data = path.read_bytes()
    return {"bytes": len(data), "LF": data.count(b"\n"), "CR": data.count(b"\r"),
            "final_LF": data.endswith(b"\n"), "sha256": hashlib.sha256(data).hexdigest(),
            "git_blob": hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()}


prep_manifest = json.loads((PREP / "preparation-freeze.json").read_text())
prep_by_path = {row["path"]: row for row in prep_manifest["bound_files"]}
specified = [
    ("CFK.md", "received-mpc/prior-selected/sources/peer336/work/current-fk-completion.md", "prior full personal reading350 LF; current targeted reread96-165"),
    ("CFK-review.md", "received-mpc/prior-selected/sources/peer336/msg/current-fk-completion-review.md", "prior full personal reading211 LF; no current new full reread"),
    ("FRA.md", "received-mpc/candidate/sources/root-mass-fk-moments-and-current-attachment.md", "prior full personal reading207 LF; current targeted reread1-65,103-139"),
    ("FRA-review.md", "received-mpc/candidate/sources/review-root-mass-fk-moments-and-current-attachment.md", "prior full personal reading123 LF; no current new full reread"),
    ("GM.md", "received-mpc/candidate/sources/gaussian-root-mass-in-the-original-current-iic.md", "prior full personal reading201 LF; no current new full reread"),
    ("GM-review.md", "received-mpc/candidate/sources/review-gaussian-root-mass-in-the-original-current-iic.md", "prior full personal reading114 LF; current targeted redisplay29,74,91,107"),
    ("SG.md", "received-mpc/candidate/sources/original-susceptibility-bound.md", "prior full personal reading202 LF; no current new full reread"),
    ("SG-review.md", "received-mpc/candidate/sources/peer332-review-susceptibility-growth-adoption.md", "prior full personal reading164 LF; no current new full reread"),
    ("old-preparation.md", "preparation.md", "own full115-LF frozen preparation; reused unchanged"),
    ("old-preparation-execution.md", "execution-and-contact.md", "own full65-LF frozen execution; reused unchanged"),
    ("old-preparation-final-readback.md", "final-readback.md", "own full17-LF prior final readback; reused unchanged"),
    ("prior-primary-reading.json", "primary-reading.json", "own prior actual primary scope only; current full metadata reread"),
]
rows = []
for filename, relative, reading in specified:
    original = PREP / relative
    actual = identity(original)
    expected = prep_by_path[relative]
    assert all(actual[key] == expected[key] for key in KEYS if key in expected), relative
    destination = DEST / filename
    with destination.open("xb") as stream:
        stream.write(original.read_bytes())
    assert identity(destination) == actual
    rows.append({"local_path": str(destination.relative_to(HERE)), "original_path": str(original),
                 **actual, "prior_preparation_bound_path": relative, "reading": reading})

for filename, original, anchor, reading in [
    ("old-preparation-freeze.json", PREP / "preparation-freeze.json", "intake-receipt.json: old_preparation", "whole own original freeze147 bound; original relative paths continue to refer to the original preparation directory"),
    ("tpg-primary-reading.json", HERE.parent / "tpg-review" / "primary-reading.json", "../tpg-review/review-freeze.json", "own prior actual Newman and DSS scope only; current full metadata reread, no new primary GET"),
]:
    actual = identity(original)
    if filename == "old-preparation-freeze.json":
        expected = json.loads((HERE / "intake-receipt.json").read_text())["old_preparation"]
    else:
        manifest = json.loads((HERE.parent / "tpg-review" / "review-freeze.json").read_text())
        candidates = manifest.get("bound_files", manifest.get("bound_objects", []))
        matches = [row for row in candidates if row.get("sha256") == actual["sha256"]]
        assert matches, "Exact own TPG primary-reading scope missing from its freeze"
        expected = matches[0]
    assert all(actual[key] == expected[key] for key in KEYS if key in expected)
    destination = DEST / filename
    with destination.open("xb") as stream:
        stream.write(original.read_bytes())
    assert identity(destination) == actual
    rows.append({"local_path": str(destination.relative_to(HERE)), "original_path": str(original),
                 **actual, "identity_anchor": anchor, "reading": reading})

result = {"kind": "Exact unchanged prior support reused by the same reviewer",
          "copied_at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
          "objects": rows, "copied_count": len(rows), "mismatches": [],
          "source_bodies": 8, "own_prior_scope_or_preparation_metadata": 6,
          "new_primary_assets": 0, "received_helpers_executed": 0, "mathematical_programs": 0,
          "scope": "Copies preserve original bytes and prior reading stages. Nested historical manifest paths are external references to the original packet, not a claim of a self-contained147-object copy here."}
with (HERE / "old-source-reuse.json").open("x", encoding="utf-8", newline="\n") as stream:
    json.dump(result, stream, indent=2, ensure_ascii=False)
    stream.write("\n")
print(json.dumps({"copied": len(rows), "old_source_bodies": 8, "scope_metadata": 6, "mismatches": 0, "mathematical_program": False}))
