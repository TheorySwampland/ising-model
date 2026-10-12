from pathlib import Path
import json

# Fresh metadata diagnostic; reads one authorized old publication mapping.
root = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/bpt-review-preparation')
ledger = json.loads((root / 'sources/peer334-peer334-ledger.json').read_text(encoding='utf-8'))
locator = json.loads((root / 'old-source-locators.json').read_text(encoding='utf-8'))
target = next(r['locator']['repository_path'] for r in locator['source_objects'] if r['id'] == 'peer334-ER')

def strings(value):
    if isinstance(value, str):
        yield value
    elif isinstance(value, dict):
        for item in value.values():
            yield from strings(item)
    elif isinstance(value, list):
        for item in value:
            yield from strings(item)

for i, row in enumerate(ledger['new_frozen_publication_mappings']):
    if target in set(strings(row)):
        print(json.dumps({'index_zero_based': i, 'complete_mapping': row}, ensure_ascii=False, indent=2))
