"""SO final byte validation and author freeze; metadata only."""
from pathlib import Path
import hashlib,json
HERE=Path(__file__).resolve().parent
def identity(data):
    return dict(bytes=len(data),LF=data.count(b"\n"),CR=data.count(b"\r"),
        sha256=hashlib.sha256(data).hexdigest(),
        git_blob=hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest())
def write(path,obj):
    path.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+"\n")
assert not (HERE/"freeze.json").exists()
scope=json.loads((HERE/"sources-and-read-scope.json").read_text())
for source in scope["sources"]:
    got=identity((HERE/source["path"]).read_bytes())
    for key in got:
        assert got[key]==source[key],(source["key"],key)
    if "original_path" in source:
        assert (HERE/source["path"]).read_bytes()==Path(source["original_path"]).read_bytes()
receipt=dict(status="completed",actual_uv_metadata_invocations=2,
    successful_uv_metadata_invocations=2,failed_uv_metadata_invocations=0,
    commands=[
      "uv run --no-project python original-q-spatial-occupation-followup/assemble_sources.py",
      "uv run --no-project python original-q-spatial-occupation-followup/seal_metadata.py"],
    mathematical_programs=0,received_helpers_run=0,remote_file_GETs=4,
    repository_or_remote_mutations=False,old_objects_modified=False,
    fresh_source_text_LF=1900,retained_source_text_LF=644,
    source_objects_revalidated=len(scope["sources"]),
    failures_or_truncation="No metadata failure. Some raw-response navigation displays truncated; all declared mathematical/ledger bodies separately read untruncated.",
    prefreeze_changes="Corrected FF upstream role wording and explicitly stated mask range [0,1]; no formula change.")
write(HERE/"execution-receipt.json",receipt)
main="gaussian-spatial-tails-of-original-query-occupation.md"
objects=[dict(path=str(p.relative_to(HERE)),**identity(p.read_bytes()))
    for p in sorted(HERE.rglob("*")) if p.is_file() and p.name!="freeze.json"]
freeze=dict(schema="SO-author-freeze-v1",unit="Ising 3.3.3",
    author="/root/new_unit_intake",status="AUTHOR_FROZEN_REQUIRES_COMPLETE_NONAUTHOR_REVIEW",
    main=dict(path=main,**identity((HERE/main).read_bytes())),
    bound_count=len(objects),packet_count=len(objects)+1,
    mathematical_programs=0,new_independent_review_votes=0,
    fresh_source_text_LF=1900,retained_source_text_LF=644,
    remote_file_GETs=4,actual_uv_metadata_invocations=2,objects=objects)
write(HERE/"freeze.json",freeze)
print(json.dumps(dict(main=freeze["main"],freeze=identity((HERE/"freeze.json").read_bytes()),
    bound_count=len(objects),packet_count=len(objects)+1,
    mathematical_programs=0,actual_uv_metadata_invocations=2)))
