# Research status

Updated 2026-10-04. The [fixed target](../input/problem.md) remains unresolved. Critical non-Gaussianity, pure-power normalization, a unique full spin-field limit and special conformal covariance have not been established. The latest results are finite current identities, not new critical estimates.

## Latest: native contact is an exact physical even-bridge observable

The [bridge/contact theorem](../work/even-bridge-contact.md) uses a finite free zero-field ferromagnetic graph and one nonnegative source M, with V=E M^2 and delta=(3V^2-E M^4)/(2V^2). P_w is the PHYSICAL two-sourced-current law with two independently drawn source-weighted endpoint pairs, retaining all four labels. It has meeting probability delta. On its nonmeeting sector the two source components have exactly the previously defined sequential SUBPROBABILITY nu_H, of mass 1-delta. It is not the artificial diagonal-holding completion or independent augmented sampling.

For edge e={i,j}, A_e(S,T)=1_(i in S,j in T)+1_(j in S,i in T). A qualifying bridge B_e disconnects the common physical component into two parts which retain both labels of each original source pair. Cut parity forces its counts to be even in EACH current. Summing all positive even insertions gives

\[
 P_w(B_e)=\sinh^2K_e\int A_e\,d\nu_H.
\]

The coefficient is an open/closed odds ratio, not the opening probability tanh^2 K_e. Repeated labels, zero couplings, hidden source sites and loops are included. For the normalized accepted law Pi_H=nu_H/(1-delta), write c_adj=E_Pi sum_e sinh^2K_e A_e and b_sep=E_Pw[B_sep|meeting]. Then

\[
 (1-\delta)c_{adj}=\delta b_{sep},\qquad
 \delta=c_{adj}/(c_{adj}+b_{sep})
\]

when 0<delta<1 and the denominator is nonzero. Pure parity-core connection need not have any qualifying bridge, so the degenerate ratio is not used. Uniform c_adj>=c_0>0 and b_sep<=b_0 would give delta>=c_0/(c_0+b_0). Neither is proved on the critical sequence. Fixed-scale smoothed contact does not supply native adjacency.

There is an exact true-boundary-energy form. With F_j^S=E_(H minus S)[M_remaining sigma_j], padded by zero on S, the one-visit identity cancels the remaining-variance normalization and gives

\[
 E_{P_w}B_{sep}={1\over V}E_{q_H}\sum_{\{i,j\}\in E}\sinh^2K_{ij}
 [1_{i\in S}(F_j^S)^2+1_{j\in S}(F_i^S)^2].
\]

The potential is recomputed in the genuine free induced graph. This identity does not equate its boundary energy with source loss or capacity.

## Positive frozen-parity response, with the deformation fixed precisely

The [connection-flow note](../work/frozen-parity-connection-flow.md) uses the standard single-current parity/support decomposition (Lis, Lemma 3.1), rederived from the edge sums. After drawing the ORIGINAL endpoint pairs and both full parity subgraphs, all unforced union edges are conditionally independent with opening probabilities tanh^2 K_e. Multiply only these probabilities by lambda in [0,1] and let Theta(lambda) be the source-pair connection probability. Then

\[
 \Theta(1)=\delta,\quad \Theta'\ge0,\quad
 \lambda\Theta'(\lambda)=E B_{sep}(\lambda),\quad
 \delta=\Theta(0)+\int_0^1 E B_{sep}(\lambda)\,d\lambda/\lambda.
\]

Everything is a finite polynomial calculation, so no infinite-volume differentiation interchange is used. The initial value is connection in the union of parity cores. The endpoint derivative equals the boundary-energy expression above. A positive response integral or parity-core meeting lower bound would be useful, but neither is established.

The interpolation is NOT a thermal change: on one edge at tanh K=1/2, source (1,1), Theta(lambda)=7/9+lambda/18, whereas partial_K delta=1/3. A full-source path example has Theta''(1)=4/289>0 and a full-source triangle has Theta''(1)=-11/18225<0, excluding both universal curvature signs. A degree-two path with fixed repeated source pairs at opposite ends has conditional bridge count equal to its length at one fixed finite coupling. That guard excludes endpoint-uniform multiplicity bounds, not bounds after the required nonnegative-source averaging.

## Many-deletion and conditional-limit results retained

The preceding [domain-control theorem](../work/ursell-monotonicity-domain-control.md) explicitly uses the published Camia--Jiang--Newman zero-field Ursell monotonicity theorem. Genuine deletion has raw D_4^S<=D_4-2 sum_(i in S) w_i^4; the normalized ratio need not decrease. Its uniform finite-probe Gaussian approximation uses each deleted model's OWN covariance and is not a mixed-field or singular-test theorem.

[Many sequential deletions](../work/many-source-deletions.md) retain the exact accepted-packing bounds L_k<=k delta and p_k>=1-binom(k,2)delta, and the unweighted bound E[1-V_m/V]<=2m delta. Thus m_N delta_N->0 permits negligible total loss if delta_N->0. The fixed-test refresh and empirical characteristic bound m^(-1/2)+C_g(m delta)^((2a-3)/(2a)) require the stated spatial assumptions and, for the limiting law, the Gaussian candidate. Neither growing-dimensional total-variation independence nor microscopic contact continuity follows.

The [sequential pair](../work/sequential-source-packing.md) retains its exact holding-chain meeting probability and TV separation from independent sampling. [Smoothed contact and intersection local time](../work/sequential-occupation-and-contact.md) distinguish independent and sequential pairs. The native bridge identity does not remove that distinction.

The [occupation resolvent](../work/source-occupation-resolvent.md) identifies a source-weighted integrated-lifetime Brownian occupation law only under its explicit Gaussian-tangent and covariance hypotheses. [Product transport](../work/overlap-product-deletion-transport.md), [charge pairing](../work/annealed-current-charge-trace.md) and [deleted boundary layers](../work/deleted-charge-trace-boundary-layer.md) do not identify absorbing random domains. [Boundary screening](../work/boundary-prediction-and-screening.md) remains L=P-T, with the positive averaged absorption fraction unproved.

[FK source martingale](../work/source-martingale-deletion-coupling.md), [field transport](../work/random-deleted-field-transport.md), [operator stability](../work/random-deletion-operator-stability.md), [capacity](../work/source-cluster-capacity-and-deletion.md), [collisions](../work/source-cluster-collision.md), [selected scales](../work/selected-bubble-source-scales.md) and [operator tangent](../work/overlap-operator-tangent.md) retain their scopes. Infinite-state marginals are not substituted for same-size free boxes. Channel, cubic-response and common-posterior routes remain accessible through the [research ledger](../work/research-ledger.md). Historical restoration records remain authoritative.

## Verification and immediate obligation

The [new checker](../checks/check_even_bridge_response.py) runs nine models and 166 induced spin domains. It compares the entire disjoint pair law constructed from spins/connected-weight recursion with two separate current constructions: individual parity subgraphs plus decorations, and total-2K-current allocation. The final suite contains 48,492 marked parity/decoration atoms, 2,587 total-current states, 85,596 source allocations, 28 bridge/contact identities, 28 deleted-potential identities, eight exact contact/pivotal ratios and 27 response-flow checks. All current multiplicities are summed without truncation. Curvature, fixed-endpoint and thermal-derivative guards are exact.

See [report](even-bridge-response-checks.json), [sources](../input/sources/even-bridge-response.json), [self-review](../work/review-even-bridge-response.md), and [ledger](../work/even-bridge-ledger.md). Acceptance uses integers/Fraction only. The final script is rerun and the reports are byte-compared. General results rely on the full derivations and attributed primary identities; finite tests do not certify a critical limit. Other historical suites were not rerun. No independent-agent, proof-assistant or literature-wide novelty claim is made.

The next substantive task is a source-current-specific estimate on native adjacency and conditional bridge multiplicity, or a positive integral of the frozen-parity response. These are not implied by the existing weak Brownian occupation statements. The original four conformal-limit obligations remain unproved. All writes stay inside this continuation unit.
