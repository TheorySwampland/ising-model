from pathlib import Path
import hashlib, json

BASE = Path('/workspace/scratch/028fc82c1e64')
OUT = BASE / 'natural-prefix-approximation-followup'
PREP = OUT / 'source-preparation'

def identity(path):
    b = Path(path).read_bytes()
    return dict(bytes=len(b), LF=b.count(b'\n'), CR=b.count(b'\r'),
                sha256=hashlib.sha256(b).hexdigest(),
                git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())

def dump(path, value):
    path = Path(path)
    assert not path.exists(), str(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2)+'\n')

def copy_exact(src, dest):
    src, dest = Path(src), Path(dest)
    b = src.read_bytes()
    if dest.exists():
        assert dest.read_bytes() == b, str(dest)
    else:
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(b)
    return identity(dest)

assert not (OUT/'freeze.json').exists()
prep_freeze = json.loads((PREP/'freeze.json').read_text())
assert identity(PREP/'freeze.json')['sha256'] == 'b0b05a00205e652c5c1a5819e56f8b298369b5f6678cd06235c2609193c5d6cb'
for o in prep_freeze['objects']:
    got = identity(PREP/o['path'])
    for k in got:
        assert got[k] == o[k], (o['path'], k)
assert len([p for p in PREP.rglob('*') if p.is_file()]) == 15

specs = [
 ('H', 'iic-intersection-bubble-followup/source-preparation/sources/H.md', [[1,175]], 'H2 complete proof, actual all-real critical logarithmic bubble input; remaining lines not freshly read'),
 ('H-review', 'iic-intersection-bubble-followup/source-preparation/sources/H-review.md', [[1,210]], 'H2 review portion; historical targeted prefreeze role expressly retained, no new blind review vote'),
 ('BI', 'iic-intersection-bubble-followup/independent-iic-intersections-and-bubble-growth.md', [[1,82]], 'BI4-5 bubble formulation and primary attribution only; former full-review role disclosed, no new IIC premise'),
 ('SCC', 'averaged-transport-application/sources/source-cluster-collision.md', [[1,105]], 'ancillary source-law navigation only, not a premise of NA1-17')
]
later = []
for key, rel, ranges, scope in specs:
    info = copy_exact(BASE/rel, OUT/'later-sources'/f'{key}.md')
    later.append(dict(key=key, original=str(BASE/rel), copy=f'later-sources/{key}.md',
                      **info, fresh_ranges=ranges, complete=False, scope=scope))

snap_path = BASE/'iic-local-infinite-meetings-cas-parent-1.json'
snapshot = json.loads(snap_path.read_text())
assert snapshot['head'] == '2a681a4494ab5998af53f098089fd44e6938eaac'
assert snapshot['tree']['sha'] == 'b5de58f9dc4706d468550140f8a1f8aec5a3022d'
assert snapshot['tree']['truncated'] is False
tree = {o['path']:o for o in snapshot['tree']['tree']}
remote_dir = 'research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/'
get_records = json.loads((OUT/'later-sources/mpk-get-records.json').read_text())
mpk_leaves = []
for key, name, lf in [('MPK','marked-prefix-kernel-obstruction-batch35.md',154),
                      ('MPK-review','review-marked-prefix-kernel-obstruction-batch35.md',146)]:
    info = identity(OUT/'later-sources'/f'{key}.md')
    leaf = tree[remote_dir+name]
    receipt = next(o for o in get_records['records'] if o['key']==key)
    assert info['LF']==lf and info['bytes']==leaf['size']
    assert info['git_blob']==leaf['sha']==receipt['sha']
    later.append(dict(key=key, original=receipt['display_url'], copy=f'later-sources/{key}.md',
                      **info, fresh_ranges=[[1,lf]], complete=True,
                      scope='complete fixed-ref fetched main/review; MPK10-11 elementary TV stability is inherited, different spin input pair'))
    mpk_leaves.append(leaf)

copy_exact(BASE/'iic-intersection-bubble-continuation-review/independent-source-preparation/bindings/H2-snapshot-projection.json', OUT/'bindings/H2-prior-tree-projection.json')
hbind = json.loads((OUT/'bindings/H2-prior-tree-projection.json').read_text())
for key, filename in [('H','critical-bubble-hardy-growth.md'),('H-review','review-critical-bubble-hardy-growth.md')]:
    leaf = next(x for x in hbind['leaves'] if x['path'].endswith('/'+filename))
    info = identity(OUT/'later-sources'/f'{key}.md')
    assert info['git_blob']==leaf['sha'] and info['bytes']==leaf['size']
    original_repo = BASE/'ising-model'/leaf['path']
    assert original_repo.read_bytes() == (OUT/'later-sources'/f'{key}.md').read_bytes()

copy_exact(BASE/'iic-intersection-bubble-followup/freeze.json', OUT/'bindings/BI-author-freeze.json')
bi_freeze = json.loads((OUT/'bindings/BI-author-freeze.json').read_text())
bi_obj = next(x for x in bi_freeze['objects'] if x['path']=='independent-iic-intersections-and-bubble-growth.md')
assert identity(OUT/'later-sources/BI.md')['sha256']==bi_obj['sha256']
assert identity(OUT/'later-sources/SCC.md')['git_blob']=='c7a751dc3f1f1d6d0ebea038ee4ec78cb8d7648a'
dump(OUT/'bindings/MPK-fixed-tree-projection.json', dict(
    origin=str(snap_path), snapshot_identity=identity(snap_path), fixed_ref=snapshot['head'],
    true_tree=snapshot['tree']['sha'], truncated=False, scope='two exact MPK leaves only; no whole-snapshot duplicate', leaves=mpk_leaves))

old = json.loads((PREP/'source-identities.json').read_text())['sources']
readings = []
for row in old:
    r = dict(row)
    r['copy'] = 'source-preparation/'+row['copy']
    if row['key']=='NFK':
        r['fresh_ranges']=[[1,246]]
        r['scope']='retained full at preparation; subsequently freshly reread full during author self-check; old prep unchanged'
    else:
        r['scope']='old preparation reading state retained exactly; only explicit ranges count'
    readings.append(r)
readings.extend(later)
dump(OUT/'source-ledger.json', dict(
    schema='NA-v1-exact-source-and-reading-ledger', sources=readings,
    reading_counts=dict(preparation_fresh_full_LF=314, preparation_fresh_selected_LF=235,
                        preparation_retained_full_LF=354, later_fresh_full_LF=546,
                        later_fresh_selected_LF=572, final_fresh_distinct_LF=1667,
                        final_retained_not_fresh_LF=108),
    counting_note='Later full = NFK246 + MPK154 + MPKreview146; later selected = H175 + Hreview210 + BI82 + SCC105. Repeated display of the same LF is not counted twice. Full copied bytes do not imply full reading.',
    dependencies=dict(NFK='original laws, natural pair, legal prefix and exact gamma ratio',
                      MPK='old domination-to-TV stability only, not the same input pair',
                      WS='all-real V comparable R^3 lambda', GW='full-label nonnegative fourth kernel and exact delta normalization',
                      H='all-real logarithmic critical bubble lower bound', BI='bubble-formulation attribution context', SCC='ancillary only, unused'),
    new_external_primary_fetches=0, new_ancestor_review_votes=0,
    actor_boundary='Historical same-name actors are not identified across threads. This author is not an independent reviewer of NA.'))

main = OUT/'local-natural-prefix-error-and-deficit-scale.md'
assert identity(main)['CR']==0
text = main.read_text()
for k in range(1,18):
    assert text.count('\\tag{NA'+str(k)+'}')==1, k
assert 'MPK10–11' in text and 'OPEN' in text
dump(OUT/'identity-verification.json', dict(
    status='PASS metadata only; no mathematical verification program', original_prep_files_verified=15,
    bound_prep_objects_verified=14, MPK_fixed_GETs_verified=2, H_prior_tree_leaves_verified=2,
    BI_original_freeze_identity_verified=True, all_copied_sources_exact=True,
    mathematical_programs=0, enumerations=0, received_helper_executions=0,
    self_written_uv_metadata_runs_this_task=2, current_author_freeze_script_runs=1,
    failure_classification=['old filename lookup corrected without edit', 'local MPK path unavailable, successful fixed-ref GET fallback', 'one source-message SHA transcription corrected by direct sha256sum'],
    repository_or_remote_mutations=0, old_frozen_mutations=0, new_review_votes=0))
objects=[]
for p in sorted(OUT.rglob('*')):
    if p.is_file() and p != OUT/'freeze.json':
        objects.append(dict(path=str(p.relative_to(OUT)), **identity(p)))
dump(OUT/'freeze.json', dict(schema='NA-author-freeze-v1', status='author frozen; complete nonauthor review required',
                            author='foundation_audit', root_proof_contributions=0, unit='Ising 3.3.3',
                            bound_count=len(objects), total_files=len(objects)+1, objects=objects))
for o in objects:
    assert identity(OUT/o['path'])['sha256']==o['sha256']
print(json.dumps(dict(main=identity(main), freeze=identity(OUT/'freeze.json'), total_files=len(objects)+1, bound_count=len(objects)), indent=2))
