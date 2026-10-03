# Research status

Updated 2026-10-03. The [fixed critical-lattice target](../input/problem.md) remains unresolved. This unit has not proved the specified pure-power normalization, unique full field limit, critical non-Gaussianity or special conformal covariance. Auxiliary current/channel theorems do not settle that conjunction.

## Latest: random-deleted covariance operators from one positive-source loss

The [deletion stability theorem](../work/random-deletion-operator-stability.md) keeps the actual finite free graph after deleting any vertex set S. With a fixed nonnegative source that has a uniform positive plateau on the observed region, let ell_N(S)=1-V_N^S/V_N. The selected-scale spin envelope is an explicit hypothesis:

\[
 0\le h_N^S(x,y)\le h_N(x,y)\le K|x-y|^{a-3},\qquad 3/2<a<2.
\]

Positivity of the SOURCE, together with entrywise GKS, bounds integral(h_N-h_N^S) by C ell_N(S). Near/far cutoff interpolation then proves, uniformly over every S and every outer graph obeying the envelope,

\[
 \|\mathcal G_N-\mathcal G_N^S\|_{op}\le C\ell_N(S)^{a/(a+3)},\qquad
 \|\mathcal T_N-\mathcal T_N^S\|_{op}\le C\ell_N(S)^{(2a-3)/(a+3)}.
\]

Gcal has kernel h_N and Tcal has its POINTWISE square h_N^2; this is not operator composition. The finite-site normalizations are G/chi_N and (G circ G)/(chi_N^2/N^3), respectively. Diagonal cells are covered by the same envelope. The kernel difference is not assumed PSD, and complete signed or set-dependent unit L2 tests are controlled by the norms.

At a>15/8 there is also the bound `||Tcal_N-Tcal_N^S||_S4 <= C ell_N(S)^eta`, eta=(8a-15)/(4a+6)>0, and the corresponding fourth-trace stability. Full Hilbert--Schmidt control of the squared Coulomb kernel is NOT asserted.

The primary source-current deletion identity gives E_Q ell_N(C)=delta_N=D_4/(2V_N^2). Jensen therefore converts all these estimates to EXPECTED operator errors bounded by the corresponding powers of delta_N. With the previously stated undeleted covariance tangent and delta_N->0, the actual random-DELETED spin and overlap operators converge in mean norm to the same deterministic kernels C and C^2. Schatten-four convergence follows under its stronger exponent. This supplies a conditional random-domain operator result; it does not infer it from undeleted convergence alone or assert a deleted field-law limit.

## Energy-controlled occupation and the remaining boundary question

The [capacity companion](../work/source-cluster-capacity-and-deletion.md) spreads the normalized marked-cluster occupation over lattice cells. Its random density rho_N has exact mean u_N^2/V_N and second moment bounded by `2 u_N(x) h_N(x,y) u_N(y)/V_N`, using the checked finite two-visit theorem. It follows that mass has a nonzero first-moment lower bound and bounded second moment, and every Riesz energy with 0<s<a has bounded expectation. In particular there is a uniform positive probability of a fixed positive Newtonian capacity, witnessed by the occupation measure itself.

Restricted occupation measures have weak-law subsequences on a fixed compact region. Under the tangent input their mean measure is `u_f(x)^2/v_f dx`, and every limiting nonzero measure has finite Newtonian energy. This is not convergence of the entire marked cluster or of an infinite random-current configuration. The predecessor's occupation/potential theorem is acknowledged; the new contribution is the joint formulation with random-deleted-operator stability and its explicit limitation.

If a candidate Coulomb branch also has vanishing fourth defect, positive-capacity occupation and vanishing source deletion loss coexist with positive probability, while the deleted operators approach the undeleted Coulomb kernels. This is STILL not a contradiction. Exactly `||rho_N||_2^2=(N^3/chi_N) mu_N(E)`, which diverges on a positive-mass event under chi_N<=CN^2. L2 operator convergence cannot be tested against those unbounded random densities without an additional estimate.

A complete analytic guard takes a thin slab around a planar square in a bounded 3D domain. Its Newtonian capacity is at least 1/8 at every thickness, yet masking the Coulomb kernel outside the slab converges to the original operator in S_2; masking its squared kernel converges in S_4. These kernels remain individually PSD and entrywise dominated. They are masked fields, not actual Ising-deleted or Gaussian Dirichlet fields. A one-edge exact guard also distinguishes Ising deletion from a Gaussian covariance Schur complement.

The next needed estimate is a critical source-law capacity-to-deletion-loss lower comparison, or a boundary-sensitive identification in an energy topology. It is not supplied by the new norm estimates. The direct physical contrast/minorant and common-posterior gradient routes remain parallel unresolved approaches.

## Collision and selected-scale results retained

The [previous source-cluster theorem](../work/source-cluster-collision.md) uses two INDEPENDENT marked sourced-plus-sourceless components. Their intersection count Z satisfies EZ=A/V^2 and EZ^2<=4BA/V^2, so P(Z>0)>=R/4 for R=A/(BV^2). Bernoulli pins of density alpha/B hit the intersection with probability at least alpha R/(1+4alpha). This geometric thinning is not binary symmetric channel noise.

The physical defect is the TWO-sourced-current interlacement probability, equal to mean deletion loss, and is bounded ABOVE by that augmented collision probability. The one-edge collision-hit minus normalized pin-contrast gap p^2/24 still prohibits coefficient-one reversal. The large-collision/small-loss conclusion remains valid; the current batch neither reverses its comparison nor claims non-Gaussianity from it.

The [selected-scale theorem](../work/selected-bubble-source-scales.md) proves B_N comparable to chi_N^2/N^3 and a positive fixed smooth-source ratio under its explicit inner exponent a>3/2 and outer bounds. Its selector requires rho=limsup log chi_N/log N>3/2, not established on the full critical sequence. The [operator tangent](../work/overlap-operator-tangent.md) additionally needs local uniform off-diagonal convergence; it proves complete operator convergence and S_4 at a>15/8. The conditional Coulomb smooth ball source has limiting ratio greater than one half. The new deletion theorem applies to it after choosing the fixed mollifier positive near zero, which gives a positive minimum on the closed observation ball.

The selected-scale batch was restored as a384d2f26238e8cf571703f1fa3c60c52cf9ec44 with its exact root tree and file hashes; [the mapping](../input/restored-selected-scales-2026-10-03.json) supersedes old unpushed wording. Infinite-state marginals are never identified with finite free boxes bounded by the observation window.

## Other retained routes

[Source-resolved kernels](../work/source-resolved-contrast.md) are entrywise positive, not pair-matrix PSD, and handle signed mixed sources through positive envelopes. [Cubic response](../work/cubic-defect-response.md) bounds the odd source tensor by 36B^2A and both third origin coefficients by 11B^2A. No volume-uniform fourth-order remainder has been proved. [Direct contrast order](../work/defect-preserving-channel-order.md) gives integrated Gaussian/binary discrepancy at most 7T^2/B after normalization; common scalar subsequential limits need not be nonzero or unique.

The [common-posterior identity](../work/common-posterior-bochner.md) retains the full posterior covariance in its random-gradient-weighted correction; the critical estimate remains open. [Forests](../work/tree-binary-even-gap.md), [tree partitions](../work/bag-tree-replica-quotient.md), [fixed-width strips](../work/strip-binary-even-gap.md) and the finite cubic-cell certificate retain their complete even-gap windows. The wide-separator and [global-loop](../work/loop-corrected-binary-gap.md) losses persist for bulk cubes.

The [binary flow](../work/binary-spectral-flow.md), [complete channel bracket](../work/binary-channel-bracketing.md), [source inverse](../work/binary-ising-source-reduction.md), [square-free bound](../work/squarefree-source-bound.md), [polynomial hierarchy](../work/polynomial-cumulant-hierarchy.md) and [pure fourth-cycle bound](../work/overlap-fourth-cycle-control.md) retain their scopes and documented obstructions. The [critical bubble lower bound](../work/critical-binary-channel-scales.md) applies to infinite-state windows, not automatically to same-size finite free boxes. Further history is linked from [the research ledger](../work/research-ledger.md).

## Verification

The new [standalone checker](../checks/check_random_deletion_stability.py) passed 398 deterministic deleted domains on eight finite models, 5,898 dominated kernel entries, 2,388 near/far bounds and 4,776 complete signed operator PSD certificates. Seven source-current laws use 2,545 exact support/parity states without multiplicity truncation; they give seven deletion identities, 64 visitation bounds, 77 capacity-trial checks and 21 joint energy/small-loss checks. The cubic cell is included for every deterministic deletion, not for source-current enumeration. Sixteen optimized exponent identities and the non-Loewner/Schur-complement guards are exact. See [report](random-deletion-stability-checks.json), [source record](../input/sources/random-deletion-capacity.json), [self-review](../work/review-random-deletion-stability.md) and [ledger](../work/deletion-capacity-ledger.md).

All acceptance arithmetic is integer/Fraction, with rational Schur elimination instead of rounded eigenvalues. The continuum energy, capacity, rates and weak-limit results rest on the written proofs, not finite tests. The final report is rerun locally and byte-compared. Older executable suites were not rerun in this batch. There is no independent-agent, proof-assistant or literature-wide novelty claim. All changes remain inside this continuation unit; the predecessor and repository-level files remain unchanged.
