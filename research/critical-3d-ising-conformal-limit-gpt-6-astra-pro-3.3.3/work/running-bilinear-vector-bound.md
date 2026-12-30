# A bubble bound for running bilinear vector representatives

Written 2026-10-06. This is a direct estimate for the prescribed critical free Ising state. It extends the fixed-observable scope of the inherited local-vector calculation to mesh-dependent coefficients and supports, but only in the bilinear difference sector. It constructs no stress tensor and proves no special-conformal Ward identity.

The main estimate requires no exponent or field-limit hypothesis. Its vanishing criterion can be stated using the actual truncated bubble. In the bounded-coefficient case, a sufficient lattice input is equivalently a susceptibility improvement over the Coulomb scale. This input is not established here for the actual critical model.

## 1. Model, source inputs and definitions

Let expectation be in the specified infinite-volume limit of free nearest-neighbor Ising box measures at zero field and inverse temperature \(\beta_c\). Put

\[
G(z)=\mathbb E[\sigma_0\sigma_z],\qquad q(n)=G(ne_1),\qquad
Q_N=\{z\in\mathbb Z^3:|z|_\infty\le N\},
\]

\[
\chi_N=\sum_{z\in Q_N}G(z),\qquad
B_N=\sum_{z\in Q_N}G(z)^2,\qquad
\widetilde B_N=\sum_{z\in Q_N}q(|z|_\infty)^2.
\tag{1}
\]

Thus \(q(0)=G(0)=1\). The native MMS inequalities are

\[
q(n+1)\le q(n),\qquad
q(|z|_1)\le G(z)\le q(|z|_\infty).
\tag{2}
\]

They apply to the nearest-neighbor model in every dimension and to the critical free state: see Aizenman–Duminil-Copin, [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), Proposition 5.1, and Duminil-Copin–Panis, [arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2), footnote 1 following equation (1.5). Both stated hypotheses and the critical-state convention were inspected. No four-dimensional triviality conclusion is used.

For arbitrary sites \(r,s,u,v\), the finite Ising inequalities give

\[
0\le\operatorname{Cov}(\sigma_r\sigma_s,\sigma_u\sigma_v)
\le G(r-u)G(s-v)+G(r-v)G(s-u).
\tag{3}
\]

The lower bound is GKS. For four distinct sites, the upper bound is the nonpositive fourth-Ursell identity from the switching lemma; see the same Aizenman–Duminil-Copin source, Sections 3.1–3.2, equations (3.6)–(3.11). It is dimension-independent. Coincident labels need no new current limit: a repeated label inside one pair makes its covariance zero; one overlap between the pairs reduces the covariance to \(G(s-v)-G(r-s)G(r-v)\), bounded by the displayed right side; equal unordered pairs give \(1-G(r-s)^2\le1+G(r-s)^2\). Thus (3) holds in all cases used below.

All finite-box statements used in (3) pass by free-box exhaustion. For a finite box, each two-point function is at most the infinite-free-state two-point function, by GKS monotonicity upon adding bonds and spins. This supplies the uniform majorant needed below without any translation-invariance assertion for a finite free box.

Let \(\tau_t\sigma_r=\sigma_{r+t}\). At each mesh \(0<a\le1\), consider a finite sum

\[
V_a=\sum_{j\in J_a}\gamma_{a,j}
(I-\tau_{-t_{a,j}})(\sigma_{r_{a,j}}\sigma_{s_{a,j}}),
\qquad
L_a=\sum_{j\in J_a}|\gamma_{a,j}|\,|t_{a,j}|_1.
\tag{4}
\]

The set \(J_a\), coefficients and all lattice offsets may depend arbitrarily on \(a\). Only finiteness at each mesh is required. Terms with \(t_{a,j}=0\) or \(r_{a,j}=s_{a,j}\) are zero and may be removed. No bound on the support diameter, its physical diameter, the number of terms or the individual coefficients is assumed beyond an explicitly stated bound involving \(L_a\).

For real \(f\in C_c^1(\mathbb R^3)\), define the dimension-two smear

\[
\mathcal V_a(f)=a\sum_{x\in\mathbb Z^3}f(ax)\tau_xV_a.
\tag{5}
\]

It is a finite spin polynomial for each \(a\), even when its support diameter grows very rapidly. Translation invariance gives \(\mathbb EV_a=0\), so (5) is already centered.

## 2. The universal estimate

Choose \(R\ge1\) with \(\operatorname{supp}f\subset[-R,R]^3\), and put \(N_a=\lceil R/a\rceil\). There is a constant depending only on \(f\) and \(R\) such that

\[
\boxed{
\mathbb E|\mathcal V_a(f)|^2
\le C_f\,a\,L_a^2\widetilde B_{N_a}
\le125C_f\,a\,L_a^2B_{N_a}.
}
\tag{6}
\]

In particular, for a family of meshes, coefficients and supports satisfying

\[
aL_a^2B_{\lceil R/a\rceil}\longrightarrow0
\quad\text{for every fixed }R\ge1,
\tag{7}
\]

every fixed compact smooth smear tends to zero in \(L^2\). The same conclusion holds along any subsequence on which (7) holds. This is a test-by-test statement; no independent tightness theorem in a space of vector distributions is asserted.

### Translated-cube lemma

For every \(w\in\mathbb Z^3\),

\[
\sum_{z\in w+Q_N}G(z)^2\le\widetilde B_N.
\tag{8}
\]

Indeed, (2) bounds the summand by the radially decreasing cube function \(q(|z|_\infty)^2\). Every strict superlevel set of this function is a centered cube, the empty set, or all of \(\mathbb Z^3\). For every centered cube \(Q_k\),

\[
|(w+Q_N)\cap Q_k|
\le\min\{|Q_N|,|Q_k|\}
=|Q_N\cap Q_k|.
\]

Integrating this counting inequality over the layer-cake parameter proves (8). This step removes any dependence on the locations of the offsets in (4).

### Exact summation by parts

Suppress the index \(a\) temporarily and write \(t_j=t_{a,j}\). Changing \(x\) to \(x-t_j\) in the second translate of (4) gives the exact identity

\[
\mathcal V_a(f)
=a\sum_j\gamma_j\sum_x
\bigl[f(ax)-f(a(x+t_j))\bigr]
\sigma_{x+r_j}\sigma_{x+s_j}.
\tag{9}
\]

For \(t_j\ne0\), set

\[
h_{a,j}(x)=\frac{f(ax)-f(a(x+t_j))}{a|t_j|_1},\qquad
D_{a,j}=Q_{N_a}\cup(Q_{N_a}-t_j).
\tag{10}
\]

If \(M_f=\max_\mu\|\partial_\mu f\|_\infty\), the fundamental theorem of calculus along the straight segment implies

\[
|h_{a,j}(x)|\le M_f,\qquad
\operatorname{supp}h_{a,j}\subset D_{a,j},\qquad
\sum_xh_{a,j}(x)=0.
\tag{11}
\]

These statements do not require \(a|t_j|\) to be small. The support is the union of the two endpoint support cubes, not the long segment between them. Therefore, with

\[
Y_{a,j}=\sum_x h_{a,j}(x)
\bigl[\sigma_{x+r_j}\sigma_{x+s_j}-G(s_j-r_j)\bigr],
\]

equation (9) becomes

\[
\mathcal V_a(f)=a^2\sum_j\gamma_j|t_j|_1Y_{a,j}.
\tag{12}
\]

The subtraction of the constant in this formula is exact because of the last identity in (11). It does not assume a fusion formula for two nearby spins.

### Covariance sum

For fixed \(x,j,k\), apply Cauchy–Schwarz to the first product in (3). The set of possible \(y\) is the union of two translates of \(Q_{N_a}\). Equation (8) gives

\[
\begin{aligned}
&\sum_{y\in D_{a,k}}
G(x+r_j-y-r_k)G(x+s_j-y-s_k)\\
&\quad\le
\left(\sum_{y\in D_{a,k}}G(x+r_j-y-r_k)^2\right)^{1/2}
\left(\sum_{y\in D_{a,k}}G(x+s_j-y-s_k)^2\right)^{1/2}
\le2\widetilde B_{N_a}.
\end{aligned}
\tag{13}
\]

The second cross product in (3) has the same bound. As \(|D_{a,j}|\le2|Q_{N_a}|\), taking absolute values of the possibly signed weights gives

\[
|\operatorname{Cov}(Y_{a,j},Y_{a,k})|
\le8M_f^2|Q_{N_a}|\widetilde B_{N_a}.
\tag{14}
\]

This estimate is uniform in all four internal offsets, both translation offsets and both indices. Substitute it into (12) and take absolute values of the coefficients:

\[
\operatorname{Var}\mathcal V_a(f)
\le8M_f^2a^4|Q_{N_a}|\widetilde B_{N_a}L_a^2.
\tag{15}
\]

Since \(a^4|Q_{N_a}|\le a(2R+3)^3\) for \(0<a\le1\), this proves the first part of (6). It handles arbitrary signs of the coefficients and the test without a positivity hypothesis on either.

### Comparison with the actual bubble

The first inequality in (2) gives

\[
B_N\le\widetilde B_N,
\qquad
B_N\ge1+\sum_{m=1}^N(24m^2+2)q(3m)^2.
\tag{16}
\]

For the reverse comparison, group the shells \(n=3m,3m+1,3m+2\), for \(m\ge1\). Their combined cardinality is

\[
648m^2+432m+126\le47(24m^2+2).
\tag{17}
\]

Monotonicity bounds all three associated values of \(q(n)^2\) by \(q(3m)^2\). The shells \(n=0,1,2\) contain at most \(|Q_2|=125\) sites, with \(q(n)^2\le1\). A partial final group is bounded by the same whole group. Therefore

\[
\widetilde B_N
\le125+47\sum_{m=1}^{\lfloor N/3\rfloor}(24m^2+2)q(3m)^2
\le125B_N.
\tag{18}
\]

Equations (15) and (18) prove (6). The factor 125 is only a convenient universal constant.

## 3. Inversion-odd bilinears are covered

Let spatial inversion act algebraically by \(\iota\sigma_r=\sigma_{-r}\). Suppose \(V_a\) is any real even spin polynomial of multilinear degree at most two satisfying

\[
\iota V_a=-V_a.
\tag{19}
\]

Its constant coefficient is zero. Terms originally written with repeated sites reduce to constants because \(\sigma_r^2=1\); they must first be combined in the unique multilinear expansion. Its remaining monomials correspond to unordered two-element sets \(A=\{r,s\}\). Inversion pairs \(A\) with \(-A\), and (19) pairs their coefficients with opposite signs. If \(A=-A\), its coefficient is zero. Choose one representative from each nontrivial inversion pair to write

\[
V_a=\sum_A\gamma_{a,A}
\bigl(\sigma_r\sigma_s-\sigma_{-r}\sigma_{-s}\bigr).
\tag{20}
\]

For each such pair,

\[
\{-r,-s\}=\{r,s\}-(r+s),
\qquad
\sigma_r\sigma_s-\sigma_{-r}\sigma_{-s}
=(I-\tau_{-(r+s)})(\sigma_r\sigma_s).
\tag{21}
\]

Thus (4) applies with

\[
L_a=\sum_A|\gamma_{a,A}|\,|r+s|_1.
\tag{22}
\]

Changing the chosen inversion representative replaces \(\gamma\) and \(r+s\) by their negatives and does not change this norm. The whole cubic polar-vector representation has (19) in every component, so the theorem applies componentwise. Cubic covariance is not otherwise required.

The algebra (21) is valid before any continuum limit. A nonzero bilinear class cannot survive in the translation quotient of this inversion-odd sector. This is more restrictive than a statement about its expectation alone.

## 4. Three equivalent native smallness conditions

For the actual covariance satisfying (2), the following three statements are equivalent:

\[
\boxed{
B_N=o(N)
\quad\Longleftrightarrow\quad
\chi_N=o(N^2)
\quad\Longleftrightarrow\quad
Nq(N)\longrightarrow0.
}
\tag{23}
\]

First, Cauchy–Schwarz on \(Q_N\) gives

\[
\chi_N^2\le|Q_N|B_N.
\tag{24}
\]

Hence the first statement implies the second. For the second to imply the third, take \(m=\lfloor N/3\rfloor\). Every \(z\in Q_m\) has \(|z|_1\le N\), so (2) gives

\[
\chi_m\ge(2m+1)^3q(N).
\tag{25}
\]

As \(m\sim N/3\), the asserted susceptibility improvement forces \(Nq(N)\to0\). Finally, if \(nq(n)\to0\),

\[
B_N\le\widetilde B_N
=1+\sum_{n=1}^N(24n^2+2)q(n)^2=o(N)
\tag{26}
\]

by the elementary Cesàro fact that the average of a sequence tending to zero tends to zero. This proves (23), with no infrared estimate or regular-variation assumption.

If \(\sup_aL_a<\infty\), any one of (23) therefore makes every smear (5) vanish. A logarithmic improvement such as \(q(n)=O([n\log(e+n)^\alpha]^{-1})\), for any fixed \(\alpha>0\), would suffice. Neither that improvement nor any of the equivalent statements in (23) is proved for the critical model by this note.

The ordinary Coulomb upper bound \(q(n)\le C/(1+n)\) only yields \(B_N=O(N)\) and \(\operatorname{Var}\mathcal V_a(f)=O(L_a^2)\). It does not yield vanishing for a bounded nonzero \(L_a\).

## 5. Power-envelope consequences and running coefficients

Assume only the one-sided lattice envelope

\[
G(z)\le C(1+|z|_\infty)^{-2\Delta},
\qquad\frac12<\Delta<1.
\tag{H}
\]

This is an additional hypothesis; no exact asymptotic, isotropy, continuum field, full-sequence convergence or non-Gaussianity is needed. The same bound applies to \(q\). Summing its squared cube shells in (6) gives

\[
\boxed{
\mathbb E|\mathcal V_a(f)|^2
\le C_{f,\Delta}\,L_a^2
\begin{cases}
a^{4\Delta-2},&\frac12<\Delta<\frac34,\\
a\log(e/a),&\Delta=\frac34,\\
a,&\frac34<\Delta<1.
\end{cases}}
\tag{27}
\]

Thus vanishing holds, respectively, under

\[
L_a=o(a^{-(2\Delta-1)}),\qquad
L_a=o([a\log(e/a)]^{-1/2}),\qquad
L_a=o(a^{-1/2}).
\tag{28}
\]

The first criterion includes arbitrary logarithmic coefficient growth, even if the number of terms and the support diameter grow, provided their displacement-weighted total in (22) satisfies the criterion. At equality in these growth scales the estimate is only bounded; it does not prove that a nonzero limit exists or that a limit must vanish.

The same derivation is valid for other one-sided envelopes; (6) is the source-level formulation and (27) is only one specialization. At the boundary \(\Delta=1/2\), a pure Coulomb envelope gives no decay. The strict inequality enters through the shell sum, not through an assumed conformal scaling-dimension rule.

For the actual critical three-dimensional model, the \(\Delta>3/4\) branch of (H) is impossible: it would make the full bubble finite, whereas Duminil-Copin–Panis, [arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2), Theorem 1.8, proves its divergence. That branch of (27) is retained only as the algebraic shell estimate for other admissible covariance inputs; it is vacuous as an actual-model hypothesis. The universal bound (6), the equivalence (23), and the possible sublinear but divergent bubble regime are unaffected.

If \(F_a\) is any sequence of spin observables with \(\sup_a\mathbb E|F_a|^2<\infty\), then under any of the vanishing criteria,

\[
|\mathbb E[\mathcal V_a(f)F_a]|
\le\|\mathcal V_a(f)\|_2\|F_a\|_2\longrightarrow0.
\tag{29}
\]

In particular this gives vanishing mixed insertions against any fixed product of candidate magnetization smears whose needed moments are uniformly bounded. It does not control tests concentrating at a moving collision or observation families with diverging second moments.

## 6. Schwartz tests

The estimate also controls every fixed real Schwartz test. Define the finite seminorm

\[
\rho_4(f)=\sup_{x\in\mathbb R^3}(1+|x|_\infty)^4
\left(|f(x)|+\sum_{\mu=1}^3|\partial_\mu f(x)|\right).
\]

Then a universal constant, independent of all offsets and coefficients, gives

\[
\boxed{
\|\mathcal V_a(f)\|_2
\le C\rho_4(f)L_a\sqrt{aB_{\lceil2/a\rceil}}.
}
\tag{30}
\]

At fixed \(a\), the lattice sum in (5) is now infinite but absolutely convergent for every spin configuration: \(V_a\) is a finite polynomial with a deterministic uniform bound and \(\sum_x|f(ax)|<\infty\). Its mean is still zero by translation invariance.

To prove (30), choose a smooth nonnegative partition of unity \(\sum_{k\in\mathbb Z^3}\psi(x-k)=1\), with \(\psi\) supported in \([-1,1]^3\) and uniformly bounded first derivatives. Put \(f_k(x)=\psi(x-k)f(x)\). Then

\[
\|\nabla f_k\|_\infty\le
C\rho_4(f)(1+|k|_\infty)^{-4}.
\tag{31}
\]

The lattice support of \(f_k(a\,\cdot)\) is contained in a translate of \(Q_{\lceil2/a\rceil}\): round each coordinate of \(k/a\) down to a lattice integer. The proof of (6) only uses the support cube through its cardinality and translated-cube sums, so it applies to this translated cube with the same constant for every \(k\). Thus

\[
\|\mathcal V_a(f_k)\|_2
\le C\rho_4(f)(1+|k|_\infty)^{-4}
L_a\sqrt{aB_{\lceil2/a\rceil}}.
\tag{32}
\]

The right side is summable over \(k\). The partition makes \(\sum_k\mathcal V_a(f_k)=\mathcal V_a(f)\) absolutely at fixed mesh, and the same series converges in \(L^2\) by (32). Minkowski's inequality proves (30). Equation (29) consequently also holds for fixed Schwartz tests under the corresponding budget. No distribution-space compactness theorem is needed for this conclusion.

## 7. Finite-volume order, scope and comparison with prior work

For a compact test at a fixed mesh, all sums and all operator supports in (4)–(12) are finite. Choose a free box containing every site appearing in the original polynomial and in its shifted rewrite. Equation (9) is then a finite algebraic change of summation variables; there is no discarded boundary term. Bounds (3), (13) and (14) can be proved there using the infinite-state majorant supplied by free-boundary monotonicity. Exhaust the box at this fixed mesh, obtaining the specified infinite critical state, and only then send \(a\) to zero. Schwartz tests are treated afterward by the proved summable partition. No box of fixed physical size is imposed and no uniform locality radius is used.

The inherited [fixed-local-vector note](https://github.com/TheorySwampland/ising-model/blob/f0b3f4bdf6165b10c6b543626709258e0f2dc13d/research/critical-3d-ising-conformal-limit/work/local-vector-contact.md) (blob `86d515d27602134c3614371e95a3ff5170e142c2`) proves a translation-orbit dichotomy for fixed local even observables. Its zero-orbit branch proves vanishing after writing a fixed finite local divergence and assuming (H); its nonzero-orbit branch proves failure of tightness for raw dimension-two smears. The new content here is the uniform bilinear covariance sum, its lack of a support-diameter dependence, the explicit running coefficient budget, and the normalization-independent bubble/susceptibility criterion. The fixed-local statement is not presented as new.

This result does not exclude a general virial operator. A quartic or higher nonzero translation-quotient class need not be of the form (4). A bilinear representative with a coefficient budget outside (7) or (28), or a subtraction/projection involving additional fields, is also outside the conclusion. No theorem here identifies the conformal defect with a vector in the controlled sector, constructs a stress tensor, or proves a trace improvement. Those are separate missing links to the original CFT target.

## Verification record

The proof was derived directly from the finite spin algebra and the two source inequalities, with explicit checks of signed weights, repeated labels, arbitrary offset growth, exact centering, translated-cube rearrangement, the critical free-state order of limits and the strict threshold in (28). The [independent review](review-running-bilinear.md) checked the full argument, including the Schwartz extension; its requested critical-bubble scope amendment is incorporated above. No numerical approximation is used as evidence for the estimate or for conformal covariance.
