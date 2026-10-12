"""Root-authored finite immutable root-reception seal, no proof computation."""
from pathlib import Path
from datetime import datetime, timezone
import argparse
import hashlib
import json

BASE = Path("/workspace/scratch/028fc82c1e64").resolve()
parser = argparse.ArgumentParser()
parser.add_argument("specification")
args = parser.parse_args()

def identity(path):
    b = path.read_bytes()
    b.decode("utf-8")
    return {"bytes": len(b), "LF": b.count(b"\n"), "CR": b.count(b"\r"),
            "final_LF": b.endswith(b"\n"), "sha256": hashlib.sha256(b).hexdigest(),
            "git_blob": hashlib.sha1(b"blob " + str(len(b)).encode() + b"\0" + b).hexdigest()}

spec_path = (BASE / args.specification).resolve()
assert spec_path.is_relative_to(BASE)
spec = json.loads(spec_path.read_bytes())
results = []
for packet in spec["root_packets"]:
    folder = (BASE / packet["directory"]).resolve()
    assert folder.is_relative_to(BASE) and folder.is_dir()
    out = folder / "root-freeze.json"
    assert not out.exists()
    all_entries = list(folder.rglob("*"))
    assert not any(p.is_symlink() for p in all_entries)
    files = sorted(p for p in all_entries if p.is_file())
    assert {str(p.relative_to(folder)) for p in files} == set(packet["resident_members"])
    sources = []
    for item in packet["source_freezes"]:
        path = (BASE / item["path"]).resolve()
        assert path.is_relative_to(BASE) and path.is_file() and not path.is_symlink()
        got = identity(path)
        assert got["sha256"] == item["expected_sha256"]
        sources.append({"path": str(path), "identity": got, "purpose": item["purpose"]})
    doc = {"actor": "/root", "unit": "Ising 3.3.3", "role": packet["role"],
           "frozen_utc": datetime.now(timezone.utc).isoformat(),
           "independent_votes_added": 0, "ancestor_votes_added": 0,
           "members": [{"relative_path": str(p.relative_to(folder)), "identity": identity(p)} for p in files],
           "source_freezes": sources, "resident_files_including_freeze": len(files) + 1,
           "binding_count": len(files) + len(sources), "differences": 0,
           "metadata_writer": "oct12-cwm-publication-preparation/seal_root_packets.py",
           "specification_identity": identity(spec_path),
           "received_helpers_executed_imported_sourced_adapted": 0,
           "mathematical_programs": 0, "original_problem": "OPEN"}
    with out.open("x", encoding="utf-8") as stream:
        stream.write(json.dumps(doc, ensure_ascii=False, indent=2) + "\n")
    results.append({"path": str(out), "identity": identity(out),
                    "members": len(files), "source_freezes": len(sources), "differences": 0})
print(json.dumps({"root_packets": results}))
