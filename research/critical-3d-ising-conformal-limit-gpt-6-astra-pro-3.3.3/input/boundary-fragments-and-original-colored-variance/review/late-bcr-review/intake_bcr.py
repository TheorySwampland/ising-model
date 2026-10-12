"""Self-authored BCR byte and source-scope intake only; never execute received code."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

BASE = Path(__file__).resolve().parent
WORKSPACE = BASE.parent.parent
AUTHOR = WORKSPACE / "oct11-selected-spin-route/next-native-conditional-source-response"
PREP = BASE.parent / "bcr-review-preparation"
FIELDS = ("bytes", "LF", "CR", "final_LF", "sha256", "git_blob")


def ident(path):
    data = Path(path).read_bytes()
    data.decode("utf-8")
    return {"bytes": len(data), "LF": data.count(b"\n"), "CR": data.count(b"\r"),
            "final_LF": data.endswith(b"\n"), "sha256": hashlib.sha256(data).hexdigest(),
            "git_blob": hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()}


def load(path):
    return json.loads(Path(path).read_text())


def compare(path, expected):
    actual = ident(path)
    mismatch = {k: {"expected": expected[k], "actual": actual[k]}
                for k in FIELDS if k in expected and expected[k] != actual[k]}
    assert not mismatch, (str(path), mismatch)
    return actual


def write_new(name, value):
    with (BASE / name).open("x", encoding="utf-8", newline="\n") as out:
        out.write(json.dumps(value, ensure_ascii=False, indent=2) + "\n")


assert not (BASE / "review-freeze.json").exists()
assert ident(PREP / "freeze.json")["sha256"] == "2890c2aa1300ee430d8b08c34fd4e6b8f379a435a2ad27a7556ad90914f1bb0b"
assert ident(AUTHOR / "bcr-freeze.json")["sha256"] == "c28cac06c457b13d7eb4cc006bd7e2f0765fc19eba6594b0f96cf4f689b5378e"
assert ident(AUTHOR / "boundary-cluster-pairs-in-the-actual-root-response.md")["sha256"] == "42c6d681118c58d3c05f00e599a67ad1712bacf8a884dd39c6c7088249b3401a"
frozen = load(AUTHOR / "bcr-freeze.json")
assert len(frozen["bound_objects"]) == 46
bound_checks = []
for row in frozen["bound_objects"]:
    path = AUTHOR / row["path"]
    actual = compare(path, row)
    bound_checks.append({"original_path": str(path), "identity": actual, "differences": 0})
expected = {str(AUTHOR / row["path"]) for row in frozen["bound_objects"]} | {str(AUTHOR / "bcr-freeze.json")}
actual_files = {str(path) for path in AUTHOR.rglob("*") if path.is_file()}
assert actual_files == expected

retained = BASE / "received-bcr"
retained.mkdir(exist_ok=True)
top_copies = []
for path in sorted(AUTHOR.iterdir()):
    if path.is_file():
        if not (retained / path.name).exists():
            with (retained / path.name).open("xb") as out:
                out.write(path.read_bytes())
        assert (retained / path.name).read_bytes() == path.read_bytes()
        top_copies.append({"original_path": str(path), "retained_copy": str((retained / path.name).relative_to(BASE)),
                           "identity": ident(path), "differences": 0})
assert len(top_copies) == 10

coverage = load(PREP / "source-reading-coverage.json")
known = {}
for collection in ("prior_same_person_source_reuse", "new_complete_mathematical_sources", "new_complete_role_request_readback_sources"):
    for row in coverage[collection]:
        known[row["identity"]["sha256"]] = {"collection": collection, "record_name": row.get("id", row["path"]),
                                             "path": row["path"], "identity": row["identity"]}
ranges = {"cfk-main.md": [[167, 293], [294, 330]],
          "rpf-main.md": [[171, 248], [274, 294]],
          "mpc-main.md": [[237, 360]], "ppd-main.md": [[72, 177]],
          "gm-main.md": [[39, 107]], "fnc-main.md": [[85, 168]]}
new_acceptance = {"ppd-author-acceptance.md", "fcc-author-acceptance.md"}
new_acceptance_freeze = {"ppd-acceptance-freeze.json", "fcc-acceptance-freeze.json"}
manifest = load(AUTHOR / "source-manifest.json")
assert len(manifest["records"]) == 37
source_records = []
for row in manifest["records"]:
    path = AUTHOR / row["copied_path"]
    actual = compare(path, row["identity"])
    compare(row["original_readonly_path"], row["identity"])
    assert path.read_bytes() == Path(row["original_readonly_path"]).read_bytes()
    name = path.name
    is_math = name.endswith(("-main.md", "-review.md"))
    prior = known.get(actual["sha256"])
    if is_math:
        assert prior is not None, name
    if name in new_acceptance:
        scope = "Current complete author acceptance body read; no vote inherited and no backdating."
        current = [[1, actual["LF"]]]
    elif name in new_acceptance_freeze:
        scope = "Current complete acceptance-freeze text and both rows read; old deeper acceptance execution not rerun."
        current = [[1, actual["LF"]]]
    elif prior is not None:
        scope = "Exact personally complete preparation source reused; current selected body ranges separately listed."
        current = ranges.get(name, [])
    else:
        assert name in {"rpf-freeze.json", "rpf-source-manifest.json", "fnc-freeze.json", "fnc-source-manifest.json"}, name
        scope = "Exact earlier personally structurally read source metadata reused; no new whole raw-JSON display."
        current = []
    source_records.append({"candidate_source_path": str(path), "copied_path": row["copied_path"],
        "original_readonly_path": row["original_readonly_path"], "identity": actual,
        "inherited_fixed_source_locators": row["inherited_fixed_source_locators"],
        "mathematical_body": is_math, "same_person_preparation_evidence": prior,
        "current_actual_complete_or_selected_ranges": current, "scope": scope,
        "source_copy_differences": 0, "new_independent_source_vote": False,
        "other_agents_reading_inherited": False})
assert sum(row["mathematical_body"] for row in source_records) == 22
assert sum(row["identity"]["LF"] for row in source_records if row["mathematical_body"]) == 5500
assert sum(hi-lo+1 for name, rr in ranges.items() for lo,hi in rr) == 646

old = load(AUTHOR / "old-object-integrity.json")
old_checks = []
for item in old["checks"]:
    old_path = Path(item["freeze_path"])
    compare(old_path, item["freeze_identity"])
    old_frozen = load(old_path)
    rows = old_frozen[item["schema"]]
    assert len(rows) == len(item["records"]) == item["bound_count"]
    old_by_path = {}
    for row in rows:
        path = Path(row.get("path", row.get("local_path")))
        if not path.is_absolute():
            path = old_path.parent / path
        old_by_path[str(path)] = row.get("identity", row)
    for row in item["records"]:
        assert set(row) == {"path", "actual", "mismatches"}
        assert set(row["actual"]) == set(FIELDS)
        assert row["mismatches"] == {}
        expected_identity = old_by_path[row["path"]]
        assert all(row["actual"][key] == expected_identity[key] for key in FIELDS if key in expected_identity)
    old_checks.append({"freeze_path": str(old_path), "freeze_identity": item["freeze_identity"],
        "author_bound_rows_structurally_compared_to_original_manifest": len(rows),
        "all_nested_fields_and_mismatch_states_checked": True, "differences": 0,
        "old_bound_body_hashes_reexecuted": False,
        "scope": "Six freeze identities and all162 author-record rows structurally compared; not a new execution of162 old bound bodies."})
assert sum(row["author_bound_rows_structurally_compared_to_original_manifest"] for row in old_checks) == 162

record = {"kind": "BCR-v1 independent reviewer exact intake and actual source reading",
    "reviewer": "/root/main_frontier_audit", "recorded_utc": datetime.now(timezone.utc).isoformat(),
    "candidate_main_identity": ident(AUTHOR / "boundary-cluster-pairs-in-the-actual-root-response.md"),
    "candidate_freeze_identity": ident(AUTHOR / "bcr-freeze.json"),
    "candidate_complete_actual_read_ranges": [[1,125],[126,250],[251,365]],
    "candidate_roles_request_execution_author_readback_full_LF": [59,25,15,11],
    "candidate_helper_complete_text_read_LF": 288,
    "candidate_helper_executed_or_imported": False,
    "candidate_all_bound_checked": bound_checks, "candidate_bound_count": 46,
    "candidate_fileset_including_freeze_count": 47, "candidate_fileset_differences": 0,
    "retained_top_copies": top_copies, "retained_top_copy_count": 10,
    "sources": source_records, "source_count": 37,
    "same_person_prior_complete_math_body_count": 22, "same_person_prior_complete_math_body_LF": 5500,
    "current_targeted_old_math_reread_LF": 646,
    "current_acceptance_body_LF": 24, "current_acceptance_freeze_LF": 66,
    "source_manifest_all37_records_and_all_headers_read": True,
    "candidate_freeze_all46_records_and_all_headers_read": True,
    "old_integrity_all_headers_and6_record_headers_read": True,
    "old_integrity_162_nested_rows_raw_redisplayed": False,
    "old_integrity_nested_fields_structurally_compared_to_original_freezes": old_checks,
    "preparation_freeze_identity": ident(PREP / "freeze.json"),
    "preparation_bound89_reexecuted_this_intake": False,
    "original_source_stage_roles_retained": True,
    "FNC_independent_review_formally_received_at_initial_BCR_intake": False,
    "root_generic_same_color_pair_bound_already_in_BCR14_not_new_root_proof": True,
    "reviewer_no_candidate_authorship_or_proof_repair": True,
    "current_source_navigation_display_clipping": 1,
    "navigation_clipping_scope": "Overbroad rg search of CFK/RPF old-source long lines returned truncated output; no full reading credited from that search. Required CFK167-330 and RPF171-248/274-294 subsequently displayed completely.",
    "candidate_mathematical_body_clipping": 0,
    "shell_or_metadata_nonzero_exits": 1,
    "metadata_failure_and_recovery": "failure-and-recovery.json; initial KeyError for an optional prior-role id field; no candidate or source modification.",
    "new_GET": 0, "remote_writes": 0, "received_helpers_executed_or_imported": 0,
    "mathematical_programs": 0, "forbidden_new_boundary_mass_candidate_opened": False,
    "differences": 0, "BCR_review_verdict_at_intake": None, "original_problem": "OPEN"}
write_new("candidate-intake-and-source-identity.json", record)
print(json.dumps({"recorded_utc":record["recorded_utc"], "BCR_bound":46, "BCR_files":47,
    "source_copies":37, "retained_top_copies":10, "old_freeze_identities":6,
    "old_author_metadata_rows_structurally_compared":162,
    "prior_complete_math_bodies":22, "prior_complete_math_LF":5500,
    "current_targeted_math_LF":646, "differences":0,
    "intake_identity":ident(BASE / "candidate-intake-and-source-identity.json")},ensure_ascii=False))
