import json,hashlib
from pathlib import Path
B=Path(__file__).resolve().parent
def ident(raw):
    return {'bytes':len(raw),'lf':raw.count(b'\n'),'cr':raw.count(b'\r'),'sha256':hashlib.sha256(raw).hexdigest(),'git_blob':hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()}
def matches(raw,row):
    got=ident(raw);assert all(got[k]==row[k] for k in got),(got,row)
    return got
response=json.loads((B/'acquisition/source-response.json').read_text())
raw=response['structuredContent']['content'].encode();d=json.loads(raw)
p=B/'sources/input/batch36-source.json';p.write_bytes(raw)
snap_path=B.parent/'natural-prefix-errors-and-deficit-scale-preparation-parent.json';snap=json.loads(snap_path.read_text());entries={x['path']:x for x in snap['tree']['tree']}
prefix='research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/'
ids=json.loads((B/'source-identities.json').read_text())
path='input/batch36-source.json';leaf=entries[prefix+path];x=ident(raw)
assert x['git_blob']==leaf['sha']==response['structuredContent']['sha'];assert x['bytes']==leaf['size']
ids['sources'].append({'path':prefix+path,'local':'sources/'+path,**x,'tree_leaf':leaf})
ids['snapshot_read_scope']='head, commit.tree, tree.truncated, eight exact selected leaves; no other body or new whole-tree GET claimed'
(B/'source-identities.json').write_text(json.dumps(ids,ensure_ascii=False,indent=2)+'\n')
raw_ids=[]
for key,r in d['records'].items():
    got=matches(r['body'].encode(),r['original_identity']);raw_ids.append({'key':key,**got,'raw_string_identity_verified':True,'full_semantic_read':False})
audit=json.loads((B/'sources/input/batch36-source-binding-audit.json').read_text())
matches(raw,audit['source_identity'])
copychecks=[]
for r in d['adopted_math']['canonical_copies']:
    got=matches((B/'sources'/r['canonical_path']).read_bytes(),r);copychecks.append({'path':r['canonical_path'],**got})
for k,path in [('ms_author_freeze','work/nonisolated-root-score-payment.md'),('rm_author_freeze','work/root-mass-relative-propagation.md')]:
    f=json.loads(d['records'][k]['body']);matches((B/'sources'/path).read_bytes(),f['main'])
draft=d['records']['report_author_draft']['body'];assembly=json.loads(d['records']['assembly_freeze']['body']);s=draft
for sub in assembly['report_status_substitutions']:
    assert s.count(sub['old'])==1;s=s.replace(sub['old'],sub['new'])
published=(B/'sources/output/batch-36.md').read_text();assert s==published
for sub in reversed(assembly['report_status_substitutions']):
    assert s.count(sub['new'])==1;s=s.replace(sub['new'],sub['old'])
assert s==draft
changed=[i for i,(a,b) in enumerate(zip(draft.splitlines(),published.splitlines()),1) if a!=b];assert changed==[7,276]
review=(B/'sources/work/review-batch-36.md').read_bytes();marker='# 第36批完整采纳审查：Phase 1\n'.encode();assert review.count(marker)==1
suffix=review[review.index(marker):];matches(suffix,audit['phase1_body_suffix']['identity'])
selected_audit=['schema','unit','created_utc','status','source_identity','final_report_review_identity','author_freeze_identity','assembly_identity','source_freeze_identity','phase1_body_suffix','known_changed_artifacts_excluding_audit_self','historical_status_and_failures','execution','original_goal_solved']
selection={'audit':{k:audit[k] for k in selected_audit},'source_adopted_math':d['adopted_math'],'source_report_status_transform':d['report_status_transform'],'selected_record_fields':{}}
spec={'ms_author_source':['main_read_history','author_roles'],'ms_author_freeze':['main','history','roles'],'rm_author_source':['initial_candidate_and_revision','contributions'],'rm_author_freeze':['main','authors','author_side_checker'],'assembly_freeze':['report_status_substitutions','four_exact_copies']}
for k,ks in spec.items():v=json.loads(d['records'][k]['body']);selection['selected_record_fields'][k]={x:v[x] for x in ks}
(B/'selected-source-fields.json').write_text(json.dumps(selection,ensure_ascii=False,indent=2)+'\n')
ev={'kind':'bounded_readonly_intake_not_math_review','head':ids['head'],'tree':ids['tree'],'new_review_votes':0,'read_full_LF':1450,'math_main_review_full_LF':915,'metadata_semantics':'selected only; 14 embedded body identities all verified but not inherited as semantic full reading','raw_record_identities':raw_ids,'four_declared_original_copy_pins':copychecks,'report_changed_lines':changed,'report_inverse_exact':True,'report_review_phase1_exact_suffix':ident(suffix),'GET_execution':{'successes':9,'commit':1,'files':8,'failed_recursive_tree':1,'failure':'Transport closed','total_attempted':10},'self_written_uv_metadata':{'successes':10,'failures':0,'structure_or_selected_field_inspections':8,'initial_source_binding':1,'final_mapping_and_freeze':1},'math_programs':0,'received_helpers':0,'repo_or_remote_mutations':0,'Forum_or_AGENTS2_bodies_read':False,'path_history':['Initial na-preparation-parent.json ls failed; rg did not locate it.','Root corrected locator to natural-prefix-errors-and-deficit-scale-preparation-parent.json.','Fixed commit GET already succeeded; recursive tree GET failed; corrected saved snapshot used for selected path identities, not called a fresh complete tree GET.'],'GN_review_separate':'GN handoff interrupted intake; GN completed and frozen independently. Its metadata and proof are not this source premise.'}
(B/'evidence.json').write_text(json.dumps(ev,ensure_ascii=False,indent=2)+'\n')
objs=[{'path':str(q.relative_to(B)),**ident(q.read_bytes())} for q in sorted(B.rglob('*')) if q.is_file() and q!=B/'freeze.json']
(B/'freeze.json').write_text(json.dumps({'status':'bounded readonly intake complete','original_problem':'OPEN','new_review_votes':0,'math_programs':0,'received_helpers':0,'bound_count':len(objs),'total_files':len(objs)+1,'objects':objs},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'main':ident((B/'intake.md').read_bytes()),'freeze':ident((B/'freeze.json').read_bytes()),'files':len(objs)+1,'bound':len(objs)},indent=2))
