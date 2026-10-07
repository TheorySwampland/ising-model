# Audit of the collective response interface

Date: 2026-10-08. Scope: independent comparison of the three peer manuscripts listed below with [smooth-bulk-response.md](../work/smooth-bulk-response.md). Peer files were read only. No numerical checker was rerun and no commit was made by this audit.

## Finding

The peer deletion clock and plane-clearing bridge do not supply the missing lower estimate for the four-distinct-leg term \(A_{\mathcal E}\). Their original source normalization is sound, but their main fourth deficit belongs to a single positive source. Their positive plane loss is a different deletion experiment from the incident-bond thinning in the local note.

Three specific deductions are safe to retain:

* The four-leg dilution certificate permits different edge probabilities, different weakening amplitudes, and a stronger endpoint maximum in its leading term. Its multi-affine form admits deterministic rounding. These are finite quantitative improvements; they do not change the presently proved planar scaling order.
* Complete-component exchange has a mixed-source version that controls the change of a pair's plane-capture observable by the actual four-distinct-leg cumulant, with no substitution of a single-source deficit. Its accepted component law also has an exact total-variation bound.
* The vanishing mark-count certificate extends from the peer's uniform plane marks to every independently sampled random marking pattern on that plane, including nonuniform probabilities and arbitrary dependence among the marks.

The base sparse-bond manuscript expressly qualifies its original CJN Hessian proof as unresolved. Its claim that a separate current repair recovers the constant is a source pointer, not a proof read in this audit. The unqualified factor-two improvement cannot be imported from the displayed CJN argument.

## Source

The following are the current local blobs actually read, including both complete companion reviews.

| File | Git blob |
| --- | --- |
| [Deletion clock](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/deletion-clock-bridge.md) | `7d90327b580c73606c0e26f1eb117a8def5c0706` |
| [Deletion-clock review](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-deletion-clock-bridge.md) | `4c00ed82b57cb98faa34b4aee96f63d3133eb000` |
| [Plane-clearing bridge](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/plane-clearing-bridge.md) | `d3fe4cb5b9c32f29deaf9b3318f73ca80b8f32ef` |
| [Plane-clearing review](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-plane-clearing-bridge.md) | `e9e9cdae5934cfb6a7c1609021fcdd2fb773ec6f` |
| [Sparse-bond response](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/sparse-bond-response.md) | `d560d6a3ea6ec847adf9a8c42180d88468a1023b` |
| [Local four-leg response](../work/smooth-bulk-response.md) | `4572aada6509f7402ae488ee53060e42696040f6` |

This comparison reconstructs the finite interfaces needed below. It does not claim a fresh independent audit of every upstream current, Lee–Yang, or critical contact theorem cited in the peer source chain. In particular the selected-scale contact estimates used below retain the plane manuscript's stated provenance and selected-scale scope.

## Dilution refinement

Keep all conventions of the local four-leg note, including nonnegative weights with pairwise disjoint supports, and write

\[
\mathfrak D=-\kappa(M_1,M_2,M_3,M_4),\qquad
Q_{34,e}=\operatorname{Cov}(M_3M_4,E_e).
\]

For a finite edge window, choose deterministic amplitudes \(0\le a_e\le K_e\) and probabilities \(0\le p_e\le1\), and set

\[
r_{12,e}=\max\{F_1(u)F_2(u),F_1(v)F_2(v)\},
\qquad e=\{u,v\}.
\]

The same pointwise LPS inputs already used in the local proof give

\[
\boxed{
\mathfrak D\ge
2\sum_e p_ea_e r_{12,e}Q_{34,e}
-2\sum_{e\ne f}p_ep_fa_ea_f
             \mathsf P_{12}(e,f)\mathsf Q_{34}(e,f).
}
\tag{CA1}
\]

The edge-pair sum is ordered. The kernels \(\mathsf P_{12}\) and \(\mathsf Q_{34}\) are exactly (10) of the local note; no sharper Hessian estimate has been assumed.

To check the refinement, sample the original \((1,2)\)-sourced component first, then select edges independently with the displayed probabilities. Interpolate only the selected incident couplings by amplitudes \(a_e\). All intermediate couplings remain ferromagnetic. The incidence probability of \(e\) is at least the incidence probability of either endpoint. Contracting the exact one-visit identity therefore gives \(r_{12,e}\), instead of half the sum of the two endpoint products. The nonpositive repeated-edge derivative is still omitted. Each remaining pair of distinct selected edges is present with probability \(p_ep_f\), and the same interpolation integral and pointwise bounds give the second term in (CA1). This proves the inequality with the unchanged original source weights and unchanged original propagators.

With \(a_e=K_e\) and \(p_e=p\), define

\[
A_{\mathcal E}^{\max}
=\sum_eK_e r_{12,e}Q_{34,e}.
\]

Then

\[
A_{\mathcal E}\le A_{\mathcal E}^{\max}\le2A_{\mathcal E},
\qquad
\mathfrak D\ge2pA_{\mathcal E}^{\max}-2p^2B_{\mathcal E}.
\tag{CA2}
\]

The local one-bond section already notes the endpoint-maximum improvement. Formula (CA2) carries it through the collective bound. It is at most a constant-factor gain; the bound remains dependent on a lower estimate for the energy response.

For fixed amplitudes, the right side of (CA1) is multi-affine in the \(p_e\): there is no \(p_e^2\) term. Holding all other coordinates fixed, replace one \(p_e\) by the endpoint \(0\) or \(1\) that maximizes this affine function. Repeating over the finite window produces a deterministic edge subset whose certificate is no smaller. This proves that independent dilution is an analysis device, and that a profile can always be rounded. It does not claim an efficient global optimizer or a positive optimized value at the critical scaling limit.

The source-site contribution in the peer's scalar formula cannot be copied into this statement. When every coupling incident to a removed component is set to zero, its spins become independent isolated spins. Their contribution to \(\langle M_3M_4\rangle\) is \(\sum_{x\in K}w_3(x)w_4(x)=0\) for disjoint supports. The peer's positive term \(2\sum_xw(x)^2F(x)^2\) uses repeated source legs. It is absent from this four-distinct-leg calculation for an exact algebraic reason.

## Mixed component exchange

Here is a finite identity that uses the actual four-leg deficit. It is a direct extension of the peer's accepted component exchange, rather than coefficient extraction from its scalar conclusion.

On a finite free graph \(A\), let

\[
C_{ij}(A)=\langle M_iM_j\rangle_A,
\qquad
\mathfrak D_{1234}(A)=-\kappa_A(M_1,M_2,M_3,M_4).
\]

The source weights are restricted without retuning on every remainder. Assume the original \(C_{12},C_{34}>0\). Let \(Q_{ij,A}\) be the sourced-plus-vacuum component law obtained by selecting ordered endpoints with probability

\[
\frac{w_i(a)w_j(b)G_A(a,b)}{C_{ij}(A)}.
\]

Let \(W_A=Z_A^2\) be the double-vacuum current partition function. Complete-component factorization gives an intrinsic nonnegative activity \(b_{ij}(K)\) such that

\[
Q_{ij,A}(K)
=\frac{b_{ij}(K)W_{A\setminus K}}{C_{ij}(A)W_A}.
\tag{CA3}
\]

Every current multiplicity and both original source labels are retained. The accepted joint law satisfies

\[
\begin{aligned}
&Q_{12,A}(K)\frac{C_{34}(A\setminus K)}{C_{34}(A)}
                 Q_{34,A\setminus K}(L)\\
&\quad=
\mathbf1_{\{K\cap L=\varnothing\}}
\frac{b_{12}(K)b_{34}(L)W_{A\setminus(K\cup L)}}
     {C_{12}(A)C_{34}(A)W_A}.
\end{aligned}
\tag{CA4}
\]

Swapping the two components and their source-pair labels preserves this expression. A zero covariance in a remainder contributes zero accepted mass, without defining its divided component law.

Fix a component test \(0\le g(K)\le1\), independent of the ambient remainder, and put

\[
H_{12}(A)=C_{12}(A)E_{Q_{12,A}}g(K).
\]

Summing (CA4) against \(g(K)\) gives

\[
\boxed{
H_{12}(A)-E_{Q_{34,A}}H_{12}(A\setminus L)
=\frac{C_{12}(A)}{C_{34}(A)}
 E_{Q_{12,A}}\!\left[
  \big(C_{34}(A)-C_{34}(A\setminus K)\big)g(K)
 \right].
}
\tag{CA5}
\]

GKS makes the integrand nonnegative. The ordinary four-point deletion identity, with the four source weights contracted separately, is

\[
\mathfrak D_{1234}(A)
=2C_{12}(A)E_{Q_{12,A}}
       [C_{34}(A)-C_{34}(A\setminus K)].
\tag{CA6}
\]

Consequently

\[
\boxed{
0\le H_{12}(A)-E_{Q_{34,A}}H_{12}(A\setminus L)
\le\frac{\mathfrak D_{1234}(A)}{2C_{34}(A)}.
}
\tag{CA7}
\]

For a fixed mark set \(B\), take \(g(K)=\mathbf1_{K\cap B\ne\varnothing}\). The same vacuum/source commutation as PB7, with \(C_{12}\) in place of \(V\), identifies

\[
H_{12}(A)
=C_{12}(A)-E^{0,0}_{A,B}C_{12}(A\setminus S_B).
\tag{CA8}
\]

The remaining vacuum clearing is performed on the actual remainder, with the same original marks intersected with that remainder. Independent random marks can be averaged only after this fixed-mark identity. Thus (CA7) genuinely compares plane-capture response before and after a \((3,4)\)-source deletion.

There is also a law-level formulation. Put

\[
d=\frac{\mathfrak D_{1234}(A)}{2C_{12}(A)C_{34}(A)},
\qquad
X(K)=\frac{C_{34}(A\setminus K)}{C_{34}(A)}\in[0,1],
\]

and define the subprobability

\[
\rho(g)=E_{Q_{34,A}}\!\left[
\frac{C_{12}(A\setminus L)}{C_{12}(A)}
 E_{Q_{12,A\setminus L}}g(K)\right]
=E_{Q_{12,A}}[X(K)g(K)].
\tag{CA9}
\]

Equations (CA6) and (CA9) give \(\rho(1)=1-d\), and for \(0\le g\le1\),

\[
0\le E_{Q_{12,A}}g-\rho(g)\le d.
\tag{CA10}
\]

When \(d<1\), the normalized accepted law obeys

\[
\left\|\frac{\rho}{1-d}-Q_{12,A}\right\|_{\rm TV}
=\frac{E|X-(1-d)|}{2(1-d)}\le d.
\tag{CA11}
\]

Indeed \(0\le X\le1\) with mean \(q=1-d\) implies \(E|X-q|\le2q(1-q)\). At \(d=1\) the subprobability is zero and no conditioned law is introduced. These formulas retain the acceptance factor; they make no claim for an unweighted freshly normalized remainder experiment.

This transfer supplies no lower bound by itself. A successive \(Q_{34}\) history may extinguish source pair \((3,4)\) while leaving \(H_{12}\) nonzero. Therefore the scalar full-lifetime identity PB17 cannot be transplanted by declaring the mixed terminal observable zero. The identities above are finite-graph results. An actual infinite-current plane interpretation also requires the complete-component limit and finiteness input retained by the peer plane theorem; the local note's passage using only finitely many spin moments does not automatically cover that additional observable.

## General mark-count obstruction

The following elementary argument extends PB36 without another contact estimate. Let \(K\sim Q_w\) and let \(B\subseteq\Pi\) be any random finite mark set independent of \(K\). The marks inside \(B\) may be arbitrarily dependent. Define

\[
\pi_z=P(z\in B),\quad
k=E|B|=\sum_{z\in\Pi}\pi_z,\quad
p=P(K\cap B\ne\varnothing),\quad
q_* =\max_{z\in\Pi}Q_w(z\in K).
\]

The averaged test \(g(K)=P_B(K\cap B\ne\varnothing)\) has disjoint-component packing budget \(k\). For fixed disjoint components and fixed marks, at most \(|B|\) components can contain a mark; then average over \(B\). Independence of \(B\) and \(K\), followed by the union bound, gives

\[
p\le\sum_z\pi_zQ_w(z\in K)\le kq_*,\qquad p\le1.
\]

Hence, for \(k>0\),

\[
\boxed{
\frac{p^2}{4k}\le\frac{q_*}{4}.
}
\tag{CA12}
\]

The left side is exactly the counting certificate in PB2. If \(k=0\), it is defined to be zero. Thus altering the marking law cannot evade the largest one-site visit probability while the argument uses expected mark cardinality as its packing budget. This algebraic ceiling is sharp on finite graphs: for \(n\) independent fair spins with a flat source, \(K\) is a uniformly chosen singleton; marking every vertex gives \(p=1\), \(k=n\), and \(q_*=1/n\), with equality in (CA12). This is the peer's finite calibration, not a critical cubic counterexample.

For the plane manuscript's selected-scale two-block source,

\[
Q_w(z\in K)=\frac{F_R(z)^2}{V_R},\qquad
F_R(z)\le CR^3h_R,\qquad V_R\ge cR^6h_R,
\]

uniformly on \(\Pi_R\). Its stated comparison \(h_R\asymp\chi_R/R^3\) therefore gives \(q_*\le C\chi_R/R^3\). For the same manuscript's full Gaussian source, its bounds \(F_R(z)\le C\chi_R\) and \(V_R\ge cR^3\chi_R\) give the identical conclusion. Consequently

\[
\boxed{
\sup_{\substack{\text{laws of }B\subseteq\Pi_R\\B\text{ independent of }K}}
\frac{P(K\cap B\ne\varnothing)^2}{4E|B|}
\le C\frac{\chi_R}{R^3}\le\frac{C'}R\longrightarrow0.
}
\tag{CA13}
\]

The final step uses the actual infrared susceptibility upper bound retained by the peer. This is an upper bound for the output of the counting method, not an upper bound for the actual fourth deficit. It excludes nonuniform mark tuning and correlated independent marking as a way to rescue that specific conversion. It does not rule out a different component functional with a smaller proven packing capacity.

## Normalization boundary

The matrix clock has genuine content beyond the local dilution formula: its positive conditional matrix compensator, original-normalized full-lifetime Hilbert–Schmidt control, and linear localized heat certificate. Its proofs correctly keep \(\mathsf D\), \(\psi\), and the original variance fixed. Individual realized covariance jumps are not assumed positive semidefinite. The clock may consist of many small jumps; a positive total plane-capture fraction does not force a macroscopic jump or a bounded deletion horizon.

Its fourth deficit is \(-\kappa_4(M_w)\). Setting \(w=\sum_i t_iw_i\) includes the desired four-distinct-leg cumulant among many nonnegative coefficients of a quartic polynomial. A lower bound for the polynomial does not give a lower bound for any selected coefficient. In particular the \(t_1t_2t_3t_4\) coefficient cannot be extracted from an inequality by formal differentiation. The same caution applies to positivity of the clock's single-source matrix: no mixed matrix positivity is adopted by polarization. Formula (CA5) is a direct component identity and avoids both inferences.

The local A-versus-B estimate and the peer sparse-bond construction are largely the same dilution mechanism: original source-plus-vacuum component, independent incident-edge selection, expansion about the original coupling, omission of the nonpositive same-edge term, and a quadratic propagator remainder. The peer's operator-norm compression of the overlap bubble is a convenient compression of such a remainder; it does not create a missing lower response estimate. Its original Hessian constant uses the expressly qualified CJN proof, whereas (CA1) uses only the already retained LPS inputs.

The preserved research gain is therefore the exact mixed exchange (CA5)–(CA11), the modest dilution refinement (CA1)–(CA2), and the stronger obstruction (CA12)–(CA13). None supplies an unconditional positive critical-scale value of the collective response relative to its interaction error.

## Review

An independent child audit read the complete plane bridge, its complete review, and the local four-leg note. It separately reconstructed the mixed activity cancellation and the arbitrary-mark bound, and checked the selected-scale endpoint estimates needed for (CA13). A targeted review of this draft also passed the dilution constants and endpoint maximum in (CA1)–(CA2), and the accepted-law normalization and total-variation estimate in (CA9)–(CA11). No correction was required. No upstream finite checker was rerun: these deductions are algebraic, and no new numerical claim is made. The parent comparison retains responsibility for the source qualification on the sparse-bond argument.
