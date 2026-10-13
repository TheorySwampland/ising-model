from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

# Independently written supplementary byte/JSON bookkeeping for this review.
# It does not execute, import, transform, or copy any received program.
ROOT = Path('/workspace/scratch/028fc82c1e64')
OUT = ROOT / 'oct13-ordinary-completion-complete-review'
rows = {}
relations = []

def observe(path):
    path = Path(path)
    assert path.is_relative_to(ROOT)
    assert 'AGENTS2' not in path.name
    assert 'oct12-original-first-power-mixed-cost-route' not in path.parts
    data = path.read_bytes()
    data.decode('utf-8')
    value = {'path': str(path), 'bytes': len(data), 'lf': data.count(b'\n'),
             'cr': data.count(b'\r'), 'final_lf': data.endswith(b'\n'),
             'sha256': hashlib.sha256(data).hexdigest(),
             'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()}
    rows[str(path)] = value
    return value

def verify(actual, declared):
    names = {'LF': 'lf', 'CR': 'cr', 'final_LF': 'final_lf'}
    for key, expected in declared.items():
        key = names.get(key, key)
        if key in ('bytes', 'lf', 'cr', 'final_lf', 'sha256', 'git_blob'):
            assert actual[key] == expected, (actual['path'], key, expected, actual[key])

def read_json(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))

def old_packet(directory, pin, selected, style):
    folder = ROOT / directory
    freeze = folder / ('review-freeze.json' if style == 'apq-review' else 'preparation-freeze.json')
    verify(observe(freeze), {'sha256': pin})
    obj = read_json(freeze)
    declarations = obj['files'] if style == 'posterior' else obj['members']
    indexed = {}
    for item in declarations:
        if style == 'matrix':
            path = folder / item['relative_path']
            expected = item['identity']
        else:
            path = Path(item['path'])
            if not path.is_absolute():
                path = folder / path
            expected = item
        indexed[str(path)] = expected
    for relative in selected:
        path = folder / relative
        verify(observe(path), indexed[str(path)])
        relations.append({'kind': 'selected actual member against own prior freeze', 'path': str(path), 'freeze': str(freeze), 'equal': True})

intake = read_json(OUT / 'candidate-intake.json')
direct = {item['label']: item['actual'] for item in intake['original_source_bindings']}
old_packet('oct12-whole-matrix-review-preparation',
           'af7d08d69890fa2d77eadc0aed87b53702ca9446b4917b70eb29a8442b56574f',
           ['source-register.json', 'reading-formation-and-execution.md'], 'matrix')
old_packet('oct12-posterior-old-source-preparation',
           '430e8d92a58c3c9e9f0fd251afa2006a68d858907468ff5e4e132e37f75041a2',
           ['source-scope-and-roles.md', 'received/NFK-author-main.md',
            'received/NFK-main.md', 'received/NFK-review.md',
            'received/CFK-main.md', 'received/CFK-review.md'], 'posterior')
old_packet('oct12-adaptive-comparison-old-source-preparation',
           '6570540e9e8aca0167f1ab06babf94e52e02ea9a3d772ca600a9f0ced5fc6c5d',
           ['reading-roles-and-execution.md', 'source-identities.json',
            'sources/WD-author-acceptance.md', 'remote/SP-integration-scope-review.md'], 'adaptive')
old_packet('oct12-actual-posterior-complete-review',
           '7e4a1936fabc1423bdb04eda8693aadd44bc9efc090a539c78060228117132e9',
           ['source-reading-and-contributions.md'], 'apq-review')

register = read_json(ROOT / 'oct12-whole-matrix-review-preparation/source-register.json')
for item in register['sources']:
    if item['id'] == 'WD-author-acceptance':
        actual = observe(ROOT / 'oct12-adaptive-comparison-old-source-preparation/sources/WD-author-acceptance.md')
    else:
        actual = observe(Path(direct[item['id']]['path']))
    verify(actual, item['identity'])
    relations.append({'kind': 'same actor prior full reading identity retained', 'label': item['id'], 'equal': True})

prior = read_json(ROOT / 'oct12-adaptive-comparison-old-source-preparation/source-identities.json')
for label in ['SP-main', 'SP-review']:
    record = next(item for item in prior['records'] if item['id'] == label)
    verify(observe(Path(direct[label]['path'])), record['actual'])
    relations.append({'kind': 'same actor prior SP full reading identity retained', 'label': label, 'equal': True})

posterior = ROOT / 'oct12-posterior-old-source-preparation/received'
for label in ['NFK-main', 'NFK-review', 'CFK-main', 'CFK-review']:
    current = Path(direct[label]['path'])
    previous = posterior / (label + '.md')
    assert current.read_bytes() == previous.read_bytes()
    relations.append({'kind': 'canonical source equals own wholly read prior copy', 'label': label, 'equal': True})
canonical = Path(direct['NFK-main']['path']).read_bytes()
body = b''.join(canonical.splitlines(keepends=True)[4:])
native = posterior / 'NFK-author-main.md'
assert body == native.read_bytes()
relations.append({'kind': 'NFK exact four-LF wrapper removal', 'author_body_sha256': hashlib.sha256(body).hexdigest(), 'author_body_bytes': len(body), 'author_body_lf': body.count(b'\n'), 'equal': True})

for stem in ['SP', 'RPF', 'PPD', 'NFK', 'CFK', 'CMU', 'WD', 'APQ', 'WMJ']:
    main = observe(native) if stem == 'NFK' else observe(Path(direct[stem + '-main']['path']))
    review = Path(direct[stem + '-review']['path'])
    text = review.read_text(encoding='utf-8')
    assert main['sha256'] in text, stem
    if stem != 'CFK':
        assert main['git_blob'] in text, stem
    relations.append({'kind': 'paired review literal target identity', 'source': stem,
                      'target_sha256': main['sha256'],
                      'literal_target_git_blob_present': main['git_blob'] in text,
                      'review_path': str(review), 'equal': True})

accept_dir = ROOT / 'oct12-actual-posterior-author-acceptance'
accept_freeze = accept_dir / 'author-acceptance-freeze.json'
verify(observe(accept_freeze), direct['APQ-acceptance-freeze'])
accept_data = read_json(accept_freeze)
expected_files = {str(accept_freeze)}
for declaration in accept_data['members']:
    path = Path(declaration['path'])
    verify(observe(path), declaration)
    expected_files.add(str(path))
actual_files = {str(path) for path in accept_dir.rglob('*') if path.is_file()}
assert actual_files == expected_files and len(actual_files) == 7
relations.append({'kind': 'APQ actual acceptance complete local member identity and set', 'members': 6, 'files': 7, 'equal': True})

new_objects = [value for key, value in rows.items()
               if key not in {item['actual']['path'] for item in intake['original_source_bindings']}]
payload = {'actor': '/root/p70_source_recovery', 'created_utc': datetime.now(timezone.utc).isoformat(),
           'scope': 'Finite source reception and own prior read-domain identity, not new semantic reading or proof.',
           'objects': new_objects, 'relations': relations,
           'extra_object_count': len(new_objects), 'relation_count': len(relations),
           'differences': [], 'received_helper_execution': False}
with (OUT / 'extra-bindings.json').open('x', encoding='utf-8', newline='\n') as handle:
    handle.write('{\n')
    entries = list(payload.items())
    for index, (key, value) in enumerate(entries):
        handle.write('  ' + json.dumps(key) + ': ')
        if isinstance(value, list):
            handle.write('[\n')
            for position, entry in enumerate(value):
                handle.write('    ' + json.dumps(entry, ensure_ascii=False) + (',' if position + 1 < len(value) else '') + '\n')
            handle.write('  ]')
        else:
            handle.write(json.dumps(value, ensure_ascii=False))
        handle.write((',' if index + 1 < len(entries) else '') + '\n')
    handle.write('}\n')
print(json.dumps({'extra_objects': len(new_objects), 'relations': len(relations), 'differences': 0}))
