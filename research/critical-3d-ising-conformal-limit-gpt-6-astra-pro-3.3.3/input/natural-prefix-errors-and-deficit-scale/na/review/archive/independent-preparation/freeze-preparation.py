from pathlib import Path
import json, hashlib
from datetime import datetime, timezone

R=Path('/workspace/scratch/028fc82c1e64')
D=R/'natural-prefix-approximation-review/source-preparation'
def ident(b):
    return dict(bytes=len(b),LF=b.count(b'\n'),CR=b.count(b'\r'),sha256=hashlib.sha256(b).hexdigest(),git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())
def read(p): return json.loads((R/p).read_bytes())
def enc(x): return (json.dumps(x,ensure_ascii=False,indent=2)+'\n').encode()
def frozen_row(freeze,path,raw):
    d=read(freeze); hits=[x for x in d['objects'] if x['path']==path]
    assert len(hits)==1,(freeze,path)
    row=hits[0]
    assert all(row[k]==v for k,v in ident(raw).items()),(freeze,path)
    return dict(freeze=freeze,freeze_identity=ident((R/freeze).read_bytes()),row=row)

assert not (D/'freeze.json').exists()
assert sorted(p.relative_to(D).as_posix() for p in D.rglob('*') if p.is_file())==['freeze-preparation.py']
N='own-natural-fk-prefix-intake/'
W='bounded-window-ui-review/source-preparation/'
B='iic-intersection-bubble-followup/'
H=B+'source-preparation/'
M='natural-prefix-approximation-followup/later-sources/'
specs=[
 ('NFK',N+'sources/NFK.md',[[1,246]],N+'freeze.json','sources/NFK.md'),
 ('NFK-review',N+'sources/NFK-review.md',[[1,108]],N+'freeze.json','sources/NFK-review.md'),
 ('NFK-report',N+'sources/report.md',[[1,74]],N+'freeze.json','sources/report.md'),
 ('B38-card',N+'sources/postfreeze-b38-source-scope.md',[[1,93]],N+'freeze.json','sources/postfreeze-b38-source-scope.md'),
 ('WS',W+'sources/WS.md',[[1,210]],W+'freeze.json','sources/WS.md'),
 ('WS-review',W+'sources/WS-review.md',[[1,104]],W+'freeze.json','sources/WS-review.md'),
 ('GW',W+'sources/GW.md',[[1,110]],W+'freeze.json','sources/GW.md'),
 ('GW-review',W+'sources/GW-review.md',[[1,125]],W+'freeze.json','sources/GW-review.md'),
 ('BI',B+'independent-iic-intersections-and-bubble-growth.md',[[1,55]],B+'freeze.json','independent-iic-intersections-and-bubble-growth.md'),
 ('H2',H+'sources/H.md',[[1,175]],H+'freeze.json','sources/H.md'),
 ('H2-review',H+'sources/H-review.md',[[1,210]],H+'freeze.json','sources/H-review.md'),
 ('MPK',M+'MPK.md',[[1,154]],None,None),
 ('MPK-review',M+'MPK-review.md',[[1,146]],None,None),
]
snapshot=read('iic-local-infinite-meetings-postupload1-parent.json')
assert snapshot['head']=='2a681a4494ab5998af53f098089fd44e6938eaac'
assert snapshot['commit']['tree']['sha']==snapshot['tree']['sha']=='b5de58f9dc4706d468550140f8a1f8aec5a3022d'
assert not snapshot['tree']['truncated']
leaves={x['path']:x for x in snapshot['tree']['tree'] if x['type']!='tree'}
get_records=read(M+'mpk-get-records.json')
assert get_records['fixed_ref']==snapshot['head'] and get_records['true_tree']==snapshot['tree']['sha']
get_map={x['key']:x for x in get_records['records']}
mpk_names={'MPK':'marked-prefix-kernel-obstruction-batch35.md','MPK-review':'review-marked-prefix-kernel-obstruction-batch35.md'}
rows=[]; writes=[]
for key,origin,ranges,freeze,path in specs:
    raw=(R/origin).read_bytes(); info=ident(raw)
    assert all(1<=a<=b<=info['LF'] for a,b in ranges)
    if freeze:
        binding=frozen_row(freeze,path,raw)
    else:
        remote='research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/'+mpk_names[key]
        leaf=leaves[remote]; assert leaf['mode']=='100644' and leaf['type']=='blob'
        assert leaf['sha']==get_map[key]['sha']==info['git_blob']
        assert leaf.get('size',info['bytes'])==info['bytes']
        expected={'MPK':'c1bde88dae3457f80aa75c020301c5c16fb6ed35e8506f3da631d5262c16e11b','MPK-review':'22300ed54e544b14394ac4daf70c5da1beece4042510758f3d8962f61a69d8bb'}[key]
        assert info['sha256']==expected
        binding=dict(fixed_ref=snapshot['head'],true_tree=snapshot['tree']['sha'],actual_root_saved_snapshot='iic-local-infinite-meetings-postupload1-parent.json',leaf=leaf,received_old_source_GET_record=get_map[key],new_root_GETs=0)
    if key in ['H2','H2-review']:
        canonical=R/'ising-model/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work'/('critical-bubble-hardy-growth.md' if key=='H2' else 'review-critical-bubble-hardy-growth.md')
        assert raw==canonical.read_bytes()
    copy='sources/'+key+'.md'
    writes.append((D/copy,raw))
    rows.append(dict(key=key,origin=str(R/origin),copy=copy,**info,actual_fresh_ranges=ranges,actual_fresh_LF=sum(b-a+1 for a,b in ranges),full_body_read=ranges==[[1,info['LF']]],binding=binding))
assert sum(x['actual_fresh_LF'] for x in rows)==1810
bindings=[('NFK-intake-freeze.json',N+'freeze.json'),('WS-GW-old-preparation-freeze.json',W+'freeze.json'),('BI-author-freeze.json',B+'freeze.json'),('H2-source-preparation-freeze.json',H+'freeze.json'),('MPK-fixed-GET-records.json',M+'mpk-get-records.json')]
for name,path in bindings: writes.append((D/'bindings'/name,(R/path).read_bytes()))
now=datetime.now(timezone.utc).isoformat()
scope=dict(reader='root',unit='Ising 3.3.3',status='Independent old-source preparation frozen before reception of any new natural-prefix approximation candidate or formula',created_utc=now,sources=rows,fresh_distinct_LF=1810,complete_source_bodies=sum(x['full_body_read'] for x in rows),selected_source_bodies=sum(not x['full_body_read'] for x in rows),retained_LF_counted_as_fresh=0,new_review_votes=0,new_root_proof_contribution=False,root_role='Question and coordination only; independent old-source reading and later full-review role',candidate_content_received=False,new_external_primary_requests=0,new_root_remote_GETs=0,received_helpers_executed=0,mathematical_programs=0,self_written_uv_metadata_successes_in_this_preparation=1,source_scope_messages=[dict(kind='MPK main SHA256 message transcription',incorrect_message_digest_rejected=True,corrected_against_actual_source_and_root_fixed_tree=True,source_body_edited=False)],ancestor_roles_policy='Source-thread actors and historical roles remain as in source bodies; no identity or review vote is inferred from a shared root or agent name.')
main="""# Independent source preparation: natural-input prefix approximation

Ising 3.3.3. Reader and prospective complete nonauthor reviewer: root. This preparation is frozen before reception of any new candidate or formula from the designated author foundation-audit. Root has supplied only the research question and review requirements, with no new proof contribution.

The actual question is whether the exact natural-FK prefix obstruction has a quantitative approximation consequence at the original complete Gaussian marked-deficit scale, and what its genuine limitations are. This is a question, not an adopted new theorem. The original Ising conformal problem stays OPEN.

Root has actually displayed and read 1,810 distinct source LF in the continued preparation. NFK main/review/report/B38 card total 521 LF; WS main/review total 314 LF; GW main 1–110 and review 1–125 total 235 LF; BI 1–55; H2 main 1–175 and review 1–210; MPK main/review total 300 LF. Eight source bodies were completely read, and five are explicitly selected. The entire copied GW or H2 file is not represented as entirely read. Earlier displays retained in this continued context are included once; no other reader's ranges are inherited.

The natural input pair, fixed-mark conditioning, full physical labels, proper P/Q normalizers, legal final query answer and completed-submeasure boundary come from NFK. WS and the selected GW body supply same-state Gaussian width and complete-label fourth-moment conventions. BI and the read H2 proof provide the actual critical bubble divergence and all-real logarithmic lower bound; the stronger H2 statement is not misattributed to the literal DCP Remark 1.9. Root did not freshly read those external primary papers in this preparation.

MPK is an older peer334 result for a different quadratic/quartic spin input pair. Its common-kernel domination and weighted total-variation stability are already paid; the generic argument must not be renamed as a new information theorem. Its main and full review were actually read. Both bodies match the received fixed-head GET records and the corresponding leaves in root's actual saved 2a681a… tree. A message briefly mistyped the MPK main SHA; the corrected actual digest is verified. No source body was edited.

All thirteen source copies match the indicated old freeze rows or actual saved fixed-tree leaves, including bytes, LF/CR, SHA256 and Git blob. The source origin and each read range are explicit in source-identities.json. The known same-unit and other-unit sources retain their own author/reviewer roles. No new ancestor vote is created, and source-thread actors are not equated with current actors by name.

No candidate mathematical result is accepted in this preparation. No received helper, mathematical program, enumeration, simulation, symbolic experiment or new external-primary request was used. One self-written uv metadata operation creates and freezes only this new scratch preparation. The designated author's existing preparation and all old packets remain untouched.
"""
writes.extend([(D/'source-preparation.md',main.encode()),(D/'source-identities.json',enc(scope)),(D/'verification.json',enc(dict(all_thirteen_sources_exact=True,actual_fresh_ranges_checked=True,actual_distinct_fresh_LF=1810,MPK_root_saved_true_tree_verified=True,old_objects_modified=0,new_math_votes=0,candidate_received_before_freeze=False,checked_at=now)))])
assert len({str(p) for p,b in writes})==len(writes)
for p,b in writes:
    assert not p.exists(),p
    p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b)
objects=[dict(path=p.relative_to(D).as_posix(),**ident(p.read_bytes())) for p in sorted(D.rglob('*')) if p.is_file()]
freeze=dict(schema='root-independent-old-source-preparation-v1',unit='Ising 3.3.3',status='frozen before new candidate reception',created_utc=now,objects=objects,bound_count=len(objects),total_file_count=len(objects)+1,new_review_votes=0,root_new_proof_contribution=False,mathematical_programs=0,received_helpers_executed=0,fresh_distinct_LF=1810)
(D/'freeze.json').write_bytes(enc(freeze))
for o in objects: assert ident((D/o['path']).read_bytes())=={k:o[k] for k in ident(b'')}
print(json.dumps(dict(files=len(objects)+1,bound=len(objects),main=ident((D/'source-preparation.md').read_bytes()),freeze=ident((D/'freeze.json').read_bytes()),fresh_distinct_LF=1810,candidate_received=False,mathematical_programs=0,received_helpers_executed=0,self_written_uv_metadata_successes=1)))
