"""Verify exact handoff source bytes. Explicit --apply <id> expands one group.

Default verification writes nothing. Expansion refuses differing existing files.
Run with uv run --offline python checks/restore_handoff_sources.py.
"""
from __future__ import annotations
import argparse, base64, hashlib, json, lzma
from pathlib import Path, PurePosixPath
UNIT = Path(__file__).resolve().parents[1]
MANIFEST = UNIT/'input/recovery/manifest.json'


def blob(data: bytes) -> str:
    return hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()


def checked_bundle(manifest: dict) -> dict[str, list[tuple[Path, bytes]]]:
    payload=manifest['payload']; encoded=[]
    if payload['codec']!='lzma+base64':
        raise ValueError('unsupported recovery codec')
    for part in payload['parts']:
        rel=PurePosixPath(part['path'])
        if rel.is_absolute() or '..' in rel.parts or not str(rel).startswith('input/recovery/'):
            raise ValueError('unsafe payload path')
        raw=(UNIT/str(rel)).read_bytes()
        if len(raw)!=part['bytes'] or hashlib.sha256(raw).hexdigest()!=part['sha256']:
            raise ValueError('payload part hash mismatch')
        encoded.append(raw.strip())
    packed=base64.b64decode(b''.join(encoded),validate=True)
    raw=lzma.decompress(packed,memlimit=256*1024*1024)
    if len(raw)!=payload['uncompressed_bytes'] or hashlib.sha256(raw).hexdigest()!=payload['sha256']:
        raise ValueError('recovery payload hash mismatch')
    rows=json.loads(raw); contents={p:text.encode() for p,text in rows}
    if len(contents)!=len(rows):
        raise ValueError('duplicate payload path')
    specs={r['path']:r for r in manifest['members']}
    if len(specs)!=len(manifest['members']) or set(specs)!=set(contents):
        raise ValueError('recovery member inventory mismatch')
    result={}; all_paths=set()
    for group in manifest['groups']:
        if group['id'] in result:
            raise ValueError('duplicate recovery group')
        files=[]
        for p in group['files']:
            rel=PurePosixPath(p)
            if rel.is_absolute() or '..' in rel.parts or rel.parts[0] not in {'work','checks','input','output'}:
                raise ValueError('unsafe restoration path')
            if p in all_paths:
                raise ValueError('duplicate group member')
            all_paths.add(p); data=contents[p]; f=specs[p]
            if len(data)!=f['bytes'] or blob(data)!=f['git_blob'] or hashlib.sha256(data).hexdigest()!=f['sha256']:
                raise ValueError('member hash mismatch: '+p)
            dest=UNIT.joinpath(*rel.parts)
            if UNIT not in dest.resolve().parents:
                raise ValueError('restoration path escapes unit')
            files.append((dest,data))
        result[group['id']]=files
    if all_paths!=set(contents):
        raise ValueError('ungrouped member')
    return result


def main() -> None:
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--apply',help='Expand one exact recovery group ID.')
    ap.add_argument('--include-quarantined',action='store_true',help='Allow expansion, not certification, of the historical uniqueness draft.')
    args=ap.parse_args(); manifest=json.loads(MANIFEST.read_text()); verified=checked_bundle(manifest)
    if args.apply:
        if args.apply not in verified:
            raise ValueError('unknown recovery group')
        if args.apply=='overlap-boundary-historical' and not args.include_quarantined:
            raise ValueError('historical uniqueness draft is quarantined; read input/recovery/README.md')
        for p,data in verified[args.apply]:
            if p.exists() and p.read_bytes()!=data:
                raise ValueError('refusing to overwrite '+str(p.relative_to(UNIT)))
        for p,data in verified[args.apply]:
            if not p.exists():
                p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(data)
    print(json.dumps({'verified_groups':len(verified),'verified_files':sum(map(len,verified.values())),
                      'expanded':args.apply,'scope':'Exact byte recovery only; no proof or claim promotion.'},indent=2))

if __name__=='__main__':
    main()
