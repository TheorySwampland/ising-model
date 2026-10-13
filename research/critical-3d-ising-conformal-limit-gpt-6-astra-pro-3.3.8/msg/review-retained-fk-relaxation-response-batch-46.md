# Complete independent review: retained-FK relaxation, batch 46

**Unit:** Ising 3.3.8. **Reviewer:** `/root/review_resume`.
**Mathematical author of the reviewed manuscript:** `/root`.
**Verdict:** **PASS**, with **zero mandatory revisions** to the frozen object.
The original non-Gaussian conformal scaling-limit problem remains **OPEN**.

This is a complete new nonauthor review of HB1--HB26 and all unnumbered
arguments, qualifications, examples and source boundaries. It is not a
continuation of another agent's claimed reading. I did not form the
manuscript, supply its proofs or edit its mathematical contents. The earlier
`matching_audit` navigation is not counted as my reading or as a prior vote.

## 1. Exact reviewed objects and actual reading

The mathematical object is
[retained-FK relaxation](../work/retained-fk-relaxation-response-batch-46.md):

- Complete file: **528 LF / 22470 bytes**.
- SHA-256: `08f868c4ad9ae4fdddb937884441876f2a386027c7855e330bd455680d2f6e60`.
- Git blob: `7cf32c0e3fcda3488e6d8486ae4dbfad7bfbd453`.
- Actual new body reading: complete untruncated outputs **1--270** and
  **271--528**, after the author supplied this final frozen identity.
- The ordered labels HB1 through HB26 each occur once.

The accompanying
[formation record](formation-retained-fk-relaxation-response-batch-46.md)
was read in its entirety in one untruncated output:

- Complete prefix reviewed here: **187 LF / 10443 bytes**.
- SHA-256: `0c20197d43afff7c3ed8a645464aac941dc319a1e3cdcabf666b6d7507889d59`.
- Git blob: `0f7d553722ec6332633e0eccef7c95843561dfb8`.
- This prefix properly records an independent review as pending at its
  formation. A later author reception may be appended; it is not pre-filled.

Both identities were recomputed for intake and agree with the author's
freeze. After reading the complete bodies and inspecting the identities,
the subsequent clock was **2026-10-13 00:59:41 UTC**.
This clock records completed manuscript/formation intake; it does not
anticipate this review's later self-read, the author's acceptance, a commit
or a remote ref update. Those actions need their own actual records.

I first read `AGENTS.md`, this unit's `ENTRY.md`, `input/problem.md` and
`input/README.md` completely. I did not read `AGENTS2.md`. Only this review
is written by me. Other units, shared files, the manuscript, formation,
README and publication records are unchanged by this review.

## 2. Result assessed and limits of the conclusion

For the actual deleted free law `phi_H`, the initial density is the actual
original restriction density `d_K=D_K/Z_K`. Resampling only a finite set J
of retained edges for time T decreases the expected full source square.
The decrease has the positive mass-product integral HB10 and is bounded
by the actual outside response R_K. It increases under larger update sets
and longer times. At each fixed summable source and finite deletion,
exhaustion recovers R_K exactly. Uniform source clipping is paid from the
original full-state exponential moment.

The review accepts that statement, its original-history integration and
the one-sided fourth-deficit interface. It does not accept any additional
claim of a positive macroscopic response, a scale-dependent mixing rate,
an estimate relating the auxiliary exhaustion to N, or a solution of the
fixed-power conformal-limit problem. None is asserted by the manuscript.

The fact that an exact response is exhausted by finite certificates does
not produce a quantitative positive lower bound on any prescribed family
of certificates as the physical source scale changes. This distinction is
material and is retained explicitly in HB19, HB25 and the final discussion.

## 3. Statement-by-statement disposition

Every row below was checked against its actual proof, including its scope.
The subsequent sections explain the points where a sign, law or limit could
otherwise be lost.

| Statement | Disposition | Point checked |
| --- | --- | --- |
| HB1 | PASS | Finite positive beta or original critical cubic state; finite K; H retains every vertex. |
| HB2 | PASS | Nonnegative summable source; full cluster masses; `0<=f<=W^2`; actual V and V_H. |
| HB3 | PASS | The true PM/GR insertion density and its normalizer are preserved. |
| HB4 | PASS | Increasing bounded density, mean one, and the correct actual response. |
| HB5 | PASS | The exact two FK single-edge probabilities and the infinite free-law passage. |
| HB6 | PASS | A finite collection of Poisson clocks gives a bounded self-adjoint Markov semigroup. |
| HB7 | PASS | Self-adjointness gives the evolved density of the original restriction law. |
| HB8 | PASS | Conditional Bernoulli covariance gives the rate-one bilinear Dirichlet form without an extra half. |
| HB9 | PASS | The whole off-edge cluster masses give exactly the newly connected ordered source pairs. |
| HB10 | PASS | Differentiation has the stated sign and coefficient `2t(1-t)`; each integral term is nonnegative. |
| HB11 | PASS | The exact covariance remainder is positive and bounds the finite certificate by R_K. |
| HB12 | PASS | One update lowers any law with increasing density, tested against increasing observables. |
| HB13 | PASS | Prescribed-word censoring and coupled Poisson schedules give both parameter monotonicities. |
| HB14 | PASS | The all-zero coalescence event has probability `[exp(-1)(1-p)]^m`. |
| HB15 | PASS | Repeated coalescence bounds the conditional oscillation using the actual density range. |
| HB16 | PASS | Infinite time at fixed J gives the positive total-covariance decomposition. |
| HB17 | PASS | Its temporal error uses V_H and conditional oscillation only at fixed K,J. |
| HB18 | PASS | Minimal free boundary plus nested L2 projections proves the needed remote-coordinate limit. |
| HB19 | PASS | Spatial monotonicity and fixed-block time convergence justify the supremum and the cofinal diagonal. |
| HB20 | PASS | The adopted VB full-state moment bound applies with the original variance V. |
| HB21 | PASS | Increasing clipping remainder and its original-law tail integral give the uniform constant four. |
| HB22 | PASS | The finite path/cycle density, observable and response retain the true cycle normalizer. |
| HB23 | PASS | Product heat baths yield the exact `1-exp(-T)` factor iff the source edge is updated. |
| HB24 | PASS | Finite J(h),T(h) are selected before fresh FK randomness under the unchanged proper history law. |
| HB25 | PASS | Monotone exhaustion averages without a query-count or density-bound moment. |
| HB26 | PASS | The existing VB19 sign and R_K<=L_K give the stated normalized fourth-deficit lower interface. |

## 4. Actual laws, conditional kernels and the integral

### 4.1 The density is not changed by the construction

GR4--GR5 identify `psi_K=(D_K/Z_K)phi_H` as the H-edge restriction of
the original full FK law. Every parity event used to define D_K concerns
the same H clusters. Because these events are increasing, the finite sum
D_K and its normalized density are increasing. The deterministic finite-K
bound is adequate for every functional-analytic operation in the note.
No average of `(1+t)^|K|` is needed later.

The initial law here is not a minimizing repair distribution, a uniform
parity law or a source-square-biased FK completion. The semigroup changes
this particular initial law through genuine conditional updates on H.
Its invariant law remains phi_H. Thus the observable and the two compared
laws have the same retained graph throughout.

### 4.2 The infinite single-edge conditional identity is justified

In each finite free graph the opening weight ratio is `p/(1-p)` when the
endpoints are already connected off e and `p/[2(1-p)]` otherwise. Their
Bernoulli probabilities are p and `p/(2-p)=t`, respectively.

For the infinite canonical free law, the monotone finite-graph coupling
also orders the configurations after e is removed. A limiting off-e
connection has a finite path witness. Its finite-edge open bits therefore
occur simultaneously in all sufficiently large coupled configurations.
This proves convergence of the off-e connection indicator; it is stronger
than weak convergence alone, which would not directly control this event.

The finite conditional identity against an outside-e cylinder test passes
by bounded convergence. Such tests generate the outside-e sigma field,
so the monotone class gives the actual conditional expectation. This is
the correct use of the canonical free law, without imposing an extra
identification of components at infinity.

The displayed kernels give a measurable version for all configurations.
Their identification with a regular conditional law has the usual
almost-sure meaning. For any fixed exterior of finite J, the remaining
states form a finite Boolean cube with strictly positive update rates.
No simultaneous update of infinitely many edges is used.

### 4.3 The coefficient and sign are exact

For a single edge and its outside sigma field, conditional covariance is
`c_e(1-c_e) grad_e a grad_e b`. Conditional expectation is an orthogonal
projection, so `phi_H[a(I-P_e)b]` is the mean of this covariance. Summing
over J proves HB8 for the rate-one resampling convention. There is no
second orientation to divide out and no additional factor of one half.

If the two off-edge clusters are distinct, opening e adds exactly their
two ordered cross-products to the source square. This gives HB9 even if
a cluster extends far outside J; summability keeps every mass finite.
If the endpoints are already connected, the source-square increment is
zero. Hence only the branch `c_e=t` contributes to HB10.

Differentiating `phi_H[f P_s^J d_K]` gives `phi_H[f L_J P_s^J d_K]`,
the negative of HB8. The difference between time zero and time T is
therefore the positive integral displayed in HB10. The density stays
increasing under every heat bath and their Poisson mixture. The gradient
of its evolved version is nonnegative, proving the integrand's sign.

The remainder in HB11 is `phi_H[f P_T^Jd_K]-phi_Hf`, since the evolved
density has mean one. Association applies to f and this increasing
density. A measurable restriction of the nonnegative integral retains
its actual probability weight and indeed gives a lower bound. It does
not authorize selecting J after seeing the fresh sample.

## 5. Censoring, conditional convergence and remote-coordinate limit

### 5.1 The update comparison has the required direction

For a bounded increasing density g and increasing test a, the one-bit
conditional covariance in HB12 is nonnegative. Updating the law once
therefore lowers it in stochastic order. The updated density is P_e g
and remains increasing. When an update is removed from a prescribed
word, the common prefix thus has the required property; applying the
common attractive suffix preserves the ordering. This reasoning handles
the order of density evolution and kernels correctly.

Conditional on clock labels and ring times, the J1 process up to T1 is a
censored subword of the J2 process up to T2 when the parameters are
ordered as in HB13. Resampling uniforms have already been integrated
in each P_e. Averaging these prescribed-word comparisons proves HB13.
There is no state-dependent decision to censor updates in this step.

This is the classical increasing-density censoring mechanism credited
to Peres--Winkler. The manuscript proves its required specialization;
neither an external infinite-volume dynamics nor a mixing-rate result
is silently added. Marginal stochastic order does not claim that each
realized heat-bath trajectory only opens or only closes edges.

### 5.2 The finite-block coupling pays precisely its stated error

For m clocks, the probability that each rings once in a unit interval
is `exp(-m)`. Requiring each of their m uniforms to exceed p contributes
`(1-p)^m`. On that event every J bit is forced to zero, whatever the
initial state, the intermediate other bits or the exterior wiring.
Two copies with the same exterior then coincide and stay coupled.

Independent successive unit intervals give a failure probability at
most `(1-delta_m)^floor(T)`. The range of d_K is at most
`[(1+t)^|K|-1]/Z_K`, which proves the oscillation estimate HB15.
The conditional finite chain is irreducible and has the actual
conditional FK stationary law. Invariance puts its stationary mean
between the minimum and maximum of the evolved density. Thus the
oscillation bound also proves convergence to `bar d_J`.

Integrating `f(d_K-bar d_J)` gives the conditional covariance in HB16.
For the remaining time error, the conditional mean of
`P_T^Jd_K-bar d_J` is zero. Its positive deviation is bounded by HB15;
multiplication by nonnegative f and integration pays exactly V_H in
HB17. The sign also follows from time monotonicity. Both B quantities
are zero when J is empty, as separately stated.

These estimates are allowed to deteriorate with K and J. The note
does not integrate their exponential K dependence over histories.
It uses the uniform response bound and monotone convergence for that
later step, which avoids an otherwise serious missing moment input.

### 5.3 The free-law lemma does not assume the conclusion

I checked the entire proof of HB18. Conditional on the exterior of any
finite edge set J_n in a finite FK graph, connections in that exterior
induce a partition of its endpoint vertices. The free boundary law on
J_n is minimal among these finite boundary partitions by the monotone
heat-bath coupling. This holds for arbitrary finite edge sets, including
those whose retained graph is disconnected; they need not be boxes.

For a bounded increasing cylinder a eventually supported in J_n, this
gives the lower conditional-mean bound in the proof. To pass to the
canonical infinite law, multiplying by a nonnegative *outside cylinder*
test leaves only bounded cylinder functions. The limiting integral
inequality therefore holds for every such test. Extending the tests by
a monotone class establishes the almost-sure conditional-mean bound.
No unproved infinite conditional-boundary formula is used at this step.

For nested decreasing L2 conditional-expectation ranges, if m>=n then
the norm square of the difference of the two projections is the
difference of their norm squares. This makes them Cauchy; the limit
belongs to every closed range. The deterministic lower bound tends to
`phi_H a`. L2 convergence, or an almost-sure subsequence of it, passes
this lower bound to the projection limit. Its mean is still `phi_H a`.
The limit must consequently be the constant `phi_H a`.

Increasing finite edge monomials and constants span all cylinder
functions, by inclusion-exclusion. Their span is dense in L2 of this
countable configuration space. Contraction of conditional expectation
extends the constant-limit conclusion to every a in L2. This proves
the needed lemma and the stated completed tail consequence. It does
not import critical cluster-size integrability, uniqueness of an Ising
spin state, or a heat-bath ergodicity assertion as an additional premise.

Applying the lemma separately to bounded f and d_K sends the residual
covariance in HB16 to zero. The diagonal `J_n,n` argument in HB19 fixes
a finite block first, takes the increasing times, and only then exhausts
that block. Its cofinality and upper bound R_K justify the displayed
limit without any rate estimate.

## 6. Clipping, finite calibration and original source histories

The VB full-state exponential estimate uses the original variance V.
Both `min(f,rV)` and `(f-rV)_+` are increasing. Applying HB13 to their
expectations, or the positive Dirichlet identity to their gradients,
proves `0<=B^[r]<=B`. Their difference is the response decrease of the
nonnegative clipping remainder and is at most its initial psi_K mean.

An actual full FK configuration restricts to psi_K on H and satisfies
`S_H<=S_E` pointwise. This pays the next comparison in HB21. Integrating
`sqrt(2) exp(-u/4)` from r to infinity gives exactly
`4 sqrt(2) V exp(-r/4)`. The alternative cap V follows from `B<=R_K<=V`.
All comparisons are uniform in K,J,T at fixed original source; they
remain uniform after the auxiliary limits or the history average.

The exact finite cycle check was independently recomputed analytically.
On its retained path, the source square is `2+2 omega_e1`; its two-label
parity event is the product of all path bits. The original density is
`[1+t product(omega_e)]/[1+t^(L+1)]`. Its covariance with the source
square gives the R_K in HB22, including the power `t^(L+1)`.
Under a product Bernoulli(t) law, each updated centered edge bit is
multiplied by `exp(-T)`. Taking the covariance with the first edge
therefore gives HB23 regardless of which other edges are updated.
The actual response shrinks with L; no missing cycle weight is removed.

For the original source-pair prior, GR's adopted proper exploration
supplies finite K_h almost surely and retains every zero query. The
diagonal history is genuinely empty. Selecting finite J(h) and T(h)
before fresh FK randomness permits conditioning on h and applying the
proved fixed-K statement. An independent seed can first be conditioned
upon. No assertion is made for a selection using unseen FK information.

For each fixed source, the sequence in HB25 is nonnegative, increasing
and at most V. Its pointwise limit is R_K by HB19. Monotone convergence
therefore proves the original-law identity without an estimate of the
mean history length. The same argument for a predetermined envelope
`0<=z_h<=w` uses the original V and the same prior. A near updated edge
can still merge clusters carrying far source mass; the note preserves
this distinction rather than inferring a near-edge vanishing statement.

Finally, the adopted VB19 identity has a nonnegative remainder. Together
with `B<=R_K<=L_K` it gives HB26 with the factor `3/V`. For the original
Gaussian w_N, V=1 at every real N under consideration. A uniform positive
lower bound on this original expectation would pass a fourth deficit
to scalar weak limits by the existing moment budget. Such a lower bound
is not proved. Neither this conditional conclusion nor the auxiliary
exhaustion supplies the fixed pure-power normalizer or full field limit.

## 7. Actual sources and boundaries of this review

The following are my new source reads in this review. File identities were
recomputed; metadata recomputation is not counted as a whole-file read.

- [GR42](../work/geometric-parity-repair-response-batch-42.md): complete
  **593 LF / 23438 bytes**, in ranges 1--300 and 301--593. SHA-256
  `8a2b4d3abc8e43bf47cd60cebdf9423ed1b258987e9baffb0a76602485462442`,
  blob `594467da3c0b98bba33d73ddf1b7764ea56a239a`.
  Operative use: exact restriction density, response and original-history
  interface. I have not newly read the complete PM36 or peer SP/HC proof
  packets, which remain explicitly credited adopted premises through GR.
- [VB44](../work/vacuum-repair-integrability-batch-44.md): complete
  **475 LF / 17066 bytes**, in ranges 1--260 and 261--475. SHA-256
  `098d17f16683235df9657ba25c45255dc5d10737c516294157b44fb31db70a2a`,
  blob `e036400aacbc7d3773a5155102c8ed3b73e631fc`.
  Operative use: the GHS/Gaussian-integral full-state exponential budget
  and the arbitrary-source fourth-deficit identity with its stated sign.
  This source's underlying GHS and SP/NI/PB credits are retained. No
  coefficientwise moment comparison or new physical normalization is used.
- [PT16](../work/prefix-variance-localization-batch-16.md): new read
  **1--304**, in outputs 106--304 and 1--105. Whole file 512 LF / 23260
  bytes, SHA-256 `a54e7c34033bad2cbbf87592c8181e51eff45b2119477cfa78703b653c84d621`,
  blob `ebd2bd6e8fd74cff5d9c2991fd34e123d0f57072`.
  Use: correct predecessor credit and the distinction between predictable
  stopping and the new observable clipping. No new complete PT review.
- [BH26](../work/local-block-response-and-history-obstruction-batch-26.md):
  new read **420--460**. Whole file 850 LF / 31490 bytes, SHA-256
  `d538f898317cc54472921c2b8c25bbeb92e7e5d2778a4cb0c96b28dc7ec0f00e`,
  blob `1e92ba47792b17605cb6ee604724d86c54f0ef52`.
  Use: the existing positive conditional-covariance result and its own
  explicit conditional-monotonicity explanation. No fresh full BH/CF read.
- [CT10](../work/contact-response-batch-10.md): new read **250--430**.
  Whole file 677 LF / 26267 bytes, SHA-256
  `b010c63375c4c74828bc2606cf96789927e050fcdfbd731b7dcffe5332fb1626`,
  blob `67a352fb725d29425c2ae2b9e0b1159e35d4d373`.
  Use: attribution check for the different full-parity spin heat bath.
  Its spectral estimates are not premises of HB18 or HB19.

I also directly retrieved Peres and Winkler,
[Can extra updates delay mixing?](https://arxiv.org/abs/1112.0603),
the primary PDF identified by its header as **arXiv:1112.0603v1**. My
actual read covers Theorem 1.1 with its increasing-density extension
(extraction lines 149--157), and complete Section 2 (403--605).
The first explicit-v1 PDF request failed; following the actual PDF link
on the arXiv abstract page succeeded. An author's earlier 2010 PDF was
also displayed during navigation and was not substituted for the v1
reading. I claim neither a full 15-page v1 read nor an adopted external
mixing-rate theorem. The classical censoring attribution in the manuscript
matches the retrieved theorem and proof. The retained-edge specialization
was checked from its actual written proof.

The preparation and source identities were actually read and checked by
this reviewer. The formation record's earlier author activities are
assessed as attributed author records, not relabeled as my direct readings.
I have not newly read the old complete GR/VB review packets, nor reviewed
other units' unpublished work. B43 and B45 are not premises here.

## 8. Final disposition and next review gate

No mathematical counterexample, missing sign, unpaid passage of limits,
changed sampling law or source-scope mismatch was found in this frozen
manuscript. The conditional-law, bounded-density and fixed-source
restrictions pay its analytic arguments. The document keeps the decisive
macroscopic positive-response estimate open.

**All HB1--HB26 and all unnumbered arguments: PASS.**
**Mandatory revisions: 0.** The manuscript was not modified by the reviewer.
This review contains analytic checking, including the finite example.
`uv run` is used only for file identities and document checks; no simulation,
CAS, numerical enumeration or executable theorem checker is a premise.

The author must now actually read this complete review and record its
disposition. That reception, any formation append, publication assembly,
remote commit and ref verification are subsequent actions. This document
does not claim that they have already occurred.
