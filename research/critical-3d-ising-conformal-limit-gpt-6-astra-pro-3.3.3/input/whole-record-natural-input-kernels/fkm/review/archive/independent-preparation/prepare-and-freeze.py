from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parent
BASE=ROOT.parents[1]
assert not (ROOT/'freeze.json').exists()
def ident(p):
    b=p.read_bytes()
    return {'path':str(p.relative_to(ROOT)), 'bytes':len(b),'LF':b.count(b'\n'),'CR':b.count(b'\r'),'sha256':hashlib.sha256(b).hexdigest(),'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}
def put(p,b):
    p.parent.mkdir(parents=True,exist_ok=True)
    assert not p.exists(),p
    p.write_bytes(b)
def jout(name,x):put(ROOT/name,(json.dumps(x,ensure_ascii=False,indent=2)+'\n').encode())
def frozen_copy(origin,freeze,oldpath,key,fresh):
    obj=json.loads(freeze.read_text()); row=next(x for x in obj['objects'] if x['path']==oldpath)
    dst=ROOT/'sources'/(key+'.md');put(dst,origin.read_bytes());z=ident(dst)
    assert z['sha256']==row['sha256'],key
    return z|{'id':key,'origin':str(origin),'original_freeze':str(freeze),'original_freeze_sha256':hashlib.sha256(freeze.read_bytes()).hexdigest(),'original_member':row,'fresh_ranges_inclusive':fresh,'fresh_LF':sum(b-a+1 for a,b in fresh),'retained_reading_counted_as_fresh':0}

nf=BASE/'own-natural-fk-prefix-intake'
mp=BASE/'natural-prefix-approximation-review/source-preparation'
rm=BASE/'proper-q-root-moment-followup'
rows=[]
for key,n in [('NFK',246),('NFK-review',108)]: rows.append(frozen_copy(nf/'sources'/(key+'.md'),nf/'freeze.json','sources/'+key+'.md',key,[[1,n]]))
for key,n in [('MPK',154),('MPK-review',146)]: rows.append(frozen_copy(mp/'sources'/(key+'.md'),mp/'freeze.json','sources/'+key+'.md',key,[[1,n]]))
for key,n in [('PCC',118),('PCC-review',77)]: rows.append(frozen_copy(rm/'sources'/(key+'.md'),rm/'freeze.json','sources/'+key+'.md',key,[[1,n]]))
raw=frozen_copy(nf/'sources/author-frozen.md',nf/'freeze.json','sources/author-frozen.md','NFK-author-frozen',[])
raw['scope']='identity-only duplicate; all 242 LF already contained and read in canonical NFK LF5-246; zero double count'
rows.append(raw)
canonical=(ROOT/'sources/NFK.md').read_bytes(); original=(ROOT/'sources/NFK-author-frozen.md').read_bytes()
lines=canonical.splitlines(keepends=True)
assert b''.join(lines[4:])==original
jout('canonical-mapping.json',{'canonical':ident(ROOT/'sources/NFK.md'),'author_original':ident(ROOT/'sources/NFK-author-frozen.md'),'operation':'Remove precisely first four LF-terminated publication/navigation lines in memory only; original body byte-equal.','prefix_utf8':b''.join(lines[:4]).decode(),'source_or_author_body_modified':False})

r=json.loads((ROOT/'acquisition/IH.json').read_text())
assert not r['response'].get('isError')
b=r['response']['structuredContent']['content'].encode()
put(ROOT/'sources/IH.md',b)
z=ident(ROOT/'sources/IH.md')
assert z['sha256']=='dfc1b428c981d08ccbaad729e89b4584d65df1e51383f74f860dca982fe11a19'
assert z['git_blob']=='20a46f1520944cf769ff1b7f05be05c2660df841'
rows.append(z|{'id':'IH','url':r['url'],'fresh_fixed_GET':True,'fixed_ref':'3f4424e14234e47fa5fc8c49252d5959a7e515cd','fresh_ranges_inclusive':[[1,145]],'fresh_LF':145,'retained_reading_counted_as_fresh':0,'unread_ranges_inclusive':[[146,z['LF']]],'identity_crosscheck':'Independently matches NFK source-identities.json IH hash and blob; full deeper primary chain not reread.'})

for key,p in [('NFK-intake-freeze',nf/'freeze.json'),('MPK-old-preparation-freeze',mp/'freeze.json'),('PCC-RM-author-freeze',rm/'freeze.json'),('MPK-fixed-GET-records',mp/'bindings/MPK-fixed-GET-records.json')]:put(ROOT/'bindings'/(key+'.json'),p.read_bytes())
na=json.loads((nf/'acquisition-identities.json').read_text())
jout('bindings/NFK-original-fixed-GET-projection.json',{'fixed_ref':na['fixed_ref'],'tree':na['tree'],'records':[x for x in na['records'] if x['local'] in ['sources/NFK.md','sources/NFK-review.md','sources/author-frozen.md']],'new_GETs_this_preparation':0})
ms=json.loads((mp/'source-identities.json').read_text())
records=ms.get('sources',ms.get('records',[]))
if not records:
    records=next(v for v in ms.values() if isinstance(v,list) and v and isinstance(v[0],dict) and 'key' in v[0])
projection=[x for x in records if x.get('key') in ['MPK','MPK-review']]
assert len(projection)==2
jout('bindings/MPK-old-identity-projection.json',{'source':str(mp/'source-identities.json'),'source_sha256':hashlib.sha256((mp/'source-identities.json').read_bytes()).hexdigest(),'records':projection,'prior_reading_scopes_not_inherited':True,'new_GETs_this_preparation':0})

jout('source-identities.json',{'sources':rows,'source_objects':len(rows),'unique_semantic_source_bodies':7,'fresh_complete_body_count':4,'fresh_unique_LF':sum(x['fresh_LF'] for x in rows),'new_ancestor_votes':0,'new_candidate_read':False,'NA_proof_or_review_read':False,'source_sourceprep_only_metadata_access':'The old independent preparation containing MPK copies was accessed only for old source bodies, metadata bindings and freeze; not the NA candidate or review.'})
assert sum(x['fresh_LF'] for x in rows)==994
jout('read-scope.json',{'fresh_full':{'NFK':[[1,246]],'NFK-review':[[1,108]],'MPK':[[1,154]],'MPK-review':[[1,146]]},'fresh_selected':{'IH':[[1,145]],'PCC':[[1,118]],'PCC-review':[[1,77]]},'unread_copied':{'IH':[[146,420]],'PCC':[[119,384]],'PCC-review':[[78,137]]},'identity_only_duplicate':['NFK-author-frozen: canonical body LF5-246; no additional semantic LF'],'fresh_unique_LF':994,'retained_disjoint_LF_claimed_for_this_preparation':0,'new_full_primary_articles':0,'deeper_source_boundary':['No fresh complete IH review.','CFK/CCS/FG/UC/CK/KS/P44/P45 cited contracts read through NFK and complete review, not fresh full ancestor rereading.'],'display_repair':'Aggregated output truncated inside MPK main; the entire 154 LF main was re-read separately. Both complete reviews fully displayed. No reading credit is taken from truncated metadata.'})
jout('execution-and-role-ledger.json',{'preparer':'/root/new_unit_intake','stage':'candidate-before independent old-source preparation','candidate_received_or_read':False,'NA_candidate_or_review_read':False,'new_proof_contribution':False,'new_proof_formula_sent_to_author':False,'ancestor_review_votes':0,'mathematical_programs':0,'received_helpers_executed':0,'remote_mutations':0,'repository_or_old_packet_edits':0,'fresh_read_only_GETs':1,'successful_selfwritten_uv_metadata_runs':1,'metadata_command':'uv run --no-project python fixed-mark-natural-kernel-review/source-preparation/prepare-and-freeze.py','mathematical_failures':0,'shell_navigation_no_match':'Bounded rg filename search for IH returned no local filename; not a proof absence assertion; the exact old source was fetched.','aggregate_display_truncation':'MPK main repaired by complete separate display; metadata truncation not treated as semantic reading.','roles':'Historical CP/HC/RM authorship and AR/GM/UC/CK and other reviews disclosed; NFK/MPK source-thread root/agent names not identified with present actors merely by name.','preparation_scope_message_to_author':'Only four old fullread counts and three selected ranges; no new formula, proof seed or candidate request.'})
objs=[ident(p) for p in sorted(ROOT.rglob('*')) if p.is_file() and p.name!='freeze.json']
jout('freeze.json',{'format':'exact-byte-candidate-before-source-preparation-v1','new_review_votes':0,'bound_count':len(objs),'objects':objs})
print(json.dumps({'files':len(objs)+1,'bound':len(objs),'main':ident(ROOT/'source-preparation.md'),'freeze':ident(ROOT/'freeze.json'),'fresh_unique_LF':994,'sources':len(rows)},ensure_ascii=False,indent=2))
