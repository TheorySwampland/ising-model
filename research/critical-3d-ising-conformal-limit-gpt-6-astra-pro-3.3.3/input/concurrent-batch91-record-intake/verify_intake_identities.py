#!/usr/bin/env python3
"""Read-only identity verification for the bounded batch91 intake. No mathematics tested."""
from pathlib import Path
import hashlib,json
root=Path(__file__).resolve().parent
def identity(b):
 return dict(bytes=len(b),LF=b.count(b'\n'),CR=b.count(b'\r'),
  sha256=hashlib.sha256(b).hexdigest(),
  git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())
m=json.loads((root/'source-identities.json').read_text())
for e in m['sources']:
 d=identity((root/'sources'/e['file']).read_bytes())
 assert all(d[k]==e[k] for k in d),e['file']
raw={}
for name in ['frozen-manuscripts.json','source-identities.json']:
 a=json.loads((root/'sources/input/plane-recovery-and-markov-intake'/name).read_text())
 for e in a['objects']:
  d=identity(e['content'].encode())
  assert all(d[k]==e[k] for k in ['bytes','LF','sha256','git_blob']),e['key']
  raw[e['key']]=e
for e in m['canonical_raw_checks']:
 s=(root/'sources'/e['path']).read_text().splitlines(keepends=True)
 assert ''.join(s[:2]+s[4:])==raw[e['raw_key']]['content'],e['path']
c=json.loads((root/'commit-response.json').read_text())
assert c['sha']==m['commit']
assert c['commit']['tree']['sha']==m['tree']
assert [x['sha'] for x in c['parents']]==m['parents']
assert len(c['files'])==m['change_count']==13
assert sum(e['additions'] for e in c['files'])==2851
assert sum(e['deletions'] for e in c['files'])==0
assert all(e['filename'].startswith('research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/') for e in c['files'])
print(json.dumps(dict(source_files=13,embedded_archive_objects=len(raw),
 canonical_raw_mappings=4,commit_change_entries=13,identity_checks='PASS',
 mathematical_tests=0,new_independent_review_votes=0),indent=2))

