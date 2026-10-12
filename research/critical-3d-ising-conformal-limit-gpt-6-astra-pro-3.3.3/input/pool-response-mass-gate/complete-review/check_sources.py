"""Own MGC source identity/reuse and historical-disposition metadata; no mathematics."""
from pathlib import Path
import datetime
import hashlib
import json
import re

HERE = Path("/workspace/scratch/028fc82c1e64/oct11-source-response-route/mgc-review")
OWN = HERE.parent
WORKSPACE = OWN.parent
RECEIVED = HERE / "received"
KEYS = ("bytes", "LF", "CR", "final_LF", "sha256", "git_blob")

def ident(path):
    raw = path.read_bytes()
    raw.decode("utf-8")
    return {"bytes": len(raw), "LF": raw.count(b"\n"), "CR": raw.count(b"\r"),
            "final_LF": raw.endswith(b"\n"), "sha256": hashlib.sha256(raw).hexdigest(),
            "git_blob": hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()}

def new_json(path, value):
    assert not path.exists(), str(path)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

source_manifest = json.loads((RECEIVED / "source-manifest.json").read_text(encoding="utf-8"))
config = json.loads((RECEIVED / "source-copy-config.json").read_text(encoding="utf-8"))
intake = json.loads((HERE / "intake-receipt.json").read_text(encoding="utf-8"))
by_received = {r["received_path"]: r for r in intake["objects"]}
assert len(source_manifest["sources"]) == len(config["sources"]) == 26
source_rows = []
for row, cfg in zip(source_manifest["sources"], config["sources"]):
    assert all(row[k] == cfg[k] for k in ("destination", "source_path", "actual_root_read_scope"))
    source = Path(row["source_path"])
    assert source.resolve().is_relative_to(WORKSPACE)
    for path in (source, RECEIVED / row["destination"]):
        actual = ident(path)
        assert all(actual[k] == row[k] for k in KEYS), (str(path), actual, row)
    received = by_received["received/" + row["destination"]]
    source_rows.append({
        "received_path": "received/" + row["destination"], "original_source_path": str(source),
        **{k: row[k] for k in KEYS},
        "earlier_exact_byte_matches": received["earlier_exact_byte_matches_in_own_preparation_or_PPD_review"],
        "all_original_author_copy_and_received_copy_identities_match": True,
        "new_post_preparation_source": row["destination"] == "sources/MCE-author-acceptance.md",
        "author_reading_claim_is_not_reviewer_reading": True,
    })

old_checks = []
for row in source_manifest["prior_freeze_byte_checks"]:
    path = Path(row["manifest"])
    actual = ident(path)
    assert all(actual[k] == row[k] for k in KEYS), str(path)
    data = json.loads(path.read_text(encoding="utf-8"))
    rows = data.get("bound_files", data.get("bound_objects", data.get("files")))
    assert isinstance(rows, list)
    assert len(rows) == row["bound_objects_checked"]
    for member in rows:
        obj = Path(member["path"])
        if not obj.is_absolute():
            obj = path.parent / obj
        assert obj.resolve().is_relative_to(WORKSPACE)
        actual_member = ident(obj)
        assert all(actual_member[k] == member[k] for k in KEYS), str(obj)
    old_checks.append({"original_manifest": str(path), **ident(path),
                       "bound_objects_checked": len(rows), "differences": 0,
                       "scope": "Own independent byte checks only; no received helper or inherited semantic reading."})
assert sum(x["bound_objects_checked"] for x in old_checks) == 212

copies = []
specs = [
    ("prior-preparation/preparation.md", OWN / "mgc-review-preparation/preparation.md"),
    ("prior-preparation/execution-and-contact.md", OWN / "mgc-review-preparation/execution-and-contact.md"),
    ("prior-preparation/final-readback.md", OWN / "mgc-review-preparation/final-readback.md"),
    ("prior-preparation/source-scope.json", OWN / "mgc-review-preparation/source-scope.json"),
    ("prior-preparation/preparation-freeze.json", OWN / "mgc-review-preparation/preparation-freeze.json"),
]
for name in ("complete-independent-review.md", "source-reading-and-scope.md", "contact-and-execution.md",
             "formula-and-request-coverage.json", "source-object-coverage.json",
             "posthandoff-source-intake.json", "review-freeze.json"):
    specs.append(("prior-ppd-review/" + name, OWN / "ppd-review" / name))
specs.append(("prior-fcc-review/review-freeze.json", WORKSPACE / "oct11-main-frontier-audit/fcc-review/review-freeze.json"))
for dest_name, source in specs:
    dest = HERE / dest_name
    assert not dest.exists()
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(source.read_bytes())
    assert ident(dest) == ident(source)
    copies.append({"retained_path": dest_name, "original_path": str(source), **ident(source),
                   "scope": "Exact prior personal-reading/evidence object; nested freeze paths still refer to original packages."})

ppd_sources = json.loads((OWN / "ppd-review/posthandoff-source-intake.json").read_text(encoding="utf-8"))
history_rows = []
for name in ("swq-main.md", "swq-review.md", "scpp-main.md", "scpp-review.md"):
    path = OWN / "ppd-review/received/sources" / name
    history_rows.append({"name": name, "actual_earlier_PPD_review_source": str(path), **ident(path),
                         "PPD_old_preparation_stage": "Bytes only; not yet directly read.",
                         "PPD_complete_review_stage": "Actually read completely by this reader after that preparation.",
                         "current_stage": "Prior own complete source reading, not unread and not a fresh MGC-source adoption."})
assert sum(x["LF"] for x in history_rows) == 941
main = (RECEIVED / "uniform-pool-response-mass-gate-and-density-cost.md").read_text(encoding="utf-8").splitlines()
tag_locations = [{"tag": m.group(1), "LF": n} for n, line in enumerate(main, 1)
                 for m in re.finditer(r"\\tag\{(MGC\d+)\}", line)]
assert [x["tag"] for x in tag_locations] == ["MGC" + str(n) for n in range(1, 28)]
notes = (RECEIVED / "derivation-notes.md").read_text(encoding="utf-8").splitlines()
note_tags = [{"tag": m.group(1), "LF": n} for n, line in enumerate(notes, 1)
             for m in re.finditer(r"\\tag\{(G\d+)\}", line)]
assert [x["tag"] for x in note_tags] == ["G" + str(n) for n in range(1, 13)]
result = {
    "candidate": "MGC-v1", "reader": "/root/source_response_route",
    "recorded_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "sources": source_rows, "source_count": len(source_rows), "source_identity_differences": 0,
    "old_original_freezes": old_checks, "old_original_binding_total": 212,
    "extra_evidence_copies": copies, "extra_evidence_count": len(copies),
    "source_history_clarification": {
        "SWQ_SCPP_actual_four_bodies": history_rows, "actual_full_LF": 941,
        "own_frozen_PPD_review_scope_sections": "§1 historical six unread at prep; §4 subsequent actual four full reads.",
        "new_MGC_preparation_tail_language": "Historical unread wording is restricted to its stated earlier-preparation stage; it is not current unread status.",
        "RP": "Two bodies remain directly unread. No RP reading or theorem is adopted.",
        "old_freezes_changed": False,
    },
    "later_PPD_disposition": {
        "report": "prior-ppd-review/complete-independent-review.md",
        "review_freeze": "prior-ppd-review/review-freeze.json",
        "actual": "Own one complete PASS within scope,0 mandatory/blocker/repair,nonblocking N1.",
        "author_formation_pending_history_retained": True,
        "PPD_author_acceptance_object_received_or_opened": False,
        "new_PPD_vote": False,
    },
    "new_MCE_acceptance_read": "received/sources/MCE-author-acceptance.md, whole19LF, first current formal post-preparation intake.",
    "main_formula_locations": tag_locations, "historical_note_formula_locations": note_tags,
    "own_uv_metadata_invocations_so_far": 2, "mathematical_programs": False,
    "received_helper_execution_or_import": False, "new_remote_or_primary_GETs": 0,
    "current_review_verdict": None, "original_problem": "OPEN",
}
new_json(HERE / "source-identity-and-history.json", result)
print(json.dumps({"recorded_utc": result["recorded_utc"], "sources": len(source_rows),
                  "old_binding_counts": [x["bound_objects_checked"] for x in old_checks],
                  "old_binding_total": 212, "differences": 0, "retained_extra_evidence": len(copies),
                  "SWQ_SCPP_prior_full_LF": 941, "main_formula_locations": tag_locations,
                  "note_formula_locations": note_tags,
                  "record_identity": ident(HERE / "source-identity-and-history.json")}))
