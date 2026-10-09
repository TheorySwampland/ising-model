"""Self-written intake metadata; never evaluates mathematical claims."""
from pathlib import Path, PurePosixPath
import json, hashlib, difflib, re

BASE = Path('/workspace/scratch/028fc82c1e64/own124-capped-terminal-intake')
SNAP = Path('/workspace/scratch/028fc82c1e64/joint-source-certificate-frontiers-navigation-race-parent.json')
REF = 'bc175f5bff3d515466877fba44e8a886c1953bf3'
TREE = '48bce3fcb3eada0b64919cea5801f3bddf3645aa'

def identity(raw):
    raw.decode('utf-8')
    return {'bytes': len(raw), 'LF': raw.count(b'\n'), 'CR': raw.count(b'\r'),
            'sha256': hashlib.sha256(raw).hexdigest(),
            'git_blob': hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()}

def put(name, value):
    (BASE/name).write_text(json.dumps(value, ensure_ascii=False, indent=2)+'\n')

packet = json.loads((BASE/'acquisition.json').read_text())
commit = json.loads(packet['commit_response']['structuredContent']['content'])
assert commit['sha'] == REF and commit['tree']['sha'] == TREE
snapshot = json.loads(SNAP.read_text())
assert snapshot['head'] == REF and snapshot['commit']['tree']['sha'] == TREE
assert not snapshot['tree']['truncated']
rows = snapshot['tree']['tree']
lookup = {e['path']: e for e in rows}
assert len(lookup) == len(rows)
(BASE/'sources').mkdir(exist_ok=True)
records, bodies = [], {}
for f in packet['files']:
    data = f['result']['structuredContent']
    assert not f['result'].get('isError', False)
    assert data['encoding'] == 'utf-8'
    raw = data['content'].encode('utf-8')
    ident = identity(raw)
    leaf = lookup[f['path']]
    assert leaf['type'] == 'blob' and leaf['mode'] == '100644'
    assert ident['git_blob'] == data['sha'] == leaf['sha']
    assert ident['bytes'] == leaf['size']
    extension = '.json' if f['path'].endswith('.json') else '.md'
    relative = 'sources/'+f['name']+extension
    assert not (BASE/relative).exists()
    (BASE/relative).write_bytes(raw)
    records.append({'name': f['name'], 'path': relative, 'remote_path': f['path'],
                    'ref': REF, 'URL': data['display_url'], **ident})
    bodies[f['name']] = raw

# Authenticate each directory chain using the actual stored complete recursive tree.
directories = {''}
for f in packet['files']:
    parent = PurePosixPath(f['path']).parent
    while str(parent) != '.':
        directories.add(str(parent)); parent = parent.parent
chain = []
for directory in sorted(directories):
    children = [e for e in rows if str(PurePosixPath(e['path']).parent) == (directory or '.')]
    def tree_key(e):
        return (PurePosixPath(e['path']).name + ('/' if e['type']=='tree' else '')).encode()
    encoded = b''
    for e in sorted(children, key=tree_key):
        mode = str(e['mode']).lstrip('0')
        encoded += mode.encode()+b' '+PurePosixPath(e['path']).name.encode()+b'\0'+bytes.fromhex(e['sha'])
    actual = hashlib.sha1(b'tree '+str(len(encoded)).encode()+b'\0'+encoded).hexdigest()
    expected = TREE if directory == '' else lookup[directory]['sha']
    assert actual == expected, (directory, actual, expected)
    chain.append({'directory': directory, 'tree': expected, 'children': children})
put('tree-chain-proof.json', {'ref': REF, 'commit_tree': TREE,
    'snapshot_path': str(SNAP), 'snapshot_identity': identity(SNAP.read_bytes()),
    'snapshot_complete_entries': len(rows), 'truncated': False,
    'method': 'Fresh immutable commit GET plus independently serialized required Git directory chains from existing complete snapshot',
    'chains': chain})

ledger = json.loads(bodies['source-identities'])
amendment = json.loads(bodies['v2-freeze'])
pub = json.loads(bodies['publication'])
review_freeze = json.loads(bodies['review-freeze'])
by_remote = {r['remote_path']: r for r in records}
for frozen in ledger['frozen_objects']:
    rec = by_remote[frozen['path']]
    for key in ['bytes', 'LF', 'sha256']:
        assert rec[key] == frozen[key]
    assert rec['git_blob'] == frozen['blob_sha']
prefix = ledger['canonical_maps'][0]['prefix_exact'].encode()
assert bodies['main'] == prefix+bodies['v2']
assert bodies['main'][len(prefix):] == bodies['v2']
assert bodies['review'] == bodies['archived-review']
assert pub['canonical_maps'] == ledger['canonical_maps']
forward = bodies['v1'].decode()
for repl in amendment['amendment']['literal_replacements']:
    assert forward.count(repl['old']) == 1
    forward = forward.replace(repl['old'], repl['new'])
assert forward.encode() == bodies['v2']
inverse = bodies['v2'].decode()
for repl in reversed(amendment['amendment']['literal_replacements']):
    assert inverse.count(repl['new']) == 1
    inverse = inverse.replace(repl['new'], repl['old'])
assert inverse.encode() == bodies['v1']
displays = lambda b: re.findall(rb'\\\[.*?\\\]', b, flags=re.S)
assert displays(bodies['v1']) == displays(bodies['v2'])
tags = re.findall(rb'\\tag\{CD\d+\}', bodies['v2'])
assert len(tags) == 18 and len(displays(bodies['v2'])) == 19
assert review_freeze['review']['sha256'] == identity(bodies['review'])['sha256']
assert review_freeze['review']['blob_sha'] == identity(bodies['review'])['git_blob']
(BASE/'v1-to-v2.diff').write_text(''.join(difflib.unified_diff(
    bodies['v1'].decode().splitlines(True), bodies['v2'].decode().splitlines(True),
    fromfile='native-v1', tofile='native-v2')))
(BASE/'canonical-prefix.txt').write_bytes(prefix)
put('source-identities.json', records)
put('mapping-verification.json', {
    'fixed_commit': REF, 'true_commit_tree': TREE,
    'actual_readonly_GETs': 12, 'commit_GETs': 1, 'immutable_file_GETs': 11,
    'all_eleven_file_bodies_independently_git_hashed_and_tree_bound': True,
    'tree_chains_recomputed': len(chain),
    'six_original_frozen_members_match_the_published_ledger': True,
    'canonical_main_prefix': identity(prefix), 'canonical_main_exact_native_v2': True,
    'review_exact_original': True, 'literal_replacements': 3,
    'whole_forward_and_inverse_exact': True, 'numbered_displays': len(tags),
    'all_displays': len(displays(bodies['v2'])), 'all_displays_unchanged': True,
    'review_verdict_recorded_not_new_review': review_freeze['verdict'],
    'publication_JSON_is_precommit_record_not_postcommit_receipt': True,
    'mathematical_programs': 0, 'received_helpers_executed': 0,
    'metadata_runs_so_far': 2,
    'first_metadata_run': 'uv python snapshot path inventory, read only',
    'second_metadata_run': 'this self-written extraction, identities and tree/version binding'})
print(json.dumps({'sources': records, 'prefix': identity(prefix), 'chain_count': len(chain),
                  'full_semantic_read_LF': sum(identity(bodies[n])['LF'] for n in ['main','review','report'])}, indent=2))
