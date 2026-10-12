"""Seal root's read MCE candidate; metadata only and never a mathematical test."""

import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path


BASE = Path(__file__).resolve().parent


def ident(data):
    return {'bytes':len(data),'LF':data.count(b'\n'),'CR':data.count(b'\r'),
            'final_LF':data.endswith(b'\n'),'sha256':hashlib.sha256(data).hexdigest(),
            'git_blob':hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()}


def main():
    freeze = BASE/'candidate-freeze.json'
    if freeze.exists():
        raise ValueError('Candidate already frozen')
    inventory = json.loads((BASE/'final-source-inventory.json').read_bytes())
    for row in inventory['sources']:
        local = BASE/row['path']
        data = local.read_bytes()
        actual = ident(data)
        if data != Path(row['original_path']).read_bytes():
            raise ValueError('Source no longer matches original')
        if any(actual[k] != row[k] for k in actual if k in row):
            raise ValueError('Source inventory identity mismatch')
    manuscript = BASE/'current-certificate-exponential-tail-and-density-cost.md'
    text = manuscript.read_text()
    tags = re.findall(r'\\tag\{(MCE\d+)\}',text)
    if tags != [f'MCE{k}' for k in range(1,28)]:
        raise ValueError('Formula-label coverage mismatch; metadata only')
    if not (BASE/'author-readback-record.md').is_file():
        raise ValueError('Actual self-readback record missing')
    files = sorted(p for p in BASE.rglob('*') if p.is_file())
    bound = []
    for path in files:
        if path.is_symlink() or not path.resolve().is_relative_to(BASE):
            raise ValueError('Unsafe candidate path')
        data = path.read_bytes()
        data.decode('utf-8')
        bound.append({'path':path.relative_to(BASE).as_posix(), **ident(data)})
    record = {'unit':'Ising 3.3.3','version':'MCE-v1','author':'/root',
              'status':'Author-frozen; complete independent review requested; no MCE verdict',
              'frozen_at_utc':datetime.now(timezone.utc).isoformat(),
              'main':{'path':manuscript.name,**ident(manuscript.read_bytes())},
              'formula_tags':tags,'complete_review_groups':10,
              'independent_preparation_freeze_sha256':'6ff609126103a349ddf1ddd028fa466219f5f8a86eec72d1095c36dcd43dcdf5',
              'mpc_source_review_sha256':'7c27b837a2d6c5c2307b305e326850ce061c8ace2cf6f1141e8f2707a19961d9',
              'source_count':len(inventory['sources']),'bound_files':bound,
              'bound_count':len(bound),'mismatches':0,'original_problem':'OPEN',
              'mathematical_program':False,'received_helper_execution':False,
              'remote_mutation':False}
    raw = (json.dumps(record,indent=2)+'\n').encode()
    freeze.write_bytes(raw)
    for row in bound:
        if ident((BASE/row['path']).read_bytes()) != {k:row[k] for k in ident(b'')}:
            raise ValueError('Post-freeze binding changed')
    print(json.dumps({'freeze':ident(raw),'main':record['main'],
                      'bound_count':len(bound),'mismatches':0,
                      'frozen_at_utc':record['frozen_at_utc']}))


if __name__ == '__main__':
    main()
