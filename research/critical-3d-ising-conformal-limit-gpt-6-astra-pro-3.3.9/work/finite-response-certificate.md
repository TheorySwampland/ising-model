# A finite real-field certificate with no unknown variance in its input

Ising 3.3.9. Research date: 2026-10-09, Asia/Shanghai. Read-only repository baseline: `27f594bc58edea146ca5e5fe31786d3809807ef5`. The target remains [the complete original problem](../input/problem.md).

## Result

The [mesoscopic response theorem](real-response.md) retains a useful original-model boundary amplitude, but its first formulation uses the unknown infinite-volume variance. This note removes that quantity from the *input of a certificate*. A finite free variance lower bound and a finite positive-boundary magnetic response suffice. There is no comparison of fourth cumulants under changes of boundary or coupling.

Let \(w\ge0\) be nonzero and finitely supported in the prescribed critical lattice. Set

\[
M=\sum_xw_x\sigma_x,\qquad V=E M^2,\qquad
D=3V^2-E M^4,\qquad K=D/V^2.
\tag{1}
\]

Let \(v>0\) be a rigorously known lower bound on \(V\), obtained, for example, from the variance of the same source in a finite inner free domain. For each source site \(x\), choose a finite comparison domain \(A_x\ni x\). Its positive boundary fixes the neighboring exterior spins to \(+1\), with the original nearest-neighbor couplings. Define

\[
u_x(h)=\langle\sigma_x\rangle^+_{A_x,\beta_c,h w|_{A_x}},
\qquad U(h)=\sum_xw_xu_x(h),\qquad h>0.
\tag{2}
\]

Every entry of \(U(h)\) is a finite-volume partition-function ratio. The field in this notation is dimensionless: its Gibbs factor is \(e^{hM}\).

**Finite response certificate.** In the original infinite free state, and uniformly in every free outer lattice domain containing the source, the inner variance domain, and the one-neighbor enlargement of each \(A_x\),

\[
\boxed{\quad
K\ge \mathcal C_h(v,U):=
\left[\frac{6}{hU(h)}-\frac{6}{v h^2}\right]_+,
\qquad h>0.
\quad}
\tag{3}
\]

Here the finite-outer-domain version uses that domain's own \(V,D,K\); the right side is unchanged. A finite collection of field values may be maximized. A supremum over all positive fields is also valid, but computing or certifying a global numerical optimum is unnecessary to use any one value.

This is an independently evaluable sufficient bound on a standardized fourth deficit. It does not claim that the bound is comparable to the full deficit. In particular, a positive certificate at every finite source scale does not imply that its values stay positive uniformly as that scale diverges.

## Proof and order of comparison

The weighted Lee–Yang theorem and the boundedness of the positive source give the paired product

\[
E e^{zM}=\prod_j(1+r_jz^2),\qquad
r_j>0,\quad\sum_jr_j=V/2,\quad\sum_jr_j^2=D/12.
\tag{4}
\]

The possible quadratic Gaussian factor is absent for a bounded nonconstant observable. The primary scope and fixed-source passage from finite free boxes are retained in [the main response proof](real-response.md#3-leeyang-lower-response-and-optimized-certificate) and its cited Newman–Wu/Lee–Yang sources. No statement about monotonicity of complex zeros under changing couplings is used.

For the actual local tilt write \(m(h)=E[M e^{hM}]/E e^{hM}\). Jensen with probabilities \(2r_j/V\) gives

\[
m(h)=2h\sum_j\frac{r_j}{1+h^2r_j}
\ge\frac{Vh}{1+Dh^2/(6V)}.
\tag{5}
\]

Each conditioned exterior configuration is bounded above by the plus boundary in (2). Ferromagnetic boundary monotonicity therefore gives \(m(h)\le U(h)\). This is a bound on the first moment in the *tilted actual state*; the plus state is only an upper comparator. \(U(h)>0\) for \(h>0\), since a source coefficient is positive. Rearranging (5),

\[
\frac D{V^2}\ge\frac{6}{hU(h)}-\frac{6}{Vh^2}
\ge\frac{6}{hU(h)}-\frac{6}{vh^2}.
\tag{6}
\]

The last inequality uses \(v\le V\) in its actual direction. Finally \(D\ge0\), so the positive part is allowed. This proves (3).

For a concrete \(v\), retain any finite inner free graph whose interactions do not exceed the original interactions, and any source \(0\le\widetilde w\le w\) on it. GKS gives

\[
0<v:=E^{\mathrm f}_{\mathrm{inner}}
       \left(\sum_x\widetilde w_x\sigma_x\right)^2\le V.
\tag{7}
\]

There is no requirement that this lower approximation already be close to the infinite-volume variance. A larger valid \(v\) always improves (3). Likewise a smaller proved upper response \(U(h)\) improves it.

All comparisons first hold in genuine outer free boxes. The source, inner graph, local domains, and field are fixed before those boxes are exhausted. Bounded local observables and positive denominators pass the inequalities to the prescribed infinite free state. No convergence rate with outer-box radius proportional to the source scale is assumed.

## An affine certificate using only zero-field finite calculations

Define the finite comparison data

\[
b_x=\langle\sigma_x\rangle^+_{A_x,\beta_c,0},\qquad
Q_x(y)=\langle\sigma_x\sigma_y\rangle^{\mathrm f}_{A_x,\beta_c,0},
\]

\[
B=\sum_x w_x b_x,\qquad
C=\sum_x\sum_{y\in A_x}w_xw_yQ_x(y).
\tag{8}
\]

The domains may vary with \(x\). The resulting matrix of rows need not be a covariance matrix on the whole source; only the displayed nonnegative scalar contraction is used.

GHS in each comparison domain, with its plus-boundary fields represented as nonnegative site fields, gives

\[
u_x(h)\le b_x+h\sum_{y\in A_x}w_yQ_x(y),\qquad
U(h)\le B+Ch.
\tag{9}
\]

The covariance on the right is that of the finite *free* domain, rather than the original infinite covariance. The field comparison is valid because GHS makes pair covariances nonincreasing in every nonnegative field; the actual possibly signed conditioned boundary was replaced by plus before this step.

For \(B>0\), \(v>C\), combining (5) and (9) gives the certificate

\[
\boxed{\quad
K\ge\frac{8}{9}\frac{(v-C)^3}{v^2B^2}.
\quad}
\tag{10}
\]

One proof is to use \(m(h)\ge Vh-Dh^3/6\), optimize

\[
B\ge (V-C)h-Dh^3/6,
\]

and obtain \(D\ge8(V-C)^3/(9B^2)\). The function

\[
F_C(s)=\frac{(s-C)^3}{s^2},\qquad
F_C'(s)=\frac{(s-C)^2(s+2C)}{s^3}>0\quad(s>C)
\tag{11}
\]

justifies replacing \(V\) by the lower bound \(v\) *after* division by \(V^2\). Merely substituting a lower variance into a denominator without this argument would not be justified.

For \(v\le C\), (10) is read with \((v-C)_+^3\) and yields only zero. If \(B=0\), the envelope \(m(h)\le Ch\) forces \(V\le C\) by differentiation at zero, so \(v>C\) cannot occur. Such degenerate domains are handled by (3), without division by \(B\).

The optimized coefficient from the main note gives a stronger version. For \(0\le r<1\), put

\[
H(r)=\max_{s\ge0}\left(\frac{s}{1+s^2}-rs\right).
\]

It is positive and nonincreasing. Thus

\[
\boxed{\quad K\ge 6H(C/v)^2\frac{v}{B^2},\qquad v>C.\quad}
\tag{12}
\]

Indeed, the actual-variance bound is \(6H(C/V)^2V/B^2\); both \(V\ge v\) and \(H(C/V)\ge H(C/v)\) improve it. If \(C\le v/2\), evaluating \(H(1/2)\) at \(s=1/\sqrt3\) gives the simple bound

\[
\boxed{\quad K\ge\frac{v}{8B^2}.\quad}
\tag{13}
\]

The exact optimization is sharp for the retained pair of response envelopes, not claimed sharp over the class of Ising laws.

An explicit field value gives a slightly stronger rational cutoff than (13). If \(C\le v/2\), choose \(h_*=3B/v\). Then \(U(h_*)\le(5/2)B\), and (3) yields

\[
\boxed{\quad K\ge\frac{2v}{15B^2}.\quad}
\tag{13a}
\]

Both the field \(h_*\) and the right side use only the finite comparison data. This also gives a directly checkable experiment for the certificate, without an unknown deficit-dependent optimizing field.

## Translation-invariant cube implementation

For \(A_x=x+\Lambda_R\), all \(b_x=b_R\), and (8) becomes

\[
B=W b_R,\qquad
C=\sum_{z\in\Lambda_R}Q_R(z)
       \sum_xw_xw_{x+z},
\tag{14}
\]

where \(Q_R(z)=\langle\sigma_0\sigma_z\rangle^{\mathrm f}_{\Lambda_R,\beta_c,0}\). Thus the affine certificate uses one plus-box center magnetization, one free-box center covariance row, the source autocorrelation, and one finite free variance lower bound. Their geometries and boundary conditions are explicit. In a rigorous computer calculation, intervals enclosing the quantities and the critical coupling must preserve the indicated bound directions; an approximate value of \(\beta_c\) is not itself a proof input.

Suppose a family of such finite calculations, with source \(w_N(x)=f(x/N)\) for one fixed nonzero positive smooth probe, could establish

\[
C_N\le\theta v_N,\qquad
B_N^2\le A_* v_N,
\qquad 0\le\theta<1,\quad A_*<\infty,
\tag{15}
\]

uniformly for large N. Equation (12) would then prove \(K_N\ge6H(\theta)^2/A_*>0\) in the original infinite critical state. It would not be necessary to know the exact infinite variance in order to prove that non-Gaussian amplitude.

No such uniform family has been certified in this batch. The available critical continuity \(b_R\to0\) and susceptibility estimates give the main note's scale-dependent certificate, but do not supply (15). Even if (15) were proved, the full problem would still require the original fixed pure-power field normalization, full law and mixed-moment convergence, OS reconstruction, and full Möbius covariance.

## Verification

The companion [exact checker](../check/finite_response.py) enumerates finite pair Ising models with rational Boltzmann ratios. It separately computes the original and inner free variances, local plus responses, local free covariance rows, and exact fourth cumulants. Chosen real fields have rational exponential weights; logarithms are enclosed by a positive rational series with an explicit remainder. It checks (3), (5), (7), (9), (10), and the cutoff consequences (13) and (13a), when applicable. A deliberately excessive proposed variance lower bound is rejected by comparison with the true variance rather than being silently accepted. The [independent code review](../msg/review-finite-check.md) records two strengthened interval assertions, the passing targeted rerun, and the exact limits of these finite checks.

These finite checks test the identities and comparator directions. They do not simulate the critical three-dimensional scaling limit or prove the new scale input (15). The proof above and the independent [review](../msg/zero-mechanism.md) record the infinite-state and normalization argument.
