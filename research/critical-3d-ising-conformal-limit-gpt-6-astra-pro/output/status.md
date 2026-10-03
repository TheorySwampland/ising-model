# Research status

Updated 2026-10-04. The [fixed target](../input/problem.md) remains unresolved. Critical non-Gaussianity, pure-power normalization, a unique full spin-field limit and special conformal covariance have not been established. This batch proves finite physical comparisons and network bounds, not a positive critical meeting estimate.

## Latest: odd cores already carry a fixed fraction of the physical defect

The [source-pairing theorem](../work/parity-core-source-comparison.md) uses the physical two-sourced-current law with the SAME nonnegative source in all four endpoint slots. With V=E M^2 and delta=(3V^2-E M^4)/(2V^2), let theta_odd be meeting in the UNION of the two odd-edge graphs. All odd loops and repeated endpoint marks are retained. Then

\[
 \boxed{\tfrac23\delta\le\theta_{\rm odd}\le\delta.}
\]

The stronger raw four-label statement sums the three channels ab|cd, ac|bd, ad|bc and bounds that sum between -u_4 and -3u_4/2. Those channels carry their ORIGINAL pair partition factors, not equal normalized conditional probabilities. The proof fixes a total current and counts distinguishable red/blue link allocations. Each channel has the same fiber size. Total-odd components contain either all four formal marked occurrences or two each; in the latter case the two crossing pairings force odd-union meeting. Symmetric positive source summation yields the displayed comparison.

This is false for a single arbitrary fixed channel: repeated pairs at opposite ends of a path have empty odd graphs but positive full connection. Two-thirds is sharp for that total-current fiber after three-pairing symmetrization; no sharpness claim for every fully source-averaged model is made. Signed sources, unequal replica couplings and mixed boundary fields are not imported into the theorem.

The previous frozen-parity flow now lies between 2delta/3 and delta at EVERY interpolation value. Its integrated optional response is at most delta/3, not a pointwise derivative bound. Thus delta_N tends to zero if and only if theta_odd,N does. A positive critical odd-union meeting lower bound remains missing; the union event is not automatically the direct intersection of two individually marked odd components.

For ANY valid positive optional-cut truncation with conditional disconnected mean c_m,

\[
 (1-\delta)c_m\le\delta-\theta_{\rm odd}\le\delta/3,
 \qquad\boxed{\delta\ge3c_m/(1+3c_m).}
\]

This improves the earlier comparator only after the complete physical nonnegative-source average. It must not be applied to an arbitrary frozen Bernoulli base by itself.

## Minimum cuts maximize the finite-order expansion

The [cut-allocation theorem](../work/optimal-cut-allocation.md) permits any normalized probability kernel on terminal BONDS of each connected support after contracting every forced component. During insertion, evaluate the rule on the reconstructed connected support, with the same frozen marks. The exact weighted bijection is

\[
 E[1_{dis} W_m^\kappa]
 =E[1_{conn,\ A\ne D}\,\kappa_\Omega\{|F|\le m\}].
\]

Choose the rule supported on minimum-cardinality terminal cuts. These cuts have two connected sides. For every m its left side is exactly P(A!=D, 1<=lambda<=m), where lambda is the minimum number of optional edges separating the terminals. This simultaneously dominates every normalized bond-allocation truncation, including every harmonic metric. Optimality is confined to this defined class of allocations.

The first term assigns bridge e weight a_e/[a_e+b_S(A,i)+b_T(j,D)], where b_S and b_T sum the weights of genuine access bridges in the separate occupied components. Multiplication by opening odds and summation over absent interface edges gives W_1. There is no access-resistance penalty from cyclic parts. Its mean mass is exactly the probability of connection with at least one terminal bridge. An arbitrary network followed by an indispensable tail therefore has an exact first-order expansion.

A chain of L bundles of n optional parallel edges followed by a tail, all at probability p, has connection p[1-(1-p)^n]^L. For n of order log L with sufficient coefficient, optimized first order tends to p while harmonic first order tends to zero. The quotient has a bounded-degree planar forced-cycle lift. This is a valid conditional-base example, not a statement about the probability of that base in critical full boxes.

On the cubic Bernoulli cell at p=1/9 and empty base, opposite-terminal minimum cuts have order at most three. All connection mass is therefore in the first three terms, with numerators 2309016960, 4731312, 1457 over denominator 282429536481. The old harmonic allocation had positive terms through order six. This fixture is not the full Ising parity/source average.

## A correct conditional tail certificate

The exact omitted mass is r_m=P(A!=D, lambda>=m+1). Conditional on a frozen base B, integer maxflow identifies this event with m+1 edge-disjoint optional paths. The attributed BK PRODUCT inequality gives

\[
 r_m\le\eta_m:=E[1_{A\ne D}\theta_B^{m+1}],
\]

where theta_B is connection probability in the conditional decoration experiment. Together with theta=theta_0+(1-theta)c_m^*+r_m this gives the finite interval

\[
 \frac{\theta_0+c_m^*}{1+c_m^*}\le\theta
 \le\min\left(1,\frac{\theta_0+c_m^*+\eta_m}{1+c_m^*}\right).
\]

A further uniform conditional bound theta_B<=u<1 gives the sharper upper expression [c_m^*+(1-u^m)theta_0]/[1+c_m^*-u^m]. Such a critical uniform u is not supplied. Large forced cores may have many outgoing optional edges.

One MUST average the conditional powers. For 409 independent copies of a homogeneous square with tanh K=1/3 and equal positive sources, delta=503/327200 but r_1=99/41881600>delta^2. This is a full-source fixed-coupling bounded-degree counterexample to using a global power. It does not refute conditional BK or a special connected critical-model bound.

## Previous work and original obligations retained

The [harmonic expansion](../work/harmonic-cut-expansion.md), [electrical contact](../work/electrical-source-contact.md), [even-bridge identity](../work/even-bridge-contact.md) and [frozen flow](../work/frozen-parity-connection-flow.md) remain valid. The new cut policy improves their truncation allocation and the source-pairing comparison identifies the fraction outside the optional hierarchy; neither gives a positive critical contact expectation.

The [published Ursell input](../work/ursell-monotonicity-domain-control.md) concerns unnormalized zero-field defects, not normalized ratios or mixed boundary fields. [Many deletions](../work/many-source-deletions.md) keep their linear loss budgets and conditional empirical refresh. [Sequential occupation/contact](../work/sequential-occupation-and-contact.md) keeps the microscopic avoidance and total-variation obstruction. A fixed-test Brownian occupation limit does not identify the present marked parity-core geometry.

The [occupation resolvent](../work/source-occupation-resolvent.md), [product transport](../work/overlap-product-deletion-transport.md), [charge pairing](../work/annealed-current-charge-trace.md), [deleted boundary layer](../work/deleted-charge-trace-boundary-layer.md), [FK coupling](../work/source-martingale-deletion-coupling.md) and [boundary screening](../work/boundary-prediction-and-screening.md) retain their hypotheses. Gaussian candidates are assumptions; source-induced complements are not masked fields or asserted Dirichlet limits. The averaged absorption and singular trace estimates remain unproved.

[Selected scales](../work/selected-bubble-source-scales.md) require their strict inner-growth premise; [operator tangents](../work/overlap-operator-tangent.md) require separated covariance convergence. Infinite-state marginals are not same-size finite free boxes. The earlier channel, posterior and other approaches remain accessible through [the research ledger](../work/research-ledger.md). Historical restoration records remain authoritative.

## Verification and next mathematical estimate

The [new checker](../checks/check_parity_core_and_min_cuts.py) verifies nine physical models by direct spin moments, independent source-parity sums and untruncated total-current classes. It checks 337 raw four-label inequalities, 9260 conditional pairing fibers, 40986 red-parity assertions, 235 distinguishable-copy fixtures and 2587 exact total-current classes. Separate minimum-cut vertex partitions and integer maxflow agree in 9873 cases; 26564 disconnected insertions match connected allocations, with 13506 bridge-tree checks and 2769 truncation/tail checks. There are 450 complete conditional reliability identities. Three independent binomial bundle calculations check the asymptotic example's finite formula.

See [report](parity-core-and-min-cuts-checks.json), [primary source record](../input/sources/parity-core-min-cuts.json), [self-review](../work/review-parity-core-min-cuts.md), and [ledger](../work/parity-core-cut-ledger.md). All acceptance arithmetic is integer/Fraction. Source currents are summed over all multiplicities; the small distinguishable-link enumeration is a separate algebraic fixture. BK and switching are attributed primary inputs, not certified as all-size theorems by regressions. The final script and report are locally rerun and clean-replayed; older suites are not claimed rerun. No independent-agent, proof-assistant or literature-wide novelty certification is claimed.

The immediate critical task is a positive odd-union meeting estimate, or a nonvanishing controlled-order optimized contact expectation. Correct tail control is useful bookkeeping but not that lower estimate. The non-Gaussian, pure-power, unique conformal-limit conjunction remains unproved. All writes stay in this continuation unit.
