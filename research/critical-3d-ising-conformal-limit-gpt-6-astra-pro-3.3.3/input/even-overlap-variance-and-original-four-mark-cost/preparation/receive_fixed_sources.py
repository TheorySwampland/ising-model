"""Self-written fixed-source byte intake only; never executes source text."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import base64
import sys

BASE = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/even-overlap-review-preparation')
LOCATORS = BASE / (sys.argv[1] if len(sys.argv) > 1 else 'initial-fixed-locators.json')
OUTPUT = BASE / (sys.argv[2] if len(sys.argv) > 2 else 'source-intake-stage1.json')

def ident(raw):
    raw.decode('utf-8')
    return dict(bytes=len(raw), LF=raw.count(b'\n'), CR=raw.count(b'\r'), final_LF=raw.endswith(b'\n'),
                sha256=hashlib.sha256(raw).hexdigest(),
                git_blob=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest())

assert not OUTPUT.exists()
records = []
for locator in json.loads(LOCATORS.read_text()):
    key = locator['key']
    response_path = BASE / 'tool-responses' / (key+'.json')
    saved = json.loads(response_path.read_text())
    result = saved['result']
    assert not result.get('isError', False)
    payload = result['structuredContent']
    assert payload['encoding'] == 'base64'
    raw = base64.b64decode(payload['content'])
    actual = ident(raw)
    assert actual['git_blob'] == payload['sha'] == locator['blob']
    assert saved['request']['path'] == locator['path']
    assert saved['request']['ref'] == locator.get('ref', '10ca00b79a25321da9d5e850f9a72963e11e7dde')
    destination = BASE / 'sources' / (key+'.md')
    with destination.open('xb') as stream:
        stream.write(raw)
    assert ident(destination.read_bytes()) == actual
    records.append(dict(key=key, request=saved['request'], actual_source_url=payload['display_url'],
        expected_blob=locator['blob'], reported_LF=locator.get('reported_LF'),
        reported_LF_matches_actual=locator.get('reported_LF') in (None, actual['LF']),
        source_path=destination.relative_to(BASE).as_posix(), **actual,
        tool_response_path=response_path.relative_to(BASE).as_posix(),
        tool_response_identity=ident(response_path.read_bytes()),
        current_body_reading_at_byte_intake='not yet read; will be recorded only after full actual display',
        other_actor_reading_or_votes_inherited=False, received_helper_execution_import_source=False))
receipt = dict(kind='Actual current fixed-ref GitHub source intake', reader='/root/source_response_route',
    checked_utc=datetime.now(timezone.utc).isoformat(), records=records, source_count=len(records),
    blob_or_copy_differences=0, received_helpers_execution_import_source=0, mathematical_programs=0,
    remote_writes=0, next_candidate_verdict=None, next_candidate_body_formula_contact=False,
    root_OV_seed_access=False, WPV_original_access=False, original_problem='OPEN')
with OUTPUT.open('x', encoding='utf-8') as stream:
    json.dump(receipt, stream, ensure_ascii=False, indent=2)
    stream.write('\n')
print(json.dumps(dict(checked_utc=receipt['checked_utc'], sources=[dict(key=r['key'],bytes=r['bytes'],LF=r['LF'],git_blob=r['git_blob'],reported_LF_matches_actual=r['reported_LF_matches_actual']) for r in records], differences=0, next_candidate_verdict=None), ensure_ascii=False))
