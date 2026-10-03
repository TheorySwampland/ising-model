# A positive scalar thermal-curvature kernel

Research date: 2026-10-04. Read remote baseline: `13fb0448ffbdd40e7627c33f506bc4b407d79aae`. The concurrent parity-core/minimum-cut work is preserved. This note extends the positive-source FK color construction from genuine deletion to arbitrary componentwise weakening of pair couplings. It then differentiates the scalar convex-order comparison. The result controls the bond response of every twice differentiable scalar observable, not only its quadratic term. No critical limit is assumed in this note.

## 1. Model and the source-specific martingale

Let H be a finite graph with zero-field free Ising law at finite nonnegative pair couplings K. Fix w_i>=0, M_w=sum_i w_i sigma_i, and W=sum_i w_i. A zero source is allowed with every statement interpreted trivially. For 0<=K^-<=K^+, there exists a coupling of the two full spin configurations such that, writing Y=M_w(sigma^-) and X=M_w(sigma^+),

\[
 E[X\mid\mathcal F]=Y,\qquad E|X-Y|^2=V^+-V^-,\qquad
 V^\pm=E_{K^\pm}M_w^2.                                      \tag{1}
\]

The sigma-field F contains both FK bond configurations and all lower cluster colors. The coupling depends on w; (1) is NOT a simultaneous vector martingale for every spin coordinate or every source.

Here is a complete finite construction. Use the Edwards--Sokal q=2 random-cluster representation, with bond probability p_e=1-exp(-2K_e). In a fixed configuration of all other bonds, the conditional open probability is p_e if its endpoints are already connected and p_e/(2-p_e) otherwise. Both cases are increasing in p_e, and connectivity is increasing in the other bonds. Thus common-uniform single-edge updates preserve inclusion of lower in upper configurations. On a finite graph with positive finite probabilities each marginal chain is irreducible and has its unique FK invariant law; a stationary subsequential joint law gives an inclusion coupling. Zero-probability edges are fixed closed and cause no difficulty. This argument needs no bound on the mixing time. The usual spin/FK representation is attributed to Edwards--Sokal (1988); the conditional probabilities follow directly from the factor 2 per component.

Conditional on these bonds, color the lower clusters by independent fair signs. Every lower cluster lies inside one upper cluster. In an upper cluster C let W_C be its total source weight, and let W_j be the source weights of its constituent lower clusters. If W_C>0, choose child j with probability W_j/W_C and give C its child's sign; if W_C=0, give it a new independent fair sign. Choices and the lower colors used by different upper clusters are disjoint, so the upper colors are independent and fair conditional on the two bond configurations. Both complete spin marginals are therefore the required Ising laws. Moreover,

\[
 E[W_C\,\text{color}(C)\mid\mathcal F]
       =\sum_{j\subset C}W_j\,\text{color}(j).
\]

Summing proves the first assertion of (1); orthogonality of a martingale difference proves the second. The same source-mass inheritance mechanism was used in `source-martingale-deletion-coupling.md`; here all vertices remain present and the couplings alone change. This note does not claim a new general FK representation or a literature-wide novelty result for convex order.

In particular, for every convex phi on [-W,W],

\[
 E_{K^+}\phi(M_w)\ge E_{K^-}\phi(M_w).                       \tag{2}
\]

For any real or complex C^2 function, Taylor's integral remainder and (1) instead give

\[
 \boxed{|E_{K^+}\phi(M_w)-E_{K^-}\phi(M_w)|
 \le \tfrac12\|\phi''\|_{\infty,[-W,W]}(V^+-V^-).}           \tag{3}
\]

The linear Taylor term vanishes after conditioning on F. The constant is sharp as a function of phi: for phi(x)=x^2 equality holds. No claim is made that this coupling is optimal for arbitrary transportation costs.

## 2. The entire infinitesimal response is a positive second-derivative functional

Fix one edge e=ij and put

\[
 B_e=\sigma_i\sigma_j,\quad G_e=E B_e,\quad
 Q_e=\operatorname{Cov}(M_w^2,B_e)=\partial_{K_e}V\ge0.
\]

All derivatives keep w fixed. Finite spin sums are differentiable at every finite K; at K_e=0 a right derivative suffices. Define the continuous piecewise-linear hinge response

\[
 k_e(t)=\operatorname{Cov}((M_w-t)_+,B_e),\qquad t\in\mathbb R.
                                                                    \tag{4}
\]

**Theorem 1.** It is nonnegative, even, supported in [-W,W], and satisfies

\[
 \boxed{\int k_e(t)\,dt=Q_e/2,\qquad
 \operatorname{Cov}(\phi(M_w),B_e)=\int\phi''(t)k_e(t)\,dt.}   \tag{5}
\]

Consequently

\[
 \boxed{|\operatorname{Cov}(\phi(M_w),B_e)|
       \le\tfrac12\|\phi''\|_\infty Q_e,}                   \tag{6}
\]

and, for every real h,

\[
 \boxed{|\operatorname{Cov}(e^{ihM_w},B_e)|\le h^2Q_e/2.}     \tag{7}
\]

These are complete finite-function statements, not small-h expansions. In particular there is no exponentially growing characteristic-function Taylor bound in (7).

**Proof.** Apply (2) to the convex hinge while increasing only K_e, divide by its positive increment, and let that increment decrease to zero. Gibbs differentiation gives (4)>=0. For t>W the hinge vanishes; for t<-W it is M_w-t and its covariance with B_e is zero, because E M_w=E[M_w B_e]=0 by spin-flip symmetry. Symmetry also gives k_e(-t)=k_e(t), using (x+t)_+-(-x-t)_+=x+t and the same zero zeroth/first score moments. Taylor's identity on [-W,W] is

\[
 \phi(x)=\phi(-W)+\phi'(-W)(x+W)
                  +\int_{-W}^{W}\phi''(t)(x-t)_+dt.
\]

Take its covariance with B_e; both affine terms disappear. The result is the second part of (5). Take phi(x)=x^2 for its first part. Nonnegativity proves (6), and phi(x)=exp(ihx) proves (7). QED.

If Q_e>0, 2k_e(t)dt/Q_e is a probability measure and (5) is an exact positive curvature-average representation of the response. If Q_e=0, its nonnegative kernel vanishes. All functions on the finite support of M_w can be interpolated by polynomials, so E[B_e|M_w]=G_e. Since B_e is binary, this is equivalent to independence of B_e and M_w. This last conclusion is only an exact finite zero-response assertion; there is no uniform total-variation estimate from a small positive Q_e when the source support becomes finely spaced.

The positivity restriction on w is material. On one edge with tanh K=1/2 and signed source M=sigma_0-sigma_1, Q_e=-3/2. Neither (2) nor a positive kernel of mass Q_e/2 can hold for that source. Similarly G^+-G^- has zero diagonal and positive off-diagonal entries, hence is not positive semidefinite. A scalar source martingale must not be promoted to vector convex order.

## 3. Dominated positive tests and energy scores

Let v>=0 be a reference source. For 0<=w_i<=c v_i, finite GKS gives

\[
 0\le Q_e(w)
   =\sum_{x,y}w_xw_y\operatorname{Cov}(\sigma_x\sigma_y,B_e)
   \le c^2 Q_e(v).                                          \tag{8}
\]

For real coefficients b_e, let E_b=sum_e b_e(B_e-G_e). Combining (6) and (8),

\[
 \boxed{|E[E_b\phi(M_w)]|
       \le\tfrac12 c^2\|\phi''\|_\infty
                      \sum_e|b_e|Q_e(v).}                  \tag{9}
\]

This handles signed energy weights, but still requires the scalar magnetization source w to be nonnegative. It is a bound on the thermal score seen by every such smooth scalar statistic. The companion note explains how an exact conditional-mean statement for general local field observables follows only after a limit and an analyticity argument; a finite vector martingale is not inserted.

For later tightness, independently use the fourth-Ursell sign to get

\[
 0\le\operatorname{Cov}(B_{ij},B_{kl})
       \le G_{ik}G_{jl}+G_{il}G_{jk}.                        \tag{10}
\]

Thus if the selected bond graph has degree at most Delta_* and its endpoints are D,

\[
 \operatorname{Var} E_b
 \le2\|b\|_\infty^2\Delta_*^2
             \sum_{i,j\in D}G_{ij}^2
 \le2\|b\|_\infty^2\Delta_*^2|D|\|(G_{ij}^2)_{D^2}\|.      \tag{11}
\]

To prove the first inequality, expand the variance, take absolute values in b, use (10), and apply ab<=(a^2+b^2)/2 to the two products. Each chosen endpoint occurs at most Delta_* times. This is a safe bound, not an optimized degree constant. No Loewner form of entrywise covariance domination is used.

## 4. Evidence and use

`checks/check_thermal_curvature_kernel.py` obtains the complete signed edge score by direct integer spin weights and integrates its piecewise-linear hinge kernel exactly. Independent integer max-flow constructs inclusion couplings of separately enumerated FK marginals; explicit child-color inheritance checks BOTH full spin marginals, the conditional scalar martingale and the exact variance cost. Polynomial Peano identities, bounded rational C^2 tests, signed energy variances, optimized sparse-bond bounds and finite Wick-square formulae are separately checked.

The all-graph proof above does not rely on finite tests. Standard FK/GKS inputs are attributed, and their finite conditional mechanics are supplied. There is no independent-agent or proof-assistant certification. No critical exponent, Gaussian tangent, non-Gaussian limit or conformal covariance is established here. Its use is to rule out hiding a macroscopic local-energy response solely in higher scalar functions after the quadratic response has become small.
