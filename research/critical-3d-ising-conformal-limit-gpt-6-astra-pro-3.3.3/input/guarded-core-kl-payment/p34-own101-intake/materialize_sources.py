"""Identity-only materialization of immutable GitHub source bodies."""
from pathlib import Path
import hashlib
import json

BASE=Path('/workspace/scratch/028fc82c1e64')
OUT=BASE/'current-source-information-intake'
snap_path=BASE/'core-occupation-cas-parent-1.json'
snapshot=json.loads(snap_path.read_text())
assert snapshot['head']=='c6506b55584d44148c7f97f858cf67b098e45d0b'
assert snapshot['tree']['sha']==snapshot['commit']['tree']['sha']=='b2bcba993ce768d7cfec937b1b2521ecf66a4cef'
assert snapshot['tree']['truncated'] is False
leaves={x['path']:x for x in snapshot['tree']['tree'] if x['type']=='blob'}

def identity(b):
    return {'bytes':len(b),'LF':b.count(b'\n'),'CR':b.count(b'\r'),
            'sha256':hashlib.sha256(b).hexdigest(),
            'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}

def write_new(p,b):
    assert OUT in p.parents
    if p.exists():
        assert p.read_bytes()==b
    else:
        p.parent.mkdir(parents=True,exist_ok=True)
        p.write_bytes(b)

rows=json.loads((OUT/'acquisition.json').read_text())
result=[]
for row in rows:
    assert row['encoding']=='utf-8'
    b=row['content'].encode()
    got=identity(b)
    leaf=leaves[row['repository_path']]
    assert got['git_blob']==row['sha']==leaf['sha']
    assert got['bytes']==leaf['size']
    group='own101' if '-3.3.3/' in row['repository_path'] else 'P34'
    rel=Path('sources')/group/Path(row['repository_path']).name
    write_new(OUT/rel,b)
    result.append({'path':str(rel),'repository_path':row['repository_path'],
                   'ref':row['ref'],**got})
evidence={'fixed_ref':snapshot['head'],'true_tree':snapshot['tree']['sha'],
          'snapshot_file':str(snap_path),'snapshot_identity':identity(snap_path.read_bytes()),
          'tree_entries':len(snapshot['tree']['tree']),'untruncated':True,
          'sources':result,'mathematical_program_runs':0,
          'new_independent_review_votes':0}
write_new(OUT/'source-identities.json',(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n').encode())
print(json.dumps(result,ensure_ascii=False,indent=2))
