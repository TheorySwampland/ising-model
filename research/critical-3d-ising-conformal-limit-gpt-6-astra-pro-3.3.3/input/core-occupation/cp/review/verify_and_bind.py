"""Identity/copy/freeze operations only; no mathematical computation."""
from pathlib import Path
import hashlib
import json
import shutil
import sys

BASE = Path('/workspace/scratch/028fc82c1e64')
AUTHOR = BASE / 'history-compensator-partition-followup'
HERE = BASE / 'history-compensator-partition-review'

def ident(path):
    b = path.read_bytes()
    b.decode('utf-8')
    return dict(bytes=len(b), LF=b.count(b'\n'), CR=b.count(b'\r'),
                sha256=hashlib.sha256(b).hexdigest(),
                blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())

def save(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2)+'\n')

def copy_exact(src, dst):
    dst.parent.mkdir(parents=True, exist_ok=True)
    if dst.exists():
        assert src.read_bytes() == dst.read_bytes(), dst
    else:
        shutil.copyfile(src, dst)
    assert ident(src) == ident(dst)

af = json.loads((AUTHOR / 'freeze.json').read_text())
assert ident(AUTHOR/'freeze.json')['sha256'] == '68e12ef0f591d60c73cb036d6e2c59bd76d71ca008235aabae5cdd5189519f83'
assert len(af['files']) == af['bound_count'] == 20
expected = {x['path'] for x in af['files']} | {'freeze.json'}
assert {str(p.relative_to(AUTHOR)) for p in AUTHOR.rglob('*') if p.is_file()} == expected
checks = []
for row in af['files']:
    actual = ident(AUTHOR/row['path'])
    assert all(actual[k] == row[k] for k in actual), row['path']
    checks.append(dict(path=row['path'], match=True, **actual))
for rel in sorted(expected):
    copy_exact(AUTHOR/rel, HERE/'author-packet'/rel)

hcdir = BASE/'actual-history-cost-followup-review'
hcname = 'review-core-source-and-clock-history-comparison.md'
hcfreeze = json.loads((hcdir/'freeze.json').read_text())
hcrows = hcfreeze.get('objects', hcfreeze.get('files'))
hcrow = next(x for x in hcrows if x['path'] == hcname)
hcid = ident(hcdir/hcname)
for key, val in hcid.items():
    oldkey = 'git_blob' if key == 'blob' and 'git_blob' in hcrow else key
    assert hcrow[oldkey] == val
for name in (hcname, 'freeze.json'):
    copy_exact(hcdir/name, HERE/'context'/(('HC-' if name == 'freeze.json' else '')+name))

full = ['AD','NS','SE','DH','SFN','HC-author-context','RB','LB','P31-AC','P31-CR','GS','P31-review']
scope = [dict(path=f'author-packet/sources/{s}.md', ranges=[[1,ident(AUTHOR/'sources'/f'{s}.md')['LF']]],
              mode='fresh complete', **ident(AUTHOR/'sources'/f'{s}.md')) for s in full]
scope.append(dict(path='context/'+hcname, ranges=[[1,hcid['LF']]], mode='fresh complete', **hcid))
save(HERE/'read-scope.json', dict(candidate=dict(path='author-packet/target-core-partition-and-reciprocal-history.md',
      ranges=[[1,271]], mode='fresh complete'), source_reading=scope,
      fresh_complete_source_LF=sum(x['LF'] for x in scope),
      author_metadata_read_completely=['review-request.md','sources-and-scope.json','read-scope.json','author-execution-ledger.md'],
      bound_not_newly_semantically_read=['author-packet/sources/DH-review.md','author-packet/sources/SFN-review.md','author-packet/ad-acquisition.json'],
      scope_exclusions=['No new complete KS/IP/IH/UF/TK/SP/N22 external ancestry audit.',
                        'No author or parent reading scope inherited as reviewer full reading.',
                        'No remote fetch/commit/readback receipt certified.',
                        'Latest peer intake, if added, has separate precisely bounded scope.'],
      mathematical_programs=0, new_CP_complete_nonauthor_review_votes=1, new_ancestor_votes=0))
save(HERE/'identity-evidence.json', dict(author_package_directory=str(AUTHOR),
      author_freeze=ident(AUTHOR/'freeze.json'), author_files=21, author_bound=20,
      author_rows=checks, author_copy_byte_equal=True,
      HC_review=dict(source=str(hcdir/hcname), **hcid, matched_existing_freeze=True),
      operation='UTF-8/bytes/LF/CR/SHA256/Git-blob matching and exact copies only; zero mathematical programs'))

intake = BASE/'history-next-peer-intake'
inf = json.loads((intake/'freeze.json').read_text())
assert ident(intake/'freeze.json')['sha256'] == 'a04a2dc53d28108b775a84ffee341b8a331a99da263f75c78a4db4650d5feeb2'
inrows = inf.get('files', inf.get('objects'))
assert len(inrows) == 30
for row in inrows:
    actual = ident(intake/row['path'])
    for key, val in actual.items():
        oldkey = 'git_blob' if key == 'blob' and 'git_blob' in row else key
        assert row[oldkey] == val, row['path']
for name in ['intake.md', 'freeze.json', 'source-identities.json', 'read-scope.json']:
    copy_exact(intake/name, HERE/'postfreeze-intake'/name)
save(HERE/'postfreeze-intake'/'reviewer-reading.json', dict(
     acquisition='Local frozen intake packet received after CP proof reconstruction; no new remote fetch.',
     complete_read=[dict(path='intake.md', ranges=[[1,198]], **ident(intake/'intake.md'))],
     metadata_only=['freeze.json','source-identities.json','read-scope.json'],
     original_packet_objects_metadata_matched=30, original_packet_files=31,
     peer_main_and_peer_review_fresh_semantic_reads=0,
     scope='Intake received as contextual/source-frontier report only. Its authors full peer reading is not this reviewers reading; CP proof uses no new premise from it.',
     new_peer_review_votes=0))

if '--freeze' in sys.argv:
    assert (HERE/'review-target-core-partition-and-reciprocal-history.md').exists()
    rows=[dict(path=str(p.relative_to(HERE)), **ident(p))
          for p in sorted(HERE.rglob('*')) if p.is_file() and p != HERE/'freeze.json']
    save(HERE/'freeze.json', dict(unit='Ising 3.3.3', label='CP complete nonauthor review v1',
         reviewer='/root/foundation_audit', author='/root/new_unit_intake', verdict='PASS',
         mandatory_corrections=0, mathematical_programs=0, new_CP_review_votes=1,
         new_ancestor_review_votes=0, bound_count=len(rows), objects=rows))
    fr=json.loads((HERE/'freeze.json').read_text())
    for row in fr['objects']:
        assert all(ident(HERE/row['path'])[k] == row[k] for k in ident(HERE/row['path']))
    print(json.dumps(dict(files=len(rows)+1, bound=len(rows), source_full_LF=sum(x['LF'] for x in scope),
         main=ident(HERE/'review-target-core-partition-and-reciprocal-history.md'),
         freeze=ident(HERE/'freeze.json')), ensure_ascii=False))
else:
    print(json.dumps(dict(author_files=21, author_bound=20, identity_checks='PASS', source_full_LF=sum(x['LF'] for x in scope), HC_review=hcid)))
