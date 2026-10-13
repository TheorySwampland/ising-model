# P85 — Original cap, endpoint tails and actual truncated square cost

Ising 3.3.1, 2026-10-13 UTC. This is a bounded synthesis of the accepted [CWE manuscript](original-cap-endpoint-tails-and-truncated-square-costs.md) and its [complete independent review](review-p85-original-cap-endpoint-tails-and-truncated-square-costs.md). It adds no theorem or review vote. The original problem and O1–O5 remain OPEN.

## 1. Original goal and unchanged law

The target is the prescribed infinite-volume free, zero-field critical nearest-neighbour Ising model on the cubic lattice, with fixed unit coupling. One must prove a fixed exponent \(1/2<\Delta<1\) and a fixed \(c>0\) such that \(c a^{3-\Delta}\sum_x\sigma_x f(ax)\) converges through every real \(a\downarrow0\), with all mixed Schwartz moments, to a non-Gaussian scalar conformal field satisfying the required OS/clustering and separated-correlation properties, including special conformal covariance. Actual-variance normalization is an auxiliary device and does not supply this fixed pure-power normalization.

CWE keeps the original two independent ordered generating/target priors, both complete integer currents, repeated physical marks, the target-blind nominal ordinary run, its proper observation and full ordinary completion. The actual auxiliary test current remains distinct from the true second current. The finite pre-answer physical cap \(\Lambda\) and the susceptibility \(\lambda_R\) are the original quantities, not new truncations of the initial likelihood.

## 2. Exact quantitative addition

On the original completed law let
\[
 j_F=\sum_k h_k^+a_kt_kF_k,\qquad
 \mathfrak C_F(f)=E\sum_kh_k^+a_kt_kF_k f(a_k),\qquad m=Ej_F,
\]
with the manuscript's original \(a_k=m_k\omega_k/\varpi_k\), \(0\le F_k,t_k\le1\), and zero-before-division conventions. Put
\[
 B_A=D_\tau\Lambda\sqrt{\lambda_R},\qquad
 B_J=2\sqrt{2\Lambda}\,B_A .
\]
Here the subscript on \(B_A\) denotes the allocation budget; it does not mean dependence on the threshold \(A\). CWE10–15 prove
\[
 \mathfrak C_F(a>A)\le\min(m,B_AA^{-1/2}),\qquad
 E[j_F\mathbf1_{\{j_F>B\}}]\le\min(m,B_JB^{-1/2}),
\]
and therefore \(P(j_F>B)\le\min(1,m/B,B_JB^{-3/2})\). The finite mass \(m\le\min(3,\Lambda)\) is retained; at zero mass the measure vanishes without normalization.

For each fixed \(0<\alpha<1/2\), the corresponding strong bounds are
\[
 \mathfrak C_F(a^\alpha)\le
 \frac{m^{1-2\alpha}B_A^{2\alpha}}{1-2\alpha},\qquad
 E j_F^{1+\alpha}\le
 \frac{m^{1-2\alpha}B_J^{2\alpha}}{1-2\alpha}.
\]
The endpoint is weak. No strong half-power allocation moment or strong \(L^{3/2}\) density norm is established.

For an original bounded completed weight \(0\le G_k\le1\), CWE16–18 jointly pay the actual retained square cost and removed first-power fee:
\[
 \kappa_G(A)=E\sum_kh_k^+a_k^2t_kG_k\mathbf1_{\{a_k\le A\}},
 \quad
 \kappa_G(A)\le\min(m_GA,2B_A\sqrt A),
 \quad
 \mathfrak C_G(a>A)\le B_A/\sqrt A .
\]
In particular, choosing \(A=(B_A/\varepsilon)^2\) gives removed fee at most \(\varepsilon\) and
\[
 \kappa_G(A)\le 2D_\tau^2\Lambda^2\lambda_R/\varepsilon.
\]
This analytical threshold leaves the original physical experiment unchanged. It does not cover an arbitrarily rescaled or unbounded square-cost weight.

## 3. Why the estimate applies to the actual law

P60 supplies the live-cap and exact source-quotient cancellation. Starting at the first positive supported loss, nonnegative decrements telescope to \(\sum_kh_k^+\le\Lambda\). This does not assert a cap on \(L_0\).

APT supplies the legal predictable projection: discard the bounded future mask, integrate the unread first current and genuine second-answer/count mixture with their correct sources, and only then restore the actual sampled heavy answer. The allocation threshold is predictable. After this restoration, the same-sample cap bounds its loss by \(\Lambda\min(1,\tau/A)\). QH supplies the unweighted original ordinary-lifetime tail; it is never asserted under the selected attachment law. Nonnegative layer cake then proves the displayed tails and truncation budget. All fixed-law passages precede moving \(R\), the analytical threshold or any cap schedule.

## 4. Credit, completed review and remaining gap

P60/APT/QH retain ownership of the operative original-law contracts. EL identified the older fractional-loss reduction and its nonclosure. AFC already gives strict fractional full-space estimates at an initial-likelihood cost. RADM gives a stronger endpoint in its different stated family and Gaussian envelope. GPC controls a different Gaussian prefix clock. These comparisons neither add a CWE hypothesis nor replace the actual allocation coefficient.

The sole CWE author is peer_audit_c. Plane_core_successor completed the entire noncontributor, nonblind review, with historical APT review and separate ORR authorship disclosed; c's separate ORR review is also disclosed. There was no mutual-acceptance condition or prefreeze proof/repair exchange. The author actually read and accepted the review at 05:26:01.238821 UTC. There are zero required or optional mathematical revisions, repairs, new assumptions or unresolved objections; one CWE independent vote and zero new ancestor or root votes.

Root personally received all fourteen author/reviewer/actual-acceptance core files, 2779 LF. Seventeen source bodies, 3422 LF, consist of the same root's fourteen exact prior complete readings plus three fresh complete GPC comparison readings. A further 251 LF of direct operative source passages was reread. The reviewer AFC acceptance raw404 remains a failed request; root's already closed local acceptance source is not represented as a fresh remote success. The exact frozen history is in the [formation record](../output/continuation-p85-physical-cap-endpoint-and-truncated-square-costs-2026-10-13.json).

The factor \(\Lambda^2\lambda_R/\varepsilon\) remains a real cost. This batch proves no useful unassumed balance with the deficit, no full square integrability, no positive actual mass or macroscopic response, no common-output inverse/Gram payment, and no complete P60.28 or original-goal closure. ORR and the separate failed positive-mass/O1 investigations are excluded from this theorem adoption. The next research task is to pay these original quantities without changing the prescribed model or replacing the full pure-power limit.
