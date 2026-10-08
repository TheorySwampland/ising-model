# Independent review of rung compensation

Review date: 2026-10-08. Status: accepted within the stated scope. No equation, constant, normalization, or scope sentence required correction.

This is a fresh nonparticipant audit of [the frozen proof](cluster-rung-compensation.md), equations (1)–(20), with SHA-256 `8aaa046194d2d6c5052b2f709834a06029694dcf090fda948b245cad2a9aa3ec`. The reviewer did not participate in developing this new theorem. Earlier review of an accepted input does not constitute participation in this derivation. A separate supporting reviewer independently reconstructed the finite response, covariance, single-rung identity, and positive expansion after this written freeze. The author, research lead, coordinator, and development contributors remain contributors rather than independent reviewers.

The audit read the actual linked [cluster-domain proof](../work/colored-cluster-domain-control.md), including its partition comparison and exact signed source decomposition, the complete [sparse-defect proof](../work/sparse-defect-cluster-sum.md), and the complete [nonpercolation and source-law proof](../work/colored-cluster-nonpercolation.md). The source-star step in [the localization proof](../work/current-localization.md) was also inspected. The distinction between a probability bound and a bound on \(c_S\) was checked from the underlying proof, rather than assumed from the sparse theorem's displayed probability statement. No old verifier, numerical experiment, or cluster enumeration was used.

## Exterior normalization

For the original independent replicas,

\[
W_B=e^{-\sum_vB_v}\exp\!\left(-\sum_vB_v\sigma_v\tau_v\right).
\]

Flipping the second replica leaves its free zero-field law invariant and changes the interaction to nonnegative duplex rungs. Because the tilt reads only allocation, it leaves the conditional FK law and conditional cluster-sign averaging intact. Thus the original minus connection can be replaced inside the weighted expectation by \((\sigma_z-\tau_z)(\sigma_w-\tau_w)/4\). After the flip, layer symmetry gives exactly half the sum of the same-layer and cross-layer correlations. This proves (1) with its factor two.

The repeated-root case is included: \(A_{zz}^-=\mathbf1_{\{\eta_z=0\}}\), and the transformed spin square is \((1+\sigma_z\tau_z)/2\). It gives \(H_B(z,z)=1+G_D^{\mathrm{dup},B}((z,1),(z,2))\), as required.

Differentiation acts only on \(W_B\) in the original, untilted expectation and contributes \(-2\eta_v\). Hence (2) has coefficient \(-4\) and the correct nonpositive sign. Ordinary Griffiths monotonicity in the ferromagnetic duplex gives \(H_B\ge H_0=G_D\). Meanwhile \(W_B\le1\) in (1) gives \(\Xi_BH_B\le G_D\). Subtracting \(\Xi_BG_D\) proves both bounds in (3), and its slack is exactly

\[
G_D(z,w)-\Xi_BH_B(z,w)
=2\mathbb E_D[A_{zw}^-(1-W_B)]\ge0.
\]

Thus it is the unnormalized numerator that decreases. No monotonic decrease of the normalized duplex response is assumed.

## Allocation covariance

The free allocation density is proportional to \(Z_{D[A],2J}Z_{D[D\setminus A],2J}\). Its log-supermodularity follows from the actual insertion argument in the companion proof: adding a vertex has an expansion with nonnegative coefficients, and enlarging the existing induced domain increases every old spin correlation by Griffiths inequalities. Complementation preserves log-supermodularity. This establishes the ordinary free allocation FKG property used here.

The conditional minus-connection probability is the doubled-coupling correlation on the induced minus domain, extended by zero if an endpoint is absent. It decreases as the plus allocation grows, including for coincident endpoints. The product \(W_B=\prod_v(1-a_v\eta_v)\) is also decreasing. Consequently

\[
\Xi_B\mathcal R_B=2\operatorname{Cov}_D(F_{zw},W_B)\ge0,
\]

proving (4). The displayed coordinate increment of \(W_B+\sum_va_v\eta_v\) is nonnegative because every factor in the remaining product lies in \([0,1]\). Applying FKG to that increasing function and the decreasing \(F_{zw}\) gives the asserted upper covariance bound, with its minus sign.

The covariance in (5) is at the original coupling. Conditional FK sign averaging, then direct expansion under two independent replicas, gives

\[
\mathbb E_D[A_{zw}^-\eta_v]
=\frac14\left[G_D(z,w)-G_D(z,v)G_D(w,v)\right].
\]

All terms involving an odd spin product vanish, while the two cross-replica terms produce the product of two ordinary correlations. Subtracting \((G_D(z,w)/2)(1/2)\) yields exactly \(-G_D(z,v)G_D(w,v)/4\). Since \(\eta_v\) is allocation-measurable, this is also the covariance with \(F_{zw}\). The calculation remains valid when \(z=w\), \(v=z\), or \(v=w\); repeated spins cancel before taking expectations.

Multiplication by two in (4) makes the kernel coefficient \(a_v/2=p_v\). Combining the two independently valid upper bounds proves (6), without changing the temperature of its kernel or dividing by \(\Xi_B\). For one active rung, \(W_B=1-a_v\eta_v\), so

\[
\Xi_B=1-p_v,\qquad
\Xi_BH_B=(1-p_v)G_D+p_vG_D(z,v)G_D(w,v).
\]

This proves the exact single-rung identity (7) and the claimed sharp coefficient. No association property after the original source-only conditioning is used in this argument.

## Positive expansion

After the replica flip, the rung expansion has the exact one-site coefficients

\[
e^{-B_v}\cosh B_v=1-p_v,
\qquad
e^{-B_v}\sinh B_v=p_v.
\]

They sum to one. The resulting subset weights are therefore precisely those of the independent Bernoulli set \(T\), not an additional unnormalized measure. Replica independence gives the first identity in (8). Inserting the same-layer spin product or the cross-layer spin product gives its two numerator terms with positive signs.

For even \(T\), the cross-layer term vanishes by zero-field symmetry, and subtraction of \(\Xi_BG_D\) leaves

\[
g(T)\left[g(T\triangle\{z\}\triangle\{w\})-g(T)G_D(z,w)\right].
\]

This is the claimed nonnegative product of a spin expectation and a covariance. For odd \(T\), \(g(T)=0\), leaving the product of the two even spin expectations stated in the source. For each slack coefficient, the product of the two spin monomials is \(\sigma_z\sigma_w\); the second Griffiths inequality therefore bounds their product of expectations by \(G_D(z,w)\). Symmetric differences handle every repeated endpoint, including the reduction to a variance when \(z=w\). All assertions following (8) are valid coefficient by coefficient. This auxiliary Bernoulli set is not substituted for the actual source-cluster law.

## Original source average

The accepted cluster identity gives \(p_S:=\mathbb P_G(C_x^+=S)=c_S\Xi_S\) for every \(x\in S\), with \(c_S\) as in (9). It sums every internal FK configuration and is independent of which root inside \(S\) is used. A singleton and an empty exterior are included; exterior correlations extended by zero make the latter case harmless.

Averaging the first two independent marks gives

\[
\nu_{12}(S)
=\frac{p_Sm_1(S)m_2(S)}{q_{12}W_1W_2}
=\frac{2c_S\Xi_Sm_1(S)m_2(S)}{C_{12}}.
\]

This is a probability distribution because the complete first plus cluster is uniquely determined on a successful first-pair event. The condition \(C_{12}C_{34}>0\) ensures that all displayed source normalizers exist, including on a disconnected finite graph. Repeated first marks are retained by the product \(m_1(S)m_2(S)\); they require plus allocation rather than automatic ordinary graph connectivity.

The last two marks remain independent with their original weights under first-pair conditioning. The companion exterior identity gives their cluster-conditioned connection probability as \(H_{B(S)}(z,w)/2\), extended by zero outside \(D\). Averaging the original signed score therefore gives

\[
1-\frac{C_{34}^D+R_{34}^S}{C_{34}},
\]

because the original partner normalizer is \(q_{34}=C_{34}/(2W_3W_4)\). Substitution of \(\nu_{12}\) and multiplication by \(2C_{12}C_{34}\) gives exactly the factor four in (11). All four original profiles and both physical pair normalizers are preserved. Coincidences between the first and last marks are handled by the exterior-zero convention and the same original cluster identity.

Nonnegative weighted summation of (6) bounds \(\Xi_SR_{34}^S\) separately by \((1-\Xi_S)C_{34}^D\) and by \(K_S\). Thus it is bounded by their minimum in (12). Substitution into the negative compensation term of (11) has the correct inequality direction and yields (13). Division by the positive \(2C_{12}C_{34}\) gives (14). These are finite sums; no cancellation between separately undefined infinite sums is involved, and their right sides are not asserted to be positive.

## Sector payment

The selection in (15) is by complete first-cluster sets and is independent of the realized last two marks. This restriction permits averaging those marks with their original, untouched weights. The quantities \(P_{\mathcal A}\) and \(D_{\mathcal A}\) are the actual source probability and signed contribution. In contrast, \(J_{\mathcal A}\) removes \(\Xi_S\) and is a comparison mass, not a probability measure.

Equation (1), summed with the partner weights, gives

\[
0\le\Xi_S(C_{34}^D+R_{34}^S)
\le C_{34}^D\le C_{34}.
\]

The final inequality is ordinary domain monotonicity with nonnegative weights. Inserting these two bounds into the bracket defining \(D_{\mathcal A}\) proves \(P_{\mathcal A}-J_{\mathcal A}\le D_{\mathcal A}\le P_{\mathcal A}\). Since \(0\le\Xi_S\le1\), one also has \(0\le P_{\mathcal A}\le J_{\mathcal A}\), proving every assertion in (16). Negative contributions are controlled by \(J_{\mathcal A}-P_{\mathcal A}\), not declared absent.

The first inequality in (17) follows directly from the retained partition comparison:

\[
\frac{Z_G}{Z_SZ_D}\ge\prod_{e\in\partial_ES}\cosh J_e
\quad\Longrightarrow\quad
c_S\le\psi_G(S)\prod_{e\in\partial_ES}\operatorname{sech}^2J_e.
\]

It is a bound on \(c_S\) itself. It is not inferred by removing \(\Xi_S\) from a probability inequality. Expanding \(m_1(S)m_2(S)\), dividing by the original \(q_{12}\), and applying the root-uniform envelope sum gives \(J_{\mathcal A}\le F/q_{12}\). No source-tuple count appears because the two prior weights sum to one. Equation (18) follows from (16). The factor \(q_{34}\) has not been replaced: it cancels against the same full weighted \(C_{34}\) used in the domain comparison. An arbitrary selection depending on the last two marks does not satisfy this proof, as the source explicitly states.

## Sparse envelope

The sparse theorem is stated using exact cluster probabilities, so its displayed statement alone would not justify the new comparison-mass estimate. Its actual proof supplies the required stronger envelope control. In its notation, the isolated-cluster spanning-tree bound and the full ambient boundary count give directly

\[
b_G(S)
\le\frac12(1-t^2)^6
\left[t(1-t^2)^4\right]^n
(1-t)^{-2c(S)}\tau(S).
\]

This is the same expression summed in that proof, before any use of \(\Xi_S\). Its marked-tree count and scalar estimates therefore bound the root sum of \(b_G(S)\) itself by \(2^{15}\theta^n\), and its tail by \(F_\gamma(L)\). The complete ambient boundary condition, \(\gamma=1/4096\), \(\theta=99/100\), internal FK sum, and induced meaning of \(b(S),c(S)\) are all unchanged. This verifies the exact additional use made of the accepted proof without assuming a probability bound controls \(c_S\).

## Critical passage and scale

At every fixed source scale, apply (18) to the finite-box sparse sector whose domains have their full boundary present. The accepted source-law theorem gives total-variation convergence of the actual marked complete-cluster signed measure. It also makes the source-conditioned boundary-touching probability vanish. The original signed score is uniformly bounded in a sufficiently large box tail, since \(q_{34,\Lambda}\to q_{34,c}>0\). Thus the signed difference between the full sparse sector and its full-boundary part tends to zero. Together with \(q_{12,\Lambda}\to q_{12,c}>0\), this proves the first bound in (19) for the actual whole critical cluster.

This passage uses only convergence of actual probabilities and signed contributions. It neither defines nor requires separate infinite-volume convergence of the unrestricted \(c_S\) or \(K_S\) sums in (13)–(14). First-pair separation at least \(L\) guarantees that every successful complete cluster has \(|S|-1\ge L\).

The exact normalization \(\delta_c=\bar c_c/(4q_{12,c}q_{34,c})\) then gives the relative bound \(4q_{34,c}F_\gamma(L)/\bar c_c\) in (19), with the actual partner normalizer retained. Under the stated union-of-supports diameter condition, the accepted critical lower bound gives \(q_{12,c}\ge cR^{-2}\). With \(L=\lceil\rho R\rceil\), the tail is bounded by a constant times \(\theta^{\rho R}\), proving precisely the improved \(CR^2\theta^{\rho R}\) absolute bound in (20).

The optional \(CR^5\theta^{\rho R}\) relative estimate has the correct extra hypothesis. If every second-pair distance in the original supports is at least \(\rho_{34}R\) in \(\ell^1\), then its maximum-norm distance is at least \(\rho_{34}R/3\). The critical infrared upper bound gives \(q_{34,c}\le C/R\). The source-star floor \(\bar c_c\ge cR^{-6}\), valid for the original four independently averaged profiles including repeated labels, then proves the stated power five. Without that second-pair geometry, the actual \(q_{34,c}\) in (19) is retained; no \(R^{-1}\) estimate is silently used.

## Acceptance scope

The accepted finite theorem controls the positive duplex response after multiplication by its exact boundary normalization, gives the original weighted finite deletion-minus-rung lower comparison, and proves \(|D_{\mathcal A}|\le F/q_{12}\) for the stated partner-independent complete-cluster sectors whose \(c_S\) envelope is paid. Its sparse application improves the absolute signed contribution of the actual whole critical sparse cluster to \(CR^2\theta^{\rho R}\), with relative bound (19) and the separately qualified second-pair-separated power-five consequence.

This is not a positive lower bound on the finite comparison, an unrestricted infinite-volume sum of counterfactual cluster weights or boundary kernels, FKG after source-only conditioning, or a positive macroscopic fourth-deficit result. The volume limit holds with the original finite source profiles fixed and precedes increasing \(R\); no uniform growing-scale exhaustion rate is asserted. Within these limits, the frozen proof has no remaining mathematical issue.

## Canonical correspondence and exact two-pointer audit

Addendum date: 2026-10-08. Status: the complete canonical transfer and both new pointer paragraphs pass without correction. The original independent mathematical review and its accepted source hash above remain unchanged.

The same nonparticipant reviewer read the entire saved [canonical rung proof](../work/cluster-rung-compensation.md), compared all twenty equations and complete arguments with the accepted message proof, inspected the actual source/provenance deltas, and read both pointer paragraphs in their saved files and actual git diffs. A supporting reviewer independently checked both pointers against the canonical rung statements. No source, canonical proof, navigation file, or earlier review was edited; only this addendum was appended. No old verifier was run. The separate positive exploration is outside this correspondence audit.

The audited current SHA-256 values are:

| File | SHA-256 |
| --- | --- |
| [Current rung message source](cluster-rung-compensation.md) | `5faf7cc4831a7d6dd2ee2cfb81a14a9e5523e4a88b801146e1612135fb90cae1` |
| [Canonical rung proof](../work/cluster-rung-compensation.md) | `394fdcb6302baf6e7afa33b0fb474c85fc4fa860b45deb0f1c5c01f5872e4a4f` |
| [Cluster-domain note with new pointer](../work/colored-cluster-domain-control.md) | `50c43c8c80ef531f50ec29cc8a27e338f9376dee4e2de3b9bf873d28c7180f22` |
| [Sparse-defect note with new pointer](../work/sparse-defect-cluster-sum.md) | `4890eee087776cc47965d8cb68152a8cefad099227d3b7b908c83c67a05e7ae1` |

The current message source replaces its request for a future review with the completed-review link and canonical-work backlink. Reversing only that final provenance replacement in memory reproduces the originally accepted source hash `8aaa046194d2d6c5052b2f709834a06029694dcf090fda948b245cad2a9aa3ec`. The canonical proof differs from the current source only through four relative-link adjustments in the mathematical body and the source/review ending. After those link adjustments, its complete body is identical to the accepted proof. All source and canonical local links resolve to the intended files. The developers and their reconstruction checks remain identified as contributors; the completed review is attributed separately.

The full reading confirms the following correspondence.

* Equations (1)–(8) preserve the exact allocation tilt and exterior normalization, decreasing unnormalized numerator, nonnegative normalized response, FKG linear majorant, original-coupling replica covariance, single-rung equality, and positive Bernoulli expansion. Their factors, signs, repeated-mark conventions, and coefficientwise positivity arguments are unchanged.
* Equations (9)–(14) preserve the distinction between \(c_S\) and the actual probability \(c_S\Xi_S\), the complete first-cluster law \(\nu_{12}\), all four source profiles, both physical pair normalizers, the weighted response bound, and the exact finite comparison. The statement that its right side need not be positive and the absence of a claim about separate unrestricted infinite sums remain explicit.
* Equations (15)–(18) preserve the partner-independent complete-cluster selection, the actual probability \(P_{\mathcal A}\), the comparison mass \(J_{\mathcal A}\), and the original signed contribution. The proof retains the envelope inequality for \(c_S\) itself, the averaging of untouched partner weights, and the resulting \(F/q_{12}\) bound. It does not infer a \(c_S\) bound merely from a cluster-probability estimate or permit arbitrary partner-mark-dependent selections.
* Equations (19)–(20) preserve the proof-level sparse envelope payment and passage through actual signed cluster-law convergence at fixed original sources. The moving boundary sector vanishes before \(R\) grows. The absolute bound remains \(CR^2\theta^{\rho R}\), the actual relative bound remains \(4q_{34,c}F_\gamma(L)/\bar c_c\), and the optional \(CR^5\theta^{\rho R}\) consequence still requires the original second pair's additional separation. No unrestricted infinite counterfactual sum or positive macroscopic deficit claim is introduced.

The actual git diff of [the cluster-domain note](../work/colored-cluster-domain-control.md) adds exactly one pointer paragraph and changes no earlier displayed equation. Its pointer correctly applies the new bound to the positive compensation from (5a) after multiplication by the exact boundary normalizer. It mentions both the normalization-loss and ordinary-temperature boundary-kernel estimates, retains the actual cluster probabilities, all original profiles, and both normalizers in the finite averaged comparison, and states that neither positivity of that comparison nor convergence of its unrestricted counterfactual sums is established. These are precisely the conclusions and limitations of the transferred theorem.

The actual git diff of [the sparse-defect note](../work/sparse-defect-cluster-sum.md) likewise adds exactly one paragraph, following the existing later-critical-scope paragraph, without changing any old display. Its explicit partner-independent restriction matches the hypothesis of the rung sector estimate. The same partition envelope gives \(|D_{\gamma,c}|\le F_\gamma(L)/q_{12,c}\), so the absolute critical bound improves to \(CR^2\theta^{\rho R}\) without a new second-pair assumption. The pointer preserves the actual factor \(q_{34,c}\) in the relative bound and states the power-five consequence only when the original second pair also has \(\ell^1\) separation at least \(\rho_{34}R>0\). The unchanged four profiles, both normalizers, fixed-source-first exhaustion, and absence of a positive macroscopic deficit or unrestricted counterfactual-sum limit are all explicit.

The older displayed bounds in those companion notes remain valid historical estimates; the two new paragraphs accurately identify the separately proved refinement. Neither pointer changes the source law, imports source-only FKG, or promotes finite-root total variation to a claim about the global infinite configuration. No mathematical, normalization, link, or scope discrepancy remains in the canonical transfer or these exact two pointers.

## Final metadata check

Check date: 2026-10-08. Status: accepted. The reviewer read the actual final provenance sentence added to each rung message and canonical file. Each occurs exactly once and links to the existing correspondence-and-two-pointer heading in this review. Removing only that sentence in memory recovers the preceding audited message hash `5faf7cc4831a7d6dd2ee2cfb81a14a9e5523e4a88b801146e1612135fb90cae1` and canonical hash `394fdcb6302baf6e7afa33b0fb474c85fc4fa860b45deb0f1c5c01f5872e4a4f`. Every earlier mathematical statement, scope qualification, and link is therefore unchanged. Both companion pointer files retain the hashes recorded in the correspondence addendum.

The final [message source](cluster-rung-compensation.md) has SHA-256 `6150955374d0bd86d08be94890fb93b386146248f4d16389a36bfba10f4c4d2e`; the final [canonical proof](../work/cluster-rung-compensation.md) has SHA-256 `48ed954757796c1f724fa9087135cfe6a1ef9fead9e24c4472aa3b72a8267d73`. This is metadata-only acceptance. All historical review text and the preceding mathematical and exact-pointer acceptance are preserved.
