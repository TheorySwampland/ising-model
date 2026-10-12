"""Own FNC pre-candidate source-copy metadata. Does not execute received code or mathematics."""
from pathlib import Path
import datetime
import hashlib
import json

HERE = Path("/workspace/scratch/028fc82c1e64/oct11-source-response-route/fnc-review-preparation")
OWN = HERE.parent
WS = OWN.parent
KEYS = ("bytes", "LF", "CR", "final_LF", "sha256", "git_blob")


def ident(path):
    assert path.resolve().is_relative_to(WS) and path.is_file() and not path.is_symlink(), str(path)
    raw = path.read_bytes()
    raw.decode("utf-8")
    return {"bytes": len(raw), "LF": raw.count(b"\n"), "CR": raw.count(b"\r"),
            "final_LF": raw.endswith(b"\n"), "sha256": hashlib.sha256(raw).hexdigest(),
            "git_blob": hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()}


def copy(source, destination, expected=None):
    actual = ident(source)
    if expected is not None:
        assert all(actual[key] == expected[key] for key in KEYS), (str(source), actual, expected)
    assert not destination.exists(), str(destination)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(source.read_bytes())
    assert ident(destination) == actual
    return {"original_path": str(source), "retained_path": destination.relative_to(HERE).as_posix(), **actual}


def members(data):
    rows = data.get("bound_files", data.get("bound_objects", data.get("files")))
    assert isinstance(rows, list)
    return rows


packets = [
    ("RPF", WS / "oct11-selected-spin-route/next-irm-minimum-hit-response", "rpf-freeze.json",
     "cbac80213f3db59e26ab2149b2abc5474ad92699416eab46453a30d7aab3bcd6", 37, "received-rpf"),
    ("LPO-author", WS / "oct11-selected-spin-route/next-completed-unit-noise-response", "lpo-freeze.json",
     "f1ba716c4e1b70eb24fa70542ca20de9a9e745fd3932111fa779f58a5f5d7bae", 30, "received-lpo"),
    ("LPO-review", WS / "oct11-main-frontier-audit/lpo-review", "review-freeze.json",
     "d4f3a13ff8d64459c9e972e4c7519c5c55b9891b9170f4395ba200d04db078b1", 54, "received-lpo-review"),
    ("LPO-acceptance", WS / "oct11-selected-spin-route/lpo-review-author-acceptance", "acceptance-freeze.json",
     None, 2, "received-lpo-acceptance"),
]
packet_records = []
all_copies = []
for label, base, name, sha, count, folder in packets:
    manifest = base / name
    manifest_id = ident(manifest)
    if sha is not None:
        assert manifest_id["sha256"] == sha, label
    data = json.loads(manifest.read_text(encoding="utf-8"))
    rows = members(data)
    assert len(rows) == count, label
    copies = []
    for row in rows:
        path = Path(row["path"])
        if not path.is_absolute():
            path = base / path
        relative = path.relative_to(base)
        copies.append(copy(path, HERE / folder / relative, row))
    copies.append(copy(manifest, HERE / folder / name, manifest_id))
    expected_names = {Path(x["original_path"]).relative_to(base).as_posix() for x in copies}
    actual_names = {p.relative_to(base).as_posix() for p in base.rglob("*") if p.is_file()}
    assert expected_names == actual_names, (label, actual_names - expected_names)
    all_copies.extend(copies)
    packet_records.append({"packet": label, "original_manifest": str(manifest), **manifest_id,
                           "bound_checked": count, "manifest_included": True,
                           "retained_objects": len(copies), "identity_differences": 0,
                           "semantic_reading_not_inferred_from_copy": True})

acceptance = HERE / "received-lpo-acceptance/selected-author-acceptance.md"
assert ident(acceptance)["sha256"] == "f39ceea10672f5ab5c25270baa736851686b27355f855e2fca6bfb561b20d262"
hv_base = WS / "oct11-root-continuation/peer3310-batch14-intake"
hv_manifest = json.loads((hv_base / "intake-freeze.json").read_text(encoding="utf-8"))
hv_allowed = {"history-variance-loss.md", "history-variance-loss-review.md", "read-only-intake.md",
              "source-reading-receipt.json", "acquisition-record.json"}
hv_records = []
for row in members(hv_manifest):
    if row["path"] in hv_allowed:
        hv_records.append(copy(hv_base / row["path"], HERE / "received-hv" / row["path"], row))
assert len(hv_records) == 5
hv_records.append(copy(hv_base / "intake-freeze.json", HERE / "received-hv/intake-freeze.json"))
assert ident(HERE / "received-hv/history-variance-loss.md")["git_blob"] == "51bce2bea74aff7f97f0d4ef39ef51636bcf4d54"
assert ident(HERE / "received-hv/history-variance-loss-review.md")["git_blob"] == "2fcc1b947198bea8b30471a98b8c763f1a782139"
all_copies.extend(hv_records)

prior_specs = [
    ("ssg-preparation.md", OWN / "ssg-review-preparation/preparation.md"),
    ("ssg-contact-history.md", OWN / "ssg-review-preparation/contact-history.md"),
    ("ssg-source-identities.json", OWN / "ssg-review-preparation/source-identities.json"),
    ("ssg-preparation-freeze.json", OWN / "ssg-review-preparation/preparation-freeze.json"),
    ("ppd-preparation.md", OWN / "ppd-review-preparation/preparation.md"),
    ("ppd-preparation-source-scope.json", OWN / "ppd-review-preparation/source-scope.json"),
    ("ppd-preparation-freeze.json", OWN / "ppd-review-preparation/preparation-freeze.json"),
    ("ppd-review-source-scope.md", OWN / "ppd-review/source-reading-and-scope.md"),
    ("ppd-review-freeze.json", OWN / "ppd-review/review-freeze.json"),
    ("mgc-review-freeze.json", OWN / "mgc-review/review-freeze.json"),
    ("mgc-review-source-scope.md", OWN / "mgc-review/source-reading-and-scope.md"),
]
prior_copies = [copy(path, HERE / "prior-own" / name) for name, path in prior_specs]
all_copies.extend(prior_copies)

personal_dirs = [OWN / "ssg-review-preparation/source", OWN / "ppd-review-preparation/source-reuse",
                 OWN / "ppd-review/received", OWN / "mgc-review/received"]
match_index = {}
for folder in personal_dirs:
    for path in folder.rglob("*"):
        if path.is_file() and path.suffix in (".md", ".json"):
            sha = ident(path)["sha256"]
            match_index.setdefault(sha, []).append(str(path))
for row in all_copies:
    row["earlier_own_exact_byte_matches"] = match_index.get(row["sha256"], [])
    row["byte_match_alone_does_not_prove_semantic_reading"] = True

result = {
    "task": "FNC independent old-source preparation before any FNC candidate contact",
    "reader": "/root/source_response_route", "recorded_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "initial_clock_utc": "2026-10-12 04:28:47 UTC", "new_directory_test_absent_exit_code": 0,
    "topic_known": "Actual first current and ordinary FK auxiliary completion; weighted response under original selection and comparison of two FK laws",
    "topic_blindness_claim": False, "FNC_main_formulas_roles_or_request_received_or_read": False,
    "packet_checks": packet_records, "HV_allowed_copies": hv_records,
    "HV_fixed_ref": "fcdc5c82958cefb3a8d07606b3776adb54dd2c1e",
    "HV_acquisition_scope": "Current source UTF-8 copied from root fixed-GET intake and independently hashed; no new GET by this reader, no inherited root reading",
    "HV_intake_bindings_checked": 5, "HV_intake_bound_bodies_intentionally_unread_unhashed_uncopied": ["retained-gram-response.md", "retained-gram-response-review.md"],
    "RG_indirect_contact": "Authorized root read-only-intake.md76 contains a RG summary section and formulas; actually read as the root intake record, no direct RG body reading and no RG theorem adopted",
    "old_HV_719_LF_math_freeze_acquired_or_independently_diffed": False,
    "prior_own_evidence": prior_copies,
    "retained_copy_count": len(all_copies), "copies": all_copies, "identity_differences": 0,
    "initial_semantic_status": {
        "RPF_main": "Not yet read at this metadata receipt; author-frozen pending independent review; no RPF vote",
        "HV_main_and_review": "Not yet directly read at this receipt; root receipt/read-only-intake read, not inherited",
        "LPO": "First formal source handoff in this task; no earlier body reading; author/review metadata received, whole body intake pending",
        "MGC": "Own complete review already frozen; root receipt acknowledged, root full intake/author acceptance not yet delivered",
        "prior_LPO_generalization": "Root corrected earlier phrase suggesting LPO had been read; no historical reading added",
    },
    "execution": {
        "own_uv_metadata_invocations_so_far": 1,
        "mathematical_programs": False, "received_helpers_executed_imported_or_sourced": False,
        "new_remote_GETs": 0, "remote_writes": 0, "old_objects_modified": False,
        "initial_outer_display_clipping": "One combined functions result clipped RPF role/request/readback and a broad own old-file inventory; all RPF role73/request27/readback11 immediately recovered in one complete standalone display. File listing is navigation only.",
        "RG_direct_bodies_opened": False, "forbidden_FNC_or_other_new_routes_opened": False,
    },
    "FNC_verdict": None, "new_source_review_votes": 0, "original_problem": "OPEN",
}
output = HERE / "initial-intake.json"
assert not output.exists()
output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps({"recorded_utc": result["recorded_utc"], "packet_bound_counts": [x["bound_checked"] for x in packet_records],
                  "HV_checked_bindings": 5, "RG_bodies_read_hashed_or_copied": 0,
                  "prior_own_evidence": len(prior_copies), "retained_copy_count": len(all_copies),
                  "identity_differences": 0, "initial_intake_identity": ident(output)}, ensure_ascii=False, indent=2))
