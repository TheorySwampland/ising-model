from pathlib import Path
import json,hashlib,shutil
ROOT=Path('/workspace/scratch/028fc82c1e64')
HERE=ROOT/'pcc-component-amplitude-source-preparation'
def identity(b):
    return dict(bytes=len(b),LF=b.count(b'\n'),CR=b.count(b'\r'),sha256=hashlib.sha256(b).hexdigest(),git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())
def dump(name,obj):
    (HERE/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
ref='5529b376b2298f489d2c5f0fec5fdd0cb1dcb665'
tree_sha='2c28e1be622da361be74f93caf60731efd8a400f'
snapshot_path=ROOT/'near-complete-posterior-upload-parent.json'
snapshot=json.loads(snapshot_path.read_text())
assert snapshot['head']==snapshot['commit']['sha']==ref
assert snapshot['commit']['tree']['sha']==snapshot['tree']['sha']==tree_sha
assert not snapshot['tree'].get('truncated',False)
tree={x['path']:x for x in snapshot['tree']['tree']}
own='research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/'
peer='research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/'
rows=[
('CT.md','native-unweighted-followup/sources/CT.md',own+'component-containment-and-reflected-hilbert-tails.md',243,'fresh full'),
('CT-review.md','native-unweighted-followup/sources/CT-review.md',own+'review-component-containment-and-reflected-hilbert-tails.md',296,'fresh full'),
('localized-source-extinction-clock.md',None,own+'localized-source-extinction-clock.md',308,'fresh full; immutable GET'),
('review-localized-source-extinction-clock.md',None,own+'review-localized-source-extinction-clock.md',316,'fresh full; immutable GET'),
('FE.md','shared-avoidance-review/critical-passage-sources/FE.md',own+'fixed-source-current-exhaustion.md',215,'fresh full'),
('FE-review.md','shared-avoidance-review/critical-passage-sources/FE-review.md',own+'review-fixed-source-current-exhaustion.md',139,'fresh full'),
('HSA.md','original-q-spatial-occupation-followup/sources/HSA.md',peer+'hit-source-anchor-payment-batch29.md',309,'fresh full'),
('HSA-review.md','original-q-spatial-occupation-followup/sources/HSA-review.md',peer+'review-hit-source-anchor-payment-batch29.md',252,'fresh full'),
('BAC.md','original-q-spatial-occupation-followup/sources/BAC.md',peer+'branch-root-amplitude-compression-batch30.md',350,'fresh full'),
('BAC-review.md','original-q-spatial-occupation-followup/sources/BAC-review.md',peer+'review-branch-root-amplitude-compression-batch30.md',251,'fresh full'),
('PCC.md','own110-core-response-intake/sources/common-prefix-core-response-capture.md',own+'common-prefix-core-response-capture.md',384,'retained full own110; freshly redisplayed LF150-195 only'),
('PCC-review.md','own110-core-response-intake/sources/review-common-prefix-core-response-capture.md',own+'review-common-prefix-core-response-capture.md',137,'retained full own110'),
('OQ.md','core-tail-followup/original-query-occupation-and-polynomial-core-cost.md',own+'original-query-occupation-and-polynomial-core-cost.md',192,'retained full; reader is author; no new review'),
('OQ-review.md','original-q-occupation-continuation-review/review-original-query-occupation-and-polynomial-core-cost.md',own+'review-original-query-occupation-and-polynomial-core-cost.md',165,'retained full SO preparation')]
sources=[]
for name,old,remote,LF,scope in rows:
    target=HERE/'sources'/name
    if old:
        b=(ROOT/old).read_bytes()
        if target.exists():assert target.read_bytes()==b
        else:target.write_bytes(b)
    else:
        reply=json.loads((HERE/'responses'/(name+'.json')).read_text())
        assert not reply.get('isError',False)
        b=reply['structuredContent']['content'].encode()
        assert reply['structuredContent']['sha']==identity(b)['git_blob']
        assert target.read_bytes()==b
    ident=identity(b);entry=tree[remote]
    assert ident['LF']==LF and entry['sha']==ident['git_blob'] and entry['size']==len(b),(name,ident,entry)
    sources.append(dict(local_path='sources/'+name,original_local_path=str(ROOT/old) if old else None,repository_path=remote,fixed_ref=ref,true_tree=tree_sha,reading=scope,tree_entry=entry,**ident))
nav=ROOT/'original-q-spatial-occupation-followup/bac-hsa-intake.md'
(HERE/'sources'/'SO-author-bac-hsa-intake.md').write_bytes(nav.read_bytes())
assert nav.read_bytes().count(b'\n')==23
sources.append(dict(local_path='sources/SO-author-bac-hsa-intake.md',original_local_path=str(nav),reading='fresh full 23 LF; navigation only, no borrowed source reading',**identity(nav.read_bytes())))
dump('source-ledger.json',dict(reader='/root/transport_review',kind='bounded source preparation, not a new proof/review',source_full_fresh_LF=2679,source_fresh_selected_PCC_LF=46,navigation_fresh_full_LF=23,retained_full_PCC_LF=521,retained_full_OQ_LF=357,retained_counts_not_added_to_fresh=True,sources=sources,snapshot=dict(path=str(snapshot_path),**identity(snapshot_path.read_bytes())),no_new_snapshot_GET=True))
dump('primary-scope.json',dict(url='https://arxiv.org/html/1912.07973v4',version='v4 17 June 2021',web_calls=4,commands=5,actual_targeted_reading=[
 dict(section='3.2',renderer_lines=[328,344],formulas='(3.7)-(3.11), footnote 3',tool_ref='turn101view0',scope='two-current fixed-source limit and switching; no 4D scaling import'),
 dict(section='5.1',renderer_lines=[651,679],formulas='Proposition 5.1, (5.2)-(5.4)',tool_ref='turn99view1',scope='MMS statement and immediate comparison'),
 dict(section='5.3',renderer_lines=[825,872],formulas='Theorem 5.6 (5.24) and displayed proof',tool_ref='turn100view0',scope='d>2, beta<=beta_c, integer-scale sliding; upstream proofs not freshly completely read')],
 initial_open='turn98view0 header and navigation; not a full 1681-line read',find_response='turn99view0/turn99view1',source_of_statement='Primary official arXiv article',byte_capture='No claim of full HTML/PDF bytes or full-paper hash; no full primary body republished',fresh_ADS_full_read=False,fresh_full_spectral_transfer_audit=False))
dump('execution-and-roles.json',dict(new_review_votes=0,new_ancestor_review_votes=0,mathematical_programs=0,received_helpers_executed=0,immutable_source_GETs=2,web_calls=4,web_commands=5,repository_writes=0,remote_writes=0,Forum_bodies_read=0,Forum_posts=0,unfrozen_RM_read=False,reader_ancestor_roles=['OQ author','FF author','KR author','RH author','AH author','SO reviewer'],scope='CT/XC/FE existing proof premises and HSA/BAC residual comparison; no new theorem or current-source fee paid',identity_work='All Python through uv run --no-project python; own newly written metadata script only',events=['Two source navigations referenced nonexistent optional metadata filenames, returned file-not-found; no new reading claimed.', 'Unfrozen memo first draft had one JS-escaped backspace in beta and two missing qquad slashes; corrected before freezing. Navigation memo line count corrected from provisional32 to actual23. No frozen or source text changed.'],old_packets_unchanged=True))
for p in [HERE/'memo.md']:
    b=p.read_bytes();assert not [x for x in b if x<32 and x not in (9,10)]
assert sum(x['LF'] for x in sources[:10])==2679
assert not (HERE/'freeze.json').exists()
objects=[dict(path=str(p.relative_to(HERE)),**identity(p.read_bytes())) for p in sorted(HERE.rglob('*')) if p.is_file() and p!=HERE/'freeze.json']
dump('freeze.json',dict(schema='PCC-complete-component-and-amplitude-source-preparation-v1',status='BOUNDED_SOURCE_PREPARATION_NOT_A_NEW_REVIEW',reader='/root/transport_review',unit='Ising 3.3.3',main=dict(path='memo.md',**identity((HERE/'memo.md').read_bytes())),bound_count=len(objects),packet_count=len(objects)+1,objects=objects,new_review_votes=0,mathematical_programs=0))
print(json.dumps(dict(main=identity((HERE/'memo.md').read_bytes()),freeze=identity((HERE/'freeze.json').read_bytes()),files=len(objects)+1,bound=len(objects)),indent=2))
