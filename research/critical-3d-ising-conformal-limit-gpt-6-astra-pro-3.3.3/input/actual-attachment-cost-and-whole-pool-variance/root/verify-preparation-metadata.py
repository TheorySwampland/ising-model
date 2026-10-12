"""Root-owned metadata only; no received code import or mathematical execution."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

W = Path("/workspace/scratch/028fc82c1e64")
R = W / "oct11-root-continuation"


def identity_bytes(data):
    data.decode("utf-8")
    return dict(bytes=len(data), LF=data.count(b"\n"), CR=data.count(b"\r"),
                final_LF=data.endswith(b"\n"), sha256=hashlib.sha256(data).hexdigest(),
                git_blob=hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest())


def identity(path):
    return identity_bytes(Path(path).read_bytes())


def check(path, expected):
    actual = identity(path)
    for key in actual:
        if key in expected:
            assert actual[key] == expected[key], (str(path), key)
    return actual


def read(path):
    return json.loads(Path(path).read_bytes().decode("utf-8"))


specs = [
    ("acw", W / "oct11-source-response-route/acw-review-preparation",
     "bound_files", "ab5ff69e8967350bea00406519a261f49ae512e63822aafc650b7246916ee000", 56, 34),
    ("gcv", W / "oct11-main-frontier-audit/next-colored-fk-review-preparation",
     "bound_objects", "cf0e216e1a5693c6437d827c5a3f8a41ce8761fe0728a3903c269cc0af44e5a6", 28, 12),
]
outputs = []
for tag, directory, key, freeze_sha, count, files in specs:
    freeze_path = directory / "preparation-freeze.json"
    freeze_identity = check(freeze_path, {"sha256": freeze_sha})
    manifest = read(freeze_path)
    rows = manifest[key]
    assert len(rows) == count == manifest["bound_count"]
    checks = []
    resident = {freeze_path}
    for row in rows:
        path = Path(row["path"])
        assert path.is_absolute()
        actual = check(path, row)
        if path.is_relative_to(directory):
            resident.add(path)
        checks.append(dict(path=str(path), identity=actual, differences=0))
    actual_files = {p for p in directory.rglob("*") if p.is_file()}
    assert actual_files == resident and len(resident) == files
    detail = {}
    if tag == "acw":
        scope = read(directory / "source-scope.json")
        records = {x["canonical_id"]: x for x in scope["canonical_records"]}
        assert len(records) == 18
        for row in records.values():
            check(row["original_path"], row["identity"])
            check(row["local_copy"], row["identity"])
            assert Path(row["original_path"]).read_bytes() == Path(row["local_copy"]).read_bytes()
            check(row["local_copy"], row["handed_locator"])
        for row in scope["own_prior_role_identity_anchors"]:
            check(row["path"], row["identity"])
        direct = read(directory / "direct-source-verification.json")
        grc = direct["canonical_GRC_raw_relation"]
        canonical = Path(records["sources-09"]["local_copy"]).read_bytes()
        prefix = grc["removed_prefix"].encode("utf-8")
        assert canonical.startswith(prefix)
        assert identity_bytes(prefix) == grc["removed_prefix_identity"]
        assert identity_bytes(canonical[len(prefix):]) == grc["raw_identity"]
        for row in direct["seven_main_review_identity_mentions"]:
            data = Path(records[row["review_id"]]["local_copy"]).read_text()
            for name in ("sha256", "git_blob"):
                assert row["referenced_main_identity"][name] in data
        projection = read(directory / "direct-evidence-projection.json")
        for source_id, header, collection, projected_rows in [
            ("evidence-02", "coverage_header", "source_records", "coverage_WPV_PPD_rows"),
            ("evidence-03", "external_header", "bound_objects", "external_authorized_rows"),
            ("evidence-04", "review_freeze_header", "bound_objects", "review_freeze_authorized_rows"),
        ]:
            original = read(records[source_id]["local_copy"])
            assert projection[header] == {k: v for k, v in original.items() if k != collection}
            for row in projection[projected_rows]:
                assert row in original[collection]
        for row in projection["direct_binding_comparisons"]:
            check(row["path"], records[row["authorized_id"]]["identity"])
        final = read(directory / "final-verification.json")
        scope_bytes = (directory / "source-scope.json").read_bytes()
        old = scope_bytes.replace(b"FCC/MPC review ownership", b"FCC/MPL review ownership")
        assert old != scope_bytes
        assert identity_bytes(old) == final["prefreeze_clerical_scope_history"]["initial_scope_identity"]
        detail = dict(original_copy_pairs=18, personal_reuse_anchor_identities=4,
                      main_review_identity_mentions=7, GRC_prefix_and_raw_identity=True,
                      literal_projection_selected_rows=12, selected_direct_identity_relations=12,
                      earlier_scope_spelling_identity_reconstructed=True,
                      complete_unselected_ancestor_reexecution=False)
    else:
        scope = read(directory / "source-reading-coverage.json")
        ids = read(directory / "source-identities.json")
        assert len(scope["source_records"]) == len(ids["records"]) == 12
        for row in scope["source_records"]:
            check(row["path"], row["identity"])
            match = next(x for x in ids["records"] if x["path"] == row["path"])
            assert row["identity"] == match["identity"]
        evidence = scope["own_evidence_guard"]
        old_freeze_path = evidence["old_WPV_freeze_identity"]["path"]
        check(old_freeze_path, evidence["old_WPV_freeze_identity"])
        old_freeze = read(old_freeze_path)
        for row in evidence["selected_evidence_identities"]:
            check(row["path"], row)
            match = next(x for x in old_freeze["bound_objects"] if x["path"] == row["path"])
            check(row["path"], match)
        locator = read(directory / "locator-reception.json")
        assert Path(locator["source_path"]).read_bytes() == Path(locator["local_copy"]).read_bytes()
        detail = dict(source_identity_and_scope_pairs=12, old_WPV_freeze_identity=True,
                      selected_evidence_memberships=3, original_locator_equals_copy=True,
                      complete_unselected_ancestor_reexecution=False)
    result = dict(kind="Root actual direct preparation metadata verification",
                  actor="/root", completed_utc=datetime.now(timezone.utc).isoformat(),
                  tag=tag, freeze_path=str(freeze_path), freeze_identity=freeze_identity,
                  direct_binding_count=count, resident_files_including_freeze=files,
                  checks=checks, direct_relations=detail, differences=0,
                  received_helper_execution_import_source=0, mathematical_programs=0,
                  reading_identity_inherited=False, remote_writes=0)
    out = R / (tag + "-root-intake")
    out.mkdir(exist_ok=True)
    target = out / "preparation-verification.json"
    assert not target.exists(), target
    target.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    helper_copy = out / "verify-preparation-metadata.py"
    assert not helper_copy.exists(), helper_copy
    helper_copy.write_bytes(Path(__file__).read_bytes())
    outputs.append(dict(path=str(target), identity=identity(target),
                        direct_bindings=count, resident_files=files, relations=detail, differences=0))
print(json.dumps(outputs, ensure_ascii=False, indent=2))
