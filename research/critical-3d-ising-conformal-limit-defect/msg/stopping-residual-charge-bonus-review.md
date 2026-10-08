# Residual-charge bonus review

Review date: 2026-10-08. Independent actual-file audit by bulk_bridge/fold_moment_audit. **Complete source and canonical verdict: passed; no unresolved correction.**

The reviewer read [stopping-residual-charge-bonus.md](stopping-residual-charge-bonus.md) in full, including the final complete-cut and original-collar additions, and reconstructed every displayed claim. The final inspected source has SHA-256 f8ac20c9d70a7bd0fd18ce628c5aea0cd1f72a9386e610aef1add3b12f4ce0c1. The full mathematical audit was performed at SHA-256 58647ea9c0e17bb72a9497b8c9ebe7c0e789db42744111a87430edb954ccdf6e; the final version changes only the closing review-status paragraph, which was inspected separately. The subsequent [canonical integration](../work/stopping-residual-charge-bonus.md) was also read in full and independently reconstructed, including all 12 numbered equations. Its final inspected SHA-256 is 782f6f6078b7b957535689e47b4f40970fac4601f3f386f299498fbf6b670b4e.

The accepted clock-positivity, query-response, critical-coupling, and fixed-window limiting interfaces were inspected. The existing \(P,\eta,\Omega,W_R\), source-support separations, and physical-response definition were read directly from [fourth-monotone-response.md](../work/fourth-monotone-response.md). No old proof or numerical scan was rerun. A carriage-return formatting defect in the uniform-angle subscript of (2b) was reported and repaired; the repaired formula was inspected. No mathematical correction was required.

## Charged-star coefficient argument

For nonnegative couplings, the identity
\[
Z^2\operatorname{Cov}(f_q,g_e)
=\tfrac12\mathbb E[(f_q(\theta)-f_q(\phi))
(g_e(\theta)-g_e(\phi))
e^{2\sum_fJ_f(g_f(\theta)+g_f(\phi))}]
\]
has the correct normalization. Every multivariate Taylor coefficient is nonnegative by the accepted finite-group lemma with exactly two minus factors and any number of repeated plus factors. This applies to arbitrary feasible residual \(q\); no four-source restriction or normalized current-event monotonicity is inserted.

After scaling only the full remaining star by \(\lambda\), the covariance numerator is a nonnegative power series in \(\lambda\). Isolation gives \(c(0)=0\). For \(q(v)=2\) and a star edge \(e\), the charges \(2\pm1\) make the average of \(f_qg_e\) zero at \(\lambda=0\); the mean of \(f_q\) is also zero. Thus the constant coefficient of the covariance numerator vanishes, giving the extra factor \(\lambda\). Odd charge needs only the factor one. In both cases
\[
N_e(\lambda)\le\lambda^{h(q(v))-1}N_e(1).
\]

The uniform-reference clock normalizer is the square of the uniform-reference Ising normalizer. Integrating the Ising center spin gives the pointwise comparison \(\cosh B/\cosh(\lambda B)\le\cosh S_v/\cosh(\lambda S_v)\). The first square comes from the two Ising copies, and the second from the covariance denominator \(Z^2\). Consequently the covariance comparison has \(\cosh^4S_v\), exactly as written.

Integrating \(c'(\lambda)\) before taking a logarithm gives the factor \(1/h(q(v))\). Feasibility is used only to divide by \(c(1)>0\). The identity \(t\partial_t=[t/(1-t^2)]\partial_J\), the inequality \(\tfrac12\sinh(2J)\ge J\), and nonnegative character derivatives then give
\[
\delta_q(H;K_v)\ge h(q(v))\operatorname{sech}^4S_v.
\]
Zero couplings cause no singularity: their coefficients vanish in both derivative sums. A nonzero feasible charge cannot be separated from the graph entirely by zero couplings. The interpolation is auxiliary to the proof and does not alter the claimed fixed-window experiment.

Since the remaining cubic degree is at most six, \(S_v\le6\beta_c\le95/48\). The displayed \(\varepsilon_0=\operatorname{sech}^4(95/48)\) follows. Charge conservation separately gives \(\sum_{e\ni v}h(r_e)\ge h(q(v))\); taking its larger floor with the coefficient bound is legitimate because edge responses are individually nonnegative.

## Vacuum cap and star packing

Single-spin conditioning gives \(G_H(v,u)\le\tanh\sum_{e\ni v}J_e\). Substitution into the exact vacuum edge mean gives
\[
a_e(H)\le
\frac{2t_e\tanh(J_v-J_e)}
{1+t_e\tanh(J_v-J_e)}.
\]
Each expression increases in every incident coupling, so replacing them by \(\beta_c\) proves the stated degree cap. Its equivalent formulas, monotonicity, and degree-one zero value all check.

The rational constants are exact:
\[
\mathfrak a_2(1/3)=2/5,\qquad
\mathfrak a_3(95/288)=36100/36673,\qquad
\mathfrak a_4(1/3)=28/17.
\]
Thus the three gaps in (6), including \(573/36673>1/65\), are correct. The use of \(t_c\le\beta_c\le95/288\) preserves the adopted coupling convention.

Every eligible star lies entirely in the original window. The constraints \(\lambda_u+\lambda_v\le1\) therefore prevent double counting of each nonnegative edge response; sharing a neighboring vertex is harmless when no edge is shared. This proves
\[
0\le\mathcal B_W(H,q)\le\delta_q(H;W)\le2|W|.
\]
Replacing the local weight by its charge-and-degree lower bound gives a no-larger packing. Choosing either lattice parity class supplies at least half the sum of local weights. The all-degree weighted-charge bound and the sparse constants \(1/130\) and \(3/17\) follow without an independence assumption. Eligibility confines the optimization to finitely many vertices in \(V(W)\).

## Complete-cut extension

The extension requires the complete remaining boundary \(\mathcal C_U=\partial_HU\), as explicitly stated. At zero scaled cut coupling, an independent global four-state rotation on \(U\) gives \(c(0)=0\) when \(Q_U\ne0\). For \(Q_U=2\), multiplication by a cut character changes that total charge by \(\pm1\), so its covariance numerator again has no constant term.

For the normalizer, the cut-removed zero-field Ising measure is invariant under flipping all spins in \(U\). The interface energy \(B\) changes sign and satisfies \(|B|\le S_U\). Pairing the two configurations gives the average of \(\cosh(\lambda B)\), hence the same normalizer comparison as for one center spin. The coefficient integration and tangent conversion therefore prove
\[
\delta_q(H;\mathcal C_U)\ge
h(Q_U)\operatorname{sech}^4S_U.
\]
This uses symmetry of the cut-removed law, not independent branches. Overlapping cuts can be packed whenever their total weight on each edge is at most one. The alternative charge-conservation floor may be retained as well.

## Prefix certificate and critical passage

The exact bounded martingale identity from the query theorem is used with the same source mixture and fixed window:
\[
\delta(u)=\mathbb E[S_\sigma(u)+\delta_{q_\sigma}(H_\sigma,u;W)].
\]
Inserting the packing lower bounds and then using \(\delta(u)\ge0\) proves (10) and (10a), including the positive parts and their ordering. A bonus is never counted without the signed \(S_\sigma\). Complete charge stopping has zero residual charge and zero bonus.

At each fixed positive prefix, finite edge deletion and finite cooling give local spin limits for the character, its edge covariances, and vacuum edge means. Passing the undivided character inequality first avoids a division by a potentially vanishing finite-volume quantity. The limiting character is positive by the accepted finite-completion and clock-monotonicity argument, so division is then justified.

Only vertices in the fixed finite \(V(W)\) can be eligible. Their remaining neighborhoods and packing constraints stabilize in sufficiently large outer boxes. The finite maximum is continuous in its local weights. Bounded complete-record convergence, \(|S_\sigma|\le2|W|\), and \(\mathcal B_W\le2|W|\) justify the record averages. No query-count moment, simultaneous source-scale limit, or global infinite residual-flow law is needed.

## Original thermal collar

The source uses precisely the previously fixed geometry: \(K_1\subset\operatorname{int}P\), the other three compact supports outside \(P\), all supports at sup-norm distance at least \(10\eta\) from \(\partial P\), and the unchanged midpoint window from \(\Omega=\{\operatorname{dist}_\infty(\cdot,\partial P)<3\eta\}\).

For \(A_0=RP\cap\mathbb Z^3\), every source-1 site lies in \(A_0\). For each other source site, distance to \(RP\) equals distance to its boundary and is at least \(10\eta R\); its graph distance to \(A_0\) is therefore greater than \(K=\lfloor\eta R\rfloor\). Every original endpoint tuple has exactly one physical charge in every \(A_k\), including when the physical supports or \(P\) have several components.

The integer graph distance is one-Lipschitz. An edge in \(B_k=\partial_{\mathbb Z^3}A_k\) joins levels \(k,k+1\), making the cuts pairwise edge-disjoint. At \(k=0\), its segment crosses \(\partial(RP)\), so the midpoint is within \(1/2\) of that boundary. At \(k\ge1\), its level-\(k\) endpoint is outside \(RP\) and at boundary distance at most \(k\). Thus every midpoint is within \(k+1/2\le\eta R+1/2<3\eta R\) for large \(R\). Every cut is inside the original \(W_R\); no enlargement occurs.

All endpoints belong to \(A_{K+1}\), a set of at most \(C_0R^3\) vertices. Its induced cubic graph has at most \(3|A_{K+1}|\) edges. Since there are \(K+1\ge\eta R\) disjoint cuts, at least \(\eta R/2\) have size at most \(C_1R^2\), with \(C_1=6C_0/\eta\). A free outer box containing \(A_{K+1}\) contains every neighbor of every \(A_k\), \(k\le K\), so these are also complete boundaries in that finite graph.

Each selected cut has net charge one and coupling sum at most \(\beta_cC_1R^2\). Its response floor, summed over the edge-disjoint cuts, holds for each endpoint tuple. Multiplying the undivided inequalities by the original nonnegative four-source weights and summing preserves the same normalization. At fixed \(R\), all observables and response insertions are local and finite; free exhaustion passes them before division by the strictly positive critical deficit. This proves
\[
\delta_R(0)\ge
\frac{\eta R}{2}\operatorname{sech}^4(\beta_cC_1R^2)
\ge cR e^{-CR^2}.
\]
The exponential bound uses \(\operatorname{sech}x\ge e^{-x}\) for \(x\ge0\).

The physical response convention was checked directly. Tangent cooling has \(J'_e(0)=-a_c\), while \(\mathcal R_R=-Q_R'\) for the original physical weakening parameter. Hence
\[
\delta_R(0)=a_c\,\mathcal R_R(0)/Q_R(0),
\]
and (10c) correctly divides by \(a_c\). This is an endpoint logarithmic-response floor. It does not transfer the previously proved large mean-value response to the endpoint or establish a surviving fourth amplitude.

## Strict rectangle gain

The calibration uses the same four fixed source sites and unchanged cycle window as the audited two-port example. After the four spokes and first long-arc edge, the remaining graph is a path; all its vacuum edge means vanish. The displayed residual-charge table follows directly from \(q'=q+kd_e\).

The only nonzero charges occur among \(u,a,v\). Their remaining stars lie in the window and are pairwise edge-disjoint, although some stars can meet at a neighboring vertex. The three charge degrees sum to four on every outcome. Since the local weights are then exactly \(h(q)\), taking all nonzero charge centers has packing value four; no larger value is possible because there are no other eligible charges and each packing coefficient is at most one.

The raw prefix mean is \(2p-C_n\), negative under \(nt^4>1\). The improved exact certificate is \(4+2p-C_n>3\) when \(C_n<1\). Subtracting it from the full response gives \(2(n-5)p\ge0\). At fixed \(t_c\), this difference tends to zero and both positive quantities tend to four, proving the ratio claim. The always-present degree-two charge at the far hub also proves the coarser positive certificate when \(C_n<3/17\). No uniform lower probability or typicality is used.

## Scope and review provenance

The supported source results are the all-degree star and complete-cut floors, their edge packings, the same-law adapted-prefix bonus, the unchanged-collar critical endpoint bound, and the exact finite calibration. Residual charges created in a neutral excursion remain compensated by the signed prefix term; the earlier neutral-articulation cancellation is not contradicted.

The independent readers star_coefficient_audit and star_packing_audit separately reconstructed the coefficient/interpolation argument, the complete-cut extension, the vacuum constants, packing, critical passage, and rectangle. A separate narrow collar-geometry read also passed. The coordinating reviewer independently reconstructed these arguments and inspected the original thermal geometry and physical-response convention. These reviews are separate from the investigators who supplied the coefficient method, cap sharpening, and collar construction.

Only this review was written. No script, scan, navigation edit, source retuning, or commit was used.

## Canonical integration audit

The canonical note faithfully retains the complete-cut proof, including nonzero total charge, coefficientwise covariance positivity, the charge-two factor, global-flip normalizer estimate, integration before division, and tangent conversion. Its star specialization, local vacuum cap, finite packing, and adapted-prefix certificate have the same hypotheses and constants as the fully audited source.

The unchanged-collar construction and the physical endpoint conversion were reconstructed from the canonical text. All cuts remain complete and inside the original window, source mixing retains the original coefficients, and the fixed-\(R\) passage precedes division. The explicit endpoint bound remains distinguished from the previous large mean-value response and from a continuum amplitude. The strict rectangle retains the exact packing value four, nonnegative gap from full response, and finite-calibration scope.

The full canonical read was performed at SHA-256 9c6bd9862797864acea006ea83f6f44c4db240b968dce21cb750e71acb219fba. The final version changes only an accidental trailing backslash in the packing display to explicit spacing \(\backslash\mathrm{quad}\); that saved line was inspected separately. No formula changed.

The exact git diff was inspected for the two requested pointer edits: the final paragraph of [stopping-query-response.md](../work/stopping-query-response.md) and the added paragraph after the earlier endpoint limitation in [fourth-monotone-response.md](../work/fourth-monotone-response.md). The former accurately describes a same-window residual bonus while retaining the signed prefix cost; the latter states the weak unconditional endpoint floor and expressly leaves the earlier large mean-value response at its original scope. The diff contains only those two paragraph additions, with no modification of the older proofs.

The combined source, canonical, and pointer audit passes. No further proof rerun or mathematical extension was made.
