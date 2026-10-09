from pathlib import Path
import hashlib,json
O=Path("/workspace/scratch/028fc82c1e64/own127-proper-q-overlap-intake")
def ident(p):
 b=p.read_bytes()
 return dict(bytes=len(b),LF=b.count(b"\n"),CR=b.count(b"\r"),sha256=hashlib.sha256(b).hexdigest(),git_blob=hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest())
binding=json.loads((O/"source-bindings.json").read_text())
for e in binding["sources"]:
 assert ident(O/e["local"])==e["identity"]
source=json.loads((O/"sources/source-identities.json").read_text())
main=(O/"sources/main.md").read_bytes()
native=(O/"sources/author-main.md").read_bytes()
prefix=source["canonical_maps"][0]["prefix_exact"].encode()
assert main==prefix+native and len(prefix)==350 and prefix.count(b"\n")==2
for entry,name in zip(source["frozen_objects"],["author-main.md","author-metadata.json","review.md","review-metadata.json"]):
 actual=ident(O/"sources"/name)
 assert actual["git_blob"]==entry["blob_sha"]
 for key in ("bytes","LF","sha256"): assert actual[key]==entry[key]
execution=dict(new_full_math_reviews=0,new_ancestor_reviews=0,math_programs=0,received_helpers=0,remote_mutations=0,repository_mutations=0,old_packet_mutations=0,fixed_GET_successes=9,fixed_GET_failures=0,new_whole_tree_GETs=0,new_primary_calls=0,self_written_uv_metadata_runs=2,main_review_report_full_LF=442,additional_complete_card_LF=122,metadata_scope="Selected fields exactly listed in intake.md; remaining fields identity-only",initial_text_transcription="Four apply_patch copies initially added one LF; exact response bytes restored before freeze and initial identities retained.",semantic_output_truncations=0)
(O/"execution.json").write_text(json.dumps(execution,indent=2)+"\n")
objects=[dict(path=p.relative_to(O).as_posix(),**ident(p)) for p in sorted(O.rglob("*")) if p.is_file()]
assert not (O/"freeze.json").exists()
(O/"freeze.json").write_text(json.dumps(dict(status="Bounded complete source intake; no new review vote",ref=binding["head"],tree=binding["tree"],new_reviews=0,objects=objects),indent=2)+"\n")
for e in objects: assert ident(O/e["path"])=={k:e[k] for k in ident(O/e["path"])}
print(json.dumps(dict(files=len(objects)+1,bound=len(objects),main=ident(O/"intake.md"),freeze=ident(O/"freeze.json")),indent=2))
