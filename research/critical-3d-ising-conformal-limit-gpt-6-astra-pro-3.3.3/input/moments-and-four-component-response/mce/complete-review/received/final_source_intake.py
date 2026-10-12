"""Root-only exact source copying and identity metadata; no mathematical test."""

import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path


BASE = Path(__file__).resolve().parent
ROOT = BASE.parent.parent


def ident(data):
    return {'bytes': len(data), 'LF': data.count(b'\n'), 'CR': data.count(b'\r'),
            'final_LF': data.endswith(b'\n'),
            'sha256': hashlib.sha256(data).hexdigest(),
            'git_blob': hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()}


def main():
    initial = json.loads((BASE/'initial-source-inventory.json').read_bytes())
    rows = []
    for row in initial['sources']:
        source = Path(row['original_path'])
        target = BASE/row['path']
        data = source.read_bytes()
        actual = ident(data)
        if target.read_bytes() != data or any(actual[k] != row[k] for k in actual if k in row):
            raise ValueError('Initial source changed: '+str(source))
        rows.append({**row, **actual})
    additions = [
        ('mpc-final-review.md','oct11-main-frontier-audit/mpc-review/complete-independent-review.md','7c27b837a2d6c5c2307b305e326850ce061c8ace2cf6f1141e8f2707a19961d9','Actual complete MPC review personally read; sole vote belongs to its reviewer.'),
        ('mpc-review-source-scope.md','oct11-main-frontier-audit/mpc-review/source-reading-and-scope.md','d6cde0116bfecf686ee1f55410eb8285ae10f67bf1fc4d72b5f317828f30e46e','Whole100 LF personally read; no inherited ancestor reading.'),
        ('mpc-review-execution.md','oct11-main-frontier-audit/mpc-review/contact-and-execution.md','8f1f9222960f32715f2b46c8dff7e75da33b79dd7d938920971bee00aacc4cfe','Whole60 LF personally read; reviewer execution distinct.'),
        ('mpc-review-formula-coverage.json','oct11-main-frontier-audit/mpc-review/formula-and-request-coverage.json','9e386144beeb152a2d1c9afd3aed99d3de93b7b14e29b6a0ca2ea45196bf8682','Whole364 LF personally read.'),
        ('mpc-review-source-coverage.json','oct11-main-frontier-audit/mpc-review/source-object-coverage.json','774dee8f9c949a68ed75071f9261471818aaaa9827aa9157fc598bd7f52082b7','Whole908 LF personally read; byte-only categories retained.'),
        ('mpc-review-freeze.json','oct11-main-frontier-audit/mpc-review/review-freeze.json','bea7b2c8b4c64db420866855a0e7090a790c581fb583ee89dc51fa47d4374c0b','Exact review identity; all67 original bound objects independently verified by root. This copied manifest is an external packet reference, not a claim that this source subset contains its whole packet.'),
        ('mpc-author-acceptance.md','oct11-selected-spin-route/mpc-review-author-acceptance/selected-author-acceptance.md','16e8ce2c762cc6abb3a92ef0eb9f8b3a2106ef7bbded3c0d2e4be880a4ec40e1','Whole15 LF actual author acceptance personally read; no new vote.'),
        ('mpc-acceptance-freeze.json','oct11-selected-spin-route/mpc-review-author-acceptance/acceptance-freeze.json','46c6b6adda0b3380cb0fa492a888dae56def742353ef076f1d6b75757f092432','Original absolute two-bound manifest independently verified, retained unchanged.'),
        ('mpc-source-clarification.md','oct11-selected-spin-route/fcc-source-clarification/selected-source-clarification.md','7704085f905bc8e82d0a4802ba68ee3f4e58bccde0b46094d79225128509aa84','Whole23 LF; resolved locator/count clarification. FCC body not adopted as a MCE premise.'),
        ('mpc-clarification-freeze.json','oct11-selected-spin-route/fcc-source-clarification/clarification-freeze.json','c48ef3674267355b17f1a17c1f85551a77cabf75f33ee726742f3261620e54eb','Original absolute two-bound manifest independently verified, retained unchanged.'),
    ]
    for name, original, sha, scope in additions:
        source = ROOT/original
        data = source.read_bytes()
        actual = ident(data)
        if actual['sha256'] != sha:
            raise ValueError('Supplemental source identity changed: '+original)
        target = BASE/'sources'/name
        if target.exists() and target.read_bytes() != data:
            raise ValueError('Different existing supplemental copy')
        if not target.exists():
            target.write_bytes(data)
        if target.read_bytes() != data:
            raise ValueError('Supplemental copy readback mismatch')
        rows.append({'path': 'sources/'+name, 'original_path': str(source),
                     'actual_reading_and_role': scope, **actual})
    result = {'kind':'MCE exact required sources after actual complete MPC disposition',
              'created_utc':datetime.now(timezone.utc).isoformat(),
              'source_count':len(rows), 'sources':rows,
              'initial_inventory_preserved':ident((BASE/'initial-source-inventory.json').read_bytes()),
              'scope':'21 exact source bodies/manifests; external freezes retain their own original paths. The full MPC author/review packages are separate objects and have not been silently redefined by this subset.',
              'mismatches':0, 'remote_mutation':False, 'mathematical_program':False}
    output = BASE/'final-source-inventory.json'
    if output.exists():
        raise ValueError('Final source inventory already exists')
    output.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'source_count':len(rows),'mismatches':0,'inventory':ident(output.read_bytes())}))


if __name__ == '__main__':
    main()
