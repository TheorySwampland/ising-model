"""Author-written final metadata freeze; not a mathematical checker."""
from pathlib import Path
import json,hashlib
P=Path(__file__).resolve().parent
def ident(b):
    return dict(bytes=len(b),LF=b.count(b"\n"),CR=b.count(b"\r"),
                sha256=hashlib.sha256(b).hexdigest(),
                git_blob=hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest())
def writej(p,o):
    p.write_text(json.dumps(o,ensure_ascii=False,indent=2)+"\n")
assert not (P/"freeze.json").exists(),"Never rewrite a frozen packet"
scope=json.loads((P/"source-identities-and-reading.json").read_bytes())
for row in scope["sources"]:
    got=ident((P/row["path"]).read_bytes())
    assert all(got[k]==row[k] for k in got),row["path"]
    orig=row["original_path"]
    if orig.startswith("/"):
        assert (P/row["path"]).read_bytes()==Path(orig).read_bytes(),orig
for row in json.loads((P/"own110-intake/canonical-raw-mapping.json").read_bytes()):
    raw=(P/row["raw"]).read_bytes()
    got=ident(raw)
    assert all(got[k]==row[k] for k in got)
    lines=(P/row["canonical"]).read_bytes().splitlines(keepends=True)
    assert b"".join(lines[:2]+lines[4:])==raw
main="proper-q-root-mass-second-moment.md"
text=(P/main).read_text()
assert all(("\\tag{RM"+str(i)+"}") in text for i in range(1,25))
assert ident((P/main).read_bytes())["CR"]==0
execution=json.loads((P/"metadata-execution.json").read_bytes())
assert execution["metadata_successful_invocations"]==1
execution["metadata_successful_invocations"]=2
execution["commands"].append("uv run --no-project python proper-q-root-moment-followup/freeze-metadata.py")
execution["final_scope_validation"]={"sources":19,"canonical_raw_maps":2,"old_source_copies_unchanged":True}
writej(P/"metadata-execution.json",execution)
objects=[dict(path=str(f.relative_to(P)),**ident(f.read_bytes()))
         for f in sorted(P.rglob("*")) if f.is_file() and f.name!="freeze.json"]
freeze=dict(schema="RM-author-freeze-v1",unit="Ising 3.3.3",
    author="/root/new_unit_intake",status="AUTHOR_FROZEN_REQUIRES_COMPLETE_NONAUTHOR_REVIEW",
    main=dict(path=main,**ident((P/main).read_bytes())),
    bound_count=len(objects),packet_count=len(objects)+1,
    source_count=19,fresh_source_LF=1472,retained_disjoint_source_LF=1695,
    primary_selected_web_lines=58,mathematical_programs=0,
    metadata_successful_invocations=2,metadata_failures=0,
    independent_review_votes=0,repository_remote_mutations=False,
    objects=objects)
writej(P/"freeze.json",freeze)
print(json.dumps(dict(status="author frozen",main=freeze["main"],
                     freeze=ident((P/"freeze.json").read_bytes()),
                     bound_count=len(objects),packet_count=len(objects)+1,
                     mathematical_programs=0,metadata_successful_invocations=2)))
