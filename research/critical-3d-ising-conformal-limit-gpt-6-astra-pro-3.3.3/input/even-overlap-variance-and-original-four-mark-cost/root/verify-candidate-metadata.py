"""Root-owned EIV receipt: UTF-8, JSON and exact byte relations only."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

ROOT = Path('/workspace/scratch/028fc82c1e64')
AUTHOR = ROOT / 'oct11-selected-spin-route/next-original-colored-variance-comparison'
OUT = ROOT / 'oct11-root-continuation/eiv-root-intake/candidate-verification.json'
KEYS = ('bytes', 'lf', 'cr', 'sha256', 'git_blob')

def ident_bytes(b):
    b.decode('utf-8')
    return {'bytes':len(b), 'lf':b.count(b'\n'), 'cr':b.count(b'\r'),
            'final_LF':b.endswith(b'\n'), 'sha256':hashlib.sha256(b).hexdigest(),
            'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}

def ident(p):
    return ident_bytes(Path(p).read_bytes())

def readj(p):
    return json.loads(Path(p).read_text(encoding='utf-8'))

def check(p, row):
    actual=ident(p)
    assert all(actual[k]==row[k] for k in KEYS), ('identity mismatch', str(p))
    return {'path':str(Path(p).resolve()), 'identity':actual, 'differences':0}

assert not OUT.exists(), 'Refuse to overwrite existing root reception'
freeze=AUTHOR/'candidate-freeze.json'
assert ident(freeze)['sha256']=='f33d1f2eeb51eb16b17a3a7cd1c5163f435d358d745c5c885c317440b4eb51b6'
f=readj(freeze)
assert len(f['bound'])==54
bindings=[]
resident={str(freeze)}
for row in f['bound']:
    p=Path(row['path'])
    p=p if p.is_absolute() else AUTHOR/p
    bindings.append(check(p,row))
    if row['scope']=='resident':
        assert p.is_relative_to(AUTHOR)
        resident.add(str(p))
    else:
        assert row['scope']=='external' and not p.is_relative_to(AUTHOR)
actual_set={str(p) for p in AUTHOR.rglob('*') if p.is_file()}
assert actual_set==resident and len(actual_set)==44
assert {str(AUTHOR/p) for p in f['complete_resident_file_set_including_freeze']}==resident
source=readj(AUTHOR/'source-identity-verification.json')
locators=readj(AUTHOR/'old-source-locators.json')
locmap={r['id'].lower()+'-'+kind:r[kind] for r in locators['sources'] for kind in ('main','review')}
assert len(locmap)==18
sources=[]
for row in source['sources']:
    body=Path(row['source']).read_bytes()
    actual=check(row['source'],row)
    target=locmap[row['id']]
    assert target['path']==row['repository_path'] and target['blob']==actual['identity']['git_blob']
    if 'receipt' in row:
        receipt=readj(row['receipt'])
        assert receipt['content'].encode('utf-8')==body
        assert receipt['sha']==actual['identity']['git_blob']
        assert receipt['repository']=='TheorySwampland/ising-model' and receipt['ref']==locators['ref']
        assert receipt['display_url']=='https://github.com/TheorySwampland/ising-model/blob/'+locators['ref']+'/'+row['repository_path']
        kind='complete saved GET/body/returned-blob/fixed-ref/path equality'
    else:
        assert Path(row['original']).read_bytes()==body
        kind='original retained source/candidate copy equality'
    sources.append({'id':row['id'], 'path':row['source'], 'identity':actual['identity'], 'check':kind, 'differences':0})
assert len(sources)==18
raw=b''.join((AUTHOR/'sources/sui-main.md').read_bytes().splitlines(keepends=True)[2:])
sui=ident_bytes(raw)
assert all(sui[k]==source['sui_publication_header_mapping']['result'][k] for k in KEYS)
assert ident(AUTHOR/'old-source-locators.json')['sha256']=='5e481a288c3ea776453c1cddf4bf7b75f199a65332aec8d45c0cadcca7d202da'
out={'kind':'Root actual EIV candidate byte reception; no independent review vote',
     'actor':'/root','checked_utc':datetime.now(timezone.utc).isoformat(),
     'freeze_identity':ident(freeze),'bindings':bindings,'source_checks':sources,
     'direct_bound_count':54,'exact_resident_files_with_freeze':44,'external_bound_count':11,
     'source_locator_and_identity_checks':18,'fresh_saved_GET_complete_equality_checks':12,
     'prior_source_copy_checks':6,'sui_exact_reviewed_body_identity':sui,
     'all_differences':0,'current_review_verdict':None,'new_independent_votes':0,
     'new_proof_contribution_by_root':False,'whole_ancestor_rechecks':False,
     'own_UV_calls_for_this_candidate_intake':1,'own_UV_failures_for_this_candidate_intake':0,
     'root_metadata_display_recovery':'One initial jq projection omitted bound_objects instead of actual bound and clipped3376tokens; all570LF freeze and all248/274LF source/context verification were then fully displayed. Mathematical body clipping0.',
     'metadata_is_not_semantic_reading_or_mathematics':True,
     'received_helper_execution_import_source':0,'mathematical_programs':0,
     'remote_or_peer_writes':0,'original_problem':'OPEN'}
OUT.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'output':str(OUT),'identity':ident(OUT),'bindings':54,'fileset':44,
                  'external':11,'sources':18,'saved_GETs':12,'copies':6,'SUI':sui,'differences':0},ensure_ascii=False))
