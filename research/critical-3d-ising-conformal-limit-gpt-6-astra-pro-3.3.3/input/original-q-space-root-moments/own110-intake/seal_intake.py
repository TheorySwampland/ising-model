from pathlib import Path
import hashlib,json
ROOT=Path('/workspace/scratch/028fc82c1e64')
HERE=ROOT/'own110-core-response-intake'
def ident(b):
    return dict(bytes=len(b),LF=b.count(b'\n'),CR=b.count(b'\r'),sha256=hashlib.sha256(b).hexdigest(),git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())
def dump(p,d):
    p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
snapshot_path=ROOT/'near-complete-posterior-upload-parent.json'
snapshot=json.loads(snapshot_path.read_text())
ref='5529b376b2298f489d2c5f0fec5fdd0cb1dcb665'
tree_sha='2c28e1be622da361be74f93caf60731efd8a400f'
assert snapshot['head']==snapshot['commit']['sha']==ref
assert snapshot['commit']['tree']['sha']==snapshot['tree']['sha']==tree_sha
assert not snapshot['tree'].get('truncated',False)
tree={r['path']:r for r in snapshot['tree']['tree']}
prefix='research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/'
bindings=[]
for response_path in sorted((HERE/'responses').glob('*.json')):
    payload=json.loads(response_path.read_text());assert payload['ref']==ref
    result=payload['response'];assert not result.get('isError',False)
    structured=result['structuredContent'];b=structured['content'].encode()
    path=prefix+payload['path'];entry=tree[path];m=ident(b)
    assert m['git_blob']==entry['sha']==structured['sha'] and m['bytes']==entry['size']
    local=HERE/'sources'/Path(payload['path']).name
    assert local.read_bytes()==b
    bindings.append(dict(path=path,local_path=str(local.relative_to(HERE)),response_path=str(response_path.relative_to(HERE)),tree_entry=entry,**m))
assert len(bindings)==5
archive=json.loads((HERE/'sources/frozen-manuscripts.json').read_text())
originals={}
for row in archive['objects']:
    b=row['exact_content'].encode();m=ident(b)
    assert m['git_blob']==row['blob_sha'] and m['sha256']==row['sha256'] and m['bytes']==row['bytes'] and m['LF']==row['LF']
    name=row['key']+('.json' if b.lstrip().startswith(b'{') else '.md')
    assert (HERE/'originals'/name).read_bytes()==b
    originals[row['key']]=dict(path='originals/'+name,role=row['role'],**m)
maps=[]
for canonical,key in [('common-prefix-core-response-capture.md','PCC110_main'),('review-common-prefix-core-response-capture.md','PCC110_review')]:
    can=(HERE/'sources'/canonical).read_bytes();lines=can.splitlines(keepends=True)
    original=(HERE/originals[key]['path']).read_bytes()
    assert lines[2].startswith(b'Publication navigation: ') and lines[3]==b'\n'
    assert b''.join(lines[:2]+lines[4:])==original
    oldlines=original.splitlines(keepends=True)
    assert b''.join(oldlines[:2]+lines[2:4]+oldlines[2:])==can
    maps.append(dict(canonical='sources/'+canonical,original=originals[key]['path'],removed_lines=[3,4],exact_insertion=b''.join(lines[2:4]).decode(),bidirectional_exact=True,canonical_identity=ident(can),original_identity=ident(original)))
comparison=[]
for path,freeze_folder in [('core-tail-followup/original-query-occupation-and-polynomial-core-cost.md','core-tail-followup'),('original-q-occupation-continuation-review/review-original-query-occupation-and-polynomial-core-cost.md','original-q-occupation-continuation-review')]:
    src=ROOT/path;b=src.read_bytes();m=ident(b)
    frozen=json.loads((ROOT/freeze_folder/'freeze.json').read_text())
    row=next(r for r in frozen['objects'] if r['path']==src.name)
    for k,v in m.items():assert row[k]==v
    remote=prefix+'work/'+src.name;entry=tree[remote];assert entry['sha']==m['git_blob'] and entry['size']==m['bytes']
    dst=HERE/'comparison'/src.name;dst.parent.mkdir(exist_ok=True);dst.write_bytes(b)
    comparison.append(dict(path=str(dst.relative_to(HERE)),original_path=str(src),binding_freeze=str(ROOT/freeze_folder/'freeze.json'),tree_entry=entry,reading='Retained full reading from the immediately preceding SO source preparation; no fresh LF added in this intake',**m))
author=json.loads((HERE/'originals/PCC110_author_metadata.json').read_text())
review=json.loads((HERE/'originals/PCC110_review_metadata.json').read_text())
dump(HERE/'roles-and-source-scope-excerpts.json',dict(scope='Selected metadata fields read; not full fresh reading of 958/220 LF and not our reading of their source bodies',author={k:author[k] for k in ['authors','root_role','prior_roles','current_source_binding','external_primary_scope','scope_and_quantifiers','preservation']},author_sources=[{k:v for k,v in r.items() if k in ['key','path','blob','identity','freshSemanticRanges','scope','commit','tree','ancestorReviewVoteAdded']} for r in author['sources']],reviewer={k:review[k] for k in ['reviewer','author_roles','scope_boundaries','preservation']},reviewer_sources=review['sources'],reviewer_external_scope={k:v for k,v in review['external_primary'].items() if k not in ['tool_refs','retrieval_identity_only']}))
dump(HERE/'binding-evidence.json',dict(ref=ref,true_tree=tree_sha,snapshot_original_path=str(snapshot_path),snapshot_identity=ident(snapshot_path.read_bytes()),snapshot_retrieval='Supplied root snapshot; no fresh head/commit/tree GET',tree_entries=len(tree),tree_truncated=False,fetched=bindings,originals=originals,canonical_maps=maps,OQ_comparison=comparison))
dump(HERE/'execution-and-reading.json',dict(reader='/root/transport_review',new_review_votes=0,new_ancestor_review_votes=0,mathematical_programs=0,received_helpers_executed=0,immutable_file_GETs=5,remote_writes=0,Forum_bodies_read=0,Forum_posts=0,fresh_complete_reading=dict(main=384,complete_review=137,report=127,audit=15,total=663),retained_complete_OQ_LF=357,raw_duplicate_LF_not_added=517,metadata_scope='Selected roles/source pins/read scopes/quantifiers/primary fields; full byte identities verified, no full 958/220 LF semantic reading claimed',events=['Initial patch transport appended one extra LF to local source copies; restored exact bytes from preserved GET payload before main mathematical reading and verified fixed tree.', 'One metadata navigation accidentally printed exact_content and truncated; not counted as full metadata reading; bounded fields subsequently displayed.'],python='All Python through uv run, solely new scratch identity/copy/text-map work.',old_objects_modified=False,repository_or_remote_mutations=False))
objects=[dict(path=str(p.relative_to(HERE)),**ident(p.read_bytes())) for p in sorted(HERE.rglob('*')) if p.is_file() and p!=HERE/'freeze.json']
assert not (HERE/'freeze.json').exists()
dump(HERE/'freeze.json',dict(schema='own110-PCC-bounded-readonly-intake-v1',unit='Ising 3.3.3',reader='/root/transport_review',status='READ_ONLY_INTAKE_NOT_A_NEW_MATHEMATICAL_REVIEW',main=dict(path='intake.md',**ident((HERE/'intake.md').read_bytes())),bound_count=len(objects),packet_count=len(objects)+1,new_review_votes=0,new_ancestor_review_votes=0,mathematical_programs=0,received_helpers_executed=0,objects=objects))
print(json.dumps(dict(main=ident((HERE/'intake.md').read_bytes()),freeze=ident((HERE/'freeze.json').read_bytes()),files=len(objects)+1,bound=len(objects),full_read_LF=663),indent=2))
