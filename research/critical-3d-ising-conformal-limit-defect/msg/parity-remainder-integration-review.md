# Consolidation audit of the parity remainder and kernel compensation

Review date: 2026-10-08. This is a nonauthor correspondence audit of the complete saved [local-score consolidation](../work/parity-local-score.md). The auditor did not edit that consolidation. The auditor did contribute during development: a parallel reconstruction of the allocation and pairing route for the higher-replica moment bound, its density-ceiling transport, and the exact compensated mean-kernel consequence was communicated to the coordinating author and source author. This document therefore does not claim a new nonparticipating proof review. The two complete additions already have their separate [moment review](replica-remainder-moment-review.md) and [kernel review](parity-kernel-cancellation-review.md).

**Verdict: the saved consolidation passes.** It preserves the original eleven-equation local-score theorem and transfers the complete seventeen-equation moment source and ten-equation kernel source, including their proofs, constants, hypotheses, qualifications, and limitations. No mathematical correction is required.

## Material and method

The audit read the complete actual saved canonical file, both complete sources, and both actual review files. It then compared the canonical prefix with its `HEAD` predecessor and compared each added body with its source after accounting for section depth, the M and K equation labels, internal equation references, and relative link destinations. This was a document-correspondence check, not a rerun of an old proof, test, numerical scan, or verifier.

The inspected canonical snapshot has SHA-256 `970eb8b9fc4b245cf38bf02260d43ebe66806628214c92609cfced905819a2bd`. Its 38 equation tags are unique and occur in the exact sequence (1)–(11), (M1)–(M17), and (K1)–(K10). All linked local file targets exist. The mathematical source transfers contain no unaccounted change; in particular, replica indices and evaluation at cooling parameter zero retain their numerical meaning rather than becoming equation references.

The separate original [local-score source](parity-local-score.md) and [review](parity-local-score-review.md) remain linked. The new provenance footer distinguishes development contributions from the completed nonparticipating source reviews. Its correspondence-audit status can now be updated to link this document.

## Original theorem

The prefix comparison preserves the original conditional representation, score and Hessian, replica-order decomposition, matching-law projection identity, and finite-cycle locality obstruction, including all eleven displayed equations and their proofs. Only two explanatory passages change before the additions: the opening now announces the added moment and kernel results, and the paragraph after (7) distinguishes that covariance estimate from the separate stretched-exponential moment argument.

The distinction between the old signed-background covariance estimate and the new ferromagnetic all-moment theorem remains explicit. The additions do not silently strengthen the old signed-domain assertion.

## Moment transfer

The canonical section retains the whole [moment source](replica-remainder-moment.md), with its local scope paragraph and all proof steps. In particular:

* The physical law is zero-field ferromagnetic with \(0\le J_e\le\beta_c\), either canonical on the cubic lattice or on finite free cubic subgraphs. The allocation argument is not extended to arbitrary signed backgrounds.
* The exact higher-replica remainder, the edge kernel, \(C_{\rm lat}\), and \(\mathcal B\) retain their definitions. The constants \(288\) for even moments and \(1152\) for real moments, the symmetrization factor, the four pairing layers, and the conditioning of the remaining replica factors are all preserved.
* Completion in every finite \(L^p\) is stated for \(H_a\) with \(a\in\ell^2\). The tail conclusion remains stretched exponential at the spatial \(\ell^2\) scale; no ordinary exponential concentration or centered-energy Wick inequality is asserted.
* Source transport uses \(0\le L\le e^\eta\) and \(\mathbb E L=1\), with the original constants in (M13). A relative-entropy bound alone is explicitly insufficient for this argument.
* The actual lift remains \(P_R/\bar c_R\), with \(\bar c_R=D_R/(2A_R)\). The critical \(O(R^{3/2}(1+\log R)^2)\) assertion retains the uniformly bounded coefficient family on the original \(O(R^3)\)-edge window.
* At cooled parameters, \(\eta_R(u)=\eta_R(0)+L_R(u)\) retains the actual thermal loss. The critical logarithmic allowance is not extended over the original staircase by the consolidation.
* Equations (M16)–(M17) explicitly retain finitely supported thermal fields. Completion of \(H_a\) does not purport to construct the full thermal score for arbitrary \(\ell^2\) coefficients.
* The variance in (M17) is the matching-vacuum conditional variance averaged under the actual source parity law. It is not identified with Fisher information or conditional variance for a newly introduced physical source dynamics.

The positive bond-mean floor needed for division by \(m_e^3\), the source-weighted projection identity, and its critical squared-error allowance are retained. The section does not use the improved remainder estimate to reduce the separate full one-replica score allowance.

## Kernel transfer

The canonical section retains the whole [kernel source](parity-kernel-cancellation.md), with its local scope paragraph and all proof steps. The physical interval \([\beta_c/2,\beta_c]\) and the resulting global lower bond mean remain stated, so the global square-summability and positive-part conclusions keep their required domain.

The source normalization, the three unordered pair-covariance products, and the definition of the mean kernel term preserve the exact identity

\[
m_e^3k_e+\frac{m_e^2B_e}{D_R}
=\mathbb E_{\widehat\mu_R}H_e.
\]

For a finite test field, the coefficient of the remainder is still \(d_e/m_e^3\). Thus the two-sided bound concerns the explicitly compensated combination, while the nonnegative-test consequence is only an upper bound on the mean kernel term itself.

The finite-test duality argument is fully transferred. It proves global \(\ell^2\) control of the compensated field without assuming separate square summability of \(k\) and \(B/(mD_R)\). The positive-part and counting estimates concern deterministic source-law means \(k_e\), not a random positive part before averaging.

The original cooling convention, with \(-\partial_uJ_e=a_e(u)>0\) on \(e\in W_R\) and zero derivative outside that window, retains both signs in (K9). At the critical endpoint, (K10) retains the absolute compensated error and the one-sided kernel allowance \(O(R^{3/2}(1+\log R)^2)\). It does not claim an improved absolute bound for the uncompensated kernel, an unconditional sign, or a new lower estimate for the pair-covariance term. The cooled density allowance again retains the actual thermal loss.

## Scope and record

The final scope accurately separates the original matching-law theorem, the ferromagnetic moment and actual-source additions, and the compensated mean-kernel estimate. The physical source profiles, independent source sums, observation, window, and cooling staircase are unchanged. The consolidation does not claim an improved order for the full thermal response or a nonzero continuum fourth amplitude.

Only this review file was written by the auditor. The canonical source, shared navigation, old proofs, tests, and commits were not edited or rerun during this audit. The completed nonparticipating proof reviews remain the mathematical review record for the two additions; the present verdict concerns their faithful consolidation and the preserved scope.

## Final metadata confirmation

The coordinating contributor read back the final provenance paragraphs of both sources and the canonical consolidation after the research lead's metadata update. They now link the completed nonparticipating proof reviews, the corresponding canonical sections with labels (M1)–(M17) and (K1)–(K10), and this completed nonauthor correspondence audit. The wording preserves the distinction between development participation, source-proof review, and consolidation review. This narrow confirmation passes; it does not add a new independent proof verdict or repeat the proof audit. Only this confirmation was appended during the final readback.
