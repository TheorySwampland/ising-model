# Independent review of admissible transcript mass

Research date: 2026-10-08. This nonauthor review read the complete actual [source note](admissible-transcript-mass.md), equations (1)–(19), including the final original-scale convention \(d_1(x_1,x_2)\ge\rho R\). The reviewer did not develop its atom bound, marked-record budget, or relative-deficit extension. The complete proof passes without a mathematical correction.

## Original cylinder bound

The insertion of one vertex into either allocation color contributes \(2\mathbb E\cosh(2\beta\sum\sigma)\). Degree at most six bounds the full one-site allocation odds between \(e^{-12\beta}\) and \(e^{12\beta}\). Averaging those full conditionals preserves the interval under partial allocation conditioning. Every prescribed answer in an allocation cylinder therefore has conditional probability at most \(a_\beta=1-\epsilon_\beta\), giving \(a_\beta^n\).

Given the full allocation, plus FK is free random cluster with \(q=2\) and edge parameter \(p_\beta=1-e^{-4\beta}\). Both possible full conditional opening probabilities are at most \(p_\beta\); conditional averaging and successive revelation give (3). No conditional law obtained after a source tilt enters either estimate.

For a fixed deterministic nonanticipating policy, a complete record is precisely the cylinder of its answers. Configurations agreeing with those answers produce the same successive query locations and stopping decision. A successful cylinder must contain a queried open path: otherwise fixing any compatible allocation and closing all unqueried plus edges gives a positive-probability completion without the source connection. Finite couplings and consistency of the queried open edges guarantee that completion. The admissible endpoint rule then gives at least \(d_1+1\) revealed allocation vertices and \(d_1\) distinct revealed open edges.

For a fixed record, its closed-edge restrictions can be dropped. Applying the FK bound conditional on the full allocation, and only then the original allocation-cylinder bound, proves \(a_\beta^{n(h)}p_\beta^{m(h)}\). Thus (6) does not assume finite energy for allocation bits after FK-edge conditioning. The proof counts one actual cylinder; it has no path-enumeration factor.

## Exact source probability and entropy

A successful record event is contained in \(A_{xy}\) under the original law. Dividing its probability by the exact \(q_{xy}=G_\Lambda(x,y)/2\) therefore proves (7), and summing disjoint record events proves (8). The statement excludes an exploration that simply presumes a connection because it was run under a conditioned law.

The bound on each source-conditioned atom yields
\(-\log p_h\ge k_\beta d_1-\log a_\beta+\log q_{xy}\). Its average proves (9), with the permitted zero clipping. For every positive-probability cylinder \(h\), conditioning the original measure on that event has relative entropy \(-\log\mathbb P_\Lambda(h)\). Since \(\mathbb P_\Lambda(h)=q_{xy}\mathbb P_\Lambda(h\mid A_{xy})\), averaging proves both identities in (10), including the sign of the \(\log q_{xy}\) term. Complete-record information is correctly distinguished from conditioning only on connection.

## Four marked source coordinates

The four independent prior mark weights \(\pi_{\mathbf x}\) sum to one. Their first-pair event has probability \(q_{12}=C_{12}/(2W_1W_2)\); the partner event has probability \(q_{34}\). Summing the last two marks shows that the physical marginal under the first-pair source law is exactly the original joint law tilted by \(Q_{12}^+/\mathbb E Q_{12}^+\).

For every fixed tuple, the successful record cylinder already certifies its first-pair event. This proves (12) with its retained factor \(\pi_{\mathbf x}\), even when the exploration depends on all four marks. The first two marks acquire the stated \(G_\Lambda\)-weighted distribution, while the last two retain their original independent probabilities.

Summing the fixed-record bound with these prior weights gives (13). The correct enumeration budget is \(\mathcal N_\pi=\sum_{\mathbf x}\pi_{\mathbf x}|\mathcal K_{\mathbf x}|\). A bound of \(N\) records for each tuple gives \(\mathcal N_\pi\le N\); no factor counting all endpoint tuples is introduced. The selected families are families of complete marked records, with the permitted independent-seed dependence specified later.

## Exact signed contribution

For a certified record, conditioning additionally on the source event changes nothing. Hence \(y_{\mathbf x,h}\) is the same partner-event probability under the original and source-conditioned laws once the tuple and complete record are fixed. Independent summation of all four marks gives the stated joint event probability and proves (14) with its exact factor \(2C_{12}C_{34}\).

The summands need not be nonnegative, and the source makes no conditional negative-association claim. Since \(0<q_{34}\le1\) and \(0\le y\le1\), one has \(|1-y/q_{34}|\le1/q_{34}\). The triangle inequality followed by (13) proves (15) for the actual signed contribution of the selected records. Thus the estimate concerns a portion of the original deficit, rather than the value of a separate lower certificate.

## Independent random policy

Conditioning on an external seed independent of both marks and configuration leaves all source normalizers and prior weights unchanged. Each conditional policy is deterministic, and its selected family has its own \(\mathcal N_\pi\). Averaging the per-seed mass bound and the absolute signed-contribution bound gives exactly the averaged budget stated in the source.

For a continuous seed, only the discrete query record conditional on that seed is assigned Shannon entropy. Neither an atomic mass nor discrete entropy of the seed itself is used. The full signed identity is integrated over the seed, so this extension does not insert an unjustified independence between a record and its policy.

## Critical estimate and actual deficit fraction

The primary [Duminil-Copin–Panis equation (1.7)](https://arxiv.org/html/2404.05700v2) was inspected directly. It gives the all-direction critical lower bound of order \(\|x-y\|_\infty^{-(d-1)}\), so (16) follows in dimension three, with the diagonal included by adjusting the constant. No existence of a critical exponent or stronger \(R^{-3/2}\) pointwise bound is assumed.

For fixed \(R\), the finite source union contains finitely many pairs. Monotone free-box convergence therefore supplies one sufficiently large box beyond which all their correlations are at least half their critical values. This justifies the uniform tail-of-exhaustion bounds \(q_{12},q_{34}\ge cR^{-2}\), independently of the positive weight magnitudes. The proof does not assert this lower bound for every finite box merely containing the sources.

The final manuscript keeps the original profiles and original \(R\), with separation at least \(\rho R\). Consequently all exponential factors in (17)–(19) are \(e^{-\rho k_{\beta_c}R}\), while the powers of \(R\) continue to come from the diameter bound. Equation (17) has respectively the correct \(R^2\), linear-minus-logarithmic, \(NR^2\), and \(NR^4\) forms. The two relative-entropy costs are also consistent with (10).

The accepted [source-star bound](../work/current-localization.md) includes repeated labels. Independently summing its three propagator factors over the original four marks gives \(\bar c_\Lambda\ge cR^{-6}>0\). Direct substitution of (11) gives
\[
\delta_\Lambda=\frac{\bar c_\Lambda}{4q_{12}q_{34}}.
\]
Dividing (15) by this expression cancels both original pair normalizers before any lower estimate is used. This proves the relative \(NR^6e^{-\rho k_{\beta_c}R}\) bound in (18) and the necessary budget (19). The lower bound is on the weighted enumeration budget; it does not force the same number of records at every tuple.

## Limitation and passage

The bounds are uniform in a sufficiently large finite-box tail for each fixed source scale and stated weighted budget. They therefore control limsups of the corresponding selected finite-volume contributions. The complete deficit passes through its finite spin-polynomial formula. No existence, enumeration, or convergence of an infinite-volume transcript law is used.

The admissible-history restriction is the already inspected [Lemma 3.3 and Remark 3.4](https://arxiv.org/html/2602.05886v1): endpoint allocations precede FK-edge queries. A noncertifying prefix still leaves the source event as an extra condition, while a successful cylinder makes that extra condition redundant. The source retains this distinction.

The conclusion limits the mass and actual signed contribution of complete-record families with subexponential weighted budgets. It does not limit implicit aggregation over exponentially many records, common-normalizer methods, or every adaptive exploration. It neither asserts an exponential average completion penalty nor supplies a positive critical-scale lower bound. All nineteen equations, their original-source normalization, and these limitations pass; no numerical test or new theorem was added by this review.

## Canonical transfer

The complete actual [admissible transcript budget](../work/admissible-transcript-budget.md) was read and compared with the complete source. All nineteen equations and their proof prose are preserved. The changes are the title, relative links, and source/review metadata. The canonical transfer passes without a correction or a new mathematical claim.

The transfer retains the original-law cylinder certification, positive closed-edge completion argument, allocation-first atom bound, exact source probability, and both entropy identities. Its four marked coordinates still have the original prior weights \(\pi_{\mathbf x}\), and the enumeration budget remains \(\mathcal N_\pi\), including its per-tuple and independent-seed interpretations. The actual deficit is still the signed sum (14); no positivity of individual history terms is introduced.

The canonical critical section keeps the original scale and profiles with separation at least \(\rho R\). Equations (17)–(19) retain \(\rho k_{\beta_c}R\), the absolute \(NR^4\) factor, and the relative \(NR^6\) factor after exact pair-normalizer cancellation. The large-free-box tail is taken at each fixed \(R\), selected finite-volume contributions are controlled through their limsups under the stated budget, and the mesh limit follows afterward. Neither an infinite-volume transcript law nor its convergence is asserted.

The seed remains independent of marks and configuration; continuous seeds are handled by conditioning before assigning discrete record entropy. The distinction between a noncertifying prefix and a complete cylinder implying the source event is unchanged. Implicit sums over exponentially many histories and common-normalizer calculations remain outside the obstruction.

The exact saved diff in [opposite-color-cutset-control.md](../work/opposite-color-cutset-control.md) adds one paragraph immediately after its source-conditioned-color pointer. The new paragraph accurately states the vanishing fraction for subexponential **weighted** complete-record families, the fixed-scale large-box tail and selected-contribution limsup, and the unresolved possibility of implicit exponential aggregation. It expressly avoids a general algorithm no-go claim. No other proof, source profile, hypothesis, or normalization is altered by that pointer.
