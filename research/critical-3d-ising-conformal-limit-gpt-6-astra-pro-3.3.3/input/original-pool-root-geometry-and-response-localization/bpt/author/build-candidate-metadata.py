"""Author-written byte/JSON administration only. No mathematical computation."""
from pathlib import Path
from datetime import datetime, timezone
import argparse
import hashlib
import json
import re

BASE = Path("/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/post-rce-parity-connectivity-response-route")
MAIN = BASE / "bridge-conditioning-and-exponential-tails-of-original-path-roots.md"
LOCATOR_SHA = "774bbee19110681821e5ba2e0a7b7e117bc0a6f0dc7ceb64883d717cfe013a95"
FIELDS = ("bytes", "LF", "CR", "final_LF", "sha256", "git_blob")


def identity(path):
    data = Path(path).read_bytes()
    data.decode("utf-8")
    return {
        "bytes": len(data),
        "LF": data.count(b"\n"),
        "CR": data.count(b"\r"),
        "final_LF": data.endswith(b"\n"),
        "sha256": hashlib.sha256(data).hexdigest(),
        "git_blob": hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest(),
    }


def load(path):
    return json.loads(Path(path).read_text())


def difference(expected, actual, fields=FIELDS):
    return {key: {"expected": expected.get(key), "actual": actual.get(key)}
            for key in fields if expected.get(key) != actual.get(key)}


def resolve_member(authority, row):
    path = Path(row["path"])
    return path if path.is_absolute() else Path(authority).parent / path


def verify_inputs():
    locator_path = BASE / "old-source-locators.json"
    locator = load(locator_path)
    source_rows = locator["source_objects"]
    anchor_rows = locator["old_identity_anchors"]
    direct = []
    errors = []
    for row in source_rows + anchor_rows:
        actual = identity(row["absolute_path"])
        delta = difference(row, actual)
        direct.append({"id": row["id"], "path": row["absolute_path"],
                       "actual_identity": actual, "differences": delta})
        if delta:
            errors.append({"direct": row["id"], "differences": delta})
    if identity(locator_path)["sha256"] != LOCATOR_SHA:
        errors.append({"pure_locator": "Changed after formal handoff"})
    member_joins = []
    for row in source_rows:
        authority = row.get("old_identity_authority")
        if not authority:
            continue
        old = load(authority)
        members = old.get("bound_objects", old.get("bound_files", []))
        matches = [member for member in members
                   if resolve_member(authority, member) == Path(row["absolute_path"])]
        delta = {}
        if len(matches) != 1:
            delta = {"matching_members": len(matches)}
        else:
            member = matches[0]
            fields = tuple(key for key in FIELDS if key in member)
            delta = difference(member, identity(row["absolute_path"]), fields)
        member_joins.append({"source_id": row["id"], "authority": authority,
                             "matching_members": len(matches), "differences": delta})
        if delta:
            errors.append({"old_member": row["id"], "differences": delta})
    ledger = load(BASE / "peer334-intake/peer334-ledger.json")
    mappings = {row["path"]: row for row in ledger["new_frozen_publication_mappings"]}
    peer_joins = []
    for row in source_rows:
        path = row["locator"].get("repository_path")
        if path not in mappings:
            continue
        expected = mappings[path]["expected"]
        actual = identity(row["absolute_path"])
        delta = difference(expected, actual, tuple(expected))
        peer_joins.append({"source_id": row["id"], "repository_path": path,
                           "expected": expected, "actual_identity": actual,
                           "differences": delta})
        if delta:
            errors.append({"peer_mapping": row["id"], "differences": delta})
    register = load(BASE / "source-reading-register.json")
    registered = {row["id"]: row for row in register["source_objects"]}
    register_joins = []
    for row in source_rows:
        present = registered.get(row["id"], {})
        delta = {key: {"expected": value, "actual": present.get(key)}
                 for key, value in row.items() if present.get(key) != value}
        required = ("current_actual_reading", "adopted_contract",
                    "not_adopted_or_inherited", "current_GET", "current_role")
        missing = [key for key in required if not present.get(key)]
        register_joins.append({"source_id": row["id"],
                               "locator_field_differences": delta,
                               "missing_current_scope_fields": missing})
        if delta or missing:
            errors.append({"scope_join": row["id"], "differences": delta, "missing": missing})
    if set(registered) != {row["id"] for row in source_rows}:
        errors.append({"source_register": "Source-ID set mismatch"})
    tags = [int(value) for value in re.findall(r"\\tag\{BPT(\d+)", MAIN.read_text())]
    requests = re.findall(r"^## (\d+)\.", (BASE / "complete-independent-review-request.md").read_text(), re.M)
    if tags != list(range(1, 30)):
        errors.append({"text_display_inventory": tags})
    if requests != [str(value) for value in range(1, 11)]:
        errors.append({"request_heading_inventory": requests})
    return {
        "kind": "Author direct metadata verification; not a mathematical checker",
        "actor": "/root/main_frontier_audit",
        "checked_utc": datetime.now(timezone.utc).isoformat(),
        "direct_identities": direct,
        "old_selected_member_joins": member_joins,
        "peer_selected_published_mapping_joins": peer_joins,
        "source_register_joins": register_joins,
        "main_identity": identity(MAIN),
        "display_tag_inventory_only": tags,
        "request_heading_inventory_only": requests,
        "summary": {
            "direct_sources": len(source_rows), "direct_anchors": len(anchor_rows),
            "old_selected_members": len(member_joins), "peer_selected_mappings": len(peer_joins),
            "source_scope_joins": len(register_joins), "differences": len(errors),
        },
        "errors": errors,
        "not_inherited": ["Any old complete descendant verification",
                          "Another actor semantic reading", "Any independent review vote"],
        "program_scope": "Files, UTF-8, hashes, JSON relations and document label inventory only.",
    }


def resident_files():
    return sorted(path for path in BASE.rglob("*") if path.is_file())


def write_new(path, value):
    with Path(path).open("x") as handle:
        json.dump(value, handle, ensure_ascii=False, indent=2)
        handle.write("\n")


def preflight():
    report = verify_inputs()
    write_new(BASE / "preflight-verification.json", report)
    print(json.dumps(report["summary"], ensure_ascii=False))
    if report["errors"]:
        raise SystemExit("Input differences recorded; freezing is not permitted.")


def freeze():
    if (BASE / "candidate-freeze.json").exists():
        raise SystemExit("Freeze already exists; refuse to overwrite.")
    if not (BASE / "final-readback.md").is_file():
        raise SystemExit("Actual final-readback record is absent.")
    report = verify_inputs()
    if report["errors"]:
        raise SystemExit(json.dumps(report["errors"], ensure_ascii=False))
    resident = resident_files()
    paths = {str(path): "resident author/source-intake object" for path in resident}
    locator = load(BASE / "old-source-locators.json")
    for row in locator["source_objects"] + locator["old_identity_anchors"]:
        paths.setdefault(row["absolute_path"], "explicit old external source or identity anchor")
    bound = [{"path": path, **identity(path), "category": category}
             for path, category in sorted(paths.items())]
    result = {
        "kind": "BPT-v1 immutable complete author candidate",
        "author": "/root/main_frontier_audit",
        "frozen_utc": datetime.now(timezone.utc).isoformat(),
        "original_problem": "OPEN",
        "independent_review_votes": 0,
        "root_new_proof_or_repair_contribution": 0,
        "mathematical_programs": 0,
        "received_helper_execution_import_source": 0,
        "fresh_fixed_URL_GETs": 12, "failed_GETs": 0, "GET_retries": 0,
        "own_failed_execution_attempts": 2,
        "initial_draft_format_incident": 1,
        "unresolved_main_display_gaps": 0,
        "late_CMU_handoff": "Metadata received; review-body opening deferred until BPT freeze and delivery.",
        "direct_input_verification_at_freeze": report["summary"],
        "all_paths_absolute": True,
        "freeze_excludes_itself": True,
        "bound_count": len(bound),
        "resident_bound": len(resident),
        "external_bound": len(bound) - len(resident),
        "resident_files_including_freeze": len(resident) + 1,
        "bound_objects": bound,
    }
    path = BASE / "candidate-freeze.json"
    write_new(path, result)
    print(json.dumps({"freeze": {"path": str(path), **identity(path)},
                      "summary": {key: value for key, value in result.items() if key != "bound_objects"}},
                     ensure_ascii=False, indent=2))


def readback():
    path = BASE / "candidate-freeze.json"
    frozen = load(path)
    errors = []
    for row in frozen["bound_objects"]:
        delta = difference(row, identity(row["path"]))
        if delta:
            errors.append({"path": row["path"], "differences": delta})
    expected_resident = {row["path"] for row in frozen["bound_objects"]
                         if Path(row["path"]).is_relative_to(BASE)}
    expected_resident.add(str(path))
    actual_resident = {str(item) for item in resident_files()}
    if expected_resident != actual_resident:
        errors.append({"resident_fileset_missing": sorted(expected_resident - actual_resident),
                       "resident_fileset_extra": sorted(actual_resident - expected_resident)})
    print(json.dumps({"readonly_checked_utc": datetime.now(timezone.utc).isoformat(),
                      "freeze_identity": identity(path), "bound_checked": len(frozen["bound_objects"]),
                      "resident_files": len(actual_resident), "differences": errors,
                      "writes": 0, "mathematical_programs": 0}, ensure_ascii=False, indent=2))
    if errors:
        raise SystemExit("Frozen-byte discrepancy")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("preflight", "freeze", "readback"))
    argument = parser.parse_args()
    {"preflight": preflight, "freeze": freeze, "readback": readback}[argument.mode]()
