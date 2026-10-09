"""Final metadata-only binding of the bounded P34/own101 intake."""
from pathlib import Path
import hashlib, json
from datetime import datetime, timezone

BASE=Path('/workspace/scratch/028fc82c1e64')
OUT=BASE/'current-source-information-intake'
def ident(b):
    return dict(bytes=len(b),LF=b.count(b'\n'),CR=b.count(b'\r'),
        sha256=hashlib.sha256(b).hexdigest(),
        git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())
def put(rel,obj):
    p=OUT/rel
    b=(json.dumps(obj,ensure_ascii=False,indent=2)+'\n').encode()
    if p.exists(): assert p.read_bytes()==b
    else: p.write_bytes(b)
snap_path=BASE/'core-occupation-cas-parent-1.json'
snap=json.loads(snap_path.read_text())
assert snap['head']=='c6506b55584d44148c7f97f858cf67b098e45d0b'
assert snap['commit']['tree']['sha']==snap['tree']['sha']=='b2bcba993ce768d7cfec937b1b2521ecf66a4cef'
assert snap['tree']['truncated'] is False
leaves={x['path']:x for x in snap['tree']['tree'] if x['type']=='blob'}
first=json.loads((OUT/'source-identities.json').read_text())
second=json.loads((OUT/'canonical-and-report-evidence.json').read_text())
selected=[]
for row in first['sources']+second['reports']:
    b=(OUT/row['path']).read_bytes()
    assert ident(b)=={k:row[k] for k in ident(b)}
    leaf=leaves[row['repository_path']]
    assert leaf['sha']==row['git_blob'] and leaf['size']==row['bytes']
    selected.append(dict(repository_path=row['repository_path'],**leaf))
arc=second['archive']
b=(OUT/arc['path']).read_bytes()
assert ident(b)=={k:arc[k] for k in ident(b)}
ap=second['archive_repository_path']
assert leaves[ap]['sha']==arc['git_blob'] and leaves[ap]['size']==arc['bytes']
selected.append(dict(repository_path=ap,**leaves[ap]))
for row in second['canonical_inverse_maps']:
    cb=(OUT/row['canonical_path']).read_bytes()
    rb=(OUT/row['original_path']).read_bytes()
    assert ident(cb)==row['canonical'] and ident(rb)==row['original']
    cl=cb.splitlines(keepends=True)
    assert b''.join(cl[:2]+cl[4:])==rb
    rl=rb.splitlines(keepends=True)
    assert b''.join(rl[:2])+row['insertion_utf8'].encode()+b''.join(rl[2:])==cb
scope=json.loads((OUT/'read-scope.json').read_text())
assert sum(x['LF'] for x in scope['fresh_full_texts'])==1782
for row in scope['fresh_full_texts']:
    assert (OUT/row['path']).read_bytes().count(b'\n')==row['LF']
put('snapshot-binding.json',dict(
    provided_snapshot=str(snap_path),snapshot_identity=ident(snap_path.read_bytes()),
    fixed_ref=snap['head'],commit_tree=snap['commit']['tree']['sha'],
    true_tree=snap['tree']['sha'],truncated=False,
    full_tree_entry_count=len(snap['tree']['tree']),selected_actual_leaves=selected,
    scope='Exact supplied full snapshot was loaded and selected path/size/blob rows checked. This is not a new remote commit/tree fetch or semantic all-repository audit.'))
put('execution-ledger.json',dict(
    mathematical_program_runs=0,new_independent_review_votes=0,
    mathematical_replays=0,simulations=0,enumerations=0,
    immutable_fetch_file_calls=8,all_returned_full_utf8=True,
    report_bodies_reused=2,
    metadata_python_invocations_successful_in_this_intake=5,
    metadata_invocations=[
      'materialize_sources.py: verify seven immutable bodies against supplied fixed snapshot; save exact source bytes and identities.',
      'Inline archive inspection: print top-level scope/role fields and eight identity rows; do not execute embedded code.',
      'Inline key inspection: original content field names and two saved report rows.',
      'bind_canonical_and_reports.py: eight original identities, four complete inverse/forward maps, two report rebinding checks.',
      'freeze_packet.py: final identity checks, source reading LF checks, minimal snapshot-binding, ledger and manifest.'
    ],
    unsuccessful_mathematical_runs=0,unsuccessful_metadata_python_runs=0,
    shell_text_reads='cat/sed/head/range reading only; these are not mathematical programs or additional mathematical tests.',
    limitations=['One initial broad concurrency-diff text output was truncated; no whole-diff semantic read is claimed.',
                 'No current proof/review/source object was edited.',
                 'No repository path, remote commit/tree/ref or outside recipient was written.',
                 'Only the new current-source-information-intake directory was written.'],
    recorded_after_checks_utc=datetime.now(timezone.utc).isoformat()))
objects=[]
for p in sorted(OUT.rglob('*')):
    if p.is_file() and p.name!='freeze.json':
        b=p.read_bytes()
        b.decode('utf-8')
        objects.append(dict(path=p.relative_to(OUT).as_posix(),**ident(b)))
freeze=dict(schema='readonly-intake-freeze-v1',unit='Ising 3.3.3',
    status='READ_ONLY_INTAKE_COMPLETE',mathematical_review_verdict=None,
    new_independent_review_votes=0,mathematical_program_runs=0,
    main='intake.md',fixed_ref=snap['head'],true_tree=snap['tree']['sha'],
    fresh_full_read_LF=1782,objects=objects,
    frozen_utc=datetime.now(timezone.utc).isoformat())
put('freeze.json',freeze)
print(json.dumps(dict(files_including_freeze=len(objects)+1,bound_objects=len(objects),
    main=ident((OUT/'intake.md').read_bytes()),
    freeze=ident((OUT/'freeze.json').read_bytes())),indent=2))

