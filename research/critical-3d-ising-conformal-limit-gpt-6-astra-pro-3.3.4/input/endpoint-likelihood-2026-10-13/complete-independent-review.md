# Complete independent review of the original likelihood endpoint

Reviewer: `/root/audit_current_unit_group_a`. Unit: Ising 3.3.4. Review date: 2026-10-13 Asia/Shanghai, 2026-10-12 UTC.

**Verdict: PASS within the exact manuscript's adopted CMU/OFT contracts and stated quantifiers. Mandatory mathematical, measure, scope or attribution amendments: 0. Unresolved blocking objections: 0.** This is one complete new endpoint-manuscript review. It adds no independent vote on CMU, OFT or their ancestors, and it does not resolve the original non-Gaussian conformal-limit problem.

## 1. Exact object and actual reading

The review covers every line and every argument of these two frozen files, without editing either:

| Object | Bytes | LF | SHA-256 |
| --- | ---: | ---: | --- |
| `work/endpoint-likelihood-2026-10-13/endpoint-likelihood-and-field-transfer.md` | 17828 | 322 | `392469faca2f09cdf469519b0533551fcc3b87ef24f31a6e2db1675351309d5e` |
| `work/endpoint-likelihood-2026-10-13/source-and-formation.md` | 5981 | 36 | `235222a0e2da0fafff2875a031903fb1c48f7c02c026785f4e9c7959873ed44f` |

Both hashes matched the root's frozen handoff before the mathematical review. All EL1–EL33 displays, unnumbered arguments, zero cases, source statements and nonconclusions are covered below. The original main remains an author candidate; this separate document records its subsequent independent review rather than changing its historical wording.

Before receiving or inspecting the candidate, this reviewer completely read CMU main/review at fixed repository commit `75ca4d77c33feefd50261e66f6e2ef10d378ba1d` and OFT main/review at `248d8ff0f6960e05850fb4d1ad5e43ac1554837c`. Their exact paths, Git blobs, hashes and reading boundaries are in [the source-reading memo](review-source/source-read-scope.json). The three supplied local main/review copies each equal their canonical body plus exactly one terminal LF; this was checked and recorded, not described as byte identity. The OFT review was fetched directly and retained exactly as [oft-review.md](review-source/oft-review.md).

These are complete readings of the four direct documents, not a fresh review of every transitive external source or of the original complete-current construction. The original critical state, homogeneous covariance contracts and field construction remain the explicitly adopted dependencies stated in the main.

The new proof author is `/root/audit_current_unit_group_b`; root supplied the initial endpoint question and received author-side results. This reviewer supplied no candidate formula, proof step or repair, inspected no work in progress, and began candidate examination only after the frozen handoff. This is independent of proof formation, but is not a blind review. Earlier cross-unit source navigation is not a new endpoint premise or an ancestor review vote.

## 2. Original measure and homogeneous scope: EL3–EL8

EL3–EL5 preserve the full positive Gaussian profile, the original susceptibility unit `lambda_R = F_R(0)`, the external variance `V_R`, both ordered pair priors and all repeated physical marks. In particular `lambda_R` is not silently replaced by `V_R/W_R`. Since the conditional current probability has mass one at each generating pair, a mark-only integrand has exactly the displayed four-mark marginal. This fact does not allow conditional current or field factors to be removed from an arbitrary event.

The four-spin expectation with repeated marks is the physical symmetric-difference moment. GKS supplies its lower pairing bound and hence `xi_R >= 1`; the pairing upper bound gives its expectation at most three and EL7. Strict positivity of each two-point denominator follows from the actual positive nearest-neighbor path bound. No favorable mark event or proper four-source probability replaces the original law.

EL6 states exactly the CMU homogeneous input used here: the variance lower bound, the three-halves upper envelope and the reconstructed exponential lower envelope on one unchanged fixed corridor. CMU14–16 supply the last bound from the stated axial/MMS contract. Its constants and radius threshold can depend on fixed D, and the bounded-radius remainder is separately treated. Nothing requires the auxiliary integer radii to belong to the corridor. No bound for a conditioned or deleted graph is imported.

EL8 is only the unselected complete colored-field marginal. Its extra density is rho, while the completed pre-color marginal remains P. The later proofs keep every selected factor inside the actual joint extension. The finite-measure source bias is thus used at exactly its legitimate stage.

## 3. Uniform near-endpoint constants: EL9–EL13

The exact sum EL10 retains both original two-point denominators and both factors of V. For q in [3/2,2], the negative powers of the EL6 lower bound cost at most `c_D^-2 A_R^-2(q-1)` times one fixed linear exponential. The inequalities `c_D <= 1` and `q-1 <= 1` justify uniform constants; no q-dependent exponential has been hidden. A fixed Euclidean/one-norm comparison followed by completing a square absorbs that exponential into half of each of the four original Gaussians. This gives EL11 at q=2 as well as below it.

EL12 follows from the exact decomposition of the two squared norms into a shifted center square and `|z|^2/2`. The lattice Gaussian center sum is at most `C R^3` uniformly in its fractional shift for all real R >= 1. The stated nearest-point and one-dimensional integral comparison supplies this uniformity, so no integral approximation of a moving lattice sum is needed.

The three-dimensional shell count, including k=0, gives precisely

`R^-beta sum_(k<=R) (1+k)^(-1+beta)`, with `beta = 3(2-q)/2`.

For beta in (0,3/4], the harmonic comparison and the elementary power integral independently give the logarithmic and inverse-beta bounds. Their constants are uniform because `(1+R)^beta/R^beta <= 2^(3/4)`. At beta=0 only the harmonic bound is used. The outer displacement sum contributes a uniform constant; `H_D^q` is uniformly bounded for q <= 2. Squaring the resulting minimum and dividing by `V_R^2 >= v_D^2 A_R^2 R^12` cancels every A and R power in EL11. The convex three-term inequality has bounded coefficient for q <= 2.

At bounded radii, the q=2 sum is dominated by a fixed four-mark Gaussian sum with a fixed linear exponential from the path bound. It is finite and uniform over that radius interval. Since xi >= 1, it also bounds all smaller q in the stated range, and the minimum on the right of EL9 is at least one. This pays the complete bounded remainder. Consequently EL9 has one constant independent of q, but its second-moment upper bound still grows as `log^2(eR)`. The subsequent optimized-Markov remark gives only the stated weaker `log^2(eL)/L^2` tail.

## 4. Crossed mark tail: EL14–EL23

The variable H in EL14 is a deterministic function of the two original marks, not an altered observation. The two-point envelope gives EL16 with its zero shell intact. For t > H_D the outer region is empty. On the inner region, `h_R > t` implies

`1 + |z|_infty < R (H_D/t)^(2/3)`.

When this upper radius is at most one the strict event is empty, including the coincident-mark cell. Otherwise summing the upper envelope to this radius gives `C H_D^2 R^3/t` for the displacement sum. For t <= H_D the full displacement sum is enough after enlarging a fixed constant, including the interval 1 < t <= H_D. Multiplying by the Gaussian center sum proves the exact `R^6 min(1,t^-1)` form.

On the endpoint annulus in EL17, the six-dimensional Cauchy–Schwarz bound gives `Q >= n^2 R^2/6`. Splitting the Gaussian exponent in halves therefore gives exactly `exp(-n^2/24)`. The source-pair density is `A_R w_R(u) w_R(v) h_R(u-v)/V_R`; its A and volume powers cancel against EL16 and the variance lower bound. The residual series `sum_n exp(-n^2/24 + b_D(n+1))` is finite. Thus EL15 is uniform at large corridor radii, including s=1. No collision cell, far Gaussian mark or original normalizer was discarded.

EL19 is an exact identity of positive mark probabilities: multiplying the original density by U_1 cancels `G(a-b)G(x-y)` and produces exactly `pi_R(a,x) pi_R(b,y)`. All four coordinates are summed freely, so possible coincidences do not invalidate the product probability. Independence is used only under this expressly introduced product marginal. The lower two-point envelope and triangle inequality give EL20 with `c_D^-2`; its powers of A cancel.

For independent H_1,H_2 >= 1, conditioning on H_1 <= s allows EL15 to be applied at the threshold s/H_1 >= 1. The remaining event H_1 > s costs `C/s`; the truncated first moment is bounded by `E min(H_1,s) <= 1 + C log s`. This proves EL21. Returning to the original marginal through the exact reciprocal U_1 gives the additional factor L^-1 in EL22. The threshold `L >= c_D^-2` ensures that the product-tail threshold is at least one; a fixed constant covers smaller L. For L >= 3, if both U_i <= L/3 then `1+U_1+U_2 <= L`, which proves the stated union bound for xi. Bounded L and bounded corridor radii are paid separately. This establishes EL1.

The two tail integrals in EL23 have the asserted powers. The first includes `L P(xi>L)` as well as the integral tail. The second is bounded by the truncated square `min(xi^2,L^2)` before applying layer cake. These prove actual density-mass truncation and a truncated second-moment bound. They establish neither uniform L2 nor the stronger `C/L^2` tail, and the manuscript makes neither claim.

## 5. Arbitrary event and bounded-variable transfer: EL24–EL25

For any event in the original extended experiment, the pointwise splitting at L gives

`E[xi 1_A] <= p L + E(xi-L)_+`.

This explains why the expression in EL24 needs no additional `L P(xi>L)` term. The chosen `L = p^-1/2 sqrt(log(e/p))` is at least one. Integrating EL1 above L and using `log(eL) <= C log(e/p)` gives exactly `C sqrt(p log(e/p))`. Only the unchanged xi marginal is used; the crossed mark probability is not applied to a current, colored-field or observer event.

The function phi is increasing and concave: `p log(e/p)` has these properties on [0,1], and composition with increasing concave square root preserves them. Nonnegative layer cake followed by Jensen on [0,T] proves EL25; monotonicity permits `EZ <= eta`. Its zero-mean case covers the degenerate case T=0 as well. This step is a joint-law estimate and assumes no independence.

## 6. True field event cost and raw gate: EL26–EL29

EL26 pays the source bias before any selection. Positive summation of the factorial moments gives the base exponential bound two, and `sup_(u>=0) u exp(-u/4) = 4/e` supplies the additional factor rho, hence `K_* = 8/e`. The second factorial moment gives `E_(Pbar) rho <= 2`.

Applying EL24 to each actual event `A intersect {rho>u}` is legitimate. Its probability is bounded by `min(p,K_* exp(-u/4))`. The cutoff `u_0 = 4 log(K_*/p)` is positive for every 0 < p <= 1. Above it, the bound becomes exactly `p exp(-v/4)`, which yields EL27. The elementary exponential integrals bound that remainder by `C sqrt(p) sqrt(log(e/p))`; the lower interval has an additional factor `u_0 <= C log(e/p)`. This gives the exponent 3/2 in EL28, including an integrability bound at p=1. The zero-probability event costs zero.

For EL29, only the good event is conditioned on the full pre-color record, where the nonnegative measurable factor j can be retained. On the complement, `Y <= rho` and EL28 apply to the original extension. Its pre-color marginal preserves the event probability. The factor `E j <= 3` is retained, and no upper bound on the conditional budget outside the good event is required. An original good gate remains a premise, not a constructed event.

## 7. Actual mean transfer and selected mass: EL30–EL33

For 0 < eta <= 2, the chosen `u = log(64/eta)` is at least log 32, and `T = 8u >= eta`. Thus the bounded variable `Z = Y 1_(rho<=T)` satisfies the hypotheses of EL25 even though its own mean can be smaller than eta. Since `log(eT/eta) <= C u`, the result is exactly EL30.

The field complement has probability at most `p_T = K_*(eta/64)^2`, uniformly below exp(-2). The square of the event modulus is `p [log(e/p)]^3`; its derivative is nonnegative precisely when `log(e/p) >= 3`. Consequently substitution of the probability upper bound into EL28 is justified on the full interval used. Its contribution is at most `C eta u^(3/2)`. The function `eta log(64/eta)` increases on (0,2] and is bounded by `2 log 32`, so this is at most `C sqrt(eta) u`, proving EL31 and EL32. These checks justify the logarithmic exponent one in the actual-mean modulus, without a uniform L2 premise.

When eta=0, nonnegativity makes Y zero almost surely, including under every allowed selected integral. The same proof applies separately to the raw-excess difference and the augmented-root square; it does not identify their means. The weaker moduli mentioned after EL32 follow because the relevant logarithms are at least one.

For j=xi, the pointwise inequality xi >= 1 gives the lower half of EL33; the upper modulus tends to zero with eta. This proves the asserted equivalence of zero limits on any given family inside the same corridor. An arbitrary selector has only the upper implication. Every normalized selected bound requires division by its actual mass `m_R = E_P j_R`; a stated same-family lower bound on this mass is essential. Positive mass alone is not a positive physical-response theorem.

## 8. Complete coverage and final scope

| Display group | Review coverage |
| --- | --- |
| EL1–EL2 | Their announced conclusions are proved by the checks of EL14–EL22 and EL24–EL32 above. |
| EL3–EL8 | Original laws, normalization, complete field, repeated marks and exact adopted corridor inputs. |
| EL9–EL13 | All q-uniform constants, harmonic endpoint, Gaussian center sum and bounded-radius remainder. |
| EL14–EL18 | Strict inner thresholds, origin cell, source-pair weight and summable endpoint annuli. |
| EL19–EL23 | Exact crossed mark probability, legitimate product independence, reciprocal return and actual truncation. |
| EL24–EL25 | Arbitrary original event, concavity, Jensen and every zero branch. |
| EL26–EL29 | Extra source bias, true joint field tail, logarithmic event exponent and conditional good part. |
| EL30–EL33 | Mean cutoff, monotonicity interval, logarithmic mean exponent, mass and zero-limit equivalence. |

The source-and-formation note correctly separates the root's initial proposal, the author's direct crossed-mark improvement and the old CMU/OFT inputs. Its failed-shortcut list agrees with the proof: optimizing the moment bound loses a logarithm; setting q=2 in an unquantified old constant is invalid; changing measure for a completed event would need conditional-law factors; the base field tail lacks the extra source bias; and an upper transfer modulus supplies neither an actual vanishing excess nor a positive response. No comprehensive novelty claim or off-corridor result is made.

No mathematical program, enumeration, simulation, CAS, received-helper execution or old proof modification was used in this review. Tools only read text and computed file-identity metadata; the mathematical checks above were analytic. An early preparation display was truncated, so the complete CMU main and complete CMU review were separately read in full before the candidate handoff; no missing lines receive inferred reading credit.

**Final disposition: one complete independent scoped endpoint review, PASS, zero required amendments.** The fixed-corridor likelihood tail and source-biased transfer bounds are justified by the stated direct contracts. The actual geometric gate, original excess estimate, positive non-Gaussian amplitude, fixed pure-power normalization, unique full-mesh law and full OS/Möbius conjunction remain open. This document does not pre-record the author's subsequent acceptance or publication.
