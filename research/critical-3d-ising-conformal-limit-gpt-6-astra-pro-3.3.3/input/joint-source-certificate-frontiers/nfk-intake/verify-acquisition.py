from pathlib import Path
import hashlib
import json

BASE=Path('/workspace/scratch/028fc82c1e64')
OUT=BASE/'own-natural-fk-prefix-intake'
U='research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/'
REF='2a681a4494ab5998af53f098089fd44e6938eaac'
TREE='b5de58f9dc4706d468550140f8a1f8aec5a3022d'

def ident(data):
    return {'bytes':len(data),'LF':data.count(b'\n'),'CR':data.count(b'\r'),
      'sha256':hashlib.sha256(data).hexdigest(),
      'git_blob':hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()}

def write(name,obj):
    p=OUT/name
    assert not p.exists()
    p.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')

snap_path=BASE/'iic-local-infinite-meetings-cas-parent-1.json'
snap_raw=snap_path.read_bytes(); snap=json.loads(snap_raw)
assert snap['head']==REF and snap['commit']['sha']==REF
assert snap['commit']['tree']['sha']==TREE
assert snap['tree']['sha']==TREE and snap['tree']['truncated'] is False
entries={e['path']:e for e in snap['tree']['tree']}
assert len(entries)==len(snap['tree']['tree'])
records=[]
for p in sorted((OUT/'acquisition').glob('*.json'),key=lambda p:int(p.stem)):
    a=json.loads(p.read_bytes()); assert a['fixed_ref']==REF
    data=(OUT/a['local']).read_bytes(); info=ident(data); tree_entry=entries[U+a['path']]
    assert info['git_blob']==a['returned_sha']==tree_entry['sha']
    assert info['bytes']==tree_entry['size'] and tree_entry['type']=='blob' and tree_entry['mode']=='100644'
    records.append({**a,'identity':info,'tree_entry':tree_entry})
assert len(records)==9
ledger=json.loads((OUT/'sources/source-identities.json').read_bytes())
maps=ledger['canonical_maps']
main=(OUT/'sources/NFK.md').read_bytes(); raw=(OUT/'sources/author-frozen.md').read_bytes()
prefix=maps[0]['prefix_exact'].encode()
assert main==prefix+raw
assert ident(raw)['git_blob']==maps[0]['source_blob']
for key in ['bytes','LF','sha256']: assert ident(main)[key]==maps[0]['target_identity'][key]
review=(OUT/'sources/NFK-review.md').read_bytes()
assert ident(review)['git_blob']==maps[1]['source_blob']
raw_review_record=next(o for o in ledger['raw_objects'] if o['key']=='NFK123_review')
assert entries[raw_review_record['path']]['sha']==ident(review)['git_blob']
raw_files={'NFK122_main':'author-frozen.md','NFK122_metadata':'author-metadata.json',
           'NFK123_review':'NFK-review.md','NFK123_review_metadata':'review-metadata.json'}
for o in ledger['raw_objects']:
    data=(OUT/'sources'/raw_files[o['key']]).read_bytes(); info=ident(data)
    assert info['git_blob']==o['blob_sha']==entries[o['path']]['sha']
    for k in ['bytes','LF','sha256']:assert info[k]==o[k]
author=json.loads((OUT/'sources/author-metadata.json').read_bytes())
reviewmeta=json.loads((OUT/'sources/review-metadata.json').read_bytes())
pub=json.loads((OUT/'sources/publication-precommit.json').read_bytes())
for k in ['bytes','LF','sha256']:assert ident(raw)[k]==author['main_identity'][k]
for k in ['bytes','LF','sha256']:assert ident(review)[k]==reviewmeta['review'][k]

write('acquisition-identities.json',{'fixed_ref':REF,'tree':TREE,'actual_fixed_GETs':9,'records':records,
 'raw_review_extra_GET':False,'raw_review_binding':'Canonical review bytes match exact raw blob in fixed tree',
 'snapshot_path':str(snap_path),'snapshot_identity':ident(snap_raw),
 'snapshot_acquisition':'Parent-provided complete actual snapshot; independently checked head/tree/path/size/blob fields, not a fresh full-tree GET',
 'canonical_main_map':{'prefix_bytes':len(prefix),'prefix_LF':prefix.count(b'\n'),'raw_identity':ident(raw),'canonical_identity':ident(main),'inverse_exact':True},
 'canonical_review_identity':ident(review),'canonical_review_equals_raw':True,
 'old_objects_modified':False,'mathematical_programs':0,'received_helpers':0})
write('tree-projection.json',{'head':REF,'tree':TREE,'truncated':False,'snapshot_identity':ident(snap_raw),
 'selected_entries':[entries[p] for p in sorted({r['tree_entry']['path'] for r in records}|{o['path'] for o in ledger['raw_objects']})]})
projection={
 'source_ledger':{k:ledger[k] for k in ['schema','unit','batch','original_goal','preparation','raw_objects','canonical_maps','review_contract']},
 'author_metadata_top_keys':list(author),
 'author_metadata_selected':{k:author[k] for k in author if k in ['schema','object','title','manuscript_status','main_identity','roles','execution','execution_and_failures','freeze','readback','source_cutoff','fresh_reading','limits','stopping_boundary']},
 'review_metadata_top_keys':list(reviewmeta),
 'review_metadata_selected':{k:reviewmeta[k] for k in reviewmeta if k not in ['sources','objects','source_records','source_objects']},
 'publication_top_keys':list(pub),
 'publication_status':pub.get('publication_status'),
 'publication_current_record_only':{k:pub[k] for k in pub if k in ['schema','batch','unit','prepared_utc','parent','base','expected_parent','canonical_maps','declared_paths','declared_files','new_files','freeze']},
 'reading_caveat':'JSON is projected for identity/mapping/roles; no imported actor source-reading claim is a personal read here; publication object is precommit, not a later receipt.'}
write('provenance-projection.json',projection)
print(json.dumps({'status':'PASS','source_identities':[{ 'local':r['local'],**r['identity']} for r in records],
 'author_metadata_keys':list(author),'review_metadata_keys':list(reviewmeta),'publication_keys':list(pub)},indent=2))
