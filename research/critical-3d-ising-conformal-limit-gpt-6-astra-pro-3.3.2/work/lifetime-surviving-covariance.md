# The surviving covariance response over a complete deletion lifetime

Research batch 20, 2026-10-07. Unit: Ising 3.3.2. This note combines the independently read actual lifetime clock of 3.3.1 with this unit's published surviving-pair decomposition. The new consequence replaces a first-step response criterion by an event anywhere in the full finite deletion lifetime, while keeping the ORIGINAL source variance. It supplies no positive probability for that event in the critical lattice.

## 1. Exact source and observation

The peer main source is `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/deletion-variance-clock.md`, at `ebb004c0d9f62e2e27cd89c79249941493201241`, Git blob `b9e66583e6289859428f7bdceb3f924339802ef0`. Root read the complete main proof and independently reconstructed its second-moment, supermartingale-maximum and lifetime argument below. Its exact finite checker is not rerun or treated as proof. The own source is `work/true-deletion-horizon.md`, H28–H35, published at `091f624db172fa13f313a83af0057b9e04fabb20`, blob `b3821c8aba4263f28fd7b7e0d9e748d979b0797a`. The ordinary scalar Lee–Yang product is the same primary input already audited in batches 18–19; Newman–Wu, arXiv:1708.08820v3, Proposition 13, gives another explicit formulation.

Work first in a finite free zero-field pair ferromagnet with finite nonnegative couplings and a nonzero nonnegative source w. The source weights are restricted, never retuned. At each actual induced remainder A_j draw the original ordered source pair with weights w_aw_b G_(A_j)(a,b)/V_j, then its independent sourced-plus-vacuum current pair, and delete the full positive-support component K_j of its first marked endpoint. Repeated endpoints remain marked even if their parity cancels. Stop at source extinction, which takes at most the initial number of positive source vertices. Write

\[
V_j=E_{A_j}M_{w,A_j}^2,\quad D_j=-\kappa_{4,A_j}(M_{w,A_j}),
\quad V=V_0>0,\quad \delta=D_0/(2V^2).
\tag{LC1}
\]

For B_j=A_j\setminus K_j define the PURE surviving-pair covariance loss

\[
C_j=\sum_{x,y\in B_j}w_xw_y
       [G_{A_j}(x,y)-G_{B_j}(x,y)]\ge0,
\quad Y_j=C_j/V,
\quad J_j=(V_j-V_{j+1})/V.
\tag{LC2}
\]

The denominator of Y_j is always the original V, not V_j. Ordinary GKS and the exact decomposition of variance loss give

\[
0\le Y_j\le J_j\le1,\qquad \sum_jJ_j=1.
\tag{LC3}
\]

All observations refer to this single actual history. There is no independent augmented-cluster replacement.

## 2. Reconstruct the peer's full-lifetime square-sum bound

The positive component-activity exchange makes D_j a nonnegative supermartingale. The original replica coefficient gives, with \(\Delta_j=V_j-V_{j+1}\) and \(T_j=\kappa_{6,A_j}(M_{w,A_j})\),

\[
E[\Delta_j\mid\mathcal F_j]=D_j/(2V_j),\qquad
E[D_{j+1}\mid\mathcal F_j]
=D_j+6E[\Delta_j^2\mid\mathcal F_j]-T_j/(2V_j).
\tag{LC4}
\]

Zero denominators are assigned zero at extinction. If the paired Lee–Yang parameters of this actual remaining source are r_k, then D_j=12Σr_k² and T_j=240Σr_k³. Thus

\[
T_j\le(10/\sqrt3)D_j^{3/2},\quad
E[\Delta_j^2\mid\mathcal F_j]
\le\frac5{3\sqrt3}\sqrt{D_j}\,
           E[\Delta_j\mid\mathcal F_j].
\tag{LC5}
\]

Put H=max_j D_j over the finite lifetime and c=5/(3√3). Predictability is used before introducing this maximum:

\[
E\sum_jJ_j^2
\le\frac cV E\sum_j\sqrt{D_j}J_j
\le\frac cV E\sqrt H.
\]

The nonnegative-supermartingale maximum satisfies P(H>t²)≤min(1,D_0/t²). Integrating this actual bound gives E√H≤2√D_0. Hence the peer theorem yields

\[
\boxed{E\sum_jJ_j^2\le A\sqrt\delta,
\qquad A=\frac{10\sqrt2}{3\sqrt3}.}
\tag{LC6}
\]

The finite source-count bound makes the stopping horizon deterministic after absorption. There is no lower cutoff on V_j and no bound involving the number of deletions in LC6. The proof is an adoption of the peer's lifetime theorem, not a new clock estimate.

## 3. A pure covariance event is a certificate for the original defect

Let

\[
P_C(\varepsilon)=P\!\left(\max_{j<\tau_{\rm ext}}Y_j
                                      \ge\varepsilon\right),
\qquad 0<\varepsilon<1.
\]

Since max Y_j≤max J_j and (max J_j)²≤ΣJ_j², LC6 proves

\[
\boxed{P_C(\varepsilon)\le
\min\{1,A\sqrt\delta/\varepsilon^2\},\qquad
\delta\ge\frac{27}{200}\varepsilon^4P_C(\varepsilon)^2.}
\tag{LC7}
\]

The second constant is 1/A². It has no raw deletion-count factor, and the event may occur at any step. A response large only compared with V_j would not give this bound.

For the converse direction retain the initial deterministic potential

\[
F_0(x)=\sum_yG_{A_0}(x,y)w_y,\qquad
s_0=\frac{\sum_xw_xF_0(x)^3}{V^2}.
\]

The published exact occupancy and direct-endpoint decomposition give

\[
s_0\le\delta-EY_0\le2s_0.
\tag{LC8}
\]

The maximum of the Y_j's lies in [0,1], so

\[
\delta\le2s_0+E\max_jY_j
\le2s_0+\varepsilon+(1-\varepsilon)P_C(\varepsilon).
\tag{LC9}
\]

Equivalently,

\[
\boxed{P_C(\varepsilon)\ge
\frac{(\delta-2s_0-\varepsilon)_+}{1-\varepsilon}.}
\tag{LC10}
\]

This is not a source-uniform converse without s_0: a single source spin may lose all its variance by deleting its only source and have every C_j=0. The actual dense Gaussian source makes precisely this direct-endpoint error vanish, as proved next. No counterexample to the critical Gaussian family is implied by the single-spin calibration.

## 4. The original Gaussian source and the order of limits

Keep \(w_N(x)=\exp(-|x|^2/(2N^2))\) in the prescribed critical free cubic model. At each fixed real N≥1, first restrict it to an increasing finite support Λ_L; then run the entire genuine deletion lifetime in a containing finite free outer box Λ_M, with M≥L. No finite-current truncation is made. Define

\[
p_N^C(\varepsilon)=\limsup_{L\to\infty}\limsup_{M\to\infty}
P_{N,L,M}\!\left(
\max_{j<\tau_{\rm ext}}\frac{C_j}{V_{N,L,M}}
\ge\varepsilon\right).
\tag{LC11}
\]

The outer-volume limit is taken at each fixed support; only afterward is the Gaussian support cutoff removed. A source cutoff changes the finite lifetime length, but LC7–LC10 are uniform in that length. This limsup definition neither asserts a unique infinite Gaussian deletion history nor replaces the original Gaussian source by a compact profile when N is varied.

The initial V and D converge to their actual critical Gaussian values by free-state finite-moment convergence and the deterministic summable Gaussian tail. Every finite-experiment potential is at most the full critical Gaussian potential F_N. Thus

\[
s_{N,L,M}\le\|F_N\|_\infty^2/V_{N,L,M}.
\]

The already proved positive Fourier Gaussian envelope and susceptibility comparison give

\[
\|F_N\|_\infty\le C\chi_N,\qquad
V_N\ge cN^3\chi_N,\qquad \chi_N\le CN^2.
\]

Consequently LC7 and LC9 pass through exactly the limits in LC11 to give

\[
\boxed{p_N^C(\varepsilon)\le
\min\{1,A\sqrt{\delta_N}/\varepsilon^2\},\qquad
\delta_N\ge\frac{27}{200}\varepsilon^4p_N^C(\varepsilon)^2,}
\tag{LC12}
\]

\[
\boxed{\delta_N\le\eta_N+\varepsilon
             +(1-\varepsilon)p_N^C(\varepsilon),
\qquad \eta_N=C\chi_N/N^3\le C/N.}
\tag{LC13}
\]

The same estimates apply along all sufficiently large real N. The constant η_N is a common deterministic upper bound, not an arbitrary nonmeasurable selection of a history law. The error is absolutely integrable in dN/N.

It follows that, for this fixed Gaussian source family,

\[
\boxed{\delta_N\longrightarrow0
\quad\Longleftrightarrow\quad
p_N^C(\varepsilon)\longrightarrow0
\text{ for every fixed }\varepsilon>0.}
\tag{LC14}
\]

The forward implication is LC12; the reverse follows by first taking limsup_N in LC13 and then letting ε decrease to zero. Ordinary nonnegative-source Lee–Yang compactness and the uniform sixth-moment bound identify δ_N→0 with convergence of X_N=M_(w_N)/√V_N to N(0,1). One may check this directly: in the standardized paired product Σr_k²=δ_N/6 and max r_k≤√(δ_N/6), so its logarithm tends locally uniformly to z²/2; conversely the sixth-moment Wick bound makes the fourth moments uniformly integrable.

Thus the vanishing of every macroscopic ORIGINAL-variance surviving-pair response event throughout the finite-experiment lifetime is equivalent to scalar asymptotic Gaussianity. A positive liminf of one p_N^C(ε) would give a uniform non-Gaussian defect; a positive limsup would give only a subsequential witness. Neither positive probability is proved by this manuscript.

## 5. Exact energy form of the remaining geometric event

The response in LC2 has a finite deterministic coupling interpolation, useful for specifying what a new lower bound would have to estimate. For fixed A,K and B=A\K, keep the couplings inside B unchanged and multiply every coupling with at least one endpoint in K by s∈[0,1]. Denote expectation in this finite zero-field ferromagnet by E_(A,s;K). At s=0 the B marginal is the original free B law. At s=1 it is the A marginal. Direct differentiation gives

\[
C_A(K)=\int_0^1\sum_{e:\,e\cap K\ne\varnothing}J_e
\operatorname{Cov}_{A,s;K}(M_{w,B}^{2},\sigma_e)\,ds\ge0.
\tag{LC15}
\]

Each covariance is nonnegative by GKS and the nonnegative expansion of M_(w,B)². This is an exact finite differentiation identity, not a new choice of deletion measure. K is first sampled under the original Q_(w,A); the formula is then applied to that realized deterministic set. It does not redraw K under the interpolated couplings or average an independent hole into the current experiment.

The new homogeneous-state anisotropic contact/fusion upper bounds and small fixed-Schwartz thermal perturbation theorems cannot be applied as lower bounds to this random, generally irregular, O(1) coupling cut. In particular, positive contact amplitude and nonnegative integrand do not supply a positive macroscopic lower integral. The current unresolved original-model estimate is a positive probability for LC15/V_0≥ε somewhere in the actual history, or another estimate yielding the same positive defect without this route. The fixed-power amplitude, full field law and special conformal obligations also remain open.
