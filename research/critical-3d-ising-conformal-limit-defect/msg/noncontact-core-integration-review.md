# Noncontact and stopping-cost integration review

Research date: 2026-10-08. This note compares the current batch with the [README](../README.md), [status](../output/status.md), and [research direction](research-direction.md). Locations in the initial comparison refer to navigation before this batch was integrated. The [final integration audit](#final-integration-audit) records the current completed pass. No navigation file was edited by this reviewer, and no completed mathematical proof or numerical calculation was rerun.

## Initial scope verdict before integration

The committed noncontact, separator, observation, segment-spectrum, and cylinder-kink statements had consistent scopes in their written theorem and review files. They were recorded at `ea7e4c9`, `70c1d2d`, `908fc26`, `78b8824`, and `d4cdb47`, respectively. At this initial stage, navigation omitted their conclusions and retained two qualifications requiring refinement: the old finite-volume-only stopping-entropy exclusion, and the absence of an entropy consequence from the earlier cylinder affinity bound alone.

The new [stopping-cost synthesis](../work/stopping-core-cost.md) and its articulation and dipole sources were also compared at statement level. Its focused [critical-entropy review](stopping-core-critical-entropy-review.md) passed the source passage and averaged certificate, but explicitly excluded the geometric proof, calibration, and canonical synthesis. Completion of the full canonical and companion-source audit was the final evidence dependency at that stage. The accepted [conditional separator review](core-separator-bound-review.md) concerns a different theorem and could not substitute for it. The subsequent [complete stopping-cost review](stopping-core-cost-review.md), read in full for the final integration pass, closes that dependency for batch `f113aa9`.

Separate read-only checks covered the core/cost interfaces, the geometric cover scope, and all three cylinder/spectral groups. The requirements below concern integration, not additional proof work.

## Noncontact vector and real source

The [symmetry response](symmetric-bundle-response.md), [noncontact theorem](vector-noncontact-response.md), and [separated-source theorem](separated-vector-source-response.md) have complete passed reviews: [symmetry](symmetric-bundle-response-review.md), [spectral and source limit](vector-noncontact-response-review.md), and [nonoverlapping source response](separated-vector-source-response-review.md).

The baseline vector's exact simultaneous sign symmetry kills odd cumulants. The new common-reference absolute third-tensor modulus improves the contact-source logarithmic error to

\[
O_{f,\Lambda}\!\left(a^{2/3}[1+\log(1/a)]^{2/3}\right)
\]

on compact **real** parameter intervals. It supplies no fourth absolute row sum, fourth pressure derivative, or rate for an arbitrarily chosen complex logarithm. The fixed baseline normalization and actual fixed-mesh absolutely summable source Gibbs law remain unchanged.

For the raw vector sum, its exact contact defect \(Q_a\) has subsequential limits

\[
\mathcal E_k(f)=\int_0^\infty k(r)\|f(\cdot+r)-f\|_2^2\,dr,
\qquad
k(r)=\int e^{-rE}\,d\nu_*(E),\quad 0\le k(r)\le A/r^2.
\]

All real vector Schwartz forms converge through the full mesh family **if and only if** \(n^2C(n)\to\kappa\). Their full limit is then the Fourier form with multiplier \(\pi\kappa|\xi|\). Existence of that tail limit and positivity of \(\kappa\) are not proved. Vanishing for any one nonzero test is equivalent to \(n^2C(n)\to0\); it does not imply the still-open second inverse-gap condition \(\sum_n nC(n)<\infty\). The displayed calibration is a spectral example, not an Ising counterexample.

The real contact-subtracted source logarithm tends to \(-\mathcal E_k/2\) along the same subsequence whenever \(t_a\to0\), \(t_a\ne0\), and

\[
|t_a|^{4/3}[1+\log(1/|t_a|)]^{2/3}=o(a).
\]

If \(\mathcal E_k\) is nonzero, the exponential of that limiting real logarithm is not a moment generating functional of an ordinary random distribution. Separated reflected positivity does not change that sign constraint. The elementary displacement random-field obstruction therefore remains in force.

For nonoverlapping Schwartz profiles, with absolute envelopes \(F,G\) satisfying \(FG=0\), the actual mixed source logarithm is \(O(\varepsilon_a^2)\) whenever \(\varepsilon_a\log(e/a)\to0\). A positive support gap is unnecessary; closed boundaries may touch. At contact amplitude this is \(O(a)\). The divided mixed interactions have locally uniform subsequential limits on real parameter rectangles, but their bilinearity, uniqueness, sign, nonzero value, and complex compactness are unproved. This larger amplitude window is not identified with the baseline quadratic kernel.

Required navigation updates:

* Extend README line 13 with separate pointers to the symmetry improvement, noncontact criterion, and nonoverlapping-source bound. The existing joint Gaussian law remains a valid earlier result.
* Replace or supersede the current source-error display at status lines 376–382 with the improved real rate. Add the noncontact criterion and source-window restriction after the exact contact subtraction near lines 389–399.
* Retain the ordinary random-field exclusions near status lines 401–414. A contact-subtracted real functional is not a new displacement field or a bulk limit.
* Add a continuation after direction's joint-source section and update its current introduction and final defect frontier. The historical \(O(\sqrt a)\) statement at line 591 may remain as an earlier result if its refinement is explicit.
* Add distinct evidence rows beside status line 931. Do not label subsequential compactness as full-mesh convergence or a positive separated amplitude.

## Conditional separator and cover

The accepted [stopping-core separator](core-separator-bound.md) and its [complete review](core-separator-bound-review.md) replace the sum over every exposed vertex by an enclosing boundary. Conditional on the complete stopping record, an enclosure contains all queried endpoints \(U=V(F)\), and the point bound uses the boundary Green-square sum. The weighted occupation estimate retains either that convolution or the total weight mass; weights are chosen after the record but before the unrevealed vacuum configuration. An infinite right side for a nonnegative infinite-support weight is allowed.

For integer \(L\ge4\), the cover coefficient is

\[
\mathcal H_{2,L}(A)
=\min\sum_j(r_j+1)^2,
\quad a_j\in A,\quad
0\le r_j\le\lfloor L/4\rfloor,\quad L\ge4,
\]

over integer-radius cubes covering \(A\). Overlapping cubes are allowed. Conditional point and excursion bounds have orders \(\mathcal H_{2,L}(A)/L^2\) and \(\mathcal H_{2,L}(A)/L\), respectively. A scale-independent consequence uses

\[
M(A)=\min\{|A|,(\operatorname{diam}_\infty A+1)^2\},
\qquad
\mathbb E[\mathcal D^p\mid\alpha]
\le\frac{(312K_*)^p}{1-p}M(A)^p,
\quad0<p<1.
\]

This is a scale-dependent covering estimate, not electrical capacity, a disjoint-cover theorem, or a universal linear-in-diameter bound. The fixed-record critical passage preserves the original source scale and profiles. Core size and diameter remain uncontrolled; diameter tightness alone does not give the needed coefficient estimate.

Add this refinement beside README line 43 and status lines 882–891, with a new direction continuation after the earlier stopping-core result. Add its review beside status line 935, retaining the disclosed developmental suggestion in that review's provenance. The previous cardinality tail remains valid, but is no longer the only available conditional geometric estimate.

## Critical cost and entropy

The [stopping-cost synthesis](../work/stopping-core-cost.md), whose full review was pending at the initial comparison, defines an optimized weighted separator cost \(\mathfrak C_W(U)\) for the deleted edges. The enclosure must contain **all query endpoints**, and its formula keeps a bounded local term for response edges that meet the enclosure. Its deterministic bounds are

\[
0\le\mathcal M_W(F)\le\mathfrak C_W(V(F))\le m_*|W|.
\]

For a response window at distance at least \(L\) from \(A\), the cost is also bounded by a constant times \(|W|\mathcal H_{2,L}(A)/L^2\), clipped by \(m_*|W|\). This distant-window condition cannot be dropped; near the window the local term remains. The optimized cost is bounded and integrable without a moment assumption on \(|A|\) or \(|F|\). It is not identified with capacity.

At each fixed original source scale \(R\), finite edge window \(W\), and finite cooling parameter \(\tau\), the new likelihood bound is

\[
e^{-2|W|\tau}\le
\frac{d\zeta_\tau}{d\zeta_0}
\le e^{2|W|\tau}.
\]

It passes the cooled record laws in total variation, their genuine record relative entropy, and the bounded local vacuum entropy and deletion-cost averages to the actual critical law. For \(\tau>0\), the resulting endpoint certificate is

\[
\delta_0\ge
\left[
\frac{\log(D_0/D_\tau)+D_{\rm KL}(\zeta_0\Vert\zeta_\tau)}{\tau}
-\mathbb E_{\zeta_0}\mathfrak C_W(V(F))
\right]_+.
\]

All averages and source weights are those of the original critical experiment. The outer-volume bounds are uniform in the record, but no useful uniformity as \(R,|W|,\tau\) grow is supplied. Full-flow entropies remain bounded local exponential-family scalar limits; no global infinite exterior-current law or global full-flow KL is constructed. In particular the earlier finite-volume exact vacuum sampling kernel remains within that scope.

The Hamiltonian-core calibration exhibits a positive-probability actual stopping record for which the separator upper certificate is \(O(n^{-2})\), versus an older volume upper certificate of order \(n^{-1}\). It compares two upper bounds. It proves neither a matching lower bound on the true deletion cost nor typicality of that geometry.

The [articulation source](stopping-articulation-entropy.md) gives a separate **finite-graph** identity when a neutral piece meets the source side at exactly one vertex and all four original source weights lie on the source side. It cancels averaged deletion entropy minus record entropy, even if the stopping query enters the neutral piece. Raw deletion means need not vanish and can depend on query order. Several neutral pieces require no common vertices outside the source side. This is not a general terminal-core substitution, and it does not cover a neutral attachment meeting the source region at two distinct vertices. The induced plaquette calibration excludes a uniform fractional raw-cost discount over query orders, not a spatial potential estimate in the full cubic state.

The [dipole source](stopping-deletion-dipole.md) is also finite-volume and recordwise: each deterministic edge deletion is expressed through an auxiliary two-point response; bridge summands vanish. Its integrated bound counts the **ambient cycle rank destroyed**, not cycles inside the queried edge set. It supplies no endpoint mean bound. The varying-tangent cycle illustration separates those quantities without becoming a critical-cubic counterexample.

Required navigation updates after the full review closes:

* At README line 43, retain the finite-volume vacuum-fiber qualifier, but add the actual fixed-window critical entropy and optimized cost conclusion. A separate linked cost/articulation entry is clearer than attributing every refinement to the older core theorem.
* Status line 901 is directly superseded: replace the broad statement that the entropy expressions have not passed to the critical law with the fixed-\(R,W,\tau\) result and its no-global-flow and no-growing-scale qualifications. Do not extend that replacement to the sampling kernel at lines 880–882.
* Add the new canonical and companion reviews near status line 935. The focused entropy review covers only its assigned source passage; it does not certify the entire cost and articulation synthesis.
* Direction line 599 may retain its historical finite-volume statement with a new continuation. Update the current introduction and bulk frontier at lines 5 and 623.
* At README line 60 and status line 1013, the next estimate may concern the **averaged optimized separator cost or further entropy compensation**, as well as core geometry. Cardinality control is sufficient for some earlier arguments but is not the only remaining route. No positive critically normalized fourth amplitude follows from the bounded certificate alone.

## Growing cylinder observation

The [canonical observation theorem](../work/cylinder-observation-transfer.md) and its [complete review](cylinder-observation-transfer-review.md) give a buffered comparison for actual finite spin observations. If \(D\) has \(k\) vertices and each has a common-specification ball of radius \(b\),

\[
J(\mu_\theta^D,\pi_{\theta,W}^D)
\le24\beta_c k\,m_c(b).
\]

This is the sum of both directed entropies, obtained through Hamming transport and finite energy. For the actual infinite-line softened family, the cylinder susceptibility further gives

\[
J(\mu_s^D,\mu_t^D)
\le24\beta_c k[2m_c(b)+|t-s|\sqrt{\mathcal F_W}],
\qquad \mathcal F_W=O(\log|W|).
\]

The explicit growing sequence has cylinder \(W_{4n}\), buffer \(n\), and observed radius
\(r_n=\lfloor\min\{n^\gamma,m_c(n)^{-1/4}\}\rfloor\), \(0<\gamma<1/2\). For \(|t-s|\le1/n\), its two-sided entropy tends to zero with error bounded by a constant times
\(\sqrt{m_c(n)}+n^{2\gamma-1}\sqrt{\log(2n)}\).
No polynomial lower growth rate for \(r_n\) is asserted, since the magnetization modulus has no adopted power law.

Add a separate pointer near README line 28 and a theorem paragraph after status line 458. Qualify that paragraph's existing “no relative-entropy upper bound” as a limitation of the **polynomial affinity bound alone**, then record the new buffered observation comparison. The finite-cylinder laws still are not growing restrictions of the infinite-width state; this theorem provides an explicit approximation rather than an identification.

Update status line 1023 and direction's latest cylinder continuation/frontier to distinguish the proved small-amplitude growing-set continuity from the unresolved fixed-unit-amplitude or complete-plane question. The theorem supplies no unbuffered entire-cross-section approximation, arbitrary growing-observation unit-shift affinity, or positive infinite-plane overlap. It does not alter the separate finite-segment complete-slab amplitude and entropy windows.

## Actual segment spectrum

The [segment endpoint theorem](../work/segment-spectral-endpoint.md) and its [complete review](segment-spectral-endpoint-review.md) strengthen the actual canonical segment measure \(\nu\), using the already proved moment and consecutive-ratio bounds directly:

\[
\nu([1-\varepsilon,1])\ge c_b\varepsilon^b,
\qquad b=8\beta_c^2K_{\rm IR}^2,\quad0<\varepsilon\le1,
\]

with the stated explicit \(c_b>0\). Its inverse-gap and transfer-energy inverse moments diverge for every \(\alpha\ge b\), including equality. The exponent is a comparison constant, not an identified critical exponent. There is no proved top atom, positive limit of \(H_N\), or sharp asymptotic law.

This is the uncentered segment insertion measure, not the native vector measure \(\rho\) or centered energy measure. The line-changing kernel \(G_N\) uses the extra factor \((1-\lambda)^2\nu\); its existing finite second inverse-gap moment is therefore consistent with the new divergence statement for \(\nu\). No finite-cylinder top atom is passed through a width limit.

Extend the support-only statement at status line 448 with this bound and link it near README lines 21 or 47. Add its review to the spectral evidence group and add a direction continuation. Keep the native vector low-energy and second inverse-gap frontiers unchanged. For clarity, README line 60 and the current frontier should say **the original vector's** infinite-width second inverse-gap endpoint.

## Signed cylinder gap and kink gluing

The [canonical kink theorem](../work/cylinder-kink-response.md) has separate passed [local-affinity](cylinder-local-affinity-review.md), [gap and gluing](cylinder-signed-gap-gluing-review.md), and [canonical synthesis](cylinder-kink-response-review.md) reviews.

At fixed finite free transverse width \(A=|W|\), the physical transfer matrix of a longitudinally constant critically dominated signed field has absolute gap at least
\((\log2)/(2\lceil2K_{\rm IR}A\rceil)\). This includes longitudinally constant signed vertical couplings and controls all full-slice modes, allowing negative non-Perron eigenvalues.

The local-affinity and sharp-kink products have a narrower hypothesis: their vertical matrix is the same **positive critical** matrix for every plateau. Their transverse fields may be arbitrary critically dominated signed patterns. The affinity retains unequal plateau pressures and the exact physical-versus-bond-centered Perron bridge. These results require no transverse reflection symmetry or equality of the two plateau pressures.

The actual product uses the \(S_i=B^{1/2}D_iB^{1/2}\) convention and subtracts each plateau's pressure. With adjacent Perron overlaps at least \(a_*>0\), block errors \(\rho^{N_i}\le a_*^2/8\) give an interaction error at most \(3a_*^{-2}\sum_i\rho^{N_i}\). For bounded local coupling changes, Perron boundary data allow dwell lengths of order \(A\log(A+1)\) for bounded error per block; making the total error small retains its number-of-blocks dependence. Arbitrary nonnegative boundary data use the longer stated \(O(A^2+A\log(k/\epsilon))\) settling scale.

Periodic words must close the actual slice sign fields, not merely return the marked line to its transverse position. Sparse remainder convergence first fixes \(W\), uses the matching right Perron endpoint, and requires summable block errors. Its normalization removes explicit plateau pressures and individual interface costs; it is not an absolute infinite partition ratio.

Add separate links near README lines 21 and 28 and a theorem paragraph after the old cylinder affinity discussion. Add the three reviews near status line 932. In status line 1019, retain the uncontrolled unrestricted growing-width or dense-word question while acknowledging the proved fixed-free-width periodic and sparse kink result. The direction needs a new continuation and a qualified current frontier. No arbitrary dense-kink gluing, infinite-width gap/overlap, generic single-logarithm ribbon tension, or displacement normalization follows.

## Integration boundary

Historical sections may retain their original theorem statements when their new continuation is explicit. Current summaries should not leave the fixed-window critical stopping entropy open, describe the actual segment endpoint only qualitatively, or omit the noncontact and growing-observation results. The new statements must not merge their different measures, amplitude windows, boundary conditions, or limit orders.

The full bulk goal remains unresolved. The missing positive critically normalized fourth amplitude, full bulk-field law and moments, pure-power normalization, and conformal covariance are unchanged. This initial scope audit identified the navigation updates; its requested changes and then-pending stopping-cost review describe the pre-integration stage.

## Final integration audit

**PASS.** The actual updated README, status, and research direction were read, including the complete navigation diff and each corrected passage. The six scientific batches are `ea7e4c9`, `70c1d2d`, `908fc26`, `78b8824`, `d4cdb47`, and `f113aa9`. The complete [stopping-cost review](stopping-core-cost-review.md) was read in full; it covers all 31 canonical equations and all three source proofs and closes the dependency recorded in the historical initial verdict. Its focused critical-entropy review remains separately credited.

The source summaries preserve the two different amplitude windows. The contact-subtracted quadratic limit requires real nonzero \(t_a\to0\) and the stated \(|t_a|^{4/3}[1+\log(1/|t_a|)]^{2/3}=o(a)\) condition. The larger nonoverlap window controls scaled nonlinear interactions without identifying them with the baseline Hessian. The improved Taylor rate remains a real-parameter statement. The negative limiting real logarithm, conditional on a nonzero form, is explicitly separated from an ordinary random-field moment generating functional. Full-mesh existence and a nonzero separated coefficient remain open.

The actual segment endpoint mass and its inverse-moment divergence retain their range \(0<\varepsilon\le1\), \(\alpha\ge b\), and their uncentered segment measure. The original vector measure and the line-changing kernel weighted by \((1-\lambda)^2\) are kept distinct. No finite-cylinder atom is transferred through a width limit, and the original vector's second inverse-gap question is still open.

The geometric summaries retain the complete stopping record, all query endpoints, overlapping capped-radius covers, and the different point and excursion powers. The solid-cube area statement now states its scale condition \(L\ge\max\{4,4r\}\). The optimized cost keeps the local contribution from window edges meeting the enclosure; the area improvement is restricted to suitably distant observations or response windows. The calibration is described as an improvement between upper certificates, without a true-cost lower bound or typicality claim. No capacity, linear-diameter coefficient, or source-scale tightness is inferred.

The fixed-window critical record entropy correctly supersedes the older finite-volume-only exclusion. The identities allow finite \(\tau\ge0\), while certificates dividing by \(\tau\) explicitly require \(\tau>0\). The original \(R\), finite \(W\), and finite parameter are held fixed in this passage. Exact exterior vacuum sampling remains finite-volume, and full-flow entropy terms remain local scalar limits. The finite one-vertex articulation identity and the deterministic dipole refinement retain their separate scopes; the latter's cycle-rank bound is integrated and counts ambient cycles destroyed. The frontier now asks for a useful original-law average of the optimized cost or further entropy compensation.

The cylinder gap is a lower bound for longitudinally constant critically dominated signed couplings. Local affinity and sharp kink products explicitly retain the common positive critical vertical matrix. Dwell lengths are sufficient conditions, with Perron boundaries and the matching right endpoint for the sparse remainder preserved. Plateau pressures, exact interface costs, actual sign-field closing, and fixed-width sparse limits remain explicit. The open infinite-width remainder is not confused with an inability to apply quantitative finite-width estimates at varying widths. The already proved single-pair logarithm-squared tension bound is retained; improving it remains open.

The growing-observation entropy statement preserves its buffer, magnetization-dependent observation radius, and shrinking amplitude difference. Its comparison is through Hamming transport, without a relative-entropy triangle inequality. The earlier polynomial affinity bound alone remains insufficient for those entropy conclusions. No fixed-unit-amplitude, unbuffered full-cross-section, or complete-plane conclusion is added, and the separate finite-segment slab windows remain unchanged.

All requested scope corrections were verified in the written navigation, including the repaired finite-domain annotation. Review provenance and developmental contribution disclosures are retained. No remaining integration correction was identified. The full bulk proposition and its original completion requirements remain unresolved.
