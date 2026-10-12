"""Self-written LQP text/JSON/byte metadata only; no mathematical computation.

Each write mode refuses an existing output. Verify mode is read-only.
Do not execute any received helper as part of this program.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import re
import sys

HERE = Path(__file__).resolve().parent
MAIN = HERE / "original-lq-selection-and-whole-pool-prediction.md"
PREFREEZE = HERE / "prefreeze-inventory.json"
FREEZE = HERE / "candidate-freeze.json"
READBACK = HERE / "author-readback.md"
LOCATOR_SHA = "424566e0031c20a44bf71d9b09a29f43c1b016af6fe667a1c4346ff48cd095c0"

def identity(path):
    p = Path(path)
    b = p.read_bytes()
    b.decode("utf-8")
    return {
        "path": str(p),
        "bytes": len(b),
        "LF": b.count(b"\n"),
        "CR": b.count(b"\r"),
        "final_LF": b.endswith(b"\n"),
        "sha256": hashlib.sha256(b).hexdigest(),
        "git_blob": hashlib.sha1(b"blob " + str(len(b)).encode() + b"\0" + b).hexdigest(),
    }

def equal(actual, expected):
    return all(actual[k] == expected[k] for k in
               ("path", "bytes", "LF", "CR", "sha256", "git_blob"))

def canonical_digest(obj):
    return hashlib.sha256(json.dumps(
        obj, sort_keys=True, ensure_ascii=False, separators=(",", ":")
    ).encode()).hexdigest()

def at_pointer(obj, path):
    for token in path.strip("/").split("/"):
        obj = obj[int(token)] if isinstance(obj, list) else obj[token]
    return obj

def dump_new(path, obj):
    with path.open("x", encoding="utf-8") as f:
        f.write(json.dumps(obj, ensure_ascii=False, indent=2) + "\n")

def external_checks():
    locator_path = HERE / "old-source-locators.json"
    assert identity(locator_path)["sha256"] == LOCATOR_SHA
    locator = json.loads(locator_path.read_text())
    scope = json.loads((HERE / "source-scope.json").read_text())
    assert len(locator["objects"]) == len(scope["source_records"]) == 19
    old_scope = json.loads(Path(locator["anchors"][0]["path"]).read_text())
    old_freeze = json.loads(Path(locator["anchors"][1]["path"]).read_text())
    members = {x["path"]: x for x in old_freeze["bound_files"]}
    external = []
    relations = []
    for entry, record in zip(locator["objects"], scope["source_records"]):
        assert entry["label"] == record["label"]
        actual = identity(entry["identity"]["path"])
        prior = at_pointer(old_scope, entry["anchor_pointer"])
        assert equal(actual, entry["identity"])
        assert equal(actual, record["identity"])
        assert equal(actual, prior["identity"])
        assert equal(actual, members[actual["path"]])
        assert record["personal_anchor_record_sha256"] == canonical_digest(prior)
        assert record["prior_record_projection_without_identity"] == {
            k: v for k, v in prior.items() if k != "identity"
        }
        external.append(dict(actual, location="external", role="direct old source"))
        relations.append({
            "label": entry["label"],
            "actual_locator_scope_and_member_equal": True,
            "prior_reading_projection_equal": True,
        })
    for i, expected in enumerate(locator["anchors"]):
        actual = identity(expected["path"])
        assert equal(actual, expected)
        assert equal(actual, scope["old_source_anchors"][i])
        external.append(dict(actual, location="external", role="old personal reading anchor"))
    for record in scope["old_provenance_records"]:
        actual = identity(record["identity"]["path"])
        assert equal(actual, record["identity"])
        assert equal(actual, members[actual["path"]])
        external.append(dict(actual, location="external", role="old formation and execution provenance"))
    assert len(external) == len({x["path"] for x in external}) == 24
    return external, relations

def resident_identities(exclude):
    return [
        dict(identity(p), location="resident")
        for p in sorted(HERE.rglob("*"))
        if p.is_file() and p.name not in exclude
    ]

def document_inventory():
    main = identity(MAIN)
    tags = re.findall(r"\\tag\{(LQP[0-9]+)\}", MAIN.read_text())
    assert tags == ["LQP" + str(n) for n in range(1, 35)]
    request = HERE / "complete-independent-review-request.md"
    request_groups = re.findall(r"^([0-9]+)\. \*\*", request.read_text(), re.M)
    assert request_groups == [str(n) for n in range(1, 11)]
    return main, tags, identity(request), request_groups

def verify_freeze():
    body = json.loads(FREEZE.read_text())
    for expected in body["bound_files"]:
        assert equal(identity(expected["path"]), expected)
    expected_set = {
        x["path"] for x in body["bound_files"] if x["location"] == "resident"
    } | {str(FREEZE)}
    actual_set = {str(p) for p in HERE.rglob("*") if p.is_file()}
    assert actual_set == expected_set
    assert identity(HERE / "old-source-locators.json")["sha256"] == LOCATOR_SHA
    return body

mode = sys.argv[1] if len(sys.argv) == 2 else ""
if mode == "--prefreeze":
    assert not FREEZE.exists() and not PREFREEZE.exists()
    external, relations = external_checks()
    main, tags, request, groups = document_inventory()
    residents = resident_identities({PREFREEZE.name, FREEZE.name, READBACK.name})
    body = {
        "kind": "Actual prefreeze identity inventory; author self-check only",
        "checked_utc": datetime.now(timezone.utc).isoformat(),
        "actor": "/root/source_response_route",
        "main": main,
        "formula_tags_in_text_order": tags,
        "complete_request": request,
        "request_group_labels": groups,
        "current_resident_files_before_inventory_and_author_readback": residents,
        "resident_count_before_inventory_and_author_readback": len(residents),
        "external_bound_paths": [x["path"] for x in external],
        "direct_old_source_relations": relations,
        "direct_old_sources": 19,
        "old_anchors": 2,
        "old_provenance_members": 3,
        "external_count": len(external),
        "identity_or_projection_differences": 0,
        "immutable_locator_unchanged": True,
        "current_successful_self_written_UV_metadata_run": 3,
        "independent_review_votes": 0,
        "mathematical_programs": 0,
        "received_helper_execution_import_source": 0,
        "old_or_peer_writes": 0,
        "remote_writes": 0,
        "scope": "Text tags are counted as document metadata; no mathematical statement is evaluated. Author-readback and the actual final freeze follow separately.",
    }
    dump_new(PREFREEZE, body)
    print(json.dumps({"prefreeze": identity(PREFREEZE), "main": main,
                      "resident_before_inventory": len(residents),
                      "external": len(external), "differences": 0}, ensure_ascii=False))
elif mode == "--freeze":
    assert PREFREEZE.exists() and READBACK.exists() and not FREEZE.exists()
    old_pre = json.loads(PREFREEZE.read_text())
    for expected in old_pre["current_resident_files_before_inventory_and_author_readback"]:
        assert equal(identity(expected["path"]), expected)
    external, relations = external_checks()
    main, tags, request, groups = document_inventory()
    residents = resident_identities({FREEZE.name})
    bound = residents + external
    assert len(bound) == len({x["path"] for x in bound})
    body = {
        "kind": "LQP-v1 complete author candidate freeze; independent review pending",
        "actor_and_sole_new_proof_author": "/root/source_response_route",
        "frozen_utc": datetime.now(timezone.utc).isoformat(),
        "parent_root_role": "Question, bounded source/de-duplication coordination, full handoff and publication; no new LQP proof or repair.",
        "main": main,
        "formula_tags_in_text_order": tags,
        "complete_request": request,
        "complete_request_group_count": len(groups),
        "source_ledger": identity(HERE / "source-reading-and-contributions.md"),
        "execution": identity(HERE / "execution-and-contact.md"),
        "author_readback": identity(READBACK),
        "source_scope": identity(HERE / "source-scope.json"),
        "immutable_pure_old_locator": identity(HERE / "old-source-locators.json"),
        "prior_source_checkpoint_SHA256": "a6cc9021f82e6ea86336ab5d7c1507faf9925f3ad49e5ea81fd6db2948ff99b4",
        "source_direct_relations_checked": relations,
        "old_direct_source_count": 19,
        "old_anchor_count": 2,
        "old_provenance_direct_members": 3,
        "prefreeze_resident_identities_rechecked": len(old_pre["current_resident_files_before_inventory_and_author_readback"]),
        "prefreeze_identity_or_projection_differences": 0,
        "resident_bound_count": len(residents),
        "external_bound_count": len(external),
        "bound_count": len(bound),
        "resident_files_including_manifest": len(residents) + 1,
        "current_successful_self_written_UV_metadata_runs_through_freeze": 4,
        "execution_counts": {
            "new_GETs_or_primary_opens": 0,
            "failed_UV_runs": 0,
            "current_metadata_display_clips": 0,
            "mathematical_programs": 0,
            "received_helper_execution_import_source": 0,
            "old_or_peer_writes": 0,
            "remote_writes": 0,
        },
        "independent_review_votes": 0,
        "independent_verdict": None,
        "original_problem": "OPEN",
        "source_scope_rule": "Exact prior personal complete reading and current additions only; no inherited deep ancestor execution or new vote. The timestamped inventory plus later contribution-ledger reads form the actual scope.",
        "immutability_rule": "Old freezes and the separately delivered pure locator are unchanged. Any later mandatory repair uses a separate version.",
        "bound_files": bound,
    }
    dump_new(FREEZE, body)
    verified = verify_freeze()
    print(json.dumps({"freeze": identity(FREEZE), "main": main,
                      "bound_count": verified["bound_count"],
                      "resident_files": verified["resident_files_including_manifest"],
                      "postwrite_rehash_differences": 0}, ensure_ascii=False))
elif mode == "--verify":
    verified = verify_freeze()
    external, relations = external_checks()
    document_inventory()
    print(json.dumps({"freeze": identity(FREEZE),
                      "bound_count": verified["bound_count"],
                      "resident_files": verified["resident_files_including_manifest"],
                      "external": len(external),
                      "old_source_relations": len(relations),
                      "differences": 0, "read_only": True,
                      "current_successful_self_written_UV_metadata_run": 5},
                     ensure_ascii=False))
else:
    raise SystemExit("Use --prefreeze, --freeze, or --verify.")
