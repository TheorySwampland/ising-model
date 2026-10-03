# Research status

Updated 2026-10-03. The [fixed mathematical target](../input/problem.md) remains unresolved. Critical non-Gaussianity, pure-power normalization, a unique full spin-field limit and special conformal covariance have not been established. A vanishing-defect Gaussian candidate is an explicit hypothesis in the applications below, not an established branch of the actual model.

## Latest: a published raw-cumulant input replaces square-root loss propagation

The [domain-control note](../work/ursell-monotonicity-domain-control.md) explicitly adds Camia--Jiang--Newman, arXiv:2207.12247v2, Theorem 1 (7): correctly signed zero-field ferromagnetic Ursell functions are increasing in every coupling, including repeated source labels. This is an external theorem, not claimed as new or independently certified by finite tests. Its pair-interaction, zero-field and nonnegative-source scope is retained.

For original positive-source variance V and raw fourth defect D_4, genuine free deletion of any S satisfies

\[
 0\le D_4^S\le D_4-2\sum_{i\in S}w_i^4\le D_4,
 \qquad 0\le m_4-m_4^S\le3[V^2-(V^S)^2].
\]

Turning off incident edges first leaves independent source spins at removed vertices; their fourth cumulants are not discarded. The NORMALIZED defect can increase, as two independent spins with delta=1/2 and one remaining spin with delta^S=1 demonstrate. No mixed-field, signed-source, overlap-law or sourced-current monotonicity is inferred.

For real |h_i|<=c w_i, the finite Wick-deficit inequality and this input also give a bound uniform over every induced deleted graph:

\[
 |E_{H\setminus S}e^{itM_h}-e^{-t^2 V_h^S/2}|
 \le(c^4t^4D_4/16)e^{c^2Vt^2/2}.
\]

The comparison Gaussian has the actual deleted variance. This is uniform finite-probe characteristic control, not an identification of deleted covariances or a statement about the entire microscopic law. Singular charges with growing envelope constants are outside this uniformity.

## Arbitrary accepted packings and a longer unweighted process

The [many-deletion theorem](../work/many-source-deletions.md) keeps the original V normalization in the k-step subprobability

\[
 \nu_k=\prod_{j=0}^{k-1}(V_{A_j}/V)q_{A_j}(dS_{j+1}),
 \qquad A_j=H\setminus\bigcup_{i\le j}S_i.
\]

Current factorization makes it exchangeable. Write p_k=int nu_k and L_k=int nu_k[1-V_(A_k)/V]. The exact recurrences imply

\[
 \boxed{L_k\le k\delta,\qquad p_k\ge\max(0,1-\tbinom{k}{2}\delta),
 \quad\delta=D_4/(2V^2).}
\]

The coefficients are first-order sharp on independent equal-weight spins. At k=2 this improves the previous bound 2delta+2sqrt(15)sqrt(delta) to 2delta. Each accepted one-coordinate marginal is within 1-p_k in total variation of q_H; the joint law is not thereby independent. Zero-variance remainders have zero continuation mass.

For the DIFFERENT unweighted procedure which always samples q_(A_j) in the current remainder, let V_j be its remaining source variance and absorb the process when V_j=0. Its exact drift is

\[
 E[V_j^2-V_{j+1}^2\mid\mathcal F_j]
 =D_4(A_j)-E[(V_j-V_{j+1})^2\mid\mathcal F_j].
\]

Consequently

\[
 \boxed{E[1-V_m/V]\le\min(1,2m\delta),\qquad
 P\{\max_{j\le m}(1-V_j/V)\ge\varepsilon\}
 \le\min(1,2m\delta/(2\varepsilon-\varepsilon^2)).}
\]

These finite results need no Gaussian tangent, exponent or field-law assumption. They permit m_N=o(delta_N^(-1)) actual deletions with vanishing mean loss if delta_N tends to zero. The accepted packing's near-unit acceptance instead needs k_N^2 delta_N->0. These two laws and two step-count regimes are not conflated.

Under the earlier plateau and covariance envelope, one application of the FK coupling to the FULL deleted union gives squared local H^(-s) field error at most C(2m delta_N)^eta, eta=(a+2s-3)/a. Tested replica-product error is at most C_g(2m delta_N)^beta, beta=(2a-3)/a. The fresh remaining field is coupled to an original field independent of the entire history. This is not a statement about the replicas that generated a current.

## Fixed-test refresh for a growing population: conditional application

Retain the selected envelope with a>3/2 and a fixed bounded occupation test g. The original-normalized colored-source identity, raw defect monotonicity and product transport give, for ANY induced remainder with loss l,

\[
 |\phi_{H\setminus U}(g)-\phi_H(g)|\le C_g(l^r+\delta^r),
 \qquad r=(2a-3)/(2a),
\]

provided the ORIGINAL overlap characteristic function at that fixed g is bounded away from zero. No division by the remainder's source variance is used. Under the specified Gaussian candidate assumptions the characteristic denominator has the strictly positive determinant limit, so this fixed-test condition holds.

For m successive unweighted components, bounded complex martingale differences then prove

\[
 E\left|m^{-1}\sum_{j=1}^m e^{i\mu_{S_j}(g)}-\phi_H(g)\right|
 \le m^{-1/2}+C_g(m\delta)^r.
\]

Thus when m_N->infinity and m_N delta_N->0, empirical characteristic averages converge to those of the identified single-occupation law. Any FIXED number of deterministic stages up to m_N has the independent limiting occupation laws. In the Coulomb candidate they are the previously identified source-weighted integrated-lifetime Brownian-bridge occupations. No growing-dimensional total-variation independence, path convergence, support convergence or contact continuity is claimed. The existing two-component microscopic TV obstruction remains valid.

The exact two-component fixed-test factorization also improves from O(delta^(beta/4)) to O(delta^(beta/2)). These constants still depend on the fixed test; a singular contact mollifier cannot be substituted with an unstated uniform bound. The elementary source-size inequality delta>=V/(sum w)^2 gives delta_N>=c chi_N/N^3 for the normalized smooth source, so m_N delta_N->0 already stays below the naive volume-filling scale. It is not a positive continuum-defect lower bound.

## Earlier results and unresolved directions retained

The [sequential pair](../work/sequential-source-packing.md) still has the exact physical meeting probability delta under its reversible, dependent coupling. Its accepted law has TV distance equal to the independent collision probability from the product law. [Smoothed contact](../work/sequential-occupation-and-contact.md) and independent intersection local time keep their explicit limits and the failure of automatic microscopic transfer. The all-scale occupation-mass coefficients and improved charge-trace spatial exponents are unchanged.

The [occupation resolvent](../work/source-occupation-resolvent.md) identifies a unique restricted law ONLY under the stated Gaussian-tangent, separated-covariance and moment hypotheses. [Product transport](../work/overlap-product-deletion-transport.md), [independent charge pairing](../work/annealed-current-charge-trace.md) and [deleted boundary layers](../work/deleted-charge-trace-boundary-layer.md) do not identify an absorbing random-domain limit.

The [boundary identity](../work/boundary-prediction-and-screening.md) remains L=P-T: original-boundary prediction can be canceled by mixed-field screening. CJN's zero-field theorem does not give a screening bound at those mixed fields. [FK martingale](../work/source-martingale-deletion-coupling.md), [local field transport](../work/random-deleted-field-transport.md), [operator stability](../work/random-deletion-operator-stability.md), [capacity](../work/source-cluster-capacity-and-deletion.md), [collisions](../work/source-cluster-collision.md), [selected scales](../work/selected-bubble-source-scales.md) and [operator tangent](../work/overlap-operator-tangent.md) retain their scopes. In particular the strict inner-growth condition is not proved on every critical scale, and infinite-state marginals are not same-size free boxes.

[Source-resolved contrast](../work/source-resolved-contrast.md), [cubic response](../work/cubic-defect-response.md), [channel order](../work/defect-preserving-channel-order.md) and [common-posterior Bochner](../work/common-posterior-bochner.md) remain parallel routes. A physical positive-defect/contrast lower bound, singular boundary/contact estimate or averaged absorption gap is still missing. Pure-power normalization, full-limit uniqueness and special conformal covariance are independent obligations. Historical restoration mappings remain authoritative; other history is linked through [the research ledger](../work/research-ledger.md).

## Verification

The new [checker](../checks/check_monotone_source_packing.py) treats ten finite models and 230 induced domains, with 3,815 repeated-label Ursell comparisons, 28 exact coupling derivatives, 5,628 signed Wick-coefficient checks and twelve characteristic-series coefficient identities. It independently sums 4,776 current support/parity states, checks 856 connected-weight factorizations, enumerates 3,115 ordered packing atoms and 9,832 exchangeability equalities, and separately checks 249 squared-variance drifts and 174 stopping bounds for the unweighted remainder chain. Current multiplicities are summed without cutoff. Independent-site examples check sharp coefficients and the normalized-monotonicity guard.

See [report](monotone-source-packing-checks.json), [primary input record](../input/sources/ursell-monotonicity-packing.json), [self-review](../work/review-monotone-source-packing.md), and [ledger](../work/monotone-packing-ledger.md). All acceptance arithmetic is integer/Fraction. Final reports are rerun locally and byte-compared. The new limit and empirical statements rely on their written proofs and explicit assumptions; finite tests do not certify the CJN theorem or a critical scaling limit. Older suites were not rerun. No independent-agent, proof-assistant or literature-wide novelty certification is claimed. All changes stay inside this continuation unit.
