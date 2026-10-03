# Research status

Updated 2026-10-03. The [fixed critical-lattice proposition](../input/problem.md) remains unresolved. Pure-power normalization, unique full field convergence, non-Gaussianity and special conformal covariance have not been established by this unit. Auxiliary comparisons and method obstructions do not settle that conjunction.

## Latest: the complete microscopic Gaussian experiment has an exact binary bracket

[Full channel bracketing](../work/binary-channel-bracketing.md) proves, for any dependent sign-vector input and any square-integrable target,

\[
 I_H(B_{q_-(s)}^{\otimes D})\le I_H(\sqrt{s}X+Z)
 \le I_H(B_{q_+(s)}^{\otimes D}),
\]

where B_q has squared reliability q, `q_-(s)=E tanh^2(s+sqrt(s)Z)` and `q_+(s)=(exp(4s)-1)/(exp(4s)+3)`. Coordinate-dependent strengths are allowed. The comparison controls all measurable prediction and has no dimension factor or discarded-tail error. It follows from the exact arbitrary-prior gain `c^2 E[A/(1-m^2 A)]`; its optimal binary endpoints are `E A` and `J/(1+J)`, `J=E[A/(1-A)]`, for the local likelihood statistic squared A. This is explained-variance/less-noisy order, not a Blackwell degradation claim.

The square-free products of all bounded local likelihood statistics have exactly the same full Gram matrix and source covariances as the lower binary experiment. Their linear projection therefore equals that binary information. Amplitude flags can strictly increase the complete continuous-output information; an exact two-site guard prevents mistaking this projection for full conditioning. The upper comparator handles this additional information without tail truncation. Both Gaussian coefficients are s+O(s^2), and the exact product comparison precedes any scale limit.

## Binary source reduction and the remaining inverse estimate

For the Ising source H=M^2-V, with V=E M^2 and nonnegative weights, [the source-reduction note](../work/binary-ising-source-reduction.md) expresses the COMPLETE binary even information as `b^T Mcal^{-1} b`. Here Mcal is the raw Gram matrix on all even subsets, including the empty set, with entries `theta_(S triangle T) (E sigma_(S triangle T))^2`. The source vector contains the corresponding mixed spin moments. The representation is finite and has no repeated local indices, but its size is exponential in the number of observations. No efficient large-volume inversion is claimed.

Let C=G circ G, `Lambda(q)=||diag(sqrt(q)) C diag(sqrt(q))||` and `Acal(q)=sum_i q_i F_i^4`, where F_i=E[M sigma_i]. On every finite ferromagnetic graph and every independent symmetric-output channel family with q_*=max q_i<1, the optimal LINEAR prediction using all locally resummed pair features obeys

\[
 I_{\rm pair}\le
 \sum_{i<j}\frac{q_iq_j\operatorname{Cov}(M^2,X_iX_j)^2}{(1-q_i)(1-q_j)}
 \le\frac{2\Lambda(q)\mathcal A(q)}{(1-q_*)^2}.
\]

The proof conditions on the complete input and retains independent centered channel-noise products; it controls the full signed pair Gram matrix. It is not a sum of separately fitted feature information. FKG for coordinate likelihoods and odd linear regression give a necessary remainder beyond these pairs. At binary q=1/(8B), that remainder divided by V^2 is at least `31r/441-D_4/(2V^2)`, where `r=sum F_i^4/(BV^2)` and `D_4=3V^2-E M^4`. In the Gaussian experiment at s=1/(8B), it is at least `r/18-D_4/(2V^2)`. No upper bound on the remainder is asserted.

The proposed source-sensitive bound `b^T Mcal^{-1}b <= K Lambda(q) Acal(q)` on a fixed small-Lambda interval remains UNPROVED for the relevant critical sequence. If obtained, exact channel bracketing transfers it to the full Gaussian experiment; together with a positive source ratio it would imply a nonzero normalized fourth defect. A uniform norm bound on Mcal^{-1} cannot replace this source-dependent problem: m independent Ising spectator edges already give norm `(1-cq)^(-m)`, while information about a source on one edge remains exactly constant. Weak source-free leaves realize the binary experiment exactly, including its even and odd target laws, but do not solve the inverse bound.

## Actual critical-state channel scales

[The new critical-scale corollary](../work/critical-binary-channel-scales.md) checks Duminil-Copin--Panis Theorem 1.8 and Remark 1.9 in their free-state convention. For growing full cubic observation windows in the infinite critical state, a finite-window Rayleigh count gives `B_N >= (1/8) sum_(||z||<=floor(N/2)) G_c(z)^2 >= c sqrt(log N)`. Hence B_N tends to infinity without assuming an exponent or B_N~N.

For fixed alpha and all sufficiently large N, the complete Gaussian information at alpha/B_N is bracketed by binary squared reliabilities `alpha/(B_N+alpha)` and `alpha/(B_N-3alpha)`. Their normalized strengths tend to alpha. This has no premise involving log|D_N|/B_N. It is not a rate for the information difference, nor a claim that a limiting information curve exists. The lower covariance bound is for infinite-state marginals, not a free measure on exactly the same finite cube. The required source ratio and full binary inverse estimate are still open.

## Earlier results retained with their exact scope

The [polynomial hierarchy](../work/polynomial-cumulant-hierarchy.md) controls every finite polynomial degree through mixed source cumulants. Its unmodified infinite positive sum diverges on one interacting edge; the new bounded-local-statistic approach avoids that particular representation, not all multi-site difficulty. The [quadratic theorem](../work/quadratic-overlap-information.md) controls signed quadratic overlap observables and gives a restricted quadratic gap of at least 10/7 at sB<=1/4. Neither result is a full even spectral-gap theorem.

The [pure fourth-cycle bound](../work/overlap-fourth-cycle-control.md) gives `||kappa_4(X)||_F^2<=36 tr(C^4)` and ordered-pair norm at most `6B^2`. The [critical specialization](../work/critical-fourth-cycle-scales.md) supplies `G_c(x,y)<=K/(1+||x-y||_infty)`, `tr(C_N^4)<=C N^4` and complete fourth-tensor control at strength alpha/N. B_N<=CN is known there, but the new logarithmic lower bound is not B_N>=cN. The conditional normalized envelope for inverse-bubble fourth-tensor control remains an input. Diagonal cumulants require B_N at least of order |D_N|^(1/4) for that particular uniform full-tensor norm; the logarithmic lower bound does not discharge this. Pure overlap and mixed source tensors remain distinct.

The [even-gap window](../work/even-spectral-gap-criterion.md), [microscopic covariance criterion](../work/even-channel-curvature-criterion.md), [determinant field domain](../work/overlap-determinant-stability.md) and [covariance-inflation obstruction](../work/overlap-covariance-inflation.md) retain their stated hypotheses. The deterministic covariance domain is still too small for the old worst-field criterion. [Operator amplification](../work/overlap-operator-amplification.md) refutes sharp constant-one domination in a broader graph class, not the critical target.

[Readout admissibility](../work/gaussian-readout-admissibility.md), [optimal Gaussian completion](../work/optimal-gaussian-completion.md), [terminal compression](../work/terminal-compression-comparison.md), [partition dilation](../work/partition-dilation-balanced-squares.md), [overlapping-cycle obstructions](../work/overlapping-cycle-obstructions.md), [star/attachment bounds](../work/weighted-star-tree-attachments.md), [source recursion](../work/tree-source-message-recursion.md) and [tree/cycle comparison](../work/cycle-syndrome-information-comparison.md) retain their respective finite-model scope. None implies the missing general critical source-information bound automatically.

## Verification and next obligation

All three new checkers were run and rerun locally with byte-identical reports. The [channel report](binary-channel-bracketing-checks.json) includes 36 biased-prior bounds, 36 gain checks, four sharp-upper failure witnesses, 23 full dependent-vector comparisons and square-free projection identities, and 992 Gram entries. The [source report](binary-ising-information-checks.json) includes sixteen full inverse identities, 562 Gram entries, 58 source-pair identities, fourteen PSD pair checks, 32 complete fourth-defect comparisons, three spectator cases and two separately enumerated weak-leaf graphs. The [scale report](critical-binary-scale-checks.json) includes eighteen windows, 2,878 displacement counts, 36 kernel checks and 299 rational endpoint identities. The bubble theorem is a checked external input, not numerically certified by these tests. Earlier suites were not rerun in this binary-channel batch.

See the [latest ledger](../work/binary-channel-ledger.md) and linked self-reviews. Evidence is full written derivation plus exact local checks, not independent-agent or proof-assistant certification. The lower binary-channel extremum has established literature and no literature-wide novelty claim is made. Previously restored publication mappings remain in [the first](../input/restored-batches-2026-10-03.json) and [second](../input/restored-continuation-B-2026-10-03.json) records.

The next mathematical estimate must control the complete source-sensitive binary inverse form, retaining cancellation of irrelevant observation components, or prove a full even-gap bound by another route. Local repetition, polynomial truncation and channel tails can no longer be used interchangeably with that unresolved multi-site task. All original continuum construction and special-conformal obligations remain separate. The predecessor and all repository paths outside this unit are unchanged.
