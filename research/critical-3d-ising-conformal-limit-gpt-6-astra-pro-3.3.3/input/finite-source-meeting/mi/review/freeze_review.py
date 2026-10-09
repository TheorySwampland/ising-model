from pathlib import Path
import hashlib
import json
import shutil

ROOT = Path(__file__).resolve().parent
BASE = ROOT.parent
AUTHOR = BASE/"finite-source-iic-meeting-interface"
PREP = BASE/"gaussian-pair-iic-review/source-preparation"

def info(p, relative=None):
    b=p.read_bytes()
    return {"path":relative or p.name,"bytes":len(b),"LF":b.count(b"\n"),"CR":b.count(b"\r"),
            "sha256":hashlib.sha256(b).hexdigest(),
            "git_blob":hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()}

def check_record(path,item):
    actual=info(path)
    for key,alias in (("bytes","bytes"),("LF","lf"),("CR","cr"),("sha256","sha256"),("git_blob","git_blob")):
        present=key if key in item else alias
        assert present in item, (path,key)
        assert actual[key]==item[present],(path,key,actual[key],item[present])

def preserve(directory,target,expected_freeze,count):
    freeze_path=directory/"freeze.json"
    original_freeze=info(freeze_path)
    assert original_freeze["sha256"]==expected_freeze
    records=json.loads(freeze_path.read_text())["objects"]
    expected=sorted([x["path"] for x in records]+["freeze.json"])
    actual=sorted(p.relative_to(directory).as_posix() for p in directory.rglob("*") if p.is_file())
    assert actual==expected and len(actual)==count
    for item in records:
        check_record(directory/item["path"],item)
    copies=[]
    for relative in actual:
        p,q=directory/relative,target/relative
        q.parent.mkdir(parents=True,exist_ok=True)
        assert not q.exists(),q
        shutil.copyfile(p,q)
        assert p.read_bytes()==q.read_bytes()
        copies.append(info(q,q.relative_to(ROOT).as_posix()))
    return {"origin":str(directory),"original_freeze":original_freeze,"file_count":count,
            "bound_count":count-1,"all_bound_hashes_verified":True,"copy_byte_equality":True,
            "objects":copies}

author=preserve(AUTHOR,ROOT/"author-packet",
 "da033e62512e148abe22d2149dd6d03521d8bf3c37560ca4ed43aab02bf3614f",22)
prep=preserve(PREP,ROOT/"independent-source-preparation",
 "a659d0b3c627f1d6a4b818a861800c7d954b1a6d79d577286d9f7a840abfb7e8",32)
main=info(AUTHOR/"finite-source-meeting-and-iic-window-boundaries.md")
assert (main["bytes"],main["LF"],main["CR"])==(19429,171,0)
assert main["sha256"]=="17d4aec53833e02b97d3309cc14f58adcbd97f8567f7af15fc87acdca7c1ebd2"
shared=[]
for tag in ("CT","CT-review","AR","AR-review","GM","GM-review","BI","BI-review","GWI","GWI-review","OQ","SC-review"):
    a=AUTHOR/"source-preparation/sources"/(tag+".md")
    b=PREP/"sources"/(tag+".md")
    assert a.read_bytes()==b.read_bytes(),tag
    shared.append({"id":tag,"identity":info(a),"exact_independent_prep_match":True})
assert (AUTHOR/"source-preparation/sources/SC.md").read_bytes()==(PREP/"originals/SC-raw-frozen.md").read_bytes()
qvl=AUTHOR/"source-preparation/sources/QVL.md"
assert info(qvl)["sha256"]=="2691a54a647b27c509f655b0e3c7ba09ae4fd132b442549bb5582ef9a3465089"
origin_qvl=BASE/"ising-model/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/regression-sign-and-ising-boundaries/own-lfr-qvl-intake/sources/VQ.md"
assert qvl.read_bytes()==origin_qvl.read_bytes()
scope=json.loads((ROOT/"reading-scope.json").read_text())
assert sum(b-a+1 for row in scope["fresh_before_candidate"] for a,b in row["ranges"])==2583
assert sum(b-a+1 for row in scope["fresh_after_candidate"] for a,b in row["ranges"])==100
assert sum(row["LF"] for row in scope["retained_complete"])==641
source_identities=[]
for phase in ("fresh_before_candidate","fresh_after_candidate","retained_complete"):
    for row in scope[phase]:
        source_identities.append({"id":row["id"],"phase":phase,**info(ROOT/row["file"],row["file"])})
evidence={"operation":"Identity checking, copying and freezing only; no mathematical computation.",
          "verdict":"PASS","mandatory_corrections":0,"all_MI_1_17_and_prose_reviewed":True,
          "request_items":11,"new_review_votes":1,"new_ancestor_votes":0,
          "mathematical_programs":0,"received_helpers_executed":0,
          "final_review_metadata_invocations":1,"author_packet":author,"independent_preparation":prep,
          "shared_source_comparisons":shared,"SC_raw_copy_matches":True,
          "QVL_matches_exact_old_intake_source":True,"source_identities":source_identities,
          "source_fresh_LF":2683,"source_retained_LF":641,"candidate_LF":171,
          "old_packets_modified":False,"repository_or_remote_mutations":False,
          "external_whole_papers_or_images_copied":False}
(ROOT/"identity-verification.json").write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+"\n")
objects=[info(p,p.relative_to(ROOT).as_posix()) for p in sorted(ROOT.rglob("*"))
         if p.is_file() and p!=ROOT/"freeze.json"]
freeze={"schema":"MI-v1-complete-independent-review","reviewer":"foundation_audit",
        "verdict":"PASS","mandatory_corrections":0,
        "new_review_votes":1,"new_ancestor_votes":0,"mathematical_programs":0,
        "received_helpers_executed":0,"metadata_invocations":1,
        "bound_file_count":len(objects),"total_packet_file_count":len(objects)+1,
        "author_originals_unchanged":True,"prior_independent_preparation_unchanged":True,
        "objects":objects}
(ROOT/"freeze.json").write_text(json.dumps(freeze,ensure_ascii=False,indent=2)+"\n")
for record in (author,prep):
    directory=Path(record["origin"])
    assert info(directory/"freeze.json")==record["original_freeze"]
    for item in json.loads((directory/"freeze.json").read_text())["objects"]:
        check_record(directory/item["path"],item)
print(json.dumps({"verdict":"PASS","mandatory_corrections":0,
                  "total_files":len(objects)+1,"bound_files":len(objects),
                  "review":info(ROOT/"review-finite-source-meeting-and-iic-window-boundaries.md"),
                  "freeze":info(ROOT/"freeze.json"),"author_original_files":22,
                  "independent_prep_files":32,"mathematical_programs":0,
                  "received_helpers":0},ensure_ascii=False,indent=2))
