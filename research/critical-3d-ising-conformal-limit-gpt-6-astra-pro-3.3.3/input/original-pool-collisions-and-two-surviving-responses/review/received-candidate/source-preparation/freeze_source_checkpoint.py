"""Self-written metadata freeze, no mathematical program or received helper."""
from pathlib import Path
import hashlib
import json
from datetime import datetime, timezone

out = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/qpf-geometric-response-route/source-preparation')
target = out/'preparation-freeze.json'
assert not target.exists()

def ident(p):
    b=p.read_bytes()
    b.decode('utf-8')
    return {'path':str(p),'bytes':len(b),'LF':b.count(b'\n'),'CR':b.count(b'\r'),
            'final_LF':b.endswith(b'\n'),'sha256':hashlib.sha256(b).hexdigest(),
            'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}

scope=json.loads((out/'source-scope.json').read_text())
external=[x['identity'] for x in scope['source_objects']]+scope['authorities']
for record in external:
    assert ident(Path(record['path']))==record
external.append(ident(out.parent/'formation-start.md'))
resident=[ident(p) for p in sorted(out.iterdir()) if p.is_file()]
bindings=[{'kind':'resident-source-checkpoint',**r} for r in resident]+[{'kind':'external-readonly-evidence',**r} for r in external]
freeze={'kind':'old-source checkpoint for author collision research, not candidate-blind review',
        'actor':'/root/source_response_route','frozen_utc':datetime.now(timezone.utc).isoformat(),
        'original_problem':'OPEN','candidate_verdict':None,'new_ancestor_votes':0,
        'formation_precision':scope['formation_precision'],
        'resident_bound':len(resident),'external_bound':len(external),'bound_count':len(bindings),
        'resident_files_including_freeze':[p.name for p in sorted(out.iterdir()) if p.is_file()]+[target.name],
        'self_written_UV_metadata_operation':2,'mathematical_programs':0,'received_helper_execution_import_source':0,
        'bound_objects':bindings}
target.write_text(json.dumps(freeze,ensure_ascii=False,indent=2)+'\n')
for row in bindings:
    expected={k:v for k,v in row.items() if k!='kind'}
    assert ident(Path(row['path']))==expected
assert set(p.name for p in out.iterdir() if p.is_file())==set(freeze['resident_files_including_freeze'])
print(json.dumps({'freeze':ident(target),'bound_count':len(bindings),'resident_files':len(resident)+1,'differences':[]},ensure_ascii=False))
