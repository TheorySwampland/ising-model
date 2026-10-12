"""Root-owned metadata verifier and additive transport for absolute-path freezes.

No mathematical checking, received-code execution, or remote mutation.
"""

import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path


WORKSPACE = Path('/workspace/scratch/028fc82c1e64').resolve()
UNTOUCHED = WORKSPACE / 'ising-model'
FIELDS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')


def identity(data):
    return {'bytes': len(data), 'LF': data.count(b'\n'),
            'CR': data.count(b'\r'), 'final_LF': data.endswith(b'\n'),
            'sha256': hashlib.sha256(data).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode()
                                    + b'\0' + data).hexdigest()}


def safe(value):
    path = Path(value)
    if not path.is_absolute():
        path = WORKSPACE / path
    if path.is_symlink():
        raise ValueError('Symlink not allowed')
    path = path.resolve()
    if not path.is_relative_to(WORKSPACE) or path.is_relative_to(UNTOUCHED):
        raise ValueError('Outside current isolated work or old workspace')
    return path


def verify(manifest, expected_sha256):
    manifest = safe(manifest)
    raw = manifest.read_bytes()
    stamp = identity(raw)
    if stamp['sha256'] != expected_sha256:
        raise ValueError('Manifest identity mismatch')
    record = json.loads(raw)
    rows = record['bound_objects']
    seen = set()
    verified = []
    for row in rows:
        path = safe(row['path'])
        if path in seen:
            raise ValueError('Duplicate absolute binding')
        seen.add(path)
        actual = identity(path.read_bytes())
        if not any(k in row for k in ('sha256', 'git_blob')):
            raise ValueError('Missing bound digest')
        bad = {k: [row[k], actual[k]] for k in FIELDS
               if k in row and row[k] != actual[k]}
        if bad:
            raise ValueError(json.dumps({'path': str(path), 'mismatches': bad}))
        verified.append({'original_path': str(path), **actual})
    return raw, stamp, verified


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('action', choices=('verify', 'wrap'))
    parser.add_argument('manifest')
    parser.add_argument('expected_sha256')
    parser.add_argument('--output')
    args = parser.parse_args()
    raw, stamp, rows = verify(args.manifest, args.expected_sha256)
    result = {'original_manifest': str(safe(args.manifest)),
              'original_freeze': stamp, 'checked_files': len(rows),
              'mismatches': 0, 'scope': 'Exact declared absolute bindings only',
              'mathematical_program': False, 'remote_mutation': False}
    if args.action == 'wrap':
        if not args.output:
            raise ValueError('New transport directory required')
        output = safe(args.output)
        if output.exists():
            raise ValueError('Transport directory already exists')
        output.mkdir(parents=True)
        payloads = {'original-freeze.json': raw}
        mappings = []
        for index, row in enumerate(rows, 1):
            source = Path(row['original_path'])
            relative = 'objects/' + f'{index:03d}-' + source.name
            data = source.read_bytes()
            if identity(data) != {k: row[k] for k in FIELDS}:
                raise ValueError('Source changed during transport assembly')
            payloads[relative] = data
            mappings.append({'path': relative, **row})
        mapping = {'kind': 'Additive exact-byte map; original author freeze unchanged',
                   **result, 'objects': mappings,
                   'transport_helper': {'path': str(Path(__file__).resolve()),
                                        **identity(Path(__file__).read_bytes())}}
        payloads['transport-map.json'] = (json.dumps(mapping, indent=2)
                                          + '\n').encode()
        payloads['README.md'] = (
            '# Exact-byte transport of an absolute-path freeze\n\n'
            'This root-created container preserves every declared source byte and '
            'the complete original manifest. Numbered copies are mapped to their '
            'original absolute paths in transport-map.json. The original manifest '
            'has not been rewritten into a new author object.\n\n'
            'The container freeze certifies these copies only. It adds no proof, '
            'source-reading identity, review, acceptance, or vote. Original pending '
            'status and source scope remain as recorded at their actual times. '
            'Current adoption is documented separately.\n'
        ).encode()
        bound = []
        for name, data in payloads.items():
            path = output / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
            if path.read_bytes() != data:
                raise ValueError('Copy readback mismatch')
            bound.append({'path': name, **identity(data)})
        frozen = {'kind': 'Root exact-byte transport freeze, no new vote',
                  'created_utc': datetime.now(timezone.utc).isoformat(),
                  'original_manifest_identity': stamp,
                  'original_bound_count': len(rows),
                  'bound_files': bound, 'mismatches': 0}
        body = (json.dumps(frozen, indent=2) + '\n').encode()
        (output / 'transport-freeze.json').write_bytes(body)
        result.update({'output': str(output), 'transport_bound_count': len(bound),
                       'transport_freeze': identity(body)})
    print(json.dumps(result))


if __name__ == '__main__':
    main()
