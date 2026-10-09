"""Self-written final identity and scope metadata, no mathematics."""
from pathlib import Path
import json, hashlib
BASE = Path('/workspace/scratch/028fc82c1e64/own124-capped-terminal-intake')
assert not (BASE/'freeze.json').exists()

def identity(path):
    b=path.read_bytes(); b.decode('utf-8')
    return {'bytes':len(b),'LF':b.count(b'\n'),'CR':b.count(b'\r'),
      'sha256':hashlib.sha256(b).hexdigest(),
      'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}

def put(name, obj):
    (BASE/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')

source_rows=json.loads((BASE/'source-identities.json').read_text())
for row in source_rows:
    actual=identity(BASE/row['path'])
    assert all(actual[k]==row[k] for k in actual)

put('reading-scope.json', {
 'reader':'transport_review', 'purpose':'bounded source intake, not a complete new mathematical review',
 'fresh_full':[{'path':'sources/main.md','LF':209,'includes_native_v2_LF':205,'administrative_prefix_LF':4},
               {'path':'sources/review.md','LF':87},{'path':'sources/report.md','LF':74}],
 'unique_full_text_LF':370,
 'duplicates_not_double_counted':['native v2 body inside canonical main','archived review identical to canonical review'],
 'v1':'whole body retained and mechanically mapped; only exact changed prose/diff semantically read, not a separately claimed fresh full reading',
 'metadata_full_fields':['sources/v2-freeze.json'],
 'metadata_selected_fields':{
  'sources/source-identities.json':['frozen_objects','canonical_maps','review','actual_exposure_order','one_required_v1_clarification','literal_version_audit','source_read_boundaries','claims','execution','publication'],
  'sources/publication.json':['expected_parent','base_tree','preflight','proofs','canonical_maps','source_scope','execution','publication_status'],
  'sources/review-freeze.json':['reviewer','sole_author','verdict','review','author_objects','roles','version_audit','scope_clarification','proof_coverage','source_boundaries','execution'],
  'sources/v1-freeze.json':['author','status','contribution','checks','identity_protocol']},
 'additional_whole_read':['v1-to-v2.diff','mapping-verification.json','canonical-prefix.txt'],
 'ancestor_proofs':'no new complete ancestor proof reading; do not inherit recorded author/reviewer scopes',
 'external_primary_reads':0,'new_review_votes':0,'new_ancestor_votes':0,
 'role_identity':'CD source root/NI labels retain their own stream; not identified with present root/new_unit_intake by name'})
put('execution.json', {
 'readonly_GETs':12,'commit_GETs':1,'file_GETs':11,'GET_failures':0,
 'mathematical_programs':0,'symbolic_or_enumeration_programs':0,'received_helpers_executed':0,
 'self_written_uv_metadata_successes':3,'metadata_failures':0,
 'runs':['snapshot source path inventory','prepare-intake.py','freeze-intake.py'],
 'remote_mutations':0,'repository_mutations':0,'old_object_mutations':0,
 'forum_body_reads':0,'AGENTS2_body_reads':0,
 'source_historical_failures':'Earlier source author404 and store recovery are disclosed source history, not this intake execution',
 'snapshot_used':'joint-source-certificate-frontiers-navigation-race-parent.json',
 'no_external_primary_body_in_packet':True})
objects=[{'path':str(p.relative_to(BASE)),**identity(p)} for p in sorted(BASE.rglob('*'))
         if p.is_file() and p!=BASE/'freeze.json']
put('freeze.json', {
 'unit':'Ising 3.3.3','kind':'own124 CD-v2 bounded read-only intake',
 'fixed_commit':'bc175f5bff3d515466877fba44e8a886c1953bf3',
 'true_commit_tree':'48bce3fcb3eada0b64919cea5801f3bddf3645aa',
 'new_mathematical_review_votes':0,'new_ancestor_review_votes':0,
 'mathematical_programs':0,'received_helpers_executed':0,
 'bound_objects':len(objects),'total_files_including_freeze':len(objects)+1,
 'objects':objects})
print(json.dumps({'intake':identity(BASE/'intake.md'),'freeze':identity(BASE/'freeze.json'),
                  'bound_objects':len(objects),'total_files':len(objects)+1},indent=2))
