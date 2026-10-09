"""Self-written metadata only; no mathematical computation or downloaded helper."""
from pathlib import Path
import hashlib,json,datetime
p=Path(__file__).resolve().parent
assert not (p/"freeze.json").exists()
def identity(b):
 return {"bytes":len(b),"LF":b.count(b"\n"),"CR":b.count(b"\r"),"sha256":hashlib.sha256(b).hexdigest(),"git_blob":hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()}
rows=[{"path":str(q.relative_to(p)),**identity(q.read_bytes())} for q in sorted(p.rglob("*")) if q.is_file()]
o={"schema":"bounded-primary-literature-intake-v1","created_utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),"status":"READ_ONLY_SELECTED_SOURCE_INTAKE_NOT_A_MATHEMATICAL_REVIEW","mathematical_programs":0,"new_review_votes":0,"received_helpers_executed":0,"self_written_metadata_successes":1,"failed_JS_write_calls":1,"failed_call_created_files":False,"search_queries":18,"objects":rows,"bound_count":len(rows),"packet_count":len(rows)+1}
(p/"freeze.json").write_text(json.dumps(o,ensure_ascii=False,indent=2)+"\n")
print(json.dumps({"memo":identity((p/"memo.md").read_bytes()),"freeze":identity((p/"freeze.json").read_bytes()),"packet_count":len(rows)+1},indent=2))
