"""Self-written EIV metadata only. No mathematical algorithm or received import."""
from datetime import datetime, timezone
from pathlib import Path
import hashlib
import json
import sys

BASE = Path(__file__).resolve().parent
AUTHOR = BASE.parent
PREPARED = BASE / "final-source-and-context-verification.json"
FREEZE = BASE / "candidate-freeze.json"
MAIN = "even-overlap-variance-and-the-original-four-mark-cost.md"
LOCATOR_HASH = "5e481a288c3ea776453c1cddf4bf7b75f199a65332aec8d45c0cadcca7d202da"
SOURCE_CHECK_HASH = "072a338f09336427bdab5d4b31b58d835bb515927d01745ce91d77b97259f6a0"
REF = "10ca00b79a25321da9d5e850f9a72963e11e7dde"

def identity(data):
    data.decode("utf-8")
    return {
        "bytes": len(data),
        "lf": data.count(b"\n"),
        "cr": data.count(b"\r"),
        "sha256": hashlib.sha256(data).hexdigest(),
        "git_blob": hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest(),
    }

def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))

def write_new_json(path, obj):
    with path.open("x", encoding="utf-8") as handle:
        handle.write(json.dumps(obj, ensure_ascii=False, indent=2) + "\n")

def checks():
    locator_path = BASE / "old-source-locators.json"
    source_path = BASE / "source-identity-verification.json"
    assert identity(locator_path.read_bytes())["sha256"] == LOCATOR_HASH
    assert identity(source_path.read_bytes())["sha256"] == SOURCE_CHECK_HASH
    locators = read_json(locator_path)
    source_record = read_json(source_path)
    assert locators["ref"] == source_record["fixed_ref"] == REF
    assert len(source_record["sources"]) == 18
    source_checks = []
    external = []
    for row in source_record["sources"]:
        path = Path(row["source"])
        assert path.parent == BASE / "sources"
        data = path.read_bytes()
        ident = identity(data)
        assert all(ident[key] == row[key] for key in ident), row["id"]
        if "receipt" in row:
            receipt = read_json(Path(row["receipt"]))
            assert receipt["ref"] == REF
            assert receipt["sha"] == ident["git_blob"]
            assert receipt["content"].encode("utf-8") == data
            mode = "complete fixed-ref GET/body/returned-blob equality"
        else:
            original = Path(row["original"])
            assert original.read_bytes() == data
            external.append({"path": str(original), "role": "exact retained earlier personal source copy", **ident})
            mode = "exact earlier source copy equality"
        source_checks.append({"id": row["id"], "git_blob": ident["git_blob"], "check": mode, "match": True})

    contact_specs = {
        "rh-main": "b1727c462076352366998f8f3faee89e91c62a55",
        "es-main": "ca8a8764cc94f48bd1d0d29e3d53e33605649809",
    }
    contact_checks = []
    for key, expected in contact_specs.items():
        receipt = read_json(BASE / "contact-get" / (key + ".json"))
        obj = receipt["structuredContent"]
        ident = identity(obj["content"].encode("utf-8"))
        assert receipt["ref"] == REF
        assert ident["git_blob"] == obj["sha"] == expected
        contact_checks.append({"id": key, **ident, "reading_scope": receipt["reading_scope"], "match": True})

    old_context = [
        ("next-boundary-pair-mass-budget/boundary-fragments-and-the-original-colored-fk-variance-budget.md", "e394f66cf222b9e40353c3b31c33a00aa93919d8fd3831e4824eec23407e25c6", "BFV frozen contextual author main; not a required EIV lemma"),
        ("next-boundary-pair-mass-budget/bfv-freeze.json", "3eefcfb2f639cd24a95e95e844b513cd96c31a25eca2934c5f9d57a00935bc16", "BFV original freeze identity only; no ancestor verification inherited"),
        ("next-whole-pool-colored-variance/whole-pool-response-and-colored-fk-variance.md", "b7941fb5b97caba1e8db3112dbe66c681061b2596ce5154ea25d48678e5aa001", "WPV frozen contextual coauthor main; not a required EIV lemma"),
        ("next-whole-pool-colored-variance/wpv-freeze.json", "73d71693d0357960fa03fa0b7e22fd2bf360300ecd9330459413fb2a8d8752d0", "WPV original freeze identity only; no ancestor verification inherited"),
        ("bcr-review-author-acceptance/acceptance-freeze.json", "e894c8721c7712a040f74d6a992d4797228418ae6838896b8545565b04b0b1f5", "earlier completed BCR author acceptance identity; no new vote"),
    ]
    for relative, expected, role in old_context:
        path = AUTHOR / relative
        ident = identity(path.read_bytes())
        assert len(expected) == 64
        assert ident["sha256"] == expected, relative
        external.append({"path": str(path), "role": role, **ident})

    for dirname, frozen_name, main_name in [
        ("next-boundary-pair-mass-budget", "bfv-freeze.json", "boundary-fragments-and-the-original-colored-fk-variance-budget.md"),
        ("next-whole-pool-colored-variance", "wpv-freeze.json", "whole-pool-response-and-colored-fk-variance.md"),
    ]:
        old = read_json(AUTHOR / dirname / frozen_name)
        rows = [row for row in old["bound_objects"] if row["path"] == main_name]
        assert len(rows) == 1
        ident = identity((AUTHOR / dirname / main_name).read_bytes())
        assert ident["sha256"] == rows[0]["sha256"]
        assert ident["git_blob"] == rows[0]["git_blob"]

    sui = (BASE / "sources/sui-main.md").read_bytes()
    historic = identity(b"\n".join(sui.split(b"\n")[2:]))
    assert historic == source_record["sui_publication_header_mapping"]["result"]
    assert len(external) == 11
    return {
        "fixed_ref": REF,
        "source_checks": source_checks,
        "nonpremise_receipt_checks": contact_checks,
        "source_body_count": 18,
        "fresh_complete_source_receipts": 12,
        "exact_retained_source_copies": 6,
        "nonpremise_receipts": 2,
        "sui_exact_reviewed_body_after_two_status_lines": historic,
        "unchanged_locator_identity": identity(locator_path.read_bytes()),
        "unchanged_earlier_source_verification_identity": identity(source_path.read_bytes()),
        "external_bindings": external,
        "failures": [],
    }

mode = sys.argv[1] if len(sys.argv) == 2 else ""
assert mode in ("prepare", "freeze"), "Use prepare or freeze; metadata only."
assert not FREEZE.exists(), "Never overwrite a frozen candidate."
current = checks()
if mode == "prepare":
    result = {
        "kind": "EIV final source and contextual-byte verification; metadata only",
        "verified_utc": datetime.now(timezone.utc).isoformat(),
        "author": "/root/selected_spin_route",
        "checks": current,
        "received_helpers_executed_imported_sourced": 0,
        "mathematical_programs": 0,
        "remote_or_peer_writes": 0,
        "independent_verdicts_or_votes": 0,
        "historical_metadata_aborts": 2,
        "historical_metadata_abort_scope": "First prepare used a two-character-short BFV SHA copied from the working summary; a subsequent diagnostic named nonexistent candidate-freeze.json instead of bfv-freeze.json. No output file or old-file change occurred. Actual original frozen main bindings and both exact freeze names were then checked directly; see execution ledger.",
        "scope": "18 complete source bytes, 14 fixed-ref receipt identities, 6 retained source copies, 5 old contextual object identities; no whole-ancestor rerun or mathematical check.",
    }
    write_new_json(PREPARED, result)
    print(json.dumps({"prepared": str(PREPARED), **identity(PREPARED.read_bytes())}))
else:
    prepared = read_json(PREPARED)
    assert prepared["checks"] == current
    assert (BASE / "author-readback.md").is_file()
    assert identity((BASE / MAIN).read_bytes())["lf"] == 324
    files = sorted(path for path in BASE.rglob("*") if path.is_file())
    assert all(not path.is_symlink() for path in files)
    bound = [{"path": str(path.relative_to(BASE)), "scope": "resident", **identity(path.read_bytes())} for path in files]
    for row in current["external_bindings"]:
        bound.append({"scope": "external", **row})
    result = {
        "kind": "EIV-v1 complete author candidate freeze",
        "frozen_utc": datetime.now(timezone.utc).isoformat(),
        "author": "/root/selected_spin_route",
        "root_role": "coordination and old-source locators; no new EIV proof step and no review vote",
        "candidate_root": str(BASE),
        "main": MAIN,
        "complete_review_request": "complete-independent-review-request.md",
        "source_and_roles": "source-reading-and-contribution-ledger.md",
        "execution": "execution-and-contact.md",
        "author_readback": "author-readback.md",
        "source_ref": REF,
        "resident_bound_count": len(files),
        "external_bound_count": len(current["external_bindings"]),
        "bound_count": len(bound),
        "complete_resident_file_set_including_freeze": [str(path.relative_to(BASE)) for path in files] + [FREEZE.name],
        "bound": bound,
        "source_equality_failures": [],
        "old_context_identity_failures": [],
        "mathematical_programs": 0,
        "received_helpers_executed_imported_sourced": 0,
        "remote_or_peer_writes": 0,
        "current_independent_review_verdict": "not yet reviewed",
        "current_independent_votes": 0,
        "original_problem": "OPEN",
        "frozen_objects_immutable": True,
    }
    write_new_json(FREEZE, result)
    print(json.dumps({"freeze": str(FREEZE), **identity(FREEZE.read_bytes()), "resident_bound_count": len(files), "external_bound_count": 11, "bound_count": len(bound)}))
