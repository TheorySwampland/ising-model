from pathlib import Path
import hashlib,json,shutil
BASE=Path('/workspace/scratch/028fc82c1e64')
ROOT=Path(__file__).resolve().parent
def identity(p):
 b=p.read_bytes();return dict(bytes=len(b),LF=b.count(b'\n'),CR=b.count(b'\r'),sha256=hashlib.sha256(b).hexdigest(),git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())
assert not (ROOT/'freeze.json').exists()
spec=[
 ('PSE','physical-spin-experiment-frontier-followup/visible-domain-energy-and-source-biased-simulation.md','065c079b30188bcc8b312a567b404b82d3d9ca7a3ccc0f41779d90fa1dfe48bf',[[1,133]],'author frozen, independent review pending; not a PASS premise'),
 ('PSK','physical-spin-natural-kernel-followup/physical-spin-parity-and-whole-record-approximation.md','ebfb3d5635647afaad515aa2b71bbaebb8eb39efc4b56cf600e1de8485b1c506',[[1,146]],'formally reviewed PASS; prior sole author'),
 ('PSK-review','physical-spin-natural-kernel-continuation-review/review-physical-spin-parity-and-whole-record-approximation.md','3a24c7b7874ee3962fb1a4849e47520eb8f95fd14abce333982beae57d13a5b8',[[1,68]],'existing independent review; no new vote'),
 ('GN','general-mark-natural-kernel-followup/general-mark-overlap-and-gaussian-record-approximation.md','6c047eac36a18cfd46f8fc20f2ab8b20be943ce21ac9459904b2b34babca5',[[1,170]],'formally reviewed PASS; prior sole author'),
]
# The exact GN identity below corrects the manually copied locator before any read/copy assertion.
spec[3]=(spec[3][0],spec[3][1],'6c047eac36a18cfd46f8fc20f2ab8b20be943a94ce21ac9459904b2b34babca5',spec[3][3],spec[3][4])
old=BASE/'physical-spin-experiment-frontier-followup/source-preparation'
oldmeta=json.loads((old/'source-identities.json').read_text())
for key,ranges in [('NFK',[[1,246]]),('NFK-review',[[1,108]]),('WS',[[1,210]]),('H',[[1,175]])]:
 row=next(x for x in oldmeta['sources'] if x['key']==key)
 spec.append((key,str((old/row['copy']).relative_to(BASE)),row['sha256'],ranges,'exact existing source; retained reading only'))
(ROOT/'sources').mkdir(parents=True,exist_ok=True)
records=[]
for key,rel,sha,scope,status in spec:
 src=BASE/rel;assert identity(src)['sha256']==sha,(key,identity(src))
 dst=ROOT/'sources'/f'{key}.md';assert not dst.exists();shutil.copyfile(src,dst)
 records.append(dict(key=key,original=str(src),copy=str(dst.relative_to(ROOT)),retained_LF=scope,fresh_LF=[],status=status,**identity(src)))
for name,src in [('PSE-freeze.json',BASE/'physical-spin-experiment-frontier-followup/freeze.json'),('PSE-old-primary-reading.json',old/'primary-reading.json')]:
 shutil.copyfile(src,ROOT/name)
(ROOT/'source-identities.json').write_text(json.dumps({'sources':records,'retained_distinct_LF':sum(b-a+1 for row in records for a,b in row['retained_LF']),'fresh_distinct_LF':0},indent=2)+'\n')
(ROOT/'preparation.md').write_text('''# Visible double-spin geometry: author old-source preparation

Prepared before the new analytic comparison or candidate. All eight copied mathematical texts retain the exact previously read ranges listed in source-identities.json; none is newly represented as a fresh full read. PSE is author frozen and presently under independent review, not an adopted PASS theorem. PSK/GN are already reviewed old sources; this author wrote those works and no ancestor review vote is created.

The original law is the independent pair of critical free zero-field nearest-neighbor Ising replicas on Z cubed. D retains an edge precisely when both replicas are individually constant. It differs from the equal-overlap graph and contains the sampled FK graph. No implication from finite sampled FK clusters to finite D clusters is available from these source statements. Full source priors, original variance and proper stopping remain fixed if a later application uses PSE.

One initial navigation web call with two system2 queries was made before this preparation freeze. It located the already known 2D hard-overlap numerical paper, a 3D random-bond numerical paper, and a new double-cluster-swapping preprint. No theorem from these navigation snippets has been adopted. The previous bounded primary audit is copied with its original status; no new full-paper reading is inherited. Future actual primary reading will be separately recorded with caches outside this directory.

Root supplied the question, no new proof steps. No future reviewer has received candidate formulas from this task. No mathematical program, enumeration, received helper, external message or repo/remote mutation has occurred. One self-written uv metadata run creates and verifies this preparation; old source bytes remain unchanged. This is author source preparation, zero mathematical review votes.
''')
objects=[dict(path=str(p.relative_to(ROOT)),**identity(p)) for p in sorted(ROOT.rglob('*')) if p.is_file()]
(ROOT/'freeze.json').write_text(json.dumps({'status':'author preparation frozen before new analytic research','objects':objects},indent=2)+'\n')
for row in records:assert identity(Path(row['original']))['sha256']==row['sha256']
print(json.dumps({'files':len(objects)+1,'bound':len(objects),'freeze':identity(ROOT/'freeze.json')},indent=2))
