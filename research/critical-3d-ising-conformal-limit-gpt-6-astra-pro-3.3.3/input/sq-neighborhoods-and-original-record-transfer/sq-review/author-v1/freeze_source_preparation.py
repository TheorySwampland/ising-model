from pathlib import Path
import hashlib, json, shutil

ROOT=Path('/workspace/scratch/028fc82c1e64')
OUT=ROOT/'sq-selected-scale-interface-followup/source-preparation'
assert not OUT.exists()
OUT.mkdir(parents=True)
(OUT/'sources').mkdir(); (OUT/'bindings').mkdir()
def ident(p):
 b=p.read_bytes()
 return dict(bytes=len(b),LF=b.count(b'\n'),CR=b.count(b'\r'),sha256=hashlib.sha256(b).hexdigest(),git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())
rows=[
('SNC-v2','selected-scale-native-capture-frontier-v2/selected-initial-excess-and-original-late-cost.md',[[1,177]],[]),
('SNC-review','selected-scale-native-capture-continuation-review/review-selected-initial-excess-and-original-late-cost.md',[[1,79]],[]),
('SIE','selected-scale-native-capture-frontier/source-preparation/sources/SIE.md',[[1,499]],[]),
('SIE-review','selected-scale-native-capture-frontier/source-preparation/sources/SIE-review.md',[[1,188]],[]),
('SUI','selected-scale-native-capture-frontier/concurrent-SUI/initial-gaussian-likelihood-moments-on-positive-density-scales.md',[[1,252]],[]),
('SUI-review','selected-scale-native-capture-frontier/concurrent-SUI/review-initial-gaussian-likelihood-moments-on-positive-density-scales.md',[[1,107]],[]),
('PRF-v2','whole-defect-pinned-remainder-followup-v2/same-sq-pinned-remainder-and-relative-source-flux.md',[[1,153]],[]),
('PRF-review','whole-defect-pinned-remainder-continuation-review/review-same-sq-pinned-remainder-and-relative-source-flux.md',[[1,67]],[]),
('GHSC','whole-defect-pinned-remainder-followup/source-preparation/sources/GHSC.md',[[1,250]],[[251,586]]),
('GHSC-review','whole-defect-pinned-remainder-followup/source-preparation/sources/GHSC-review.md',[],[[1,115]]),
('SMC','whole-defect-pinned-remainder-followup/source-supplement/sources/SMC.md',[[1,180]],[[181,315]]),
('SMC-review','whole-defect-pinned-remainder-followup/source-supplement/sources/SMC-review.md',[],[[1,241]]),
('GW','whole-defect-pinned-remainder-followup/source-preparation/sources/GW.md',[[1,520],[650,1018]],[]),
('GW-review','whole-defect-pinned-remainder-followup/source-preparation/sources/GW-review.md',[[1,189]],[]),
]
ledger=[]
for name,src,fresh,retained in rows:
 p=ROOT/src; dst=OUT/'sources'/f'{name}.md'; shutil.copyfile(p,dst)
 assert dst.read_bytes()==p.read_bytes()
 ledger.append(dict(name=name,origin=str(p),copy=str(dst.relative_to(OUT)),**ident(p),fresh_ranges=fresh,retained_disjoint_ranges=retained))
bindings=[
('SNC-author-freeze','selected-scale-native-capture-frontier-v2/freeze.json'),
('SNC-review-freeze','selected-scale-native-capture-continuation-review/freeze.json'),
('SIE-binding','selected-scale-native-capture-frontier/source-preparation/bindings/SIE.json'),
('SUI-identities','selected-scale-native-capture-frontier/concurrent-SUI/identities.json'),
('SUI-tree','selected-scale-native-capture-frontier/concurrent-SUI/tree-binding.json'),
('PRF-v2-freeze','whole-defect-pinned-remainder-followup-v2/freeze.json'),
('PRF-review-freeze','whole-defect-pinned-remainder-continuation-review/freeze.json'),
('PRF-prep-freeze','whole-defect-pinned-remainder-followup/source-preparation/freeze.json'),
('PRF-supplement-freeze','whole-defect-pinned-remainder-followup/source-supplement/freeze.json')]
for name,src in bindings:
 p=ROOT/src; dst=OUT/'bindings'/f'{name}.json'; shutil.copyfile(p,dst)
 ledger.append(dict(name=name,origin=str(p),copy=str(dst.relative_to(OUT)),**ident(p),reading='identity fields only; copying is not ancestor reading'))
def count(rs): return sum(b-a+1 for a,b in rs)
fresh=sum(count(x.get('fresh_ranges',[])) for x in ledger)
retained=sum(count(x.get('retained_disjoint_ranges',[])) for x in ledger)
(OUT/'source-identities-and-reading.json').write_text(json.dumps(dict(sources=ledger,fresh_LF=fresh,retained_disjoint_LF=retained),ensure_ascii=False,indent=2)+'\n')
(OUT/'preparation.md').write_text('''# Original SQ and selected-scale interface: author old-source preparation

Ising 3.3.3. Prepared by transport_review on 2026-10-09 UTC before writing a new candidate. Root supplied the research question and restrictions, no formula or proof step. This is author preparation, not an independent review or a new mathematical result. The original goal remains OPEN.

The proposed comparison retains the critical free nearest-neighbor state, complete Gaussian w_R, original V_R, delta_R=(3V_R^2-E X_R^4)/(2V_R^2), and the actual ordered priors and same-policy current experiments. SNC-v2 is the only SNC mathematical version adopted. Its stopped likelihood is R_(k wedge nu); the obsolete all-index wording in v1 is not restored. SIE and SUI have publication banners and historical pending-status prose; their exact current sources and final reviews are separately bound. PRF-v2 is the one-byte display correction accepted by the same complete review, not a second result.

## Actual reading

The fourteen copied old mathematical texts have exact byte identities and explicit fresh/disjoint-retained ranges in source-identities-and-reading.json. Fresh full reading covers SNC-v2/main and review, SIE/main and review, SUI/main and review, and PRF-v2/main and review. Fresh selected rereading covers GHSC1-250 and SMC1-180; their remaining bodies and complete reviews were genuinely read previously and remain retained, not fresh. GW fresh coverage is LF1-520 and LF650-1018, with its complete 189-LF review fresh. GW521-649 is not adopted or claimed read here; it is the intervening cubic-posterior application, unnecessary to the present scalar-scale comparison. Initial GW650-920 and final GW920-1018 overlap once, counted only once. Source banners are included in literal LF counts.

The source inputs are SNC6-17 (selected original completed cost, not positive native capture), SIE24-26 and SUI2 (the exact E_(1/2) strict-record selector and relative susceptibility envelope), SMC1/6-9 (the unchanged H-based SQ quasirecord list, local 3/2 bound, and full-source normalization), GHSC5-9 and PRF7-9 (source comparison and the uniform logarithmic defect derivative), GW4/4a-c/7/14-20 (all-real dilation/gap comparisons), and GW21-30 (a precisely delimited non-Ising scalar obstruction). The GHSC source norm is substantially stronger than the positive-transform assumptions alone; GW's artificial example must not be claimed to test extra hypotheses without checking them. SUI explicitly distinguishes its no-H exponent 5/2 from earlier H exponent 3/2. The old conditional H mechanism is not newly claimed.

The exact original SQ definition in SMC is (n+1)^(3/2)G(ne_1)>=eta together with a fixed C_rec past-amplitude envelope, at R=floor(n/16). It is not the SD record selector. E_(1/2) is the union of half-open dyadic intervals whose log_2 Xi(2^j)-j/2 is a strict past record, Xi(R)=lambda_(sqrt(2)R). Positive logarithmic density supplies no arbitrary-family intersection. No arbitrary collapse family is assumed to be an SQ family. Any later change of radius must have its explicit factor, defect comparison, and new experiment law stated.

## Roles and boundary

This author wrote PRF and reviewed SNC; those are existing roles, not a fresh audit of ancestors. Earlier GN/physical-spin and current/IIC results are not new premises. Root's present role is problem coordination only. SRP and any other unpublished candidate are intentionally unopened and unused. Descendant references to SD/IM/CT do not become fresh readings of those original bodies or primary papers. No broad priority claim is made.

This preparation authorizes bounded analytic investigation only. It does not assert a new transfer theorem, a scale-uniform deficit floor, intersection of arbitrary collapse families, or a solution to the original problem. No mathematical program, numerical scan, received helper, remote request, or external primary was used. One self-written uv metadata program copies immutable local bytes and records identities. The preliminary rg request for the not-yet-created new directory reported a missing path; this is navigation, not a successful source identity check or a mathematical execution. Existing repository, source packets, and remote state are unchanged.
''')
(OUT/'execution.json').write_text(json.dumps(dict(mathematical_programs=0,received_helpers=0,remote_requests=0,external_primary=0,self_written_uv_metadata_successes=1,self_written_uv_metadata_failures=0,navigation='One rg missing-new-directory diagnostic; existing sources located and read successfully.',fresh_LF=fresh,retained_disjoint_LF=retained),indent=2)+'\n')
objects=[dict(path=str(p.relative_to(OUT)),**ident(p)) for p in sorted(OUT.rglob('*')) if p.is_file()]
(OUT/'freeze.json').write_text(json.dumps(dict(status='author old-source preparation; no review vote',objects=objects),indent=2)+'\n')
print(json.dumps(dict(files=len(objects)+1,bound=len(objects),fresh_LF=fresh,retained_disjoint_LF=retained,main=ident(OUT/'preparation.md'),freeze=ident(OUT/'freeze.json')),indent=2))
