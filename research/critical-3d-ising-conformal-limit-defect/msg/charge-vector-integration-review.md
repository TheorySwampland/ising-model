# Charge and vector integration scope review

Research date: 2026-10-08. This file reconciles the new theorem statements with the current [README](../README.md), [status](../output/status.md), and [research direction](research-direction.md). Locations in the initial comparison refer to the navigation text before integration of this batch. The [final integration audit](#final-integration-audit) below records the completed navigation pass. No navigation file was edited by this reviewer.

## Initial verdict

The reviewed scientific statements and their written reviews have consistent scopes. At this stage, navigation updates were required: the summaries still left the joint vector law open, presented \(C^{3,1/11}\) as the latest pressure regularity, and described only the earlier fixed-root and terminal-core results. They also omitted the new finite-cylinder and neutral-array conclusions.

This is a statement-and-scope comparison, not a repeated proof audit. Separate read-only checks covered the charge/core interfaces, finite-cylinder result, and neutral arrays. The existing mathematical reviews were read with their stated dependencies and authorship qualifications retained.

## Joint vector and actual source

The [finite-bundle theorem](../work/finite-bundle-response.md) and [joint contact theorem](../work/vector-joint-contact.md) close the actual two-component contact-law question. The four distinct plaquette-side bond orbits may share endpoints. Their exact energy combination, with the baseline normalization held fixed, gives the mixed real score needed for Cramér–Wold. The limit is an independent pair of white noises of common intensity \(\chi\), through the full mesh family in \(\mathcal H_{-3}^2\) and the strong Schwartz dual, with all mixed moments, finite Hilbert-norm moments, and joint complex Laplace convergence.

The actual source extension is stronger than a score statement but has a specific hypothesis. At each fixed mesh, a real vector Schwartz source gives an absolutely summable coupling change and a bounded continuous total Hamiltonian. Its exponential tilt is the unique Gibbs law for those couplings, even when some are outside the critically dominated interval. The source law tends to the Gaussian shift \(\mathsf W+\chi f\); the complete-law information limits between fixed profiles \(f,g\) use \(v=\chi\|f-g\|_2^2\). This does not prove uniqueness for arbitrary merely square-summable outward perturbations or a homogeneous enhanced line. Comparison references in the bundle proof still remain finite-volume auxiliary laws.

The [bundle review](finite-bundle-response-review.md), [exact application review](vector-energy-bundle-interface-review.md), and [joint/source review](vector-joint-contact-review.md) all pass. The application dependency is closed, not conditional. The older infinite-slice Markov identification remains unresolved and is unnecessary for the new proof.

Required navigation updates:

* At README lines 5 and 12, replace the scalar-only latest summary by the joint independent Gaussian contact limit and link the joint theorem. Add its actual Schwartz-source conclusion separately from the older single-row equivalence classification.
* At status line 339, keep the scalar/Hermite argument as historical input, then state that the finite-bundle theorem now identifies the joint law. The Markov premise may still be described as open for that route.
* At status line 376, qualify the exclusion as belonging to the inhomogeneous **energy-row theorem alone** and point to the separate joint vector result. The current frontier at line 904 must no longer say the two-component vector law is unidentified.
* At direction line 78, retain the historical scalar result with a supersession pointer; add a new joint/source continuation and update the latest-result introduction at line 5. The exclusion in its inhomogeneous-energy paragraph at line 539 remains correct only as a theorem-specific scope statement.
* In any new outward-state summary, distinguish the bounded \(\ell^1\) Schwartz-source construction from general \(\ell^2\) score control. The vector remains the fixed baseline-normalized observable after tilting.

Neither the joint contact law nor its source experiment identifies a displacement field, removes the pure elementary-displacement non-tightness, or proves a bulk spin-field limit.

## Logarithmic third response

The [new third-response theorem](../work/logarithmic-third-response.md), its [source and final canonical review](reverse-slab-score.md), and the [independent written-file review](analytic-row-derivative-review.md) give

\[
\|(T(i,j,k))_k\|_2
\le C\frac{1+\log(1+|i-j|)}{(1+|i-j|)^2},
\qquad
\sum_{\max(|j-i|,|k-i|)>R}|T(i,j,k)|
\le C\frac{1+\log R}{\sqrt R}.
\]

The resulting third-derivative modulus is
\(O(\delta^{1/3}\log(e/\delta)^{2/3})\).
The actual pressure and both approximation families have uniform \(C^{3,\gamma}\) bounds, and the approximations converge in that norm, for every \(0<\gamma<1/3\). The third-order Taylor remainder is \(O(|u|^{10/3}\log(e/|u|)^{2/3})\). Neither \(C^{3,1/3}\) nor a fourth derivative is claimed.

The plane sensitivity bound is \(O(\sqrt N(1+\log N))\) for the **finite-strip** complete-plane Fisher derivative. Canonically the same derivative estimate belongs to the finite-covariance certificate \(J_N\). The established relation is \(I_N\le J_N\); equality and equality of derivatives are not inferred. No transported conditional-susceptibility bound or improved endpoint entropy window follows.

Required updates are README line 25; status lines 415–422 and 904; the latest-result introduction of direction and a new continuation after its historical line-533 \(1/11\) result. Add the new review beside status line 822. The older \(1/11\) theorem remains valid and can remain in the historical record. If the Fisher refinement is summarized near status lines 445–463, retain the finite-strip/canonical-certificate distinction explicitly.

## Two different core mechanisms

The [charge-stopping theorem](../work/charge-stopping-core.md) builds a connected exposed core \(A\subseteq K_{\rm sk}\subseteq K\) by a deterministic residual-charge exploration. In finite volume, conditional on the **complete query record** \(\alpha=(\mathbf x,F,\eta)\), including queried zeros, the residue remainder on the edge-deleted graph is ordinary unrestricted vacuum. Conditioning on the vertex set \(A\) alone is not the asserted fixed-domain law. This core is different from the old terminal block core, whose exterior retains a separation condition.

The exact decorated two-vacuum-current seed kernel is finite-volume. After the fixed-source-scale internal-record passage, the actual critical law has conditional point bounds and

\[
\mathbb P(d_{\rm H}(K,A)\ge L\mid\alpha)
\le\min\{1,C|A|/L\},
\qquad
\mathbb E[d_{\rm H}(K,A)^p\mid\alpha]
\le\frac{(C|A|)^p}{1-p},\quad0<p<1.
\]

No inverse deficit factor appears. Tightness of \(|A|/R\) would suffice for source-scale tightness of \(K\), but that size estimate is unproved. The theorem does not establish \(d_{\rm H}(K,A)/R\to0\).

Thermal contact now occurs in the charge-stopping core itself, with the original profiles and staircase. Its lower scale \(\log R/\tau_R\) has no proved comparison with \(R\). The edge-deletion mean cost is no larger than the earlier full-skeleton cost. The entropy identity and this deletion-cost comparison remain finite-volume statements; no unbounded critical entropy limit is claimed. The [complete actual-file review](charge-stopping-core-review.md) records these restrictions and discloses the reviewer's contributions to two development lemmas.

Required updates:

* After README line 38 and status lines 783–795, introduce charge stopping as a separate construction, not an improvement obtained by conditioning the old terminal block core.
* At status line 900 and README line 55, move the geometric frontier to an upper bound on exposed-core size or useful control of its queried-edge deletion cost. Do not claim that this upper bound follows from the contact lower bound.
* At direction line 587, ordinary vacuum is now an available core route through charge stopping. Separation-conditioned compensation remains relevant to the **terminal block core**, rather than being the only available adaptive-core exterior.
* Add a distinct evidence row near status line 889. Describe the charge-stopping review as a complete actual-file review with its contribution disclosure, alongside the research-lead reconstruction.

## Filled-root conditional branch

The [conditional neutral-branch theorem](../work/conditional-neutral-branch.md) and its [full review](conditional-neutral-branch-review.md) prove, for a deterministic root and a nonempty finite target set,

\[
\rho(F\subseteq\mathcal N_a\mid a\in K)
\le4\nu^0(F\subseteq C_a^0).
\]

The conditioning event is membership in the **filled** collision component \(K\), not the smaller residue skeleton or terminal block core. Every positive integer occupation moment has the same factor four, independent of its order. For \(\lambda\ge0\), the exponential comparison retains its empty term as \(1+4(\mathbb E e^{\lambda Y}-1)\). General increasing-event stochastic domination is not asserted.

At criticality the conditional point and radius bounds have orders \(G_c(a,z)^2\) and \(L^{-1}\). Summing over a deterministic finite attachment window now costs its expected filled occupation, \(\mathbb E|K\cap A_{\rm det}|\), rather than its deterministic cardinality. This does not replace the budget by expected terminal-core size or by the expected size of an arbitrary adaptive subset. The finite deletion-footprint extension keeps the attachment window finite; it is not an unrestricted sum over every possible root or a uniform growing-scale estimate.

The old complete-record obstruction remains correct. Its event is not increasing, and its own square-and-two-path family has a positive inclusion-domination calibration. The additional [skeleton occupation obstruction](skeleton-occupation-domain-obstruction.md), covered by the final section of the same review, rules out a uniform induced-domain comparison for skeleton occupation and a constant-factor identification with filled occupation. Its deletions are not required to be admissible neutral branches, and its final root is outside the terminal core. It does not refute the still-open general skeleton- or terminal-core-conditioned neutral-inclusion question.

Required updates:

* Add a separate conditional-branch bullet after README line 38 and a statement after status lines 783–795. At status line 793, qualify the old limitation as applying to that **unconditional estimate alone** and link the filled-root improvement.
* At status line 807, replace the broad occupation-factor exclusion by the precise claim: coefficient-one vacuum domination of selected complete records fails after conditioning the root on **skeleton or terminal-core membership**. Factor-four filled-occupation factoring is now proved.
* Keep the ordinary-domain cancellation obstruction explicitly attached to terminal-block pruning. It is not an obstruction to charge stopping.
* Add a new continuation after direction lines 554–560 and a separate review row near status line 889. The positive theorem, positive calibration, and skeleton-domain obstruction have different scopes and should not be merged into one negative claim.

## Finite-cylinder affinity

The [cylinder theorem](cylinder-perron-affinity.md), [spin-bound companion](free-cylinder-spin-bound.md), and [independent review](cylinder-perron-affinity-review.md) concern compatible finite **free-transverse** sets \(W\), after the infinite longitudinal limit. The physical stationary **slice** affinity satisfies

\[
\mathcal A_W=\langle\psi_0,\psi_1\rangle
\ge c|W|^{-4\beta_c^2K_{\rm IR}^2},
\qquad
\langle\chi_0,\chi_1\rangle
=\cosh\beta_c\,\langle\psi_0,\psi_1\rangle.
\]

The scalar seam path also has physical Perron susceptibility \(O(\log|W|)\). These are bounds for full physical slice laws, not allocation marginals or full infinite-longitudinal configuration laws. Their uniform constants do not make the width-dependent lower bound positive as \(|W|\to\infty\). The cylinder laws are not growing restrictions of the infinite-width state, so fixed-observable convergence does not transfer the bound to those restrictions. No KL upper bound, total-variation closeness, periodic/wired transverse extension, pure-vector tangent bound, or positive infinite-width fidelity follows.

Add a distinct cylinder bullet near README lines 24–28 and a status paragraph near lines 400 or 443. The phrase “Endpoint fidelity remains a separate unresolved estimate” at status line 443 should become “Width-independent or infinite-width endpoint fidelity remains unresolved,” followed by the new finite-cylinder result. The existing no-width-uniform-overlap statement remains correct. Direction needs a finite-cylinder continuation and latest-summary entry. Its final entire-line/Perron frontier, and the corresponding README/status frontier, should explicitly refer to the infinite-width question.

## Neutral-array interaction

The [neutral-array theorem](ribbon-neutral-array.md) and its [complete review](ribbon-neutral-array-review.md) require a fixed longitudinal word, local finiteness of the complete pair tracks, the stated collar separation, and summable pair interaction kernels. These hypotheses make different pairs' complete source tracks disjoint. No theorem for arbitrary alternating or overlapping patterns is stated.

Under \(\sum_{i<j}K_{ij}<\infty\), the binding pressure

\[
\mathcal B_\infty
=\lim_I\left[\sum_{i\in I}T_P(u_i)-\mathcal T(I)\right]
\]

is finite, nonnegative, exhaustion independent, and has the explicit omitted-pair tail. The individual tensions may have divergent sum. This is not a finite absolute infinite-array pressure or partition ratio.

Unlike the earlier single-pair geometric comparison, the normalized finite packets now have a genuinely uniform-in-length renormalized tail. Their longitudinal and array-exhaustion limits commute. Original raw cells require the stronger summability condition involving \(|A_i||A_j|/(1+\delta_{ij})\). A fixed finite probe group needs only its cross-sum with the external array to be finite for canonical insertion control. Its baseline is the entire isolated-group cost \(\mathcal T(A)\); the signed insertion cost itself may have either sign, and conditional monotonicity is not claimed.

Add a linked bullet after README line 23, a theorem paragraph after status line 228, an evidence row near line 836, and a continuation after direction lines 577–583. Scope status lines 228 and 906 to the **single-pair transverse force** when saying summability remains open. Keep the older width-dependent finite-length caveat within its original single-pair theorem, while recording the separate normalized-array joint-limit result. The new summable quantities are remote-cluster binding and insertion corrections. No absolute one-logarithm single-pair tension, limiting single-pair tension, or large-angle isotropy is proved.

## Integration boundary

The existing historical records may retain their original proof scopes if the new continuations and supersession links are explicit. Add the new reviews to the status evidence table without relabeling a contributed proof audit as wholly author-independent.

The complete bulk goal remains unresolved. The new contact-field law, conditional core geometry, finite-cylinder affinity, and summable neutral-array interaction do not supply the required positive critically normalized bulk fourth amplitude, full bulk field law and moments, pure-power normalization, or conformal covariance. No formula change or new proof was required by this scope review.

## Final integration audit

**PASS.** The actual updated README, status, and research direction, including their final corrected passages, were read against the six scopes above. The five scientific batches are recorded at `42e70e6`, `4669094`, `e8c5d57`, `0cd67dd`, and `9a8de77`. Separate read-only checks covered the current/core, cylinder, and neutral-array summaries. No completed mathematical proof or numerical check was rerun.

The navigation now identifies the joint independent contact field and its actual Schwartz-source Gibbs laws. Its source norm is the vector norm \(\|f\|_2^2=\|f_x\|_2^2+\|f_y\|_2^2\): the quadratic functional is \(\chi_V\|f\|_2^2/2\), the shifted field is \(W+\chi_Vf\), and the two-profile information parameter is \(v=\chi_V\|f-g\|_2^2\). The bounded fixed-mesh \(\ell^1\) argument, fixed baseline observable, and restriction to complete-law information limits are retained. Historical scalar-law and energy-row statements no longer leave the separate joint theorem open.

The sharper third response is summarized with \(0<\gamma<1/3\), its logarithmic modulus, and approximation convergence. The finite-strip Fisher derivative remains distinct from the canonical certificate derivative \(J_N'\); the text does not infer \(I_N'=J_N'\), endpoint \(C^{3,1/3}\), a fourth derivative, or a new transported-susceptibility or entropy window.

The final core wording explicitly places both the unrestricted vacuum remainder and the decorated sampling kernel in finite volume, conditional on the complete query record. The stated point and excursion bounds pass through the critical internal record at each fixed original source scale \(R\), and the critical thermal contact is retained; no global infinite-volume vacuum remainder is adopted. The entropy and edge-deletion identities retain their finite-volume restriction. The sufficient cardinality criterion is tightness of \(|A|/R\), and the terminal block core is described as a different reduction without any unsupported ordering relative to the stopping core.

The filled-root theorem now states positive integer occupation moments with nonnegative weights. The canonical theorem's introductory sentence received the same scope-only correction; its numbered integer-moment statement and proof were unchanged. Filled membership, deterministic expected-filled-occupation budgets, and finite footprint windows remain explicit. The complete-record obstruction, its positive inclusion calibration, and the separate skeleton-domain obstruction retain their different event and conditioning scopes.

The cylinder summary consistently concerns the full stationary physical slice of a compatible finite free cylinder. Its polynomial area-dependent affinity bound and scalar logarithmic susceptibility are not transferred to an infinite-width law or used as a KL bound. The source norms and the cylinder prefactor were checked directly against their displayed canonical statements.

The neutral-array summary now states the common fixed longitudinal word, local finiteness, and complete-track collar condition. Its uniform normalized finite-length interaction tail and simultaneous limits are separated from the stronger raw-cell hypothesis and the older single-pair limit order. The finite binding counterterm and canonical insertion costs do not imply an absolute infinite-array pressure, summable single-pair transverse force, or improved absolute tension.

All corrections requested by this final scope pass were verified in the actual written files. The evidence table preserves the charge-stopping review's contribution disclosure. The current frontier correctly retains core-size and averaged-deletion-cost control, the infinite-width vector endpoint, and the complete original bulk obligations. No remaining integration correction was identified.
