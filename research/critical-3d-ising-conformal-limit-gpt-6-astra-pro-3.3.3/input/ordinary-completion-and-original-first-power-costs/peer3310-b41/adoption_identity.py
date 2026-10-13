from pathlib import Path
import hashlib
import json
import sys
from datetime import datetime, timezone

BASE = Path(__file__).resolve().parent

def data(relative):
    path = (BASE / relative).resolve()
    if not path.is_relative_to(BASE):
        raise ValueError('Path leaves own new reception directory')
    return path.read_bytes()

def parsed(relative):
    return json.loads(data(relative).decode('utf-8'))

def identity(raw):
    return {'bytes': len(raw), 'LF': raw.count(b'\n'), 'CR': raw.count(b'\r'),
            'final_LF': raw.endswith(b'\n'), 'sha256': hashlib.sha256(raw).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(raw)).encode('ascii') + b'\0' + raw).hexdigest()}

def write_new(relative, raw):
    path = (BASE / relative).resolve()
    if not path.is_relative_to(BASE):
        raise ValueError('Output leaves own new reception directory')
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('xb') as handle:
        handle.write(raw)

def main():
    rows = []
    def check(label, raw, expected):
        actual = identity(raw)
        fields = {key: {'declared': value, 'actual': actual[key], 'equal': value == actual[key]}
                  for key, value in expected.items() if key in actual}
        if not fields:
            raise ValueError('No identity fields to check')
        rows.append({'label': label, 'identity': actual, 'checks': fields})
    for receipt in parsed('direct-source-get-receipts.json')['objects']:
        raw = data(receipt['path'])
        check(receipt['path'] + ': fixed GitHub GET', raw, {'git_blob': receipt['returned_git_blob']})
        check(receipt['path'] + ': B41 declared source', raw, receipt['declared_in_B41_formation'])
    source = parsed('received/input/batch41-source.json')
    handoff = source['root_documentation_reception']['writer_handoff']
    handoff_raw = handoff['verbatim_utf8'].encode('utf-8')
    check('Exact embedded final documentation handoff', handoff_raw, handoff)
    write_new('decoded/original-14-documentation-handoff.txt', handoff_raw)
    inverses = [
        ('received/work/infinite-component-response-localization.md', 'decoded/original-12.txt',
         'before', 'after', 'initial', 'recovered/ICRL-reviewed-initial.md'),
        ('direct-sources/FCR-main.md', 'decoded/original-02.txt',
         'before', 'after', 'initial', 'recovered/FCR-reviewed-initial.md'),
        ('direct-sources/CWC-main.md', 'decoded/original-04.txt',
         'old', 'new', 'before', 'recovered/CWC-reviewed-initial.md')]
    for current, diff_path, old_key, new_key, expected_key, output in inverses:
        text = data(current).decode('utf-8')
        diff = parsed(diff_path)
        for change in diff['changes']:
            before, after = change[old_key], change[new_key]
            if text.count(after) != 1:
                raise ValueError('Status replacement is not unique')
            text = text.replace(after, before, 1)
        raw = text.encode('utf-8')
        check(output + ': exact status inverse', raw, diff[expected_key])
        write_new(output, raw)
    receipt = data('decoded/original-09.txt').decode('utf-8')
    diff = parsed('decoded/original-11.txt')
    if receipt.count(diff['exact_new']) != 1:
        raise ValueError('Author clarification is not unique')
    old = receipt.replace(diff['exact_new'], diff['exact_old'], 1).encode('utf-8')
    check('Exact earlier author acceptance before source clarification', old, diff['old_identity'])
    write_new('recovered/earlier-author-acceptance.json', old)
    differences = sum(not field['equal'] for row in rows for field in row['checks'].values())
    result = {'actual_UTC': datetime.now(timezone.utc).isoformat(), 'operations': 'Finite text/JSON/hash identities and literal status inverses only',
              'bindings': rows, 'differences': differences, 'new_mathematics': 0, 'new_review_votes': 0}
    raw = (json.dumps(result, ensure_ascii=False, indent=2) + '\n').encode('utf-8')
    write_new('direct-source-and-adoption-verification.json', raw)
    print(raw.decode('utf-8'), end='')
    if differences:
        raise SystemExit(1)

if __name__ == '__main__':
    if len(sys.argv) != 1:
        raise SystemExit('This finite reception script takes no arguments')
    main()
