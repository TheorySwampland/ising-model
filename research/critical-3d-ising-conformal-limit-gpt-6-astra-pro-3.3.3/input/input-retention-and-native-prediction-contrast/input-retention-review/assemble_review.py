"""Self-written review metadata. No mathematics or received program is executed."""
from pathlib import Path
import hashlib, json, shutil, sys
B=Path("/workspace/scratch/028fc82c1e64")
D=Path(__file__).resolve().parent
def ident(p):
    b=p.read_bytes()
    return dict(bytes=len(b),LF=b.count(b"\n"),CR=b.count(b"\r"),
                sha256=hashlib.sha256(b).hexdigest(),
                git_blob=hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest())
def dump(p,o): p.write_text(json.dumps(o,ensure_ascii=False,indent=2)+"\n")
def verify(p,n,sha):
    f=p/"freeze.json"; assert ident(f)["sha256"]==sha
    d=json.loads(f.read_text())
    rows=d["objects"] if "objects" in d else d["files"]
    expected={r["path"] for r in rows}|{"freeze.json"}
    assert {str(q.relative_to(p)) for q in p.rglob("*") if q.is_file()}==expected
    assert len(expected)==n
    for r in rows:
        actual=ident(p/r["path"])
        for k in ("bytes","LF","CR","sha256","git_blob"):
            assert actual[k]==r[k],(p,r["path"],k)
    return {rel:ident(p/rel) for rel in sorted(expected)}
spec=[
("author-snapshot",B/"input-scale-retained-mask-followup",31,"464274cd9768740ef49b1f15c755379d0bc75f9b040f35ffbe54ab34ca873254"),
("independent-source-preparation",B/"input-retained-mark-review/source-preparation",47,"bcf352fdf993c50ef5e55a664c2577269d65e74e3ca86c81c594f59efbb25dfd")]
extras=[
("LH.md","7f5aa4cad7514247a639e9a115b52d815f6116ecf4bdfe5e6b74196db0f8e0b2"),
("LH-review-v2.md","223bef74362fefc7bc02c81c5b911936c15eaf7d3ad009018fddff90da1434d7"),
("SP.md","b9022b9495f303ae29723f05b786a289a2e71f83c9c8601c136f0eef0bc9c0d9"),
("SP-review.md","3c762ed43d1efee6b93876aec5909fa616685676751ddf94aeb5e0039e157960"),
("CD.md","d4e9ebfbd482d8fae981d06dffa63c232d0d6ea79257bd75b6c8eecc2cabeb2b"),
("CD-review.md","14dd723f66f377314198832bf790e8863d5f4736ae00028310367074c6446c11")]
extra_base=B/"native-prediction-frontier-followup/source-preparation/sources"
if sys.argv[1]=="initial":
    assert not (D/"initial-identity-check.json").exists()
    checks=[]
    for target,origin,n,sha in spec:
        inventory=verify(origin,n,sha)
        shutil.copytree(origin,D/target)
        assert verify(D/target,n,sha)==inventory
        checks.append(dict(origin=str(origin),copy=target,files=n,inventory=inventory))
    (D/"supplemental-old-sources").mkdir()
    er=[]
    for name,sha in extras:
        p=extra_base/name
        assert ident(p)["sha256"]==sha
        shutil.copyfile(p,D/"supplemental-old-sources"/name)
        er.append(dict(path="supplemental-old-sources/"+name,origin=str(p),**ident(p)))
    dump(D/"initial-identity-check.json",dict(
        phase="after first complete candidate read; before final review verdict/freeze",
        candidate_main=ident(spec[0][1]/"original-input-retention-on-sq-corridors.md"),
        checks=checks,supplemental_sources=er,all_exact=True,
        received_helpers_executed=0,mathematical_programs=0))
    print(json.dumps(dict(author_files=31,independent_preparation_files=47,supplemental_sources=6,
                         initial_check=ident(D/"initial-identity-check.json"))))
elif sys.argv[1]=="final":
    assert not (D/"freeze.json").exists()
    first=json.loads((D/"initial-identity-check.json").read_text())
    for (target,origin,n,sha),old in zip(spec,first["checks"]):
        assert verify(origin,n,sha)==old["inventory"]
        assert verify(D/target,n,sha)==old["inventory"]
    for row in first["supplemental_sources"]:
        assert ident(Path(row["origin"]))=={k:row[k] for k in ("bytes","LF","CR","sha256","git_blob")}
        assert ident(D/row["path"])==ident(Path(row["origin"]))
    source_matches=0
    for p in (spec[0][1]/"source-preparation/sources").glob("*.md"):
        assert ident(p)==ident(spec[1][1]/"sources"/p.name),p.name
        source_matches+=1
    assert source_matches==14
    dump(D/"final-identity-check.json",dict(
        author_files_unchanged=31,independent_preparation_files_unchanged=47,
        supplemental_sources_unchanged=6,all_exact=True,
        author_sources_matched_independent_preparation=source_matches,
        reviewer_supplied_author_corrections=0,mandatory_findings=0,outstanding_findings=0,
        original_goal="OPEN",mathematical_programs=0,received_helpers=0,
        self_written_uv_metadata_successes=2,self_written_uv_metadata_failures=0))
    rows=[dict(path=str(p.relative_to(D)),**ident(p)) for p in sorted(D.rglob("*")) if p.is_file()]
    dump(D/"freeze.json",dict(status="COMPLETE_NONAUTHOR_REVIEW_PASS_FOR_UNCHANGED_IRM_V1",
         objects=rows,bound_count=len(rows),total_files=len(rows)+1,
         mandatory_findings=0,outstanding_findings=0,new_IRM_review_votes=1,new_ancestor_votes=0))
    for r in rows:
        assert ident(D/r["path"])=={k:r[k] for k in ("bytes","LF","CR","sha256","git_blob")}
    print(json.dumps(dict(files=len(rows)+1,bound=len(rows),
        review=ident(D/"review-original-input-retention-on-sq-corridors.md"),
        freeze=ident(D/"freeze.json"))))
else:
    raise ValueError("initial or final required")
