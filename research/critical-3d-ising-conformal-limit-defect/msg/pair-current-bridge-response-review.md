# Independent review of the ordinary-leg current bridge identity

Research date: 2026-10-08. Verdict: **PASS** for the complete saved manuscript [Ordinary leg response as a current support-bridge count](pair-current-bridge-response.md), equations (1)--(18) and (15a)--(15f), including every proof paragraph and the stated limitation. The audited source SHA-256 is `c3bc40b34629cc857c27553d88faf7ff37f93677dc2d5eac5a61cbd041efdfb8`.

The compact-contact reviewer did not participate in the development of this current identity, its finite-cooling density, or its complete-record argument, and first read this manuscript after the final source was frozen. The review independently reconstructed the new proof from that actual saved file. The reviewer's authorship of the separate finite cube calibration is not a contribution to the present current proof. The source's author-side readers and the bulk-bridge lead's contributions remain development checks, as its footer states.

The accepted critical current-law and reflected-screen inputs were read at their stated scope. Their earlier theorems were not reproved, and no verifier, numerical scan, canonical file, shared navigation, or commit was changed. This review creates only the present review file.

## Finite identity

The convention in (1) is the usual current partition sum, with repeated source labels canceled modulo two. Deleting the physical edge \(e\), then summing its even and odd multiplicities, gives the two factors \(\cosh J_e\) in (4), and precisely

\[
G_J(a,b)=\frac{g+th}{1+t\gamma},\qquad
\partial_{J_e}\log G_J(a,b)
=\frac{(1-t^2)(h-g\gamma)}{(g+th)(1+t\gamma)}.
\]

All deleted-background correlations are fixed in this differentiation. The numerator \(g\) may be zero when deleting \(e\) disconnects the sources. The assumed positive full correlation still makes the displayed denominator positive. No division by a deleted-source correlation occurs.

For switching in the deleted graph, the total source set is \(A\mathbin\triangle E_e\). Admissibility of the switched pair \(E_e=\{u,v\}\) means exactly that \(u,v\) lie in the same union component. Thus its connected mass is \(\mathfrak Z_A^0\mathfrak Z_{E_e}^0=(\mathfrak Z_\varnothing^0)^2g\gamma\); subtracting from the full mass \((\mathfrak Z_\varnothing^0)^2h\) gives (7). This is the required vacuum subtraction. For four distinct vertices the two remaining partitions are the two crossed partitions. The mod-two formulation also covers a probe incident to a source or equal to \(ab\). For \(a=b\), \(g=1,h=\gamma\), so the disconnected mass is zero, consistently with the empty bridge event.

The physical-edge bridge characterization in (8)--(9) is correct in both directions. If removing the whole edge disconnects \(a,b\), the component of \(a\) has that edge as its only occupied crossing edge. Its first-current source parity is odd and its second-current source parity is even. Therefore the first multiplicity is odd positive and the second is arbitrary even. Conversely, under the disconnected event of (7), each of the two endpoint components contains one endpoint of \(e\); even parity for \(A\mathbin\triangle E_e\) forces each to contain exactly one of the two original sources. Adding the odd first-current multiplicity reconnects them through \(e\), and removal disconnects them again.

The second-current multiplicity may be positive. Its entire sum is \(\cosh J_e\), while the first-current odd sum is \(\sinh J_e\). Dividing their product times (7) by the complete normalizer in (4) gives exactly (10), and comparison with the derivative gives

\[
\partial_{J_e}\log G_J(a,b)
=\frac{1-t_e^2}{t_e}\,
\mathbb P_J^{A,\varnothing}(\mathcal B_e(a,b)).
\]

Thus (11) concerns support pivotality after removing every copy of the physical edge. Replacing this by removal of one current unit, or suppressing the positive even vacuum multiplicities, would not give the audited identity.

## Coordinate and original weight

The tangent coefficient is \(a(s)=t/(1-t^2)=\tfrac12\sinh(2(\beta_c-s))\). Multiplication of (11) by \(-\partial_uJ_e=a(s)\) cancels its reciprocal exactly, giving (12). Physical cooling has \(-\partial_sJ_e=1\), so the factor in (13) is correctly \(a(s)^{-1}\).

The source weights in (14) are the original probability weights \(\rho_{1,R}(a)\rho_{j,R}(b)\), without a factor \(G(a,b)\). Each pair has its own normalized current law. In the original fourfold source average, the other two normalized weights sum to one. Reading the definition of \(\Lambda_{R,e}\) in the charged-leg theorem therefore verifies the coefficient and the unchanged weights in (16): \(a_c\sum_e\Lambda_{R,e}=\sum_j\mathcal N_R^{(j)}(0)\).

The local spin expression (15) is the exact derivative of a pair correlation divided by that correlation. At fixed scale, the finite-window spin tilt gives convergence and differentiability, as in the accepted thermal-path result. A fixed finite connecting path with couplings at least \(\beta_c/2\) gives a strictly positive lower pair correlation on the compact parameter interval. Thus passing (15) does not differentiate an uncontrolled growing-volume limit or divide by a vanishing fixed-scale normalizer.

## Actual current law

The cited peer manuscript's (IHR6)--(IHR12) supplies the actual homogeneous critical laws for every fixed finite even source set, finite-edge convergence, and almost-sure finiteness of every component of two independent such currents. Its mixed free/plus ADS input is first specialized through critical spin uniqueness; the source extension uses a finite path-parity involution with a uniformly integrable density. The review accepts that theorem at this fixed-source scope. It does not import bounds uniform over changing source sets, and it does not assert the critical nonpercolation theorem as a new result of the present manuscript. The finite parity weights and fixed conditional count kernels, or the accepted finite-path density argument with truncation, provide the required finite-edge total-variation interface. Equations (IHR13)--(IHR15) give the related complete-component framework.

For (15a), \(W_R\) is finite before exhaustion and every count in it is finite. The finite product \(L_J\) is strictly positive and at most one because \(J_e/\beta_c\in[1/2,1]\). Its expectation is therefore strictly positive. The identical finite-box density follows directly from the ratio of current weights. Since \(L_J\) factors by current color and the baseline pair is independent, its normalizer factors and the tilted pair remains independent.

To check (15b), apply the accepted critical convergence on \(F\cup W_R\). A bounded density contracts the discrepancy of the unnormalized finite measures. Their masses converge to the positive limiting mass, so normalization preserves total-variation convergence. This identifies (15a) with the actual cooled free-exhaustion current pair. Absolute continuity preserves finiteness of all components and the local source parities. The finite component containing \(a\) must then contain \(b\) when the sources are distinct. The coincident-label convention retains the physical root without changing a parity source set.

The complete record used in (15c) specifies a finite connected vertex set, both exact internal count arrays, and zero counts on every boundary-crossing edge. For each fixed record those conditions use finitely many edges and certify the full component; remote exploration is unnecessary. The record space is countable even though the multiplicities have no fixed upper bound. Finite-edge convergence consequently gives convergence of every atom. Both finite and limiting record laws have total mass one, with the latter fact supplied by the accepted finiteness theorem and its finite-cooling absolute-continuity consequence. Dominating \(\min\{p_\Lambda(r),p(r)\}\) by \(p(r)\) gives the stated countable-space total-variation convergence. This proves a stronger assertion than convergence of component vertex sets alone, without inferring it from that weaker assertion.

The bridge event is determined by this complete root record. An edge outside the root component cannot be pivotal for \(a,b\); for an internal edge, the recorded support determines the result of removal. The bound \(0\le N_{W_R}\le|W_R|\) then permits passage of its expectation. Together with (15), this proves (15d) for the actual infinite-current event, not merely for a limiting sequence of finite bridge probabilities. All sources, the finite window, and the parameter are fixed during this passage. No uniform cooled density normalizer or cooled component tail is used.

## Critical record error

For a complete record \(\varpi\) on \(C\), both outside currents are sourceless because the original pair lies in \(C\). Direct factorization gives

\[
p_N(\varpi)=
\frac{w_C(\varpi)}{G_{\Lambda_N}(a,b)}
\left[\frac{\mathfrak Z_\varnothing(\Lambda_N\setminus C)}
{\mathfrak Z_\varnothing(\Lambda_N)}\right]^2.
\]

The intrinsic factor includes the two exact internal arrays and all their factorials. Boundary counts are zero and contribute one. The current partition convention equals the spin partition divided by \(2^{|V|}\), so isolating the deleted spins produces no extra factor \(2^{|C|}\). This normalization is necessary for the stated atom comparison and is handled correctly.

On a common vertex set, increase the additional exterior couplings from zero. The logarithmic derivative of the displayed partition ratio is the deleted-graph edge correlation minus the original-graph correlation, hence is nonpositive by GKS. If the edge meets \(C\), the numerator derivative is zero. Thus \(r_N(C)\ge r_\infty(C)\). The latter limit is also obtained from the bounded local spin observable deleting every interaction incident to \(C\), with \(C\) fixed. Since \(G_{\Lambda_N}(a,b)\le G_c(a,b)\), each record contained in \(\Lambda_N\) satisfies \(p_N(\varpi)\ge p_\infty(\varpi)\); all other finite-box record probabilities are zero. Both laws have mass one. Their excess mass inside the box equals the limiting mass outside, giving the exact total-variation identity (15e) with the stated supremum-over-events convention.

The accepted pair reflected screen is used only for the pair-plus-vacuum source component. Fix \(R,L\), apply it in a larger outer box, and then pass that box to infinity by complete-record convergence and local spin convergence. For \(L\ge2C_0R+1\), each reflected displacement has norm at least \(L\), so its six terms give \(12K_{\rm IR}/[L G_c(a,b)]\). Only after this outer limit is the critical lower bound \(G_c(a,b)\ge cR^{-2}\) inserted. This proves the first line of (15f), with no finite-boundary lower-bound assumption.

For the second line, the oscillation of the bridge count is at most \(|W_R|\le CR^3\). Multiplying (15e) by this oscillation gives \(CR^5/L\). The three original pair averages have total weight three, absorbed in the constant, proving the final line. These estimates concern the homogeneous critical endpoint. They do not imply tightness on radius \(R\), a matching cooled-path rate, or a lower bound for the bridge count itself.

## Integral and limitation

At fixed \(R\), the interval \([0,\tau_R]\) is compact and the bridge count is bounded by the fixed finite number \(|W_R|\). Thus either direct integration of the limiting derivative or dominated convergence from finite boxes proves (17), with the source sums unchanged.

The thermal collar was built from a neighborhood of source 1 disjoint from all three outer supports. Its deterministic crossing argument, the local balls, and their cooled boundary edges therefore apply to each \(j=2,3,4\). The accepted staircase condition gives the existing upper bound \(G_{J(s_R)}(a,b)\le CR^{-8}\), while the critical bound is \(G_c(a,b)\ge cR^{-2}\). Their logarithmic ratio is at least \(6\log R-C\), and summing the three unit-mass averages gives \(18\log R-C\). Equation (18) is correctly credited as a reformulation of that existing mass loss, not as a new endpoint estimate.

The cycle example has the required current parities: multiplicity one along one arc gives the two sources, and multiplicity two along the complementary arc is sourceless. Its union support is the full cycle and has no pivotal physical edge. It therefore correctly disproves the deterministic implication from a source-path crossing to a support bridge. The manuscript does not promote this finite example to an averaged critical counterexample.

The resulting statement is an exact mechanism identity for the original critical ordinary-leg sum, with actual infinite-current meaning and a quantitative critical outer-box approximation. No polynomial critical-endpoint lower bound, positive continuum fourth amplitude, or transport of the integrated loss to \(u=0\) is claimed or proved.

## Dependency snapshot

The following hashes identify the files used to check dependency scope; they do not claim a new full proof audit of these earlier results.

| Dependency | Read scope | SHA-256 |
| --- | --- | --- |
| [Full-plane Hilbert reconstruction](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/full-plane-hilbert-reconstruction.md) | Section 2 and the complete-component passage (IHR13)--(IHR15) in section 3 | `ff5d1f92f64200457b0783b7a55af4c90febec2d8f80ce6265eec86fa08d6f04` |
| [Collision-component escape](../work/collision-component-escape.md) | Accepted pair screen (6), its critical convention, and the distinction between component-set and complete-count laws | `e99cef713f78d2781752f0d440bc3dba3b6b25cc073496f9566e128b9f180952` |
| [Charged-leg response](../work/parity-charged-leg-response.md) | Original normalized weights, definition of the ordinary-leg sum, and the unchanged tangent coordinate | `ad1a03c5e6c63323c1791c46914069fe0a33edc2042c75987116c6a0c7e1a64e` |
| [Fourth monotone response](../work/fourth-monotone-response.md) | Fixed collar, accepted ball barrier, prescribed staircase, and finite-window spin tilt | `524db287a39e4defd2230428c02791981f960732d94ba5408464937a4cdb0f82` |

No correction to the frozen source is required by this review.

## Canonical transfer metadata

The complete original review above is unchanged. Its source hash identifies the proof-review freeze; the source subsequently changed only its review-status footer and canonical backlink. The final source SHA-256 is `6d9c94384ede7f6ceb781190af68db11b437a2abeaa340234b42e805ccc8a924`.

The complete current proof is retained in [Ordinary-leg current bridge count and cooling transport](../work/pair-current-bridge-response.md), with equation namespace CB, destination-relative links, and updated review provenance. The canonical SHA-256 is `410e3aad2d0c13bf56f33a86a0dfb67cf8c56dfe7a436b802c8bcafbc82ecd8d`. The [separate transfer audit](pair-current-bridge-integration-review.md) checks full source correspondence and the exact single endpoint pointer. Its reviewer authored the current component and independently reviewed the cube component; this transfer audit is not a new nonparticipating proof review.
