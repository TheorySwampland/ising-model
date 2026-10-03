# Research status

Updated 2026-10-04. The [fixed target](../input/problem.md) remains unresolved. Critical non-Gaussianity, pure-power normalization, a unique full spin-field limit and special conformal covariance have not been established. The latest work proves finite network/current identities and lower comparators, not a size-uniform critical estimate.

## Latest: positive harmonic cuts replace raw bridge multiplicity

The [network theorem](../work/harmonic-cut-expansion.md) conditions on the complete forced-edge base and contracts every forced component. Optional edges are independent with probabilities p_e<1. Auxiliary positive resistances are fixed before their support is sampled. Each connected support with distinct terminal cores has a unique unit harmonic voltage; almost every voltage level cuts it into exactly two connected sides. The interval weights of all such cuts sum to one.

For a disconnected support with marked components S,T, insert a nonempty subset F of their absent interface edges and calculate its harmonic voltage v^F. Set d_F=[min_T v^F-max_S v^F]_+. For any mixture of frozen bases,

\[
 \theta-\theta_0=E[1_{disconnected}\sum_{\varnothing\ne F\subset E(S,T)}
                     d_F\prod_{e\in F}p_e/(1-p_e)].
\]

Here theta_0 is connection already present in the forced base. The change of measure is a finite insertion/deletion bijection. Every cut order separately has a nonnegative contribution; this is not a Taylor expansion and makes no curvature assumption. The full expression is independent of the auxiliary metric, although its truncations may depend on it.

## Physical source application and concrete lower criteria

The [application](../work/electrical-source-contact.md) uses the PHYSICAL two-sourced-current law with both nonnegative-source-weighted endpoint pairs. Its frozen base consists of both complete parity subgraphs, with repeated endpoint marks retained. Optional union edges have p_e=tanh^2 K_e and odds sinh^2 K_e. At this physical endpoint theta=delta=D_4/(2V^2). The conditional disconnected law tilde-Pi retains endpoints, parities and internal supports; its coarse component-set marginal is the earlier accepted law Pi, not independent augmented sampling.

Let W_k be the sum above restricted to |F|=k and c_m=E_tildePi sum_(k<=m) W_k. Then, for delta<1,

\[
 \delta=\theta_0+(1-\delta)E_{\widetilde\Pi}\sum_{k\ge1}W_k,
 \qquad \delta\ge(\theta_0+c_m)/(1+c_m)\ge c_m/(1+c_m).
\]

The unnormalized formula is used when disconnection has zero probability. A positive lower bound on any finite c_m would give a positive physical defect without a separate conditional bridge-count bound. That critical lower bound is NOT proved.

The single-edge term has the explicit weight

\[
 W_1=\sum_{e=ij\in E(S,T)}\sinh^2K_e\,
 {r_e\over R_S(A,i)+r_e+R_T(j,D)},
\]

where A,D are the terminal parity cores and the access resistances are measured inside the separate occupied components after all forced contractions. Its unnormalized expectation is the mean fraction of total effective resistance on pair-separating bridges. That fraction is at most one in every connected configuration. On forests the single-edge term is exact even if the raw number of separating bridges is arbitrarily large. A fixed repeated-endpoint path of length L gives the exact connection probability p^L, not L p^L. This removes that multiplicity loss, not the possibility of growing raw bridge count.

At unit resistances, writing C_0 for accepted weighted adjacency and C_R for its contact-weighted sum of access resistances yields c_1>=C_0^2/(C_0+C_R) when C_0>0. Shortest optional-edge paths give another explicit criterion: if a_L is the accepted weighted adjacency restricted to contacts within combined optional distance L from the two cores, then

\[
 \delta\ge[(1+L)\theta_0+a_L]/(1+L+a_L).
\]

On a vanishing-defect sequence every fixed-L a_L must tend to zero. Neither a critical lower bound on a_L nor a contact-weighted resistance estimate is known here. These marked parity-core quantities are not determined by weak augmented occupation limits or fixed macroscopic smoothed contact.

## Positive cyclic corrections and scope guards

For an opposite-corner square with empty forced base and optional probability p, the exact connection mass is 2p^2-p^4. Single-edge cuts give 2p^2-2p^4; two-edge cuts contribute the missing positive p^4. The fully open square has no bridge, so omitting higher cuts would lose a real contribution. This conditioned Bernoulli example is distinct from a complete physical Ising source average; the checker also treats nine complete source mixtures, including cycles and shared squares.

All formulas extend to the earlier frozen-parity interpolation p_e=lambda tanh^2 K_e by using its current odds and actual disconnected law. This is not thermal differentiation. The maximum principle, independent product reweighting and finite current identity are the inputs. Electrical resistances are auxiliary, not a Gaussian Dirichlet law for Ising deletion. Choosing resistance from the full optional support would require another proof. Omitting nonterminal forced contractions would allow inadmissible parity-changing cuts.

## Earlier results and original obligations retained

The [even-bridge theorem](../work/even-bridge-contact.md) and [positive connection flow](../work/frozen-parity-connection-flow.md) remain valid, including their exact boundary-potential expression and curvature guards. Their raw identity (1-delta)c_adj=delta b_sep is not declared to have a bounded b_sep. The new hierarchy is an alternative lower-bound route.

The [published Ursell input](../work/ursell-monotonicity-domain-control.md) controls unnormalized fourth defects under genuine zero-field deletion, not normalized ratios or mixed boundary fields. [Many deletions](../work/many-source-deletions.md) retain their linear physical-loss budgets and conditional fixed-test empirical refresh. [Sequential occupation/contact](../work/sequential-occupation-and-contact.md) retains microscopic avoidance and total-variation obstructions despite weak independent occupation limits.

The [occupation resolvent](../work/source-occupation-resolvent.md), [product transport](../work/overlap-product-deletion-transport.md), [charge pairing](../work/annealed-current-charge-trace.md), [deleted boundary layer](../work/deleted-charge-trace-boundary-layer.md), [FK coupling](../work/source-martingale-deletion-coupling.md), and [boundary screening](../work/boundary-prediction-and-screening.md) keep their precise hypotheses. A Gaussian candidate remains a hypothesis. Brownian occupation convergence is not path, parity-core or absorbing-domain convergence. The averaged absorption gap and singular boundary regularity remain unresolved.

[Selected scales](../work/selected-bubble-source-scales.md) retain their strict growth assumptions; [operator tangents](../work/overlap-operator-tangent.md) require separated covariance convergence. Infinite-state marginals are not replaced by same-size free boxes. The earlier channel and common-posterior approaches and restoration records remain accessible through [the research ledger](../work/research-ledger.md).

## Verification and next task

The standalone [checker](../checks/check_electrical_contact_expansion.py) verifies 174 full reliability identities order by order, 11,857 connected harmonic cuts, 16,610 disconnected insertions and 10,579 exact Dirichlet solves. Nine physical models supply 4,679 marked source-parity pairs and 210 coarse packing atoms, checked against direct spin moments and an independent induced-spin partition recursion. Separate Bernoulli checks include the cubic cell's complete 4,096 supports, forced contractions, unequal metrics and positive higher-cut terms. The cubic check is not an exhaustive all-parity Ising calculation on that cube.

See [report](electrical-contact-expansion-checks.json), [sources](../input/sources/electrical-contact-expansion.json), [self-review](../work/review-electrical-cuts.md), and [ledger](../work/electrical-cut-ledger.md). All acceptance arithmetic is integer/Fraction, with no rounded eigenvalues or current cutoff. The final script is rerun and byte-compared. General statements rest on the written proofs, not finite extrapolation; other historical suites are not claimed rerun. No independent-agent, proof-assistant or literature-wide novelty certification is claimed. Only this continuation unit changes.

The immediate new target is positive electrical contact at some controlled finite cut order, or contact in bounded decoration neighborhoods of the parity cores. The original four conformal-limit obligations remain unproved.
