from pathlib import Path
import hashlib,json,datetime
base=Path(__file__).resolve().parent
root=base.parents[2]
def ident(p):
    b=p.read_bytes()
    return dict(bytes=len(b),LF=b.count(b"\n"),CR=b.count(b"\r"),sha256=hashlib.sha256(b).hexdigest(),git_blob=hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest())
def verify(folder,manifest_name,key):
    manifest=folder/manifest_name
    d=json.loads(manifest.read_text())
    checks=[]
    for item in d[key]:
        p=folder/item["path"]
        got=ident(p)
        for k in ("bytes","LF","CR","sha256","git_blob"):
            if k in item and got[k]!=item[k]: raise RuntimeError(str(p)+" "+k)
        checks.append(dict(path=str(p),**got))
    return dict(manifest=str(manifest),identity=ident(manifest),checked_count=len(checks),checks=checks)
review=root/"oct11-source-response-route/ffb-review"
author=root/"oct11-root-continuation/fresh-full-baseline"
checks=[verify(review,"review-freeze.json","bound_files"),verify(author,"candidate-freeze.json","files")]
got=ident(review/"complete-independent-review.md")
if got["sha256"]!="b04d44aa8221ccb994a11131b1c8abe51e82cb7fcdb9cd49d10dad8361eb8c44":raise RuntimeError("review target mismatch")
files=[dict(path=p.name,**ident(p)) for p in (base/"ffb-review-author-acceptance.md",Path(__file__).resolve())]
out=dict(kind="FFB complete review author-side acceptance",at_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),accepting_participant="/root/selected_spin_route",new_independent_votes=0,author_response="accepted exact scope; no objections",fresh_reading={"review_LF":173,"review_execution_roles_LF":61,"author_roles_LF":31},reused_author_main_LF=163,checks=checks,bound_files=files,original_problem="OPEN")
target=base/"acceptance-freeze.json"
if target.exists():raise RuntimeError("Refuse overwrite")
target.write_text(json.dumps(out,indent=2,ensure_ascii=False)+"\n")
print(json.dumps({"verification_counts":[c["checked_count"] for c in checks],"bound":files,"freeze":ident(target)},ensure_ascii=False))
