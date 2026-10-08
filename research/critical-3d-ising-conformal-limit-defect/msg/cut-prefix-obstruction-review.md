# Cut-interpolation and prefix-cancellation review

Review date: 2026-10-08. Independent actual-file audit by bulk_bridge/fold_moment_audit. **Combined source and canonical verdict: passed; no correction required.**

The reviewer read and reconstructed both complete manuscripts: [joint-cut-interpolation-budget.md](joint-cut-interpolation-budget.md), all 15 numbered equations and its one-edge normalization check, and [source-bearing-prefix-cancellation.md](source-bearing-prefix-cancellation.md), all 19 numbered equations and every entry of its sixteen-case joining table.

| Source | Inspected SHA-256 |
| --- | --- |
| joint-cut-interpolation-budget.md | f96b40333f7755552ac9adc933ea71c089abb439e7d94bdf4451c3acc7b3b4fd |
| source-bearing-prefix-cancellation.md | e5aa9c8201896ba23c8ef48127395d6c05eccbf7301e289d89d1770766d1c89d |

The new packet's normalization, geometry, endpoint weights, and scope were checked against the adopted charged-cut, query-response, and residual-packing definitions. Their earlier proofs were not rerun. The subsequent [canonical integration](../work/cut-prefix-obstruction.md) was also read in full and reconstructed, including all 12 numbered equations. Its inspected SHA-256 is 23d3dd704bf10da3b4618a1665f596a9546710af2f957e7abbc69dbbab3c73b8.

## Joint degree and exact certificate

Conservation requires degree at least \(h(Q_i)\) on each complete cut. Because the cuts share no edge, these constraints add to a degree at least \(L\) on their union. The finite residue numerator therefore vanishes to order at least \(L\) when the physical cut couplings are scaled by \(\lambda\), since every changed tangent is \(O(\lambda)\). The vacuum residue normalizer remains positive at zero. Zero-coupling edges simply remove zero-weight configurations and do not invalidate the order argument.

For the aggregate
\[
N(\lambda)=\sum_{e\in C}J_eZ(\lambda)^2
\operatorname{Cov}_{J(\lambda)}(f_q,g_e)
=\tfrac12 Z(\lambda)^2c'(\lambda),
\]
the fixed coefficients \(J_e\) are nonnegative. The accepted finite-group lemma therefore gives a nonnegative Taylor series after the external couplings are held fixed. Analyticity and the character's vanishing order exclude powers below \(L-1\). Thus
\[
N(\lambda)\le\lambda^{L-1}N(1).
\]
Feasibility and \(c(0)=0\) ensure \(N(1)>0\). Integrating \(c'\), before dividing by \(c(1)\), gives exactly the integral \(I_{H,C,L}\) and the physical-dilation certificate in (5)–(6). The partition ratio remains in the integral; it is not silently bounded by one.

At uniform critical coupling on \(C\), tangent response is \(a_c/\beta_c\) times physical dilation response. This verifies \(\varkappa_c\). For the original collar tuples, both \(L\) and the vacuum normalizer integral are independent of the sampled marks, so summing the undivided inequalities uses precisely the original four nonnegative source coefficients.

The normalization in the critical local-tilt formula is correct. The clock normalizer is the square of the uniform-reference Ising normalizer, and its squared ratio is consequently
\[
\left\langle e^{-(1-\lambda)\beta_c\sum_{e\in C}\sigma_e}
\right\rangle_{\beta_c}^{-4}.
\]
For fixed finite \(C\), this positive local expectation is uniformly bounded away from zero over \(\lambda\in[0,1]\), with constants depending on \(C\). This justifies the ratio and integral limits. Fixed-scale source moments and derivatives pass before division by the positive original deficit. No infinite partition function or simultaneous source/volume limit is used.

## Normalization loss and every positive batch

GKS comparison with the isolated edge gives \(G_{J(s)}(e)\ge\tanh(s\beta_c)\). Integrating the derivative of the single-Ising normalizer therefore proves the lower bound in (9) without an independence assertion. Its fourth power is the ratio entering \(I\).

On \([1/2,3/4]\), the weight \(\lambda^{L-1}\) is at least \(2^{-(L-1)}\), the interval length is \(1/4\), and the normalizer ratio is at least \(e^{4d_cn_C}\). Hence
\[
I_{H,C,L}\ge2^{-(L+1)}e^{4d_cn_C},
\qquad
\mathfrak J_H(C,L)\le\varkappa_c2^{L+1}e^{-4d_cn_C}.
\]
The direction is essential: this bounds the value of the lower certificate from above, not the physical response.

The additional collar-area argument is valid for the already fixed geometry. A positive-side cube contained in the existing \(P\) supplies at least \((\ell R/2)^2\) transverse lattice pairs. Each associated full coordinate line meets \(A_0\), hence \(A_i\), and the finite nonempty intersection has a left and a right boundary edge. Different transverse pairs give different edges. This proves \(|B_i|\ge\ell^2R^2/2\), including disconnected or nonconvex collar sets. The required outer boxes contain the relevant boundary neighbors.

For a batch \(A\), edge disjointness gives \(L_A=|A|\) and \(|C_A|\ge b_0R^2|A|\), proving (13). The all-cut batch has \(M\asymp R\) and thus an \(e^{-cR^3}\) ceiling for large \(R\).

The original edge-capacity condition is exactly \(\sum_{A\ni i}\lambda_A\le1\) for each nonempty disjoint cut. Summing these constraints gives \(\sum_A\lambda_A|A|\le M\). With \(0<\rho_R\le1\), the inequality \(\rho_R^{|A|}\le|A|\rho_R\) proves the uniform \(CR e^{-\gamma R^2}\) ceiling, including the optimum over all positive batches. At each fixed scale the family is finite; no growing optimization is interchanged with a limit.

The one-edge guard also checks. For the residual dipole, \(c_q=\tanh J\), \(Z_{\rm clk}=\cosh^2J\), and the covariance is \(\tfrac12\operatorname{sech}^2J\). Thus \(Z^2\operatorname{Cov}=\tfrac12\cosh^2J\) has nonnegative coefficients, whereas removing the displayed factors produces a negative \(J^2\) coefficient. This rejects an automatic reuse of the same coefficient comparison after that normalization change. It does not exclude another representation.

## Fixed-window graph and exact response

The second manuscript's graph is induced for every \(L\ge2\). The two vertical columns are separated by two lattice steps; the lifted plaquette vertices have only their stated plaquette neighbors; the source sites are leaves. The long path has \((L-1)+2+L=2L+1\) edges. Removing the source leaves gives a theta graph between \(u,a\), with both source hubs in the same two-connected block. The fixed window is not separated from source transport by a neutral one-vertex articulation.

With the displayed orientations, divergence gives \(\ell=k-j\) on the three-edge arc and \(r=2-j\) on the baseline. All sixteen pairs are feasible. Summing their weights over \(k\) gives \(A^2,AB,B^2,AB\) for \(j=0,1,2,3\), respectively. These sums verify
\[
\Psi_q=(b_0A+zB)^2,\qquad
\Psi_0=(A+b_0zB)^2.
\]
The source-spoke factor is \(t^4\). Independently, the effective two-hub Ising correlation is \((b_0+gz)/(1+b_0gz)\), and the two-plus-two leaf arrangement gives deficit \(2t^4\) times its square.

Only the plaquette tangents cool. The derivative
\[
-g'(0)=\frac{t(1-t^2)(1+4t^2+t^4)}{(1+t^4)^2}
\]
is positive, and differentiating the exact deficit gives (11) with the displayed positive denominator and factor \(1-b_0^2\). Thus the physical window response is strictly positive at every finite \(L\), but is \(O(z)\). Differentiating the vacuum normalizer separately gives (12), including the factor \(4\mu\). Baseline, source, and long-path couplings remain fixed.

## Legal joining policy and all sixteen cases

The stated vertex priorities are compatible with a single ordering convention across the family. The four source spokes are forced first. Then \(ua\) is queried. If \(k\ne0\), the next query is \(a\to c\), not a second edge at \(u\): the nonzero charge at \(a\) has priority. This detail is essential.

For \(k\ne0,j\ne0\), that second query leaves charge \(-j\) at \(a\); the internal-path priority carries it along the full long path to \(v\), joining the hubs before another core vertex is processed. The prefix degree is \(h(k)+h(k-j)\). In the remaining forest, only \(c\) can be an eligible nonzero charge; the stars at \(u,v\) retain baseline edges outside \(W\). Its exact packing value is \(h(k-j)\). This checks all nine cases with both residues nonzero.

For \(j=0,k\ne0\), the second query balances \(a\), after which the baseline joins the hubs. Odd \(k\) starts that baseline from \(u\); \(k=2\) starts it from \(v\), as required by the vertex order. The remaining nonzero charges are \(k\) at \(u\) and \(-k\) at \(c\), with distinct eligible edges \(ud,cd\). Both prefix degree and packing equal \(2h(k)\). The case \(j=k=0\) has degree and bonus zero.

For \(k=0,j=1,3\), the nonzero baseline joins first. Only \(u\) is eligible afterward, with charge \(-j\), giving \((0,h(j))\). In the exceptional \((j,k)=(2,0)\) case, the initial baseline residues vanish. The given orders query the other three plaquette edges and the long path until the active route joins the hubs and all charges cancel; its entry is \((6,0)\).

These cases reproduce every table entry. For nonzero \(k\), deleting \(ua,ac\) destroys both cycles; for zero \(k\), deleting \(ua,ub\) does so. Every subsequent remainder is therefore a forest. Its vacuum means vanish, making each eligible star weight exactly \(h(q)\), but eligibility still requires its full remaining star to lie in \(W\). The table uses that exact packing, not an unrestricted charge count.

## Same-law cancellation and exact remainder

The \(j=0\) sector has probability \((b_0A/(b_0A+zB))^2=1-O(z)\). Conditional on it, the plaquette has its vacuum residue law, with mean single-edge degree \(\mu\). Therefore the conditional prefix degree and bonus are both \(2\mu\), while the signed cost is \(-2\mu\) minus the stated \(O(z)\) vacuum correction.

The fixed four-edge window uniformly bounds the prefix degree, signed cost, and bonus, irrespective of the long-path query count. The other sectors consequently contribute \(O(z)\). This proves the positive limiting bonus, negative limiting signed cost, and both ratio limits in (17)–(18), with no lower bound on a long-record probability or expected query length.

The missing charged window degree was reconstructed case by case. It is zero on \(j=0\); it is \(h(k-j)\) when \(j,k\ne0\); it is two for \(k=0,j=1,3\); and it is zero on the exceptional row. The two odd-\(j\) rows contribute
\[
2b_0z(2t^3+t^5+2t^7),
\]
and the \(j=2\) row contributes \(2z^2t^4\). Dividing by the charged normalizer gives precisely \(\Delta_L\). Thus
\[
\mathbb E[S_\sigma+\mathcal B_W]=\delta_W-\Delta_L
\]
holds exactly, with \(\Delta_L\ge0\). No sign of the compensated certificate itself is needed for the asserted limits.

## Scope and provenance

The first theorem limits only the specified exact-normalizer, minimum-degree interpolation certificates under positive batching. It neither upper-bounds the actual critical response nor proves optimality of the existing endpoint floor.

The second theorem concerns the displayed legal first-joining policy on finite induced graphs with unchanged positive coupling, source sites, source weights, and four-edge window. Its response remains strictly positive while its residual bonus stays of order one and is canceled by the same-law signed prefix cost. It disproves the stated uniform discount or response-proportional-to-bonus claims. It does not optimize the policy, claim full-lattice typicality, or give a counterexample to the prescribed infinite critical state.

The independent joint_cut_audit reader fully reconstructed the first source. The quartic-response investigator independently read both frozen sources and checked all sixteen prefix cases and the exact missing-degree numerator; that supporting report agrees with the coordinating reviewer's own full reconstruction. The reviewer did not author either new argument.

Only this combined review was written. No script, scan, source retuning, navigation edit, or commit was used.

## Canonical integration audit

The full canonical read confirms the joint-degree argument, exact normalizer integral, tangent factor, fixed-scale local-tilt limit, GKS normalization-loss bound, collar-area lower estimate, and arbitrary positive-batching ceiling. The one-edge guard retains its restricted conclusion about losing coefficient positivity. The canonical consistently distinguishes a ceiling on this family of lower certificates from an upper bound on the actual critical response.

The canonical cancellation construction has the same induced theta graph, fixed sources, fixed plaquette window, coupling, and legal joining policy as the complete source. Its parameter \(n\) denotes the long-path height, giving product \(z=t^{2n+1}\), consistently with the source's height parameter. The normalizers, deficit, strictly positive finite response, and dominant-sector probabilities agree.

The condensed proof of cancellation is sufficient: the \(j=0\) sector has the exact exposed degree and bonus \(2h(k)\), and every remainder on that sector is a forest. Its probability is \(1-O(z)\); the fixed-window bounds control all other sectors by \(O(z)\). This proves every limit in canonical (12) without an omitted sign assumption or query-count moment. The full sixteen-case table and exact nonnegative remainder remain explicitly available in the linked source. No optimized-policy or full-lattice frequency conclusion is introduced.

The exact git diff for [stopping-residual-charge-bonus.md](../work/stopping-residual-charge-bonus.md) was inspected. It contains only the requested closing pointer paragraph. The paragraph accurately restricts the batching statement to minimum-degree, exact-normalizer certificates, describes the displayed joining-policy cancellation, and preserves the exclusions concerning full-lattice response and policy optimization. No older proof was modified.

The combined two-source, canonical, and pointer audit passes without correction.
