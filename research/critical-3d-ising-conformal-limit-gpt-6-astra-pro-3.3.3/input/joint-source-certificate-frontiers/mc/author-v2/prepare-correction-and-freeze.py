from pathlib import Path
import hashlib,json,difflib,re

base=Path('/workspace/scratch/028fc82c1e64')
old=base/'multiple-source-certificate-followup'
new=Path(__file__).resolve().parent
filename='joint-coverage-of-source-change-certificates.md'
old_freeze=old/'freeze.json'
assert hashlib.sha256(old_freeze.read_bytes()).hexdigest()=='d94e15ded3a93a71439cadafa43380f0e7292a35758b8c8b1b558e7867a9f95c'
for row in json.loads(old_freeze.read_text())['objects']:
 b=(old/row['path']).read_bytes()
 assert hashlib.sha256(b).hexdigest()==row['sha256'],row['path']
before=(old/filename).read_text()
assert hashlib.sha256(before.encode()).hexdigest()=='1620bf3af62c9f4fc5e16bcb072b5a66b73dd87c7caa49901c30a986c78c18dd'
changes=[
('version marker','Author version MC-v1.','Author version MC-v2.'),
('nonempty multiplicity domain','For disjoint certificates let N=sum_i 1_{E_i} under the anchor D law.','For a nonempty family of m>=1 disjoint certificates let N=sum_i 1_{E_i} under the anchor D law. An empty family has K=0 and requires no multiplicity formula.'),
('universal nonnegative excess','Thus F_m>=1 and the excess over the single-certificate bound is positive.','Thus F_m>=1 and the excess over the single-certificate bound is nonnegative; strict positivity requires additional conditions and is not asserted for m=1 or Phi identically zero.'),
('retain old vacuum certificate for comparison','If no second disjoint vacuum join is supplied, retain SC\'s single vacuum term in place of widehat B0. If forcing families contain the formerly chosen certificates, MC16 is at least the corresponding old SC coefficient.','For comparison with the old SC coefficient, require that one of the two vacuum joins is the formerly chosen Gamma0. If no disjoint extension of that join is supplied, retain SC\'s old single vacuum term in place of widehat B0. With this retention and forcing families containing the formerly chosen certificates, MC16 is at least the corresponding old SC coefficient.'),
('positive source weight at the displayed repeated marks','That repeated-physical-mark case has positive weight in the unmodified original finite source sum.','That repeated-physical-mark case has positive weight in the unmodified original finite source sum provided w_x w_y>0, as for the original strictly positive Gaussian weights.')]
after=before
mapping=[]
for reason,a,b in changes:
 assert after.count(a)==1,reason
 after=after.replace(a,b,1)
 mapping.append({'reason':reason,'before':a,'after':b})
assert re.findall(r'\\\[.*?\\\]',before,re.S)==re.findall(r'\\\[.*?\\\]',after,re.S)
assert not (new/filename).exists()
(new/filename).write_text(after)
(new/'v1-to-v2.diff').write_text(''.join(difflib.unified_diff(before.splitlines(True),after.splitlines(True),fromfile='MC-v1/'+filename,tofile='MC-v2/'+filename)))
def ident(p):
 b=p.read_bytes()
 return {'path':str(p.relative_to(new)),'bytes':len(b),'lf':b.count(b'\n'),'cr':b.count(b'\r'),'sha256':hashlib.sha256(b).hexdigest(),'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}
correction={'version':'MC-v2','source':'Three mandatory precision/scope requests from foundation_audit during complete non-author MC-v1 review; v1 is not retrospectively zero-correction.','old_main_absolute':str(old/filename),'old_main_sha256':'1620bf3af62c9f4fc5e16bcb072b5a66b73dd87c7caa49901c30a986c78c18dd','old_main_git_blob':'7c888c7d693b0e06bac149f93a7d2ecb279d2dd5','old_freeze_sha256':'d94e15ded3a93a71439cadafa43380f0e7292a35758b8c8b1b558e7867a9f95c','old_packet_objects_reverified_unchanged':18,'new_main':ident(new/filename),'exact_replacements':mapping,'displayed_formula_blocks_unchanged':True,'mathematical_programs':0,'received_helpers':0,'this_packet_selfwritten_uv_metadata_runs':1,'total_MC_task_selfwritten_uv_metadata_runs':3,'scope':'Only the listed universal-strictness, comparison-retention and source-atom positivity scope changes plus version marker; every other byte is preserved. Original source preparation and author ledger remain historical v1 originals, not rewritten.'}
(new/'correction.json').write_text(json.dumps(correction,ensure_ascii=False,indent=2)+'\n')
files=[ident(p) for p in sorted(new.rglob('*')) if p.is_file() and p.name!='freeze.json']
assert not (new/'freeze.json').exists()
(new/'freeze.json').write_text(json.dumps({'format':'exact-byte-freeze-v1','version':'MC-v2','bound_count':len(files),'objects':files,'original_v1_unchanged':18,'mathematical_programs':0},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'file_count':len(files)+1,'bound_count':len(files),'main':ident(new/filename),'diff':ident(new/'v1-to-v2.diff'),'freeze':ident(new/'freeze.json'),'v1_checked_unchanged':18},indent=2))
