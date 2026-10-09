import json, hashlib
from pathlib import Path
B=Path(__file__).resolve().parent
W=B.parent
def identity(raw):
    return dict(bytes=len(raw), LF=raw.count(b'\n'), CR=raw.count(b'\r'), sha256=hashlib.sha256(raw).hexdigest(),git_blob=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest())
checks=[]
for key,src,pin in [('author',W/'general-mark-natural-kernel-followup','9df6f8897f825966196ca61968af75460710d4c6530333cac7370af18ff5dc93'),('independent-preparation',W/'general-mark-natural-kernel-review/source-preparation','d9d7c14bac9dcb7e73c32d0a718ff259cc2198e68de4ec552c56b5aa1b95dba1')]:
    f=src/'freeze.json'; assert identity(f.read_bytes())['sha256']==pin
    d=json.loads(f.read_text()); paths=[x['path'] for x in d['objects']]+['freeze.json']
    assert set(paths)=={str(q.relative_to(src)) for q in src.rglob('*') if q.is_file()}
    for row in d['objects']:
        got=identity((src/row['path']).read_bytes())
        assert all(got[k]==row[k] for k in got),(key,row['path'])
    for path in paths:
        q=B/'archive'/key/path;q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes((src/path).read_bytes())
        assert q.read_bytes()==(src/path).read_bytes()
    checks.append({'packet':key,'source':str(src),'files':len(paths),'bound':len(d['objects']),'freeze':identity(f.read_bytes()),'all_members_and_copies_equal':True})
ledger=json.loads((W/'general-mark-natural-kernel-followup/source-preparation/source-identities.json').read_text())
sourcechecks=[]
for row in ledger['sources']:
    a=(W/'general-mark-natural-kernel-followup/source-preparation'/row['copy']).read_bytes();b=Path(row['original']).read_bytes();assert a==b
    got=identity(a);assert all(got[k]==row[k] for k in got)
    sourcechecks.append({'key':row['key'],'original':row['original'],**got,'original_copy_equal':True})
fresh={'WS':[[1,210]],'WS-review':[[1,104]],'GW':[[1,125]],'GW-review':[[1,100]],'H':[[1,165]],'H-review':[[1,125],[288,307]],'SSW':[[145,245]],'SSW-review':[[55,93]]}
assert sum(b-a+1 for ranges in fresh.values() for a,b in ranges)==989
evidence={'reviewer':'transport_review','verdict':'PASS','mandatory_corrections':0,'new_GN_review_votes':1,'new_ancestor_votes':0,'author_proof_contribution':False,'candidate_preparation_frozen_before_handoff':True,'packets':checks,'sources':sourcechecks,'reading':{'main_full_LF':170,'request_full_LF':14,'author_history_full_LF':11,'author_selfcheck_full_LF':15,'author_freeze_full_LF':297,'author_source_identity_full_LF':359,'prior_independent_preparation_fresh_displayed_LF':1403,'prior_independent_preparation_retained_LF':738,'posthandoff_source_ranges':fresh,'posthandoff_source_distinct_displayed_LF':989,'posthandoff_SSW_overlap_repeat_LF':4,'combined_distinct_source_displayed_LF':2392,'remaining_disjoint_PCC_SSW_retained_LF':598,'deeper_primary_or_full_GW_H_review_not_claimed':True},'execution':{'mathematical_programs':0,'received_helpers_executed':0,'new_remote_GETs_for_GN':0,'new_primary_calls':0,'self_written_uv_metadata_this_review':1,'self_written_uv_metadata_prior_preparation':1,'review_metadata_failures':0,'separate_peer335_intake_not_premise':True},'roles':['GN foundation sole new author; root question/old locator only','transport prior AR/GM/BI/MI/LM/HR author and other old review roles; no new ancestor vote','source-thread actor names not equated across sessions'],'external_full_paper_cache_in_package':False}
(B/'evidence.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
objects=[]
for q in sorted(B.rglob('*')):
    if q.is_file() and q.name!='freeze.json':objects.append({'path':str(q.relative_to(B)),**identity(q.read_bytes())})
# Include archived freeze files as well; only the final top-level freeze is excluded.
objects=[{'path':str(q.relative_to(B)),**identity(q.read_bytes())} for q in sorted(B.rglob('*')) if q.is_file() and q!=B/'freeze.json']
out={'verdict':'PASS','mandatory_corrections':0,'unit':'Ising 3.3.3','original_problem':'OPEN','reviewer':'transport_review','new_review_votes':1,'new_ancestor_votes':0,'math_programs':0,'received_helpers':0,'metadata_successes_this_review':1,'metadata_failures_this_review':0,'bound_count':len(objects),'total_files':len(objects)+1,'objects':objects}
(B/'freeze.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
for row in objects:assert identity((B/row['path']).read_bytes())=={k:row[k] for k in identity(b'')}
print(json.dumps({'packets':checks,'main':identity((B/'review-general-mark-overlap-and-gaussian-record-approximation.md').read_bytes()),'freeze':identity((B/'freeze.json').read_bytes()),'files':len(objects)+1,'bound':len(objects)},indent=2))
