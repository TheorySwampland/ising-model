# Smooth bulk response review

Review date: 2026-10-08. Scope: equations (10)–(19) of [smooth-bulk-response.md](../work/smooth-bulk-response.md), specifically the finite-window dilution coefficient, source contraction, optimization, fixed-mesh thermodynamic passage, and planar infrared estimate. The previously reviewed single-bond proof and source search were not repeated. The unit entry and input description were read in full; the prescribed normalization was checked against [the problem](../input/problem.md).

**Verdict:** the displayed collective inequality and mesh bounds are correct. No change to their coefficients or powers is required. There is one harmless scope clarification for the general finite-graph setup: when original couplings are allowed to vanish, a sourced-current normalization can be zero. Prove first with strictly positive couplings on the connected graph, then extend the finite-spin inequalities by continuity. This does not affect the actual critical free-box application, whose original nearest-neighbor couplings are positive.

The source checked for the coefficient audit is Liu–Panis–Slade, [arXiv:2405.17353v2](https://arxiv.org/pdf/2405.17353v2), Appendix B, equations (B.19)–(B.21) and (B.30)–(B.35). The supplied local text of that fixed version was inspected directly. Finite-graph applicability of the imported pointwise inequalities is recorded separately in [bulk-nongaussian-literature.md](bulk-nongaussian-literature.md); this review concerns the new contraction and subsequent estimates, not a new proof of those imported inequalities.

## Dilution calculation

Fix the original two-current source component \(\mathcal C\), and write

\[
h_e=\mathbf1_{\{\mathcal C\cap\partial e\ne\varnothing\}},
\qquad \ell_e=\eta_eh_e,
\qquad
K_e(\theta)=K_e[1-(1-\theta)\ell_e],
\]

where the \(\eta_e\) are independent Bernoulli variables of mean \(p\), independent of the original currents, and are zero outside the finite window. Set \(X=M_3M_4\). For each fixed component and dilution realization, ordinary finite-volume differentiation gives

\[
\begin{aligned}
\langle X\rangle_1-\langle X\rangle_0
={}&\sum_eK_e\ell_e\operatorname{Cov}_1(X,E_e)\\
&-\sum_{e,f}K_eK_f\ell_e\ell_f
\int_0^1\theta\,\kappa_\theta(X,E_e,E_f)\,d\theta.
\end{aligned}
\tag{R1}
\]

The double sum in (R1) is **ordered**: one edge labels the first derivative, the other labels the derivative of its covariance. There is no additional symmetry divisor. This is the unordered-bond form of LPS (B.30)–(B.33); the factor \(1/4\) in their (B.33) only compensates for writing each of the two bonds using ordered endpoint pairs.

Multiply (R1) by \(G(x_1,x_2)\), average over the original sourced currents and the independent dilution, and contract with \(w_1(x_1)w_2(x_2)\). The cluster-deletion comparison places this expression below \(\mathfrak D/2\). For its first term, singleton switching and the union bound give

\[
\begin{aligned}
&\sum_{x_1,x_2}w_1(x_1)w_2(x_2)G(x_1,x_2)
\mathbf E_p\mathbf E^{x_1x_2,\varnothing}[\ell_e]\\
&\hspace{2em}\ge
\frac p2\big[F_1(u)F_2(u)+F_1(v)F_2(v)\big].
\end{aligned}
\tag{R2}
\]

The original covariance \(\operatorname{Cov}_1(X,E_e)\) is nonnegative and independent of the current component. Thus the first term after contraction is at least \(pA_{\mathcal E}\), with precisely the factor \(1/2\) in the definition (11).

For a repeated edge, the identity \(E_e^2=1\) gives at every intermediate coupling

\[
\kappa_\theta(X,E_e,E_e)
=-2\langle E_e\rangle_\theta
\operatorname{Cov}_\theta(X,E_e)\le0.
\tag{R3}
\]

Both factors on the right are nonnegative by GKS after expansion of \(X\) with nonnegative weights. Since the remainder in (R1) is subtracted, dropping these diagonal terms makes the desired lower bound weaker and is legitimate. Only distinct-edge dilution factors remain; their means are \(p^2\), not \(p\).

For distinct edges \(e=\{u_1,u_2\}\), \(f=\{v_1,v_2\}\), LPS (B.34), followed by ferromagnetic monotonicity back to the original graph, gives

\[
\kappa_\theta(M_3M_4,E_e,E_f)
\le2\sum_{i,j=1}^2
G(u_{\bar i},v_j)
\big[F_3(u_i)F_4(v_{\bar j})
+F_4(u_i)F_3(v_{\bar j})\big]
=2\mathsf Q_{34}(e,f).
\tag{R4}
\]

The intermediate source covariance need not itself be monotone. Monotonicity is used only on the nonnegative propagator diagram supplied by (B.34). Its factor \(2\) cancels \(\int_0^1\theta\,d\theta=1/2\).

LPS (B.35), with its coefficient \(1\), gives

\[
\begin{aligned}
&\sum_{x_1,x_2}w_1(x_1)w_2(x_2)G(x_1,x_2)
\mathbf E^{x_1x_2,\varnothing}[h_eh_f]\\
&\hspace{1em}\le
\sum_{i,j=1}^2G(u_i,v_j)
\big[F_1(u_i)F_2(v_j)+F_2(u_i)F_1(v_j)\big]
=\mathsf P_{12}(e,f).
\end{aligned}
\tag{R5}
\]

The endpoint choices in (R4) and (R5) are independent summation indices. Their product is exactly the product of the two sums defined in (10), with no shared-index restriction. Independence of the dilution variables and the original currents now bounds the averaged remainder above by \(p^2B_{\mathcal E}\). Therefore

\[
\frac{\mathfrak D}{2}
\ge pA_{\mathcal E}-p^2B_{\mathcal E},
\]

which proves (12). All propagators in the final error use the original background; no current-dependent or defect partition normalization survives this calculation.

## Optimization and normalization

Write \(A=A_{\mathcal E}\ge0\), \(B=B_{\mathcal E}\ge0\). If \(B>0\), the exact maximum over \(0\le p\le1\) of \(2pA-2p^2B\) is

\[
\begin{cases}
A^2/(2B),&A\le2B,\\
2A-2B,&A\ge2B.
\end{cases}
\tag{R6}
\]

This is at least \(\min\{A,A^2/(2B)\}\), proving (13). Its stated bound is a convenient weakening of the exact optimum in the second regime. If \(B=0\), the choice \(p=1\) gives \(\mathfrak D\ge2A\), including the degenerate case \(A=0\).

The quantities \(\mathfrak D,A,B\) are separately linear in each external weight family. Under a common source multiplier \(b_a\), each \(F_i\) has one factor \(b_a\), the energy covariance has two, \(A\) has four, and \(\mathsf P\mathsf Q\) has four. In particular \(A^2/B\) is homogeneous of degree four, not eight. The source normalization in (11)–(13) therefore agrees exactly with that of the fourth cumulant.

## Thermodynamic and mesh passage

For fixed \(a>0\), each compactly supported smooth test is a finite spin sum, and the chosen window is finite. Equations (10)–(12) are finite sums of finite-spin expectations and their products. Their infinite-volume passage follows from local convergence of the original free-box state; optimization then proves (13) in that state, including its separately treated \(B=0\) case. A finite sign flip, when it appears through the exact response identification, is a bounded positive reweighting with denominator bounded away from zero for that fixed finite perturbation. No current-component convergence or uniformity in \(a\) is used in this step. The prescribed critical free state, rather than a torus or an auxiliary critical parameter, is the resulting state.

For \(b_a=c_0a^{3-\Delta}\), the already recorded spatial infrared bound gives, uniformly over \(z\),

\[
F_{i,a}(z)
\le Cb_a\sum_{x\in\operatorname{supp}f_i(a\cdot)}
\frac1{1\vee\|x-z\|_\infty}
\le Cb_aa^{-2}
=Ca^{1-\Delta}.
\tag{R7}
\]

To see uniformity, enclose the support in a lattice ball of radius \(O(a^{-1})\). When \(z\) is within twice that radius, shell summation gives \(O(a^{-2})\); when it is farther away, the \(O(a^{-3})\) sites are each at distance at least a constant times that radius. The diagonal term is included by \(1\vee\|x-z\|_\infty\).

The Lebowitz energy-covariance upper bound in (17) has degree two in the smooth source weights and yields \(O(a^{2-2\Delta})\). Consequently the one-bond witness is \(O(a^{4-4\Delta})\), uniformly in its position, and tends to zero for every prescribed candidate \(\Delta\in(1/2,1)\). This uses no assertion that a scaling exponent exists. It bounds the displayed witness, not the cumulant itself.

For crossing bonds in the specified planar window, the number of edges is \(O(a^{-2})\). Each \(\mathsf P\) or \(\mathsf Q\) has one propagator between endpoints of the two window edges and two smooth external factors. If their transverse separation is \(r\), these internal propagators are at most \(C/(1\vee r)\), so

\[
\mathsf P_{12}(e,f)\mathsf Q_{34}(e,f)
\le Ca^{4-4\Delta}(1\vee r)^{-2}.
\tag{R8}
\]

There are \(O(r)\) edges in a planar lattice shell at separation \(r\), uniformly in the fixed first edge, and the patch diameter is \(O(a^{-1})\). The row sum in (R8) is therefore at most \(Ca^{4-4\Delta}\log(2/a)\). Multiplying by the number of first edges gives the ordered-pair bound \(B_{\mathcal E_a}\le Ca^{2-4\Delta}\log(2/a)\). Applying (17) edge by edge gives \(A_{\mathcal E_a}\le Ca^{2-4\Delta}\). Both quantities are nonnegative. This proves exactly (19), with constants independent of the mesh for fixed tests, patch, \(c_0\), and critical coupling.

No numerical test was needed or rerun. The review supplies no positive lower bound on \(A_{\mathcal E_a}\) and no continuum non-Gaussian conclusion. The main proof file was not edited by this reviewer; no commit was made.
