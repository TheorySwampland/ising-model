"""Self-authored FNC author-reception metadata; no mathematics or received code.

Run only with uv run --no-project python. All source packets are read-only.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import sys

HERE = Path(__file__).resolve().parent
OWN = HERE.parent
ROOT = OWN.parent
REVIEW = ROOT / "oct11-source-response-route/fnc-review"
AUTHOR = OWN / "next-hv-weighted-variance-response"
PREP = ROOT / "oct11-source-response-route/fnc-review-preparation"
RINTAKE = ROOT / "oct11-root-continuation/fnc-root-intake"
KEYS = ("bytes", "LF", "CR", "final_LF", "sha256", "git_blob")


def ident(path):
    data = path.read_bytes()
    data.decode("utf-8")
    return {"bytes": len(data), "LF": data.count(b"\n"), "CR": data.count(b"\r"),
            "final_LF": data.endswith(b"\n"), "sha256": hashlib.sha256(data).hexdigest(),
            "git_blob": hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()}


def same(path, expected):
    got = ident(path)
    mismatch = {k: [expected[k], got[k]] for k in KEYS if k in expected and got[k] != expected[k]}
    if mismatch:
        raise ValueError(f"Identity mismatch at {path}: {mismatch}")
    return got


def put_new(path, value):
    with path.open("x", encoding="utf-8", newline="\n") as out:
        out.write(json.dumps(value, ensure_ascii=False, indent=2) + "\n")


def packet(path, expected_count, expected_sha):
    fid = same(path, {"sha256": expected_sha})
    data = json.loads(path.read_text(encoding="utf-8"))
    key = next(k for k in ("bound_files", "bound_objects", "files") if isinstance(data.get(k), list))
    rows = data[key]
    if len(rows) != expected_count:
        raise ValueError(f"Count mismatch at {path}")
    checked = []
    expected_paths = {path.resolve()}
    for row in rows:
        source = Path(row["path"])
        if not source.is_absolute():
            source = path.parent / source
        source = source.resolve()
        current = same(source, row.get("identity", row))
        expected_paths.add(source)
        checked.append({"path": str(source), "identity": current, "mismatches": 0})
    actual_paths = {p.resolve() for p in path.parent.rglob("*") if p.is_file()}
    missing = sorted(str(p) for p in expected_paths - actual_paths)
    extra = sorted(str(p) for p in actual_paths - expected_paths)
    if missing or extra:
        raise ValueError(f"Frozen directory-set mismatch at {path}: {missing}, {extra}")
    return {"freeze_path": str(path), "freeze_identity": fid, "bound_key": key,
            "bound_count": len(rows), "directory_files_including_freeze": len(actual_paths),
            "missing": missing, "extra": extra, "mismatches": 0, "checks": checked}


def verify():
    packets = [
        packet(REVIEW / "review-freeze.json", 134, "2cb148225e87af2f29c88fa95740a302700146f4fd304fb7bad3f604202199b5"),
        packet(AUTHOR / "fnc-freeze.json", 32, "a28d7e3ed4529daed9501e030d50216c6b850642803e66d0cdc408730edbcddb"),
        packet(PREP / "preparation-freeze.json", 161, "027ef3a589aea66cdaf935afc9157ce462aa746297561521c4a3f219595294b4"),
    ]
    cover = json.loads((REVIEW / "final-source-object-coverage.json").read_text(encoding="utf-8"))
    copies = []
    for row in cover["records"]:
        old = Path(row["original_path"])
        copied = REVIEW / row["retained_path"]
        current = same(old, row)
        same(copied, row)
        if old.read_bytes() != copied.read_bytes():
            raise ValueError(f"Copy differs: {copied}")
        copies.append({"original_path": str(old), "retained_path": str(copied),
                       "identity": current, "mismatches": 0})
    if len(copies) != 116:
        raise ValueError("Unexpected retained object count")
    source = json.loads((AUTHOR / "comparison-source-manifest.json").read_text(encoding="utf-8"))
    triples = []
    for row in source["records"]:
        raw = row.get("original_readonly_path", row.get("original_delivered_readonly_path"))
        if raw is None:
            raise ValueError("Source record lacks either explicitly supported original-path field")
        original = Path(raw)
        author_copy = AUTHOR / row["copied_path"]
        review_copy = REVIEW / "received" / row["copied_path"]
        current = same(original, row["identity"])
        same(author_copy, row["identity"])
        same(review_copy, row["identity"])
        if not original.read_bytes() == author_copy.read_bytes() == review_copy.read_bytes():
            raise ValueError(f"Source triple differs: {original}")
        triples.append({"original_path": str(original), "author_copy": str(author_copy),
                        "review_copy": str(review_copy), "identity": current, "mismatches": 0})
    if len(triples) != 23:
        raise ValueError("Unexpected source triple count")
    final = json.loads((REVIEW / "final-verification.json").read_text(encoding="utf-8"))
    old_ids = []
    for row in final["major_manifests_checked"] + final["author_ancestor_manifests_checked"]:
        path = Path(row["path"])
        old_ids.append({"path": str(path), "identity": same(path, row["identity"]),
                        "scope": "Freeze bytes only here; only the three named packets above have freshly checked child rows in this phase."})
    if len(old_ids) != 8:
        raise ValueError("Unexpected historical freeze count")
    initial = json.loads((REVIEW / "source-object-coverage.json").read_text(encoding="utf-8"))
    initial_rows = initial["author_records"] + initial["evidence_records"]
    if initial_rows != cover["records"][:48]:
        raise ValueError("Initial 48 source records differ from the fully displayed final prefix")
    history = []
    for path, digest in (
        (OWN / "next-native-conditional-source-response/bcr-freeze.json", "c28cac06c457b13d7eb4cc006bd7e2f0765fc19eba6594b0f96cf4f689b5378e"),
        (OWN / "next-boundary-pair-mass-budget/bfv-freeze.json", "3eefcfb2f639cd24a95e95e844b513cd96c31a25eca2934c5f9d57a00935bc16"),
    ):
        history.append({"path": str(path), "identity": same(path, {"sha256": digest}),
                        "historical_pending_fields_not_written": True})
    report = {"author": "/root/selected_spin_route", "checked_utc": datetime.now(timezone.utc).isoformat(),
              "role": "Author reception, zero new independent votes", "review_status_received": "PASS within stated scope",
              "new_mathematical_proof_or_repair": False, "review_author_preparation_bound_total": 327,
              "packet_checks": packets, "retained_pair_count": len(copies), "retained_pair_checks": copies,
              "source_triple_count": len(triples), "source_triple_checks": triples,
              "historical_freeze_identity_count": len(old_ids), "historical_freeze_identity_checks": old_ids,
              "initial_48_source_records_exactly_equal_final_prefix": True,
              "frozen_later_author_histories": history, "all_mismatches": 0,
              "deep_late_RPF62_acceptance13_or_ancestor45_checks_newly_claimed": False,
              "received_helpers_executed_or_imported": False, "mathematical_programs": 0,
              "source_body_copies_created": 0, "remote_or_peer_writes": 0,
              "semantic_reading_scope": "See author-reading-and-execution.md; hashes and other readers' logs do not supply semantic reading.",
              "original_problem": "OPEN"}
    put_new(HERE / "identity-verification.json", report)
    print(json.dumps({"bound_checks": 327, "packet_counts": [x["bound_count"] for x in packets],
                      "directory_counts": [x["directory_files_including_freeze"] for x in packets],
                      "copy_pairs": len(copies), "source_triples": len(triples), "old_freeze_identities": len(old_ids),
                      "all_mismatches": 0, "verification_identity": ident(HERE / "identity-verification.json")}, indent=2))


def freeze():
    report = json.loads((HERE / "identity-verification.json").read_text(encoding="utf-8"))
    if report["all_mismatches"] != 0:
        raise ValueError("Unresolved byte differences")
    own = [HERE / x for x in ("opening-contact.json", "verify_fnc_reception_metadata.py", "identity-verification.json",
                              "author-reading-and-execution.md", "selected-author-acceptance.md")]
    external = [REVIEW / x for x in ("complete-independent-review.md", "source-reading-and-scope.md", "contact-and-execution.md",
                                     "final-readback.md", "formula-and-request-coverage.json", "source-object-coverage.json",
                                     "final-source-object-coverage.json", "final-verification.json", "review-freeze.json")]
    external += [AUTHOR / "first-current-fk-completion-and-native-variance-comparison.md", AUTHOR / "fnc-freeze.json",
                 RINTAKE / "review-reception.md", RINTAKE / "root-review-verification.json"]
    rows = [{"path": str(p), **ident(p)} for p in own + external]
    put_new(HERE / "acceptance-freeze.json", {
        "author": "/root/selected_spin_route", "frozen_utc": datetime.now(timezone.utc).isoformat(),
        "kind": "FNC-v1 actual author acceptance of the late complete independent review",
        "accepts_review": "PASS within stated scope", "author_objections": [], "new_independent_votes": 0,
        "current_FNC_complete_nonauthor_votes": 1, "candidate_repaired_or_rewritten": False,
        "historical_FNC_BCR_BFV_pending_records_unchanged": True,
        "read_only_external_objects_reused_without_body_copy": True,
        "original_problem": "OPEN", "bound_count": len(rows), "bound_objects": rows})
    for row in rows:
        same(Path(row["path"]), row)
    print(json.dumps({"acceptance_identity": ident(HERE / "selected-author-acceptance.md"),
                      "reading_record_identity": ident(HERE / "author-reading-and-execution.md"),
                      "freeze_identity": ident(HERE / "acceptance-freeze.json"),
                      "bound_count": len(rows), "post_freeze_mismatches": 0}, indent=2))


if __name__ == "__main__":
    {"verify": verify, "freeze": freeze}[sys.argv[1]]()
