"""Original metadata verification only; no mathematical computation."""
from pathlib import Path
import json, hashlib, re, difflib

P = Path(__file__).resolve().parent
B = P.parent
REF = 'bbb7ea189681fdb36349a6b4aed39fe477c414f6'
TREE = 'c6f21677b04f936cb403f2445edc6451722d1f16'
U = 'research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/'

def ident(b):
    return {'bytes': len(b), 'LF': b.count(b'\n'), 'CR': b.count(b'\r'),
            'sha256': hashlib.sha256(b).hexdigest(),
            'blob': hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}

def save(n, d):
    (P/n).write_text(json.dumps(d, ensure_ascii=False, indent=2)+'\n')

snapfile = B/'bubble-clock-and-contact-defect-increments-upload1-parent.json'
s = json.loads(snapfile.read_bytes())
assert s['head'] == REF and s['commit']['sha'] == REF
assert s['commit']['tree']['sha'] == TREE and not s['tree']['truncated']
leaves = {x['path']: x for x in s['tree']['tree'] if x['type']=='blob'}
bound = []
for receipt in sorted((P/'acquisition').glob('*.json')):
    d = json.loads(receipt.read_bytes())
    assert not d['result'].get('isError', False)
    canonical = d['canonical'] if d['canonical'].startswith('research/') else U+d['canonical']
    b = d['result']['structuredContent']['content'].encode('utf-8')
    target = {'sources-main.md.json':'sources/main.md',
              'sources-review.md.json':'sources/review.md',
              'sources-report.md.json':'sources/report.md',
              'sources-author-v1.md.json':'sources/author-v1.md',
              'sources-author-v2.md.json':'sources/author-v2.md',
              'records-source-identities.json.json':'records/source-identities.json',
              'records-author-v1.json.json':'records/author-v1.json',
              'records-author-v2.json.json':'records/author-v2.json',
              'records-review.json.json':'records/review.json'}[receipt.name]
    assert b == (P/target).read_bytes()
    i = ident(b)
    assert leaves[canonical]['sha'] == i['blob']
    assert leaves[canonical]['size'] == i['bytes']
    assert REF in d['url']
    bound.append({'local':target, 'path':canonical, 'url':d['url'],
                  'acquisition':str(receipt.relative_to(P)), **i})
assert len(bound) == 9
extra = [U+'input/peer-audits/selected-initial-excess-margin-2026-10-09/review-main.md',
         U+'output/continuation-selected-initial-excess-margin-publication-2026-10-09.json']
save('snapshot-selection.json', {'source':str(snapfile), 'source_identity':ident(snapfile.read_bytes()),
    'head':REF, 'true_tree':TREE, 'observed_at':s['observed_at'], 'truncated':False,
    'scope':'Selected leaves only; no new commit/tree GET; no semantic reading of unrelated snapshot paths.',
    'leaves':[leaves[x] for x in [d['path'] for d in bound]+extra]})
save('source-identities.json', {'commit':REF, 'true_tree':TREE, 'get_successes':9,
    'get_failures':0, 'sources':bound, 'not_separately_fetched':extra})

v1 = (P/'sources/author-v1.md').read_text()
v2 = (P/'sources/author-v2.md').read_text()
canonical = (P/'sources/main.md').read_text()
metadata = json.loads((P/'records/author-v2.json').read_bytes())
ops = metadata['exact_literal_revision']['operations']
cur = v1
for op in ops:
    assert cur.count(op['old']) == 1
    cur = cur.replace(op['old'],op['new'],1)
assert cur == v2
for op in reversed(ops):
    assert cur.count(op['new']) == 1
    cur = cur.replace(op['new'],op['old'],1)
assert cur == v1
head = '## 1. Actual law and result'
tail = '## 10. Nearby prior work and reading/role boundary'
p1 = v1[v1.index(head):v1.index(tail)]
p2 = v2[v2.index(head):v2.index(tail)]
assert p1 == p2
assert ident(p1.encode())['sha256'] == 'ddf223b92eba5bdbb2bcc266793ba7a6610f5c6b5ffdc5318d7cd7b2ed19a234'
display1 = re.findall(r'\\\[.*?\\\]',v1,re.S)
display2 = re.findall(r'\\\[.*?\\\]',v2,re.S)
assert display1 == display2 and len(display1)==42
tags1 = re.findall(r'\\tag\{SIE(\d+)\}',v1)
tags2 = re.findall(r'\\tag\{SIE(\d+)\}',v2)
assert tags1 == tags2 == [str(x) for x in range(1,39)]
record = json.loads((P/'records/source-identities.json').read_bytes())
prefix = record['canonical_exact_maps'][0]['prefix_exact']
assert canonical == prefix+v2
assert leaves[extra[0]]['sha'] == ident((P/'sources/review.md').read_bytes())['blob']
(P/'version.diff').write_text(''.join(difflib.unified_diff(v1.splitlines(True),v2.splitlines(True),fromfile='author-v1.md',tofile='author-v2.md')))
save('mapping-check.json', {'forward_entire_string_exact':True, 'inverse_entire_string_exact':True,
    'operations':[{'id':op['id'],'original_UTF8_byte_offset':len(v1[:v1.index(op['old'])].encode()),
      'old_identity':ident(op['old'].encode()),'new_identity':ident(op['new'].encode())} for op in ops],
    'protected_body':ident(p1.encode()), 'display_blocks_equal':True, 'display_blocks':42,
    'ordered_tags_equal':True,'ordered_tags':tags1, 'prefix_exact':prefix,'prefix_identity':ident(prefix.encode()),
    'canonical_equals_prefix_plus_v2':True,'canonical_review_equals_archived_review_tree_blob':True,
    'archived_review_separate_GET':False,'mathematical_tests':0})

selected = {}
for f in (P/'records').glob('*.selected.json'):
    d = json.loads(f.read_bytes())
    selected[f.name[:-len('.selected.json')]] = list(d)
save('read-scope.json', {'type':'Read-only intake, zero new review votes',
    'fresh_full':[{'file':'sources/main.md','range':'1–499','LF':499},
                  {'file':'sources/review.md','range':'1–188','LF':188},
                  {'file':'sources/report.md','range':'1–73','LF':73}],
    'fresh_full_LF':760,
    'immutable_versions':'v2 entire exact suffix of already fully read canonical; v1 protected body exact equal; all five differing prose passages read via full diff; not counted twice.',
    'JSON_semantic_selected_keys':selected,
    'JSON_unselected':'Every other key is saved/parsed/hashed only, not claimed semantically read. In particular no AGENTS or Forum body was opened.',
    'unread_ancestor_bodies':['FVR main/review','NMS main/review','SD main/review','TV main/review','RA/IM/SL/SBS/GPS other ancestors'],
    'ancestor_status':'Their stated use/credit is attributed to complete SIE main/review plus selected metadata; no inherited firsthand read or extra vote.',
    'unread_other':['output publication JSON body','unrelated fixed-head source bodies'],
    'roles':'Current intake agent is TDI/LH author and prior unit contributor. Archival SIE author/reviewer names are not mapped to this thread; no SIE author or independent review contribution.',
    'limit':'No new theorem, whole-repository priority assertion, primary audit, arbitrary selector intersection, or original-goal closure.'})
print(json.dumps({'bound_sources':len(bound),'fresh_full_LF':760,'prefix_bytes':len(prefix.encode()),
 'literal_operations':len(ops),'display_blocks':42,'tags':38,'all_metadata_checks_passed':True},ensure_ascii=False))
