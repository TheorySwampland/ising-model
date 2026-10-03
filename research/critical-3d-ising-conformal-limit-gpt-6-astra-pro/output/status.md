# Research status

Updated 2026-10-03. The [fixed mathematical target](../input/problem.md) remains unresolved. Critical non-Gaussianity, pure-power normalization, a unique full spin-field limit and special conformal covariance have not been established. The candidate Gaussian sequence used below is an explicit hypothesis, not a proved branch of the actual model.

## Latest finite result: a reversible component law with the physical meeting probability

The [sequential packing theorem](../work/sequential-source-packing.md) takes q_H to be the actual nonnegative-source mixture of a sourced plus independent sourceless current component. For V=E M^2 and delta=(3V^2-E M^4)/(2V^2), write a(S)=V^S/V and ell(S)=1-a(S), where V^S is recomputed on the free induced complement. The joint subprobability

\[
 \nu_H(S,T)=q_H(S)a(S)q_{H\setminus S}(T)
\]

is symmetric, supported on disjoint nonempty sets, and has mass 1-delta. Zero remaining source variance contributes zero. Exact current component factorization gives this symmetry without assuming monotonicity of sourced currents.

Adding q_H(S)ell(S) on T=S gives a REVERSIBLE Markov coupling mathfrak J_H with both marginals q_H. Its meeting probability is exactly delta. This is a specified dependent coupling, not an identification of delta with independent augmented-cluster intersection. No mixing-time or spectral-gap bound for this chain is asserted.

For disjoint S,T, the density of nu relative to independent samples is

\[
 \mathcal R_H(S,T)=Z_H^2Z_{H\setminus(S\cup T)}^2/
                         (Z_{H\setminus S}^2Z_{H\setminus T}^2)\ge1.
\]

Z denotes the sourceless current partition sum. GKS gives the domain supermodularity needed for the inequality. If p_H is the independent intersection probability, then `E_ind[1_disjoint (R_H-1)]=p_H-delta`. For delta<1 the accepted probability Pi=nu/(1-delta) has EXACT total-variation distance p_H from q_H tensor q_H, although each marginal is within delta of q_H. Its relative entropy is at least -log(1-p_H), and chi-squared divergence at least p_H/(1-p_H). Restricted finite cell occupations retain a distance at least the visible intersection probability, bounded below by R_source/4 through the existing two-visit theorem. The stationary coupling is within delta of Pi.

A one-edge check at tanh K=1/2, w=(1,1), gives delta=5/6, p_H=7/8, R_H=4/3 on the two disjoint singleton pairs, accepted chi-squared divergence 7, and interaction excess 1/24. The zero-acceptance case is separately retained.

## Two-deletion control and conditional macroscopic refresh

The source martingale plus sixth-moment pairing gives `D_4^S <= D_4 +4 sqrt(15) V^2 sqrt(ell(S))`, without asserting defect monotonicity. It implies the original-normalized nested bound

\[
 \int\nu_H(S,T)\ell_H(S\cup T)
 \le2\delta+2\sqrt{15}\sqrt\delta.
\]

The [occupation/contact companion](../work/sequential-occupation-and-contact.md) combines this with genuine replica-product transport under the selected envelope h_N<=K|x-y|^(a-3), 3/2<a<2, and the exact colored-source identities. For beta=(2a-3)/a, fixed bounded occupation tests factorize with error O(delta_N^(beta/4)), divided by the original overlap characteristic function at the fixed test. The source-square insertion is controlled with the ORIGINAL V_N normalization; no uniform lower bound on every deleted V_N^S is assumed.

Only after adding the existing Gaussian-tangent, separated-covariance and moment hypotheses is the characteristic denominator bounded away from zero and the single-occupation law identified. Under those assumptions, Pi_N, the stationary coupling, and the unweighted sequential experiment all have independent occupation-measure limits. Each marginal is the source-resolvent law, and is a source-weighted integrated-lifetime Brownian bridge occupation in the Coulomb case. This is weak convergence of occupations, not paths, supports, or absorbing domains.

For the stated conditional smooth Coulomb ball source R_N->R_*>1/2, the accepted pair STILL has lower limiting total-variation distance at least R_*/4>1/8 from independent finite sampling, despite the same weak product limit. Its microscopic intersection event is discontinuous in that topology. No contradiction or positive critical delta follows from these facts.

## Positive contact formula and improved spatial resolution

Let rho_(N,S) be the cell occupation density and u_N^S the TRUE padded deleted source potential. The single-visit identity gives `a(S) E[rho_(N,T)(x)|S]=(u_N^S(x))^2/V_N`. Hence the independent-minus-unnormalized-packed mean smoothed contact is exactly

\[
 {1\over V_N}E_{q_N}\iint\rho_{N,S}(y)\phi_\varepsilon(x-y)
                    [u_N(x)^2-u_N^S(x)^2]dxdy\ge0.
\]

The nonnegative source plateau controls integral(u_N-u_N^S) by C ell(S). Reusing and rederiving the odd source-occupation pairing bound with cell-average weights gives, for every fixed d<a, a uniform exponential moment for a random A_(N,d) satisfying mu_N(B(x,r))<=A_(N,d) r^d at ALL r<=1, including submesh scales. Its proof sums sufficiently high odd moments over dyadic cubes; constants can deteriorate as d approaches a.

Weighted exponential-moment control, without assuming independence of A and ell, therefore yields

\[
 0\le E_{q_N\otimes q_N}J_{N,\varepsilon}-\int\nu_N J_{N,\varepsilon}
 \le C_d\varepsilon^{-(3-d)}\delta_N\log(K_d/\delta_N).
\]

Under the stated source-potential convergence, shrinking resolutions with this error tending to zero give positive accepted mean contact tending to V^(-2) integral_D u_f^4. The exact unsmoothed accepted contact is zero.

The same random mass bound sharpens the restored field/charge squared transport error from epsilon^(-6) delta log^2 to `C_d epsilon^(-2(3-d)) delta log^2(K_d/delta)`. On the conditional Coulomb selector this exponent can be any fixed value greater than two. The endpoint two and uniform microscopic deleted-boundary regularity are NOT established.

For INDEPENDENT occupation pairs the exact limiting second density k(x,y)=2u_f(x)C(x-y)u_f(y)/V lies in L2. Moment saturation and the near-diagonal envelope prove L2 convergence of the finite second densities. This justifies mutual intersection local time J, including convergence of the unsmoothed independent lattice intersection `N^3 |S intersection T intersection D_N|/chi_N^2`. Its positive-probability lower bound is R_*/4. That proof uses finite independence and is not applicable to the avoiding sequential pair. Extending its uniform contact regularization to the actual sequential law is a remaining possible route to exclude the Gaussian candidate, not a completed step.

## Earlier results and obligations retained

The [occupation resolvent](../work/source-occupation-resolvent.md) identifies its single-measure Laplace functional only under the stated Gaussian sequence; [product transport](../work/overlap-product-deletion-transport.md) supplies the conditional background step. [Independent charge traces](../work/annealed-current-charge-trace.md) and the [deleted boundary layer](../work/deleted-charge-trace-boundary-layer.md) retain their original statements, with the stronger cutoff above as an additional corollary. Restoration records for prior local batches remain authoritative.

The [boundary identity](../work/boundary-prediction-and-screening.md) is still L=P-T, with nonnegative screening T and order-one original-boundary prediction under a nondegenerate source ratio. A positive averaged absorption fraction remains unproved. [FK martingale](../work/source-martingale-deletion-coupling.md), [field transport](../work/random-deleted-field-transport.md), [operator stability](../work/random-deletion-operator-stability.md), [capacity](../work/source-cluster-capacity-and-deletion.md) and [collision bounds](../work/source-cluster-collision.md) keep their precise scopes. Fresh induced-graph fields are not masked fields or current-generating replicas.

[Selected scales](../work/selected-bubble-source-scales.md) require the strict inner-growth and outer comparisons; [operator tangents](../work/overlap-operator-tangent.md) require separated covariance convergence. Infinite-state marginals are not identified with observation-sized free boxes. [Source-resolved contrasts](../work/source-resolved-contrast.md), [cubic response](../work/cubic-defect-response.md), [channel order](../work/defect-preserving-channel-order.md) and [common-posterior Bochner](../work/common-posterior-bochner.md) remain parallel approaches; the critical finite-strength response and gradient estimates are missing. Forest/strip results and other history remain linked from the [research ledger](../work/research-ledger.md).

## Verification

The new standalone [checker](../checks/check_sequential_source_packing.py) uses ten models with separate exact spin and all-multiplicity current sums on each needed induced graph. It checks the symmetric densities, physical packing mass, reversible marginals, exact meeting event, total-variation/divergence formulas, nested-loss identity, complex-phase source/background factorization, positive contact identity, independent intersection algebra and weighted odd occupation moments. See the exact [report](sequential-source-packing-checks.json), [source record](../input/sources/sequential-source-packing.json), [self-review](../work/review-sequential-source-packing.md), and [ledger](../work/sequential-source-ledger.md).

All acceptance arithmetic is integer/Fraction; complex phases are pairs of rational numbers. The final script is rerun locally and byte-compared, then replayed from its published bytes. Continuum, weak-limit and all-scale estimates rely on the written analytic proofs and explicit premises, not finite tests. Older executable suites were not rerun. No independent-agent, proof-assistant or literature-wide novelty certification is claimed. All writes are confined to this continuation unit. The original non-Gaussian conformal-limit conjunction remains unresolved.
