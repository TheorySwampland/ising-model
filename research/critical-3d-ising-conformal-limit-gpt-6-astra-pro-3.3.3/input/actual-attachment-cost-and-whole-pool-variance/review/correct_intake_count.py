from pathlib import Path
import hashlib
import json
from datetime import datetime, timezone

base = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/acw-review')
source = base / 'candidate-intake.json'
raw = source.read_bytes()
record = json.loads(raw)
kinds = {}
for row in record['rows']:
    kinds[row['kind']] = kinds.get(row['kind'], 0) + 1
record['external_bound_count'] = sum(row['kind'] != 'resident' for row in record['rows'])
record['own_current_UV_metadata_ordinal'] = 3
record['corrected_utc'] = datetime.now(timezone.utc).isoformat()
record['count_correction'] = {
    'initial_record_retained_unchanged': str(source),
    'initial_record_sha256': hashlib.sha256(raw).hexdigest(),
    'initial_external_count': 0,
    'actual_external_count': record['external_bound_count'],
    'actual_kind_names_and_counts': kinds,
    'cause': 'Self-written intake compared literal external, while the author uses a longer external kind label. All 34 direct bodies were already copied and checked; no omitted bound object or byte mismatch.',
    'mathematical_or_author_change': False
}
(base / 'candidate-intake-corrected.json').write_text(json.dumps(record, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print(json.dumps({'corrected_utc': record['corrected_utc'], 'kind_counts': kinds,
                  'bound': len(record['rows']), 'external': record['external_bound_count'],
                  'differences': record['differences'], 'initial_retained': True}, ensure_ascii=False))
