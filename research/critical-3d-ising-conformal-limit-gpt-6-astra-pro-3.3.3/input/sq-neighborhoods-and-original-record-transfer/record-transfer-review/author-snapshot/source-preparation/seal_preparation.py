from pathlib import Path
import hashlib,json
B=Path('/workspace/scratch/028fc82c1e64')
D=Path(__file__).resolve().parent
assert not (D/'freeze.json').exists()
def ident(p):
 b=p.read_bytes()
 return dict(bytes=len(b),LF=b.count(b'\n'),CR=b.count(b'\r'),sha256=hashlib.sha256(b).hexdigest(),git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())
N='native-prediction-frontier-followup/source-preparation/sources/'
S='selected-scale-native-capture-frontier/source-preparation/sources/'
L='selected-scale-native-capture-frontier/late-old-sources/'
Q='sq-selected-scale-interface-review/source-preparation/sources/'
spec=[
 ('NS','core-reference-occupation-followup/sources/NS.md',[(1,116)],[],[(117,266)]),
 ('SP',N+'SP.md',[(1,278)],[],[]),('SP-review',N+'SP-review.md',[],[(1,239)],[]),
 ('CD',N+'CD.md',[(1,209)],[],[]),('CD-review',N+'CD-review.md',[],[(1,87)],[]),
 ('LH',N+'LH.md',[(1,132)],[(133,209)],[]),('LH-review-v2',N+'LH-review-v2.md',[],[(1,83)],[]),
 ('SSW',S+'SSW.md',[(1,293)],[],[]),('SSW-review',S+'SSW-review.md',[],[(1,119)],[]),
 ('PQ',L+'ns-bounded-prefix-response-comparison.md',[(1,344)],[],[]),
 ('P44-review',L+'review-p44-bounded-response-and-common-potential.md',[],[(1,331)],[]),
 ('CE',S+'CE.md',[(1,350)],[],[]),('P45-review',L+'review-p45-bounded-current-event.md',[],[(1,313)],[]),
 ('SQE','sq-selected-scale-interface-followup/original-sq-neighborhoods-and-existing-record-scales.md',[(1,145)],[],[]),
 ('SQE-review','sq-selected-scale-interface-continuation-review/review-original-sq-neighborhoods-and-existing-record-scales.md',[],[(1,84)],[]),
 ('SNC-v2',N+'SNC-v2.md',[(1,177)],[],[]),('SNC-review',N+'SNC-review.md',[],[(1,79)],[]),
 ('GW',Q+'GW.md',[(1,155)],[(156,520),(650,1018)],[(521,649)]),
 ('GW-review',Q+'GW-review.md',[],[(1,189)],[])
]
records=[]
for label,rel,fresh,retained,unread in spec:
 p=B/rel;i=ident(p);intervals=fresh+retained+unread
 assert sorted(n for a,b in intervals for n in range(a,b+1))==list(range(1,i['LF']+1)),label
 out=D/'sources'/f'{label}.md';out.parent.mkdir(exist_ok=True);out.write_bytes(p.read_bytes());assert ident(out)==i
 records.append(dict(label=label,source_path=str(p),copy_path=str(out.relative_to(D)),**i,fresh_ranges=fresh,retained_ranges=retained,unread_ranges=unread))
binds=[
 ('NPF-prep-identities.json','native-prediction-frontier-followup/source-preparation/identities.json'),
 ('NPF-prep-freeze.json','native-prediction-frontier-followup/source-preparation/freeze.json'),
 ('SNC-review-prep-reading.json','selected-scale-native-capture-review/source-preparation/read-scope.json'),
 ('SNC-review-prep-freeze.json','selected-scale-native-capture-review/source-preparation/freeze.json'),
 ('SQE-review-prep-freeze.json','sq-selected-scale-interface-review/source-preparation/freeze.json'),
 ('SQE-review-freeze.json','sq-selected-scale-interface-continuation-review/freeze.json'),
 ('SNC-v2-correction.json','selected-scale-native-capture-frontier-v2/correction.json'),
 ('SNC-v2-freeze.json','selected-scale-native-capture-frontier-v2/freeze.json')]
br=[]
for label,rel in binds:
 p=B/rel;out=D/'bindings'/label;out.parent.mkdir(exist_ok=True);out.write_bytes(p.read_bytes());assert ident(out)==ident(p)
 br.append(dict(source_path=str(p),copy_path=str(out.relative_to(D)),**ident(p)))
count=lambda key:sum(b-a+1 for r in records for a,b in r[key])
ledger=dict(role='prospective author old-source preparation, no new review vote',sources=records,bindings=br,
 fresh_distinct_LF=count('fresh_ranges'),retained_distinct_LF=count('retained_ranges'),unread_LF=count('unread_ranges'),
 execution=dict(mathematical_programs=0,received_helpers=0,GET=0,selfwritten_uv_metadata_success=1,metadata_failure=0,
 local_navigation_failures=['new directory absent','old SQE read-scope.json absent'],
 display_truncations_repaired=['SSW205-270','SNC45-155']))
(D/'sources-and-reading.json').write_text(json.dumps(ledger,ensure_ascii=False,indent=2)+'\n')
files=[dict(path=str(p.relative_to(D)),**ident(p)) for p in sorted(D.rglob('*')) if p.is_file()]
(D/'freeze.json').write_text(json.dumps(dict(status='old-source preparation frozen; no new theorem',bound_count=len(files),files=files),ensure_ascii=False,indent=2)+'\n')
print(json.dumps(dict(total_files=len(files)+1,bound=len(files),freeze=ident(D/'freeze.json'),fresh=count('fresh_ranges'),retained=count('retained_ranges'),unread=count('unread_ranges')),ensure_ascii=False))
