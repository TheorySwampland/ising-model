"""Self-authored metadata only: exact bytes, JSON bindings, copies, and a seal."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import sys

ROOT = Path('/workspace/scratch/028fc82c1e64')
OUT = ROOT / 'oct12-whole-matrix-review-preparation'
S = 'oct11-selected-spin-route/'
F = 'oct11-main-frontier-audit/'
R = 'oct11-source-response-route/'
WD = 'oct12-peer336-wd-root-source-intake/'
SPECS = [
 ('MPC-main', S+'next-terminal-natural-observation/mixed-source-pool-prediction-and-current-certificate-decay.md', 35224, 390, '9872a0964316f3ec0c58a83824c70b9fc2e930f4880533144520e4aa0fb8a9f7', '9944565c63581cc78e7e9cae5fb3650603d08706', 'LF1-195 f50863; LF196-390 a702fa'),
 ('MPC-review', F+'mpc-review/complete-independent-review.md', 31209, 298, '7c27b837a2d6c5c2307b305e326850ce061c8ace2cf6f1141e8f2707a19961d9', 'bf284df18fecfa470aa3a4590b44dc49e803f31e', 'LF1-298 a5798d'),
 ('MPC-author-acceptance', S+'mpc-review-author-acceptance/selected-author-acceptance.md', 4350, 15, '16e8ce2c762cc6abb3a92ef0eb9f8b3a2106ef7bbded3c0d2e4be880a4ec40e1', 'd567f854d60de9c3ce7f3ff8ae0695a1da44e289', 'LF1-15 512074'),
 ('PPD-main', S+'next-four-component-pool/genuine-padding-pool-mass-and-response-certificate-decay.md', 28613, 296, 'eb13635412e7194c5d1d54364a6fbca56bdd77b300900bb41cc97b85dc6626d1', 'f069e36cfbbaf904231124a866d3ae08c5040d72', 'LF1-296 3687ed'),
 ('PPD-review', R+'ppd-review/complete-independent-review.md', 31709, 197, '5c52c1cca49f39895d3eb5f5d04ea7d9e24fc878ceda582d95b816cdb4a607ad', '0d4d16e7fcabab57932625498c85beaf38eef733', 'LF1-197 6fc215'),
 ('PPD-author-acceptance', S+'ppd-review-author-acceptance/selected-author-acceptance.md', 2523, 11, 'be65f4a37aa1d53b895bd29531a562480271f958a327f0b18322234031761eda', 'c06b19d7562f6122cfb2b3f0b2101a168cb9c849', 'LF1-11 512074'),
 ('CMU-main', F+'post-qsr-original-pool-response-route/fixed-corridor-moments-and-uncapped-whole-pool-coefficient.md', 23980, 280, '20dc507f687c4f4af6f3132ac1b58de68460a3e35dae6be264364dbc12cef2f3', '8db784d19087441bbf6d270010073eaace32a3c7', 'LF1-280 961dcd'),
 ('CMU-review', R+'cmu-review/complete-independent-review.md', 27398, 120, 'ec5962c8f04728bdd62c86def02219c51c521018b4bb303136600b65faff6d2c', '36ce62edaf3eb040ce1be08883498b68bfabc40c', 'LF1-120 7d20da'),
 ('CMU-author-acceptance', F+'cmu-review-author-response/author-response.md', 14760, 92, '43c25ddc06811c9a1643c0524f7f7c0772f62cafadded87e873541de87c540f2', '955e65405a5d3813c0da5179877bab5b6efa048b', 'LF1-92 293cc9'),
 ('WD-main', WD+'source-main.md', 31917, 405, '3fed7694aed64dcbc5adc8fbdf6c028bd225c50ed28e81731984e6004e5cabe5', 'ecece08fe888d15f623b4dfa7db3f624e2c0b8e3', 'LF1-405 3e2f16'),
 ('WD-review', WD+'source-review.md', 38607, 268, 'fc9428833ec7d92e37ec48059bf7c79ca2072ab18d81367ee53bdb1505ab886e', '3a7e7ee69003d63b56bf280e55b51dee2055b0fa', 'LF1-268 63118f'),
 ('WD-author-acceptance', WD+'source-writing-author-acceptance.md', 12259, 56, '7404099bb0eb46e235aee4a11a81411b9a3587b29cacdc8de5403fdaba993f4d', '57d87b6bc398dc7992d10f4a4490f854b1f9a37c', 'LF1-56 43afd1, reread 5c4188'),
]
META = {
 'MPC-author-freeze': S+'next-terminal-natural-observation/mpc-freeze.json',
 'MPC-review-freeze': F+'mpc-review/review-freeze.json',
 'MPC-acceptance-freeze': S+'mpc-review-author-acceptance/acceptance-freeze.json',
 'PPD-author-freeze': S+'next-four-component-pool/ppd-freeze.json',
 'PPD-review-freeze': R+'ppd-review/review-freeze.json',
 'PPD-acceptance-freeze': S+'ppd-review-author-acceptance/acceptance-freeze.json',
 'CMU-author-freeze': F+'post-qsr-original-pool-response-route/candidate-freeze.json',
 'CMU-review-freeze': R+'cmu-review/review-freeze.json',
 'CMU-acceptance-freeze': F+'cmu-review-author-response/response-freeze.json',
 'WD-remote-source-locators': WD+'remote-sources.json',
 'WD-root-freeze': WD+'root-source-freeze.json',
 'WD-writing-author-identity': WD+'source-author-acceptance-identity.json',
}
CHECKS = []
def now():
    return datetime.now(timezone.utc).isoformat()
def ident(data):
    return dict(bytes=len(data), LF=data.count(b'\n'), CR=data.count(b'\r'), final_LF=data.endswith(b'\n'), sha256=hashlib.sha256(data).hexdigest(), git_blob=hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest())
def check(label, data, declared):
    actual = ident(data)
    keys = {'bytes':'bytes', 'LF':'LF', 'lf':'LF', 'CR':'CR', 'cr':'CR', 'final_LF':'final_LF', 'sha256':'sha256', 'git_blob':'git_blob'}
    bad = {k:[v, actual[keys[k]]] for k,v in declared.items() if k in keys and v != actual[keys[k]]}
    CHECKS.append(dict(label=label, checked_fields=[k for k in declared if k in keys], differences=bad))
    if bad:
        raise ValueError((label, bad))
    return actual
def put(name, obj):
    (OUT/name).write_text(json.dumps(obj, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
def pick_bound(doc, basename):
    for key in ('bound_objects','bound_files','files'):
        matches = [(i,x) for i,x in enumerate(doc.get(key, [])) if Path(x.get('path','')).name == basename]
        if len(matches) == 1:
            i,row = matches[0]
            return '/'+key+'/'+str(i), row
    raise ValueError(('unique binding not found', basename))

if sys.argv[1:] == ['intake']:
    assert not (OUT/'source-register.json').exists()
    bodies, records = {}, []
    for code,path,size,lines,sha,blob,reading in SPECS:
        data = (ROOT/path).read_bytes()
        value = check(code, data, dict(bytes=size, LF=lines, CR=0, final_LF=True, sha256=sha, git_blob=blob))
        bodies[code] = data
        records.append(dict(id=code, original_path=str(ROOT/path), retained_path='sources/'+code+'.md', identity=value, actual_complete_reading=reading, other_actors_readings_inherited=False))
    extracts = []
    for name,path in META.items():
        data = (ROOT/path).read_bytes()
        doc = json.loads(data)
        fields = ('actor','author','reviewer','role','status','verdict','decision','created_utc','frozen_at_utc','frozen_at_UTC','frozen_utc','formed_at_utc','fixed_ref','coauthor_role','accepted_review','author_acceptance','scope_limit','self_readback_boundary')
        item = dict(id=name, original_path=str(ROOT/path), identity=ident(data), selected_header={k:doc[k] for k in fields if k in doc}, selected_bindings=[])
        def bind(pointer, value, code):
            check(name+pointer+' -> '+code, bodies[code], value.get('identity',value))
            item['selected_bindings'].append(dict(pointer=pointer, exact_value=value, target_id=code))
        if name.endswith('author-freeze'):
            code = name[:3]+'-main'
            bind('/main_identity' if name.startswith('CMU') else '/main', doc['main_identity'] if name.startswith('CMU') else doc['main'], code)
        elif name.endswith('review-freeze'):
            prefix = name[:3]
            if prefix in ('MPC','PPD'):
                bind('/candidate_main', doc['candidate_main'], prefix+'-main')
            else:
                matches=[(i,x) for i,x in enumerate(doc['bound_objects']) if x['path']==records[6]['original_path']]
                assert len(matches)==1
                i,row=matches[0]
                bind('/bound_objects/'+str(i),row,'CMU-main')
            if prefix == 'MPC':
                rows=[(i,x) for i,x in enumerate(doc['files']) if x['path']=='complete-independent-review.md']
                assert len(rows)==1
                i,row=rows[0]
                bind('/files/'+str(i),row,'MPC-review')
            elif prefix == 'PPD':
                bind('/main_report',doc['main_report'],'PPD-review')
            else:
                rows=[(i,x) for i,x in enumerate(doc['bound_objects']) if x['path']==records[7]['original_path']]
                assert len(rows)==1
                i,row=rows[0]
                bind('/bound_objects/'+str(i),row,'CMU-review')
        elif name.endswith('acceptance-freeze'):
            prefix=name[:3]
            basename='author-response.md' if prefix=='CMU' else 'selected-author-acceptance.md'
            pointer,row=pick_bound(doc,basename)
            bind(pointer,row,prefix+'-author-acceptance')
        elif name=='WD-remote-source-locators':
            for i,code in enumerate(('WD-main','WD-review','WD-author-acceptance')):
                row=doc['files'][i]
                check(name+'/files/'+str(i),bodies[code],dict(bytes=row['expected_bytes'],LF=row['expected_LF'],sha256=row['expected_sha256'],git_blob=row['returned_git_blob']))
                item['selected_bindings'].append(dict(pointer='/files/'+str(i),exact_value=row,target_id=code))
        elif name=='WD-root-freeze':
            for code in ('WD-main','WD-review','WD-author-acceptance'):
                original=next(x['original_path'] for x in records if x['id']==code)
                matches=[(i,x) for i,x in enumerate(doc['bound_objects']) if x['path']==original]
                assert len(matches)==1
                i,row=matches[0]
                bind('/bound_objects/'+str(i),row,code)
        elif name=='WD-writing-author-identity':
            for target,code in (('whole-pool-weak-dose-investigation/actual-whole-pool-weak-dose-coefficient.md','WD-main'),('whole-pool-weak-dose-review/independent-review.md','WD-review')):
                matches=[(i,x) for i,x in enumerate(doc['bound_current_objects']) if x['path']==target]
                assert len(matches)==1
                i,row=matches[0]
                bind('/bound_current_objects/'+str(i),row,code)
            bind('/author_acceptance',doc['author_acceptance'],'WD-author-acceptance')
        extracts.append(item)
    # The earlier CQA package is protected, not a premise of the forthcoming review.
    cqa = ROOT/'oct12-original-surplus-variance-route'
    seal = (cqa/'candidate-freeze.json').read_bytes()
    check('unchanged CQA seal',seal,dict(sha256='39cfb96a16b3bd2b2e9ef20b71393809ebf90120bc48eb4c8bc48732e51adcdd'))
    cqadoc=json.loads(seal)
    for row in cqadoc['members']:
        check('CQA preservation '+row['relative_path'],(cqa/row['relative_path']).read_bytes(),row['identity'])
    expected={x['relative_path'] for x in cqadoc['members']}|{'candidate-freeze.json'}
    actual={str(x.relative_to(cqa)) for x in cqa.rglob('*') if x.is_file()}
    assert expected==actual and len(actual)==35
    (OUT/'sources').mkdir()
    for code,data in bodies.items():
        (OUT/'sources'/str(code+'.md')).write_bytes(data)
    put('source-register.json',dict(actor='/root/p70_source_recovery',unit='Ising 3.3.3',stage='old-contract preparation before whole-candidate delivery',created_at_utc=now(),complete_body_count=len(records),complete_body_LF=sum(x['identity']['LF'] for x in records),sources=records,new_review_votes=0,remote_GETs=0,WD_source_ref='248d8ff0f6960e05850fb4d1ad5e43ac1554837c'))
    put('metadata-binding-extract.json',dict(scope='Only selected semantic headers and direct bindings; no whole ancestral inventory replay or inherited reading.',objects=extracts))
    put('intake-verification.json',dict(verified_at_utc=now(),direct_checks=CHECKS,direct_check_count=len(CHECKS),all_differences=0,CQA_preserved_file_set=35,mathematical_programs=0,received_programs_executed=0))
    print(json.dumps(dict(stage='intake complete',checks=len(CHECKS),differences=0,bodies=len(records),LF=sum(x['identity']['LF'] for x in records))))
elif sys.argv[1:] == ['seal']:
    assert not (OUT/'preparation-freeze.json').exists()
    reg=json.loads((OUT/'source-register.json').read_text())
    ext=json.loads((OUT/'metadata-binding-extract.json').read_text())
    for row in reg['sources']:
        check('original '+row['id'],Path(row['original_path']).read_bytes(),row['identity'])
        check('retained '+row['id'],(OUT/row['retained_path']).read_bytes(),row['identity'])
    for row in ext['objects']:
        check('metadata '+row['id'],Path(row['original_path']).read_bytes(),row['identity'])
    members=[dict(relative_path=str(p.relative_to(OUT)),identity=ident(p.read_bytes())) for p in sorted(OUT.rglob('*')) if p.is_file()]
    put('preparation-freeze.json',dict(actor='/root/p70_source_recovery',unit='Ising 3.3.3',frozen_at_utc=now(),stage='complete old-contract preparation; future candidate not delivered/read/reviewed',listed_member_count=len(members),actual_files_including_this_seal=len(members)+1,members=members,final_direct_checks=CHECKS,final_direct_check_count=len(CHECKS),all_differences=0,new_independent_votes=0,mathematical_programs=0,received_programs_executed=0,remote_GETs=0,remote_writes=0,original_problem='OPEN'))
    print(json.dumps(dict(stage='preparation sealed',members=len(members),actual_files=len(members)+1,checks=len(CHECKS),seal_identity=ident((OUT/'preparation-freeze.json').read_bytes()))))
else:
    raise SystemExit('Use intake once, followed by seal once after complete saved readbacks.')
