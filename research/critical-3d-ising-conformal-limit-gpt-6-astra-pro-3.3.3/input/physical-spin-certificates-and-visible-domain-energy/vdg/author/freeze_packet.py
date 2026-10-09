from pathlib import Path
import hashlib,json,re,shutil
ROOT=Path(__file__).resolve().parent
BASE=ROOT.parent
def identity(p):
 b=p.read_bytes();return dict(bytes=len(b),LF=b.count(b'\n'),CR=b.count(b'\r'),sha256=hashlib.sha256(b).hexdigest(),git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())
def verify(p,obj):
 d=identity(p)
 for k in ['bytes','LF','CR','sha256','git_blob']:
  if k in obj:assert d[k]==obj[k],(str(p),k)
 return d
assert not (ROOT/'freeze.json').exists()
prep=ROOT/'source-preparation'
verify(prep/'freeze.json',{'sha256':'1c35fa5899d6f898a6f42f9d861b796dd6b154700bc9d94f70700deaace930df'})
pf=json.loads((prep/'freeze.json').read_text())
for obj in pf['objects']:verify(prep/obj['path'],obj)
assert len(list(p for p in prep.rglob('*') if p.is_file()))==len(pf['objects'])+1
sr=json.loads((prep/'source-identities.json').read_text())
for obj in sr['sources']:verify(Path(obj['original']),obj)
late=ROOT/'later-source-adoption';late.mkdir(exist_ok=True)
review=BASE/'physical-spin-experiment-frontier-continuation-review/review-visible-domain-energy-and-source-biased-simulation.md'
verify(review,{'sha256':'b6bb651448a2832cb8515e15c8a7bc012500c6bbee5fc777c4ff2caf120bd6b7','LF':63})
late_freeze=review.parent/'freeze.json'
verify(late_freeze,{'sha256':'fb4b08a48206a0df74009f10a72f2d43ebeef18530d8db7d09d6455001c8d9a5'})
for source,dest in [(review,'PSE-review.md'),(late_freeze,'PSE-review-freeze.json')]:
 assert not (late/dest).exists();shutil.copyfile(source,late/dest)
(late/'adoption.json').write_text(json.dumps({'status':'PSE formal PASS arrived after author preparation; full actual 63 LF review then fresh-read; previous preparation remains unchanged','sources':[dict(original=str(review),copy='PSE-review.md',**identity(review)),dict(original=str(late_freeze),copy='PSE-review-freeze.json',**identity(late_freeze))]},indent=2)+'\n')
primary=[
 {'url':'https://sites.math.northwestern.edu/~auffing/papers/BurtonKeane.pdf','version':'Commun.Math.Phys.121(1989),501-505','scope':'Full PDF parsed renderer0-166; finite energy/Theorem2 at75-88 and proof89-117, following combinatorial argument read. Two screenshot requests returned only textual placeholders: zero visual inspection.','adoption':'Theorem2 only, stationary finite-energy site uniqueness; actual model assumptions proved in candidate.'},
 {'url':'https://arxiv.org/html/2306.06220v2','version':'v2','scope':'Selected actual returned renderer53-117, particularly83-90 model definition and square-lattice numerical scope; search snippets separately navigation only. No figures or full-paper reading.','adoption':'Terminology and scope only; no mathematical premise.'},
 {'url':'https://arxiv.org/html/2511.05748v1','version':'v1 URL, banner2025-11-07/internal date2026-08-24 preserved without repair','scope':'Actual open/find fragments, including34-70,83,90-124,158,173-174,217,247-249,273,280-285; definitions9/12 and numerical-scope text. No full-paper or figure claim.','adoption':'Definition/scope audit only; no theorem about unthinned D.'},
 {'url':'https://arxiv.org/html/2609.01362v1','version':'v1','scope':'Actual selected open/find fragments, notably375-449 and494-550, plus intro/application snippets120-125,205-257 and references. Definition4 and Ising example fully displayed; not the full1406-line paper.','adoption':'Definition/scope audit only; none of the undisplayed proof is inherited.'}
]
caches=[dict(local_cache=str(BASE/'visible-double-spin-geometry-primary-cache'/f'return-{i}.json'),**identity(BASE/'visible-double-spin-geometry-primary-cache'/f'return-{i}.json')) for i in range(1,7)]
(ROOT/'primary-source-audit.json').write_text(json.dumps({'external_full_returns_packaged':False,'calls':7,'search_queries':7,'opens':10,'finds':4,'clicks':1,'screenshot_requests':2,'visual_images_actually_received':0,'initial_navigation_return_saved':False,'sources':primary,'external_caches':caches},ensure_ascii=False,indent=2)+'\n')
main=ROOT/'critical-visible-domains-and-geometric-energy.md';data=main.read_bytes()
assert not any(x<32 and x not in (9,10) for x in data)
assert re.findall(rb'\\tag\{VDG(\d+)\}',data)==[str(i).encode() for i in range(1,9)]
objects=[dict(path=str(p.relative_to(ROOT)),**identity(p)) for p in sorted(ROOT.rglob('*')) if p.is_file()]
freeze={'status':'VDG-v1 author frozen, awaiting independent review; no critical percolation/payment claim','source_preparation_unchanged':14,'source_scope':{'retained_LF':1256,'late_fresh_PSE_review_LF':63,'primary_reading':'exact range ledger; no borrowing reviewer scope'},'execution':{'successful_self_written_uv_metadata_runs':2,'mathematics_programs':0,'received_helper_executions':0,'repo_remote_mutations':0},'objects':objects}
(ROOT/'freeze.json').write_text(json.dumps(freeze,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'files':len(objects)+1,'bound':len(objects),'main':identity(main),'freeze':identity(ROOT/'freeze.json')},indent=2))
