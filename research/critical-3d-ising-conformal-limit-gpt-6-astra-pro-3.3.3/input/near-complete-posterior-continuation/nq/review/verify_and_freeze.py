from pathlib import Path
from datetime import datetime,timezone
import json,hashlib
ROOT=Path('/workspace/scratch/028fc82c1e64')
AUTHOR=ROOT/'near-complete-quadratic-followup'
PREP=ROOT/'near-complete-even-review/source-preparation'
DEST=ROOT/'near-complete-even-continuation-review'
def ident(b):
    return {'bytes':len(b),'LF':b.count(b'\n'),'CR':b.count(b'\r'),
      'sha256':hashlib.sha256(b).hexdigest(),
      'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}
def writej(p,o):p.write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n')
def packet(src,dst,sha):
    raw=(src/'freeze.json').read_bytes()
    assert ident(raw)['sha256']==sha
    f=json.loads(raw);actual={str(p.relative_to(src)) for p in src.rglob('*') if p.is_file()}
    assert actual=={r['path'] for r in f['objects']}|{'freeze.json'}
    for row in f['objects']:
        m=ident((src/row['path']).read_bytes())
        assert all(m[k]==row[k] for k in m),row['path']
    for rel in sorted(actual):
        b=(src/rel).read_bytes();p=dst/rel
        assert not p.exists()
        p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b)
    return {'source_directory':str(src),'freeze':ident(raw),'bound_verified':len(f['objects']),
       'complete_original_files_preserved':len(actual)}
evidence=[
 packet(AUTHOR,DEST/'author-packet','43602c5ae4ada351c2e575d074a4aff5f8961b6f301c3671feeedbdd1e4ab9cf'),
 packet(PREP,DEST/'source-preparation','eb0912151391d537e1c421bdd857269779f014fa702de1378df54d703d0d032c')]
rows=[]
for row in json.loads((AUTHOR/'sources-and-scope.json').read_text())['sources']:
    b=(AUTHOR/row['path']).read_bytes();m=ident(b)
    assert all(m[k]==row[k] for k in m)
    assert b==Path(row['copied_from']).read_bytes()
    prepared=PREP/'sources'/Path(row['path']).name
    if prepared.exists():assert prepared.read_bytes()==b
    other=ROOT/'near-complete-hessian-followup'/row['path']
    if row['label'] in ('WTC','WTC-review','SQ'):
        assert other.read_bytes()==b
    rows.append({'label':row['label'],'path':row['path'],**m,
       'recorded_original_equal':True,'independent_preparation_copy_equal':prepared.exists(),
       'prior_NC_read_copy_equal':row['label'] in ('WTC','WTC-review','SQ')})
assert len(rows)==13
assert sum(r['independent_preparation_copy_equal'] for r in rows)==10
review=DEST/'review-supported-source-quadratics-in-near-complete-records.md'
b=review.read_bytes();b.decode('utf-8')
assert not any(c<32 and c not in (9,10) for c in b)
writej(DEST/'identity-evidence.json',{'packets':evidence,'source_equalities':rows,
 'mathematical_program_runs':0,'received_helper_executions':0,
 'candidate':ident((AUTHOR/'supported-source-quadratics-in-near-complete-records.md').read_bytes())})
writej(DEST/'reading-execution-and-roles.json',{'reviewer':'transport_review','author':'foundation_audit',
 'verdict':'PASS','mandatory_corrections':0,
 'old_roles':['AH author','RH author','OQ author','RG author','BS coauthor','NC independent reviewer'],
 'new_NQ_proof_contribution':False,'candidate_first_read_after_old_preparation_freeze':True,
 'root_role':'New NQ research direction/scope only as frozen ledger; root remains substantive old NC coauthor.',
 'candidate_fresh_full_LF':241,'candidate_and_administrative_excluded_from_source_totals':True,
 'fresh_full_source_LF':779,'retained_full_source_LF':1713,'retained_selected_SQ_LF':48,
 'fresh_selected_within_retained_LF':359,'complete_source_corpus_LF':2492,
 'fresh_preparation_selected':{'AE.md':[[19,144]],'NC.md':[[96,195]]},
 'fresh_posthandoff_selected':{'AE.md':[[161,215]],'WTC.md':[[107,137]],'PAT.md':[[15,61]]},
 'additional_retained_complete':['WTC.md LF1–188','WTC-review.md LF1–68'],
 'retained_SQ_scope':[[108,155]],'DSS_primary_scope':'Retained exact prior official v3 Cor1.3 check; no new web open here.',
 'new_independent_NQ_review_votes':1,'new_ancestor_votes':0,
 'mathematical_programs':0,'received_helper_executions':0,
 'own_metadata_script_successful_calls':1,'own_metadata_script_failed_calls':0,
 'new_public_web_searches':0,'new_repository_remote_GETs':0,
 'remote_mutations':0,'old_packet_mutations':0,
 'author_searches':'Two author snippet searches preserved, zero adopted theorem; not counted as reviewer reading or execution.',
 'verification':'Analytic reconstruction of all NQ1–26 and prose. Hashes/copies are provenance, not mathematical experiments.'})
objects=[{'path':str(p.relative_to(DEST)),**ident(p.read_bytes())}
 for p in sorted(DEST.rglob('*')) if p.is_file() and p!=DEST/'freeze.json']
writej(DEST/'freeze.json',{'unit':'Ising 3.3.3','label':'Complete NQ-v1 nonauthor review',
 'created_utc':datetime.now(timezone.utc).isoformat(),'reviewer':'transport_review','author':'foundation_audit',
 'verdict':'PASS','mandatory_corrections':0,'mandatory_mathematical_corrections':0,
 'mandatory_scope_normalization_limit_attribution_corrections':0,
 'candidate':ident((AUTHOR/'supported-source-quadratics-in-near-complete-records.md').read_bytes()),
 'author_freeze':ident((AUTHOR/'freeze.json').read_bytes()),
 'new_independent_NQ_review_votes':1,'new_ancestor_review_votes':0,'mathematical_program_runs':0,
 'all_author_files_preserved':26,'all_preparation_files_preserved':20,
 'bound_object_count':len(objects),'total_files_including_freeze':len(objects)+1,'objects':objects})
for name in (review.name,'freeze.json'):
    print(json.dumps({'path':str(DEST/name),**ident((DEST/name).read_bytes())}))
print(json.dumps({'files':len(objects)+1,'bound':len(objects),'source_equalities':len(rows)}))
