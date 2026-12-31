"""Identity-only preparation of the exact RA author packet; no mathematical test."""
from pathlib import Path
import hashlib
import json
import shutil

ROOT = Path('/workspace/scratch/028fc82c1e64')
BASE = ROOT / 'regular-anchor-source-history'
REF = 'ddff1bddfbc1babea7fd687e0bc785e5f88a8f9a'
PRE = 'research/critical-3d-ising-conformal-limit-gpt-6-astra-pro'

def blob(b):
    return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()

def identity(p):
    b=p.read_bytes()
    return {'path':str(p.relative_to(BASE)), 'bytes':len(b), 'LF':b.count(b'\n'),
            'CR':b.count(b'\r'), 'sha256':hashlib.sha256(b).hexdigest(), 'git_blob':blob(b)}

sources = [
 ('native-two-parity-stopping-batch14.md',PRE+'-3.3.4/work/', '752eb35dc455cb9465d91a05a6bc9d17e31bbd73',
  'Complete original NS body, including NS1-23, final source/scope and calibration text, freshly read. No checker or associated review newly read/run. Actual original synchronous policy, source updates and fixed-source passage.'),
 ('ns-conditional-prefix-information.md',PRE+'/work/', '4bfd30235d994c7bf39717ea43abd9be8f0f9048',
  'Complete IP body freshly read, all IP1-27 and source/limit scope. Its conditioned first-separation Q is distinguished from the N22 common-stop Q. No new review of primary ancestry.'),
 ('ns-conditional-prefix-information.json',PRE+'/input/sources/', '55030101d70289fb73784308d1faaa43c5ae7212',
  'Complete metadata parsed/read. Existing author/reviewer and source attribution only; not a new full audit of every listed ancestor.'),
 ('single-stop-prediction-budget.md',PRE+'/work/', '53f06f1a5b5438ac2f6aaa1c2048e9e0642ecbb5',
  'Complete SP body freshly reread, including actual law, exact ordinary loss budget and fixed-R passage. Mathematical program not rerun.'),
 ('ns-two-color-source-extinction.md',PRE+'/work/', '856a4607086825f041d1aa055ded9d78caf8a3f5',
  'Fresh sections 1-5, SE1-15: exact conditional parity kernels, extinction drift, original mixture and actual bridge balance. Later sections also consulted as prior intake scope; no new complete primary or checker audit.'),
 ('source-response-height-and-cycle-obstruction.md',PRE+'-3.3.3/work/', '5ec7d83fb4d4006a296903558e04a773675be2ee',
  'Fresh published lines 1-220 and 225-end, especially all RHC1-13 height/prefix formulas; the existing induced-cycle conclusion and scope read for deduplication. No old counterfixture rerun.'),
 ('review-source-response-height-and-cycle-obstruction.md',PRE+'-3.3.3/work/', 'fe5f6eef5556cb3f785cdc3652f7f54f705768d4',
  'Fresh published lines 1-210 only, verdict/identity and R1-R7 through the beginning of cycle recheck. The remainder is archived but not freshly read. No extra independent vote.'),
 ('stopped-nonbridge-information-batch22.md',PRE+'-3.3.4/work/', '9c0e770c037ee8761b78518038f82f69f725e84b',
  'Entire N v2 freshly reread after complete frozen preceding intake. N1-19, exact Q/P common stop and source-free payment are the immediate ancestor; N19 supplies the inverse-source mechanism used in RA11.'),
 ('review-stopped-nonbridge-information-batch22.md',PRE+'-3.3.4/work/', '3b137dfc89c7c1022a6b9f404083667d23b4bc3b',
  'Entire review read in immediately preceding frozen peer334-batch22-intake; archived unchanged here. Reuse is source adoption, not a new full independent review of RA.'),
]

for name in ['stopped-nonbridge-information-batch22.md','review-stopped-nonbridge-information-batch22.md']:
    src=ROOT/'peer334-batch22-intake'/'sources'/'work'/name
    dst=BASE/'sources'/name
    if dst.exists(): assert dst.read_bytes()==src.read_bytes()
    else: shutil.copyfile(src,dst)

unadopted=BASE/'sources'/'ns-source-domain-confinement.md'
if unadopted.exists():
    out=ROOT/'regular-anchor-source-history-retrieved-unadopted'
    out.mkdir(exist_ok=True)
    dst=out/unadopted.name
    if dst.exists(): assert dst.read_bytes()==unadopted.read_bytes()
    else: shutil.copyfile(unadopted,dst)
    unadopted.unlink()

ledger=[]
for name,prefix,expected,scope in sources:
    p=BASE/'sources'/name
    b=p.read_bytes()
    if blob(b)!=expected and b.endswith(b'\n') and blob(b[:-1])==expected:
        p.write_bytes(b[:-1])
    assert blob(p.read_bytes())==expected, (name,blob(p.read_bytes()),expected)
    ledger.append({**identity(p),'repository_path':prefix+name,'commit':REF,
                   'url':'https://github.com/TheorySwampland/ising-model/blob/'+REF+'/'+prefix+name,
                   'actual_reading_scope':scope})

record={
 'unit':'Ising 3.3.3','author':'foundation_audit','date_utc':'2026-10-08',
 'fixed_source_commit':REF,'fixed_source_tree':'9c3820b136570921648c84543a9a6db4fec787af',
 'commit_tree_basis':'Exact Git commit object already bound by the preceding peer334-batch22-intake. No fresh remote mutation or new recursive-tree scope claimed.',
 'source_count':len(ledger),'sources':ledger,
 'new_scope':'RA9/RA9a pay regular-anchor queries when the queried component local first source is empty or exactly the queried edge endpoints, in the original finite and fixed-R critical full-Gaussian laws. General local charged regular squared-minor budget and weak anchors remain open.',
 'attribution':'N13-19 are the one-bond and vacuum/inverse-source ancestors. Component factorization and the queried-edge lower bound supply the restricted paid extension. RA15 is elementary mixture disintegration; RA17-18 only a finite-graph comparison with existing RHC unpaid height costs.',
 'roles':'foundation_audit supplied the derivation. Root posed the task, requested explicit original-law scope and received candidate formulas; no mathematical derivation contribution from root was used. Root may separately perform a complete nonauthor review. Prior shared author/reviewer roles on other results do not constitute a vote on RA.',
 'verification':'Analytic proof only. No mathematical program, finite scan, or old counterfixture rerun. The identity helper computes bytes and hashes only. No new primary-paper audit or independent-review vote is claimed.',
 'unadopted_retrieval':'ns-source-domain-confinement.md was fetched and heading/text searched but not read completely or used as a premise; it is outside this frozen packet in regular-anchor-source-history-retrieved-unadopted/.',
 'frozen_ancestors':'All existing unit files, peer files and earlier frozen packets remain unchanged.'
}
(BASE/'sources-and-scope.json').write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n')

objs=[BASE/'regular-anchor-charged-prefix-account.md',BASE/'sources-and-scope.json',BASE/'build_identity_packet.py']
objs.extend(BASE/'sources'/name for name,_,_,_ in sources)
freeze={'unit':'Ising 3.3.3','label':'RA author v1','date_utc':'2026-10-08',
        'status':'author-frozen; complete nonauthor review pending',
        'object_count':len(objs),'objects':[identity(p) for p in objs],
        'boundary':'Exact source bytes. No normalization of old objects; one tool-added trailing LF, if present, was removed only from new source copies after matching the remote Git blob.'}
(BASE/'freeze.json').write_text(json.dumps(freeze,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'main':identity(objs[0]),'ledger':identity(objs[1]),'freeze':identity(BASE/'freeze.json'),
                  'bound_objects':len(objs),'total_packet_files':len(objs)+1},ensure_ascii=False,indent=2))
