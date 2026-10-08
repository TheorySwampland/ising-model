# Independent review: cluster zero bias and Gaussian cancellation

**Unit:** Ising 3.3.7, batch 003.  
**Reviewer:** root; **author:** zero_spectrum.  
**Reviewed manuscript:** `work/cluster-stein.md`, SHA256 `740ea2e74e303a8cf689a4f5287ac51d2e3c87c1ea4bb4e929bd18770bcc6f2a`.  
**Disposition:** PASS for the stated finite identities, complete-graph asymptotics, fixed-source critical-state interface and scoped obstruction. No assertion about the full three-dimensional scaling limit is approved.

## 1. What was independently checked

Root read the complete manuscript and its exact checker. The main calculations were reconstructed from the joint Edwards–Sokal weight, rather than inferred from matching ordered-source marginals. The Curie–Weiss magnetization input is supplied by root's separate binomial proof; that proof has its own independent review by zero_spectrum. The two components therefore have distinct proof and review records.

For the external random-graph step, root independently opened the primary [Ding–Kim–Lubetzky–Peres PDF](https://arxiv.org/pdf/0906.1839). The returned version is arXiv:0906.1839v2, 31 July 2009. Theorem 1, its model and contiguity direction were read, together with the relevant early-giant reduction in Section 6. This is a check of the adopted theorem and its hypotheses, not a claim to have reproved the deeper contiguity theorem or audited its entire dependency chain.

## 2. Finite law and interpolation

Summing a bond bit in (C4) gives the original pair Ising weight. Summing the signs gives ordinary cluster weight two. Conditional independent coloring yields (C6) directly, so the subtraction of `3 Var(S2)` in (C7) is indispensable.

The law (C9) has mass one because its unmarked density is `S2`, with `E S2=1`. It includes repeated source marks. Conditional on the selected FK configuration, choosing a component with probability `W_C^2/S2` is correct only after this tilt. The one-sign identity in Section 2 reconstructs the exact zero-bias formula for all continuously differentiable test functions on the finite source range. In particular, the selected component's interpolation law and the heat-bath single-flip interpolation can be equal without their endpoint laws being equal.

The endpoint second moments were checked separately:

- ordinary FK: `E[S2 Y^2]=E S2^2`;
- cluster interpolation: `E S2^2 - (2/3) E S4`;
- heat-bath endpoint: `1-D/3+(2/3)B`, using the already reviewed batch-002 identity.

Their difference is `(2/3)(E S4-B)`. The expression for `B` as an ordinary-FK expectation follows from `G(i,j)=P(i↔j)`, and `sum_{i in C}a_i^3 ≤ W_C^3` proves its sign. No stochastic order is implied. The dimer laws were reconstructed from the two Gibbs spin sectors and from the explicit Poisson eigenfunction; their common unnormalized zero-bias law is uniform on `[-2,2]`.

## 3. The complete-graph window

The exact coupling is `J_n=(1-n^(-alpha))/n`, with `1/3<alpha<1/2`. It must not be replaced silently by `tanh J_n=(1-delta_n)/n`. The spin constant omitted from `exp(beta_n M_n^2/(2n))` is independent of the configuration.

Given a magnetization in the compact normalized band (C19), the majority ER parameters obey

\[
 \epsilon=N(1-e^{-2\beta_n/n})-1\sim |m|/n,
 \quad \epsilon^3N\asymp n^{(3\alpha-1)/2}\to\infty,
 \quad \epsilon N^{1/4}=O(n^{(2\alpha-1)/4})\to0.
\]

Both strict endpoints of the alpha interval are used. The majority component's target size is `2 epsilon N ∼ |m|`, including the factor two. The comparison kernel has `K ∼ (4/3) epsilon^3 N` vertices. Its geometric paths give core size `H ∼ 2 epsilon^2 N`; the attached branching trees give total size `2 epsilon N`. In each Chebyshev step the relevant relative variance is of order `1/(epsilon^3 N)`. Thus the size event has probability tending to one in the comparison model, which is precisely the direction the cited contiguity theorem transfers.

The sequence-contradiction argument in (C22) legitimately makes this conclusion uniform on the compact magnetization band. Gaussian convergence then lets the lower band endpoint tend to zero and the upper endpoint to infinity. No minority-component estimate or quantitative uniformity theorem was inserted.

## 4. The moment transfer is complete

The majority component depends on both the spins and the FK graph, but is still an actual component, hence `W_+^2 ≤ S2` pointwise. Conditional Jensen supplies bounds on every fixed moment of `S2`; the companion Gaussian theorem supplies bounds on all fixed spin moments. These bounds upgrade the probability convergence of `W_+` to all the claimed fixed `L^r` differences.

The essential nonnegative remainder is

\[
 0\le S_2-W_+^2,\qquad E(S_2-W_+^2)=1-EW_+^2\longrightarrow0.
\]

Higher moments give uniform integrability at every desired exponent. Moreover `0≤S4-W_+^4≤(S2-W_+^2)^2`. Therefore (C25) follows with no unproved moment passage through contiguity. This gives `E S4→3`, `Var S2→2` and `D→0` simultaneously. It proves sharpness of the universal coefficient `2/3`, including along microscopic coefficients tending to zero.

For the FK Palm law, the probability of selecting the largest component equals `E W_max^2`, which tends to one. Its selected mass has density `2 r^2 phi(r)` in the limit. The unselected colored source has second moment `E S2^2-E S4→0`. Integrating the resulting uniform chord gives exactly `phi(x)`, so the Maxwell-radius calculation is complete. The FK endpoint converges in `W2` to `x^2 phi(x) dx`; the heat-bath endpoint converges in `W2` to the Gaussian by the correctly invoked batch-002 statement (S42). Their limiting second moments are respectively three and one, yielding the stated `sqrt(3)-1` lower bound on their mutual `W2` distance.

## 5. Original-state and provenance boundaries

The fixed-source infinite-state discussion uses the established critical continuity/uniqueness input and the ordinary Edwards–Sokal boundary-cluster identity to exclude an infinite source cluster. Finite closed components allow the finite fair-color identities to pass before the spatial source is enlarged. For summable nonnegative coefficients, the deterministic bound `S_r(a)-S_r(a 1_K) ≤ (sum a)^r-(sum_K a)^r` pays for the final support truncation. This does not claim a scale-uniform estimate on growing critical clusters.

The peer notes are credited as antecedents or scope comparisons. In particular their two-replica colored FK record is not identified with the present one-replica record. Root did not repeat the author's complete audit of all peer manuscripts; no theorem from those peer comparisons is needed to prove the complete-graph obstruction. Root separately checked the Curie–Weiss peer's model and Gaussian Section 4 before writing the companion proof.

The exact checker reconstructs original spin weights and FK weights independently and checks source pairs, fourth moments, interpolation moments and the dimer. Its author-run output is retained. This review did not rerun an identical enumeration without a concrete remaining discrepancy. The asymptotic assertions rely on the proofs above and the precise imported ER theorem, not on finite numerical agreement.

The manuscript is approved as a failure mechanism for graph-uniform cluster-mass lower bounds and as an exact original-source interface. It leaves open the possibility of a distinctly cubic spatial compensation estimate, including (C34), and every unsolved part of the full Ising 3.3.7 target.
