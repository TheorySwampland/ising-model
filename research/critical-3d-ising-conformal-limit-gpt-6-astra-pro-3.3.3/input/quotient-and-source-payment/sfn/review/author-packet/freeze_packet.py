"""Freeze SFN author bytes and exact adopted sources; identity checks only."""
from pathlib import Path
import hashlib,json,shutil
ROOT=Path('/workspace/scratch/028fc82c1e64'); B=ROOT/'source-weighted-nonbridge-payment'
REF23='6ac696c7e1ecafc6ddc04e4adf7816524c38bdde'; REF22='ddff1bddfbc1babea7fd687e0bc785e5f88a8f9a'
PRE='research/critical-3d-ising-conformal-limit-gpt-6-astra-pro'
def blob(x):return hashlib.sha1(b'blob '+str(len(x)).encode()+b'\0'+x).hexdigest()
def pin(p):
 x=p.read_bytes()
 return {'path':str(p.relative_to(B)),'bytes':len(x),'LF':x.count(b'\n'),'CR':x.count(b'\r'),'sha256':hashlib.sha256(x).hexdigest(),'git_blob':blob(x)}
entries=[]
def add(name,repo,ref,expected,src,scope):
 p=B/'sources'/name
 if src:
  q=ROOT/src
  if p.exists():assert p.read_bytes()==q.read_bytes()
  else:shutil.copyfile(q,p)
 x=p.read_bytes()
 if blob(x)!=expected and x.endswith(b'\n') and blob(x[:-1])==expected:p.write_bytes(x[:-1])
 assert blob(p.read_bytes())==expected,(name,blob(p.read_bytes()),expected)
 entries.append({**pin(p),'repository_path':repo,'commit':ref,
                 'url':'https://github.com/TheorySwampland/ising-model/blob/'+ref+'/'+repo,
                 'actual_reading_scope':scope})

for n,h in [
 ('source-projected-nonbridge-payment-batch23.md','cfec67389d8d896345837722f4c12851c8750f0d'),
 ('review-source-projected-nonbridge-payment-batch23.md','5f2be62d4721b267cec08e2abd8eda187b150392'),
 ('transverse-nonbridge-payment-batch23.md','de29179386c3c5e8e4a95217817c60acc0351d65'),
 ('review-transverse-nonbridge-payment-batch23.md','c584bafb1c54fc4efee194efa9241aaada8e89fa')]:
 add(n,PRE+'-3.3.4/work/'+n,REF23,h,'regular-anchor-source-history-postfreeze-b23/sources/'+n,
     'Complete exact main/review freshly read in preceding postfreeze batch23 intake. Adopted actual one-bond, source-odds, both entropy-secant directions and unchanged-prior T21. Full P/T scopes retained; no source-program or primary-paper audit added.')
for n,h,repo,scope in [
 ('stopped-nonbridge-information-batch22.md','9c0e770c037ee8761b78518038f82f69f725e84b',PRE+'-3.3.4/work/', 'Entire N v2 freshly read for RA and complete preceding batch22 intake. Actual common-stop P/Q law, N1 normalization, N9-10 entropy scope and fixed-R passage.'),
 ('review-stopped-nonbridge-information-batch22.md','3b137dfc89c7c1022a6b9f404083667d23b4bc3b',PRE+'-3.3.4/work/','Entire N review read in complete preceding batch22 intake. Reuse only; no new independent review vote.'),
 ('native-two-parity-stopping-batch14.md','752eb35dc455cb9465d91a05a6bc9d17e31bbd73',PRE+'-3.3.4/work/','Complete original NS body freshly read for RA: actual synchronous policy, source evolution, cylinder and fixed-source passage. Associated checker not rerun.'),
 ('single-stop-prediction-budget.md','53f06f1a5b5438ac2f6aaa1c2048e9e0642ecbb5',PRE+'/work/','Complete SP body freshly reread for RA: same original mu/V, exact nonnegative loss telescope l<=delta, fixed real Gaussian scope.'),
 ('ns-two-color-source-extinction.md','856a4607086825f041d1aa055ded9d78caf8a3f5',PRE+'/work/','Fresh SE sections1-5, SE1-15, for RA: arbitrary residual sources and exact query kernels/drift/bridge identities; later critical passage inherited through complete N adoption, not a new full primary audit.')]:
 add(n,repo+n,REF22,h,'regular-anchor-source-history/sources/'+n,scope)

add('parity-discrepancy-source-coupling.md',PRE+'-3.3.3/work/parity-discrepancy-source-coupling.md',REF23,
    'fc96af578140a27dcb39ea2384160880bfb849fe',None,
    'Complete exact body freshly read from fixed-ref fetch; specific finite input is section5 equation(7) and full labelled-incidence proof. Later native-IIC/pivotal results not premises. No primary-paper or old-checker reread/run.')

q=ROOT/'regular-anchor-source-history-postfreeze-b23/intake.md';p=B/'batch23-attribution-adoption.md'
if p.exists():assert p.read_bytes()==q.read_bytes()
else:shutil.copyfile(q,p)

ledger={'unit':'Ising 3.3.3','label':'SFN author v1','author':'foundation_audit','date_utc':'2026-10-08',
 'scope':'Actual finite original NS and fixed-real full-Gaussian critical laws: source-feasibility-squared weighted nonbridge TV and KL budgets, and unweighted bounded-source-correlation/balanced-source-odds sectors. No removal of low-source-correlation weight or extreme-odds cost; no NG floor.',
 'source_count':len(entries),'sources':entries,
 'attribution':'SFN2/labelled-fiber count are existing own parity-discrepancy §5(7). SFN1 is its elementary absolute event-difference consequence. N/P/T own the conditional parity determinant, ordinary deletion and actual stopped-law cancellation; T11-16 own the two entropy secants. P already contains both RA special paid classes. Their latest stronger source-projection/transverse scopes remain adopted.',
 'deduplication_boundary':'Complete batch23 P/T four-object semantic comparison plus bounded text/heading searches in local cached bodies; no repository-wide priority or absence claim. Earlier frozen RA is not modified and is not adopted as a new paid-sector theorem.',
 'roles':'foundation_audit supplied the proof and checker. Root posed actual-history task and received candidate formula progress notices; no root derivation input was used. No complete nonauthor review yet. Existing source reviews add no vote on this manuscript.',
 'mathematical_execution':'One author execution of the one fixed exact square-plus-leaf checker; PASS. No parameter or graph-family scan, no integer-count truncation and no independent replay claimed. Counts in report are enumerated states or repeated source-prefix checks, not different fixtures.',
 'critical_limit_order':'Use adopted completed critical fixed-source NS law; pass finite-source correlation minor via genuine free outer boxes; apply pointwise to finite actual prefix; retain whole Gaussian at fixed R; Tonelli/nonnegative ordinary-loss telescope; only then vary R. No entropy UI or finite mean lifetime imported.',
 'frozen_ancestors':'All prior author/review freezes, other units and remote objects untouched.'}
(B/'sources-and-scope.json').write_text(json.dumps(ledger,ensure_ascii=False,indent=2)+'\n')
files=[B/'source-feasibility-weighted-nonbridge-payment.md',B/'check_source_weighted_payment.py',B/'source-weighted-payment-checks.json',B/'sources-and-scope.json',B/'freeze_packet.py',B/'batch23-attribution-adoption.md']
files.extend(B/e['path'] for e in entries)
freeze={'unit':'Ising 3.3.3','label':'SFN author v1','status':'author-frozen; complete nonauthor review required','object_count':len(files),'objects':[pin(p) for p in files]}
(B/'freeze.json').write_text(json.dumps(freeze,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'main':pin(files[0]),'checker':pin(files[1]),'report':pin(files[2]),'ledger':pin(files[3]),'freeze':pin(B/'freeze.json'),'bound_objects':len(files),'total_files':len(files)+1},indent=2))
