"""Self-written FEP old-source identity checks only; no mathematics or imports of received code."""
from pathlib import Path
import hashlib
import json
from datetime import datetime, timezone

ROOT = Path('/workspace/scratch/028fc82c1e64/oct11-selected-spin-route/fep-review-preparation')
LOCATOR = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/original-positive-response-route/source-completion-after-lqp/old-source-locators.json')
EXPECTED = {'bytes': 27112, 'LF': 513,
            'sha256': 'b66f86e7b29f4dc32b2122f6a4307797aa0992fabfdfd781cec07e156019c35c',
            'git_blob': '21bb17c776722f333021cff7dfdf96e5fe96ce2d'}


def identity(data):
    return {'bytes': len(data), 'LF': data.count(b'\n'), 'CR': data.count(b'\r'),
            'final_LF': data.endswith(b'\n'), 'sha256': hashlib.sha256(data).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode('ascii') + b'\0' + data).hexdigest()}


def exclusive_json(path, value):
    with path.open('x', encoding='utf-8', newline='\n') as handle:
        handle.write(json.dumps(value, ensure_ascii=False, indent=2) + '\n')


data = LOCATOR.read_bytes()
found = identity(data)
assert all(found[key] == value for key, value in EXPECTED.items()), (found, EXPECTED)
locator = json.loads(data)
assert locator['candidate_formula_or_expected_verdict_supplied'] is False
assert locator['author_personal_reading_anchor_does_not_transfer_to_preparation_reader'] is True
objects = locator['objects']
assert len(objects) == 30 and len({row['path'] for row in objects}) == 30
records = []
for index, row in enumerate(objects):
    assert row['contains_new_FEP_formula_or_expected_verdict'] is False
    path = Path(row['path'])
    assert path.is_absolute()
    current = identity(path.read_bytes())
    expected = {key: value for key, value in row['identity'].items() if key != 'path'}
    equal = all(current[key] == value for key, value in expected.items())
    assert equal, (row['label'], current, expected)
    records.append({'index': index, 'label': row['label'], 'path': str(path),
                    'expected': expected, 'actual': current, 'equal': equal,
                    'semantic_reading_inferred_from_identity': False})
with (ROOT / 'old-source-locators.json').open('xb') as handle:
    handle.write(data)
exclusive_json(ROOT / 'locator-and-object-verification.json', {
    'actor': '/root/selected_spin_route', 'verified_utc': datetime.now(timezone.utc).isoformat(),
    'method': 'This newly written, fully read metadata-only helper; no received code execution.',
    'locator_path': str(LOCATOR), 'locator_identity': found,
    'locator_check': True, 'object_count': len(records), 'object_mismatches': 0,
    'source_content_reading_claim': 'None from this operation; separate personal records are required.',
    'objects': records})
print(json.dumps({'locator': found, 'objects': len(records), 'mismatches': 0}))
