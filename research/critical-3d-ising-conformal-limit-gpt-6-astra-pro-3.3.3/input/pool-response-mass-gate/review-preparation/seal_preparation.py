"""Own preparation sealer: bytes, hashes, old anchors, and immutable local manifest only."""
from pathlib import Path
import datetime
import hashlib
import json

ROOT = Path("/workspace/scratch/028fc82c1e64/oct11-source-response-route/mgc-review-preparation")
BASE = ROOT.parent
TARGET = ROOT / "preparation-freeze.json"
KEYS = ("bytes", "LF", "CR", "final_LF", "sha256", "git_blob")
assert not TARGET.exists()

def ident(path):
    raw = path.read_bytes()
    raw.decode("utf-8")
    return {"bytes": len(raw), "LF": raw.count(b"\n"), "CR": raw.count(b"\r"),
            "final_LF": raw.endswith(b"\n"), "sha256": hashlib.sha256(raw).hexdigest(),
            "git_blob": hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()}

receipt = json.loads((ROOT / "intake-and-integrity.json").read_text(encoding="utf-8"))
scope = json.loads((ROOT / "source-scope.json").read_text(encoding="utf-8"))
assert len(scope["records"]) == 44
for row in scope["records"]:
    original = Path(row["original_readonly_path"])
    retained = ROOT / row["retained_path"]
    assert original.resolve().is_relative_to(BASE)
    for path in (original, retained):
        actual = ident(path)
        assert all(actual[k] == row[k] for k in KEYS), (str(path), actual, row)
old_checked = 0
for anchor in receipt["old_freeze_reverification"]:
    path = Path(anchor["original_manifest"])
    assert ident(path)["sha256"] == anchor["sha256"]
    rows = json.loads(path.read_text(encoding="utf-8"))["bound_files"]
    assert len(rows) == anchor["bound_files_checked"]
    for row in rows:
        current = Path(row["path"])
        if not current.is_absolute():
            current = path.parent / current
        assert current.resolve().is_relative_to(BASE)
        actual = ident(current)
        assert all(actual[k] == row[k] for k in KEYS), (str(current), actual, row)
    old_checked += len(rows)
assert old_checked == 296

expected_counts = {"preparation.md": 88, "execution-and-contact.md": 53,
                   "source-scope.json": 879, "intake-and-integrity.json": 56}
for name, count in expected_counts.items():
    assert ident(ROOT / name)["LF"] == count
for name in ("preparation.md", "execution-and-contact.md", "final-readback.md"):
    body = (ROOT / name).read_text(encoding="utf-8")
    assert not any(ord(c) < 32 and c not in "\n\t" for c in body)
files = sorted(p for p in ROOT.rglob("*") if p.is_file() and p != TARGET)
assert len(files) == 51, len(files)
bound = [{"path": str(p.relative_to(ROOT)), **ident(p)} for p in files]
now = datetime.datetime.now(datetime.timezone.utc).isoformat()
freeze = {
    "kind": "MGC independent old-source preparation before candidate delivery",
    "reader": "/root/source_response_route", "frozen_utc": now,
    "initial_phase_clock_utc": receipt["initial_phase_clock_utc"],
    "old_source_objects": 44, "old_source_reading_categories": scope["reading_categories"],
    "current_complete_MCE_main_LF_ranges": [[1, 140], [141, 220], [221, 307]],
    "own_old_complete_PPD_review_reused": True,
    "old_review_disposition": {
        "MCE": "Earlier own single complete scoped PASS; no new vote.",
        "PPD": "Earlier own single complete scoped PASS,0 mandatory/blocker/repair,nonblocking N1; root receiving. No author acceptance/publication object yet received here."
    },
    "new_MGC_candidate_body_formula_roles_request_delivered_or_opened": False,
    "root_mass_gate_selected_LPO_RPF_IRM_J_opened": False,
    "MGC_proof_contributions": 0, "MGC_review_votes": 0, "MGC_verdict": None,
    "source_subset_not_all_nested_packets": True,
    "old_original_binding_counts_rechecked": [63, 74, 159],
    "old_original_bindings_rechecked_before_freeze": old_checked,
    "source_copy_differences": 0, "old_identity_differences": 0,
    "own_uv_metadata_invocations_through_this_seal": 2,
    "own_programs": [{"path": "prepare_sources.py", "invocations": 1},
                     {"path": "seal_preparation.py", "invocations": 1}],
    "mathematical_programs": False, "received_helper_execution_or_import": False,
    "new_remote_or_primary_GETs": 0, "remote_writes": 0,
    "old_objects_modified": False,
    "resolved_display_clipping_events": 1, "unresolved_errors": [],
    "preparation": {"path": "preparation.md", **ident(ROOT / "preparation.md")},
    "execution": {"path": "execution-and-contact.md", **ident(ROOT / "execution-and-contact.md")},
    "source_scope": {"path": "source-scope.json", **ident(ROOT / "source-scope.json")},
    "final_readback": {"path": "final-readback.md", **ident(ROOT / "final-readback.md")},
    "original_problem": "OPEN", "remote_publisher": "/root",
    "bound_count": len(bound), "bound_files": bound,
}
TARGET.write_text(json.dumps(freeze, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
post = json.loads(TARGET.read_text(encoding="utf-8"))
for row in post["bound_files"]:
    actual = ident(ROOT / row["path"])
    assert all(actual[k] == row[k] for k in KEYS), row["path"]
print(json.dumps({"frozen_utc": now, "postfreeze_rehash_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
                  "bound_count": len(bound), "postfreeze_differences": 0,
                  "freeze": {"path": str(TARGET), **ident(TARGET)},
                  "preparation": freeze["preparation"], "execution": freeze["execution"],
                  "source_scope": freeze["source_scope"], "final_readback": freeze["final_readback"]},
                 ensure_ascii=False))
