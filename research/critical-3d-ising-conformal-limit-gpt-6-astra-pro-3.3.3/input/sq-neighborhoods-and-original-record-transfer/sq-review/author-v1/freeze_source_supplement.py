from pathlib import Path
import hashlib,json
O=Path('/workspace/scratch/028fc82c1e64/sq-selected-scale-interface-followup/source-supplement')
assert not (O/'freeze.json').exists()
def ident(p):
 b=p.read_bytes();return dict(bytes=len(b),LF=b.count(b'\n'),CR=b.count(b'\r'),sha256=hashlib.sha256(b).hexdigest(),git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())
rows=[]
for name,sha in [('SD','b0354a4e162e9373efef280f10a35c5fbd24708a'),('SD-review','95a45b2d19e1e59ba26402b8b6fd2397b54253e8')]:
 r=json.loads((O/'acquisition'/f'{name}.json').read_text());b=r['structuredContent']['content'].encode();p=O/'sources'/f'{name}.md'
 p.write_bytes(b)
 assert ident(p)['git_blob']==sha==r['structuredContent']['sha']
 rows.append(dict(name=name,url=r['structuredContent']['display_url'],**ident(p),reading='fresh full returned content after original preparation freeze; no mathematical computation'))
(O/'source-identities-and-reading.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(O/'supplement.md').write_text('''# Late old-source supplement: exact SD selector

Ising 3.3.3, transport_review, 2026-10-09 UTC. This supplements, without changing, the already frozen author preparation 72464b644eea372fb4d76c275b67e7409d3685cc816c029e089b310b151591c8. After deriving a prospective SQ/SD proximity argument and reporting that candidate to root, the author obtained and fully read the original SD main and complete review. The prior report is not backdated after this reading. Root supplied only permission to fetch the existing source at its known fixed ref and reported its own filename search had no match; root supplied no new proof step.

Both exact original repository texts were fetched by two successful readonly GitHub fetch_file calls at f5aa2cacc2449ef140ef65afbbece5e847924a1b. Structured full returned content, SHA and URL were retained; local source files are regenerated from that exact field before identity verification, so patch-transport line ending artifacts are not canonical source bytes. Main 358 LF and full review 65 LF were actually read in the complete nontruncated tool display. Both Git blobs match the previously bound SUI/GW ancestors. No new current snapshot or full tree read is claimed. No Forum or external-paper body was requested.

SD9-20 confirms precisely Xi(R)=lambda_(sqrt(2)R), the strict record of log_2Xi(2^j)-eta*j, its fixed start j=0, half-open intervals, exact doubling factor eight, and relative envelope. SD does not identify this set with the H-based SQ list. SD Section 7 gives a scalar increment counterexample to bounded gaps, explicitly not an Ising covariance. The main heat-bath law and its response theorem are context only and are not adopted as current-law statements. No SQ-to-SD fixed-factor proximity theorem was found in these two exact bodies. This is bounded text deduplication, not a repository-wide or literature-wide priority claim.

The complete reading adds 423 fresh LF, 0 retained LF. Two readonly fixed-file GET calls succeeded; 0 failed. One self-written uv metadata program canonicalizes the copied response field, verifies exact blobs, and freezes this supplement; 0 mathematical programs and 0 received helpers. One later local rg also reported an absent original-component-riesz-capacity.md cache; no content read or source verification is credited to that failed path. All older frozen files, repository and remote remain unchanged.
''')
(O/'execution.json').write_text(json.dumps(dict(fixed_file_GET_successes=2,fixed_file_GET_failures=0,self_written_uv_metadata_successes=1,mathematical_programs=0,received_helpers=0,fresh_LF=423),indent=2)+'\n')
objs=[dict(path=str(p.relative_to(O)),**ident(p)) for p in sorted(O.rglob('*')) if p.is_file()]
(O/'freeze.json').write_text(json.dumps(dict(status='late old-source supplement; no review vote',objects=objs),indent=2)+'\n')
print(json.dumps(dict(files=len(objs)+1,bound=len(objs),main=ident(O/'supplement.md'),freeze=ident(O/'freeze.json')),indent=2))
