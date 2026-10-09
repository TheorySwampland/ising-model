from pathlib import Path
import hashlib, json, shutil, sys

ROOT=Path('/workspace/scratch/028fc82c1e64')
HERE=ROOT/'proper-q-spatial-tail-continuation-review'
AUTHOR=ROOT/'original-q-spatial-occupation-followup'
PREP=ROOT/'proper-q-spatial-tail-review/source-preparation'

def ident(b):
    return dict(bytes=len(b), LF=b.count(b'\n'), CR=b.count(b'\r'),
                sha256=hashlib.sha256(b).hexdigest(),
                git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())
def dump(p,x):
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
def check(data,row):
    result=ident(data)
    for k,v in result.items(): assert row[k]==v,(row.get('path'),k,row[k],v)
    return result
def verify_packet(folder,expected_sha):
    raw=(folder/'freeze.json').read_bytes(); assert ident(raw)['sha256']==expected_sha
    obj=json.loads(raw)
    expected={'freeze.json'}|{r['path'] for r in obj['objects']}
    actual={str(p.relative_to(folder)) for p in folder.rglob('*') if p.is_file()}
    assert actual==expected,(folder,actual^expected)
    for row in obj['objects']: check((folder/row['path']).read_bytes(),row)
    return dict(freeze=ident(raw),bound=len(obj['objects']),files=len(actual))

author_result=verify_packet(AUTHOR,'a3befe7ef8e3ff36bfae98e4e16539a8aacf2eb6b01c628244861b2506f4d3b8')
prep_result=verify_packet(PREP,'3dee2a0adfcf80a32abb849fe022ae3454d730bad7fb3c4717556792ce48ee3f')
for old,sub in [(AUTHOR,'author-packet'),(PREP,'source-preparation')]:
    for p in old.rglob('*'):
        if p.is_file():
            target=HERE/sub/p.relative_to(old);target.parent.mkdir(parents=True,exist_ok=True)
            if target.exists(): assert target.read_bytes()==p.read_bytes()
            else: target.write_bytes(p.read_bytes())

scopes=json.loads((AUTHOR/'sources-and-read-scope.json').read_text())
for row in scopes['sources']:
    data=(AUTHOR/row['path']).read_bytes();check(data,row)
    if 'original_path' in row:
        assert Path(row['original_path']).read_bytes()==data
        frozen=json.loads(Path(row['binding_freeze']).read_text())
        candidates=[x for x in frozen['objects'] if x['sha256']==row['sha256'] and x['git_blob']==row['git_blob']]
        assert candidates,row['key']
common=[]
for name in ['OQ','OQ-review','FF','FF-review','WS','WS-review']:
    assert (AUTHOR/f'sources/{name}.md').read_bytes()==(PREP/f'sources/{name}.md').read_bytes()
    common.append(name)

bindings=json.loads((AUTHOR/'snapshot-path-bindings.json').read_text())
snapshot_data=Path(bindings['snapshot_source']).read_bytes();check(snapshot_data,bindings['snapshot_identity'])
snapshot=json.loads(snapshot_data)
assert snapshot['head']==bindings['fixed_ref']==snapshot['commit']['sha']
assert snapshot['tree']['sha']==snapshot['commit']['tree']['sha']==bindings['true_tree']
assert snapshot['tree'].get('truncated',False) is False
tree={x['path']:x for x in snapshot['tree']['tree']}
assert len(tree)==bindings['tree_entries']
for row in bindings['bound_paths']: assert tree[row['path']]==row
response_count=0
for row in scopes['sources']:
    if 'repository_path' in row:
        entry=tree[row['repository_path']]
        assert entry['sha']==row['git_blob'] and entry['size']==row['bytes']
    if 'response_path' in row:
        response=json.loads((AUTHOR/row['response_path']).read_text())
        assert response['ref']==bindings['fixed_ref']
        result=response.get('response',response.get('result'))
        assert not result.get('isError',False)
        content=result['structuredContent']
        assert content['content'].encode()==(AUTHOR/row['path']).read_bytes()
        assert content['sha']==row['git_blob']; response_count+=1

revision=json.loads((AUTHOR/'sources/BAC-revision.json').read_text())
v2=(AUTHOR/'sources/BAC-ledger-v2.json').read_bytes();v1=(AUTHOR/'sources/BAC-ledger-v1.reconstructed.json').read_bytes()
check(v1,revision['ledger_v1']);check(v2,revision['ledger_v2'])
reverse=v2.decode()
for change in revision['changes']:
    assert reverse.count(change['new'])==1
    reverse=reverse.replace(change['new'],change['old'])
assert reverse.encode()==v1
forward=v1.decode()
for change in revision['changes']:
    assert forward.count(change['old'])==1
    forward=forward.replace(change['old'],change['new'])
assert forward.encode()==v2
def differences(a,b,path=''):
    if type(a)!=type(b): return [path]
    if isinstance(a,dict):
        assert set(a)==set(b)
        return sum((differences(a[k],b[k],path+'/'+k) for k in a),[])
    if isinstance(a,list):
        assert len(a)==len(b)
        return sum((differences(x,y,path+'/'+str(i)) for i,(x,y) in enumerate(zip(a,b))),[])
    return [] if a==b else [path]
changed=differences(json.loads(v1),json.loads(v2))
assert set(changed)=={'/sources/7/actual_reading','/roles/audit_scale'}

evidence=dict(author=author_result,preparation=prep_result,common_sources_exact=common,
 author_sources_verified=len(scopes['sources']),selected_fixed_snapshot_paths=5,
 preserved_GET_responses_decoded=response_count,new_remote_GETs=0,
 BAC_ledger_exact_bidirectional_mapping=True,BAC_structural_changes=changed,
 original_author_and_preparation_unchanged=True,mathematical_programs=0,received_helpers_executed=0)
dump(HERE/'identity-evidence.json',evidence)
if sys.argv[1]=='verify':
    print(json.dumps(evidence,indent=2));sys.exit(0)
assert sys.argv[1]=='freeze'
main='review-gaussian-spatial-tails-of-original-query-occupation.md'
assert (HERE/main).is_file() and not (HERE/'freeze.json').exists()
dump(HERE/'review-execution.json',dict(reviewer='/root/transport_review',author='/root/new_unit_intake',verdict='PASS',mandatory_corrections=0,
 mathematical_programs=0,received_helpers_executed=0,new_remote_GETs=0,new_independent_review_votes=1,new_ancestor_review_votes=0,
 reviewer_new_metadata_invocations=2,commands=['uv run --no-project python proper-q-spatial-tail-continuation-review/verify_and_freeze.py verify','uv run --no-project python proper-q-spatial-tail-continuation-review/verify_and_freeze.py freeze'],
 source_preparation_frozen_before_candidate_access=True,author_math_code_present=False,
 author_helpers_static_read_only=['assemble_sources.py','seal_metadata.py'],interface_errors=[dict(event='One functions.exec JavaScript parse failure during attempted review creation',effect='No tool call or file write occurred; corrected subsequent invocation succeeded',mathematical_execution=False)],old_objects_modified=False,repository_or_remote_mutations=False))
objects=[dict(path=str(p.relative_to(HERE)),**ident(p.read_bytes())) for p in sorted(HERE.rglob('*')) if p.is_file() and p!=HERE/'freeze.json']
dump(HERE/'freeze.json',dict(schema='SO-complete-independent-review-v1',unit='Ising 3.3.3',reviewer='/root/transport_review',author='/root/new_unit_intake',verdict='PASS',mandatory_corrections=0,main=dict(path=main,**ident((HERE/main).read_bytes())),bound_count=len(objects),packet_count=len(objects)+1,new_independent_review_votes=1,new_ancestor_review_votes=0,mathematical_programs=0,received_helpers_executed=0,objects=objects))
verify_packet(AUTHOR,'a3befe7ef8e3ff36bfae98e4e16539a8aacf2eb6b01c628244861b2506f4d3b8')
verify_packet(PREP,'3dee2a0adfcf80a32abb849fe022ae3454d730bad7fb3c4717556792ce48ee3f')
print(json.dumps(dict(main=ident((HERE/main).read_bytes()),freeze=ident((HERE/'freeze.json').read_bytes()),files=len(objects)+1,bound=len(objects)),indent=2))
