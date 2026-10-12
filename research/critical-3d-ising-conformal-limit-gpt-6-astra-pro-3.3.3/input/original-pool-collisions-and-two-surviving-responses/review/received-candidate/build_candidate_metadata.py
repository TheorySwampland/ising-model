"""Self-written metadata only. Formula notes are author prose, not a checker."""
from pathlib import Path
import hashlib
import json
import re
from datetime import datetime, timezone

route=Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/qpf-geometric-response-route')
main=route/'original-unit-pool-collisions-and-two-surviving-responses.md'
scope_path=route/'source-preparation/source-scope.json'
assert not (route/'author-formula-and-request-coverage.json').exists()

def identity(p):
    b=p.read_bytes()
    b.decode('utf-8')
    return {'path':str(p),'bytes':len(b),'LF':b.count(b'\n'),'CR':b.count(b'\r'),
            'final_LF':b.endswith(b'\n'),'sha256':hashlib.sha256(b).hexdigest(),
            'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}

scope=json.loads(scope_path.read_text())
direct=[x['identity'] for x in scope['source_objects']]+scope['authorities']
for row in direct:
    assert identity(Path(row['path']))==row
prep_path=route/'source-preparation/preparation-freeze.json'
prep=json.loads(prep_path.read_text())
for row in prep['bound_objects']:
    assert identity(Path(row['path']))=={k:v for k,v in row.items() if k!='kind'}
assert set(p.name for p in prep_path.parent.iterdir() if p.is_file())==set(prep['resident_files_including_freeze'])

locators={
 'kind':'Pure old-source locators for subsequent independent preparation; no PCR formulas or verdict',
 'scope':'Exact old bodies already personally read by this actor; a recipient must establish their own reading.',
 'objects':[{'label':r['name'],**r['identity'],'old_direct_authority':r['own_direct_authority']} for r in scope['source_objects']],
 'old_authority_identities':scope['authorities'],
 'no_deep_ancestor_recheck_implied':True,
}
(route/'old-source-locators.json').write_text(json.dumps(locators,ensure_ascii=False,indent=2)+'\n')

notes=[
 ('PCR1','New summary of PCR10/16/24; full original J only bounded by root plus original-unit four-component term and explicit error.'),
 ('PCR2','Old original source normalizations and two ordered priors; w nonnegative, V and lambda positive.'),
 ('PCR3','Old true two residual sectors and actual exposed integers; no fresh deleted-graph kernel.'),
 ('PCR4','Old RPF parity condition only for padding application; general collision theorem has weaker pre-color requirement.'),
 ('PCR5','Old raw and augmented source masses; b_Sigma=sum b and A_N is unnormalized conditional physical variance.'),
 ('PCR6','Old signed connection polynomial and exact diagonal/off-diagonal split; current coin conditioning fixed.'),
 ('PCR7','Old MPC/FCC first-spin expansion; distinct unordered sign pairs give coefficient four.'),
 ('PCR8','Exact old FCC four-distinct remainder; two disjoint ordered pairs convert to factor four, h terms positive.'),
 ('PCR9','Retained pool diagonal equals original V times sum b_i squared r_i; normalized root response, not raw C_E squared.'),
 ('PCR10','New finite inequality from three nonnegative removed groups; all constants proved in PCR12–14.'),
 ('PCR11','Exact polynomial partition into Q_aD_b plus D_aO_b plus O_aO_b; no duplicate Q_aD_b terms.'),
 ('PCR12','Bulk-diagonal remainder bounded using absolute D_a and O_b; positivity supplied after q average.'),
 ('PCR13','Each of four cross-equalities becomes a connectivity indicator. Group by augmented cluster, bound c_D and B_D squared, then Jensen.'),
 ('PCR14','First-sign pair remainder expands with a negative c_Dc_Dprime term, discarded upward. Ordered c_D term grouping costs exactly four.'),
 ('PCR15','Three original-unit coefficients; same j, lambda, V, W_E; zero pool/mass conventions and deterministic fixed-source bound.'),
 ('PCR16','Two Cauchy applications after pool-mass cancellation; actual original P with no selected residual independence.'),
 ('PCR17','Old PPD/MPC all-real critical first/second raw-current moment and original Gaussian units.'),
 ('PCR18','Old pool and physical second moments give the explicit new vanishing error; d powers 1/3 and 1/6.'),
 ('PCR19','Old GM original physical marks, exterior square and untranslated convolution; then genuine padding before selection.'),
 ('PCR20','Old RPF exact root fusion reproved by conditioning equal raw colors; no general fourth-moment monotonicity.'),
 ('PCR21','New single-anchor bound for each pool vertex, with other genuine bits and actual residuals fixed; cost p inverse.'),
 ('PCR22','Deterministic b_i squared/WE <= b_i with r_i nonnegative; sum by physical pool vertices.'),
 ('PCR23','New upper pool-diagonal/root comparison after parity conditioning; not a whole-J root upper bound.'),
 ('PCR24','Reverse comparison uses actual T, old root-fusion monotonicity and product association; j/WE fixed at coarse field.'),
 ('PCR25','New identification with diagonal part of old QPF feedback by fair-bit covariance telescope; an expectation identity only.'),
 ('PCR26','Quantitative two-route consequence and liminf/normalized-mass boundaries; no positivity paid.'),
 ('PCR27','Old same-observer Gaussian statistic and explicit alpha; no latent q/coin/current information revealed.'),
]
lines=main.read_text().splitlines()
tag_positions={}
for number,line in enumerate(lines,1):
    match=re.search(r'\\tag\{(PCR\d+)\}',line)
    if match:
        assert match.group(1) not in tag_positions
        tag_positions[match.group(1)]=number
assert list(tag_positions)==[tag for tag,note in notes]
formulas=[]
for tag,note in notes:
    i=tag_positions[tag]-1
    start=i
    while lines[start].strip()!=r'\[':
        start-=1
    end=i
    while lines[end].strip()!=r'\]':
        end+=1
    formulas.append({'tag':tag,'start_LF':start+1,'end_LF':end+1,
                     'actual_display':'\n'.join(lines[start:end+1]),
                     'author_check_and_credit':note,'independent_verdict':None})
headers=[(i,l) for i,l in enumerate(lines,1) if l.startswith('## ')]
blocks=[{'start_LF':1,'end_LF':headers[0][0]-1,'section':'title and actual author scope'}]
for n,(start,title) in enumerate(headers):
    end=headers[n+1][0]-1 if n+1<len(headers) else len(lines)
    blocks.append({'start_LF':start,'end_LF':end,'section':title,'scope':'Complete unnumbered proof and qualifications included in author readback, not an independent vote.'})
request=route/'complete-independent-review-request.md'
requests=[{'group':int(m.group(1)),'full_request':m.group(2)} for line in request.read_text().splitlines()
          if (m:=re.match(r'^(\d+)\. (.*)$',line))]
assert [r['group'] for r in requests]==list(range(1,11))
doc={'kind':'Complete author formula/prose/request map; not independent review',
     'main':identity(main),'formula_count':len(formulas),'formulas':formulas,
     'continuous_main_coverage':blocks,'request':identity(request),'complete_requests':requests,
     'new_proof_author':'/root/source_response_route','independent_reviews':0,
     'original_problem':'OPEN','no_mathematical_program':True}
(route/'author-formula-and-request-coverage.json').write_text(json.dumps(doc,ensure_ascii=False,indent=2)+'\n')
verified={'checked_utc':datetime.now(timezone.utc).isoformat(),'self_written_UV_metadata_ordinal':3,
          'direct_old_sources_and_authorities':direct,
          'source_checkpoint_identity':identity(prep_path),'source_checkpoint_bindings_checked':len(prep['bound_objects']),
          'source_checkpoint_file_set_equal':True,'candidate_main':identity(main),
          'formula_tag_count':len(formulas),'request_groups':len(requests),'body_LF':len(lines),
          'candidate_core':[identity(route/name) for name in [
              'formation-start.md','source-reading-and-contributions.md','execution-and-contact.md',
              'complete-independent-review-request.md','old-source-locators.json',
              'author-formula-and-request-coverage.json']],
          'scope':'Exact direct identities and text-tag/coverage extraction only; no mathematical program or whole ancestor recheck.',
          'differences':[]}
(route/'prefreeze-verification.json').write_text(json.dumps(verified,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'main':identity(main),'coverage':identity(route/'author-formula-and-request-coverage.json'),
                  'locators':identity(route/'old-source-locators.json'),'verification':identity(route/'prefreeze-verification.json'),
                  'direct_old_objects':len(direct),'prep_bindings':len(prep['bound_objects']),'differences':[]},ensure_ascii=False))
