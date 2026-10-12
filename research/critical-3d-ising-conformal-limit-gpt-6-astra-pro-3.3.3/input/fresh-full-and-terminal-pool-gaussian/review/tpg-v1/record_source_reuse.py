"""Reviewer-written source/primary metadata only; no received or mathematical code."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json

OUT=Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/tpg-review')
AGENT=OUT.parent

def ident(b):
    return {'bytes':len(b),'LF':b.count(b'\n'),'CR':b.count(b'\r'),
      'sha256':hashlib.sha256(b).hexdigest(),
      'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}

def check(path,row):
    b=path.read_bytes();a=ident(b)
    assert all(a[k]==v for k,v in row.items() if k in a),str(path)
    return b,a

own_specs=[
 ('original preparation','preparation-freeze.json','9a500ec0c3605f82747002ab804fbe3b9da241c80d605922bfed131dd14412fc'),
 ('SSG preparation','ssg-review-preparation/preparation-freeze.json','32e648002bc31e9b394ca5d24044cd7f9bce3bb5c9d6cfef5eef5d4c6ece4bb6'),
 ('SSG own review','ssg-review/review-freeze.json','e9e36b1006aa6a6c017a3aeda3151522b8505587386b7cb0169e34ad831cd76d'),
 ('CMS own review','cms-review/review-freeze.json','80a142932b273196f508094ad2bbf6afdc689364954cc400cc6ce552d40b845b'),
 ('fresh Gaussian preparation','fresh-gaussian-review-preparation/preparation-freeze.json','59ed36055d0f0bf13361e1ed20e77d477c0347f7d19eac921948c95bdc697278'),
 ('FFB own review','ffb-review/review-freeze.json','0795809f95576b460351b2ec520e7d9bef9f24ec7f0a6571f92595f578493789')]
index={};verified=[]
for label,rel,sha in own_specs:
    p=AGENT/rel;mb,mi=check(p,{'sha256':sha});m=json.loads(mb)
    rows=m['bound_files'] if 'bound_files' in m else m['files']
    for row in rows:
        q=p.parent/row['path'];b,a=check(q,row)
        index.setdefault(a['sha256'],[]).append({'path':str(q),'package':label,'manifest_sha256':sha})
    verified.append({'label':label,'manifest':str(p),**mi,'bound_files_unchanged':len(rows)})

source_rows=json.loads((OUT/'received/source-identities-verified.json').read_text())['source_records']
reused=[]
for row in source_rows:
    path=OUT/'received'/row['local_path'];b,a=check(path,row)
    prior=index.get(a['sha256'],[])
    is_entry=row['local_path']=='sources/peer334-entry.md'
    assert prior or is_entry,row['local_path']
    if is_entry:
        scope='New complete 177-LF package navigation reading; author navigation-only scope is not enlarged. No linked mathematical bodies or Forum body are thereby read.'
    elif 'gaussian-detection-repair' in row['local_path']:
        scope='Own prior CMS review fully read these 174/224-LF bodies as unused package context. Current adoption of the scalar contract is post-preparation through QAC, with independent Newman access; no inherited primary read or scalar review vote.'
    else:
        scope='Reuses this actor\'s own complete semantic reading in the identified prior preparation/review, after exact byte match. Selected current rereads are recorded separately in coverage.'
    reused.append({'candidate_path':str(path.relative_to(OUT)),**a,'prior_exact_copies':prior,'actual_semantic_scope':scope})

result={'kind':'TPG own exact source-reading reuse','reviewer':'/root/source_response_route',
 'checked_at_utc':datetime.now(timezone.utc).isoformat(),'prior_packages_verified':verified,
 'candidate_fixed_sources':reused,'current_repository_leaf_evidence':'source-cache-leaf-evidence.json',
 'FFB_reuse':'All 12 FFB bound bodies plus its manifest were fully read during the immediately preceding complete FFB review. Identical TPG embedded copies reuse that actual reading; the TPG combined inequalities were checked anew.',
 'SSG_reuse':'Own full SSG 421-LF nonauthor review and frozen role records are retained. Root coordinator in SSG is not reclassified by current TPG/QAC coauthorship.',
 'new_math_or_received_helper_execution':0}
with (OUT/'source-reuse.json').open('x') as f:json.dump(result,f,ensure_ascii=False,indent=2);f.write('\n')

temp=AGENT/'tpg-primary-reading-temporary'
expected={'newman.pdf','newman-01.png','newman-02.png','newman-03.png'}
assert {p.name for p in temp.iterdir()}==expected
inspected=[{'name':p.name,'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}for p in sorted(temp.iterdir())]
primary={'kind':'TPG actual independent primary source reading; metadata and short scope only',
 'reviewer':'/root/source_response_route','recorded_at_utc':datetime.now(timezone.utc).isoformat(),
 'DSS':{'url':'https://arxiv.org/html/2107.09243v3','own_direct_read_preparation':'../fresh-gaussian-review-preparation/primary-reading.json',
   'prior_tool_refs':['turn324view0','turn325view0'],'actual_scope':'Finite setup LF48-52, Theorem1.1 LF62-66, Cor1.3 LF73-78, Remarks1.2/1.4, both Section3 Cor1.3 proofs LF263-286. No full-paper or entire-induction read claimed.',
   'use':'For each finite ferromagnet and real signed field, covariance entries are bounded above by the zero-field two-point function. FKG supplies nonnegativity separately. No Loewner ordering or signed-source extension.'},
 'Newman':{'author':'Charles M. Newman','title':'Inequalities for Ising Models and Field Theories which Obey the Lee-Yang Theorem','publication':'Communications in Mathematical Physics 41 (1975), 1-9','doi':'10.1007/BF01608542',
   'canonical_url':'https://link.springer.com/article/10.1007/BF01608542','primary_scan_url':'https://fig.if.usp.br/~marchett/rg/inequalities-ising-models-field-theories-which-obey-lee-yang-theorem_newman.pdf',
   'direct_web_refs':['turn335view0','turn335view1'],'publisher_scope':'Canonical author/title/volume/pages/DOI checked directly.',
   'parsed_return':'PDF renderer returned LF0-246; adopted scalar reading is LF0-150, independently resolved against the rendered original printed pages1-3.',
   'screenshot_calls':'Two web calls requested P0/P1/P2 and then P1. Both returned only text placeholders, no image content; refs turn336view0/1/2 and turn337view0 are not credited as visual reading.',
   'actual_visual_reading':'Direct curl GET saved an original 10-page scan temporarily; pdfinfo and pdftoppm rendered printed pages1-3. tools.view_image actually displayed all three pages. Complete Theorem1, type-L definition, Proposition2 with proof, and Theorems3-5 with proofs were visually read. No full nine-page-paper or pages4-9 proof read claimed.',
   'adopted_contract':'A nonnegative weighted zero-field ferromagnetic Ising scalar belongs to the even imaginary-zero product class, with a nonnegative quadratic exponential factor and positive summable quadratic product coefficients. Logarithmic coefficients and coefficientwise Gaussian moment bounds apply. The TPG/QAC finite-band and selected-measure calculations are separately checked analytic deductions.',
   'temporary_inspection_identities':inspected,'no_primary_assets_in_review_package':True},
 'PDF_skill':'Read-only primary inspection. No create/edit marker, no PDF authoring. Temporary inspection files are removed after this scope record is written.',
 'no_primary_fulltext_quotes':True,'no_mathematical_programs':True,'received_helpers_executed':0}
with (OUT/'primary-reading.json').open('x') as f:json.dump(primary,f,ensure_ascii=False,indent=2);f.write('\n')
for p in temp.iterdir():
    assert p.name in expected and p.is_file() and not p.is_symlink()
    p.unlink()
temp.rmdir()
print(json.dumps({'prior_packages_verified':len(verified),'fixed_source_copies':len(reused),'new_source_navigation':1,'source_mismatches':0,'primary_assets_removed':len(expected),'temporary_primary_directory_absent':not temp.exists()},indent=2))
