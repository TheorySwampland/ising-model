"""CMU self-authored identity, reading-context and freeze administration only."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import re
import sys

base = Path("/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit")
root = base / "post-qsr-original-pool-response-route"
main = root / "fixed-corridor-moments-and-uncapped-whole-pool-coefficient.md"
mode = sys.argv[1]

def get(p):
    return json.loads(Path(p).read_text())

def ident(p):
    raw = Path(p).read_bytes()
    raw.decode("utf-8")
    return {"bytes": len(raw), "LF": raw.count(b"\n"), "CR": raw.count(b"\r"),
            "final_LF": raw.endswith(b"\n"), "sha256": hashlib.sha256(raw).hexdigest(),
            "git_blob": hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()}

def members(freeze):
    data = get(freeze)
    rows = data.get("bound_objects", data.get("bound_files"))
    assert isinstance(rows, list), str(freeze)
    result = {}
    for row in rows:
        p = Path(row["path"])
        if not p.is_absolute():
            p = Path(freeze).parent / p
        result[str(p)] = row
    return result

def equal(p, expected):
    actual = ident(p)
    for field in ["bytes", "LF", "CR", "final_LF", "sha256", "git_blob"]:
        if field in expected:
            assert actual[field] == expected[field], (str(p), field)
    return actual

assert ident(root / "old-source-locators.json")["sha256"] == "23f6eb123634ed8f8f61afdf892513e1a7a058cf36b857697cb39b6903648996"
register = get(root / "source-register.json")
if mode == "context":
    assert not (root / "additional-reading-context.json").exists()
    records = []
    peer_coverage = get(base / "post-lts-peer-response-intake/source-reading-coverage.json")
    peer_freeze = base / "post-lts-peer-response-intake/intake-freeze.json"
    peer_members = members(peer_freeze)
    scopes = {
        "rpc-main": "Full 1–298 LF current reread; old parity/root conditioning considered in withdrawn geometry route.",
        "bcr-main": "Current 90–280 LF plus selected searches; own prior full 365 LF reused.",
        "afn-main": "Current 20–90 LF; own prior full 236 LF reused.",
        "radm-main": "Current 156–212 LF; own prior full 308 LF reused.",
        "ifm-main": "Current targeted rg previews only; own preceding intake full 267 LF reused. No new inverse-fee theorem claimed.",
    }
    for row in peer_coverage["current_remote_source_records"]:
        if row["label"] in scopes:
            p = Path(row["local_path"])
            actual = equal(p, row["identity"])
            equal(p, peer_members[str(p)])
            records.append({"id": row["label"], "absolute_path": str(p), "identity": actual,
                            "authority": str(peer_freeze), "fixed_ref": row["fixed_ref"],
                            "repository_path": row["repository_path"], "actual_scope": scopes[row["label"]],
                            "new_premise_or_proof": False, "same_actor_prior_complete": True})
    extra_authorities = []
    for label, freeze_rel, main_rel, scope in [
        ("PGR", "pgr-review/review-freeze.json",
         "pgr-review/received-candidate/completed-path-growth-and-native-gaussian-response.md",
         "Full 1–316 LF current reread; actual clipped ranges completely recovered. Old path mechanism not claimed new."),
        ("PCR", "pcr-review/review-freeze.json",
         "pcr-review/received-candidate/original-unit-pool-collisions-and-two-surviving-responses.md",
         "Full 1–310 LF current reread; actual clipped ranges completely recovered. Exploration context only."),
        ("ACW", "next-original-p-response-frontier/acw-freeze.json",
         "next-original-p-response-frontier/actual-attachment-cost-and-whole-pool-variance.md",
         "Current rg-selected passages only; my own prior full sole-author manuscript, used for explicit old-tail attribution.")
    ]:
        freeze = base / freeze_rel
        p = base / main_rel
        actual = equal(p, members(freeze)[str(p)])
        extra_authorities.append({"absolute_path": str(freeze), "identity": ident(freeze)})
        records.append({"id": label, "absolute_path": str(p), "identity": actual,
                        "authority": str(freeze), "actual_scope": scope,
                        "same_actor_prior_complete": True, "new_premise_or_proof": False})
    lh = next(r for r in register["source_records"] if r["id"] == "LH-main")
    alias = base / "rpf-review/received-rpf/sources/lh-main.md"
    actual = equal(alias, lh["identity"])
    equal(alias, members(base / "rpf-review/review-freeze.json")[str(alias)])
    records.append({"id": "LH-actual-display-alias", "absolute_path": str(alias), "identity": actual,
                    "authority": str(base / "rpf-review/review-freeze.json"),
                    "same_bytes_as_registered_path": lh["absolute_path"],
                    "actual_scope": "Actual current 70–145 LF display was from this exact same-byte old copy.",
                    "same_actor_prior_complete": True, "new_premise_or_proof": False})
    result = {"kind": "Additional actual old-source exploration contact and same-byte reading alias",
              "utc": datetime.now(timezone.utc).isoformat(), "records": records,
              "extra_authorities": extra_authorities, "new_review_votes": 0,
              "unhanded_new_candidate_contact": False, "remote_GET": 0,
              "deep_old_binding_sets_rechecked": False}
    (root / "additional-reading-context.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"records": len(records), "differences": 0}))
elif mode == "inspect":
    print(json.dumps({k: v for k, v in register.items() if k not in ["source_records", "direct_old_authorities"]}, ensure_ascii=False))
    for r in register["source_records"]:
        print(json.dumps({k: v for k, v in r.items() if k not in ["absolute_path", "identity", "old_identity_authority", "locator", "old_contract_reading_requirement"]}, ensure_ascii=False))
    print((root / "additional-reading-context.json").read_text())
elif mode in ["verify", "freeze", "check"]:
    context = get(root / "additional-reading-context.json")
    expected = {}
    for r in register["source_records"]:
        expected[r["absolute_path"]] = r["identity"]
        equal(r["absolute_path"], members(Path(r["old_identity_authority"]))[r["absolute_path"]])
    for r in register["direct_old_authorities"]:
        expected[r["absolute_path"]] = r["identity"]
    for r in context["records"]:
        expected[r["absolute_path"]] = r["identity"]
        equal(r["absolute_path"], members(Path(r["authority"]))[r["absolute_path"]])
    for r in context["extra_authorities"]:
        expected[r["absolute_path"]] = r["identity"]
    for rel, authority in [
        ("next-original-p-response-frontier/source-reading-and-contributions.md",
         "next-original-p-response-frontier/acw-freeze.json"),
        ("next-original-p-response-frontier/old-source-preparation-locators.json",
         "next-original-p-response-frontier/acw-freeze.json"),
        ("rpf-review-preparation/source-reading-coverage.json", "rpf-review-preparation/freeze.json"),
        ("post-lts-peer-response-intake/source-reading-coverage.json", "post-lts-peer-response-intake/intake-freeze.json"),
    ]:
        p = base / rel
        row = members(base / authority)[str(p)]
        expected[str(p)] = equal(p, row)
    for p, row in expected.items():
        equal(p, row)
    text = main.read_text()
    tags = re.findall(r"\\tag\{(CMU\d+)\}", text)
    assert tags == ["CMU" + str(i) for i in [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27]]
    assert "{," not in text
    if mode == "verify":
        assert not (root / "candidate-freeze.json").exists()
        result = {"verified_utc": datetime.now(timezone.utc).isoformat(),
                  "kind": "Actual direct metadata checks; no mathematical checker",
                  "external_objects": [{"path": p, "sha256": row["sha256"]} for p, row in sorted(expected.items())],
                  "external_count": len(expected), "source_objects": 30,
                  "additional_context_or_alias_objects": len(context["records"]),
                  "main_identity": ident(main), "formula_tags": tags,
                  "locator_identity": ident(root / "old-source-locators.json"),
                  "differences": 0, "old_whole_transitive_sets_checked": False}
        (root / "prefreeze-verification.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
        print(json.dumps({"external_count": len(expected), "differences": 0, "main": ident(main)}))
    elif mode == "freeze":
        assert not (root / "candidate-freeze.json").exists()
        assert (root / "author-final-readback.md").is_file()
        equal(main, get(root / "prefreeze-verification.json")["main_identity"])
        residents = sorted(p for p in root.iterdir() if p.is_file())
        assert all(not p.is_symlink() for p in root.iterdir())
        objects = [{"kind": "resident", "path": str(p), **ident(p)} for p in residents]
        objects += [{"kind": "external old source or identity evidence", "path": p, **ident(p)}
                    for p in sorted(expected)]
        result = {"kind": "CMU-v1 complete author candidate freeze",
                  "author": "/root/main_frontier_audit",
                  "frozen_utc": datetime.now(timezone.utc).isoformat(),
                  "status": "Author complete; independent complete review pending",
                  "independent_review_votes": 0, "original_problem": "OPEN",
                  "root_new_proof_or_repair": False,
                  "main_path": str(main), "main_identity": ident(main),
                  "formula_tags": tags, "complete_review_request_groups": 10,
                  "source_objects": 30, "additional_reading_context_objects": len(context["records"]),
                  "resident_bound": len(residents), "resident_files_including_freeze": len(residents) + 1,
                  "external_bound": len(expected), "bound_count": len(objects),
                  "bound_objects": objects, "paths_are_absolute": True, "freeze_excludes_itself": True,
                  "mathematical_programs": 0, "received_helper_execution_import_source": 0,
                  "remote_GET": 0, "remote_or_peer_or_old_frozen_writes": 0,
                  "binding_checks_do_not_certify_mathematics": True}
        (root / "candidate-freeze.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
        print(json.dumps({"freeze": ident(root / "candidate-freeze.json"),
                          "main": ident(main), "resident_bound": len(residents),
                          "external_bound": len(expected), "bound_count": len(objects)}))
    else:
        freeze = get(root / "candidate-freeze.json")
        for row in freeze["bound_objects"]:
            equal(row["path"], row)
        actual_files = {str(p) for p in root.iterdir() if p.is_file()}
        declared_files = {r["path"] for r in freeze["bound_objects"] if r["kind"] == "resident"}
        assert actual_files == declared_files | {str(root / "candidate-freeze.json")}
        print(json.dumps({"checked_utc": datetime.now(timezone.utc).isoformat(),
                          "bound_objects_checked": len(freeze["bound_objects"]),
                          "resident_files_including_freeze": len(actual_files), "differences": 0,
                          "freeze": ident(root / "candidate-freeze.json")}))
else:
    raise ValueError(mode)
