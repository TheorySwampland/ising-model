"""Root LQP binding map assembly; immutable copies and actual fixed remote leaf evidence."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

W=Path('/workspace/scratch/028fc82c1e64')
D=W/'oct11-root-continuation'
R=D/'lqp-root-intake'
U='research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3'
data=json.loads((D/'lqp-mapping-candidates.json').read_bytes())
ob=json.loads((R/'publication-preparation-observation.json').read_bytes())

def identity(path):
    b=Path(path).read_bytes()
    b.decode('utf-8')
    return dict(bytes=len(b),LF=b.count(b'\n'),CR=b.count(b'\r'),final_LF=b.endswith(b'\n'),
        sha256=hashlib.sha256(b).hexdigest(),
        git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())

assert data['original_binding_count']==290 and data['resident_original_count']==48
assert len(ob['old_reference_checks'])==15 and not ob['old_reference_errors']
assert ob['own_sha']=='11a829e7d54b535a1338720701e2716aa55ac50c'
remote={r['original_resolved_path']:r for r in ob['old_reference_checks']}
targets={}
extras=[]
for path,row in data['native_objects'].items():
    assert identity(path)==row['expected_identity']
    targets[path]=dict(unit_destination=row['unit_destination'],local_exact_target_evidence=path,
        reference_kind='this_batch',mapping_basis='Exact resident path in its unchanged original packet')
    extras.append(dict(source=row['source'],destination=row['unit_destination'],
        role='Unchanged original '+row['packet']+' resident object; original headers and helpers preserved',
        expected=row['expected_identity']))
copies={}
for row in data['external_paths']:
    path=row['original_resolved_path']
    assert identity(path)==row['expected_identity']
    if not row['new_copy_required']:
        rec=remote[path]
        assert rec['path']==U+'/'+row['unit_destination']
        assert rec['returned_blob']==row['expected_identity']['git_blob']
        assert identity(row['local_exact_target_evidence'])==row['expected_identity']
        targets[path]=dict(unit_destination=row['unit_destination'],
            local_exact_target_evidence=row['local_exact_target_evidence'],reference_kind='previously_published',
            mapping_basis=row['identity_match_method'],prior_publication_evidence=row['prior_publication_evidence'],
            current_fixed_ref=rec['ref'],actual_current_returned_blob=rec['returned_blob'])
    else:
        name=row['expected_identity']['git_blob']+'-'+Path(path).name
        target=R/'referenced-objects'/name
        target.parent.mkdir(parents=True,exist_ok=True)
        b=Path(path).read_bytes()
        if target.exists():assert target.read_bytes()==b
        else:target.write_bytes(b)
        assert identity(target)==row['expected_identity']
        copies[str(target)]=dict(path=str(target),identity=row['expected_identity'])
        targets[path]=dict(unit_destination=data['package']+'/root/referenced-objects/'+name,
            local_exact_target_evidence=str(target),reference_kind='this_batch',
            mapping_basis='Exact standalone byte copy of this original external object; no whole ancestor package copied or replayed')
bindings=[]
for row in data['original_bindings']:
    target=targets[row['original_resolved_path']]
    assert identity(target['local_exact_target_evidence'])==row['expected_identity']
    bindings.append({**row,**target})
assert len(extras)==48 and len(bindings)==290
counts={kind:sum(r['reference_kind']==kind for r in bindings) for kind in ('this_batch','previously_published')}
result=dict(kind='Actual exact LQP original-binding publication map',actor='/root',unit='Ising 3.3.3',
    generated_utc=datetime.now(timezone.utc).isoformat(),original_packets=data['original_packets'],
    original_binding_count=290,resident_extras_count=48,original_bindings=bindings,
    publication_extra_files=extras,unique_external_paths=56,old_exact_paths=15,new_external_original_paths=41,
    exact_new_copy_files=list(copies.values()),reference_counts=counts,
    current_fixed_ref=ob['actual_ref']['object']['sha'],current_own_sha=ob['own_sha'],
    current_attachment_scope='15 actual fixed-reference complete UTF-8 file responses compared byte for byte, plus six complete nonrecursive tree frames and unchanged own tree; no full recursive own-tree response. The additional positive-route pause manifest is identity/history only, not a new proof or full ancestor replay; prior PCR acceptance keeps its completed root scope.',
    all_identity_and_fileset_differences=0,mathematical_programs=0,received_helper_execution_import_source=0,
    whole_ancestor_payload_sets_reexecuted=0,original_problem='OPEN')
target=R/'original-binding-publication-map.json'
with target.open('x') as h:h.write(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(dict(output=str(target),identity=identity(target),bindings=290,resident_extras=48,
    new_copy_files=len(copies),reference_counts=counts,differences=0)))

