from pathlib import Path
import hashlib
import json

BASE = Path('/workspace/scratch/028fc82c1e64')
HERE = BASE / 'own131-natural-completed-loss-intake'
REF = 'c1ecca5bb95e9095b6492eb96020f989ca8e3f83'
TREE = '2724b9a95a7d974824f96b35d153511cee882c05'
SNAP = BASE / 'retained-selected-prefixes-and-proper-q-root-moments-upload1-parent.json'

def ident(data):
    return {'bytes': len(data), 'LF': data.count(b'\n'), 'CR': data.count(b'\r'),
            'sha256': hashlib.sha256(data).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()}

def write(relative, data):
    p = HERE / relative
    assert not p.exists(), str(p)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(data)

snap = json.loads(SNAP.read_text())
assert snap['head'] == REF and snap['commit']['sha'] == REF
assert snap['commit']['tree']['sha'] == TREE and snap['tree']['sha'] == TREE
assert snap['tree']['truncated'] is False
leaves = {x['path']: x for x in snap['tree']['tree'] if x['type'] == 'blob'}
names = {'NWA': 'sources/main.md', 'NWA-review': 'sources/review.md',
         'report': 'sources/report.md', 'identities': 'sources/publication-identities.json',
         'NWA131_main': 'sources/raw-author-main.md',
         'NWA131_metadata': 'sources/author-metadata.json',
         'NWA131_review_metadata': 'sources/review-metadata.json'}
rows = []
for label, dest in names.items():
    receipt = HERE / 'acquisition' / (label + '.GET.json')
    obj = json.loads(receipt.read_text())
    assert obj['label'] == label and not obj['result']['isError']
    content = obj['result']['structuredContent']
    assert content['encoding'] == 'utf-8'
    data = content['content'].encode('utf-8')
    actual = ident(data)
    leaf = leaves[obj['path']]
    assert actual['git_blob'] == leaf['sha'] == content['sha']
    assert actual['bytes'] == leaf['size']
    assert f'/blob/{REF}/' in content['display_url']
    write(dest, data)
    rows.append({'label': label, 'copy_path': dest, 'repository_path': obj['path'],
                 'url': content['display_url'], 'ref': REF, 'tree': TREE,
                 'acquisition': str(receipt.relative_to(HERE)), **actual})

ledger = json.loads((HERE / 'sources/publication-identities.json').read_text())
canonical = (HERE / 'sources/main.md').read_bytes()
raw = (HERE / 'sources/raw-author-main.md').read_bytes()
main_map = ledger['immutable_maps'][0]
prefix = main_map['prefix_exact'].encode()
assert canonical == prefix + raw
assert canonical[len(prefix):] == raw
assert len(prefix) == 330 and prefix.count(b'\n') == 2
assert ident(raw)['sha256'] == main_map['source_identity']['sha256']
assert ident(canonical)['sha256'] == main_map['target_identity']['sha256']
review = (HERE / 'sources/review.md').read_bytes()
review_map = ledger['immutable_maps'][1]
assert ident(review)['sha256'] == review_map['target_identity']['sha256']
raw_review_row = next(x for x in ledger['subject']['raw_exact_objects'] if x['key'] == 'NWA131_review_main')
assert leaves[raw_review_row['path']]['sha'] == ident(review)['git_blob'] == raw_review_row['blob_sha']
assert leaves[raw_review_row['path']]['size'] == len(review) == raw_review_row['bytes']

projection = {'snapshot': str(SNAP), 'snapshot_identity': ident(SNAP.read_bytes()),
              'head': REF, 'true_tree': TREE, 'truncated': False,
              'adopted_leaf_count': len(rows), 'leaves': [leaves[x['repository_path']] for x in rows],
              'raw_review_same_blob_leaf': leaves[raw_review_row['path']]}
for filename, obj in [('acquisition-identities.json', rows), ('tree-binding.json', projection),
                      ('canonical-raw-map.json', {'main_prefix_exact': main_map['prefix_exact'],
                       'prefix_bytes': len(prefix), 'prefix_LF': 2, 'forward_exact': True, 'reverse_exact': True,
                       'raw_main': ident(raw), 'canonical_main': ident(canonical),
                       'canonical_review_equals_raw_review_blob': True, 'review': ident(review),
                       'new_semantic_reading_not_implied_by_identity_check': True})]:
    write(filename, (json.dumps(obj, ensure_ascii=False, indent=2) + '\n').encode())
for row in rows:
    print(json.dumps(row, ensure_ascii=False))
