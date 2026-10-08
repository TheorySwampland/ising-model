"""Assemble provenance from pinned local source archives; this is not a math test."""
from pathlib import Path
import json,hashlib
ROOT=Path(__file__).resolve().parent
BASE=ROOT.parent

def ident(b):
 return {'bytes':len(b),'raw_LF':b.count(b'\n'),'raw_CR':b.count(b'\r'),
         'sha256':hashlib.sha256(b).hexdigest(),
         'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}
entries=[]
old=json.loads((BASE/'positive-tree-review/source-strings.json').read_text())
for e in old['entries']:
 if e['id'] not in ['CI','RC','IB','FE','PT','NB']: continue
 b=e['utf8'].encode(); assert ident(b)==e['identity']
 target=ROOT/'sources/adopted'/f"{e['id']}.md"; target.write_bytes(b)
 entries.append({'id':e['id'],'file':str(target.relative_to(ROOT)),
  'repository_path':e.get('repository_path'),'ref':e.get('ref'),
  'tree':e.get('tree'),'identity':ident(b),
  'prior_read_scope':'Full body read previously in this continuation; no new ancestor review vote.',
  'current_read_scope': {'CI':'CI18-20 allocation and CI17/CI21 boundaries directly rechecked.',
  'RC':'Raw LF 1-130 reread here, including RC5 all-real Gaussian estimates.',
  'IB':'Raw LF 1-135 reread here, including IB3 infrared estimate; no SQ used for AC.',
  'FE':'Prior full-body reading retained; fixed-source cylinder convergence adopted, no fresh full reread.',
  'PT':'Prior full-body reading retained; existing upper budget only; no fresh full reread.',
  'NB':'Prior full-body reading retained; generic trial/Cauchy principle credited only; no fresh full reread.'}[e['id']],
  'provenance_archive':'../positive-tree-review/source-strings.json',
  'role':'adopted theorem or attribution; not a new independent review'})
for e in json.loads((BASE/'positive-prediction-review/source-strings.json').read_text())['entries']:
 if e['id']=='PC-v2':
  b=e['utf8'].encode();target=ROOT/'sources/adopted/PC-v2.md';target.write_bytes(b)
  entries.append({'id':'PC-v2','file':str(target.relative_to(ROOT)),'identity':ident(b),
   'role':'attribution boundary only: tree capacity/nonlinear equality does not extend here',
   'read_scope':'Full v2 previously independently reviewed by this agent; no new read/review vote.',
   'provenance_archive':'../positive-prediction-review/source-strings.json'})
for e in json.loads((ROOT/'remote-unit2-source-pins.json').read_text()):
 b=(ROOT/e['file']).read_bytes(); h=ident(b)
 assert h['git_blob']==e['expected_git_blob'] and h['bytes']==e['expected_bytes']
 e={**e,'identity':h,'current_read_ranges_raw_LF':[[1,h['raw_LF']]]};entries.append(e)
for name,blob in [('same-sq-native-mass-and-capacity.md','a2945c8e5a903866bf181d972cb46f701180bded'),('review-same-sq-native-mass-and-capacity.md','f4ec2913711c6f8daeaad5f2257a95533a3a9140')]:
 b=(ROOT/'sources'/name).read_bytes();h=ident(b);assert h['git_blob']==blob
 entries.append({'file':'sources/'+name,'identity':h,'ref':'74cbd4b46942c393345d1d760e64bcfbc5b38af8',
  'repository_path':'research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/'+name,
  'current_read_ranges_raw_LF':[[1,h['raw_LF']]],
  'read_scope':'Full main/existing review read in this author branch. Attribution/adoption only, not a fresh review vote.'})
name='ns-terminal-information-obstruction.md';b=(ROOT/'sources'/name).read_bytes();h=ident(b)
assert h['git_blob']=='de338be1aa1d19192a825378e0b218f2b631e655'
entries.append({'file':'sources/'+name,'identity':h,'ref':'78f6b73a64659dce9db4ea8d816ecd09305727e4',
 'repository_path':'research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/'+name,
 'current_read_ranges_raw_LF':[[265,342]],
 'read_scope':'All BI27-30 plus explicit limitation and diagnostic scope. Remaining body not read; no review vote.',
 'role':'credit actual-critical positive-cylinder/free-hole mechanism; changed four-source observable differs'})
manifest={'schema':'AC-source-manifest-v1','role':'source identity and read-scope metadata, not a mathematical test',
 'entries':entries,'roles':{'new_unit_intake':'author of AC; previous nonauthor reviewer of frozen PL/CI/PC does not make AC independent',
 'root':'author-side contributor of AC19/cosh exponential atom bound; coordinator',
 'transport_review':'planned complete nonauthor reviewer; no verdict claimed at freeze'},
 'bounded_scope':'No global priority claim. Only listed sources and exact stated ranges are adopted/read.'}
(ROOT/'source-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
print('Verified and archived',len(entries),'source objects; metadata only.')
