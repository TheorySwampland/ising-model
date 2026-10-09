from pathlib import Path
import hashlib, json

ROOT = Path('/workspace/scratch/028fc82c1e64')
DEST = ROOT / 'proper-q-spatial-tail-review/source-preparation'
def identity(b):
    return dict(bytes=len(b), LF=b.count(b'\n'), CR=b.count(b'\r'),
                sha256=hashlib.sha256(b).hexdigest(),
                git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())
def write_json(p, data):
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')

specs = [
 ('OQ.md','core-tail-followup','original-query-occupation-and-polynomial-core-cost.md','fresh-complete',[[1,192]]),
 ('OQ-review.md','original-q-occupation-continuation-review','review-original-query-occupation-and-polynomial-core-cost.md','fresh-complete',[[1,165]]),
 ('FF.md','finite-fault-correlation-followup','relative-finite-fault-correlations-and-core-kl.md','fresh-complete',[[1,230]]),
 ('FF-review.md','finite-fault-correlation-continuation-review','review-relative-finite-fault-correlations-and-core-kl.md','fresh-complete',[[1,145]]),
 ('NS.md','core-tail-followup','sources/NS.md','fresh-complete',[[1,266]]),
 ('NS-review.md','core-tail-followup','sources/NS-review.md','fresh-complete',[[1,173]]),
 ('WS.md','core-tail-followup','sources/WS.md','retained-complete-NC-task',[[1,210]]),
 ('WS-review.md','core-tail-followup','sources/WS-review.md','retained-complete-NC-task',[[1,104]]),
 ('GW.md','native-unweighted-followup','sources/GW.md','fresh-selected',[[1,207]]),
 ('GW-review.md','native-unweighted-followup','sources/GW-review.md','fresh-complete',[[1,189]]),
 ('CT.md','native-unweighted-followup','sources/CT.md','fresh-selected',[[1,105]]),
 ('CT-review.md','native-unweighted-followup','sources/CT-review.md','fresh-selected',[[1,94]]),
]
binding_names = {
 'core-tail-followup':'OQ-author-freeze.json',
 'original-q-occupation-continuation-review':'OQ-review-freeze.json',
 'finite-fault-correlation-followup':'FF-author-freeze.json',
 'finite-fault-correlation-continuation-review':'FF-review-freeze.json',
 'native-unweighted-followup':'SD-author-freeze.json',
}
rows=[]
for name, folder, relative, mode, ranges in specs:
    src=ROOT/folder/relative; data=src.read_bytes(); meta=identity(data)
    freeze=ROOT/folder/'freeze.json'; frozen=json.loads(freeze.read_text())
    row=next(x for x in frozen['objects'] if x['path']==relative)
    for k,v in meta.items(): assert row[k]==v,(src,k,row[k],v)
    out=DEST/'sources'/name; out.parent.mkdir(parents=True,exist_ok=True); out.write_bytes(data)
    assert out.read_bytes()==data
    rows.append(dict(path=str(out.relative_to(DEST)),original_path=str(src),binding_freeze='bindings/'+binding_names[folder],binding_member=relative,reading=mode,ranges=ranges,**meta))
for folder,name in binding_names.items():
    p=DEST/'bindings'/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes((ROOT/folder/'freeze.json').read_bytes())
extra={
 'SD-pinned-source-bindings.json':'native-unweighted-followup/provenance/pinned-source-bindings.json',
 'prior-NQ-preparation-freeze.json':'near-complete-even-review/source-preparation/freeze.json',
 'prior-NQ-source-preparation.md':'near-complete-even-review/source-preparation/source-preparation.md',
 'prior-NC-complete-review.md':'near-complete-hessian-continuation-review/review-near-complete-windows-and-centered-hessian.md',
}
for name, relative in extra.items(): (DEST/'bindings'/name).write_bytes((ROOT/relative).read_bytes())
for name in ['WS.md','WS-review.md']:
    assert (DEST/'sources'/name).read_bytes()==(ROOT/'near-complete-even-review/source-preparation/sources'/name).read_bytes()
pin=json.loads((DEST/'bindings/SD-pinned-source-bindings.json').read_text())
for x in pin['bindings']:
    found=next(r for r in rows if r['path']==x['packet_path'])
    assert found['git_blob']==x['tree_entry']['sha'] and found['bytes']==x['tree_entry']['size']
    for k,v in identity((DEST/x['packet_path']).read_bytes()).items(): assert x[k]==v
write_json(DEST/'source-identities-and-reading.json',dict(sources=rows,fresh_complete_LF=1360,fresh_selected_LF=406,retained_complete_LF=314,distinct_read_scope_LF=2080,full_copied_source_LF=sum(r['LF'] for r in rows),candidate_accessed=False,new_review_votes=0))
write_json(DEST/'execution-and-roles.json',dict(reviewer='/root/transport_review',roles=['OQ author','FF author','KR author','RH/AH author','CO/SD/NC/NQ reviewer'],candidate_author='/root/new_unit_intake',candidate_proof_contributions=0,candidate_accessed=False,mathematical_programs=0,received_helpers_executed=0,new_independent_review_votes=0,metadata_execution='One inline metadata inspection and this independently written preparation script; read-only searches/display commands recorded in tool history.',locator_failures=['nonexistent near-complete-even-review/source-preparation/source-manifest.json','nonexistent core-tail-followup/source-ledger.json and source-manifest.json'],truncation_repair='OQ main repeated in full and OQ-review LF65-115 filled; no duplicate LF counted.',old_objects_modified=False,repository_or_remote_writes=False))
objects=[]
for p in sorted(DEST.rglob('*')):
    if p.is_file() and p!=DEST/'freeze.json': objects.append(dict(path=str(p.relative_to(DEST)),**identity(p.read_bytes())))
freeze=dict(schema='SO-independent-old-source-preparation-v1',status='SOURCE_PREPARATION_ONLY_CANDIDATE_UNREAD',reviewer='/root/transport_review',main='source-preparation.md',bound_count=len(objects),packet_count_including_freeze=len(objects)+1,mathematical_programs=0,received_helpers_executed=0,new_independent_review_votes=0,objects=objects)
write_json(DEST/'freeze.json',freeze)
for r in rows:
    assert identity(Path(r['original_path']).read_bytes())=={k:r[k] for k in ['bytes','LF','CR','sha256','git_blob']}
print(json.dumps(dict(main=identity((DEST/'source-preparation.md').read_bytes()),freeze=identity((DEST/'freeze.json').read_bytes()),files=len(objects)+1,bound=len(objects),source_count=len(rows)),indent=2))
