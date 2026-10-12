"""Own unfrozen metadata field clarification, not a source or mathematical edit."""
from pathlib import Path
from hashlib import sha256, sha1
from datetime import datetime, timezone
import json

BASE = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/boundary-mass-review-preparation')
path = BASE / 'source-scope.json'
assert not (BASE / 'preparation-freeze.json').exists()
assert not (BASE / 'scope-field-clarification.json').exists()
before = path.read_bytes()
assert sha256(before).hexdigest() == 'be2fa16ad6c8c2467c38116e7103939739876491de07554add320132783f6a71'
obj = json.loads(before)
changed = []
for row in obj['records']:
    if 'source_actor' in row:
        assert row['source_actor'] == '/root/selected_spin_route'
        row['source_packet_supplier'] = row.pop('source_actor')
        changed.append(row['object_key'])
assert len(changed) == 46
now = datetime.now(timezone.utc).isoformat()
obj['metadata_field_clarified_utc'] = now
obj['source_packet_supplier_is_not_original_body_proof_author'] = True
obj['current_own_uv_invocations'] = 3
after = (json.dumps(obj, ensure_ascii=False, indent=2) + '\n').encode()
path.write_bytes(after)


def identity(data):
    return {'bytes':len(data), 'LF':data.count(b'\n'), 'CR':data.count(b'\r'),
            'final_LF':data.endswith(b'\n'), 'sha256':sha256(data).hexdigest(),
            'git_blob':sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()}


receipt = {'kind':'Own unfrozen source-scope field naming clarification',
           'recorded_utc':now, 'changed_record_count':46,
           'field_before':'source_actor', 'field_after':'source_packet_supplier',
           'reason':'The field identifies the supplier of BCR copies, not the proof author of every older source body; original actors remain governed by original bodies and frozen role ledgers.',
           'scope_before':identity(before), 'scope_after':identity(after),
           'source_reading_ranges_or_original_source_identities_changed':False,
           'candidate_or_old_frozen_objects_changed':False, 'mathematical_programs':0,
           'received_helpers_executed_imported_or_sourced':0, 'own_uv_invocations_through_this':3}
(BASE/'scope-field-clarification.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(receipt,ensure_ascii=False))
