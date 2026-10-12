"""Own read-only MGC intake and local byte-copy metadata; no received helper is imported."""
from pathlib import Path
import datetime
import hashlib
import json

BASE = Path("/workspace/scratch/028fc82c1e64/oct11-source-response-route")
AUTHOR = Path("/workspace/scratch/028fc82c1e64/oct11-root-continuation/pool-response-mass-gate")
HERE = BASE / "mgc-review"
RECEIVED = HERE / "received"
KEYS = ("bytes", "LF", "CR", "final_LF", "sha256", "git_blob")

def ident(path):
    raw = path.read_bytes()
    raw.decode("utf-8")
    return {"bytes": len(raw), "LF": raw.count(b"\n"), "CR": raw.count(b"\r"),
            "final_LF": raw.endswith(b"\n"), "sha256": hashlib.sha256(raw).hexdigest(),
            "git_blob": hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()}

freeze_path = AUTHOR / "candidate-freeze.json"
freeze_identity = ident(freeze_path)
assert freeze_identity["sha256"] == "a51b98ec0fc296609f2eac1e47bcfbbc6e83826604730386f115a00d1fb66233"
assert freeze_identity["git_blob"] == "ef703300e303d43c415032849584ac4e311b5892"
freeze = json.loads(freeze_path.read_text(encoding="utf-8"))
assert len(freeze["bound_files"]) == 36
prior_checks = []
prior_by_sha = {}
for relative, count, expected in [
    ("mgc-review-preparation/preparation-freeze.json", 51, "0b45d44ad194bc142ef6a362f9b9a65d7781c7982f4ab9d99a68a3c9a3d99a6c"),
    ("ppd-review/review-freeze.json", 74, "f319eb7c27e230637e725b731011b8f632e4814703a25fa85f5513246c2598fd"),
]:
    path = BASE / relative
    assert ident(path)["sha256"] == expected
    rows = json.loads(path.read_text(encoding="utf-8"))["bound_files"]
    assert len(rows) == count
    for row in rows:
        old = path.parent / row["path"]
        meta = ident(old)
        assert all(meta[k] == row[k] for k in KEYS), str(old)
        prior_by_sha.setdefault(meta["sha256"], []).append(str(old))
    prior_checks.append({"manifest": str(path), **ident(path), "bound_checked": count, "differences": 0})
received = []
for row in freeze["bound_files"] + [{"path": "candidate-freeze.json", **freeze_identity}]:
    source = AUTHOR / row["path"]
    assert source.resolve().is_relative_to(AUTHOR)
    actual = ident(source)
    assert all(actual[k] == row[k] for k in KEYS), str(source)
    destination = RECEIVED / row["path"]
    assert not destination.exists(), str(destination)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(source.read_bytes())
    assert ident(destination) == actual
    received.append({"received_path": str(destination.relative_to(HERE)),
                     "original_author_path": str(source), **actual,
                     "earlier_exact_byte_matches_in_own_preparation_or_PPD_review": prior_by_sha.get(actual["sha256"], [])})
assert ident(RECEIVED / freeze["main"])["sha256"] == "c9e88ffec1bf252d21607f54ef2f9369ea8e3a99a4358c90b089977b0f93de57"
receipt = {
    "candidate": "MGC-v1", "reader": "/root/source_response_route", "new_proof_author": "/root",
    "initial_review_phase_clock_utc": "2026-10-12 04:03:37 UTC",
    "received_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "new_review_directory_absent_before_creation": True,
    "prior_preparation_received_by_root_before_formal_handoff": True,
    "root_preparation_intake_clipping_disclosed_and_recovered_not_zero": True,
    "formal_candidate_contact_after_old_preparation_freeze": True,
    "main_body_read_at_this_initial_receipt": False, "verdict_at_this_stage": None,
    "author_bound_count": 36, "author_manifest_count": 1, "received_total": len(received),
    "identity_differences": 0, "prior_integrity": prior_checks, "objects": received,
    "own_uv_metadata_invocations_so_far": 1, "mathematical_programs": False,
    "received_helper_execution_or_import": False, "remote_GETs": 0, "remote_writes": 0,
    "old_objects_modified": False,
    "selected_LPO_RPF_HV_IRM_J_or_root_followon_routes_opened": False,
    "original_problem": "OPEN",
}
out = HERE / "intake-receipt.json"
assert not out.exists()
out.write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps({"received_utc": receipt["received_utc"], "objects": len(received), "differences": 0,
                  "prior_bound_checked": [x["bound_checked"] for x in prior_checks],
                  "source_objects_not_matched_to_prior_subset": [x["received_path"] for x in received
                    if "/sources/" in x["received_path"] and not x["earlier_exact_byte_matches_in_own_preparation_or_PPD_review"]],
                  "author_freeze": freeze_identity, "intake_receipt": ident(out)}))
