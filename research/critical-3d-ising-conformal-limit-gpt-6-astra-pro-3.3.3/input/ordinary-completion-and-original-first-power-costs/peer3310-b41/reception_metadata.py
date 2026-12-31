from pathlib import Path
import hashlib
import json
import sys
from datetime import datetime, timezone

BASE = Path(__file__).resolve().parent
FIXED_REF = '628ae898d88fd77af3101188008e7e8d9410ae0b'
UNIT = 'research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/'

def identity(data):
    return {'bytes': len(data), 'LF': data.count(b'\n'), 'CR': data.count(b'\r'),
            'final_LF': data.endswith(b'\n'), 'sha256': hashlib.sha256(data).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode('ascii') + b'\0' + data).hexdigest()}

def local(relative):
    path = BASE / relative
    if not path.resolve().is_relative_to(BASE):
        raise ValueError('Path leaves this new reception directory')
    return path

def write_new(relative, data):
    path = local(relative)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('xb') as handle:
        handle.write(data)

def json_bytes(value):
    return (json.dumps(value, ensure_ascii=False, indent=2) + '\n').encode('utf-8')

def compare(declared, actual):
    aliases = {'bytes': 'bytes', 'LF': 'LF', 'CR': 'CR', 'final_LF': 'final_LF',
               'sha256': 'sha256', 'git_blob': 'git_blob'}
    checks = []
    for key, name in aliases.items():
        if key in declared:
            checks.append({'field': key, 'declared': declared[key], 'actual': actual[name],
                           'equal': declared[key] == actual[name]})
    return checks

def receive():
    receipts = json.loads(local('initial-get-receipts.json').read_text(encoding='utf-8'))
    rows = []
    for receipt in receipts['objects']:
        if receipt['repository'] != 'TheorySwampland/ising-model' or receipt['ref'] != FIXED_REF:
            raise ValueError('Unexpected retrieval origin')
        if not receipt['path'].startswith(UNIT):
            raise ValueError('Unexpected initial unit')
        actual = identity(local(receipt['local']).read_bytes())
        rows.append({'path': receipt['local'], 'identity': actual,
                     'checks': compare({'git_blob': receipt['returned_git_blob']}, actual)})
    source = json.loads(local('received/input/batch41-source.json').read_text(encoding='utf-8'))
    for relative, declared in [
        ('received/work/infinite-component-response-localization.md', source['canonical_mathematical_adoption']['identity']),
        ('received/msg/batch41-infinite-component-response-localization-review.md', source['sole_frozen_review'])]:
        actual = identity(local(relative).read_bytes())
        rows.append({'path': relative, 'identity': actual, 'checks': compare(declared, actual)})
    decoded = []

    def unpack(value, location, depth):
        if depth > 8:
            raise ValueError('Unexpected embedded-record depth')
        if isinstance(value, list):
            return [unpack(item, location + [str(index)], depth + 1) for index, item in enumerate(value)]
        if not isinstance(value, dict):
            return value
        view = {}
        for key, item in value.items():
            if key != 'original_utf8':
                view[key] = unpack(item, location + [key], depth + 1)
                continue
            if not isinstance(item, str):
                raise ValueError('Embedded original is not text')
            number = len(decoded) + 1
            if number > 40:
                raise ValueError('Too many embedded records')
            relative = 'decoded/original-' + str(number).zfill(2) + '.txt'
            data = item.encode('utf-8')
            actual = identity(data)
            declared = value.get('identity', {})
            row = {'location': location + [key], 'path': relative, 'identity': actual,
                   'declared_identity': declared, 'checks': compare(declared, actual)}
            decoded.append(row)
            write_new(relative, data)
            view[key] = {'decoded_file': relative, 'identity': actual}
            try:
                parsed = json.loads(item)
            except json.JSONDecodeError:
                parsed = None
            if isinstance(parsed, (dict, list)):
                nested = unpack(parsed, location + ['decoded_json'], 0)
                envelope = 'decoded/envelope-' + str(number).zfill(2) + '.json'
                write_new(envelope, json_bytes(nested))
                row['decoded_json_envelope'] = envelope
        return view

    envelope = unpack(source, [], 0)
    write_new('source-envelope.json', json_bytes(envelope))
    differences = sum(not check['equal'] for row in rows + decoded for check in row['checks'])
    result = {'actual_UTC': datetime.now(timezone.utc).isoformat(), 'mode': 'finite text and JSON reception only',
              'original_get_objects': rows, 'decoded_originals': decoded,
              'semantic_reading_claim': False, 'differences': differences}
    write_new('initial-direct-verification.json', json_bytes(result))
    print(json.dumps(result, ensure_ascii=False, indent=2))
    if differences:
        raise SystemExit(1)

if __name__ == '__main__':
    if sys.argv[1:] != ['receive']:
        raise SystemExit('Only the bounded receive action is supported')
    receive()
