"""Own FCC old-review receipt for PPD preparation; metadata/copy only."""
from pathlib import Path
import datetime
import hashlib
import json
import shutil

HERE=Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/ppd-review-preparation')
SOURCE=Path('/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/fcc-review')
DEST=HERE/'received-fcc-review'
assert not DEST.exists(), DEST

def identity(p):
    b=p.read_bytes()
    return {'bytes':len(b),'LF':b.count(b'\n'),'CR':b.count(b'\r'),'final_LF':b.endswith(b'\n'),
            'sha256':hashlib.sha256(b).hexdigest(),
            'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}

manifest=SOURCE/'review-freeze.json'
assert identity(manifest)['sha256']=='6d7914c52cb99a86d88768ea86bb82194520a5d32a8961341032def6f766c9b3'
j=json.loads(manifest.read_text()); assert len(j['files'])==71
rows=[]
for row in j['files']:
    rel=Path(row['path']); assert not rel.is_absolute() and '..' not in rel.parts
    src=SOURCE/rel; dst=DEST/rel; actual=identity(src)
    for key,value in actual.items():
        assert key not in row or row[key]==value,(rel,key)
    dst.parent.mkdir(parents=True,exist_ok=True)
    assert not dst.exists()
    shutil.copyfile(src,dst)
    assert identity(dst)==actual
    local_author_match=None
    if str(rel).startswith('received-fcc/'):
        old=HERE/rel
        assert identity(old)==actual
        local_author_match=str(old)
    rows.append({'source_path':str(src),'copy_path':str(dst),**actual,
                 'copy_matches':True,'own_prior_FCC_receipt_match':local_author_match,
                 'receipt_is_not_semantic_full_reading':True})
shutil.copyfile(manifest,DEST/'review-freeze.json')
assert identity(manifest)==identity(DEST/'review-freeze.json')
out={'task':'PPD independent old-source preparation','reader':'/root/source_response_route',
 'review_receipt_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
 'first_actual_tool_clock_after_formal_review_handoff':'2026-10-12 02:51:09 UTC',
 'review_received_as':'Earlier FCC complete independent review, not PPD candidate',
 'formal_message_reported_verdict':'PASS within stated scope; 0 mandatory/blocker/repair; source disposition, not reader vote',
 'review_main_not_yet_read_at_receipt':True,
 'review_manifest_full_text_read_before_receipt':True,
 'reported_review_author':j['author'],'reported_reviewer':j['reviewer'],
 'manifest_identity':{'original_path':str(manifest),'copy_path':str(DEST/'review-freeze.json'),**identity(manifest)},
 'bound_count':len(rows),'bound_objects':rows,'mismatches':0,
 'old_FCC_author_packet_matches':sum(r['own_prior_FCC_receipt_match'] is not None for r in rows),
 'PPD_candidate_or_mass_gate_or_LPO_contact':False,
 'received_helpers_executed_or_imported':False,'mathematical_programs':False}
p=HERE/'fcc-review-intake.json'; assert not p.exists()
p.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'bound_count':len(rows),'mismatches':0,'own_FCC_prior_matches':out['old_FCC_author_packet_matches'],
 'receipt':str(p),'at_utc':out['review_receipt_utc']}))
