from pathlib import Path
import hashlib,json
root=Path(__file__).resolve().parent
workspace=root.parent
def identity(p):
    b=p.read_bytes()
    return {"bytes":len(b),"LF":b.count(b"\n"),"CR":b.count(b"\r"),"sha256":hashlib.sha256(b).hexdigest(),"git_blob":hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()}
def verify(original,copy,expected_freeze,count):
    f=original/"freeze.json"
    assert identity(f)["sha256"]==expected_freeze
    data=json.loads(f.read_text())
    objects=data["objects"]
    expected={x["path"] for x in objects}|{"freeze.json"}
    actual={str(p.relative_to(original)) for p in original.rglob("*") if p.is_file()}
    assert expected==actual and len(actual)==count
    for row in objects:
        got=identity(original/row["path"])
        for k in ("bytes","LF","CR","sha256","git_blob"):
            assert got[k]==row[k],(row["path"],k)
    copied={str(p.relative_to(copy)) for p in copy.rglob("*") if p.is_file()}
    assert copied==actual
    for path in actual:
        assert (original/path).read_bytes()==(copy/path).read_bytes(),path
    return {"original":str(original),"copy":str(copy.relative_to(root)),"files":count,"bound":len(objects),"freeze":identity(f),"all_unchanged":True}
author=verify(workspace/"pairwise-five-spin-inverse-followup",root/"author-packet","0b14d0de65f0ad79759c2d71179b804b3d2330b016b9546d2696e63564af24ad",22)
prep=verify(workspace/"finite-ising-sign-review/source-preparation",root/"pre-candidate-source-preparation","55bbc8c4d770d8b47395f266ca98eea635ceac743f18bcbbac9bc8ba1289b8ef",19)
objects=[{"path":str(p.relative_to(root)),**identity(p)} for p in sorted(root.rglob("*")) if p.is_file() and p!=root/"freeze.json"]
freeze={"schema":"complete-nonauthor-p5-review-v1","verdict":"PASS; zero mandatory corrections","reviewer":"new_unit_intake","date_utc":"2026-10-09","main":"review-five-vertex-pairwise-ising-inverse-m.md","packet_count":len(objects)+1,"bound_count":len(objects),"new_P5_review_votes":1,"ancestor_new_review_votes":0,"mathematical_programs":0,"received_helpers_executed":0,"reviewer_metadata_invocations":2,"original_packets":[author,prep],"objects":objects}
(root/"freeze.json").write_text(json.dumps(freeze,ensure_ascii=False,indent=2)+"\n")
for row in objects:
    assert identity(root/row["path"])=={k:v for k,v in row.items() if k!="path"}
print(json.dumps({"packet_count":len(objects)+1,"bound_count":len(objects),"main":identity(root/freeze["main"]),"freeze":identity(root/"freeze.json"),"original_author_unchanged":True,"original_preparation_unchanged":True,"mathematical_programs":0,"metadata_invocations":2},ensure_ascii=False,indent=2))

