"""Author-written QRC text identity freeze. No mathematical computation."""

from datetime import datetime, timezone
from pathlib import Path
import hashlib
import json

BASE = Path("/workspace/scratch/028fc82c1e64/oct12-positive-response-recovery")
TARGET = BASE / "qrc-freeze.json"


def identity(path):
    data = path.read_bytes()
    data.decode("utf-8")
    return {
        "bytes": len(data),
        "lf": data.count(b"\n"),
        "cr": data.count(b"\r"),
        "final_lf": data.endswith(b"\n"),
        "sha256": hashlib.sha256(data).hexdigest(),
        "git_blob": hashlib.sha1(
            b"blob " + str(len(data)).encode("ascii") + b"\0" + data
        ).hexdigest(),
    }


if TARGET.exists():
    raise SystemExit("Refusing to replace an existing QRC freeze")

old = json.loads((BASE / "old-source-locators.json").read_text("utf-8"))
old_checks = []
for item in old["sources"]:
    actual = identity(Path(item["path"]))
    if actual != item["identity"]:
        raise SystemExit("Old source identity changed: " + item["label"])
    old_checks.append({
        "label": item["label"],
        "path": item["path"],
        "identity": actual,
        "comparison": "matches author's original metadata inventory",
    })

remote_blobs = {
    "postformation-peer338/VB-main.md": "e036400aacbc7d3773a5155102c8ed3b73e631fc",
    "postformation-peer338/VB-review.md": "a32ea3784d700d9cbdf2c40bf85457e0ce80e36b",
    "navigation/peer338-ENTRY.md": "c411bc3b5a7f939a50d693eaf7897f673f6dc794",
}
remote_checks = []
for name, expected_blob in remote_blobs.items():
    actual = identity(BASE / name)
    if actual["git_blob"] != expected_blob:
        raise SystemExit("Received source differs from fixed GitHub blob: " + name)
    remote_checks.append({
        "relative_path": name,
        "fixed_ref": "6101624ab88b72a80d213d93d431643d545cd1fb",
        "expected_git_blob": expected_blob,
        "identity": actual,
    })

members = []
for path in sorted(BASE.rglob("*")):
    if path.is_file() and path != TARGET:
        members.append({
            "relative_path": str(path.relative_to(BASE)),
            "absolute_path": str(path),
            "identity": identity(path),
        })

manifest = {
    "candidate": "QRC-v1",
    "unit": "Ising 3.3.3",
    "proof_author": "/root/positive_response_recovery",
    "independent_reviews_at_author_freeze": 0,
    "frozen_at_utc": datetime.now(timezone.utc).isoformat(),
    "main": "query-restoration-variance-and-paid-terminal-clearing.md",
    "scope": "Complete author candidate, support, received comparison sources and bounded navigation",
    "member_count": len(members),
    "members": members,
    "unchanged_direct_old_sources": old_checks,
    "fixed_remote_source_checks": remote_checks,
    "execution": {
        "this_helper": "Author-written and fully read metadata only",
        "metadata_uv_runs_including_this_freeze": 2,
        "mathematical_programs": 0,
        "received_helper_executions_or_imports": 0,
        "github_read_gets": 5,
        "github_read_failures": 0,
        "remote_mutations": 0,
        "plugin_cache_actions": 0,
        "outer_display_clips": 1,
        "clip_recovery": "Peer335 ENTRY lines 1-89 actually displayed; no whole-file reading claim",
    },
}
TARGET.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", "utf-8")
main_entry = next(item for item in members if item["relative_path"] == manifest["main"])
print(json.dumps({
    "freeze_path": str(TARGET),
    "freeze_identity": identity(TARGET),
    "member_count": len(members),
    "old_sources_unchanged": len(old_checks),
    "remote_blobs_matched": len(remote_checks),
    "main_identity": main_entry["identity"],
    "frozen_at_utc": manifest["frozen_at_utc"],
}, ensure_ascii=False, indent=2))
