"""Root-owned BLC direct byte/JSON checks; no received code or mathematics runs."""
from pathlib import Path
import datetime
import hashlib
import json
import re
import sys

W = Path('/workspace/scratch/028fc82c1e64')
A = W / 'oct11-main-frontier-audit/post-bpt-branching-response-route'
P = W / 'oct11-selected-spin-route/branching-review-preparation'
OUT = Path(__file__).resolve().parent
KEYS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')
checks = []
observed = {}

def identity(path):
    path = Path(path).resolve()
    data = path.read_bytes()
    data.decode('utf-8')
    value = dict(bytes=len(data), LF=data.count(b'\n'), CR=data.count(b'\r'),
                 final_LF=data.endswith(b'\n'), sha256=hashlib.sha256(data).hexdigest(),
                 git_blob=hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest())
    observed[str(path)] = value
    return value

def read(path):
    identity(path)
    return json.loads(Path(path).read_bytes())

def eq(label, actual, expected):
    checks.append(dict(label=label, equal=actual == expected))

def six(row):
    row = row.get('identity', row)
    return {key: row[key] for key in KEYS}

def guard(folder, name, sha, count, files):
    path = folder / name
    eq(name+' exact SHA256', identity(path)['sha256'], sha)
    value = read(path)
    rows = value['bindings'] if 'bindings' in value else value['bound_objects']
    eq(name+' binding count', len(rows), count)
    expected = {str(path.resolve())}
    for index, row in enumerate(rows):
        source = Path(row.get('absolute_path', row.get('path')))
        if not source.is_absolute():
            source = folder / source
        eq(name+' binding '+str(index), identity(source), six(row))
        if source.resolve().is_relative_to(folder.resolve()):
            expected.add(str(source.resolve()))
    actual = {str(p.resolve()) for p in folder.rglob('*') if p.is_file()}
    eq(name+' exact resident count', len(expected), files)
    eq(name+' exact fileset', sorted(actual), sorted(expected))
    return value

candidate = guard(A, 'candidate-freeze.json',
                  'ed09cfcc87983b1cc5635f3d162dbfd817b748b8d2e2fcc263a3047d9a007daa', 52, 30)
preparation = guard(P, 'preparation-freeze.json',
                    'e8e706871a68b35c4d23d8971055bdc56ab88a497bc55f1e437cb5af34924f21', 50, 9)
register = read(A / 'source-reading-register.json')
scope = read(P / 'source-and-personal-verification.json')
author = {row['id']: row for row in register['sources']}
reader = {row['id']: row for row in scope['source_objects']}
eq('21 source IDs match', sorted(author), sorted(reader))
eq('21 source count', len(reader), 21)
for sid, row in reader.items():
    eq(sid+' actual source identity', identity(row['path']), six(row))
    eq(sid+' author identity', six(author[sid]), six(row))
    eq(sid+' author actual source path', author[sid]['identity']['absolute_path'], row['path'])
    for index, member in enumerate(row['old_member_matches']):
        actual = identity(member['member_path'])
        eq(sid+' directly named old copy '+str(index), actual, six(member))
        eq(sid+' same object '+str(index), actual, six(row))
    reuse = row['personal_reuse']
    if reuse and 'previous_identity' in reuse:
        source = reuse.get('reviewed_candidate_freeze', row['path'])
        eq(sid+' exact previous identity value', identity(source), six(reuse['previous_identity']))
    if reuse and 'exact_review_sha256' in reuse:
        eq(sid+' explicit own receipt review SHA', identity(row['path'])['sha256'], reuse['exact_review_sha256'])
        eq(sid+' receipt actually names exact SHA', reuse['exact_review_sha256'] in Path(reuse['evidence']).read_text(), True)
for category in ('locators', 'old_anchors', 'personal_evidence', 'personal_anchors'):
    for index, row in enumerate(scope[category]):
        eq(category+' direct identity '+str(index), identity(row['path']), six(row))
eq('preparation 75 check count', len(scope['checks']), 75)
eq('preparation 75 reported flags', all(row['equal'] is True for row in scope['checks']), True)
eq('preparation reported differences', scope['differences'], [])
eq('no candidate contact in preparation', scope['new_candidate_contact'], False)
eq('no preparation verdict', scope['candidate_verdict'], None)
eq('preparation fresh full count', preparation['fresh_complete_body_reads'], 6)
eq('preparation own full reuse count', preparation['exact_personal_whole_reuses'], 15)
main = Path(candidate['main']['absolute_path']).read_text()
tags = re.findall(r'\\tag\{(BLC\d+)(?:,[^}]*)?\}', main)
eq('all30 main display labels', tags, candidate['display_labels'])
eq('main direct freeze identity', identity(candidate['main']['absolute_path']), six(candidate['main']))
now = datetime.datetime.now(datetime.timezone.utc).isoformat()
differences = [row for row in checks if not row['equal']]
report = dict(actor='/root', checked_utc=now,
              scope='Current frozen objects, direct source/copy/identity joins and reported field structure only; no old full manifest-membership or deep ancestor replay.',
              check_count=len(checks), difference_count=len(differences), differences=differences,
              checks=checks, observed_identities=observed,
              received_helper_execution=False, mathematical_program=False,
              new_proof_contribution=0, independent_review_votes=0, original_problem='OPEN')
target = OUT / 'direct-reception-verification.json'
with target.open('x', encoding='utf-8') as stream:
    json.dump(report, stream, ensure_ascii=False, indent=2)
    stream.write('\n')
print(json.dumps(dict(path=str(target), identity=identity(target), checked_utc=now,
                     checks=len(checks), differences=differences), ensure_ascii=False))
sys.exit(bool(differences))
