"""New source-preparation metadata only. No Ising calculation or helper replay."""
from pathlib import Path
import hashlib
import json
import sys

BASE = Path('/workspace/scratch/028fc82c1e64')
HERE = Path(__file__).resolve().parent
REF = '9d7a97e419f894315d7f5bdb63cc441cda47dfc8'
TREE = '9658c00a29cbe8fb988defb3e9c86efb1c2a1e2e'

def identity(data):
    data.decode('utf-8')
    return {'bytes': len(data), 'LF': data.count(b'\n'), 'CR': data.count(b'\r'),
            'sha256': hashlib.sha256(data).hexdigest(),
            'git_blob': hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()}

def write_json(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2)+'\n')

ITEMS = [
 ('NS', 'core-reference-occupation-followup/sources/NS.md', '495a0d14addd90e8fd753ba8fb365230f3d58aa8a41bf61710e55561298c3911', 'fresh complete', None),
 ('CP', 'history-compensator-partition-followup/target-core-partition-and-reciprocal-history.md', '43110f1252c5473acc3c7b66c7a876bdb9e036e4ce2a3666a71cd60ce3a4a972', 'fresh complete; preparer is author', None),
 ('CP-review', 'history-compensator-partition-review/review-target-core-partition-and-reciprocal-history.md', 'b19a58d5736481acbc6039a0545536e5e3c142b50296a6808dceb6eb0a6ea685', 'fresh complete', None),
 ('KR', 'killed-reference-native-occupation/fk-domination-of-compensated-native-occupation.md', '7988eb58a41d521bdc8c6531ee4bc9ebd20b21667e11de72797611e8ca9e7ac3', 'fresh complete', None),
 ('KR-review', 'killed-reference-native-occupation-review/review-fk-domination-of-compensated-native-occupation.md', 'b53bf895521d7cfef098a493ec4745392e46c233acba69dc8993305aed3399e3', 'fresh complete; preparer is original reviewer', None),
 ('CO', 'core-reference-occupation-followup/certified-core-reference-occupation.md', '7cb8bc60cc0d5ff85e3a85fe4d7981c3861b600dfc71350a03fa02c86b8e040e', 'fresh complete', None),
 ('CO-review', 'core-reference-occupation-review/review-certified-core-reference-occupation.md', '97c3bd738436a0318b8b9c2cb3b185743483650c099f8d33b256717223cca7f3', 'fresh complete', None),
 ('FF', 'finite-fault-correlation-followup/relative-finite-fault-correlations-and-core-kl.md', '8d548b5e6bb0aa969b2471f4d0aff567e3184197d9783e3879e9a1c41f93bd18', 'fresh complete', None),
 ('FF-review', 'finite-fault-correlation-continuation-review/review-relative-finite-fault-correlations-and-core-kl.md', 'df31d9a593d71181a7382e8f911686ce984b014a642d6f38d897e6d14267033c', 'fresh complete', None),
 ('FRA', 'core-reference-occupation-followup/sources/FRA.md', '4d7ca766d80c371cb57b139bc56eca8c49d608f2fcc8bc5fc20fda01288ba195', 'fresh complete canonical', None),
 ('FRA-review', 'core-reference-occupation-followup/sources/FRA-review.md', 'a35a81fbf1c0ca879fbce811dcb315e76900bc8ddee06f48c594dac18f7ecf31', 'fresh complete canonical', None),
 ('N22', 'source-history-potentials/sources/N22.md', '2baece75353be80b48639350aa0bce9ffe8ee4882510d952ac07ce8cfc2fa8e8', 'fresh complete', None),
 ('AD', 'history-compensator-partition-followup/sources/AD.md', '86f4fcf82818415fdbcf842ad71787f71c46bda064ddfcdfbf995f82caeed454', 'fresh selected; retained complete from CP authorship', [[348,405]]),
 ('DH', 'source-history-potentials/reciprocal-source-potentials-and-history-cost.md', '84481eb06d24ee2f843f3785ab5826493b98d4fdaa57662895d040378ae41db8', 'retained complete; no fresh semantic reread; preparer is original reviewer', []),
]
PACKETS = {
 'CP': 'history-compensator-partition-followup',
 'CP-review': 'history-compensator-partition-review',
 'KR': 'killed-reference-native-occupation',
 'KR-review': 'killed-reference-native-occupation-review',
 'CO': 'core-reference-occupation-followup',
 'CO-review': 'core-reference-occupation-review',
 'FF': 'finite-fault-correlation-followup',
 'FF-review': 'finite-fault-correlation-continuation-review',
}

if sys.argv[1] == 'prepare':
    snapshot_path = BASE/'posterior-strength-preparation-parent.json'
    snapshot = json.loads(snapshot_path.read_text())
    assert snapshot['head'] == REF
    assert snapshot['commit']['tree']['sha'] == TREE
    assert snapshot['tree']['sha'] == TREE
    assert not snapshot['tree'].get('truncated', False)
    entries = snapshot['tree']['tree']
    snapshot_bindings = []
    records = []
    (HERE/'sources').mkdir(exist_ok=True)
    for key, rel, expected, mode, ranges in ITEMS:
        data = (BASE/rel).read_bytes()
        ident = identity(data)
        assert ident['sha256'] == expected, key
        (HERE/'sources'/f'{key}.md').write_bytes(data)
        assert (HERE/'sources'/f'{key}.md').read_bytes() == data
        matches = [e for e in entries if e.get('type') == 'blob' and e['sha'] == ident['git_blob']]
        snapshot_bindings.append({'source':key, 'exact_blob_paths_in_supplied_snapshot': matches})
        records.append({'key':key, 'path':f'sources/{key}.md', 'original_path':str(BASE/rel),
                        **ident, 'read_mode':mode,
                        'fresh_inclusive_ranges':ranges if ranges is not None else [[1,ident['LF']]]})
    acquisition = json.loads((HERE/'ns-review-acquisition.json').read_text())
    found = []
    def find_content(obj):
        if isinstance(obj, dict):
            if obj.get('sha') == 'e731584b99f519c07e95ea6c374c428d5e8bf62d' and isinstance(obj.get('content'), str):
                found.append(obj['content'].encode())
            for value in obj.values(): find_content(value)
        elif isinstance(obj, list):
            for value in obj: find_content(value)
    find_content(acquisition)
    assert found and all(b == found[0] for b in found)
    data = found[0]
    ident = identity(data)
    assert ident['git_blob'] == 'e731584b99f519c07e95ea6c374c428d5e8bf62d'
    review_path = 'research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-native-two-parity-stopping-batch14.md'
    matches = [e for e in entries if e.get('path') == review_path]
    assert len(matches) == 1 and matches[0]['sha'] == ident['git_blob'] and matches[0]['size'] == len(data)
    (HERE/'sources/NS-review.md').write_bytes(data)
    records.insert(1, {'key':'NS-review', 'path':'sources/NS-review.md', 'original_path':None,
       'fresh_immutable_fetch_ref':REF, 'repository_path':review_path, **ident,
       'read_mode':'fresh complete from actual immutable GitHub GET', 'fresh_inclusive_ranges':[[1,ident['LF']]]})
    snapshot_bindings.insert(1, {'source':'NS-review', 'exact_blob_paths_in_supplied_snapshot':matches})
    freezes = []
    for key, directory in PACKETS.items():
        path = BASE/directory/'freeze.json'
        data = path.read_bytes()
        obj = json.loads(data)
        record = next(r for r in records if r['key'] == key)
        selected = [e for e in obj.get('objects', obj.get('files', [])) if e.get('sha256') == record['sha256']]
        assert selected, key
        for e in selected:
            assert e['bytes'] == record['bytes'] and e.get('git_blob', e.get('blob')) == record['git_blob']
        target = HERE/'provenance'/f'{key}-freeze.json'
        target.parent.mkdir(exist_ok=True)
        target.write_bytes(data)
        freezes.append({'key':key, 'path':str(target.relative_to(HERE)), 'original_path':str(path),
                        **identity(data), 'selected_source_entries_verified':selected,
                        'all_other_bound_objects_reverified':False})
    write_json(HERE/'source-identities.json', {'schema':'original-q-old-source-preparation-v1',
        'unit':'Ising 3.3.3','preparer':'/root/new_unit_intake','sources':records,
        'original_freeze_bindings':freezes,'notes':'Only selected source entries are rebound. No complete old-packet revalidation or fresh ancestor review is claimed.'})
    write_json(HERE/'snapshot-bindings.json', {'supplied_snapshot':str(snapshot_path),
        'snapshot_identity':identity(snapshot_path.read_bytes()),'commit':REF,'true_tree':TREE,
        'truncated':False,'fresh_remote_gets_this_task':1,'fresh_tree_gets_this_task':0,
        'bindings':snapshot_bindings,'scope':'Bounded local path/blob checks against supplied prior snapshot, plus one actual fresh immutable NS-review GET. Not a new repository-wide semantic read.'})
    scopes = [{k:r[k] for k in ['key','path','LF','sha256','read_mode','fresh_inclusive_ranges']} for r in records]
    total = sum(sum(b-a+1 for a,b in r['fresh_inclusive_ranges']) for r in records)
    complete = [r for r in records if r['fresh_inclusive_ranges']==[[1,r['LF']]]]
    write_json(HERE/'read-scope.json', {'sources':scopes,
        'fresh_complete_sources':len(complete),'fresh_complete_LF':sum(r['LF'] for r in complete),
        'fresh_selected_LF':58,'fresh_distinct_source_LF':total,
        'retained_only_LF':208,'retained_not_fresh_AD_LF':347,
        'candidate_read':False,'new_review_votes':0,'mathematical_program_runs':0,
        'deep_ancestry':'No fresh complete KS/NP/DL or external-primary audit. AD selected 348–405 only; DH retained. N22 complete main, no new full review read of N22.',
        'display_repairs':'An overlarge combined display truncated CP-review/KR; each was subsequently displayed alone in full before these claims. Duplicate displayed rows counted once.'})
    print(json.dumps({'source_count':len(records),'fresh_complete_count':len(complete),
                      'fresh_complete_LF':sum(r['LF'] for r in complete),
                      'fresh_selected_LF':58,'total_fresh_LF':total,
                      'NS_review_identity':next(r for r in records if r['key']=='NS-review')},ensure_ascii=False))
elif sys.argv[1] == 'freeze':
    records = json.loads((HERE/'source-identities.json').read_text())['sources']
    for r in records:
        data = (HERE/r['path']).read_bytes()
        assert identity(data)['sha256'] == r['sha256']
        if r['original_path']:
            assert data == Path(r['original_path']).read_bytes()
    for f in json.loads((HERE/'source-identities.json').read_text())['original_freeze_bindings']:
        assert (HERE/f['path']).read_bytes() == Path(f['original_path']).read_bytes()
    objects = [{'path':str(p.relative_to(HERE)), **identity(p.read_bytes())}
               for p in sorted(HERE.rglob('*')) if p.is_file() and p.name != 'freeze.json']
    write_json(HERE/'freeze.json', {'schema':'original-q-source-preparation-freeze-v1',
       'unit':'Ising 3.3.3','status':'old-source preparation frozen; candidate unopened; no new theorem or review verdict',
       'main':'source-preparation.md','bound_count':len(objects),'packet_count':len(objects)+1,
       'new_review_votes':0,'mathematical_program_runs':0,'metadata_invocations':4,'metadata_failures':2,
       'objects':objects})
    print(json.dumps({'bound_count':len(objects),'packet_count':len(objects)+1,
                      'main':identity((HERE/'source-preparation.md').read_bytes()),
                      'freeze':identity((HERE/'freeze.json').read_bytes())}))
else:
    raise ValueError('prepare or freeze required')
