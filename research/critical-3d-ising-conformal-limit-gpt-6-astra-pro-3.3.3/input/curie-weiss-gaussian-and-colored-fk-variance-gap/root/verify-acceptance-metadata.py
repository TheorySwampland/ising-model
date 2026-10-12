"""Root-owned GCV author acceptance intake: metadata only, no received imports."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

W = Path('/workspace/scratch/028fc82c1e64')
O = W/'oct11-root-continuation/gcv-root-intake'
A = W/'oct11-selected-spin-route/gcv-review-author-acceptance'
N = W/'oct11-selected-spin-route/gcv-review-author-acceptance-postfreeze'
R = W/'oct11-main-frontier-audit/gcv-review'
P = W/'oct11-main-frontier-audit/next-colored-fk-review-preparation'
keys = ('bytes','LF','CR','final_LF','sha256','git_blob')
relations = []

def ident(path):
    b = Path(path).read_bytes()
    b.decode('utf-8', errors='strict')
    return dict(bytes=len(b), LF=b.count(b'\n'), CR=b.count(b'\r'),
        final_LF=b.endswith(b'\n'), sha256=hashlib.sha256(b).hexdigest(),
        git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())

def read(path):
    return json.loads(Path(path).read_bytes())

def same(value, row):
    return all(value[k] == row[k] for k in keys)

def record(label, ok, detail):
    relations.append(dict(relation=label, matches=bool(ok), detail=detail))
    if not ok:
        raise AssertionError(label)

def check_packet(directory, name, sha, count, files):
    path = directory/name
    record('freeze identity', ident(path)['sha256'] == sha,
           dict(path=str(path), identity=ident(path)))
    data = read(path)
    rows = data['bound_objects']
    record('direct binding count', len(rows) == count == data['bound_count'], count)
    resident = {path.resolve()}
    for row in rows:
        p = Path(row['path'])
        p = (p if p.is_absolute() else directory/p).resolve()
        value = ident(p)
        record('direct original binding', same(value,row), dict(path=str(p),identity=value))
        record('declared residency', p.is_relative_to(directory) == (row['residency']=='resident'), str(p))
        if p.is_relative_to(directory):
            resident.add(p)
    actual = {p.resolve() for p in directory.rglob('*') if p.is_file()}
    record('exact resident files', actual == resident and len(actual) == files,
           dict(directory=str(directory),count=len(actual),missing=[str(p) for p in resident-actual],extra=[str(p) for p in actual-resident]))
    return data

started = datetime.now(timezone.utc).isoformat()
acceptance = check_packet(A,'acceptance-freeze.json',
    '4d70b3d0d6ea47f93fe27461cc7f8c6cc567cecc6898ffb4fd6c4df7803fd2bb',25,7)
note = check_packet(N,'note-freeze.json',
    '314204d4d312d6cf0ba04a13256a01438590a78b37048357d406af0252886ba2',6,2)
v = read(A/'verification.json')
record('author verification stage counts',
    v['review_bound_count']==69 and v['author_bound_count']==50
    and v['formula_exact_text_count']==22 and v['complete_body_group_count']==11
    and v['request_exact_text_count']==10 and v['complete_body_LF']==236
    and v['differences']==0,
    dict(review=69,author=50,formula=22,prose=11,requests=10,main_LF=236))
for row in v['pinned_identity_checks']:
    record('six pinned author identities', same(ident(row['path']),row), row)
record('six pins present',len(v['pinned_identity_checks'])==6,6)
review = read(R/'review-freeze.json')
prep = read(P/'preparation-freeze.json')
opening = read(R/'opening-contact.json')
category = next(x for x in review['bound_objects'] if x['path']==str(P/'preparation-freeze.json'))
record('literal existing reverse category and actual chronological fields',
    category['category']=='own immutable candidate-before-source-preparation freeze identity'
    and prep['frozen_utc'] < opening['created_utc']
    and prep['new_candidate_main_equations_proofs_roles_request_received'] is False
    and opening['candidate_new_main_or_proof_read_at_opening'] is False,
    dict(literal_category=category['category'],preparation_frozen_utc=prep['frozen_utc'],
         formal_opening_utc=opening['created_utc'],semantic_interpretation='preparation before formal candidate handoff; no frozen edit'))
author_open = read(A/'opening-contact.json')
qpf_path = W/'oct11-selected-spin-route/next-actual-fk-feedback-comparison/qpf-freeze.json'
qpf = read(qpf_path)
record('QPF freeze before GCV author opening',
    qpf['frozen_utc'] < author_open['created_utc']
    and ident(qpf_path)['sha256']==author_open['QPF_freeze_sha256'],
    dict(qpf_freeze_utc=qpf['frozen_utc'],GCV_author_opening_utc=author_open['created_utc'],
         boundary='author-recorded first body reading follows this opening; no child QPF binding adoption'))
record('separate postfreeze sequencing note',
    acceptance['frozen_utc'] < note['directory_absent_before_creation_utc'] < note['frozen_utc'],
    dict(acceptance_frozen_utc=acceptance['frozen_utc'],note_frozen_utc=note['frozen_utc'],
         exact_scope='Final 11-LF readback model receipt was after acceptance freeze; 17-LF acceptance and43-LF ledger had been read earlier.'))
out = dict(kind='Root complete GCV author acceptance and sequencing-note intake',actor='/root',
    started_utc=started,completed_utc=datetime.now(timezone.utc).isoformat(),
    acceptance_bindings=25,sequencing_note_bindings=6,resident_files=[7,2],differences=[],
    relations=relations,previous_root_review_guard=dict(path=str(O/'review-verification.json'),identity=ident(O/'review-verification.json')),
    scope='Direct acceptance/note bindings, exact filesets, six pinned objects and explicit historical fields. Previous root complete119 author/review binding check retains its own time and identity; this helper does not reexecute that whole check, the received helper or deep QPF/ancestor sets.',
    received_helper_execution_import_source=0,mathematical_programs=0,old_or_frozen_writes=0,
    new_independent_votes=0,original_problem='OPEN')
target=O/'author-acceptance-verification.json'
with target.open('x') as f:
    f.write(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(dict(path=str(target),identity=ident(target),completed_utc=out['completed_utc'],bindings=31,files=[7,2],pinned=6,differences=[])))
