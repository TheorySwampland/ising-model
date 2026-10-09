"""Final identity-only freeze of the own102 bounded source intake."""
from pathlib import Path
import json,hashlib
from datetime import datetime,timezone
BASE=Path('/workspace/scratch/028fc82c1e64')
OUT=BASE/'own102-posterior-intake'
def ident(b):
    return dict(bytes=len(b),LF=b.count(b'\n'),CR=b.count(b'\r'),
        sha256=hashlib.sha256(b).hexdigest(),
        git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())
def put(rel,obj):
    p=OUT/rel;b=(json.dumps(obj,ensure_ascii=False,indent=2)+'\n').encode()
    if p.exists():assert p.read_bytes()==b
    else:p.write_bytes(b)
ev=json.loads((OUT/'identity-and-binding.json').read_text())
sp=BASE/'dp-plane-initial-parent.json';s=json.loads(sp.read_text())
assert ident(sp.read_bytes())==ev['supplied_snapshot_identity']
assert s['head']==ev['fixed_ref'] and s['tree']['sha']==ev['true_tree']
assert s['commit']['tree']['sha']==s['tree']['sha'] and not s['tree']['truncated']
leaves={r['path']:r for r in s['tree']['tree'] if r['type']=='blob'}
for row in ev['sources']:
    b=(OUT/row['path']).read_bytes();got=ident(b)
    for k in got:assert row[k]==got[k]
    r=leaves[row['repository_path']]
    assert r['sha']==got['git_blob'] and r['size']==got['bytes']
for row in ev['context_sources']:
    b=(OUT/row['path']).read_bytes();got=ident(b)
    for k in got:assert row[k]==got[k]
    assert Path(row['original_local_path']).read_bytes()==b
    assert ident(Path(row['bound_by']).read_bytes())==row['original_author_freeze_identity']
for row in ev['canonical_inverse_maps']:
    can=(OUT/row['canonical_path']).read_bytes()
    raw=(OUT/row['original']['path']).read_bytes()
    assert ident(can)==row['canonical']
    for k,v in ident(raw).items():assert row['original'][k]==v
    lines=can.splitlines(keepends=True)
    assert b''.join(lines[:2]+lines[4:])==raw
    rlines=raw.splitlines(keepends=True)
    assert b''.join(rlines[:2])+row['insertion_utf8'].encode()+b''.join(rlines[2:])==can
scope=json.loads((OUT/'read-scope.json').read_text())
assert sum(r['LF'] for r in scope['fresh_full_texts'])==1038
assert sum(r['selected_LF'] for r in scope['selected_texts'])==221
for r in scope['fresh_full_texts']:
    assert (OUT/r['path']).read_bytes().count(b'\n')==r['LF']
put('execution-ledger.json',dict(
    mathematical_program_runs=0,new_independent_review_votes=0,
    mathematical_replays=0,simulations=0,enumerations=0,
    immutable_fetch_file_calls=5,all_full_utf8=True,
    metadata_python_invocations_successful=2,
    metadata_invocations=[
      'materialize_and_bind.py: exact fixed-tree sources, four embedded original identities, two full canonical inverse/forward maps, three prior frozen context copies, PFT raw equivalence.',
      'freeze_packet.py: reverify pinned bodies/context immutability, semantic read LF totals and freeze packet.'
    ],
    failed_metadata_python_invocations=0,received_helper_executions=0,
    actual_text_reads='Four published canonical main/review/report/audit in full; RH full; PFT and BS selected ranges. rg output only locates or supplies narrow context.',
    remote_mutations=0,repository_mutations=0,
    only_written_directory=str(OUT),
    checks_complete_utc=datetime.now(timezone.utc).isoformat()))
objects=[]
for p in sorted(OUT.rglob('*')):
    if p.is_file() and p.name!='freeze.json':
        b=p.read_bytes();b.decode('utf-8')
        objects.append(dict(path=p.relative_to(OUT).as_posix(),**ident(b)))
put('freeze.json',dict(schema='readonly-intake-freeze-v1',unit='Ising 3.3.3',
    status='READ_ONLY_INTAKE_COMPLETE',main='intake.md',
    new_independent_review_votes=0,mathematical_program_runs=0,
    fixed_ref=ev['fixed_ref'],true_tree=ev['true_tree'],
    fresh_new_main_review_report_audit_LF=806,old_RH_fresh_full_LF=232,
    selected_LF=221,objects=objects,
    frozen_utc=datetime.now(timezone.utc).isoformat()))
print(json.dumps(dict(files_including_freeze=len(objects)+1,bound_objects=len(objects),
    main=ident((OUT/'intake.md').read_bytes()),freeze=ident((OUT/'freeze.json').read_bytes())),indent=2))

