# A summable critical tilt with vanishing interaction row norm

**Unit:** Ising 3.3.7. **Batch:** 009. **Author:** root.  
**Date:** 2026-10-09 UTC. **Status:** author proof; separate review pending at author freeze.

This is a scope theorem for the research program, with an application to the original three-dimensional model and a four-dimensional calibration. The complete target in `input/problem.md` remains **OPEN**. Every field normalization below is a scalar variance normalization, not the fixed pure-power normalization required by that target.

The qualitative mechanism of a critical Curie–Weiss perturbation producing non-Gaussian fluctuations from an originally Gaussian Ising regime is already established by Camia–Jiang–Newman [CJN]. Their Theorem 1 includes critical dimension four, and Remark 3 treats block sums in the infinite Gibbs state. We do not claim that mechanism as new. This note combines the new explicit fourth-deficit bound in [LYS] with a Gaussian Schwartz source, a vanishing interaction row norm, and explicit distances between standardized scalar laws. The full Gaussian tail is paid below. It is a concrete warning against using a bare row norm to transfer critical fluctuation laws.

## 1. Statement in the original critical states

Let \(d\in\{3,4\}\), and let \(\mu_d\) be the infinite-volume free, zero-field, unit nearest-neighbor Ising state at its critical inverse temperature \(\beta_c(d)\). Write
\[
G_d(z)=E_{\mu_d}\sigma_0\sigma_z,\qquad
w_N(x)=e^{-|x|^2/(2N^2)},\qquad W_N=\sum_xw_N(x),
\]
\[
M_N=\sum_xw_N(x)\sigma_x,\qquad
v_N=E_{\mu_d}M_N^2,\qquad X_N=M_N/\sqrt{v_N}.
\tag{RT1}
\]
Here \(N\geq1\) is any real number; \(|x|\) is Euclidean norm. At each fixed \(N\), the source is absolutely summable, \(M_N\) is bounded, and \(v_N>0\).

Define the changed probability measure
\[
\frac{d\nu_N}{d\mu_d}
=\frac{\exp[M_N^2/(2v_N)]}{E_{\mu_d}\exp[M_N^2/(2v_N)]}.
\tag{RT2}
\]
Use dimensionless pair coefficients in the Gibbs exponent, so the unperturbed coefficient is \(\beta_c(d)\mathbf1_{|x-y|=1}\). The changed law has the actual additional pair interaction, counted once per unordered pair,
\[
\Delta J^{(N)}_{xy}=\frac{w_N(x)w_N(y)}{v_N}\quad(x\ne y).
\tag{RT3}
\]
This interaction is ferromagnetic and absolutely summable over all pairs at each fixed \(N\). Its row norm tends to zero:
\[
\boxed{\quad
\sup_x\sum_{y\ne x}\Delta J^{(N)}_{xy}
\leq\frac{W_N}{v_N}\longrightarrow0
\quad(N\longrightarrow\infty,\ N\in\mathbb R).
\quad}
\tag{RT4}
\]

Let \(P_N\) be the law of \(X_N\) under \(\mu_d\), and let \(Q_N\) be the law of
\[
\widetilde X_N=M_N/\sqrt{E_{\nu_N}M_N^2}
\quad\text{under }\nu_N.
\]
Both laws are symmetric and have variance one. Put
\[
D_N=3-E_{P_N}X^4,\qquad
\widetilde D_N=3-E_{Q_N}X^4.
\]
The new bound [LYS, LYS5 and its fixed-source passage] gives
\[
\boxed{\qquad\widetilde D_N\geq12/25
\qquad\text{for every real }N\geq1.\qquad}
\tag{RT5}
\]
This is a bound in the changed law only.

For any sequence of scales for which \(D_N\to0\), one necessarily has
\[
\boxed{\quad
\liminf W_2(P_N,Q_N)\geq\frac{3}{25\sqrt{15}},\qquad
\liminf\|P_N-Q_N\|_{\rm TV}\geq\frac{12}{21875}.
\quad}
\tag{RT6}
\]
Our convention is \(\|P-Q\|_{\rm TV}=\sup_A|P(A)-Q(A)|\); \(W_2\) is the usual quadratic Wasserstein distance.

In \(d=4\), the original deficit satisfies \(D_N\to0\) at least along all positive integer \(N\to\infty\), by [ADC, Proposition 1.4] and the full-tail argument in Section 4. Thus RT4 and RT6 give an unconditional critical four-dimensional example. In \(d=3\), the assertion \(D_N\to0\) is not a premise we possess: RT6 is only a conditional calibration, while RT4 and RT5 are unconditional. No assertion about the unknown original three-dimensional fourth-deficit floor is extracted from the tilt.

## 2. The interaction and its row norm

At fixed \(N\), absolute summability gives \(W_N<\infty\), \(v_N\geq\sum_xw_N(x)^2>0\), and \(|M_N|\leq W_N\). In particular the density RT2 is finite, bounded above, and bounded away from zero, with constants allowed to depend on \(N\). Expanding its exponent gives
\[
\frac{M_N^2}{2v_N}
=\frac{\sum_xw_N(x)^2}{2v_N}
+\sum_{\{x,y\}:x\ne y}\Delta J^{(N)}_{xy}\sigma_x\sigma_y.
\tag{RT7}
\]
The first term is constant. The pair sum converges absolutely and uniformly in the spin configuration, since
\(
\sum_{\{x,y\}}\Delta J^{(N)}_{xy}\leq W_N^2/(2v_N)<\infty.
\)
Conditioning RT2 on the exterior of any finite vertex set cancels all terms wholly in that exterior. The remaining terms are precisely the original Ising conditional Hamiltonian plus RT3 on pairs meeting the set. Thus \(\nu_N\) is a DLR state for the displayed modified interaction. This is a direct statement about a spatially inhomogeneous interaction; no translation-invariant phase diagram is implied.

Because \(w_N(x)\leq1\), the inequality in RT4 is immediate. For its limit, only nonnegative two-point correlations and divergent critical susceptibility are needed. The latter is in particular implied by [DCP, Theorem 1.8]: \(\sum_zG_d(z)^2=\infty\) in \(d=3,4\), and \(0\leq G_d(z)\leq1\).

Here is an elementary lower bound that avoids any assumed critical exponent. Put \(\Lambda_R=\{z:|z|_\infty\leq R\}\). For fixed \(R\geq1\) and real \(N\geq R\), restrict \(x\in\Lambda_N\), \(z\in\Lambda_R\) in the convolution formula for \(v_N\). Then
\[
w_N(x)w_N(x+z)\geq e^{-5d/2},\qquad
v_N\geq e^{-5d/2}|\Lambda_N|\sum_{z\in\Lambda_R}G_d(z).
\tag{RT8}
\]
The bound follows from \(|x|^2\leq dN^2\), \(|x+z|^2\leq4dN^2\). Meanwhile the one-dimensional Gaussian sum, bounded by its central term and its integral, gives
\[
W_N\leq(1+\sqrt{2\pi}\,N)^d\leq(1+\sqrt{2\pi})^dN^d,
\qquad |\Lambda_N|\geq N^d.
\]
Therefore \(v_N/W_N\geq c_d\sum_{z\in\Lambda_R}G_d(z)\) for all \(N\geq R\), with \(c_d>0\) independent of both scales. First let \(N\to\infty\) and then \(R\to\infty\). This proves RT4 for every real scale, without a rate or regular variation assertion.

For RT5, first fix a finite nonnegative source and pass free volumes to infinity, then enlarge the source support at fixed \(N\). The deterministic summable tail and bounded exponent in RT2 allow every required moment and exponential tilt to pass in this order. Every finite approximation is an actual Ising model with the nonnegative additional pairs RT3 and original source variance in its denominator. The proof of [LYS, Section 7] applies word for word in either dimension: its passage uses boundedness and the weighted Lee–Yang theorem, not a three-dimensional spatial input. Hence LYS5 proves RT5 in the stated infinite states. These fixed-\(N\) limits have been completed before the scale limit; no moving-volume diagonal is assumed.

## 3. Deficits control distances between the standardized laws

For a symmetric variance-one positive-source ferromagnetic Ising variable \(Y\), the classical paired Lee–Yang product is
\[
E e^{zY}=e^{g z^2/2}\prod_j(1+p_jz^2/2),
\qquad g\geq0,\quad p_j>0,\quad g+\sum_jp_j=1.
\tag{RT9}
\]
This is the input stated and sourced in [LYS, LYS8]. All even Taylor coefficients of each factor are nonnegative. Coefficient by coefficient, \(1+p_j u\) is bounded by \(e^{p_j u}\). Multiplication, finite products, and the convergent nonnegative infinite-product expansion therefore show
\[
E Y^{2k}\leq(2k-1)!!\qquad(k\geq1).
\tag{RT10}
\]
In particular \(EY^6\leq15\), \(EY^8\leq105\). This applies to both laws in RT6 and to every compactly truncated nonnegative source used below. It also follows by the classical Ising Wick upper inequality; no new moment inequality is claimed.

For any coupling \((U,V)\) of two such standardized laws, factor the difference of fourth powers. Cauchy–Schwarz and Hölder give
\[
|EU^4-EV^4|
\leq\|U-V\|_2\big\||U|^3+|U|^2|V|+|U||V|^2+|V|^3\big\|_2
\leq4\sqrt{15}\,\|U-V\|_2.
\tag{RT11}
\]
Indeed every summand in the middle norm has squared expectation at most \(15\), since its total degree is six and each marginal sixth moment is at most \(15\). Taking the infimum over couplings proves the first distance estimate used in RT6.

For total variation, choose a maximal coupling, so that \(P(U\ne V)=\|P-Q\|_{\rm TV}\). Then
\[
|EU^4-EV^4|
\leq E[|U^4-V^4|\mathbf1_{U\ne V}]
\leq\sqrt{E(U^4-V^4)^2}\sqrt{\|P-Q\|_{\rm TV}}
\leq\sqrt{420}\sqrt{\|P-Q\|_{\rm TV}}.
\tag{RT12}
\]
Here \((U^4-V^4)^2\leq2U^8+2V^8\). For \(P_N,Q_N\), the fourth-moment difference has magnitude \(|\widetilde D_N-D_N|\), whose liminf is at least \(12/25\) whenever \(D_N\to0\). Substitution in RT11–RT12 gives
\[
\frac{12/25}{4\sqrt{15}}=\frac{3}{25\sqrt{15}},\qquad
\frac{(12/25)^2}{420}=\frac{12}{21875}.
\]
This proves RT6. Separate variance normalization does not cause the deficit distinction: the standardized fourth deficit is invariant under every nonzero deterministic rescaling.

## 4. Paying the noncompact Gaussian source in dimension four

The paper [ADC] states its quantitative Gaussianity theorem for compactly supported continuous probes. Applying it directly to the Gaussian \(w_N\) would leave an unproved tail step. We provide that step uniformly in \(N\), without assuming a power-law covariance.

In either dimension, the translation-invariant covariance \(G_d(x-y)\) is positive definite, since it is the covariance of the spin field. It thus has a finite positive spectral measure \(\rho\) on the torus. Absolute summability of \(w_N\) gives
\[
v_N=\int|\widehat w_N(k)|^2\,\rho(dk).
\]
Poisson summation for the Gaussian gives the everywhere positive expression
\[
\widehat w_N(k)=(\sqrt{2\pi}N)^d
\sum_{m\in\mathbb Z^d}e^{-N^2|k+2\pi m|^2/2}.
\tag{RT13}
\]
For every real \(\lambda\geq1\), compare the summands to obtain
\[
0<\widehat w_{\lambda N}(k)\leq\lambda^d\widehat w_N(k),
\qquad v_{\lambda N}\leq\lambda^{2d}v_N.
\tag{RT14}
\]
This is the same Gaussian-Poisson mechanism used in the unit's earlier [SD, Sections 2–3], written here in dimension \(d\) with a complete proof of the comparison actually needed.

Choose \(K\geq1\) and a smooth cutoff \(\eta_K:\mathbb R^d\to[0,1]\), equal to one on \([-K,K]^d\), zero outside \([-2K,2K]^d\). Set
\[
f_K(u)=e^{-|u|^2/2}\eta_K(u),\quad
M_{N,K}=\sum_x f_K(x/N)\sigma_x,\quad
v_{N,K}=E_{\mu_d}M_{N,K}^2.
\]
The source tail is nonnegative and satisfies
\[
0\leq w_N(x)-f_K(x/N)
\leq e^{-K^2/4}w_{\sqrt2 N}(x).
\]
On the support of the difference, \(|x|/N\geq K\); split the Gaussian exponent into two equal parts. Using \(G_d\geq0\) entry by entry, and then RT14, yields
\[
\frac{\|M_N-M_{N,K}\|_{L^2(\mu_d)}}{\sqrt{v_N}}
\leq\varepsilon_{K,d}:=2^{d/2}e^{-K^2/4}.
\tag{RT15}
\]
For the two variables standardized in this same original state, the triangle inequality and reverse triangle inequality for their \(L^2\) norms give
\[
\left\|\frac{M_N}{\sqrt{v_N}}-
\frac{M_{N,K}}{\sqrt{v_{N,K}}}\right\|_2
\leq2\varepsilon_{K,d}.
\]
Apply RT11 to this particular coupling. If \(D_{N,K}=3-E M_{N,K}^4/v_{N,K}^2\), then
\[
|D_N-D_{N,K}|\leq8\sqrt{15}\,\varepsilon_{K,d},
\qquad\text{uniformly for real }N\geq1.
\tag{RT16}
\]

Now set \(d=4\) and fix \(K\). In the notation of [ADC, equations \(1.14\)–\(1.15\)], let
\[
\Sigma_N=E_{\mu_4}\left(\sum_{x\in\Lambda_N}\sigma_x\right)^2,
\qquad T_{f_K,N}=M_{N,K}/\sqrt{\Sigma_N}.
\]
For \(x\in\Lambda_N\), \(f_K(x/N)\geq e^{-d/2}\), so by nonnegative correlations
\[
v_{N,K}\geq e^{-d}\Sigma_N.
\tag{RT17}
\]
At \(\beta_c(4)\), the range \(N\leq\xi(\beta_c)\) in ADC is unlimited. Proposition 1.4 applies to the fixed compact smooth function \(f_K\). Its estimate, or equivalently its proved moment inequality \(6.45\) at \(n=2\) and \(6.48\), gives
\[
\frac{|\kappa_4(M_{N,K})|}{\Sigma_N^2}\longrightarrow0
\quad(N\longrightarrow\infty\text{ through integers}).
\tag{RT18}
\]
One can also take the \(z^4\) coefficient of \(1.26\): its left side is \(|\kappa_4(T_{f_K,N})|z^4/24+O(z^6)\) as real \(z\to0\). All constants can depend on the fixed \(K\). No uniformity in growing support is claimed here.

Combining RT17–RT18 proves \(D_{N,K}\to0\) for every fixed \(K\). Since \(0\leq D_N\leq2\), RT16 now implies
\[
0\leq\limsup_{N\to\infty,\ N\in\mathbb N}D_N
\leq8\sqrt{15}\,\varepsilon_{K,4}.
\]
Let \(K\to\infty\) to conclude \(D_N\to0\) for the full Gaussian source. The order is fixed \(K\), then scale, then \(K\to\infty\). An integer subsequence already suffices to refute the general row-norm stability inference. We make no additional all-real four-dimensional assertion from ADC here; RT4–RT5 and the tail estimate themselves hold for all real scales.

## 5. Research consequence and stopping boundary

The four-dimensional example is an actual sequence of additional ferromagnetic Ising pair interactions with vanishing supremum row sum, acting on an original critical lattice model and a fixed Gaussian Schwartz shape. The two separately standardized collective-coordinate laws remain a definite distance apart. A proposed comparison theorem based only on that interaction row norm and the original critical state therefore cannot establish preservation of the normalized fluctuation law in this generality.

This does not invalidate the spatial path comparison in the other batch branch [RS]. That comparison uses the actual distance-dependent walk expansion and compensates it by a change of the nearest-neighbor temperature. Those are additional hypotheses and a different conclusion. Similarly, a strictly subcritical susceptibility bound does not extend to criticality merely because RT4 is small.

For the original three-dimensional goal, the useful surviving question is whether the specific short-range radial perturbation can be removed while controlling its full macroscopic source laws in the relevant temperature window. The automatic critical rank-one floor alone cannot pay that removal. Signed probes, a fixed pure-power exponent, full-mesh uniqueness, OS/clustering, and Möbius covariance have not been established here.

## 6. Sources and exact attribution

- **[LYS]** This batch, [A sharp fourth-deficit floor created by critical quadratic tilting](lee-yang-spectrum.md), particularly LYS3–LYS5, LYS8 and Section 7. Root fully read the author manuscript before writing this corollary; its independent review is a separate batch artifact. The present author did not derive LYS19 or its extremizing calculation.
- **[CJN]** F. Camia, J. Jiang, C. M. Newman, *Ising model with Curie–Weiss perturbation*, [arXiv:2111.05146v2, 12 April 2022](https://arxiv.org/html/2111.05146v2), J. Stat. Phys. 188, 5 \(2022\), [DOI](https://doi.org/10.1007/s10955-022-02935-1). Root read the model definitions, equations \(6\)–\(14\), the full statement of Theorem 1 and Remarks 1–3. The qualitative critical-tilt phenomenon is attributed to this paper. Its later density-classification proof is not a premise of RT4–RT18 and is not claimed as freshly read by root.
- **[ADC]** M. Aizenman, H. Duminil-Copin, *Marginal triviality of the scaling limits of critical 4D Ising and \(\phi^4_4\) models*, [arXiv:1912.07973v4, 17 June 2021](https://arxiv.org/html/1912.07973v4). Root read the model and normalization definitions, full Proposition 1.4 and its complete Section 6.3 proof, including \(6.44\)–\(6.58\). The published proposition is imported with its stated nearest-neighbor four-dimensional hypotheses. Earlier sections on which its proof depends were not all independently re-proved in this batch. The separate full read of Appendix A.2 served the IIC branch, not the proof of RT18.
- **[DCP]** H. Duminil-Copin, C. Panis, *New lower bounds for the (near) critical Ising and \(\varphi^4\) models' two-point functions*, [arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2). Root read the exact model definitions and the full statement and proof of Theorem 1.8, with Remark 1.9. Only its critical bubble divergence in \(d=3,4\) is used here. Its antecedent lower-bound theorem is an established paper input, not a new independently re-proved result of this note.
- **[SD]** Own prior [Gaussian-Poisson scale-density proof](scale-density.md), Sections 2–3 freshly read. RT13–RT16 contain the complete dimensional extension needed here. No earlier numerical checker was rerun.
- **[RS]** This batch, [Spatial domination for the radial model](radial-spatial.md), cited only to distinguish the proposed application and its hypotheses. No RS result is a premise of RT1–RT18.

All external readings above occurred on 2026-10-09 UTC. Exact manuscript identities, author formation and independent-review status are recorded in [the handoff](../msg/row-norm-tilt.md). The proof is analytic; no numerical experiment is presented as a verification of its infinite-volume or critical limits.
