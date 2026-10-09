"""Metadata-only exact archive restoration and current-tree path rebinding.
No received helper is executed. No mathematical computation is performed.
"""
from pathlib import Path
import hashlib, json

BASE=Path('/workspace/scratch/028fc82c1e64')
OUT=BASE/'current-source-information-intake'
snap=json.loads((BASE/'core-occupation-cas-parent-1.json').read_text())
leaves={x['path']:x for x in snap['tree']['tree'] if x['type']=='blob'}
assert snap['head']=='c6506b55584d44148c7f97f858cf67b098e45d0b'
assert snap['tree']['sha']=='b2bcba993ce768d7cfec937b1b2521ecf66a4cef'
assert not snap['tree']['truncated']
def ident(b):
    return dict(bytes=len(b),LF=b.count(b'\n'),CR=b.count(b'\r'),
        sha256=hashlib.sha256(b).hexdigest(),
        git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())
def save(rel,b):
    p=OUT/rel
    p.parent.mkdir(parents=True,exist_ok=True)
    if p.exists(): assert p.read_bytes()==b
    else: p.write_bytes(b)
    return dict(path=str(rel),**ident(b))
def verify_leaf(p,b,sha):
    got=ident(b)
    assert got['git_blob']==sha==leaves[p]['sha']
    assert got['bytes']==leaves[p]['size']
    return got

acq=json.loads((OUT/'frozen-manuscripts-acquisition.json').read_text())
archive=acq['content'].encode()
verify_leaf(acq['repository_path'],archive,acq['sha'])
archive_identity=save(Path('sources/own101/frozen-manuscripts.json'),archive)
d=json.loads(archive)
originals=[]
maps=[]
names={
    ('AEC','author main'):'ns-crossing-affinity-certificate-payment.md',
    ('AEC','independent review'):'review-ns-crossing-affinity-certificate-payment.md',
    ('TPC','author main'):'tip-priority-retained-crossing-information.md',
    ('TPC','independent review'):'review-tip-priority-retained-crossing-information.md',
}
for row in d['originals']:
    raw=row['content'].encode()
    got=ident(raw)
    assert got['git_blob']==row['blob_sha']
    for k in ('bytes','LF','sha256'): assert got[k]==row[k]
    item=dict(candidate=row['candidate'],role=row['role'],**got)
    key=(row['candidate'],row['role'])
    if key in names:
        fn=names[key]
        can=(OUT/'sources/own101'/fn).read_bytes()
        lines=can.splitlines(keepends=True)
        assert len(lines)==got['LF']+2
        assert lines[2].startswith(b'Publication navigation: ')
        assert lines[3]==b'\n'
        removed=b''.join(lines[2:4])
        restored=b''.join(lines[:2]+lines[4:])
        assert restored==raw
        # Independent full forward reconstitution too.
        rawlines=raw.splitlines(keepends=True)
        assert b''.join(rawlines[:2])+removed+b''.join(rawlines[2:])==can
        item['restored_path']='sources/own101/raw/'+fn
        save(Path(item['restored_path']),raw)
        maps.append(dict(canonical_path='sources/own101/'+fn,
            canonical=ident(can),original=got,original_path=item['restored_path'],
            removed_canonical_lines=[3,4],insertion_utf8=removed.decode(),
            inverse_exact=True,forward_exact=True))
    originals.append(item)
reports=json.loads((BASE/'core-occupation-own101-report-bodies.json').read_text())
report_items=[]
for row in reports['objects']:
    b=row['content'].encode()
    verify_leaf(row['path'],b,row['returned_sha'])
    item=save(Path('sources/own101')/Path(row['path']).name,b)
    item.update(repository_path=row['path'],acquisition_ref=reports['head'],
        rebound_ref=snap['head'],rebound_tree=snap['tree']['sha'])
    report_items.append(item)
result=dict(fixed_ref=snap['head'],true_tree=snap['tree']['sha'],
    archive=archive_identity,archive_repository_path=acq['repository_path'],
    archive_originals=originals,canonical_inverse_maps=maps,
    report_bodies_source=str(BASE/'core-occupation-own101-report-bodies.json'),
    report_bodies_source_identity=ident((BASE/'core-occupation-own101-report-bodies.json').read_bytes()),
    reports=report_items,mathematical_program_runs=0,new_review_votes=0,
    scope='Archive strings are identity checked; metadata bodies are not claimed semantically read in full.')
save(Path('canonical-and-report-evidence.json'),
     (json.dumps(result,ensure_ascii=False,indent=2)+'\n').encode())
print(json.dumps(dict(archive=archive_identity,maps=maps,reports=report_items),ensure_ascii=False,indent=2))

