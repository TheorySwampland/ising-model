# Lee–Yang zero and external-field route

Written 2026-09-29. This note concerns the exact nearest-neighbor critical infinite-volume free state on \(\mathbb Z^3\). It derives a quantitative equivalence between a bounded variance-normalized first Lee–Yang zero, a fourth-cumulant gap, and a nonlinear response gap. It also identifies a sufficient finite-size magnetization estimate. None of these arguments supplies that missing estimate in three dimensions, and no solution of the research target is claimed. The deductions below make no claim of novelty.

## Observable and product

Let \(w_x\geq0\) be finitely supported and not identically zero, and put

\[
S=\sum_xw_x\sigma_x,\qquad V=\mathbb E S^2>0,\qquad
X=S/\sqrt V,\qquad W=\sum_xw_x,\qquad A=\max_xw_x.
\tag{1}
\]

Expectation is in the infinite-volume critical free state; write \(G(x)=\mathbb E[\sigma_0\sigma_x]\) and \(\Lambda_R=[-R,R]^3\cap\mathbb Z^3\). Thus \(X\) is symmetric, \(\mathbb E X^2=1\), and \(|X|\leq B:=W/\sqrt V\). These are local observables of the infinite state, not magnetizations in a box with a newly imposed boundary condition.

The ordinary weighted Lee–Yang theorem applies to nonnegative weights, including zero weights: see [Newman, Theorem 1](https://fig.if.usp.br/~marchett/rg/inequalities-ising-models-field-theories-which-obey-lee-yang-theorem_newman.pdf). First apply it in finite free boxes containing the support. At fixed support, convergence of the finitely many spin probabilities gives locally uniform convergence of their entire moment-generating functions. Hurwitz's theorem then preserves absence of zeros in both open half-planes. The limiting function is not identically zero because its value at zero is one.

Consequently \(M(z)=\mathbb E e^{zX}\) is even and has only imaginary zeros. The canonical product in [Newman, Proposition 2 and Theorem 3](https://fig.if.usp.br/~marchett/rg/inequalities-ising-models-field-theories-which-obey-lee-yang-theorem_newman.pdf) yields

\[
M(z)=\prod_j\left(1+\frac{z^2}{\alpha_j^2}\right),\qquad
\sum_j\alpha_j^{-2}=\frac12,\qquad
-\kappa_4(X)=12\sum_j\alpha_j^{-4},
\tag{2}
\]

where the positive numbers \(\alpha_j\) count zero pairs \(\pm i\alpha_j\) with multiplicity. The possible Gaussian factor \(e^{bz^2}\), \(b\geq0\), is absent here: on the real axis it would force \(M(t)\geq e^{bt^2}\), whereas boundedness of \(X\) gives \(M(t)\leq e^{Bt}\). The zero set is nonempty, since otherwise the variance in (2) would vanish. Its least positive element

\[
R=\min_j\alpha_j
\]

therefore exists. In particular \(R\geq\sqrt2\).

## Quantitative non-Gaussian criterion

Write \(K=-\kappa_4(X)\). Formula (2) gives

\[
\frac{12}{R^4}\leq K\leq\frac6{R^2}.
\tag{3}
\]

The first inequality keeps a nearest zero; the second uses \(\alpha_j^{-4}\leq R^{-2}\alpha_j^{-2}\). Thus a uniform upper bound on the normalized first zero is equivalent, up to constants, to a uniform positive fourth-cumulant defect.

This criterion passes cleanly to scaling limits. From (2),

\[
|M(z)|\leq\exp(|z|^2/2).
\tag{4}
\]

For any sequence of such normalized observables, weak convergence therefore implies locally uniform convergence of entire moment-generating functions and convergence of every moment. One can use the characteristic functions on the imaginary axis and the normal-family bound (4). The limit remains of Lee–Yang type; its product may now contain a Gaussian factor. These closure statements are also established in [Newman–Wu, Theorem 7 and Proposition 13](https://arxiv.org/html/1708.08820v3).

For a convergent sequence \(X_N\Rightarrow X_\infty\), with variance one,

\[
X_\infty\text{ is non-Gaussian}
\quad\Longleftrightarrow\quad
\limsup_{N\to\infty}R_N<\infty.
\tag{5}
\]

Indeed, a Lee–Yang law with zero fourth cumulant has no zeros in its product and is Gaussian; a non-Gaussian limit has a strictly negative fourth cumulant. Equation (3) then proves both directions. Likewise \(R_N\to\infty\) is equivalent to convergence to the standard Gaussian, even without presupposing a weak limit: tightness, (4), and the uniqueness of every subsequential limit suffice.

One non-Gaussian positive-test marginal proves that a field limit is non-Gaussian. The converse reduction from field non-Gaussianity to a compact nonnegative test is explained in [the current route](../../../../../../../../../../critical-3d-ising-conformal-limit/work/non-gaussian-route.md). Equation (5) concerns the same scalar obstruction as that note's integrated current-connection probability, rather than a separate established lower bound.

There is a useful real-field version. For \(t>0\), set

\[
F(t)=\log M(t),\qquad
D(t)=t^2/2-F(t),\qquad E(t)=t-F'(t).
\]

Differentiating (2) gives

\[
\begin{aligned}
F'(t)&=2t\sum_j\frac1{\alpha_j^2+t^2},\\
D(t)&=\sum_j\left[\frac{t^2}{\alpha_j^2}
-\log\left(1+\frac{t^2}{\alpha_j^2}\right)\right],\\
E(t)&=2t^3\sum_j\frac1{\alpha_j^2(\alpha_j^2+t^2)}.
\end{aligned}
\tag{6}
\]

Since \(\alpha_j^2\geq2\) and \(u^2/[2(1+u)]\leq u-\log(1+u)\leq u^2/2\),

\[
\frac{t^4K}{24(1+t^2/2)}\leq D(t)\leq\frac{t^4K}{24},
\qquad
\frac{t^3K}{6(1+t^2/2)}\leq E(t)\leq\frac{t^3K}{6}.
\tag{7}
\]

A response deficit at one fixed positive field parameter, bounded away from zero uniformly in scale, is therefore enough. GHS or Lee–Yang sign information alone gives nonnegativity of the deficit; the missing fact is a uniform positive magnitude.

## Unconditional gap closing

At the first zero distance, (6) gives

\[
F'(R)=2R\sum_j\frac1{\alpha_j^2+R^2}
\geq R\sum_j\alpha_j^{-2}=R/2.
\]

On the other hand, \(F'(R)\) is the mean of \(X\) under its real exponential tilt and cannot exceed \(B\). Hence

\[
\sqrt2\leq R\leq\frac{2W}{\sqrt V}.
\tag{8}
\]

If \(\rho\) is the first positive imaginary zero distance for the unnormalized mgf \(\mathbb E e^{zS}\), then \(\rho=R/\sqrt V\), so

\[
\sqrt{\frac2V}\leq\rho\leq\frac{2W}{V}.
\tag{9}
\]

For a fixed smooth compact nonnegative test \(f\not\equiv0\), take \(w_x=f(x/N)\). Positivity on some cube, translation invariance, and a containing cube imply

\[
W_N\asymp N^3,\qquad V_N\asymp N^3\chi_N,
\quad\chi_N=\sum_{|x|_\infty\leq N}G(x).
\]

The variance comparison and the unconditional \(\chi_N\geq cN^{4/3}\) are proved in [the susceptibility note](../../../../../../../../mixed-source-pool-current-decay/review/preparation-same-pool/source-copies/susceptibility-bound.md). Thus (8)–(9) give, for this precise infinite-state observable,

\[
\rho_N\leq C\chi_N^{-1}\leq CN^{-4/3},
\qquad R_N\leq CN^{5/6}.
\tag{10}
\]

Unnormalized zeros approach the origin at a quantitative rate, but this estimate allows the normalized zeros to escape. The distinction is essential. For example, independent symmetric spins have \(M_N(z)=\cosh(z/\sqrt N)^N\), \(R_N=\pi\sqrt N/2\), and \(\kappa_4=-2/N\). They obey Lee–Yang and finite-range ferromagnetic assumptions, while their normalized sums become Gaussian. This example does not refute the critical three-dimensional target; it shows why those general properties alone do not prove the requested zero bound.

## Uniform-field comparison

Use dimensionless external field: the Gibbs weight contains \(\exp(\sum_xh_x\sigma_x)\). Let

\[
m_c(h)=\langle\sigma_0\rangle_{\beta_c,h},\qquad h>0,
\]

be the homogeneous-field infinite-volume magnetization. The unique state at positive homogeneous field is intended; using the maximal plus state would suffice for the following upper comparison.

The exact derivative of the local tilt is

\[
F'(t)=\frac1{\sqrt V}\sum_xw_x
\frac{\mathbb E[\sigma_x e^{tS/\sqrt V}]}{\mathbb E e^{tS/\sqrt V}}.
\]

The observable is bounded at every fixed scale, so differentiation is legitimate. To compare it with a homogeneous field, first use finite free boxes containing the support. Raise every site field from \(tw_x/\sqrt V\) to \(tA/\sqrt V\); ferromagnetic field monotonicity increases each spin expectation. Then take the box limit. The local tilted expectations converge by boundedness, and the homogeneous-field expectations converge to \(m_c\). Therefore

\[
F'(t)\leq\frac W{\sqrt V}\,
m_c\left(\frac{tA}{\sqrt V}\right).
\tag{11}
\]

This is a comparison with a different, larger field on the whole lattice. It is not an identification of a local tilt with a homogeneous perturbation. A closely related response comparison is used in [Borgnia–Chung–Shapiro, Section 3](https://arxiv.org/html/2609.25348v1).

Suppose an additional theorem supplied

\[
m_c(h)\leq Ch^p,\qquad 0<p<1.
\tag{12}
\]

A bound for sufficiently small \(h>0\) can be extended to all \(h>0\) by changing \(C\), since \(m_c(h)\leq1\). Define

\[
Q=\frac{W A^p}{V^{(1+p)/2}}.
\]

Then (11), its integral, and \(F'(R)\geq R/2\) imply

\[
F'(t)\leq CQ t^p,\qquad
F(t)\leq\frac{CQ}{1+p}t^{1+p},\qquad
R\leq(2CQ)^{1/(1-p)}.
\tag{13}
\]

In particular, a uniform bound on \(Q_N\) makes every weak limit of the normalized positive-test marginal non-Gaussian. Its log mgf grows subquadratically; alternatively, (13) and (3) give a positive fourth-cumulant gap.

For shape weights and a variance lower bound \(V_N\geq cN^{6-2\Delta}\), where \(0<\Delta<3/2\),

\[
Q_N\leq C_f N^{\Delta-p(3-\Delta)}.
\tag{14}
\]

The matching response exponent is therefore

\[
p=\frac{\Delta}{3-\Delta},\qquad
1+p=\frac3{3-\Delta}.
\tag{15}
\]

Under this added upper response bound, the subquadratic growth proposed for a positive-test log mgf follows rigorously. If \(p\) were strictly larger than the value in (15), (13)–(14) would force \(R_N\to0\), contradicting \(R_N\geq\sqrt2\). Thus the strict inequality would be incompatible with the assumed variance lower bound, rather than a stronger consistent route.

## Direction of the available response information

The same product shows why a critical covariance bound naturally supplies the opposite direction. Since \(\alpha_j^2\geq2\),

\[
F'_N(1)=2\sum_j\frac1{\alpha_j^2+1}\geq\frac23.
\]

Combining this with (11),

\[
m_c(A_N/\sqrt{V_N})\geq\frac{2\sqrt{V_N}}{3W_N}.
\tag{16}
\]

If \(V_N\geq vN^{6-2\Delta}\), \(W_N\leq C_fN^3\), and \(A_N\leq A\), choose

\[
N=\left\lceil\left(\frac{A}{\sqrt v\,h}\right)^{1/(3-\Delta)}\right\rceil.
\]

For sufficiently small \(h\), monotonicity and (16) then yield

\[
m_c(h)\geq c_f h^{\Delta/(3-\Delta)}.
\tag{17}
\]

Thus the variance hypothesis gives a lower response bound. If a magnetic exponent exists, this restricts \(\delta\geq(3-\Delta)/\Delta\). It does not prove the reverse inequality or the upper bound required in (12). In particular, the familiar mean-field bound \(m_c(h)\geq ch^{1/3}\) also has the wrong direction for (13).

## Point-to-set input sufficient to close this route

Let

\[
b(R)=\langle\sigma_0\rangle^+_{\Lambda_R,\beta_c,0}.
\]

There is an exact finite-size bound

\[
m_c(h)\leq b(R)+h\chi_R.
\tag{18}
\]

Here is a direct proof preserving the measure and boundary condition. Boundary monotonicity first gives \(m_c(h)\leq\langle\sigma_0\rangle^+_{\Lambda_R,\beta_c,h}\). Represent the fixed plus boundary by nonnegative site fields on the boundary layer. GHS states that every connected two-spin covariance is nonincreasing in every nonnegative site field. Lowering all bulk and boundary fields to zero therefore bounds this covariance from above by the zero-field free-box covariance, which in turn is at most \(G(x)\) by GKS and volume monotonicity. Integrate

\[
\frac{d}{dh}\langle\sigma_0\rangle^+_{\Lambda_R,\beta_c,h}
=\sum_{x\in\Lambda_R}\langle\sigma_0;\sigma_x\rangle^+_{\Lambda_R,\beta_c,h}
\leq\chi_R
\]

from zero to \(h\). GHS includes repeated indices; for example, the repeated-index third cumulant is \(-2\langle\sigma_i\rangle\langle\sigma_i;\sigma_j\rangle\leq0\). The general nonnegative-site-field inequality is stated in [Lebowitz, equation (1.8)](https://sites.math.rutgers.edu/~lebowitz/PUBLIST/jll.pub_101.pdf).

Assume the critical covariance power upper bound \(G(x)\leq C(1+|x|)^{-2\Delta}\), with \(0<\Delta<3/2\), and add the unproved boundary estimate

\[
b(R)\leq CR^{-\Delta}.
\tag{19}
\]

Then \(\chi_R\leq CR^{3-2\Delta}\). Choosing \(R\asymp h^{-1/(3-\Delta)}\) in (18) proves

\[
m_c(h)\leq Ch^{\Delta/(3-\Delta)}.
\tag{20}
\]

Together with the matching variance lower bound, this proves non-Gaussianity through (13). Equation (19), an upper bound on the center's response to a distant fixed plus boundary, is the precise point-to-set input missing from this route.

GHS alone does not provide (19). The planar proof [Camia–Garban–Newman, Section 2, Proposition 2.1 and Section 4](https://arxiv.org/html/1205.6612v4) combines the same response argument with first- and second-moment estimates supplied by planar RSW. Remark 2.3 explains why one cannot replace the plus box by an infinite-state block and vary the exterior homogeneous field as though it were fixed. The source explicitly distinguishes the dimension-independent GHS step from the planar moment comparison.

The covariance-to-boundary inequality available in general dimensions points the other way: \(G(2Re_1)\leq b(R)^2\), up to the harmless boundary convention. See [Tasaki, Appendix A](https://math.bme.hu/~balint/oktatas/perkolacio/percolation_papers/tasaki.pdf). Thus a covariance lower power bound gives \(b(R)\geq cR^{-\Delta}\), not (19).

The later [conditional boundary bound](../../../../../../../../../../critical-3d-ising-conformal-limit/work/boundary-magnetization-bound.md) extracts weaker upper response and boundary estimates from the assumed critical power upper bound when \(\Delta>9/14\). It derives an off-critical bubble estimate and then applies the Aizenman–Fernández response inequality. These estimates improve the quantitative zero bound but still allow its variance-normalized distance to diverge, including logarithmically at \(\Delta=3/4\). They do not establish the matching input (19) or (20).

## Recent source boundary

The source search was checked through 2026-09-29. The following results do not fill (19) or (12) for the prescribed model.

* [Van Engelenburg–Garban–Panis–Severo, arXiv:2510.23423v2](https://arxiv.org/html/2510.23423v2), Theorems 1.2 and 1.4, prove matching wired one-arm behavior in \(d>4\) and logarithmically weakened bounds in \(d=4\). Immediately after Theorem 1.12 the authors state that a polynomial upper bound on either infinite-volume or wired finite-box one-arm probabilities in \(d=3\) remains open. The three-dimensional statement in Theorem 1.12 is a conditional lower bound, assuming existence of \(\eta\). The homogeneous-field upper theorem they use, Theorem 2.21, applies only to \(d\geq4\).
* [Jiang–Newman, arXiv:2210.03602v2](https://arxiv.org/pdf/2210.03602v2), concerns unnormalized zeros of total magnetization in finite free domains and their relation to the thermodynamic analyticity radius. Critical pinching does not give a variance-normalized zero bound. Their equations (27)–(30), together with susceptibility divergence, already imply critical pinching without a normalized \(O(1)\) estimate.
* [Borgnia–Chung–Shapiro, arXiv:2609.25348v1](https://arxiv.org/html/2609.25348v1), treats the subcritical planar model and compares the thermodynamic Lee–Yang gap with the mass gap. Its response estimate uses the established planar power \(m_c(h)\lesssim h^{1/15}\). The analogous three-dimensional input is absent. Appendix A supplies a counterexample to the auxiliary constrained-sign assertion in [Camia–Jiang–Newman, Proposition 2(43)](https://arxiv.org/html/2207.12247v2); it does not disprove the zero-monotonicity theorem itself. The full monotonicity route in Jiang–Newman consequently has a proof-dependency issue. All deductions in this note use the ordinary Lee–Yang theorem and avoid that assertion.
* [Liu–Panis–Slade, Theorem 1.4](https://arxiv.org/pdf/2405.17353), establishes uniform non-Gaussianity for full torus magnetization in \(d>4\) along a specified temperature window. Its dimension, boundary condition, temperature sequence, and observable differ from the target. [Panis, arXiv:2608.24868](https://arxiv.org/pdf/2608.24868), obtains near-critical external-field mass estimates for \(d\geq4\), without the required three-dimensional response bound.

## Review and remaining input

An independent agent checked the product, constants in (3), (7), and (8), the infinite-volume tilt comparison, the lower response deduction (17), and the finite-size GHS argument (18). A separate source review checked the recent theorem scopes and the direction of Tasaki's inequality. The constrained-sign counterexample mentioned above was separately checked against both source papers.

This route supplies an unconditional localized zero-gap estimate and a concrete sufficient mechanism for non-Gaussianity. To finish its non-Gaussian step at a candidate scaling exponent, one needs either a uniformly bounded normalized first zero, a positive response deficit in (7), the matching bulk upper response (20), or the point-to-set upper bound (19). The established covariance estimates and Lee–Yang zero location do not supply any of these quantitative lower-defect statements. Even proving one would leave uniqueness of the continuum limit and its conformal covariance as separate parts of the full research target.
