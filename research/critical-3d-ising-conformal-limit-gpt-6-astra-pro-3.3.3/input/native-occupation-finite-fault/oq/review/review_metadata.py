"""Independent OQ reviewer metadata. Does not execute author helpers or do mathematics."""
from pathlib import Path
import hashlib
import json
import sys

BASE = Path('/workspace/scratch/028fc82c1e64')
HERE = Path(__file__).resolve().parent
AUTHOR = BASE/'core-tail-followup'
PREP = BASE/'original-q-occupation-review/source-preparation'

def ident(data):
    data.decode('utf-8')
    return {'bytes':len(data),'LF':data.count(b'\n'),'CR':data.count(b'\r'),
        'sha256':hashlib.sha256(data).hexdigest(),
        'git_blob':hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()}

def dump(path,obj):
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')

def verify_packet(path, expected_hash, count):
    freeze_data=(path/'freeze.json').read_bytes()
    assert ident(freeze_data)['sha256']==expected_hash
    freeze=json.loads(freeze_data)
    objs=freeze.get('objects',freeze.get('files',[]))
    assert len(objs)+1==count
    actual={str(p.relative_to(path)) for p in path.rglob('*') if p.is_file()}
    listed={o['path'] for o in objs}|{'freeze.json'}
    assert actual==listed,(path,actual^listed)
    checked=[]
    for o in objs:
        data=(path/o['path']).read_bytes()
        i=ident(data)
        for key in ['bytes','LF','CR','sha256']:
            assert i[key]==o[key],(path,o['path'],key)
        assert i['git_blob']==o.get('git_blob',o.get('blob'))
        checked.append({'path':o['path'],**i})
    return {'original_directory':str(path),'freeze_identity':ident(freeze_data),
            'bound_verified':len(objs),'files_verified':count,'objects':checked}

def copy_packet(origin,target):
    for p in sorted(origin.rglob('*')):
        if p.is_file():
            q=target/p.relative_to(origin)
            q.parent.mkdir(parents=True,exist_ok=True)
            q.write_bytes(p.read_bytes())
            assert q.read_bytes()==p.read_bytes()

AUTHOR_SHA='cad3f056d2b895e58f3ee4354b379f79cd298ffe93ebbcd4efaee781206c340f'
PREP_SHA='d4da367918a8199817a56ba13de718bacdd99c7bbf82f2e61d66ee576d3d22e5'
POST = [
 ('WS','sources/WS.md',[[1,210]],'fresh complete; actual WS4–5, no new ancestor vote'),
 ('WS-review','sources/WS-review.md',[[1,104]],'fresh complete prior review, no new vote'),
 ('OE','sources/OE.md',[[1,55]],'fresh selected original sourced-plus-vacuum law and occupation ancestry'),
 ('LCN','sources/LCN.md',[[110,180]],'fresh selected old one-hit/two-hit identity and its conditional later scope'),
 ('DG','sources/DG.md',[[73,126]],'fresh selected restored-core identity and scope; earlier full reading retained'),
 ('CK','sources/CK.md',[[38,73]],'fresh selected target-covariance secant; earlier full reading retained'),
 ('FW','p39-intake/sources/FW.md',[[1,60],[250,366]],'fresh selected law, final theorems and limitation; no full proof audit'),
 ('FW-review','p39-intake/sources/FW-review.md',[[1,47]],'fresh selected verdict, exact version and primary qualification; no full review reread'),
 ('DPS','own108-intake/sources/DPS.md',[[1,52]],'fresh selected original TIP definition and priority; no full DPS read'),
]

if sys.argv[1]=='prepare':
    ev={'author':verify_packet(AUTHOR,AUTHOR_SHA,46),'preparation':verify_packet(PREP,PREP_SHA,31)}
    copy_packet(AUTHOR,HERE/'author')
    copy_packet(PREP,HERE/'source-preparation')
    sourceledger=json.loads((AUTHOR/'sources-and-scope.json').read_text())
    local=[]
    for o in sourceledger['objects']:
        data=(AUTHOR/o['packet_path']).read_bytes()
        i=ident(data)
        assert i['sha256']==o['sha256'] and i['git_blob']==o['git_blob']
        original=o['original_local_path']
        if original.startswith('/'):
            assert data==Path(original).read_bytes()
            local.append({'label':o['label'],'original':original,'copy':o['packet_path'],**i})
    ev['author_local_source_copies_verified']=local
    common=[]
    for p in (PREP/'sources').glob('*.md'):
        q=AUTHOR/'sources'/p.name
        if q.exists():
            assert p.read_bytes()==q.read_bytes()
            common.append(p.name)
    ev['common_sources_equal_to_independent_preparation']=sorted(common)
    ev['fresh_remote_requests_after_handoff']=0
    ev['received_helpers_executed']=0
    ev['mathematical_programs']=0
    dump(HERE/'identity-evidence.json',ev)
    readings=[{'key':k,'path':'author/'+p,**ident((AUTHOR/p).read_bytes()),
               'fresh_ranges':ranges,'scope':scope} for k,p,ranges,scope in POST]
    total=sum(b-a+1 for r in readings for a,b in r['fresh_ranges'])
    assert total==806
    dump(HERE/'read-scope.json',{
      'candidate':{'path':'author/original-query-occupation-and-polynomial-core-cost.md',
         **ident((AUTHOR/'original-query-occupation-and-polynomial-core-cost.md').read_bytes()),
         'scope':'fresh complete 1–192; all numbered OQ1–20 and all prose'},
      'candidate_metadata_read_completely':['review-request.md','sources-and-scope.json',
          'contribution-and-development-ledger.md','author-execution-ledger.json','author-self-check.md'],
      'independent_prefreeze_preparation':{'path':'source-preparation/freeze.json','sha256':PREP_SHA,
         'fresh_complete_source_LF':2712,'fresh_selected_source_LF':58,'fresh_total_LF':2770,
         'retained_DH_LF':208,'retained_AD_not_fresh_LF':347},
      'fresh_postfreeze_sources':readings,'fresh_postfreeze_complete_LF':314,
      'fresh_postfreeze_selected_LF':492,'fresh_postfreeze_total_LF':806,
      'combined_fresh_source_LF':3576,
      'not_read_fresh_postfreeze':['DPS-review full body','P39-report body','FW61–249',
         'FW-review48–183','DPS53–476','peer334-b29 underlying proofs/reviews',
         'received metadata helpers','all external primary proof ancestry'],
      'context_source_scope':'FW/DPS source selections only verify OQ attribution/law distinctions; no new FW/DPS mathematical verdict or inherited author full-read count.',
      'source_key_bases':'Author own108_objects packet_path is relative to own108-intake; p39_context_objects packet_path is relative to p39-intake.',
      'roles':'Reviewer CP/HC and SD author, DH/KR reviewer; no OQ proof contribution; no ancestor votes.',
      'mathematical_programs':0,'review_vote_scope':'One new complete OQ review only after final verdict'})
    print(json.dumps({'author_files_verified':46,'preparation_files_verified':31,
       'author_local_source_copies_verified':len(local),'common_source_copies':len(common),
       'fresh_postfreeze_source_LF':806,'mathematical_programs':0}))
elif sys.argv[1]=='freeze':
    verify_packet(AUTHOR,AUTHOR_SHA,46)
    verify_packet(PREP,PREP_SHA,31)
    for origin,label in [(AUTHOR,'author'),(PREP,'source-preparation')]:
        for p in origin.rglob('*'):
            if p.is_file():
                assert p.read_bytes()==(HERE/label/p.relative_to(origin)).read_bytes()
    objects=[{'path':str(p.relative_to(HERE)),**ident(p.read_bytes())}
             for p in sorted(HERE.rglob('*')) if p.is_file() and p!=HERE/'freeze.json']
    dump(HERE/'freeze.json',{'schema':'OQ-complete-nonauthor-review-v1','unit':'Ising 3.3.3',
        'reviewer':'/root/new_unit_intake','author':'/root/transport_review',
        'status':'PASS','mandatory_corrections':0,
        'main':'review-original-query-occupation-and-polynomial-core-cost.md',
        'author_freeze_sha256':AUTHOR_SHA,'source_preparation_freeze_sha256':PREP_SHA,
        'bound_count':len(objects),'packet_count':len(objects)+1,
        'new_complete_nonauthor_review_votes':1,'new_ancestor_votes':0,
        'mathematical_programs':0,'metadata_invocations':2,'metadata_failures':0,
        'objects':objects})
    print(json.dumps({'bound_count':len(objects),'packet_count':len(objects)+1,
         'main':ident((HERE/'review-original-query-occupation-and-polynomial-core-cost.md').read_bytes()),
         'freeze':ident((HERE/'freeze.json').read_bytes())}))
else:
    raise ValueError('prepare or freeze required')
