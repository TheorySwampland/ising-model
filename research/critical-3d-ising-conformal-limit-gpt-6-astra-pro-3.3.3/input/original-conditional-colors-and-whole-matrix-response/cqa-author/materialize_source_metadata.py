"""Selfwritten metadata-only source materialization; no source code is executed."""
from pathlib import Path
import datetime
import hashlib
import json

ROOT = Path('/workspace/scratch/028fc82c1e64/oct12-original-surplus-variance-route')
INPUT = ROOT / 'source-capture-input.json'


def identity(data):
    return {
        'bytes': len(data),
        'lf': data.count(b'\n'),
        'cr': data.count(b'\r'),
        'sha256': hashlib.sha256(data).hexdigest(),
        'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode('ascii') + b'\0' + data).hexdigest(),
    }


def main():
    raw_input = INPUT.read_bytes()
    packet = json.loads(raw_input)
    sources = ROOT / 'sources'
    sources.mkdir(exist_ok=True)
    ledger = []
    failures = []
    for entry in packet['objects']:
        name = entry['id']
        if not name or any(c not in 'abcdefghijklmnopqrstuvwxyz0123456789-' for c in name):
            raise ValueError('unsafe source identifier')
        data = entry['content'].encode('utf-8')
        meta = identity(data)
        target = sources / (name + '.md')
        if target.exists():
            raise FileExistsError(str(target))
        if meta['git_blob'] != entry['returned_sha']:
            failures.append(name + ': returned SHA')
        if entry['expected_blob'] and meta['git_blob'] != entry['expected_blob']:
            failures.append(name + ': fixed-ref leaf SHA')
        ledger.append({k: v for k, v in entry.items() if k != 'content'} | {
            'local_path': str(target), 'identity': meta,
        })
    if failures:
        raise ValueError('; '.join(failures))
    for entry, record in zip(packet['objects'], ledger):
        Path(record['local_path']).write_bytes(entry['content'].encode('utf-8'))
    canonical = []
    for name, expected in [('avc-main', 'cc4ae3857d85f2f73899bb1c0d3f52fcae1d228cc047e4160638e199e77ac213')]:
        source = sources / (name + '.md')
        lines = source.read_bytes().splitlines(keepends=True)
        data = b''.join(lines[:2] + lines[4:])
        meta = identity(data)
        if meta['sha256'] != expected:
            raise ValueError(name + ': exact reviewed body mismatch')
        target = sources / (name + '-reviewed-body.md')
        if target.exists():
            raise FileExistsError(str(target))
        target.write_bytes(data)
        canonical.append({'id': name, 'operation': 'remove only publication LF3-4; retain all other exact bytes',
                          'published_path': str(source), 'canonical_path': str(target), 'identity': meta})
    output = {
        'actor': packet['actor'], 'unit': packet['unit'],
        'materialized_at_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
        'input_identity': identity(raw_input), 'fixed_tree_chain': packet['tree_chain'],
        'source_objects': ledger, 'exact_reviewed_mappings': canonical,
        'failures': failures,
        'formation_checkpoint_identity': identity((ROOT / 'cqa-formation-checkpoint.md').read_bytes()),
        'scope': 'Hashes, UTF-8 byte preservation, fixed-reference identity comparisons, literal publication-header removal only. No mathematical execution.',
    }
    outpath = ROOT / 'source-register.json'
    if outpath.exists():
        raise FileExistsError(str(outpath))
    outpath.write_text(json.dumps(output, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(json.dumps({'source_objects': len(ledger), 'reviewed_mappings': len(canonical),
                      'failures': failures, 'source_register': str(outpath),
                      'formation_checkpoint_identity': output['formation_checkpoint_identity']}, ensure_ascii=False))


if __name__ == '__main__':
    main()
