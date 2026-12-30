# Positive-field singleton response: exact four-replica identities and a finite cone obstruction

Date: 2026-10-06. Status: the desired singleton-versus-three-spin covariance inequality is not proved or refuted here. This note gives a self-contained proof of the relevant Ellis–Monroe replica signs, derives an exact degree-six repeated-ghost identity, and supplies an integer separating functional showing that the specified finite family of degree-six replica-sign inequalities cannot prove the desired transport inequality by a nonnegative linear combination. That separation is not a counterexample to any Ising inequality.

Only this new note was written for this investigation. The earlier source-multiplicity files and the refresh of commit eb6beb3e95d5 remain frozen. No peer file or Git ref was changed. The finite calculation below expands replica labels and exact spin identities; it does not sample or enumerate another family of finite Ising graphs.

## 1. The exact positive-field question and its ghost form

Let \(V\) be finite, with finite pair couplings \(J_{xy}\geq0\) and finite site fields \(h_x\geq0\). Use the normalized Gibbs measure

\[
\mu_h(\sigma)=Z_h^{-1}
\exp\left\{\sum_{xy}J_{xy}\sigma_x\sigma_y+\sum_xh_x\sigma_x\right\},
\qquad \sigma\in\{-1,1\}^{V}.
\tag{1}
\]

The convention of using counting measure or normalized product counting measure in \(Z_h\) is immaterial, provided numerator and denominator use the same convention. Write \(m_x=\langle\sigma_x\rangle_h\), \(C_h(x,y)=\operatorname{Cov}_h(\sigma_x,\sigma_y)\), and let \(\kappa_{k,h}\) denote joint cumulants. The proposed inequality for three ports \(P=(a,b,c)\) is

\[
\mathcal R_h(u;P):=
\sum_{p\in P}C_h(u,p)\langle\sigma_{P\setminus p}\rangle_h
-\operatorname{Cov}_h(\sigma_u,\sigma_P)\geq0.
\tag{2}
\]

Its exact cumulant expansion is

\[
\mathcal R_h(u;P)
=-\kappa_{4,h}(u,a,b,c)
-\sum_{p\in P}m_p\kappa_{3,h}(u,P\setminus p).
\tag{3}
\]

Thus the issue is the coefficient one in front of the three magnetization-weighted third cumulants. It is not the assertion that every fourth cumulant at positive field is nonpositive.

Adjoin a vertex \(v\) with zero field and couplings \(J_{vx}=h_x\), keeping zero field everywhere on the enlarged graph. Conditioning \(\sigma_v=+1\) gives exactly (1); conditioning \(\sigma_v=-1\) gives its global spin flip. Let \(g(A)\) and \(G_{xy}\) denote moments in this enlarged zero-field graph. Then

\[
\langle\sigma_A\rangle_h=
\begin{cases}
g(A),&|A|\text{ even},\\
g(vA),&|A|\text{ odd},
\end{cases}
\qquad m_x=G_{vx}.
\tag{4}
\]

In particular, \(C_h(u,p)=G_{up}-G_{uv}G_{vp}\). With

\[
D_4(x,a,b,c)
=G_{xa}G_{bc}+G_{xb}G_{ac}+G_{xc}G_{ab}-g(xabc),
\tag{5}
\]

equation (2) becomes exactly

\[
\boxed{\mathcal R_h(u;P)
=D_4(u,a,b,c)-G_{uv}D_4(v,a,b,c).}
\tag{6}
\]

Every prescribed finite nonnegative field is realized by this construction. Hence restricting (6) to ghost graphs does not reduce the original positive-field quantifier. This is the single-bridge reduction already established in [reflected-ursell-literature-audit.md, §5](reflected-ursell-literature-audit.md). That earlier note also establishes the ordinary marked-bridge special cases. No new proof of the general inequality is supplied by repeating the ghost change of notation.

Products of repeated spin labels are always reduced using \(\sigma_x^2=1\), while cumulants retain repeated arguments. Throughout §§1–4, a list such as \(P=(a,b,c)\) or \(A=(u,a,b,c)\) consists of marked occurrences: if physical labels coincide, sums still count the occurrences separately and \(A\setminus i\) deletes only the specified occurrence. The derivations permit repeated labels in this sense. The finite formal cone in §5 uses five distinct symbols \(u,a,b,c,v\), with two occurrences of \(v\), so its dimension and completeness statement have an unambiguous scope.

## 2. The four-replica sign, with its full hypotheses

The relevant primary source is Ellis–Monroe, *A simple proof of the GHS and further inequalities*, Communications in Mathematical Physics 41 (1975), 33–38, [DOI 10.1007/BF01608545](https://doi.org/10.1007/BF01608545), Theorem 1, formula (2.7), and §§2–3. The publisher metadata and [complete original-paper transcription](https://paperzz.com/doc/7001721/a-simple-proof-of-the-ghs-and-further-inequalities) were read, including the appendix and added-in-proof fourth-cumulant observation. The original PDF was not successfully obtained from the publisher or Project Euclid in this run. The transcription loses some displayed signs and matrices, so no argument below relies on repairing those symbols by guesswork. Here is an independent finite-spin proof of the precise version needed.

Take four independent replicas \(\sigma^{(1)},\ldots,\sigma^{(4)}\) of (1). At each site apply the orthogonal matrix

\[
X_x=H
\begin{pmatrix}\sigma_x^{(1)}\\ \sigma_x^{(2)}\\ \sigma_x^{(3)}\\ \sigma_x^{(4)}\end{pmatrix},
\qquad
H=\frac12
\begin{pmatrix}
1&1&1&1\\
-1&1&-1&1\\
-1&-1&1&1\\
1&-1&-1&1
\end{pmatrix}.
\tag{7}
\]

Rows are numbered \(0,1,2,3\); they are also called \(A,B,C,D\) in the exact checker. Independence of the replicas refers to the original \(\sigma^{(r)}\), not to the four \(X\) components. Their joint exponent is

\[
\sum_{xy}J_{xy}\sum_{r=0}^{3}X_x^rX_y^r
+2\sum_xh_xX_x^0.
\tag{8}
\]

Under the uncoupled reference measure at one site, the sixteen equally weighted \(X\)-values are the eight axis points \(\pm2e_r\) and the eight vectors in \(\{-1,1\}^4\) whose coordinate product is \(-1\). Consequently the reference moment of \(\prod_r(X^r)^{n_r}\) is nonnegative when all four \(n_r\) are even, is exactly \(-1/2\) when all four are odd, and vanishes for every other parity pattern. For the all-even case this includes the constant moment one and the cases with zero exponents; no assertion of strict positivity is needed.

Expand the exponential of (8) in its absolutely convergent Taylor series. Every expansion coefficient is nonnegative because every \(J_{xy}\) and \(h_x\) is nonnegative. In a nonzero reference expectation, each vertex has either the all-even or the all-odd local parity pattern. The sign of that term is \((-1)^k\), where \(k\) is the number of all-odd vertices. A bond insertion contributes two powers in its own row, so it does not change the global row parity. A field insertion changes only row zero.

For an arbitrary inserted monomial

\[
M=\prod_{x,r}(X_x^r)^{n_{x,r}},
\qquad N_r=\sum_xn_{x,r},
\tag{9}
\]

we have therefore proved the following normalized sign statements:

\[
\begin{array}{c|c}
h_x\geq0\text{ arbitrary}&\text{sign of }\langle M\rangle_{\mu_h^{\otimes4}}\\
\hline
N_1,N_2,N_3\text{ all even}&\geq0\\
N_1,N_2,N_3\text{ all odd}&\leq0\\
\text{their parities are not all equal}&=0.
\end{array}
\tag{10}
\]

At zero field the corresponding condition includes \(N_0\) as well: all four even gives a nonnegative moment, all four odd gives a nonpositive moment, and every mixed global parity pattern gives zero. Division by the strictly positive four-replica partition function does not change these signs. The argument handles arbitrary finite graphs, unequal nonnegative couplings, unequal nonnegative fields, and repeated insertion sites. It uses no limiting spin distribution, no current-count cutoff, and no claim that the rotated marginal is an ordinary Ising measure.

The primary paper writes a uniform field in its setup. The argument just given proves the explicitly stated site-dependent extension: the only field coefficients used in the sign count are \((2h_x)^\ell/\ell!\geq0\). Thus that extension is a checked deduction here, not an extra hypothesis silently attributed to the original display.

## 3. Degree four still gives the coefficient \(4/3\)

For arbitrary replica row indices, cumulants transform by multilinearity and independence of the original replicas. In particular,

\[
\kappa_k(X_{x_1}^{r_1},\ldots,X_{x_k}^{r_k})
=\left(\sum_{\ell=1}^4\prod_{j=1}^kH_{r_j\ell}\right)
\kappa_{k,h}(\sigma_{x_1},\ldots,\sigma_{x_k}).
\tag{11}
\]

The means of rows \(1,2,3\) vanish, the row-zero mean at \(u\) is \(2m_u\), and cross-row covariances vanish by orthogonality. The row products in (7) give

\[
\langle X_u^0X_a^1X_b^2X_c^3\rangle
=\frac14\kappa_{4,h}(u,a,b,c)
+m_u\kappa_{3,h}(a,b,c)\leq0.
\tag{12}
\]

Indeed the four-variable moment expansion has only its fourth cumulant and the row-zero mean times the other three variables' third cumulant. Their coefficients are \(1/4\) and \(2m_u(1/2)\), respectively. The sign is (10).

Place row zero in turn at each \(p\in P\). This proves

\[
\kappa_{4,h}(u,a,b,c)
\leq-4m_p\kappa_{3,h}(u,P\setminus p)
\qquad(p\in P).
\tag{13}
\]

Averaging these three inequalities recovers only

\[
\kappa_{4,h}(u,a,b,c)
\leq-\frac43\sum_{p\in P}m_p\kappa_{3,h}(u,P\setminus p).
\tag{14}
\]

The three terms on the right before multiplication by \(4/3\) are nonnegative by GHS. Therefore (14) is weaker than the coefficient-one requirement in (3). The four-replica proof has not removed the previously identified loss in the two-replica Lebowitz calculation.

## 4. An exact degree-six repeated-ghost identity

Return to a zero-field model and put \(A=(u,a,b,c)\), a list of four marked slots. For an occurrence \(i\in A\), define

\[
D=D_4(u,a,b,c),\qquad
d_i=G_{iv}D_4(v,A\setminus i),\qquad
S=\sum_{i\in A}d_i.
\tag{15}
\]

The ordinary zero-field fourth-cumulant inequality implies \(D,d_i\geq0\). Assign the distinct rows \(0,1,2,3\) to \(u,a,b,c\), respectively, and write \(r(i)\) for the row assigned to \(i\).

**Proposition.** For every \(i\in A\),

\[
\boxed{
\left\langle X_u^0X_a^1X_b^2X_c^3
(X_v^{r(i)})^2\right\rangle
=-\frac D4+\frac{S-4d_i}{8}\leq0.}
\tag{16}
\]

Here the two repeated \(v\)-slots are an actual square of a rotated component. Replacing that square by one would lose the calculation, since \(X_v^r\) takes the values \(0,\pm1,\pm2\).

**Proof of the cumulant identity used in (16).** Introduce a field \(s\) only at \(v\) in the original zero-field model, and let \(t=\tanh s\). Since the zero-field spin at \(v\) is uniform,

\[
\frac{Z(s\delta_v)}{Z(0)}=\cosh s,\qquad
\langle\sigma_B\rangle_{s\delta_v}
=\begin{cases}g(B),&|B|\text{ even},\\
t\,g(vB),&|B|\text{ odd}.
\end{cases}
\tag{17}
\]

Expand the fourth cumulant of the four marked spins using (17). The result is

\[
\kappa_{4,s\delta_v}(A)
=-D+t^2S-6t^4\prod_{i\in A}G_{iv}.
\tag{18}
\]

For completeness, the coefficient of \(t^2\) before collecting it is

\[
-\sum_{i\in A}G_{iv}g(v(A\setminus i))
+2\sum_{\{i,j\}\subset A}G_{ij}G_{kv}G_{\ell v},
\qquad \{k,\ell\}=A\setminus\{i,j\}.
\]

Each triple product in the second sum appears twice in \(\sum_i d_i\), so this coefficient is precisely \(S\). Two field derivatives at zero now give

\[
\kappa_{6,0}(u,a,b,c,v,v)=2S.
\tag{19}
\]

This uses derivatives of the finite normalized partition function and includes the repeated labels exactly.

It remains to expand the six-variable moment in (16). Zero field kills odd cumulants. Cross-row second cumulants vanish. The sixth-cumulant coefficient from (11) is \(1/16\), so (19) contributes \(S/8\). Among partitions into a fourth cumulant and a second cumulant, pairing the two \(v\)-slots contributes \(-D/4\). Pairing \(i\) with either \(v\)-slot gives two contributions, totaling \(-d_i/2\). Every other such pairing has different rows and vanishes. A partition into three pairs vanishes because the other three rows each occur only once. These are all possible nonzero cumulant partitions of six centered variables, proving the equality in (16). Its sign follows from the zero-field case of (10): the four row totals are \(3,1,1,1\). QED.

Thus the new exact inequalities are

\[
\boxed{2D\geq S-4d_i\qquad(i\in A).}
\tag{20}
\]

They do not isolate the desired \(D\geq d_u\). Even together with \(D,d_i\geq0\), this elementary implication is false: \(D=0\) and \(d_u=d_a=d_b=d_c=1\) satisfy every inequality in (20), but \(D<d_u\). This numerical assignment is only an illustration about five abstract numbers; it is not presented as a realizable Ising moment assignment. The next section gives a complete separation for the larger specified degree-six sign cone.

## 5. An exact separating functional for the entire specified degree-six cone

Consider all monomials

\[
M_r=X_u^{r_1}X_a^{r_2}X_b^{r_3}X_c^{r_4}X_v^{r_5}X_v^{r_6},
\qquad r\in\{0,1,2,3\}^{6}.
\tag{21}
\]

Keep the 1,024 row assignments for which the four row counts are all even or all odd. Associate to each the formally nonnegative generator

\[
\mathcal G_r=
\begin{cases}
\langle M_r\rangle,&\text{all row counts even},\\
-\langle M_r\rangle,&\text{all row counts odd}.
\end{cases}
\tag{22}
\]

The count is exact: there are \(4+180+360=544\) assignments of even multiplicities \(6\), \(4+2\), or \(2+2+2\), and \(480\) assignments of odd multiplicities \(3+1+1+1\). Mixed patterns have identically zero expectation and add nothing.

Expanding each slot through (7), independence of the four original replicas gives a polynomial in ordinary zero-field moments. Cancel repeated \(v\)'s separately within each replica and discard an assignment if some replica retains an odd source set. Sorting the resulting moment factors produces exactly fourteen formal moment monomials and twenty-five distinct generator polynomials. All coefficients are integer multiples of \(1/64\).

Define a linear functional \(\mathscr L\) on these formal moment monomials. Give value **two** to each of the following six basis monomials, and value zero to every other basis monomial:

\[
\begin{gathered}
G_{ua}G_{bc},\qquad
G_{ub}G_{av}G_{cv},\qquad
G_{ab}G_{uv}G_{cv},\\
G_{uc}G_{av}G_{bv},\qquad
G_{ac}G_{uv}G_{bv},\qquad
g(uabc).
\end{gathered}
\tag{23}
\]

This is a linear functional on polynomials; it is deliberately not declared multiplicative and is not an assignment of correlations to an Ising model.

The following table lists all distinct generator polynomials by a representative row word. Letters \(A,B,C,D\) mean the rows \(0,1,2,3\) in (7), and slots are always ordered \(u,a,b,c,v,v\). The sign is the one included in (22). Multiplicity counts all row words with the same expanded signed polynomial.

| Representative | Sign | Multiplicity | \(\mathscr L(\mathcal G_r)\) |
| --- | ---: | ---: | ---: |
| AAAAAA | \(+\) | 4 | 8 |
| AAAABB | \(+\) | 12 | 0 |
| AAABAB | \(+\) | 48 | 0 |
| AABAAB | \(+\) | 48 | 0 |
| AABBAA | \(+\) | 12 | 0 |
| AABBBB | \(+\) | 12 | 0 |
| AABBCC | \(+\) | 24 | 4 |
| AABCAD | \(-\) | 96 | 0 |
| ABAAAB | \(+\) | 48 | 0 |
| ABABAA | \(+\) | 12 | 0 |
| ABABBB | \(+\) | 12 | 0 |
| ABABCC | \(+\) | 24 | 0 |
| ABACAD | \(-\) | 96 | 1 |
| ABBAAA | \(+\) | 12 | 0 |
| ABBABB | \(+\) | 12 | 0 |
| ABBACC | \(+\) | 24 | 0 |
| ABBBAB | \(+\) | 48 | 0 |
| ABBCAC | \(+\) | 96 | 1 |
| ABCAAD | \(-\) | 96 | 1 |
| ABCBAC | \(+\) | 96 | 1 |
| ABCCAB | \(+\) | 96 | 0 |
| ABCDAA | \(-\) | 24 | 0 |
| ABCDBB | \(-\) | 24 | 0 |
| ABCDCC | \(-\) | 24 | 0 |
| ABCDDD | \(-\) | 24 | 0 |

All these values are nonnegative. On the desired transport polynomial \(T=D-d_u\), however, direct substitution in (5), (15), and (23) gives

\[
\boxed{\mathscr L(T)=-4.}
\tag{24}
\]

The \(G_{ua}G_{bc}\) and \(g(uabc)\) contributions cancel. The two terms \(-G_{uv}G_{vb}G_{ac}\) and \(-G_{uv}G_{vc}G_{ab}\) each contribute \(-2\); every other target monomial has functional value zero. Therefore

\[
T\notin
\left\{\sum_r\lambda_r\mathcal G_r:\lambda_r\geq0\right\}.
\tag{25}
\]

This is a finite exact separation certificate, rather than a numerical infeasibility claim. It even remains a separator if nonnegative multiples of the fourteen individual moment monomials are added, since \(\mathscr L\) is nonnegative on all of them. The ordinary four-slot replica signs are also available within this cone through \(\sum_{r=0}^3(X_v^r)^2=4\). The conclusion does not include arbitrary additional labels, higher repeated-ghost degrees, multiplication by other correlation inequalities, inequalities outside this sign family, or nonlinear reasoning with the actual moment constraints. None of those wider mechanisms is excluded.

### Complete rational verification, with no optimization oracle required

The integer separator in (23) was first located by a finite linear-program diagnostic and then checked against every generator by exact rational arithmetic. The code below reproduces the exact certificate and the full table using only the Python standard library. It expands all replica-color assignments, not Ising configurations on a selected graph. There is no graph ensemble, floating tolerance, current-count truncation, or numerical LP assertion in this certificate.

```python
from collections import defaultdict
from fractions import Fraction
from itertools import product

# Rows of 2H.  Site bits are u=1, a=2, b=4, c=8, v=16.
H2 = (
    (1, 1, 1, 1),
    (-1, 1, -1, 1),
    (-1, -1, 1, 1),
    (1, -1, -1, 1),
)
sites = (1, 2, 4, 8, 16, 16)

# Each entry is a sorted product of the surviving even replica source sets.
assignments = []
for colors in product(range(4), repeat=6):
    masks = [0] * 4
    for site, color in zip(sites, colors):
        masks[color] ^= site
    if any(mask.bit_count() % 2 for mask in masks):
        continue
    key = tuple(sorted(mask for mask in masks if mask))
    assignments.append((colors, key))

support = {
    tuple(sorted(key))
    for key in (
        (3, 12),          # G_ua G_bc
        (5, 18, 24),      # G_ub G_av G_cv
        (6, 17, 24),      # G_ab G_uv G_cv
        (9, 18, 20),      # G_uc G_av G_bv
        (10, 17, 20),     # G_ac G_uv G_bv
        (15,),           # g_uabc
    )
}

def functional(poly):
    return sum(2 * coefficient for key, coefficient in poly if key in support)

generators = {}
for row_word in product(range(4), repeat=6):
    counts = [row_word.count(row) for row in range(4)]
    if all(count % 2 == 0 for count in counts):
        sign = 1
    elif all(count % 2 == 1 for count in counts):
        sign = -1
    else:
        continue
    coefficients = defaultdict(int)
    for colors, key in assignments:
        coefficient = sign
        for row, color in zip(row_word, colors):
            coefficient *= H2[row][color]
        coefficients[key] += coefficient
    polynomial = tuple(sorted(
        (key, Fraction(coefficient, 64))
        for key, coefficient in coefficients.items() if coefficient
    ))
    value = functional(polynomial)
    assert value >= 0
    if polynomial not in generators:
        generators[polynomial] = [
            "".join("ABCD"[row] for row in row_word), sign, 0, value
        ]
    generators[polynomial][2] += 1

target = defaultdict(Fraction)
for coefficient, key in (
    (1, (3, 12)), (1, (5, 10)), (1, (9, 6)), (-1, (15,)),
    (-1, (17, 18, 12)), (-1, (17, 20, 10)),
    (-1, (17, 24, 6)), (1, (17, 30)),
):
    target[tuple(sorted(key))] += coefficient

assert len(generators) == 25
assert sum(item[2] for item in generators.values()) == 1024
assert len({key for poly in generators for key, _ in poly}) == 14
assert functional(tuple(target.items())) == -4
for representative, sign, multiplicity, value in generators.values():
    print(representative, sign, multiplicity, value)
print("target", functional(tuple(target.items())))
```

## 6. DSS and the two-pin Loewner comparison: a checked side input

The [Ding–Song–Sun primary paper, arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3), has version date 28 March 2022. Its finite-graph setup, Theorem 1.1, and Corollary 1.3 were checked directly. The background field in Theorem 1.1 may have arbitrary signs; only its symmetric increment is nonnegative. Corollary 1.3 gives

\[
C_h(a,b)\leq G_0(a,b)\qquad(h\in\mathbb R^V).
\tag{26}
\]

The signed-field Hessian consequence \([-\kappa_{4,0}(i,j,a,b)]_{ij}\succeq0\) is an **already adopted repository input**. Its earlier source is the pro unit's [field-curvature-and-pinning-budget.md, §2, at commit 34b8d2798df2fc0e76a1961bcbd2bb21b590bdf3](https://github.com/TheorySwampland/ising-model/blob/34b8d2798df2fc0e76a1961bcbd2bb21b590bdf3/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/field-curvature-and-pinning-budget.md), blob \(\mathtt{1a6895ed4bce411138b7625a74f3c589c77fe08c}\). It is explicitly adopted and reviewed in [paired-defect-contraction.md, §1](paired-defect-contraction.md) and its [review](review-paired-defect-contraction.md). The new peer's correction of its own status does not make this Hessian step a new input to the repository.

Two files from the 3.3.2 unit were read at immutable commit **7bbe933f4e1fa24d2923d70c6992c4f2c60e5644**:

| File | Fetched Git blob |
| --- | --- |
| [fourth-cumulant-matrix-and-field-comparison.md](https://github.com/TheorySwampland/ising-model/blob/7bbe933f4e1fa24d2923d70c6992c4f2c60e5644/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-cumulant-matrix-and-field-comparison.md) | \(\mathtt{0737ca3d32e3fbb2078b86e61830b2560bdb92c7}\) |
| [review-dss-hessian-and-loewner.md](https://github.com/TheorySwampland/ising-model/blob/7bbe933f4e1fa24d2923d70c6992c4f2c60e5644/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-dss-hessian-and-loewner.md) | \(\mathtt{e4347d547e57c0f841b66add764f598f306f675b}\) |

Their two-pin deduction does give the following stronger matrix comparison:

\[
\boxed{H_x\geq|h_x|\ \forall x
\quad\Longrightarrow\quad C_h\succeq C_H.}
\tag{27}
\]

Here \(h,H\) are finite fields on the same original finite ferromagnetic graph, and \(\succeq\) is Loewner order, not an entrywise assertion.

To verify the deduction, add two zero-field auxiliary vertices \(s,t\) with couplings \((H_x+h_x)/2\) and \((H_x-h_x)/2\) to \(x\), and an arbitrary finite positive bond \(st\). The enlarged zero-field model is ferromagnetic. Put \(g=G_{st}\in(0,1)\) and \(D^{st}_{ij}=-\kappa_{4,0}(i,j,s,t)\). The already adopted Hessian statement makes \(D^{st}\) positive semidefinite. Its auxiliary block is \(2g\left(\begin{smallmatrix}1&g\\g&1\end{smallmatrix}\right)\); its \(i\)-th cross row is \(2g(G_{is},G_{it})\), by repeated-spin algebra. Conditioning \((\sigma_s,\sigma_t)\) to \((+,+)\) gives field \(H\), and conditioning it to \((+,-)\) gives field \(h\).

Directly substitute the conditional first and second moments

\[
\langle\sigma_i\rangle_\pm=\frac{G_{is}\pm G_{it}}{1\pm g},
\qquad
\langle\sigma_i\sigma_j\rangle_\pm
=\frac{G_{ij}\pm g(ijst)}{1\pm g}.
\]

The Schur complement of the auxiliary block is exactly

\[
\frac{1-g^2}{2}(C_h-C_H).
\tag{28}
\]

Its positive semidefiniteness proves (27). Finite full support and the added positive bond justify both inverses and divisions. No differentiated infinite-volume pressure, critical input, or entrywise-to-Loewner promotion is used.

This does not settle (6). That expression is a specified off-diagonal difference \(D^{bc}_{ua}-G_{uv}D^{bc}_{va}\), not a quadratic form whose sign is supplied by positive semidefiniteness. Likewise, differentiating (27) at a nonnegative field along a nonnegative coordinate direction yields matrix signs for third cumulants, but a further derivative of such a signed quantity at a positive field is not automatically signed. The two-pin observation is a valid side input; using it to isolate the transport difference requires an additional argument.

## 7. Other checked literature boundaries and present outcome

Newman's *Gaussian correlation inequalities for ferromagnets* was reopened at Theorems 1–4 and the ghost identity (3.12) in the [primary PDF](https://link.springer.com/content/pdf/10.1007/BF00538350.pdf). Theorem 4(3.8) uses an uncentered pair moment. Its statement does not license replacing that kernel by \(C_h(u,p)\), and its strong unnormalized differentiation statement is not monotonicity of a ratio of normalized deficits.

The recent [van Engelenburg–Heeney–Lis preprint, arXiv:2609.01362v1](https://arxiv.org/html/2609.01362v1), was read in §§3.2–3.4 for the rotated representation and its covariance identities. Its mixed-sector negative association supplies the same sort of mixed covariance sign audited earlier; no coefficient-one singleton–three-spin result was extracted from those sections. A normalization detail also prevents using its displayed (13) as printed at nonzero field: the rotation gives \(2E[X_x^0X_y^0]=\langle\sigma_x\sigma_y\rangle_h+m_xm_y\), not merely the first term. A one-site nonzero-field model already distinguishes them. Its difference identity (14) has the correct covariance normalization and is not affected by this observation. This is a check of the displayed input, not a review of the preprint's main theorems.

The [2026 extension of DSS, arXiv:2609.08980v1](https://arxiv.org/html/2609.08980v1), was checked at its setup and Theorem 1.1. It extends the single-spin class under a GHS condition on the potential; the observable in its displayed DSS conclusion is still a singleton response. That change of spin class does not provide the centered product-response inequality (2).

The substantive new conclusions of this investigation are (16), its proof from an exact one-field tilt and replica cumulants, and the integer separation (23)–(25). They identify a definite limit of the particular low-degree Ellis–Monroe route while retaining its valid inequalities. They do not exclude a proof using a larger replica family, extra source labels, current geometry, or another field comparison.

For the actual critical three-dimensional nearest-neighbor model, the universal exact singleton–product bound and the full matching-reflection bound therefore retain their previous unresolved status. No uniform spatial response rate or macroscopic non-Gaussian lower bound follows from the finite cone obstruction. In particular, the obstruction says nothing against a separate approximate transport estimate with a model-specific error obtained from critical lattice bounds. The full-sequence conformal-limit problem remains open in the stated research scope.
