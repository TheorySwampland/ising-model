# Query, junction, and occupation integration review

Research date: 2026-10-08. **Final verdict: PASS.** The actual changes to the [README](../README.md), [status](../output/status.md), and [research direction](research-direction.md) were read against the final theorem statements and their saved reviews. Every scope correction requested during this pass was subsequently verified in the written navigation, including the final common finite-palette hypothesis. No remaining correction was identified.

The reviewed batches are `b973574` (quadratic observation), `e480a78` (functional moderate deviation), `0b4e783` (nonoverlap Hessian), `6141e63` (slab likelihood), `ed8b8b8` (query prefix), `0e0e68d` (canonical junction and relocation), `0e7dff8` (nonlinear prediction), and `ce80518` (mixed-profile odd occupation). All eight have completed source and canonical review coverage. Separate read-only scope checks covered the source/observation/slab group, junction geometry, and current/query/prediction group. This was an integration audit; no completed proof, numerical scan, primary-input proof, or peer exploration was rerun. Only this review file was written by the reviewer.

## Functional source and Hessian

The [functional theorem](../work/vector-moderate-deviation.md) and its [complete review](vector-moderate-deviation-review.md) support the stated full principle for \(\mathsf Z_a/\sqrt{v_a}\), at speed \(v_a\to\infty\), under

\[
av_a\log^2(e/a)\longrightarrow0.
\]

The space is \(\mathcal H_{-3}^2\), with transfer to the strong Schwartz dual. Its good rate is \(\|u\|_2^2/(2\chi_V)\) on the regular distributions represented by \(L^2\) functions, and infinity otherwise. The actual fixed-mesh Schwartz source has microscopic amplitude \(\sqrt{av_a}\); it shifts the rate center to \(\chi_Vf\). The information limits retain the complete source laws, all finite positive Rényi orders, and the common exponent \(\chi_V\|f-g\|_2^2/8\) for affinity and \(1-\operatorname{TV}\). These are moderate deviations of the contact field. No fixed microscopic-amplitude or noncontact-field conclusion is inferred.

The [Hessian theorem](nonoverlap-hessian-response.md) and its [written audit](nonoverlap-hessian-response-review.md) have a different amplitude window:

\[
\varepsilon_a\log(e/a)=o(\sqrt a).
\]

The divided actual mixed logarithm agrees with its baseline covariance in \(C^2\) on every fixed real source rectangle, including touching nonoverlapping Schwartz supports. Its subsequential limit is the corresponding bilinear kernel pairing. The one-positive-pair zero criterion and all-pair convergence criterion do not establish that the actual spectral tail vanishes or converges. The wider \(\varepsilon_a\log(e/a)\to0\) regime still supplies boundedness and compactness only; contact strength is outside the new identification. The one-source contact-subtraction window and its sign obstruction are not enlarged. The review's developmental logarithmic-lemma contribution is disclosed in the evidence table.

## Observation and complete slab

The [quadratic observation theorem](../work/quadratic-cylinder-transfer.md) and its [source/canonical review](quadratic-cylinder-transfer-review.md) preserve the linear boundary term while improving the source-amplitude term:

\[
J(\mu_s^D,\mu_t^D)
\le192\beta_c|D|m_c(r)
+(24\beta_c|D|+4)|t-s|^2\mathcal F_W.
\]

The cylinder buffer, \(\mathcal F_W=O(\log|W|)\), and shrinking amplitude difference remain explicit. At difference at most \(1/n\), the new geometric radius allowance is \(n^\gamma\), \(0<\gamma<1\), or \(n/\log(en)\). The actual observation radius is still capped by \(m_c(n)^{-1/4}\); the summaries do not turn the geometric allowance into a polynomial lower growth rate or a complete-plane unit-shift theorem. The comparison uses transport and Hellinger bounds, not a triangle inequality for relative entropy.

The [boundary-score theorem](../work/slab-boundary-score-entropy.md) and its [complete review](slab-boundary-score-entropy-review.md) instead concern the complete physical slab and critically dominated signed row changes satisfying \(\Omega_h(d)<\infty\). The navigation retains the essential oscillation and absolute log-density bound, the bounded inverse density, both entropy constants, and \(L^\infty\) convergence of truncated observed log densities. It introduces no density between singular complete-configuration laws.

For finite-segment and midpoint-mixed sources, the new reverse and endpoint entropy bound is \(o(N)\) when \(h=o(N)\), uniformly up to unit amplitude. It is not an \(O(\log N)\) bound and does not remove the transported conditional susceptibility or enlarge the earlier vanishing window on its own. The older reflected quadratic-form statement is now explicitly scoped to what that criterion alone proves; the new weighted absolute-summability condition is not declared equivalent to, stronger than, or weaker than it. Sparse bounded slab densities remain compatible with singular full Gibbs laws.

## Physical junction and relative relocation

The [canonical junction theorem](../work/junction-relocation.md) and its [complete consolidation review](junction-relocation-review.md) preserve the same positive vertical coupling \(\beta_c\), critically dominated transverse fields, and a fixed finite transverse difference set. The normalized physical Perron product is identified as an actual midpoint-junction row law. The adjacent sharp rows are its two local tilts. Canonical local convergence of these normalized expectations does not prove that either individual unnormalized overlap stays positive.

The retained observation buffer includes all adjacent interactions. The boundary error is consequently an ordinary local Gibbs comparison; it is not divided by an affinity. The local pressure formula retains its exact signs and the ratio of bond-centered and physical overlaps. The original-spin insertion keeps the correct sharp transfer order rather than assigning physical spins to auxiliary square-root coordinates.

For a fixed finite palette agreeing outside one fixed finite edge set, with the common positive vertical coupling, the general displacement-over-gap estimate controls

\[
\log\mathcal R-\sum_jh_j(\pi_{j-1}-\pi_j).
\]

It is the **pressure-subtracted** logarithm. The final summaries now state that subtraction explicitly. The uncorrected growing example is restricted to the actual straight axis line and its unit translate. An arbitrary simultaneous free-width exhaustion retains its pressure mismatch and the sufficient condition \(Rm_c(r_W)\to0\). Exact finite-cylinder cancellation is restricted to reflection-compatible cylinders for that straight unit-shift pair, not every binary palette.

The compact-excursion statement explicitly keeps \(J\cap(I\cup(I+h))=\varnothing\). Its isolated ratio is one by translation invariance, and its remote inverse-square sum remains summable for an infinite array. This is a finite probe response in an actual infinite background, not an absolute infinite insertion product. Neither an unbounded-ribbon force theorem nor individual continuum kink normalization follows. The two detailed source reviews, [physical junction](canonical-junction-bridge-review.md) and [relocation](kink-reposition-response-review.md), remain separately credited.

## Query prefix and residual charge

The [query theorem](../work/stopping-query-response.md) and its [full source/calibration/canonical audit](stopping-query-entropy-review.md) support the bounded response martingale and source-joining lower certificate. The exposed degree and residual mean use disjoint parts of the same finite window; the martingale's interval has length \(2|W|\). Optional stopping therefore needs no expected query-length bound.

At first joining, the four physical marks are connected and the queried edges meet that joined exposed set, but the residual charge need not vanish. Its nonnegative response stays in the exact identity. The final frontier explicitly denies transferring the completed stopping core's vacuum fiber or thermal-contact transform to this earlier prefix.

The information decomposition retains the initial endpoint-mixture entropy and Fisher term, followed by nonnegative conditional transition contributions. Its budgets are fixed-window record statements, not entropies of an assumed global residual-flow law. The source-bearing cycle calibration distinguishes local positive residual response from a signed immediate query reward. Strictly smaller joining geometry does not automatically lower the true deletion cost or make that reduction typical. The original four profiles remain unchanged.

## Nonlinear boundary prediction

The [prediction theorem](../work/boundary-prediction-deletion.md), its [complete review](boundary-prediction-deletion-review.md), and the [linear-obstruction review](linear-capacity-obstruction-review.md) support the new pathwise cost bound. The prediction comparison is explicitly placed in the positive zero-field ferromagnetic vacuum model. Ding–Song–Sun permits the induced conditional fields to have arbitrary signs; that premise is not a license to use arbitrary signed pair couplings in this comparison.

The covariance of conditional means uses the **complete odd-monomial boundary basis**. The navigation retains its exact Gram formula, each sequential deleted-domain upper bound, and the fixed-set finite-energy passage before optimizing a separator. No projection monotonicity under cooling or growing domains is asserted. Replacing the old Green-product sum by this nonlinear prediction gives a no-larger bounded critical cost and preserves the original-law entropy certificate.

The induced cubic example refutes the coefficient-one singleton-only replacement. The missing cubic boundary component is included by the valid prediction theorem. This does not identify an electrical capacity, exclude every larger prefactor or full-lattice-specific estimate, or bound the improved cost average at the thermal scale. The same deterministic cost can be applied after fixing a source-joining prefix without treating its charged remainder as vacuum.

## Weighted odd occupation

The [mixed-profile theorem](../work/mixed-profile-odd-occupation.md) and its [full transfer/canonical review](mixed-profile-odd-occupation-review.md) retain the exact auxiliary joining probability

\[
q_R=\frac{D_R}{2\mathcal M_{4,R}}.
\]

The adopted peer result is only the finite arbitrary-target conditional exploration estimate WX16 and its deterministic weights, pinned to revision `994eb50`. Its conditional law fixes the tuple and total parity before exploration. No same-profile susceptibility mean, individual-current color identification, or native-source-component assertion is imported. The later thermal lower quantile comes from this unit's unchanged mixed-profile contact theorem.

The exact exponential and mean bounds retain the coefficient \(121\), deterministic tail \(120|\Omega|\rho^\ell\), and additive joining logarithm. The logarithmic simplification applies to a **chosen deterministic** target family of \(O(R^3)\) vertices. It is not a simultaneous bound over adaptive windows or an unrestricted whole-component cardinality estimate.

The final README now locates the resulting odd mass in the \(O(\log R)\) enlargement of the original thermal shell. The detailed formula uses \(V_R^{+\ell_R}\), retains the denominator \(726\tau_R\) and failure probability \(O(R^{-2})\), and keeps the enlarged region separated from the fixed source supports. The odd vertices belong to the total current inside the collision component and may include attached vacuum odd components. This gain does not control long odd chains, compare the lower scale with \(R\), or prove source-scale tightness.

## Completed correction and frontier

The final written pass verified the corrected deterministic-window and enlarged-shell wording; pressure subtraction, unit-translate geometry, and finite-cylinder cancellation restrictions; common positive vertical coupling, finite palette support, observation buffer, and remote-set disjointness; the positive range \(0<\gamma<1\); the qualification on the older reflected-form entropy claim; and the ferromagnetic premise for boundary prediction. The saved navigation retains the complete review links and their authorship qualifications. No additional peer result was adopted through this integration.

The current frontier correctly leaves the original-law averaged prediction cost, charged joining remainder, macroscopic odd geometry, actual noncontact tail limit, nonzero separated amplitude, vector second inverse-gap endpoint, logarithmic reverse entropy, positive entire-line overlap, and shape Ward identification unresolved. Normalized junctions and relative kink ratios do not remove the individual-overlap problem. Contact-field deviations and source Hessians do not supply a bulk-field theorem.

Full-mesh bulk convergence, every Schwartz moment, existential pure-power normalization, a positive non-Gaussian amplitude, and full Möbius covariance remain the original completion requirements. The full bulk proposition is not claimed solved.
