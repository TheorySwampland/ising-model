"""Self-written intake metadata; no mathematical calculation or received helper."""
from pathlib import Path
from collections import defaultdict
import difflib
import hashlib
import json
import re

ROOT = Path('/workspace/scratch/028fc82c1e64')
OUT = Path(__file__).resolve().parent
HEAD = '54ba6ad9da23e45df1b5d997a13c3f23c33e0498'
TREE = 'e192a4d5c6605356f8691aa88318fbb673e42118'
SNAP = ROOT / 'deleted-domain-iic-histories-upload-parent.json'

def ident_bytes(b):
    return {'bytes': len(b), 'LF': b.count(b'\n'), 'CR': b.count(b'\r'),
            'sha256': hashlib.sha256(b).hexdigest(),
            'git_blob': hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}

def ident(p):
    return ident_bytes(p.read_bytes())

def write(name, value):
    p = OUT / name
    assert not p.exists(), p
    p.write_text(json.dumps(value, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')

snap = json.loads(SNAP.read_text())
assert snap['head'] == HEAD
assert snap['commit']['sha'] == HEAD and snap['commit']['tree']['sha'] == TREE
assert snap['tree']['sha'] == TREE and snap['tree']['truncated'] is False
entries = snap['tree']['tree']
by_path = {r['path']: r for r in entries}
assert len(entries) == len(by_path)
children = defaultdict(list)
for e in entries:
    path = e['path']
    parent, name = path.rsplit('/', 1) if '/' in path else ('', path)
    children[parent].append((name, e))

def hash_tree(directory):
    rows = sorted(children[directory], key=lambda row: (row[0] + ('/' if row[1]['type']=='tree' else '')).encode())
    b = b''.join((('40000' if e['type']=='tree' else e['mode'])+' '+name).encode()+b'\0'+bytes.fromhex(e['sha']) for name,e in rows)
    return hashlib.sha1(b'tree '+str(len(b)).encode()+b'\0'+b).hexdigest()

receipts = json.loads((OUT / 'fetch-receipts.json').read_text())
assert receipts['successful_readonly_calls'] == 11
records = []
needed_dirs = {''}
for row in receipts['results']:
    assert row['ref'] == HEAD
    result = row['raw_result']
    assert not result.get('isError', False)
    body = result['structuredContent']['content'].encode()
    p = OUT / row['local_path']
    assert p.read_bytes() == body, row['key']
    got = ident_bytes(body)
    leaf = by_path[row['path']]
    assert leaf['type']=='blob' and got['git_blob']==leaf['sha']==result['structuredContent']['sha']
    assert got['bytes']==leaf['size']
    parent = row['path'].rsplit('/',1)[0]
    while parent:
        needed_dirs.add(parent)
        parent = parent.rsplit('/',1)[0] if '/' in parent else ''
    records.append({'key': row['key'], 'remote_path': row['path'], 'local_path': row['local_path'],
                    'identity': got, 'actual_tree_leaf': leaf})
chain = []
for d in sorted(needed_dirs):
    expected = TREE if not d else by_path[d]['sha']
    actual = hash_tree(d)
    assert actual == expected, (d, actual, expected)
    chain.append({'path': d, 'sha': actual, 'immediate_entries': len(children[d])})
write('remote-binding.json', {
    'fixed_head': HEAD, 'actual_commit_tree': TREE,
    'existing_snapshot': {'path': str(SNAP), **ident(SNAP)},
    'snapshot_observed_at': snap.get('observed_at'),
    'actual_commit': snap['commit'], 'assembled_tree_entries': len(entries),
    'snapshot_truncated': False,
    'method': 'Reuse exact root-acquired immutable snapshot; verify every fetched blob and recompute each required directory Git tree through the root. No new whole-tree HTTP acquisition claimed.',
    'verified_directory_chains': chain, 'leaves': records})

j = json.loads((OUT / 'sources/source-identities.json').read_text())
by_key = {r['key']: r for r in records}
for row in j['raw_objects']:
    got = by_key[row['key']]['identity']
    for k in ['bytes','LF','sha256']:
        assert got[k] == row[k], (row['key'], k)
    assert got['git_blob']==row['blob_sha']
v1 = (OUT / 'sources/history/v1-main.md').read_text()
v2 = (OUT / 'sources/history/v2-main.md').read_text()
edits = j['version_history']['exact_literal_changes']
forward = v1
for a,b in edits:
    assert forward.count(a)==1 and v2.count(b)==1
    forward = forward.replace(a,b,1)
assert forward == v2
inverse = v2
for a,b in reversed(edits):
    inverse = inverse.replace(b,a,1)
assert inverse == v1
blocks1 = re.findall(r'\\\[(.*?)\\\]',v1,re.S)
blocks2 = re.findall(r'\\\[(.*?)\\\]',v2,re.S)
tagged1 = [b for b in blocks1 if re.search(r'\\tag\{CQT\d+\}',b)]
tagged2 = [b for b in blocks2 if re.search(r'\\tag\{CQT\d+\}',b)]
assert len(tagged1)==14 and tagged1==tagged2
canonical = (OUT / 'sources/canonical-main.md').read_text()
prefix = j['canonical_maps'][0]['prefix_exact']
assert canonical == prefix+v2
assert (OUT / 'sources/canonical-review.md').read_bytes() == (OUT / 'sources/history/review.md').read_bytes()
assert ident_bytes(prefix.encode())['bytes']==706 and prefix.count('\n')==4
for row in j['canonical_maps']:
    record = next(r for r in records if r['remote_path']==row['path'])
    for k,v in row['target_identity'].items():
        assert record['identity'][k]==v
scope = j['postfreeze_paid_scope']
assert by_key['postfreeze']['remote_path']==scope['card']
for k,v in scope['card_identity'].items():
    assert by_key['postfreeze']['identity'][k]==v
diff = ''.join(difflib.unified_diff(v1.splitlines(keepends=True),v2.splitlines(keepends=True),fromfile='historical-v1',tofile='frozen-v2'))
(OUT / 'version-diff.patch').write_text(diff, encoding='utf-8')
write('source-identities-and-reading.json', {
    'reader': 'transport_review', 'kind': 'bounded complete source intake; zero new review votes',
    'fixed_ref': HEAD, 'sources': records,
    'full_fresh_text': [
        {'path':'sources/canonical-main.md','LF':168},
        {'path':'sources/canonical-review.md','LF':112},
        {'path':'sources/report.md','LF':84},
        {'path':'sources/postfreeze-terminal-source-scope.md','LF':42}],
    'full_fresh_text_LF': 406,
    'full_amendment_read': {'path':'sources/history/v2-amendment.json','LF':90},
    'historical_bodies': 'v1 whole-byte inverse comparison plus changed-line semantic use; v2 identical164-LF text contained in the complete canonical main; no double-counted fresh read.',
    'selected_ledger_fields': {
        'sources/source-identities.json':['roles','version_history','raw_objects','canonical_maps','postfreeze_paid_scope'],
        'sources/history/v1-source-and-freeze.json':['main_identity','role_and_exposure','source_binding','bounded_deduplication','proof_dependency_map','new_author_checks','execution','independent_review'],
        'sources/history/review-source-and-freeze.json':['review','author_objects','version_history','roles','binding','reading_totals','primary_boundary','coverage','accepted_limits','execution']},
    'not_newly_read_ancestors':['FE','QVL','OQ','KS','CRE','MC','IH','QST','SFC'],
    'role_boundary':'Concurrent author/reviewer path labels recorded as source metadata, not equated to current-team proof contributions. Reader retains old OQ and related author roles; zero new ancestor votes.',
    'truncated_display':'Combined initial four-file display truncated; review subsequently shown alone in full, report and scope separately in full. No full ledger read claimed.',
    'forum_bodies_read':False,'AGENTS2_body_read':False,'external_primary_calls':0})
write('verification.json', {
    'status':'READ-ONLY INTAKE COMPLETE; no new mathematical verdict',
    'readonly_fixed_ref_GETs':11,'fixed_blob_leaf_bindings_verified':11,
    'v1_forward_to_v2_exact':True,'v2_inverse_to_v1_exact':True,
    'literal_edit_count':2,'required_v1_wording_units_clarifications':1,
    'v2_remaining_corrections_as_existing_review':0,
    'displayed_equations_identical':14,
    'canonical_prefix_bytes':706,'canonical_prefix_LF':4,
    'raw_and_canonical_review_identical':True,
    'postfreeze_scope_card_identity_verified':True,
    'new_math_review_votes':0,'new_ancestor_votes':0,
    'mathematical_programs':0,'received_helpers_executed':0,
    'self_written_uv_metadata_successes':1,'metadata_failures':0,
    'repository_remote_or_old_packet_mutations':0,
    'Forum_body_or_AGENTS2_body_read':False,
    'original_problem':'OPEN'})
objects = [{'path':str(p.relative_to(OUT)),**ident(p)} for p in sorted(OUT.rglob('*')) if p.is_file()]
assert len(objects)==18, len(objects)
write('freeze.json', {'schema':'own122-complete-proper-q-readonly-intake',
                      'reader':'transport_review','new_review_votes':0,'new_ancestor_votes':0,
                      'bound_file_count':len(objects),'total_file_count':len(objects)+1,
                      'objects':objects})
print(json.dumps({'intake':ident(OUT/'intake.md'),'freeze':ident(OUT/'freeze.json'),
                  'files':len(objects)+1,'source_text_LF':406,'new_review_votes':0},indent=2))
