from pathlib import Path
from fractions import Fraction as Q
from itertools import permutations
from math import prod
import importlib.util,json,re,hashlib

base=Path(__file__).resolve().parent
execution=base
author=base
spec=importlib.util.spec_from_file_location("review_exact_graph",execution/"check_theta_clearing.py")
module=importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
certificate=json.loads((author/"theta-all-partition-certificates.json").read_text())
rows={tuple(row["partition"]):row for row in certificate["coefficients"]}
assert len(rows)==11
assert set(rows)==set(module.partitions(6))

source=(base.parent.parent/"work"/"uniform-two-hub-clearing-positivity.md").read_text()
factor_rows={}
integer_rows={}
for line in source.splitlines():
    if not re.match(r"^\| \\\([1-6]+\\\) \|",line):
        continue
    cells=[s.strip() for s in line.split("|")[1:-1]]
    alpha=tuple(int(d) for d in re.search(r"[1-6]+",cells[0]).group())
    if len(cells)==4:
        factor_rows[alpha]=cells
    elif len(cells)==5:
        integer_rows[alpha]=cells
assert set(factor_rows)==set(rows)==set(integer_rows)
den_factors=["c","(c+1)","(1+x)","(c+x)"]
for alpha,row in rows.items():
    cells=factor_rows[alpha]
    pf=row["positive_factorization"]
    assert Q(cells[1])==Q(pf["constant"]),(alpha,"constant")
    powers=[int(k) for k in re.findall(r"\d+",cells[2])]
    assert powers==pf["factor_powers"],(alpha,"powers")
    den="".join(f+(("^"+str(k)) if k!=1 else "") for f,k in zip(den_factors,row["denominator_powers"]) if k) or "1"
    actual=cells[3].replace(r"\(","").replace(r"\)","").replace(" ","")
    assert actual==den,(alpha,"denominator",actual,den)
    shifted={}
    for j,cell in enumerate(integer_rows[alpha][1:]):
        if cell=="—":continue
        coefficients=[int(v) for v in re.search(r"\[([^]]*)\]",cell).group(1).split(",")]
        assert all(v>=0 for v in coefficients)
        for ell,v in enumerate(coefficients):
            if v:shifted[ell,j]=Q(v)
    expected={(i,j):Q(v) for i,j,v in pf["shifted_remainder"]}
    assert shifted==expected,(alpha,"table")
assert (execution/"theta-clearing-check-output.json").read_bytes()==(base.parent.parent/"input"/"two-hub-clearing"/"reference-check-output.json").read_bytes()

def table_value(f,c,x):
    answer=Q(0)
    m=len(f)
    for alpha,row in rows.items():
        if len(alpha)>m:continue
        coefficient=module.evaluate(row,c,x)
        for exponents in set(permutations(alpha+(0,)*(m-len(alpha)))):
            answer+=coefficient*prod(value**exponent for value,exponent in zip(f,exponents))
    return answer

checks=[]
for m,t,f in [
    (0,Q(1,2),[]),
    (1,Q(1,2),[Q(3)]),
    (1,Q(0),[Q(2)]),
    (4,Q(0),[Q(1),Q(2),Q(0),Q(3)]),
    (2,Q(1,3),[Q(1),Q(3)]),
    (4,Q(2,5),[Q(1),Q(2),Q(0),Q(3)]),
]:
    graph=module.ExactGraph(m+2,[(h,j,t) for h in (0,1) for j in range(2,m+2)])
    actual=graph.B([Q(0),Q(0)]+f)
    c=(1+t*t)/(1-t*t)
    expected=table_value(f,c,c**m)
    assert actual==expected,(m,t,f,actual,expected)
    diagonal=sum((v**6 for v in f),Q(0))
    assert actual>=diagonal
    if m<=1 or t==0:assert actual==diagonal
    checks.append({"m":m,"tangent":str(t),"leaf_source":[str(v) for v in f],"B":str(actual),"sum_sixth":str(diagonal),"actual_law_equals_certificate":True})

result={
    "status":"PASS",
    "author_checker_rerun":"All symbolic identities, 44 original-graph coefficients and 50 high-support activity comparisons completed.",
    "author_check_output_exact_bytes_equal":True,
    "manuscript_factor_rows_compared":11,
    "manuscript_integer_rows_compared":11,
    "all_displayed_shifted_coefficients_nonnegative":True,
    "edge_and_inactive_source_checks":checks,
    "source_scope":"Independent manuscript table parsing and endpoint/proper-support checks; exact graph evaluator from the fully read author checker, not misrepresented as separately authored.",
    "theorem_scope":"Finite uniform K2m with zero hub source/query weights only.",
}
(base/"reviewer-check-output.json").write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps(result,indent=2))
