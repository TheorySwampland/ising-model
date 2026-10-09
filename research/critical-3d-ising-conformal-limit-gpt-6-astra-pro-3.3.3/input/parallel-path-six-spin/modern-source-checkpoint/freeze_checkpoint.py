"""New metadata-only script; no numerical/model computation or received code."""
from pathlib import Path
import hashlib, json
from datetime import datetime, timezone

ROOT=Path(__file__).resolve().parent
BASE=ROOT.parent
CACHE=BASE/"external-primary-cache/inverse-m-modern-literature"
assert not (ROOT/"freeze.json").exists()
def ident(p):
    b=p.read_bytes()
    return dict(bytes=len(b),LF=b.count(b"\n"),CR=b.count(b"\r"),
                sha256=hashlib.sha256(b).hexdigest(),
                git_blob=hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest())
def writej(p,x):
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+"\n")
def copy(p,name):
    dest=ROOT/name
    dest.parent.mkdir(parents=True,exist_ok=True)
    assert not dest.exists()
    dest.write_bytes(p.read_bytes())
    return ident(dest)
old=[
 ("FM","five-spin-mtp2-boundary-followup/source-reading.json","five-spin-mtp2-boundary-followup/freeze.json"),
 ("P5","pairwise-five-spin-inverse-followup/sources-and-reading-scope.json","pairwise-five-spin-inverse-followup/freeze.json"),
 ("PP","parallel-path-ising-inverse-review/author-packet/sources-and-reading-scope.json","parallel-path-ising-inverse-review/author-packet/freeze.json")]
oldrows=[]
for key,p,f in old:
    identity=copy(BASE/p,"old-source-ledgers/"+key+".json")
    freeze=json.loads((BASE/f).read_bytes())
    rel=str((BASE/p).relative_to((BASE/f).parent))
    rows=freeze.get("objects",freeze.get("files",[]))
    if isinstance(rows,dict):rows=[dict(path=k,**v) for k,v in rows.items()]
    match=[r for r in rows if r["path"]==rel]
    assert len(match)==1,(key,rel)
    assert match[0]["sha256"]==identity["sha256"]
    copy(BASE/f,"bindings/"+key+"-freeze.json")
    oldrows.append(dict(id=key,origin=p,**identity,read_scope="Complete source ledger only; no fresh main-text or new proof review",freeze_origin=f))
receipts=[]
for p in sorted(CACHE.glob("*.json")):
    receipts.append(dict(key=p.stem,cache=str(p.relative_to(BASE)),**ident(p),
                         format="JSON web-tool parsed response, not original publisher HTML/PDF bytes",
                         archived_in_packet=False))
assert len(receipts)==11
queries=[
 ("immodernsearch1","system2",[
  'Ising model ferromagnetic zero field covariance "inverse" "M-matrix"',
  'Ising model "inverse susceptibility" "off-diagonal"',
  'Ising covariance matrix inverse nonpositive off diagonal counterexample']),
 ("immodernsearch2","system1",[
  '"Ising" "inverse M-matrix"',
  '"ferromagnetic" "inverse covariance" sign',
  '"Ising" "inverse propagator" inequality Sokal']),
 ("immodernsearch3","system2",[
  '"Ising" "partial correlations" ferromagnetic negative',
  '"Ising" "inverse M" covariance 2024 2025 2026',
  '"Total positivity in structured binary distributions" inverse conjecture',
  '"Sokal" "inverse propagator" ferromagnetic sign conjecture']),
 ("immodernsearch4","system2",[
  '"Positivity in linear Gaussian structural equation models" arxiv',
  '"Ising" "inverse covariance" "counterexample" ferromagnetic',
  '"ferromagnetic Ising" "M-matrix" covariance theorem'])]
writej(ROOT/"search-log.json",dict(query_count=13,calls=[
    dict(receipt=k,engine=e,queries=q) for k,e,q in queries],
    engine_note="One stronger system1 search verifies/fills routine system2 coverage.",
    snippets_not_adopted_as_proof=True,scope="Bounded search, not exhaustive",
    failures=["NSF PDF internal error","Two Euclid routes lacked mathematical text",
              "OpenReview PDF subsequent find requests reached verification wall",
              "One nonexistent local PP followup-directory lookup; used actual frozen review author packet"]))
writej(ROOT/"primary-reading.json",dict(
    whole_primary_read=False,visual_read=False,receipt_format="Parsed tool-response cache hashes, not exact original PDF/HTML hashes",
    sources=[
      dict(id="LUZ-v3",url="https://arxiv.org/html/1905.00516v3",version="1905.00516v3, 26 July 2020",
           adopted_rendered_ranges=[[71,94],[1074,1089]],additional_selected_context=[[1011,1073]],
           version_url="https://arxiv.org/abs/1905.00516",version_metadata_ranges=[[8,32]],
           receipts=["immodernfind1","immodernsearch4","immodernlast"],
           result="Gaussian equivalence and exact zero-field pairwise/MLE scope; no adopted general covariance sign theorem."),
      dict(id="LUZ-AOS2021",url="https://web.math.ku.dk/~lauritzen/papers/AOS2007.pdf",
           version="Author-hosted published AOS 49 (2021), pp.1436-1459",
           adopted_parsed_ranges=[[28,53],[1045,1101]],PDF_pages_zero_based=[0,1,19,20],
           receipts=["immodernlast","immodernpublished"],visual_read=False,
           result="Published introduction and complete §5.3 scope checked; not full-paper audit."),
      dict(id="CY-2026-v1",url="https://arxiv.org/html/2602.21030v1",version="Explicit v1; rendered arXiv header 24 Feb 2026, internal Date 24 Aug 2026, both preserved without inference",
           adopted_rendered_ranges=[[28,43],[609,707]],receipts=["immodernopen1","immodernopen2"],
           result="Matrix-preserver survey scoped; Ising mention only an application pointer, not an Ising covariance membership proof."),
      dict(id="LHUZ-2023-v1",url="https://arxiv.org/html/2305.19884v1",version="2305.19884v1, 31 May 2023",
           adopted_rendered_ranges=[[31,43]],version_url="https://arxiv.org/abs/2305.19884",
           version_metadata_ranges=[[8,27]],receipts=["immodernscope3","immodernlast"],
           result="Gaussian DAG/CIS scope. New journal locator surfaced but journal body not read.",
           unadopted_journal_locator="https://projecteuclid.org/journalArticle/Download?urlId=10.1214/26-EJS2493")
    ],external_cache_receipts=receipts))
writej(ROOT/"execution-and-roles.json",dict(
    reader="foundation_audit",old_source_ledgers=oldrows,
    roles=["IM/P5/PP author","RS reviewer"],root="Task direction only",
    new_candidate_or_root_current_kernel_read=False,new_mathematical_result=False,
    mathematical_programs=0,enumerations=0,received_helpers_executed=0,new_review_votes=0,
    metadata_invocations=1,old_frozen_packets_modified=False,repository_modified=False,remote_mutations=0,
    source_counting="Three full local ledgers plus specifically selected external parse ranges; no whole external paper read.",
    result="No qualifying modern primary universal theorem or true zero-field pairwise counterexample located within this bounded search. Not a nonexistence claim."))
objects=[dict(path=str(p.relative_to(ROOT)),**ident(p)) for p in sorted(ROOT.rglob("*")) if p.is_file()]
writej(ROOT/"freeze.json",dict(schema="inverse-m-modern-literature-checkpoint-v1",
    frozen_at=datetime.now(timezone.utc).isoformat(),status="READ-ONLY CHECKPOINT; ZERO PROOF/REVIEW VOTES",objects=objects))
print(json.dumps(dict(files=len(objects)+1,bound=len(objects),main=ident(ROOT/"checkpoint.md"),
                      freeze=ident(ROOT/"freeze.json"),cache_receipts=len(receipts)),indent=2))
