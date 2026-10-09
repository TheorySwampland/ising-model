"""Reviewer-written identity/copy operation only; no mathematical computation."""
from pathlib import Path
import hashlib
import json

BASE = Path('/workspace/scratch/028fc82c1e64')
OUT = Path(__file__).resolve().parent

def identity(p):
    b = p.read_bytes()
    return dict(bytes=len(b), LF=b.count(b'\n'), CR=b.count(b'\r'),
                sha256=hashlib.sha256(b).hexdigest(),
                git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())

def preserve(rel, dest, pin):
    root = BASE / rel
    f = root / 'freeze.json'
    assert identity(f)['sha256'] == pin, (rel, 'freeze identity')
    manifest = json.loads(f.read_text())
    entries = manifest['objects']
    expected = {x['path'] for x in entries} | {'freeze.json'}
    found = {p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file()}
    assert found == expected, (rel, 'inventory', found ^ expected)
    for e in entries:
        got = identity(root / e['path'])
        assert all(got[k] == e[k] for k in got), (rel, e['path'], got)
    records = []
    for name in sorted(found):
        src = root / name
        target = OUT / dest / name
        target.parent.mkdir(parents=True, exist_ok=True)
        assert not target.exists(), target
        target.write_bytes(src.read_bytes())
        assert target.read_bytes() == src.read_bytes()
        records.append(dict(path=name, **identity(src)))
    return dict(original=str(root), archive=dest, total_files=len(found),
                bound_count=len(entries), freeze=identity(f), objects=records,
                verification='all bound identities and exact inventory; byte-exact archive; originals unchanged')

packets = [
    preserve('whole-defect-pinned-remainder-followup', 'author-v1',
             '5ef665bf83f64c85f3f5165f90ca4e14177a7880e094296cf02d1dfc1114cfc1'),
    preserve('whole-defect-pinned-remainder-review/source-preparation', 'independent-source-preparation',
             '24fc628c02d7255489c424fc7293ac8df2615be9592be296ddd5daeaba715eb2'),
]
(OUT / 'initial-identity-evidence.json').write_text(json.dumps(dict(
    operation='reviewer self-written metadata operation 1, success; no mathematical program',
    packets=packets), indent=2)+'\n')
print(json.dumps([dict(archive=p['archive'], total_files=p['total_files'], bound_count=p['bound_count'], freeze_sha256=p['freeze']['sha256']) for p in packets], indent=2))
