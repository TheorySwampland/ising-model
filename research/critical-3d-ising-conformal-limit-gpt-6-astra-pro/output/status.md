# Research status

Updated 2026-10-03. The [fixed critical-lattice proposition](../input/problem.md) remains unresolved. This unit has not established pure-power normalization, unique full field convergence, non-Gaussianity or special conformal covariance for the specified critical model. Auxiliary theorems and obstructions are not completion of that conjunction.

## Latest positive result: full binary posterior dissipation and an even-gap class

The [binary spectral-flow theorem](../work/binary-spectral-flow.md) proves, for an arbitrary sign-vector input, centered square-integrable target H and independent binary noise of mean sqrt(q),

\[
 q I_H'(q)=\mathcal E_q(f_q),\qquad
 f_q=\mathbb E[H\mid U_q],\qquad
 \mathcal E_q(f)=\frac14\sum_i\mathbb E_{p_q}[f(U_q^i)-f(U_q)]^2.
\]

Here p_q is the COMPLETE output law. The reversible flip rate is `(p_q(u)+p_q(u^i))/(4p_q(u))`. It is not the latent Ising generator or exactly the heat-bath generator. The latter's form satisfies `E_HB<=E_q<=(1-q)^(-1) E_HB`. Exact covariance/Dirichlet matrices on all Walsh features are also given, with no global inverse-norm estimate.

For a latent-sign mixture `U_i=R Z_i`, where R is fair and Z_i are independent signs of means a_i, put A_0=sum a_i^2. If A_0<=1/4, EVERY even output function satisfies `E_p(f)>=(2-3A_0) Var_p(f)`, so the full even gap is at least 5/4. Arbitrary functions have gap at least 1-A_0. The proof keeps the hidden sign, transfers even functions to a biased product measure, and bounds the first product-chaos component rather than assuming it vanishes.

For noised overlaps on a finite star, A_0 is at most the weighted overlap covariance norm Lambda(q). Thus Lambda(q)<=1/4 gives the same full even gap, with heterogeneous couplings, strengths and optional noisy hub observation. Product spectral decomposition also covers arbitrarily many independent such blocks. The full even sector includes products of TWO odd block functions; omitting them would give an incorrect tensorization. For m>=2 independent edge blocks with output pair correlation r, the exact full even gap is 2/(1+r), although their uncentered inverse-Gram norm grows as (1-r)^(-m).

For the nonnegative Ising source M, retain V=E M^2, D_4=3V^2-E M^4, A=sum_D(E[M sigma_i])^4, B=||G circ G||, and r=A/(BV^2). A binary even gap gamma>1 on [alpha/B,tau/B] implies

\[
 \frac{D_4}{V^2}\ge \frac{2\alpha r}{1+\alpha}-4(\alpha/\tau)^\gamma.
\]

A suitable positive source ratio and sufficiently small fixed alpha would give non-Gaussianity. Conversely a vanishing-defect sequence with positive source ratio forces its actual source posterior to have Rayleigh quotient at most 1+delta somewhere on a fixed inverse-bubble window. The needed gap is NOT proved for the critical cubic model. A binary information comparison does not transfer a binary spectral gap to a Gaussian spectral gap.

## A complete square-free source inequality, and why its sum is still insufficient

The [square-free theorem](../work/squarefree-source-bound.md) proves for arbitrary sign inputs and centered targets

\[
 I_H(U)\le\sum_{\varnothing\ne S\subseteq D}
 \kappa(H,(X_i)_{i\in S})^2\prod_{i\in S}\frac{q_i}{1-q_i},\qquad q_i<1.
\]

Every S has distinct indices. The finite sum controls all measurable binary prediction, and independent spectators cancel exactly in its mixed generating ratio. A complete conditional-noise Gram inequality justifies the bound for signed multilinear functions. It is not an unproved infinite cumulant expansion.

Nevertheless a star with m leaves, fixed edge tanh coupling t, leaf observations, and source M=sigma_0+sigma_1 has distinct-site mixed cumulants `gamma_S=d b^(|S|-1) kappa_|S|(R)` for sets containing leaf 1, with b=t^2 and d=2t(1-t^2). At fixed qB=alpha>0 its finite majorant diverges as m grows, even though q^2 B A stays constant and actual source information is O(1/m). The explicit 241-leaf certificate has t=1/2 and q=1/64: one size-240 term exceeds 10^50 while actual information is below 45/21824<1/400. This is a failure of the majorant, not of the desired information inequality. The star has growing degree and is not the critical model.

The same star DOES satisfy the new full even-gap bound. This exhibits a successful retention of collective normalization where independent coefficient bounds fail. The two results do not conflict.

## Earlier exact reductions retained

[Gaussian/binary bracketing](../work/binary-channel-bracketing.md) bounds all measurable Gaussian prediction by binary experiments with q_-(s)=E tanh^2(s+sqrt(s)Z) and q_+(s)=(exp(4s)-1)/(exp(4s)+3), with no dimension factor or discarded output tail. Both are s+O(s^2), but parameter proximity alone is not an information-error estimate. The lower bracket equals square-free local-feature projection; continuous amplitude flags can retain more information.

The [binary source inverse](../work/binary-ising-source-reduction.md) is exactly b^T Mcal^(-1)b over all even subsets including the empty set. Resummed pair prediction has the all-graph bound `I_pair<=2 Lambda(q) Acal(q)/(1-q_*)^2`. The complete small-Lambda bound `b^T Mcal^(-1)b<=K Lambda(q) Acal(q)` remains unproved on the relevant critical sequence. Spectator inverse norms can grow exponentially while actual information is constant, and weak leaves give an exact graphical realization without solving this bound.

The [critical channel-scale result](../work/critical-binary-channel-scales.md), using the checked Duminil-Copin--Panis bubble theorem and a finite-window Rayleigh count, proves B_N>=c sqrt(log N) for growing cubic marginals of the INFINITE critical free state. This does not prove B_N comparable to N or the same lower bound for a finite free measure bounded by exactly that cube. The critical source ratio and full information estimate remain separate.

The [polynomial hierarchy](../work/polynomial-cumulant-hierarchy.md) controls each finite degree, but its repeated-index infinite majorant diverges even at fixed positive strength on one edge. The [quadratic bound](../work/quadratic-overlap-information.md) gives a restricted Gaussian quadratic gap of at least 10/7, not a full even gap. The [pure fourth-cycle theorem](../work/overlap-fourth-cycle-control.md) controls the complete pure overlap fourth tensor by 36 tr(C^4). Its [critical application](../work/critical-fourth-cycle-scales.md) yields uniform control at alpha/N; an inverse-bubble application still needs its stated extra input. Pure overlap and mixed source tensors are distinct.

The [Gaussian gap criterion](../work/even-spectral-gap-criterion.md), [microscopic covariance criterion](../work/even-channel-curvature-criterion.md), [determinant field domain](../work/overlap-determinant-stability.md), [covariance inflation](../work/overlap-covariance-inflation.md) and [operator amplification](../work/overlap-operator-amplification.md) retain their exact hypotheses. The deterministic field domain remains too small for the old worst-field criterion; the broader-graph obstructions do not negate the homogeneous critical target.

[Readout admissibility](../work/gaussian-readout-admissibility.md), [optimal completion](../work/optimal-gaussian-completion.md), [terminal compression](../work/terminal-compression-comparison.md), [partition dilation](../work/partition-dilation-balanced-squares.md), [overlapping-cycle certificates](../work/overlapping-cycle-obstructions.md), [star/attachment bounds](../work/weighted-star-tree-attachments.md), [source recursion](../work/tree-source-message-recursion.md), and [tree/cycle comparison](../work/cycle-syndrome-information-comparison.md) retain their stated finite-model scope.

## Verification and immediate gap

Both new scripts were run and rerun locally, with byte-identical reports. The [square-free report](squarefree-source-bound-checks.json) contains 214 partition/triangular cumulant checks, 20 complete Gram/inverse checks, three spectator comparisons, four original-replica star comparisons, 56 distinct-site star cumulant checks and three large-star certificates. The [spectral-flow report](binary-spectral-flow-checks.json) contains 33 exact flow identities, 7,025 Gram/Dirichlet entries, 33 heat-bath checks, 16 fourth-defect checks, nine full latent-sign parity certificates, three product-block checks, 12 exact edge-block spectra and 18 rational criterion checks. These tests are exact rational regressions, not critical-gap certifications. Earlier suites were not rerun in this batch.

See the [latest ledger](../work/squarefree-binary-ledger.md) and the linked [square-free](../work/review-squarefree-source-bound.md) and [spectral](../work/review-binary-spectral-flow.md) self-reviews. No independent-agent, proof-assistant or literature-wide novelty claim is made. Historical local-only publication statements remain superseded by the [first](../input/restored-batches-2026-10-03.json) and [second](../input/restored-continuation-B-2026-10-03.json) mappings.

The next estimate must retain collective posterior normalization while handling DEPENDENT hidden modes and varying geometry in the critical cubic model. Conditioning on geometry adds variance that the one-sign proof does not control. A critical even-gap window, a source-specific posterior Rayleigh bound, or a direct complete source-information bound is still needed. The full continuum construction and special-conformal obligations remain separate. The predecessor and every path outside this unit are unchanged.
