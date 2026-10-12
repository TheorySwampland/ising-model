"""Author-written BFV reception metadata, bytes and lossless scope projection only."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

BASE = Path(__file__).resolve().parent
AUTHOR = BASE.parent
REVIEW = AUTHOR.parent / "oct11-source-response-route/bfv-review"
CANDIDATE = AUTHOR / "next-boundary-pair-mass-budget"
IDENTITY_KEYS = ("bytes", "LF", "CR", "final_LF", "sha256", "git_blob")

def identity(data):
    data.decode("utf-8")
    return {"bytes": len(data), "LF": data.count(b"\n"), "CR": data.count(b"\r"), "final_LF": data.endswith(b"\n"), "sha256": hashlib.sha256(data).hexdigest(), "git_blob": hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()}

def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))

def write_new(path, obj):
    with path.open("x", encoding="utf-8") as handle:
        handle.write(json.dumps(obj, ensure_ascii=False, indent=2) + "\n")

def verify_packet(directory, filename, expected_sha):
    freeze_path = directory / filename
    raw = freeze_path.read_bytes()
    assert identity(raw)["sha256"] == expected_sha
    obj = json.loads(raw)
    rows = []
    resident = {filename}
    for row in obj["bound_objects"]:
        path = Path(row["path"])
        if not path.is_absolute():
            path = directory / path
        ident = identity(path.read_bytes())
        assert all(ident[key] == row[key] for key in IDENTITY_KEYS), str(path)
        if path.is_relative_to(directory):
            resident.add(str(path.relative_to(directory)))
        rows.append({"path": str(path), **ident, "match": True})
    actual = {str(p.relative_to(directory)) for p in directory.rglob("*") if p.is_file()}
    assert actual == resident
    assert len(rows) == obj["bound_count"]
    return {"freeze_path": str(freeze_path), "freeze_identity": identity(raw), "bound_count": len(rows), "resident_files_including_freeze": len(resident), "complete_bound_rows_checked": rows, "differences": 0}

packets = [
    verify_packet(REVIEW, "review-freeze.json", "9adba01d39697c21c5a9aab1c3b15d7c4c5af6970e5ec7dab5ae37ba3d51a995"),
    verify_packet(CANDIDATE, "bfv-freeze.json", "3eefcfb2f639cd24a95e95e844b513cd96c31a25eca2934c5f9d57a00935bc16"),
]
assert [p["bound_count"] for p in packets] == [194, 46]
assert [p["resident_files_including_freeze"] for p in packets] == [128, 47]
scope_path = REVIEW / "final-source-object-coverage.json"
scope = read_json(scope_path)
for row in scope["records"]:
    copy_path = REVIEW / row["retained_path"]
    original = Path(row["original_path"])
    data = copy_path.read_bytes()
    ident = identity(data)
    assert data == original.read_bytes(), str(copy_path)
    assert all(ident[key] == row[key] for key in IDENTITY_KEYS)
for field in ("late_external_records", "supplementary_external_records"):
    for row in scope[field]:
        ident = identity(Path(row["original_path"]).read_bytes())
        assert all(ident[key] == row[key] for key in IDENTITY_KEYS)
for row in scope["author_old_eight_freeze_identity_scope"]:
    ident = identity(Path(row["path"]).read_bytes())
    assert all(ident[key] == row[key] for key in IDENTITY_KEYS)
source_rows = [r for r in scope["records"] if r["retained_path"].startswith("received-author/sources/")]
assert len(source_rows) == 37
for row in source_rows:
    author_copy = CANDIDATE / Path(row["retained_path"]).relative_to("received-author")
    assert author_copy.read_bytes() == (REVIEW / row["retained_path"]).read_bytes()

prefixes = {
    "@REVIEW/": str(REVIEW) + "/",
    "@AUTHOR/": str(AUTHOR) + "/",
    "@SOURCE/": str(AUTHOR.parent / "oct11-source-response-route") + "/",
    "@AUDIT/": str(AUTHOR.parent / "oct11-main-frontier-audit") + "/",
    "@ROOT/": str(AUTHOR.parent / "oct11-root-continuation") + "/",
}
def map_strings(value, forward):
    if isinstance(value, str):
        for token, prefix in prefixes.items():
            value = value.replace(prefix, token) if forward else value.replace(token, prefix)
        return value
    if isinstance(value, list):
        return [map_strings(x, forward) for x in value]
    if isinstance(value, dict):
        return {key: map_strings(v, forward) for key, v in value.items()}
    return value

anchor_pool = []
anchor_ids = {}
collections = {}
for field in ("records", "late_external_records", "supplementary_external_records"):
    projected = []
    for index, row in enumerate(scope[field]):
        ids = []
        for anchor in row["same_reader_prior_anchors"]:
            key = json.dumps(anchor, ensure_ascii=False, sort_keys=True)
            if key not in anchor_ids:
                anchor_ids[key] = len(anchor_pool)
                anchor_pool.append(anchor)
            ids.append(anchor_ids[key])
        plain = {k: v for k, v in row.items() if k not in IDENTITY_KEYS and k != "same_reader_prior_anchors"}
        plain["same_reader_prior_anchor_ids"] = ids
        plain["record_index_zero_based"] = index
        shortened = map_strings(plain, True)
        assert map_strings(shortened, False) == plain
        projected.append(shortened)
    collections[field] = projected
assert len(anchor_pool) == 130
assert sum(len(r["same_reader_prior_anchor_ids"]) for rows in collections.values() for r in rows) == 206
for anchor in anchor_pool:
    assert map_strings(map_strings(anchor, True), False) == anchor
headers = {k: v for k, v in scope.items() if k not in collections}
view = {
    "kind": "Lossless semantic scope reading view: only six machine-verified identity fields omitted per location; exact duplicate anchors referenced once",
    "original_path": str(scope_path),
    "original_identity": identity(scope_path.read_bytes()),
    "path_prefix_dictionary": prefixes,
    "omitted_location_identity_fields_checked_by_metadata": list(IDENTITY_KEYS),
    "source_noncollection_headers": headers,
    "unique_prior_anchors": [{"id": i, "anchor": map_strings(a, True)} for i, a in enumerate(anchor_pool)],
    **collections,
    "reconstruction_checked": True,
    "unique_anchor_count": len(anchor_pool),
    "anchor_occurrences": 206,
    "this_view_does_not_claim_semantic_reading_before_it_is_actually_read": True,
}
verification = {
    "kind": "BFV complete-review author fresh metadata reception; not a review vote",
    "actor": "/root/selected_spin_route",
    "verified_utc": datetime.now(timezone.utc).isoformat(),
    "packets": packets,
    "direct_bound_occurrences": 240,
    "retained_original_copy_pairs": len(scope["records"]),
    "external_scope_locations": len(scope["late_external_records"]) + len(scope["supplementary_external_records"]),
    "original_author_review_source_triples": len(source_rows),
    "old_freeze_identity_count": len(scope["author_old_eight_freeze_identity_scope"]),
    "all_differences": 0,
    "reviewer_or_root_ancestor_check_runs_inherited": False,
    "reviewer_206_anchor_to_old_registry_checks_not_rerun": True,
    "received_helpers_executed_imported_sourced": 0,
    "mathematical_programs": 0,
    "new_repository_or_primary_GET": 0,
    "remote_or_peer_writes": 0,
    "author_acceptance_not_preclaimed": True,
    "new_nonauthor_votes": 0,
}
write_new(BASE / "identity-verification.json", verification)
write_new(BASE / "source-scope-reading-view.json", view)
print(json.dumps({"verified_utc": verification["verified_utc"], "packets": [{k: v for k, v in p.items() if k != "complete_bound_rows_checked"} for p in packets], "direct_bound_occurrences": 240, "retained_copy_pairs": 110, "external_locations": 67, "source_triples": 37, "old_freeze_ids": 8, "differences": 0, "unique_prior_anchors": 130, "source_records": [len(collections[k]) for k in collections], "outputs": [{"path": str(BASE / name), **identity((BASE / name).read_bytes())} for name in ["identity-verification.json", "source-scope-reading-view.json"]]}, ensure_ascii=False, indent=2))
