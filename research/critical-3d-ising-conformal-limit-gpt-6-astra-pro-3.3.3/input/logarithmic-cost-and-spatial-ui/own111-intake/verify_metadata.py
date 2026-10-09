"""Read-only source identity verification and extraction. No mathematical tests."""
from pathlib import Path
import json, hashlib, difflib

BASE = Path(__file__).resolve().parent
def identity(b):
    return {'bytes': len(b), 'LF': b.count(b'\n'), 'CR': b.count(b'\r'),
            'sha256': hashlib.sha256(b).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(b)).encode() + b'\0' + b).hexdigest()}
def write_json(path, x):
    path.write_text(json.dumps(x, ensure_ascii=False, indent=2) + '\n')

snapshot_path = BASE.parent / 'space-root-moments-preparation-parent.json'
snapshot = json.loads(snapshot_path.read_text())
ref = '53e6c9c0f508a950734a632bd6281966179340a0'
tree = '2889a71b064fad871d8614d4ee8e162d65281a9d'
assert snapshot['head'] == ref
assert snapshot['commit']['sha'] == ref
assert snapshot['commit']['tree']['sha'] == tree
assert snapshot['tree']['truncated'] is False
leaves = {x['path']: x for x in snapshot['tree']['tree'] if x['type'] == 'blob'}
acquired = []
for response in sorted((BASE/'responses').glob('*.json')):
    row = json.loads(response.read_text())
    actual = row['result']['structuredContent']
    b = actual['content'].encode()
    suffix = '.json' if row['name'] in ('frozen-manuscripts','source-identities') else '.md'
    local = BASE/'sources'/(row['name']+suffix)
    assert local.read_bytes() == b
    ident = identity(b)
    assert row['ref'] == ref
    assert ident['git_blob'] == actual['sha'] == leaves[row['path']]['sha']
    assert ident['bytes'] == leaves[row['path']]['size']
    acquired.append({'local': str(local.relative_to(BASE)), 'response':str(response.relative_to(BASE)),
                     'ref': ref, 'true_tree':tree, 'repo_path':row['path'], **ident})
write_json(BASE/'acquisition-identities.json', {'snapshot':str(snapshot_path),
           'snapshot_identity':identity(snapshot_path.read_bytes()), 'objects':acquired})

archive = json.loads((BASE/'sources/frozen-manuscripts.json').read_text())
(BASE/'originals').mkdir(exist_ok=True)
raw = {}
raw_ids = []
for obj in archive['objects']:
    b = obj['content'].encode()
    ident = identity(b)
    assert ident['bytes'] == obj['bytes'] and ident['LF'] == obj['LF']
    assert ident['sha256'] == obj['sha256'] and ident['git_blob'] == obj['blob_sha']
    suffix = '.json' if 'metadata' in obj['key'] else '.md'
    path = BASE/'originals'/(obj['key']+suffix)
    path.write_bytes(b)
    raw[obj['key']] = b
    raw_ids.append({'key':obj['key'], 'role':obj['role'],
                    'local':str(path.relative_to(BASE)), **ident})
maps = []
for canonical, key in [('CGP.md','CGP111_main'), ('CGP-review.md','CGP111_review')]:
    lines = (BASE/'sources'/canonical).read_bytes().splitlines(keepends=True)
    stripped = b''.join(lines[:2] + lines[4:])
    assert stripped == raw[key]
    maps.append({'canonical':'sources/'+canonical, 'raw':'originals/'+key+'.md',
                 'operation':'delete exactly canonical LF lines 3 and 4',
                 'deleted_lines':b''.join(lines[2:4]).decode(), 'exact':True})
v1 = raw['CGP111_v1_main'].decode().splitlines(keepends=True)
v2 = raw['CGP111_main'].decode().splitlines(keepends=True)
diff = ''.join(difflib.unified_diff(v1,v2,fromfile='CGP111_v1_main.md',tofile='CGP111_main.md'))
(BASE/'v1-to-v2.diff').write_text(diff)
changes=[{'line':i+1,'v1':a.rstrip('\n'),'v2':b.rstrip('\n')} for i,(a,b) in enumerate(zip(v1,v2)) if a != b]
assert len(v1)==len(v2)==216 and len(changes)==1 and changes[0]['line']==142
write_json(BASE/'version-mapping.json', {'raw_objects':raw_ids, 'canonical_maps':maps,
           'v1_to_v2_changes':changes, 'diff_identity':identity(diff.encode()),
           'received_root_identity_helper_executed':False})
print(json.dumps({'acquired':len(acquired),'raw_extracted':len(raw_ids),
                  'canonical_maps':len(maps),'v1_to_v2_changed_lines':changes},ensure_ascii=False,indent=2))
