"""Reviewer-owned Markdown delimiter repair only; no mathematical evaluation."""
from pathlib import Path
import re
import json
import hashlib
p = Path('/workspace/scratch/028fc82c1e64/oct11-main-frontier-audit/pgr-review/complete-independent-review.md')
before = p.read_bytes()
text = before.decode('utf-8')
expressions = r"""
1/(J_{\rm gh}-1)!
uL'(u)
J_{\rm gh}
u
V
j\le B
j
G
w_R
R\ge1
V\le W^2
R
3
9
L^2
G(x)
z_1
a,b
k
a
N
d_{A,k}=k e^{-(A+k/R)^2/2}
a=b
N,\beta
w,v=w1_{E_\beta}
v
K_a(N)
p=\tanh^2\beta_c
j1_{\mathsf G}\,d\mathbf P_R
d_{A,k}\le W_E\le W
B\lambda^2V
W_E\ge w_a>0
1/W_E
q
W_K
c_i,d_\ell\ge0
VU
E_K[UX_1X_2]\ge W_K^2/V
j/E[j\mid\beta]
r_\beta\ge b_\beta^2/V
L_r
t_\beta X_r+\sqrt{t_\beta}Z_r
t_\beta=\alpha b_\beta/\lambda
e^{2L_r}
E[U\mid\beta,X_1,X_2]=r_\beta X_1X_2
Q(t)^2
X
Y=\sqrt tX+Z
t/(1+t)
Q(t)
t=0
m=0
m_{\mathsf G}
m_{\mathsf G}/m
b^4[\alpha b/(\lambda+\alpha b)]^2
b\ge0
b_\beta
d_{A,k}
F_{A,k}=\frac12[1+1_{\mathsf G}\tanh L_1\tanh L_2]
[0,1]
E[U\mid\beta]=0
r_\beta Q(t_\beta)^2
2
b^2/V
b^4/V^2
r_\beta
A=2\sqrt{\log(12/\theta)}
k=\lfloor(\theta\Lambda/108)^{1/3}\rfloor
k\le R
k\ge1
m_{\mathsf G}\ge m/2
k=0
k/R\le1
d^4\ge k^4 e^{-2(A+1)^2}
m_{\mathsf G}^2\ge m^2/4
pm^2/(4B)
m_R
B_R
m_R\ge m_0>0
B_R\le B_0
B_R\theta_0/2\le m_0/2\le m_R/2
m_{\mathsf G}\ge m_R/2
m_R^2/B_R\ge m_0^2/B_0
V_R
1
2/3
d\le k
k^3\le\Lambda/108<\lambda/36
d\le k\le\lambda
0<\alpha_R\le\alpha_0
V_R\ge W_{2,R}\to\infty
j\le1_{A_s}\xi\le K
m_0
B_0=K
1-V_{\rm cut}/V
|U|\le W_R^2/V_R
1/d_{A,k}
""".strip().splitlines()
repairs = []
for expr in sorted(expressions, key=len, reverse=True):
    pattern = r'(?<!\\)\(' + re.escape(expr) + r'\\?\)'
    replacement = r'\(' + expr + r'\)'
    text, n = re.subn(pattern, lambda match: replacement, text)
    if n:
        repairs.append({'expression': expr, 'repaired_occurrences': n})
text = text.replace(r'The real-\(R\ge1\) Gaussian sums give', r'At every real \(R\ge1\), the Gaussian sums give')
text = text.replace('IRM15 and17', 'IRM15 and 17')
assert repairs
p.write_text(text, encoding='utf-8', newline='\n')
out = p.parent / 'review-formatting-repair.json'
with out.open('x', encoding='utf-8') as handle:
    json.dump({'kind':'Only reviewer-owned unfrozen Markdown delimiter/spacing repair after actual readback',
               'candidate_or_source_changed':False,
               'before_sha256':hashlib.sha256(before).hexdigest(),
               'after_sha256':hashlib.sha256(text.encode()).hexdigest(),
               'repairs':repairs,'mathematical_content_changed':False,
               'additional_spacing_repairs':['real-R prose','IRM15 and 17 spacing']},
              handle, ensure_ascii=False, indent=2)
    handle.write('\n')
print(json.dumps({'repaired_expressions':len(repairs),'repaired_occurrences':sum(x['repaired_occurrences'] for x in repairs),
                  'after_sha256':hashlib.sha256(text.encode()).hexdigest(),'candidate_or_source_changed':False}))
