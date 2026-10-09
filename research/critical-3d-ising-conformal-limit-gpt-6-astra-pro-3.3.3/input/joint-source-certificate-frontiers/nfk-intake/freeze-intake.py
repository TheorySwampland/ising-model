from pathlib import Path
import hashlib
import json

OUT=Path('/workspace/scratch/028fc82c1e64/own-natural-fk-prefix-intake')
assert not (OUT/'freeze.json').exists()

def ident(b):
    return {'bytes':len(b),'LF':b.count(b'\n'),'CR':b.count(b'\r'),
      'sha256':hashlib.sha256(b).hexdigest(),
      'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}

def write(name,obj):
    p=OUT/name
    assert not p.exists()
    p.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')

identities=json.loads((OUT/'acquisition-identities.json').read_bytes())
assert identities['actual_fixed_GETs']==9
for r in identities['records']:
    assert ident((OUT/r['local']).read_bytes())==r['identity']
snap=Path(identities['snapshot_path'])
assert ident(snap.read_bytes())==identities['snapshot_identity']
ledger=json.loads((OUT/'sources/source-identities.json').read_bytes())
assert (OUT/'sources/NFK.md').read_bytes()==ledger['canonical_maps'][0]['prefix_exact'].encode()+(OUT/'sources/author-frozen.md').read_bytes()
assert ident((OUT/'sources/NFK-review.md').read_bytes())['git_blob']==ledger['canonical_maps'][1]['source_blob']

# Correct the new, still-unfrozen intake projection only. Original source JSON is untouched.
p=OUT/'provenance-selected-fields.json'
projection=json.loads(p.read_bytes())
author=json.loads((OUT/'sources/author-metadata.json').read_bytes())
assert all(x['reading'] is None for x in projection['author_source_labels_and_read_claims'])
projection['author_source_labels_and_read_claims']=[{
    'label':x['label'],'path':x['path'],'own_read_as_recorded_by_source_author':x['own_read']
} for x in author['fresh_sources']]
projection['projection_field_correction']='Initial unpublished projection selected absent reading-field names and showed null; replaced before intake freeze by exact source own_read. No claim about author absence of reading was made.'
p.write_text(json.dumps(projection,ensure_ascii=False,indent=2)+'\n')

write('reading-scope-and-execution.json',{
 'kind':'bounded source intake, not mathematical review',
 'actor':'foundation_audit',
 'fixed_commit':'2a681a4494ab5998af53f098089fd44e6938eaac',
 'fixed_tree':'b5de58f9dc4706d468550140f8a1f8aec5a3022d',
 'fresh_complete':[{'path':'sources/NFK.md','ranges':[[1,246]]},
   {'path':'sources/NFK-review.md','ranges':[[1,108]]},
   {'path':'sources/report.md','ranges':[[1,74]]},
   {'path':'sources/postfreeze-b38-source-scope.md','ranges':[[1,93]]}],
 'fresh_distinct_complete_LF':521,
 'raw_author_proof_same_bytes_not_counted_twice':242,
 'canonical_administrative_prefix_LF':4,
 'metadata_semantic_scope':'Identity/map/role/chronology/status/declared-read scopes in exact saved projections; large JSON full-body fetch is not full semantic reading.',
 'new_ancestor_full_reads':0,
 'B38_source_603_LF_inherited':False,
 'B39_source_429_LF_inherited':False,
 'source_review_reported_vote':{'decision':'PASS','mandatory':0,'unresolved':0,'new_ticket_here':0},
 'new_math_theorems':0,'new_review_votes':0,'new_ancestor_votes':0,
 'actor_identity_rule':'Archived /root and other path labels retain their source-thread provenance; no automatic cross-thread actor identification.',
 'mathematical_programs':0,'enumerations':0,'received_helpers_executed':0,
 'selfwritten_uv_metadata_invocations':3,'fixed_ref_GET_successes':9,'fixed_ref_GET_failures':0,
 'output_display_truncations':2,'unresolved_display_truncations':0,
 'projection_field_selector_corrected_before_freeze':True,
 'source_author_historical_Arxiv_DisabledError_not_our_read':True,
 'Forum_bodies_read':0,'AGENTS2_read':False,'repo_remote_or_old_packet_mutations':0,
 'publication_object_scope':'Precommit only; not a postpublication receipt.',
 'original_goal':'OPEN'})

objects=[{'path':str(p.relative_to(OUT)),**ident(p.read_bytes())}
         for p in sorted(OUT.rglob('*')) if p.is_file()]
assert len(objects)==26, len(objects)
write('freeze.json',{'schema':'natural-fk-prefix-bounded-intake-v1',
 'fixed_commit':identities['fixed_ref'],'fixed_tree':identities['tree'],
 'bound_count':len(objects),'total_file_count':len(objects)+1,
 'new_review_votes':0,'new_math_theorems':0,'mathematical_programs':0,
 'received_helpers_executed':0,'objects':objects})
for o in objects:
    assert ident((OUT/o['path']).read_bytes())=={k:v for k,v in o.items() if k!='path'}
for r in identities['records']:
    assert ident((OUT/r['local']).read_bytes())==r['identity']
print(json.dumps({'status':'bounded intake frozen','files':len(objects)+1,'bound':len(objects),
 'intake':ident((OUT/'intake.md').read_bytes()),'freeze':ident((OUT/'freeze.json').read_bytes()),
 'new_review_votes':0,'mathematical_programs':0},indent=2))
