"""Root-owned CQA finite-object reception; only declared metadata is compared."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

W = Path("/workspace/scratch/028fc82c1e64")
C = W / "oct12-original-surplus-variance-route"
P = W / "oct12-conditional-color-review-preparation"
O = W / "oct12-conditional-color-root-intake"

def identity(path):
    b = path.read_bytes()
    b.decode("utf-8")
    return dict(bytes=len(b), LF=b.count(b"\n"), CR=b.count(b"\r"),
                final_LF=b.endswith(b"\n"), sha256=hashlib.sha256(b).hexdigest(),
                git_blob=hashlib.sha1(b"blob " + str(len(b)).encode() + b"\0" + b).hexdigest())

def declared(expected):
    aliases = {"lf":"LF", "cr":"CR", "final_lf":"final_LF"}
    mapped = {aliases.get(k, k):v for k,v in expected.items()}
    assert {"bytes", "LF", "CR", "sha256", "git_blob"} <= set(mapped)
    assert set(mapped) <= {"bytes", "LF", "CR", "sha256", "git_blob", "final_LF"}
    return mapped

checks = []
def compare(path, expected, role):
    path = Path(path)
    assert path.is_absolute() and not path.is_symlink()
    path = path.resolve()
    assert path.is_relative_to(W) and path.is_file()
    got = identity(path)
    want = declared(expected)
    assert all(got[k] == v for k,v in want.items()), str(path)
    checks.append(dict(path=str(path), role=role, original_declared_identity=expected,
                       compared_fields=sorted(want), actual_six_field_identity=got,
                       final_LF_was_originally_declared="final_LF" in want, differences=0))
    return path

pins = [(C, "candidate-freeze.json", "39cfb96a16b3bd2b2e9ef20b71393809ebf90120bc48eb4c8bc48732e51adcdd"),
        (P, "preparation-freeze.json", "6ae790a69e1b5369be78aa46765f9569ccb27bfce5003cd70353c81f09004f53")]
documents = []
freeze_identities = []
for folder, filename, pin in pins:
    got = identity(folder / filename)
    assert got["sha256"] == pin
    freeze_identities.append(dict(path=str(folder / filename), identity=got))
    documents.append(json.loads((folder / filename).read_bytes()))
candidate, preparation = documents
assert len(candidate["members"]) == candidate["listed_member_count"] == 34
candidate_set = {C / "candidate-freeze.json"}
for row in candidate["members"]:
    candidate_set.add(compare(C / row["relative_path"], row["identity"], "Original candidate member"))
assert len(candidate_set) == 35
assert {p.resolve() for p in C.rglob("*") if p.is_file()} == candidate_set
assert not any(p.is_symlink() for p in C.rglob("*"))
assert len(preparation["bound_objects"]) == preparation["bound_object_count"] == 29
preparation_set = {P / "preparation-freeze.json"}
for row in preparation["bound_objects"]:
    path = compare(row["path"], row["identity"], "Original reviewer old-preparation binding")
    resident = path.is_relative_to(P)
    assert row["residency"] == ("resident" if resident else "external")
    if resident:
        preparation_set.add(path)
assert len(preparation_set) == preparation["resident_files_including_freeze"] == 8
assert {p.resolve() for p in P.rglob("*") if p.is_file()} == preparation_set
assert {p.name for p in preparation_set} == set(preparation["resident_files"])
assert not any(p.is_symlink() for p in P.rglob("*"))
assert preparation["candidate_review_votes"] == 0
v = json.loads((C / candidate["selected_prior_bindings"]).read_bytes())
assert v["failures"] == [] and len(v["checks"]) == 80
assert all(row["passed"] is True for row in v["checks"])
for group in ("selected_previous_sources", "previous_administrative_bindings"):
    for row in v[group]:
        compare(row["path"], row["identity"], "Explicit verification.json " + group)
assert len(checks) == 73
result = dict(actor="/root", unit="Ising 3.3.3", checked_at_utc=datetime.now(timezone.utc).isoformat(),
              freeze_identities=freeze_identities, checks=checks, direct_bindings=73,
              candidate_resident_files=35, preparation_resident_files=8,
              check_count=77, check_definition="Two handed freeze SHA256 pins, 73 explicitly declared object identities, two exact resident sets.",
              differences=0, candidate_received_for_full_review=True,
              candidate_verdict="Not issued by this root reception", independent_votes_added=0,
              declared_field_policy="Original five-field declarations remain five; final_LF is separately measured and never retroactively declared.",
              received_programs_executed=0, mathematical_programs=0, original_problem="OPEN")
target = O / "candidate-and-preparation-direct-reception.json"
with target.open("x", encoding="utf-8") as f:
    json.dump(result, f, ensure_ascii=False, indent=2)
    f.write("\n")
print(json.dumps(dict(path=str(target), identity=identity(target), checks=77,
                      direct_bindings=73, differences=0)))
