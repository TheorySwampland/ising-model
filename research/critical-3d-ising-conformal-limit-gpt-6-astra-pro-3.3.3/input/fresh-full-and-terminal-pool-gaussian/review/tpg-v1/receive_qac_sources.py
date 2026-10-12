"""Reviewer-written metadata-only QAC source intake; executes no received code."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json

OUT=Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/tpg-review')
AUTHOR=Path('/workspace/scratch/028fc82c1e64/oct11-selected-spin-route/next-selected-moment/next-quantitative-small-ball')
REVIEW=Path('/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/antic-review')

def ident(b):
    return {'bytes':len(b),'LF':b.count(b'\n'),'CR':b.count(b'\r'),
      'sha256':hashlib.sha256(b).hexdigest(),
      'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}

def read_check(path,row):
    assert not path.is_symlink()
    b=path.read_bytes(); actual=ident(b)
    assert all(actual[k]==v for k,v in row.items() if k in actual),str(path)
    return b,actual

destination=OUT/'post-preparation-sources'
assert not destination.exists()
destination.mkdir()
result={'kind':'TPG-v1 post-preparation QAC source intake',
 'reviewer':'/root/source_response_route','copied_at_utc':datetime.now(timezone.utc).isoformat(),
 'timing':'After own fresh-Gaussian preparation and FFB review froze, and after TPG full candidate intake; QAC main 170 LF, full review 225 LF, request 27 LF, author ledger 62 LF and old-gap note 27 LF were directly read before this exact byte receipt.',
 'independence':'This is a disclosed TPG source uptake, not a retrospective old-source preparation, an inherited QAC vote, or a separate new QAC verdict.',
 'received_helpers_executed':0,'mathematical_programs':0,'packages':[],'copies':[]}
for label,base,manifest,expected_sha,expected_count in [
 ('qac-author',AUTHOR,'qac-freeze.json','a4061d41947759f12c3702c35935831610282cad8db339228aa0b7823a84ec8b',5),
 ('qac-review',REVIEW,'qac-review-freeze.json','d1fd485ff5ca949743a303289e75e2706eef7b9e9ba13da3112d9e7d0d92f19e',17)]:
    mb,mi=read_check(base/manifest,{'sha256':expected_sha}); m=json.loads(mb)
    rows=m['bound_files'] if 'bound_files' in m else m['files']
    assert len(rows)==expected_count
    checks=[]
    for row in rows:
        rel=Path(row['path']);assert not rel.is_absolute() and '..' not in rel.parts
        b,actual=read_check(base/rel,row)
        checks.append({'path':str(base/rel),**actual})
        take=label=='qac-author' or str(rel) in ['qac-complete-independent-review.md','qac-execution-and-contact.md','qac-coverage.json','qac-source-scope.json']
        if take:
            to=destination/label/rel;to.parent.mkdir(parents=True,exist_ok=True)
            to.write_bytes(b);assert ident(to.read_bytes())==actual
            result['copies'].append({'path':str(to.relative_to(OUT)),**actual})
    to=destination/label/manifest;to.parent.mkdir(parents=True,exist_ok=True);to.write_bytes(mb)
    result['copies'].append({'path':str(to.relative_to(OUT)),**mi})
    result['packages'].append({'label':label,'manifest':str(base/manifest),**mi,'bound_files_verified':expected_count,'checked_files':checks,
      'semantic_scope':'Individual actual full readings will be listed in reviewer coverage; byte verification of all files is not a full-reading claim for the review packet.'})
(OUT/'qac-source-intake.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'copied_at_utc':result['copied_at_utc'],'packages_verified':[(p['label'],p['bound_files_verified'])for p in result['packages']],'copied_files':len(result['copies']),'mismatches':0},indent=2))
