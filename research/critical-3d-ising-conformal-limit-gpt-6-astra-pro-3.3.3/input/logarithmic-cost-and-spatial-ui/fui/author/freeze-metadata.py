"""FUI author freeze metadata only. Never execute inside a frozen packet."""
from pathlib import Path
import json,hashlib
P=Path(__file__).resolve().parent
def ident(b):
    return dict(bytes=len(b),LF=b.count(b"\n"),CR=b.count(b"\r"),
                sha256=hashlib.sha256(b).hexdigest(),
                git_blob=hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest())
def writej(path,obj):
    path.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+"\n")
assert not (P/"freeze.json").exists(),"Never rewrite frozen packet"
prep=P/"source-preparation"
pf=json.loads((prep/"freeze.json").read_bytes())
assert ident((prep/"freeze.json").read_bytes())["sha256"]=="4aef74ebf55d96dace77a82ed547c843d215b65fba5d217a02d4ec2ff53db5a6"
for row in pf["objects"]:
    got=ident((prep/row["path"]).read_bytes())
    assert all(got[k]==row[k] for k in got),row["path"]
manifest=json.loads((prep/"source-identities-and-reading.json").read_bytes())
for row in manifest["sources"]:
    assert (prep/row["path"]).read_bytes()==Path(row["original_path"]).read_bytes()
main="full-target-predictor-fourth-moment-budget.md"
body=(P/main).read_text()
assert all(("\\tag{FUI"+str(i)+"}") in body for i in range(1,17))
assert ident((P/main).read_bytes())["CR"]==0
writej(P/"metadata-execution.json",dict(
    mathematical_programs=0,received_helpers_executed=0,
    metadata_successful_invocations=2,metadata_failed_invocations=0,
    commands=[
      "uv run --no-project python full-target-linear-ui-followup/source-preparation/prepare-metadata.py",
      "uv run --no-project python full-target-linear-ui-followup/freeze-metadata.py"],
    source_preparation_all_13_files_unchanged=True,
    old_source_copies_equal=True,repository_remote_mutations=False))
objects=[dict(path=str(f.relative_to(P)),**ident(f.read_bytes()))
         for f in sorted(P.rglob("*")) if f.is_file() and str(f.relative_to(P))!="freeze.json"]
freeze=dict(schema="FUI-author-freeze-v1",unit="Ising 3.3.3",
    author="/root/new_unit_intake",status="AUTHOR_FROZEN_REQUIRES_COMPLETE_NONAUTHOR_REVIEW",
    main=dict(path=main,**ident((P/main).read_bytes())),
    source_preparation_freeze_sha256=ident((prep/"freeze.json").read_bytes())["sha256"],
    bound_count=len(objects),packet_count=len(objects)+1,
    mathematical_programs=0,metadata_successful_invocations=2,
    new_independent_review_votes=0,objects=objects)
writej(P/"freeze.json",freeze)
print(json.dumps(dict(main=freeze["main"],freeze=ident((P/"freeze.json").read_bytes()),
                     packet_count=len(objects)+1,bound_count=len(objects),
                     mathematical_programs=0)))
