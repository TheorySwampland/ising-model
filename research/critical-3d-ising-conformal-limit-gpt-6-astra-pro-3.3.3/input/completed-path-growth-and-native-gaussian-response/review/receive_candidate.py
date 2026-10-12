"""Self-authored candidate byte/fileset metadata only; no mathematical checking."""
from pathlib import Path
from datetime import datetime, timezone
import json
import hashlib

OUT = Path('/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/pgr-review')
CANDIDATE = Path('/workspace/scratch/028fc82c1e64/oct11-selected-spin-route/next-actual-contact-growth-comparison')
PREP = OUT.parent / 'pgr-review-preparation'
FIELDS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')

def identity(path):
    raw = Path(path).read_bytes()
    raw.decode('utf-8')
    return {'bytes':len(raw), 'LF':raw.count(b'\n'), 'CR':raw.count(b'\r'),
            'final_LF':raw.endswith(b'\n'), 'sha256':hashlib.sha256(raw).hexdigest(),
            'git_blob':hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()}

def load(path):
    return json.loads(Path(path).read_text())

def verify(path, expected):
    got = identity(path)
    differences = {k:{'actual':got[k], 'expected':expected[k]} for k in FIELDS
                   if k in expected and got[k] != expected[k]}
    assert not differences, (str(path), differences)
    return got

def write_new(path, value):
    with Path(path).open('x') as handle:
        handle.write(json.dumps(value, ensure_ascii=False, indent=2)+'\n')

freeze_path = CANDIDATE / 'pgr-freeze.json'
freeze_id = verify(freeze_path, {'sha256':'97817cd16de3edf165f212c67aae173dd346caf89830a2cb7b10440abba51107'})
freeze = load(freeze_path)
prep_id = verify(PREP/'preparation-freeze.json', {'sha256':'2185f3b30a89c902cfa1bbece8ea94741ee7186214110799d38903135621e167'})
rows = []
for n, row in enumerate(freeze['bound_objects'], 1):
    path = Path(row['path'])
    if not path.is_absolute(): path = CANDIDATE / path
    got = verify(path, row)
    rows.append({'record':n, 'path':str(path), 'kind':row['kind'],
                 'identity':got, 'expected_fields':list(FIELDS), 'differences':{},
                 'body_reading_or_deep_payload_check_implied':False})
assert len(rows) == 94
actual_files = sorted(str(p.relative_to(CANDIDATE)) for p in CANDIDATE.rglob('*') if p.is_file())
assert actual_files == sorted(freeze['resident_files_including_freeze'])
assert len(actual_files) == 78
prep_coverage = load(PREP/'source-reading-coverage.json')
source_guards = []
for row in prep_coverage['source_records']:
    got = verify(row['path'], row['identity'])
    source_guards.append({'source_record':row['record'], 'name':row['name'], 'path':row['path'],
                         'identity':got, 'prior_preparation_same_bytes':True,
                         'same_actor_current_complete_read':row['current_complete_body_read'],
                         'same_actor_prior_complete_reuse':row['same_person_prior_complete_body_reused']})
assert len(source_guards) == 38
received = OUT / 'received-candidate'
assert not received.exists()
received.mkdir()
copies = []
for path in sorted(CANDIDATE.iterdir()):
    if not path.is_file(): continue
    destination = received / path.name
    raw = path.read_bytes()
    with destination.open('xb') as handle: handle.write(raw)
    copies.append({'original':str(path), 'copy':str(destination),
                   'identity':verify(destination, identity(path)), 'differences':{}})
assert len(copies) == 10
write_new(OUT/'candidate-intake-verification.json', {
    'actor':'/root/main_frontier_audit', 'received_utc':datetime.now(timezone.utc).isoformat(),
    'kind':'Actual formal PGR receipt; byte/UTF-8/fileset checks, not a mathematical verdict',
    'candidate_freeze':{'path':str(freeze_path), 'identity':freeze_id},
    'own_preparation_freeze':{'path':str(PREP/'preparation-freeze.json'), 'identity':prep_id},
    'bound_count':94, 'resident_bound_count':77, 'external_bound_count':17,
    'resident_files_including_freeze':actual_files, 'bound_objects':rows,
    'current_exact_top_level_copies':copies, 'old_preparation_source_guards':source_guards,
    'identity_differences':0, 'fileset_differences':0,
    'old_external_authority_scope':'Three exact authority JSON files hash/UTF-8 checked only here; no body or nested payload proof reading inferred. QPF candidate main not read.',
    'parent_checks_inherited':False, 'received_helpers_executed_imported_sourced':0,
    'mathematical_programs':0, 'new_remote_GETs':0, 'old_frozen_remote_peer_writes':0,
    'candidate_new_mathematical_body_read_at_this_receipt':False, 'verdict':None})
print(json.dumps({'bound':len(rows), 'resident_files':len(actual_files), 'top_level_copies':len(copies),
    'prep_source_guards':len(source_guards), 'candidate_main':identity(CANDIDATE/freeze['main']['path']),
    'candidate_freeze':freeze_id, 'identity_differences':0, 'fileset_differences':0}, ensure_ascii=False))
