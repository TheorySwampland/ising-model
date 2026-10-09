"""Reviewer-owned identity/copy metadata only; no mathematical calculation."""
from pathlib import Path
import hashlib
import json

ROOT = Path("/workspace/scratch/028fc82c1e64")
OUT = ROOT / "mtp2-inverse-m-review"
AUTHOR = ROOT / "five-spin-mtp2-boundary-followup"
PREP = OUT / "source-preparation"
assert not (OUT / "freeze.json").exists()
assert not (OUT / "author-packet").exists()

def identity(data):
    return dict(bytes=len(data), LF=data.count(b"\n"), CR=data.count(b"\r"),
                sha256=hashlib.sha256(data).hexdigest(),
                git_blob=hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest())

def save(path, obj):
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")

def verify_bound(base, expected):
    raw = (base/"freeze.json").read_bytes()
    assert identity(raw)["sha256"] == expected
    f = json.loads(raw)
    for row in f["objects"]:
        actual = identity((base/row["path"]).read_bytes())
        for key in ("sha256", "git_blob", "bytes"):
            assert actual[key] == row[key], (base, row["path"], key)
        for key in ("LF", "CR"):
            if key in row:
                assert actual[key] == row[key]
            elif key.lower() in row:
                assert actual[key] == row[key.lower()]
    return f

af = verify_bound(AUTHOR, "6d4070d85534341b917105d1c4bc406a330743b3f43078e9b812874abc51f949")
pf = verify_bound(PREP, "4cc19c6ebc36eb6e8d78ebb69f6d98cf49550f3ce1292cd0e18da29285c75608")
original_files = sorted(p for p in AUTHOR.rglob("*") if p.is_file())
assert len(original_files) == len(af["objects"])+1 == 16
copies = []
for path in original_files:
    rel = path.relative_to(AUTHOR)
    target = OUT/"author-packet"/rel
    data = path.read_bytes()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(data)
    assert target.read_bytes() == path.read_bytes()
    copies.append({"path":str(rel), **identity(data)})
origins = []
for row in json.loads((AUTHOR/"source-identities.json").read_bytes())["objects"]:
    source = (ROOT/row["origin"]).read_bytes()
    copy = (AUTHOR/row["path"]).read_bytes()
    assert source == copy
    assert identity(source)["sha256"] == row["sha256"]
    origins.append({"path":row["path"], "origin":row["origin"], **identity(source)})
save(OUT/"identity-evidence.json", {
    "author_bound_objects_verified":len(af["objects"]),
    "author_packet_files_copied":len(copies), "author_copies":copies,
    "independent_preparation_bound_objects_verified":len(pf["objects"]),
    "independent_preparation_packet_files":len(pf["objects"])+1,
    "source_origins_byte_equal":origins,
    "original_author_and_preparation_objects_unchanged":True,
    "verification_scope":"Local exact bytes and selected source origins, no remote acquisition or historical replay."
})
save(OUT/"review-reading.json", {
    "candidate":{"path":"author-packet/five-spin-mtp2-and-ising-boundary.md","full_LF":174,"equations":"FM1–15","all_prose_read":True},
    "request_full_LF":15,
    "fresh_complete_sources":[
        {"path":"author-packet/sources/IM.md","LF":116,"scope":"Full reading; only FM-adopted Schur and <=4 mechanisms reconstructed, no full IM independent vote"},
        {"path":"author-packet/sources/IM-source-preparation.md","LF":27,"scope":"Source and role ledger, full"},
        {"path":"author-packet/sources/RS.md","LF":113,"scope":"Full route/context reading, no RS review vote"},
        {"path":"author-packet/sources/RS-review.md","LF":95,"scope":"Full existing review read; no inherited verdict for FM"}],
    "fresh_complete_source_LF":351,
    "primary":"Retained exactly as independent source-preparation/primary-reading.json, five selected primary readings; no new full-paper claim.",
    "administrative_read":"Author request, contribution/execution ledgers, source-reading/source-identities, freeze; received prepare_and_freeze.py90LF read statically, never executed.",
    "candidate_exposure_after_preparation_freeze":True,
    "no_new_proof_contribution_before_or_during_review":True,
    "new_FM_review_votes":1,"new_ancestor_review_votes":0
})
save(OUT/"execution.json", {
    "mathematical_programs":0,"symbolic_or_numeric_tests":0,"finite_state_enumerations":0,
    "received_helpers_executed":0,"self_written_uv_metadata_invocations":1,
    "manual_math":"All FM1–15, two-orbit weights, Schur residual, exact rational U4, independent-noise and monotonicity checks are analytic.",
    "metadata_only":"Hashes, byte copies, source bindings, line counts, evidence/manifest serialization.",
    "author_corrections_requested":0,"repository_mutations":0,"remote_mutations":0
})
verify_bound(AUTHOR, "6d4070d85534341b917105d1c4bc406a330743b3f43078e9b812874abc51f949")
verify_bound(PREP, "4cc19c6ebc36eb6e8d78ebb69f6d98cf49550f3ce1292cd0e18da29285c75608")
objects = [{"path":str(p.relative_to(OUT)), **identity(p.read_bytes())}
           for p in sorted(OUT.rglob("*")) if p.is_file()]
save(OUT/"freeze.json", {
    "unit":"Ising 3.3.3","candidate":"FM-v1","reviewer":"/root/transport_review",
    "verdict":"PASS","mandatory_corrections":0,
    "main":"review-five-spin-mtp2-and-ising-boundary.md",
    "mathematical_programs":0,"received_helpers_executed":0,
    "new_review_votes":1,"new_ancestor_review_votes":0,
    "bound_count":len(objects),"packet_count":len(objects)+1,"objects":objects
})
print(json.dumps({
    "main":identity((OUT/"review-five-spin-mtp2-and-ising-boundary.md").read_bytes()),
    "freeze":identity((OUT/"freeze.json").read_bytes()),
    "bound_count":len(objects),"packet_count":len(objects)+1,
    "author_originals_preserved":len(copies),"prep_originals_preserved":len(pf["objects"])+1,
    "source_origins_verified":len(origins)}, indent=2))
