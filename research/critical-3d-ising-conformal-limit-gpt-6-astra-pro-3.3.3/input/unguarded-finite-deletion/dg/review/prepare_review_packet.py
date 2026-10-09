from pathlib import Path
import json,hashlib
ROOT=Path('/workspace/scratch/028fc82c1e64')
AUTHOR=ROOT/'finite-deletion-geometry-followup'
DEST=ROOT/'finite-deletion-geometry-review'
assert not DEST.exists()
def ident(b):
    return dict(bytes=len(b),LF=b.count(b'\n'),CR=b.count(b'\r'),sha256=hashlib.sha256(b).hexdigest(),
                git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())
def verify(directory,sha,count):
    fb=(directory/'freeze.json').read_bytes();f=json.loads(fb)
    assert ident(fb)['sha256']==sha
    names={'freeze.json'};records=[]
    for r in f['objects']:
        n=r['path'];assert not Path(n).is_absolute() and n not in names
        names.add(n);i=ident((directory/n).read_bytes())
        assert all(r[k]==v for k,v in i.items()),n
        records.append(dict(path=n,**i))
    assert names=={str(p.relative_to(directory)) for p in directory.rglob('*') if p.is_file()} and len(names)==count
    return dict(source=str(directory),freeze=ident(fb),files=count,bound_objects=len(records),all_exact=True,objects=records),names
author,names=verify(AUTHOR,'bd757e5f07ebe5c2c38ce4dac8c8abd614d112845ac6c20e21eecaa73914aef7',18)
ugdir=ROOT/'unguarded-core-kl-review'
ug,_=verify(ugdir,'5cd3521c5b57151543e1c62134ecf6ca76c3d7ea9d72d7ebd53be114e9c6d75f',47)
assert ident((AUTHOR/'linear-finite-deletion-and-core-kl.md').read_bytes())['sha256']=='e85e53cc36c14af397580f2f9ea161e209e6402939eaec2e690ff39e416eab36'
extras=['review-ambient-core-restoration-and-discounted-kl.md','freeze.json']
for name in sorted(names):
    p=DEST/'author-packet'/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes((AUTHOR/name).read_bytes())
extra_records=[]
for n in extras:
    p=DEST/'additional-sources/UG-review'/n;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes((ugdir/n).read_bytes())
    extra_records.append(dict(path=str(p.relative_to(DEST)),source=str(ugdir/n),**ident(p.read_bytes())))
def save(n,x):
    p=DEST/n;assert not p.exists()
    p.write_bytes((json.dumps(x,ensure_ascii=False,indent=2)+'\n').encode())
save('identity-evidence.json',dict(unit='Ising 3.3.3',purpose='metadata-only exact copies, not mathematical verification',
    author=author,additional_UG_review_packet_verification=ug,copied_UG_status_objects_only=extra_records,
    UG_entire_review_packet_copied=False,author_all_18_files_copied_exact=True,mathematical_program_runs=0))
scope=dict(unit='Ising 3.3.3',reviewer='/root',candidate=dict(path='author-packet/linear-finite-deletion-and-core-kl.md',
        complete_inclusive_ranges=[[1,120],[121,201]],unique_LF=201,all_DG1_to_DG19_and_unlabelled_proofs_read=True),
    fresh_complete_sources=[
        dict(path='author-packet/sources/SFN.md',range=[1,206],LF=206),
        dict(path='author-packet/sources/WS.md',range=[1,210],LF=210),
        dict(path='author-packet/sources/WS-review.md',range=[1,104],LF=104),
        dict(path='additional-sources/UG-review/review-ambient-core-restoration-and-discounted-kl.md',range=[1,145],LF=145)],
    fresh_complete_source_LF=665,
    retained_complete_sources=[
        dict(path='author-packet/sources/CP.md',LF=271),dict(path='author-packet/sources/CO.md',LF=236),
        dict(path='author-packet/sources/CO-review.md',LF=138),dict(path='author-packet/sources/CK.md',LF=230),
        dict(path='author-packet/sources/CK-review.md',LF=150),dict(path='author-packet/sources/UG.md',LF=242)],
    retained_complete_source_LF=1267,
    source_identity_basis='Every copied source is bound by the exact DG author freeze; actual additional UG review PASS and its whole 47-file frozen identity were checked after DG freeze.',
    other_complete_candidate_context=dict(review_request_LF=15,author_ledger_LF=17,search_scope_LF=13,source_ledger_LF=186),
    no_borrowed_reading='No fresh complete NS/DH/AD/FRA/P32 or external-primary audit claimed. Other authors/reviewers source counts are not transferred.',
    roles=dict(DG_author='foundation_audit',DG_reviewer='root',UG_authors=['root','foundation_audit'],
        UG_independent_reviewer='new_unit_intake',
        DG_reviewer_contribution='Direction and receipt of author-derived formula notices only; no DG construction, derivation or repair supplied.',
        review_type='Complete nonauthor DG review with prior formula awareness; not blind, and no new UG/ancestor review vote.'),
    separate_work='Root coordinates publication of other already reviewed same-unit batches during this continuation. Those actions do not alter this author or review-source packet.')
save('read-scope.json',scope)
save('review-execution-ledger.json',dict(unit='Ising 3.3.3',reviewer='/root',
    actual_operations=['Complete DG main and request/ledger/source-scope reading','Fresh full SFN and WS main/review reading','Fresh full actual UG independent review reading',
        'Analytic reconstruction of all DG1–19 and scope statements','Metadata-only identity verification and exact copying'],
    new_DG_proof_steps_supplied_to_author=0,author_repairs=0,received_helpers_executed=0,
    mathematical_programs=0,enumerations=0,symbolic_checkers=0,numerical_scans=0,simulations=0,test_replays=0,
    historical_SFN_checker='The old source reports one author checker and finite calibration. It was read as history, not run or relabelled as this review evidence.',
    writes='This script only creates this fresh review directory. Separate root publication actions are recorded in their own receipts; no DG author, old source, peer unit or remote proof is modified by the review.',
    external_searches_by_reviewer=0,external_messages_sent=0,new_ancestor_review_votes=0))
print(json.dumps(dict(directory=str(DEST),author_files=18,additional_source_objects=2,metadata_files=3,
    author_and_full_UG_review_freezes_exact=True,mathematical_programs=0)))
