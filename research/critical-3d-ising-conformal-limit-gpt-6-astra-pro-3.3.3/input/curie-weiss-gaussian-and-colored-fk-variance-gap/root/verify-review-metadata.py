"""Root-owned GCV review identity and exact text-range verification only."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

W = Path("/workspace/scratch/028fc82c1e64")
R = W / "oct11-main-frontier-audit/gcv-review"
C = W / "oct11-selected-spin-route/next-even-variance-actual-selector"
O = W / "oct11-root-continuation/gcv-root-intake"


def read(path):
    return json.loads(Path(path).read_bytes().decode("utf-8"))


def identity(path):
    data = Path(path).read_bytes()
    data.decode("utf-8")
    return dict(bytes=len(data), LF=data.count(b"\n"), CR=data.count(b"\r"),
                final_LF=data.endswith(b"\n"), sha256=hashlib.sha256(data).hexdigest(),
                git_blob=hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest())


def check(path, expected):
    actual = identity(path)
    for key, value in actual.items():
        if key in expected:
            assert value == expected[key], (str(path), key)
    assert "sha256" in expected or "git_blob" in expected
    return actual


def absolute(base, path):
    p = Path(path)
    return p if p.is_absolute() else base / p


packets = []
for directory, freeze_name, expected, count, file_count in [
    (R, "review-freeze.json", "b99c854f3d57625a247e65891c9555451bc50c1d5524bcc8b6c59bbceb4fb434", 69, 11),
    (C, "gcv-freeze.json", "f9158946ffa6c761921ca0bdaef31a95b37d03459cc162a423adf075c332ba47", 50, 23),
]:
    fp = directory / freeze_name
    fi = check(fp, {"sha256": expected})
    manifest = read(fp)
    assert len(manifest["bound_objects"]) == count
    records = []
    residents = {fp}
    for row in manifest["bound_objects"]:
        p = absolute(directory, row["path"])
        records.append(dict(path=str(p), identity=check(p, row), differences=0))
        if p.is_relative_to(directory):
            residents.add(p)
    found = {p for p in directory.rglob("*") if p.is_file()}
    assert found == residents and len(found) == file_count
    packets.append(dict(freeze_path=str(fp), freeze_identity=fi, bindings=count,
                        resident_files=file_count, records=records, differences=0))

intake = read(R / "candidate-intake.json")
source = read(R / "source-and-object-coverage.json")
coverage = read(R / "formula-and-request-coverage.json")
prefreeze = read(R / "prefreeze-verification.json")
candidate = read(C / "gcv-freeze.json")
checks = intake["direct_checks"]
assert len(checks) == len(source["candidate_objects"]) == 50
for i, (row, scoped, declared) in enumerate(zip(checks, source["candidate_objects"], candidate["bound_objects"])):
    p = absolute(C, declared["path"])
    assert row["path"] == scoped["absolute_path"] == str(p)
    assert row["declared_path"] == declared["path"]
    assert scoped["object"] == i + 1
    assert scoped["identity_record"] == "candidate-intake.json/direct_checks/" + str(i)
    check(p, row["identity"])
    assert scoped["candidate_residency"] == row["residency"] == declared["residency"]

prep_info = source["same_actor_preparation_freeze"]
prep_path = Path(prep_info["path"])
check(prep_path, prep_info["identity"])
prep_manifest = read(prep_path)
prep_index = {str(absolute(prep_path.parent, x["path"])): x for x in prep_manifest["bound_objects"]}
assert len(source["same_actor_preparation_payloads"]) == 7
for row in source["same_actor_preparation_payloads"]:
    check(row["path"], row["identity"])
    check(row["path"], prep_index[row["path"]])
prep_sources = {x["label"]: x for x in read(prep_path.parent / "source-identities.json")["records"]}
assert len(intake["old_source_copy_checks"]) == 10
triples = []
for row in intake["old_source_copy_checks"]:
    old = prep_sources[row["same_actor_preparation_source_label"]]
    check(row["copy"], old["identity"])
    check(row["old_original"], old["identity"])
    assert Path(row["copy"]).read_bytes() == Path(row["old_original"]).read_bytes()
    triples.append(dict(copy=row["copy"], original=row["old_original"],
                        preparation_source=old["path"], identity=old["identity"], differences=0))
reused = []
for row in source["candidate_objects"]:
    if row.get("same_actor_preparation_record_label"):
        old = prep_sources[row["same_actor_preparation_record_label"]]
        check(row["absolute_path"], old["identity"])
        assert row["prior_complete_LF"] == old["identity"]["LF"]
        reused.append(dict(path=row["absolute_path"], label=old["label"], identity=old["identity"], differences=0))

main_path = C / "curie-weiss-gaussian-field-and-colored-variance-gap.md"
main_lines = main_path.read_text().splitlines()
request_lines = (C / "complete-independent-review-request.md").read_text().splitlines()
assert len(main_lines) == 236 and len(coverage["formula_records"]) == 22
for i, row in enumerate(coverage["formula_records"], 1):
    first, last = row["main_LF_range"]
    assert row["formula"] == "GCV" + str(i)
    assert "\n".join(main_lines[first - 1:last]) == row["complete_display"]
assert len(coverage["complete_contiguous_body_groups"]) == 11
next_line = 1
for row in coverage["complete_contiguous_body_groups"]:
    first, last = row["main_LF_range"]
    assert first == next_line and last >= first
    next_line = last + 1
assert next_line == 237
assert len(coverage["request_records"]) == 10
for i, row in enumerate(coverage["request_records"], 1):
    assert row["request"] == i
    assert request_lines[row["request_LF"] - 1] == row["complete_request"]
for row in prefreeze["resident_payloads_at_guard"]:
    check(R / row["path"], row)
assert len(prefreeze["resident_payloads_at_guard"]) == 8

result = dict(kind="Root actual complete GCV review receipt metadata", actor="/root",
              completed_utc=datetime.now(timezone.utc).isoformat(), packets=packets,
              review_bindings=69, author_bindings=50, direct_binding_references=119,
              candidate_intake_and_current_scope_path_relations=50,
              same_actor_preparation_freeze_identity_checked=True,
              selected_preparation_memberships=7, original_copy_preparation_triples=triples,
              reused_scope_identity_relations=reused, literal_formula_checks=22,
              contiguous_body_groups=11, full_body_LF_covered=236, literal_request_checks=10,
              prefreeze_resident_snapshot_identities=8, differences=0,
              full_old_preparation_or_deeper_sets_reexecuted=False,
              mathematical_programs=0, received_helper_execution_import_source=0,
              reading_or_verification_identity_inherited=False, new_root_review_votes=0)
target = O / "review-verification.json"
assert not target.exists()
target.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
print(json.dumps(dict(path=str(target), identity=identity(target), completed_utc=result["completed_utc"],
                     direct_binding_references=119, packet_file_sets=[11, 23],
                     source_scope_relations=50, source_triples=10, reused_scope_relations=len(reused),
                     selected_preparation_memberships=7, literal_formulas=22, body_groups=11,
                     literal_requests=10, prefreeze_snapshot_identities=8, differences=0), indent=2))
