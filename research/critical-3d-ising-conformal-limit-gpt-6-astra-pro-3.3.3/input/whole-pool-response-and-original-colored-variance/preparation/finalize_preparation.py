"""Self-authored byte-only finalizer for the WPV old-source preparation."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import sys

WORK = Path('/workspace/scratch/028fc82c1e64')
BASE = WORK / 'oct11-main-frontier-audit/wpv-review-preparation'
BFV = WORK / 'oct11-selected-spin-route/next-boundary-pair-mass-budget'
KEYS = ('bytes','LF','CR','final_LF','sha256','git_blob')


def now():
    return datetime.now(timezone.utc).isoformat()


def load(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))


def identity(path):
    p = Path(path)
    assert p.is_file() and not p.is_symlink()
    b = p.read_bytes()
    b.decode('utf-8')
    return {'bytes':len(b),'LF':b.count(b'\n'),'CR':b.count(b'\r'),'final_LF':b.endswith(b'\n'),
            'sha256':hashlib.sha256(b).hexdigest(),
            'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}


def check(path, expected):
    actual = identity(path)
    assert all(k in expected and expected[k] == actual[k] for k in KEYS), str(path)
    return actual


def write_new(name, value):
    with (BASE/name).open('x',encoding='utf-8',newline='\n') as f:
        f.write(json.dumps(value,ensure_ascii=False,indent=2)+'\n')


def resident():
    return sorted(p for p in BASE.rglob('*') if p.is_file())


def verify():
    assert not (BASE/'freeze.json').exists() and not (BASE/'prefreeze-verification.json').exists()
    assert not (BASE/'final-readback.md').exists()
    started = now()
    intake=load(BASE/'source-intake.json')
    coverage=load(BASE/'source-reading-coverage.json')
    external=load(BASE/'external-source-bindings.json')['objects']
    check(BFV/'bfv-freeze.json',intake['BFV_freeze_identity'])
    bf=load(BFV/'bfv-freeze.json')
    for r in bf['bound_objects']:
        check(BFV/r['path'],r)
    expected={str(BFV/r['path']) for r in bf['bound_objects']}|{str(BFV/'bfv-freeze.json')}
    assert expected=={str(p) for p in BFV.rglob('*') if p.is_file()} and len(expected)==47
    for r in coverage['BFV_source_records']:
        check(r['path'],r['identity']);check(r['origin'],r['identity'])
        assert Path(r['path']).read_bytes()==Path(r['origin']).read_bytes()
    for r in intake['retained_top']:
        check(r['original'],r['identity']);check(r['retained'],r['identity'])
        assert Path(r['original']).read_bytes()==Path(r['retained']).read_bytes()
    for r in intake['old_freeze_header_identities_checked']:
        check(r['path'],r['identity'])
    for r in external:
        check(r['path'],r['identity'])
    historical=[
        (WORK/'oct11-main-frontier-audit/bcr-review/review-freeze.json','453fd3167065a855556b2b279ca4c39b6513b260b115df69fb92815a0df020e8'),
        (WORK/'oct11-main-frontier-audit/bcr-review-preparation/freeze.json','2890c2aa1300ee430d8b08c34fd4e6b8f379a435a2ad27a7556ad90914f1bb0b'),
        (WORK/'oct11-main-frontier-audit/rpf-review/review-freeze.json','787ac448776afc2f5b2e779edd7792481b82dccb86e0570ee657047b3b18cf32')]
    maps={}
    manifest_headers=[]
    for fp,sha in historical:
        iid=identity(fp);assert iid['sha256']==sha
        doc=load(fp)
        key=next(k for k in ['bound_objects','bound_files'] if isinstance(doc.get(k),list))
        rows={}
        for r in doc[key]:
            p=Path(r['path'])
            if not p.is_absolute():p=fp.parent/p
            rows[str(p.resolve())]=r
        maps[str(fp.parent)]=(fp,rows)
        manifest_headers.append({'path':str(fp),'identity':iid,'old_bound_count':len(rows),'all_child_bodies_reexecuted':False})
    evidence_checks=[]
    for r in coverage['own_frozen_evidence']:
        p=Path(r['path'])
        root=max((Path(k) for k in maps if p.is_relative_to(Path(k))),key=lambda x:len(str(x)))
        fp,rows=maps[str(root)]
        if p==fp:
            kind='freeze header identity itself'
        else:
            check(p,rows[str(p.resolve())]);kind='explicit old frozen row plus current byte identity'
        evidence_checks.append({'path':str(p),'old_freeze':str(fp),'kind':kind,'differences':0})
    assert len(external)==79 and len(coverage['BFV_source_records'])==37 and len(evidence_checks)==25
    assert coverage['WPV_directory_main_formulas_roles_request_read'] is False
    assert coverage['WPV_new_vote']==coverage['BFV_new_vote']==0
    snapshot=[{'path':str(p),**identity(p)} for p in resident()]
    report={'kind':'WPV preparation actual prefreeze byte verification','preparer':'/root/main_frontier_audit',
            'started_utc':started,'completed_utc':now(),'BFV46_bound_and47_fileset_checked':True,
            'BFV37_source_origin_copy_checks':37,'BFV10_retained_top_checks':10,
            'old8_freeze_header_checks':8,'external_expected_identity_checks':79,
            'own_historical_manifest_headers':manifest_headers,'own25_evidence_checks':evidence_checks,
            'own_BCR88_prep89_RPF62_all_children_reexecuted':False,'author314_all_children_reexecuted':False,
            'snapshot_count':len(snapshot),'resident_snapshot':snapshot,
            'new_after_snapshot_before_freeze':['prefreeze-verification.json','final-readback.md'],
            'differences':0,'new_BFV_review_vote':0,'new_WPV_review_vote':0,
            'WPV_candidate_access':False,'BFV_independent_review_received':False,
            'command_failures_current_phase':0,'display_clipping_current_phase':1,
            'received_helper_execution_import_source':0,'mathematical_programs':0,
            'new_repository_or_primary_GET':0,'remote_writes':0,'old_objects_written':0,'original_problem':'OPEN'}
    write_new('prefreeze-verification.json',report)
    print(json.dumps({'result':'verified','utc':report['completed_utc'],'BFVbound':46,'BFVfiles':47,
                      'sources':37,'retained':10,'old_headers':8,'external':79,'own_evidence_rows':25,
                      'snapshot':len(snapshot),'differences':0,'verification_identity':identity(BASE/'prefreeze-verification.json')},ensure_ascii=False))


def postcheck():
    fp=BASE/'freeze.json';d=load(fp)
    for r in d['bound_objects']:check(r['path'],r)
    expected={r['path'] for r in d['bound_objects'] if Path(r['path']).is_relative_to(BASE)}|{str(fp)}
    assert expected=={str(p) for p in resident()}
    assert len(d['bound_objects'])==d['bound_count'] and len(expected)==d['resident_files_including_freeze']
    print(json.dumps({'result':'readonly postfreeze verified','utc':now(),'bound':d['bound_count'],
                      'resident_with_freeze':len(expected),'external':d['external_bound_count'],
                      'differences':0,'freeze_identity':identity(fp)},ensure_ascii=False))


def freeze():
    assert not (BASE/'freeze.json').exists()
    v=load(BASE/'prefreeze-verification.json')
    for r in v['resident_snapshot']:check(r['path'],r)
    expected={r['path'] for r in v['resident_snapshot']}|{str(BASE/n) for n in v['new_after_snapshot_before_freeze']}
    assert expected=={str(p) for p in resident()}
    ex=load(BASE/'external-source-bindings.json')['objects']
    rows=[{'path':str(p),**identity(p),'category':'resident preparation evidence; reading scope separately recorded'} for p in resident()]
    for r in ex:
        rows.append({'path':r['path'],**check(r['path'],r['identity']),'category':r['category'],'scope':r['scope']})
    assert len({r['path'] for r in rows})==len(rows)
    d={'kind':'WPV candidate-before-reading independent old-source preparation freeze','preparer':'/root/main_frontier_audit',
       'frozen_utc':now(),'stage':'old-source preparation only','WPV_directory_body_formulas_roles_request_read':False,
       'WPV_topic_known_not_blind':True,'WPV_reported_authors':['/root','/root/selected_spin_route'],
       'WPV_verdict':None,'BFV_new_review_verdict':None,'new_WPV_review_votes':0,'new_BFV_review_votes':0,
       'BFV_full_main_LF':343,'BFV_full_formula_count_read_as_source':24,'current_old_selected_LF':159,
       'BFV_main_sha256':'e394f66cf222b9e40353c3b31c33a00aa93919d8fd3831e4824eec23407e25c6',
       'BFV_author_freeze_sha256':'3eefcfb2f639cd24a95e95e844b513cd96c31a25eca2934c5f9d57a00935bc16',
       'BFV_independent_review_received':False,'historical_pending_states_unchanged':True,
       'own_BCR_review_freeze_sha256':'453fd3167065a855556b2b279ca4c39b6513b260b115df69fb92815a0df020e8',
       'bound_count':len(rows),'resident_bound_count':len(rows)-len(ex),'resident_files_including_freeze':len(rows)-len(ex)+1,
       'external_bound_count':len(ex),'paths_are_absolute':True,'freeze_excludes_itself':True,
       'no_deep_child_checks_or_other_reader_identity_inherited':True,
       'current_command_failures':0,'current_display_clipping':1,'received_helper_execution_import_source':0,
       'mathematical_programs':0,'new_GET':0,'remote_writes':0,'old_frozen_objects_written':0,
       'original_problem':'OPEN','bound_objects':rows}
    write_new('freeze.json',d)
    postcheck()


if __name__=='__main__':
    assert len(sys.argv)==2 and sys.argv[1] in ('verify','freeze','postcheck')
    {'verify':verify,'freeze':freeze,'postcheck':postcheck}[sys.argv[1]]()
