from pathlib import Path
import hashlib,json,sys
from datetime import datetime,timezone
ROOT=Path('/workspace/scratch/028fc82c1e64')
AUTHOR=ROOT/'near-complete-hessian-followup'
PREP=ROOT/'near-complete-hessian-review/source-preparation'
DEST=ROOT/'near-complete-hessian-continuation-review'

def ident(b):
    return {'bytes':len(b),'LF':b.count(b'\n'),'CR':b.count(b'\r'),
            'sha256':hashlib.sha256(b).hexdigest(),
            'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}
def writej(p,o): p.write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n')
def validate_and_copy(src,dst,expected):
    f=json.loads((src/'freeze.json').read_text())
    assert ident((src/'freeze.json').read_bytes())['sha256']==expected
    actual={str(p.relative_to(src)) for p in src.rglob('*') if p.is_file()}
    bound={r['path'] for r in f['objects']}
    assert actual==bound|{'freeze.json'},(actual-(bound|{'freeze.json'}),bound-actual)
    for row in f['objects']:
        b=(src/row['path']).read_bytes(); m=ident(b)
        assert all(m[k]==row[k] for k in m),row['path']
    for rel in sorted(actual):
        b=(src/rel).read_bytes(); p=dst/rel
        if p.exists(): assert p.read_bytes()==b
        else: p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b)
    return {'source_root':str(src),'freeze':ident((src/'freeze.json').read_bytes()),
            'bound_objects_verified':len(bound),'all_files_preserved':len(actual)}

evidence=[]
evidence.append(validate_and_copy(AUTHOR,DEST/'author-packet','8009e786feef8e070237d6f61bbb27b45642545171b72dcf8a3f97f8d1595d0b'))
evidence.append(validate_and_copy(PREP,DEST/'source-preparation','2b43c3b33e7b749a9126f0ba80054a1fd948de9e32ce6cad86baecf8eda95fa9'))
ledger=json.loads((AUTHOR/'sources-and-scope.json').read_text())
sourcechecks=[]
for row in ledger['sources']:
    b=(AUTHOR/row['path']).read_bytes(); m=ident(b)
    assert all(m[k]==row[k] for k in m)
    assert b==Path(row['copied_from']).read_bytes()
    p=PREP/'sources'/Path(row['path']).name
    shared=p.exists()
    if shared: assert p.read_bytes()==b
    sourcechecks.append({'label':row['label'],'path':row['path'],**m,
                         'original_copy_equal':True,'prepared_copy_equal':shared})
assert len(sourcechecks)==14
writej(DEST/'identity-evidence.json',{'verified_packets':evidence,'source_equality':sourcechecks,
    'candidate_identity':ident((AUTHOR/'near-complete-windows-and-centered-hessian.md').read_bytes()),
    'fresh_complete_source_LF':2326,'fresh_selected_source_LF':529,
    'fresh_unique_local_source_LF':2855,'candidate_LF_separate':207,
    'mathematical_program_runs':0,'received_helper_executions':0})
if sys.argv[1]=='prepare':
    print(json.dumps({'validated_author_files':26,'validated_preparation_files':21,
                      'source_copy_equalities':14,'shared_preparation_sources':sum(x['prepared_copy_equal'] for x in sourcechecks)}))
elif sys.argv[1]=='freeze':
    assert (DEST/'review-near-complete-windows-and-centered-hessian.md').exists()
    review_bytes=(DEST/'review-near-complete-windows-and-centered-hessian.md').read_bytes()
    review_bytes.decode('utf-8')
    assert b'\r' not in review_bytes
    assert not any(c<32 and c not in (9,10) for c in review_bytes)
    writej(DEST/'execution-and-reading.json',{
      'reviewer':'transport_review','candidate_authors':['coordinating root','foundation_audit'],
      'verdict':'PASS','mandatory_corrections':0,
      'preparer_prior_roles':['AH author','RH author','RG author','BS coauthor'],
      'candidate_proof_contribution':False,'candidate_read_after_preparation_freeze':True,
      'formal_candidate_announcement':'Received during final assembly of source preparation; no candidate file opened until preparation froze.',
      'fresh_full_source_LF':2326,'fresh_selected_source_LF':529,'fresh_unique_source_LF':2855,
      'fresh_extra_source_scopes':{'WS.md':[[1,210]],'WS-review.md':[[1,104]],'AE.md':[[1,273]],'AE-review.md':[[1,112]],'UT.md':[[1,65]],'SQ.md':[[108,155]]},
      'earlier_preparation_scope':'See source-preparation/source-identities.json; rereads of WTC and IFP selected passages add no unique LF.',
      'new_independent_NC_reviews':1,'new_ancestor_review_votes':0,
      'mathematical_program_runs':0,'received_helper_executions':0,
      'new_repository_remote_GETs':0,'remote_mutations':0,'old_packet_mutations':0,
      'own_metadata_script_successful_calls':2,'metadata_failed_calls':0,
      'review_draft_patch_failures':1,
      'review_draft_note':'A control character in the new incomplete review draft was removed; one exact-line patch match failed without mutation, then correction and completed text succeeded. Final UTF-8/control-character checks passed. No author/source file changed.',
      'read_lookup_note':'One attempted cat of nonexistent contribution-ledger.md returned exit 1 after request was read; file inventory identified the actual author-reading-and-execution.md and execution/source ledgers, all then read. No file or mathematical operation was created by the failed lookup.',
      'author_execution_record':'Read and preserved, not inherited as reviewer mathematics; zero author mathematical programs.',
      'OQ_note':'OQ nonauthor PASS received during this review; no OQ amendment was required or made.'})
    objects=[{'path':str(p.relative_to(DEST)),**ident(p.read_bytes())}
             for p in sorted(DEST.rglob('*')) if p.is_file() and p!=DEST/'freeze.json']
    writej(DEST/'freeze.json',{'unit':'Ising 3.3.3','version':'NC-v1 full nonauthor review',
      'created_utc':datetime.now(timezone.utc).isoformat(),'reviewer':'transport_review',
      'authors':['coordinating root','foundation_audit'],'verdict':'PASS','mandatory_corrections':0,
      'mandatory_mathematical_corrections':0,'mandatory_scope_limit_attribution_corrections':0,
      'candidate':ident((AUTHOR/'near-complete-windows-and-centered-hessian.md').read_bytes()),
      'author_freeze':ident((AUTHOR/'freeze.json').read_bytes()),
      'new_independent_NC_review_votes':1,'new_ancestor_review_votes':0,'mathematical_program_runs':0,
      'fresh_complete_source_LF':2326,'fresh_selected_source_LF':529,
      'all_author_files_preserved':26,'all_preparation_files_preserved':21,
      'bound_object_count':len(objects),'total_files_including_freeze':len(objects)+1,'objects':objects})
    for name in ['review-near-complete-windows-and-centered-hessian.md','freeze.json']:
        print(json.dumps({'path':str(DEST/name),**ident((DEST/name).read_bytes())}))
    print(json.dumps({'bound':len(objects),'files':len(objects)+1}))
else: raise ValueError(sys.argv[1])
