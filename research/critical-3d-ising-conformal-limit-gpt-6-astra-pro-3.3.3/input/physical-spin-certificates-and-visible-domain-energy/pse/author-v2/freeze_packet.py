from pathlib import Path
import hashlib,json,difflib
BASE=Path('/workspace/scratch/028fc82c1e64')
ROOT=Path(__file__).resolve().parent
V1=BASE/'physical-spin-experiment-frontier-followup'
REVIEW=BASE/'physical-spin-experiment-frontier-continuation-review'
NAME='visible-domain-energy-and-source-biased-simulation.md'
def identity(p):
 b=p.read_bytes();return dict(bytes=len(b),LF=b.count(b'\n'),CR=b.count(b'\r'),sha256=hashlib.sha256(b).hexdigest(),git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())
def verify_packet(root,sha):
 assert identity(root/'freeze.json')['sha256']==sha
 f=json.loads((root/'freeze.json').read_text())
 for obj in f['objects']:
  got=identity(root/obj['path'])
  for k in ['bytes','LF','CR','sha256','git_blob']:
   if k in obj:assert got[k]==obj[k],(str(root),obj['path'],k)
 actual={str(p.relative_to(root)) for p in root.rglob('*') if p.is_file()}
 assert actual=={obj['path'] for obj in f['objects']}|{'freeze.json'}
 return len(actual)
assert not (ROOT/'freeze.json').exists()
old_count=verify_packet(V1,'0b4ed4e6b0c604d057e1dd039150c5526fc25e959bc667a4879b3b46aa8f843a')
review_count=verify_packet(REVIEW,'fb4b08a48206a0df74009f10a72f2d43ebeef18530d8db7d09d6455001c8d9a5')
vdg_count=verify_packet(BASE/'visible-double-spin-geometry-frontier','b689b34f756cdf5987ac7a870e9bfc06f84ed9a85dc786f00481ec443a243eee')
before=(V1/NAME).read_bytes()
old=b'More generally kappa_R->0 alone suffices and can be weaker than component finiteness.'
new=b'More generally kappa_R->0 alone is sufficient in the estimate; no claim that it is a strictly weaker condition for the actual model is made here.'
assert before.count(old)==1
after=before.replace(old,new)
assert after.replace(new,old)==before
assert [x for x in before.splitlines() if b'\\tag{PSE' in x]==[x for x in after.splitlines() if b'\\tag{PSE' in x]
(ROOT/NAME).write_bytes(after)
diff=''.join(difflib.unified_diff(before.decode().splitlines(True),after.decode().splitlines(True),fromfile='PSE-v1/'+NAME,tofile='PSE-v2/'+NAME))
(ROOT/'v1-to-v2.diff').write_text(diff)
correction={
 'version':'PSE-v2 scope-only continuation',
 'origin':'Root adoption-stage scope clarification after complete original PASS; not a new proof contribution and not a second independent review',
 'replacement_count':1,
 'old_literal':old.decode(),'new_literal':new.decode(),
 'original':dict(path=str(V1/NAME),**identity(V1/NAME)),
 'revised':dict(path=NAME,**identity(ROOT/NAME)),
 'unchanged':'All other bytes, PSE1-13 and all formulas are unchanged. The historical PSE-v1 header remains literally unchanged because this revision changes only the requested sentence; this correction file identifies the PSE-v2 adoption object.',
 'preserved_packets':{'PSE_v1_files':old_count,'PSE_original_review_files':review_count,'VDG_v1_files':vdg_count},
 'VDG_dependency':False,
}
(ROOT/'correction.json').write_text(json.dumps(correction,ensure_ascii=False,indent=2)+'\n')
(ROOT/'author-history-and-execution.md').write_text('''# PSE-v2 minimal scope continuation

Root requested one scope clarification at adoption, after the original complete independent PSE-v1 PASS. The original sentence asserted a possible weaker relationship that was not established for this actual model in PSE. The new sentence states only the sufficiency directly proved by its estimate and expressly makes no strictly-weaker-condition claim. This revision does not use the separately frozen, still-pending VDG proof.

The exact literal replacement and reverse mapping are in correction.json and v1-to-v2.diff. Exactly one sentence is changed. All other main bytes, including the historical v1 header and every formula, remain unchanged. The packet identity, rather than an additional header edit, designates this as PSE-v2. All 37 original author files, all 61 original review files, and all 23 VDG author files were verified unchanged. No original review is retroactively revised.

Root's request is recorded as an adoption-stage scope clarification, not a new proof seed. The author implements the literal revision, and the original full reviewer is asked to conduct a complete v2 continuation check. That continuation is part of the same independent PSE review, not a second independent vote.

One self-written uv metadata/literal-map run succeeds in this revision packet; zero mathematics programs, received-helper executions, new primary reads, repository or remote changes. Old execution ledgers retain their original counts. This packet is frozen for reviewer continuation, not pre-approved for adoption.
''')
assert identity(ROOT/NAME)['CR']==0
objects=[dict(path=str(p.relative_to(ROOT)),**identity(p)) for p in sorted(ROOT.rglob('*')) if p.is_file()]
(ROOT/'freeze.json').write_text(json.dumps({'status':'PSE-v2 scope-only author frozen; awaiting original reviewer complete continuation','objects':objects},indent=2)+'\n')
print(json.dumps({'files':len(objects)+1,'bound':len(objects),'main':identity(ROOT/NAME),'freeze':identity(ROOT/'freeze.json'),'v1_files_unchanged':old_count,'review_files_unchanged':review_count,'VDG_files_unchanged':vdg_count,'diff':diff},indent=2))
