from pathlib import Path
import hashlib,json,shutil
R=Path('/workspace/scratch/028fc82c1e64')
O=R/'minimal-source-hit-native-information-followup/source-preparation'
assert not O.exists();(O/'sources').mkdir(parents=True);(O/'bindings').mkdir()
def ident(p):
 b=p.read_bytes();return dict(bytes=len(b),LF=b.count(b'\n'),CR=b.count(b'\r'),sha256=hashlib.sha256(b).hexdigest(),git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())
srcs=[
('LH','late-source-hit-frontier-followup/minimal-source-hit-lift-of-the-original-late-chi.md',[[1,209]],[]),
('LH-review-v2','late-source-hit-frontier-continuation-review-v2/review-minimal-source-hit-lift-of-the-original-late-chi.md',[[1,83]],[]),
('NPF','native-prediction-frontier-followup/terminal-full-pool-contact-and-prediction.md',[[1,136]],[]),
('NPF-review','native-prediction-frontier-continuation-review/review-terminal-full-pool-contact-and-prediction.md',[[1,67]],[]),
('SP','native-prediction-frontier-followup/source-preparation/sources/SP.md',[[1,180]],[]),
('HP','native-prediction-frontier-followup/source-supplement/sources/HP.md',[[1,290]],[]),
('SNC-v2','selected-scale-native-capture-frontier-v2/selected-initial-excess-and-original-late-cost.md',[],[[1,177]]),
('SNC-review','selected-scale-native-capture-continuation-review/review-selected-initial-excess-and-original-late-cost.md',[],[[1,79]])]
rows=[]
for name,path,fresh,retained in srcs:
 p=R/path;q=O/'sources'/f'{name}.md';shutil.copyfile(p,q);assert p.read_bytes()==q.read_bytes()
 rows.append(dict(name=name,origin=str(p),copy=str(q.relative_to(O)),**ident(p),fresh_ranges=fresh,retained_ranges=retained))
for name,path in [
('LH-author','late-source-hit-frontier-followup/freeze.json'),
('LH-review-v2','late-source-hit-frontier-continuation-review-v2/freeze.json'),
('NPF-author','native-prediction-frontier-followup/freeze.json'),
('NPF-review','native-prediction-frontier-continuation-review/freeze.json'),
('NPF-old-source-identities','native-prediction-frontier-followup/source-preparation/identities.json'),
('NPF-HP-source-manifest','native-prediction-frontier-followup/source-supplement/old-source-manifest.json'),
('SNC-author','selected-scale-native-capture-frontier-v2/freeze.json'),
('SNC-review','selected-scale-native-capture-continuation-review/freeze.json')]:
 p=R/path;q=O/'bindings'/f'{name}.json';shutil.copyfile(p,q)
 rows.append(dict(name=name,origin=str(p),copy=str(q.relative_to(O)),**ident(p),reading='selected identity and original source fields; not inherited ancestor full reading'))
assert ident(O/'sources/NPF.md')['sha256']=='6bd74cfdea820388ae47e4822346a0d948c1b13e556978dd0e6e6955fa3ff23f'
assert ident(O/'sources/NPF-review.md')['sha256']=='756f7c5944f4c235a54f58d426ab51eaea380d30fcbf323edae4eafc2b6d23f1'
(O/'source-identities-and-reading.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(O/'preparation.md').write_text('''# LH source hits and actual native information: author old-source preparation

Ising 3.3.3, transport_review, 2026-10-09 UTC. Root assigned the remaining original-history/native-information question and supplied the exact already reviewed NPF paths. Root supplied no proof. This is a new author research preparation, not an independent review or new theorem. Original goal OPEN. No new candidate has been adopted or presumed true.

Fresh full source reading is LH-v1 main209 and its final v2 review83 (the review, not the mathematical main, has a v2 path), plus the accepted NPF main136 and complete review67. Fresh selected old reading is SP1-180 and HP1-290, covering the genuine queried geometry, padding, terminal vacuum reconstruction and HP prediction/slack/clearing representation; SP181-278 and HP291-474 are copied for exact identity but are not claimed read in this task. SNC-v2/main177 and its complete79-LF review were fully read during the immediately preceding completed SQE author task and are accurately retained here. Distinct fresh965 LF, retained256 LF. No source authors' primary or ancestor full-reading totals are inherited. No complete separate SP or HP review is newly claimed; NPF's full review was actually read at its exact scope.

The exact objects kept are the original ordered Gaussian pi(a,b), independent target pi(x,y), actual sourced-plus-vacuum NS experiment, its real residual second source, proper pre-separation observation, actual answered mismatch decrement, and original ordinary continuation including the retained last answer. LH chi is its own specified predictable auxiliary pair-plus-vacuum test. Its minimum-hit auxiliary law and two single-current partner representation are not actual residual or terminal currents. The completed measure is finite, may have a bounded projected density, and is not proper Q probability.

NPF1-14 is now personally read, not inherited from root's announcement. It already controls the actual terminal full-pool fresh-spin prediction and the original-target terminal resampling test under the old bounded-density completion. Its binary flag obstruction is confined to literal terminal resampling and is not a physical-spin deficiency lower bound. Any new comparison must retain the actual prefix, its graph/source/exterior weight and the original future, rather than reusing the excluded replacement. SP/HP are old mechanisms; positive source-hit mass is not itself a legal native trial.

Current author role: LH final reviewer and SNC reviewer; no NPF proof or independent NPF review contribution. NPF was authored by new_unit_intake and independently reviewed by foundation_audit; reading that review supplies no new vote. All original packages and repository files remain immutable. SRP remains unopened and unused. Root's pending batch129/QBT and130/CMT intake has not been read, and no mathematical conclusion is inferred from those titles.

Actual execution: 0 mathematical programs, 0 received helpers, 0 remote requests, 0 primary lookup. One self-written uv metadata program copies these exact old sources, verifies identities and freezes this preparation. Filename-only searches did not locate NPF under guessed acronyms; root then supplied the correct existing path. An attempted late-source-hit-frontier-followup-v2 directory lookup failed because the old main remained v1 and only the review had a successor path; this was corrected by actual filename lookup and full review reading. Neither event is credited as a successful source check or mathematical evidence. Old helpers were not opened or executed.
''')
(O/'execution.json').write_text(json.dumps(dict(mathematical_programs=0,received_helpers=0,remote_requests=0,primary_lookup=0,self_written_uv_metadata_successes=1,self_written_uv_metadata_failures=0,fresh_LF=965,retained_LF=256,navigation='NPF guessed filename patterns returned no match; guessed LH-main-v2 directory absent, then correct immutable main/review located and read.'),indent=2)+'\n')
objects=[dict(path=str(p.relative_to(O)),**ident(p)) for p in sorted(O.rglob('*')) if p.is_file()]
(O/'freeze.json').write_text(json.dumps(dict(status='author old-source preparation; zero new review votes',objects=objects),indent=2)+'\n')
print(json.dumps(dict(files=len(objects)+1,bound=len(objects),main=ident(O/'preparation.md'),freeze=ident(O/'freeze.json')),indent=2))
