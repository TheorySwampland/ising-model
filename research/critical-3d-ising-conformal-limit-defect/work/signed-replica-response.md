# Signed replica response and the missing product comparison

Research date: 2026-10-08. Status: the replica identity and the partition-ratio-dependent comparison below are proved. The proposed comparison with a uniform product of two critical bulk propagators remains unproved and is not refuted by this note. The independently established [squared boundary-modulus theorem](even-response-bound.md) does not depend on the unresolved comparison.

The subsequent [spatial-folding theorem](replica-localization.md) bypasses this loss for the actual straight vector and the normal channel of planar closed defects. It uses different spatial layers with ferromagnetic interiors. The unrestricted signed-background question below remains open, but is no longer a prerequisite for that vector's summability.

## Target

For two disjoint nearest-neighbor bonds \(e=xy\), \(f=uv\), a useful stronger statement would be

\[
|\operatorname{Cov}_{\kappa}(\sigma_x\sigma_y,\sigma_u\sigma_v)|
\le C\,[G_c(x-u)G_c(y-v)+G_c(x-v)G_c(y-u)],
\tag{1}
\]

uniformly over all deterministic cubic couplings \(|\kappa_e|\le\beta_c\), positions, and admissible exhausting free volumes. Here \(G_c\) is the infinite-volume ferromagnetic critical two-point function; the constant must be independent of the signed geometry and its extent. Together with the three-dimensional infrared bound, such a result would supply an inverse-square upper bound along the line and a finite vector susceptibility. Neither the negative covariance example nor the failure of signed spin FKG by itself disproves (1).

## Exact replica identity

Let \(G=(V,E)\) be any finite graph with zero field, finite real couplings \(\kappa\), and free boundary. Let \(\sigma,\tau\) be independent samples of this signed Ising law. Define

\[
s_a=\frac{\sigma_a+\tau_a}{2},\qquad
d_a=\frac{\sigma_a-\tau_a}{2},\qquad
S=\{a:\sigma_a=\tau_a\}.
\]

Thus \(s\) is a \(\{-1,1\}\) spin on \(S\) and zero outside, while \(d\) is a \(\{-1,1\}\) spin on \(S^c\) and zero outside. The transformation is the standard duplicated-spin construction of Percus and Lebowitz; the ferromagnetic source is [Lebowitz, “GHS and other Inequalities,” §2](https://cmsr.rutgers.edu/images/people/lebowitz_joel/publications-archived/jll.pub_101.pdf). Its algebra does not require positive couplings, whereas the correlation inequalities subsequently proved in that source do.

Writing \(Z_{A,2\kappa}\) for the free partition function on the induced subgraph on \(A\), with \(Z_\varnothing=1\), direct substitution gives

\[
\boxed{\quad
\nu_\kappa(S):=\mathbb P_\kappa(\{\sigma=\tau\}=S)
=\frac{Z_{S,2\kappa}Z_{S^c,2\kappa}}{Z_{V,\kappa}^2}.
\quad}
\tag{2}
\]

Indeed,

\[
\sum_{ab}\kappa_{ab}(\sigma_a\sigma_b+\tau_a\tau_b)
=2\sum_{ab\subset S}\kappa_{ab}s_as_b
+2\sum_{ab\subset S^c}\kappa_{ab}d_ad_b.
\]

No edge crossing \(S,S^c\) remains. Conditional on \(S\), the nonzero \(s\) and \(d\) variables are independent signed free Ising systems at **doubled couplings** \(2\kappa\). Summing their weights over all \(S\) yields \(Z_{V,\kappa}^2\), proving the normalization in (2).

For four distinct sites, the covariance identity is

\[
\boxed{\quad
\operatorname{Cov}_{\kappa}(\sigma_x\sigma_y,\sigma_u\sigma_v)
=4\mathbb E_\kappa[
s_xs_ud_yd_v+s_xs_vd_yd_u].
\quad}
\tag{3}
\]

To check its factor, the independent-replica formula for covariance is one half of

\[
\mathbb E[(\sigma_x\sigma_y-\tau_x\tau_y)
(\sigma_u\sigma_v-\tau_u\tau_v)].
\]

Each difference is \(2(s_xd_y+d_xs_y)\). Expansion gives four terms with coefficient two. Global reversal of \(\tau\), which preserves the zero-field free replica law, exchanges \(s\) with \(d\); it identifies the first term with the fourth and the second with the third. Equation (3) follows. This use of global reversal is a reason not to transplant (3) unchanged into arbitrary fixed-boundary or external-field models.

Let \(G_{A,2\kappa}(a,b)\) be the free two-point function in the induced signed subgraph on \(A\), used only when \(a,b\in A\). Conditioning (3) on \(S\) gives the exact formula

\[
\begin{aligned}
\operatorname{Cov}_{\kappa}(\sigma_e,\sigma_f)
=4\mathbb E_{\nu_\kappa}\big[&
\mathbf1_{\{x,u\in S;\ y,v\notin S\}}
G_{S,2\kappa}(x,u)G_{S^c,2\kappa}(y,v)\\
&+\mathbf1_{\{x,v\in S;\ y,u\notin S\}}
G_{S,2\kappa}(x,v)G_{S^c,2\kappa}(y,u)\big].
\end{aligned}
\tag{4}
\]

The two propagators are explicit. Their domains are correlated through \(\nu_\kappa\); they cannot be replaced by two independent bulk propagators without an additional argument.

## A rigorous comparison with normalization loss

Put \(K_e=|\kappa_e|\) and \(R_\kappa=Z_{V,\kappa}/Z_{V,K}\). For every finite graph in the preceding setup,

\[
\boxed{\quad
|\operatorname{Cov}_{\kappa}(\sigma_e,\sigma_f)|
\le R_\kappa^{-2}\operatorname{Cov}_{K}(\sigma_e,\sigma_f)
\le R_\kappa^{-2}
\big[G_{V,K}(x,u)G_{V,K}(y,v)
+G_{V,K}(x,v)G_{V,K}(y,u)\big].
\quad}
\tag{5}
\]

**Proof of the first inequality.** The signed raw-moment comparison from [fk-domination.md](fk-domination.md) gives

\[
|G_{A,2\kappa}(a,b)|\le G_{A,2K}(a,b).
\]

The elementary high-temperature partition expansion gives \(0<Z_{A,2\kappa}\le Z_{A,2K}\). Therefore

\[
\nu_\kappa(S)
\le R_\kappa^{-2}\nu_K(S).
\tag{6}
\]

Take absolute values term by term in (4), apply these two comparisons, and sum over \(S\). The resulting positive sum is exactly \(R_\kappa^{-2}\operatorname{Cov}_K(\sigma_e,\sigma_f)\), by the same identity (4) in the ferromagnetic model. This proves the first inequality without any covariance domination premise. The second is the ferromagnetic Lebowitz four-point inequality, equivalently \(U_4\le0\), established in the cited [Lebowitz paper, p. 91, remark (i)](https://cmsr.rutgers.edu/images/people/lebowitz_joel/publications-archived/jll.pub_101.pdf). \(\square\)

For a single equal-coupling cycle of length \(N\), frustrated by an odd number of negative edges, \(R=(1-t^N)/(1+t^N)\), with \(t=\tanh\beta\). For two distinct positive edges its covariance magnitude is

\[
\frac{t^{N-2}(1-t^2)^2}{(1-t^N)^2},
\]

while the ferromagnetic covariance has the same numerator and denominator \((1+t^N)^2\). Thus the first inequality in (5) is exactly saturated in this example. This confirms the algebraic normalization loss of this particular comparison; it does not show that a uniform constant in (1) is impossible in the critical cubic model.

There is a useful finite-defect consequence. If the negative-edge set \(D\) is finite, pointwise comparison of Gibbs weights gives

\[
R_\kappa^{-2}\le\exp\!\left(4\sum_{e\in D}K_e\right).
\tag{7}
\]

For cubic \(K_e\le\beta_c\), ferromagnetic monotonicity bounds each \(G_{V,K}\) by \(G_c\). Equations (5)–(7) therefore yield (1) with \(C=\exp(4\sum_DK_e)\), uniformly in the surrounding free volume, and hence in its thermodynamic limit. This is a proved product bound for a fixed finite sign perturbation, with a constant depending on its support. It is not the required uniform bound for a growing closed line or an infinite straight sheet.

The existing [cycle estimate](graphical-estimate.md) makes the limitation quantitative without a new computation. For a uniform-coupling closed twist line,

\[
R_\kappa^{-2}
\ge\exp\!\left(2\left\lceil\frac{|L|}{4}\right\rceil
\log\frac{1+\tanh^4\beta_c}{1-\tanh^4\beta_c}\right).
\tag{8}
\]

Thus the prefactor supplied by (5) diverges at least exponentially with lattice line length. This is a failure of that estimate to be uniform, not a lower bound on the actual covariance. With an infinite sheet there is not even a global finite partition-function ratio to insert into (5); the finite-volume coefficients cannot simply be discarded when taking its local limit.

## The remaining averaged comparison

Define the nonnegative quantity

\[
\mathcal A_\kappa(xu\mid yv)
=\mathbb E_{\nu_\kappa}\!\left[
\mathbf1_{\{x,u\in S;\ y,v\notin S\}}
G_{S,2K}(x,u)G_{S^c,2K}(y,v)\right].
\tag{9}
\]

Equation (4) and raw-moment domination prove

\[
|\operatorname{Cov}_{\kappa}(\sigma_e,\sigma_f)|
\le4[\mathcal A_\kappa(xu\mid yv)
+\mathcal A_\kappa(xv\mid yu)].
\tag{10}
\]

A sufficient new estimate for (1) would bound the sum in (10), uniformly over the signed background, by a constant times the two cross products of \(G_c\). Such an averaged domain comparison is stronger than (1), because it has already discarded conditional sign cancellations. It is a candidate route, not a reformulation proved equivalent to the target.

The distinction between \(\nu_\kappa\) and \(\nu_K\) is explicit:

\[
\frac{\nu_\kappa(S)}{\nu_K(S)}
=\frac{R_{S,2\kappa}R_{S^c,2\kappa}}{R_\kappa^2}.
\tag{11}
\]

Knowing that each numerator factor lies in \((0,1]\) recovers only (6). It does not compare the averages uniformly. Dropping the random-domain restrictions is another unsuccessful shortcut: it leaves the ferromagnetic model at \(2\beta_c\), where the desired critical decay is unavailable. The random domains carry essential information.

## A precise obstruction to the overlap FKG shortcut

Lebowitz's ferromagnetic argument obtains positive association for the agreement-set law from a partition-function lattice inequality. That step is genuinely false for signed couplings, even in the weakened cubic class of (1).

Embed one elementary square with cyclic vertices \(1,2,3,4\) in \(\mathbb Z^3\), take coupling magnitude \(\beta_c\) on its four edges with product of signs negative, and set all other couplings to zero. The resulting model meets \(|\kappa_e|\le\beta_c\). Work first on the four-vertex square; extra isolated spins do not change its agreement marginal. Let

\[
S=\{1,2,3\},\qquad T=\{1,3,4\},\qquad
W(A)=Z_{A,2\kappa}Z_{A^c,2\kappa}.
\]

Writing \(c=\cosh(2\beta_c)\), \(t=\tanh(2\beta_c)\), each three-vertex induced path is unfrustrated, each diagonal pair consists of two isolated spins, and the full square is frustrated. Therefore

\[
W(S)=W(T)=16c^2,\qquad
W(S\cap T)=16,\qquad
W(S\cup T)=16c^4(1-t^4).
\]

It follows that

\[
W(S)W(T)>W(S\cap T)W(S\cup T),
\tag{12}
\]

the strict reverse of the required FKG lattice condition. The calculation works at every \(\beta>0\), not just at a numerical approximation to criticality. It directly rules out carrying over that lattice-condition proof. Failure of the sufficient FKG lattice condition alone is not a claim that every positive-association inequality fails, and (12) is not a counterexample to (1).

## Review and scope

The reviewer `graphical_estimate/even_fk_audit` independently derived (2)–(5), checked the factor four, the doubled couplings, the signed agreement-set normalization, the single-cycle equality, and the finite-negative-support scope. The same reviewer independently checked the four-partition-function calculation (12), including the strict difference \(256c^4t^4>0\) and its weakened-cubic critical embedding. No numerical search is being used as evidence for or against (1).

The strongest established statement from this route is (5), including the volume-uniform finite-sign-support consequence (7). The remaining frontier is removal of the sign-geometry dependence in the averaged comparison. For arbitrary critical signed backgrounds, the [squared boundary-modulus estimate](even-response-bound.md) and the separate [inverse-distance estimate](critical-modulus.md) are uniformly valid. Neither supplies the desired inverse-square bound uniformly for the infinite straight defect.
