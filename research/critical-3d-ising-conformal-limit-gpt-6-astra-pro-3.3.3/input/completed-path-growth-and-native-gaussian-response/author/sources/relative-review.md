# Independent review: actual response-current relative occurrence block

**Reviewer:** `/root/response_relative_review`, designated nonauthor.  
**Author of the two reviewed manuscripts:** `/root/survey_scale`.  
**Date:** 2026-10-12 UTC.  
**Verdict:** **PASS for CRB1–CRB22 and CRS1–CRS10**, on exactly the original infinite critical free zero-field nearest-neighbor Ising state, its full Gaussian magnetic source, and the complete marked response-current law specified below. No mathematical correction is required. A finite-edge convergence clarification and a compact publication structure are recommended in §8.

The review is analytic. No mathematical program, enumeration, simulation, or old mathematical checker was run. File hashes were computed only to identify the bytes reviewed. The original non-Gaussian conformal-limit problem remains **OPEN**.

## 1. Frozen manuscripts and direct reading boundary

Both author manuscripts were read completely, including their limit order, attribution and negative scope statements.

| Manuscript | SHA256 of the complete reviewed bytes |
|---|---|
| `ctr-relative-block-scout.md` | `1bcc646f1da68c5429fb5d9a1cdecdcba2b6703f6f4783f72a3e626fa597cacc` |
| `ctr-relative-block-strengthening.md` | `50fe140e838e000eff2c1ec5b4b31b84f4a396b8fa6d3e072d0748ce09fce861` |

The following actual source passages were freshly read. This is not a claim to have independently reaudited every ancestor or every cited primary theorem.

| Source and pinned location | Exact Git blob | Freshly read and used scope |
|---|---|---|
| Own [current-center.md at batch 15](https://github.com/TheorySwampland/ising-model/blob/c94b34eed60c7b01d820b777b5ba25beab6ed14d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/current-center.md) | `ffcb3017dab219b18c9129e8966cbb0f1262a7d4` | Complete CTR1–CTR16 manuscript and author reception. Full SHA256 `d31e1b6a10698ebbd930770491bdc29ddfc012b077ef6ed499194e070653280e`. |
| Own [component-contact.md at 29b5113e](https://github.com/TheorySwampland/ising-model/blob/29b5113e6cea30791a528bbb1d042bc81406edce/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/component-contact.md) | `346c3ea2404ebf954a6e28aac260766700c41dd2` | Complete §6, including vacuum/FK finiteness, finite parity-change density, finite-coordinate uniform integrability, the fixed-source factorial mixture and CC39. Remote blob identity checked against the local bytes. |
| Own [odd-source-gas.md at 29b5113e](https://github.com/TheorySwampland/ising-model/blob/29b5113e6cea30791a528bbb1d042bc81406edce/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/odd-source-gas.md) | `49e08922eb59f3782205d2d406f34d19ac55e7ec` | §1 conventions and OSG17 with its complete adjacent repeated-label proof. Remote blob identity checked against the local bytes. |
| Own [odd-source-response.md at 29b5113e](https://github.com/TheorySwampland/ising-model/blob/29b5113e6cea30791a528bbb1d042bc81406edce/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/odd-source-response.md) | `b50a61ea386a27f245d00e658379fbb78fa63423` | OSR11–OSR19 and complete §7: full Campbell response law, unchanged physical counts, and actual fixed-source finite-edge construction. |
| Peer 3.3.3 [gaussian-heat-scale-bridge.md at 29b5113e](https://github.com/TheorySwampland/ising-model/blob/29b5113e6cea30791a528bbb1d042bc81406edce/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/gaussian-heat-scale-bridge.md) | `e6ef035f99f0058436c54cf3563d6a8c9a8a991e` | §§1–3.1, in particular the complete proofs of GHSC2, GHSC4, GHSC6 and the variance part of GHSC7. Retrieved directly at the pinned commit. No defect-weighted-law tail is adopted. |

The Gaussian envelope and widening estimates used here have elementary proofs in those read passages; no unknown exponent or positive fourth-amplitude assumption is hidden in them. CC's critical continuity/FK input is an explicitly adopted previously proved input. The finite-source and complete-current consequences actually needed here were read through their proofs.

## 2. Original source, normalizer and marked factorial law: CRB1–CRB2, CRB9–CRB12

At every fixed real N at least one and every fixed u greater than zero, the full source is summable. The spin observable M_N is bounded by its deterministic source sum. Its moment series and the nonnegative current/occurrence series are therefore legitimate before any scale limit.

The unmarked vacuum coefficient is a^j divided by j! L_N. Size bias by the full even ghost count J and division by its mean M_1 changes this coefficient to a^j divided by (j−1)! L_N M_1. Conditional uniform marking and ordering leave the tuple density symmetric after summing the physical current. The marked occurrence is X_1. Deleting exactly that occurrence leaves every physical-edge count unchanged and gives the OSR response-root law. Reattaching it to record J and C is thus an augmentation of that law. It introduces neither a new source prior nor an independent current.

The physical boundary is the parity set of all J occurrences, with multiplicity retained in the tuple. The residual odd set is that boundary toggled at X_1. Three residual odd sites require at least three residual occurrences, so the stated contact event implies J at least four. The full physical component includes positive even counts.

OSG17 applies to all repeated labels, including coincident points. Contracting against a nonnegative summable source gives the usual even Wick moment upper bound with the actual variance. The lower contribution to u L_N'(u) is precisely its quadratic term u². For the upper bound, the coefficient identity

    (2m−1)!! / (2m−1)! = 1 / [2^(m−1) (m−1)!]

gives u L_N'(u) at most u² exp(u²/2), with no missing L_N factor. This verifies CRB10–CRB11. The full normalizer is L_N M_1 = u L_N'.

GHSC6 supplies the pointwise Gaussian convolution comparison. The positive two-point kernel gives monotonicity of its variance quadratic form on nonnegative sources; the ordinary L² triangle inequality and translation invariance handle probability convolution. Thus the factor nine in V_(sqrt(2)N) at most nine V_N is correct. The W_(1,N) bound by 16 N³ is uniform for every real N at least one. All widened sources in this argument are auxiliary raw moment insertions; the sampled law remains the original full source at N.

## 3. The first microscopic contact lower bound: CRB3–CRB4, CRB13–CRB16

The three-site path has two internal edges and fourteen edges from the path to its complement, hence sixteen touching edges. With the normalized spin-average partition convention, removing those three spins costs at most exp(16 beta_c), without an additional factor of eight. This checks CRB13 exactly.

On the prescribed physical-current event, both internal counts are odd and all fourteen cut counts are zero. The two odd sums contribute sinh(beta_c)² and the exterior has empty boundary. Multiplying its actual source-conditioned probability by G({r−e,r+e}) cancels the source partition denominator. The remaining partition ratio is exactly the one in CRB14. The lower factor is therefore sinh(beta_c)² exp(−16 beta_c).

The full four-occurrence record contains r twice. Its residual tuple has the three distinct sites r, r−e, r+e; its six orderings cancel (j−1)! = 3!. This is the correct coefficient even with the repeated root. The physical parity is the two endpoints and the residual odd set is the entire three-site path. The selected event implies the unchanged contact event. Different distinguished roots or different residual orderings are disjoint augmented-record events.

The Gaussian product is exp(−1/N²) exp(−2|r|²/N²). The zero-frequency term in the periodized Gaussian gives the lattice sum lower bound (pi/2)^(3/2) N³. The replacement exp(−1/N²) at least exp(−1) is valid on the whole N range. Combining this with the *upper* normalizer estimate proves exactly the displayed c_0 and CRB4.

The event involves finitely many edges. Its passage to the actual infinite fixed-source law is justified by CC §6.2's finite-edge probability-law convergence and tightness; its finite-edge exponential moments also control the odd-count tails. No assertion about a component reaching infinity is needed for this isolated finite component construction.

## 4. Complete-record Gaussian moment and relative tail: CRB17–CRB21, CRB5

For j = 2m, Hölder is applied to absolute powers, which equal the even spin moments used in the displayed bound. Wick domination for each factor gives (j−1)!! times sqrt(V_(sqrt(2)N)) V_N^((j−1)/2), at most three (j−1)!! V_N^(j/2). The mixed moment itself is nonnegative by its coordinate expansion, despite the spin observables not being pointwise positive. This verifies CRB17.

Summing the exponential weight over all occurrence slots supplies one additional j beyond the marking already in 1/(j−1)!. The exact numerator coefficient in CRB18 is therefore j a^j/(j−1)!. After the moment bound it becomes j² u^j/(2^m m!) times three. This checks both factorial factors independently.

Subtracting the j = 2 contribution before dividing by the lower normalizer u² gives exactly

    3 [u² exp(u²/2) + 2 (exp(u²/2) − 1)].

The elementary inequality exp(y)−1 at most y exp(y) yields the stated upper bound 6 exp(U²/2) u². The cancellation of the quadratic occurrence sector is necessary and is present. CRB20 is then ordinary Markov applied to the maximum occurrence norm and the sum of its exponential weights, on J at least four.

The relative-tail subevent B_R retains complete rooted physical geometry, relative occurrences, their number, and the contact event, so it is measurable in the exact CTR shape sigma-field. It contains no fixed absolute window. Applying CTR13 to B_R, rather than only to the full contact event, gives the retained fraction alpha = 1−3 exp(−4) at center radius 2N. No independence of center and shape is asserted.

On B_R with |C| at most 2N, an occurrence has absolute norm greater than (R−2)N. Combining that implication with CRB20 and the positive factor alpha proves CRB5, including the endpoint R = 2. All norms here are Euclidean. This step uses a newly proved whole-record bound in addition to the barycenter theorem; a barycenter bound alone would not suffice.

## 5. Stronger genuine-current lower bound: CRS1–CRS2, CRS6–CRS10

Two distinct physical source vertices y,z must belong to the same component under the adopted actual zero-field two-source current: CC proves that *every* complete component is finite, and the finite handshaking parity rule gives an even number of source vertices in each. This connectivity claim would not follow merely from convergence of finite boxes. The manuscript correctly places CC's stronger property before using the claim.

Conditional on all other counts in a finite graph, a given physical edge has a fixed count parity. In the odd case its count is positive with probability one; in the even case its zero probability is exactly sech(beta_c). Thus the unconditional positive-edge probability is at least 1−sech(beta_c), uniformly over the two-source law. Passing the zero-count cylinder event at the fixed source proves CRS6 for the original infinite current. This is not an insertion of an independent Bernoulli edge. Combining this event with the already established y-to-z connection attaches the distinct root r to the same component.

The root-dependent choice of y one step toward the origin in coordinate one gives the source ratio in CRS7, even when that coordinate is zero. The two comparison vertices obtained by an inward step in coordinate two are distinct from each other and from both forbidden sites r,y. Their weights satisfy the same exp(−1/2) lower ratio. Edge correlation monotonicity gives tanh(beta_c), and the second Griffiths inequality for the overlapping spin products gives

    G(y,z_2) >= G(y,r) G(r,z_2).

These are precisely two different retained terms of T_N(r). Therefore T_N(r) is at least h_beta E_N(r), equivalent to the claimed fraction rho_beta of their full sum F_N(y). No excluded diagonal mass has been silently retained, and no far-tail root estimate is missing.

For each root, the residual multisets {r,y(r),z} are distinct as allowed z varies. Each multiset has six orderings and the full record again has only the root repeated. Its physical parity is {y,z} and its residual odd set is {r,y,z}. The genuine positive-edge event hence gives CRS9 with the exact source factor w(r)² w(y) G(y,z), no additional factorial and no extra source denominator.

GHSC2 gives F_N(y) at least w_N(y) F_N(0) and V_N at most 16 N³ F_N(0). Applying the source ratio twice contributes exp(−1), and the fourth-power Gaussian lattice sum contributes (pi/2)^(3/2) N³. These facts verify every inequality in CRS10. Its final source sum is at least

    rho_beta exp(−1) (pi/2)^(3/2) V_N / 16.

Inserting a^4 = u^4/V_N² and the upper normalizer bound gives exactly c_1 exp(−U²/2) u²/V_N. All factors in CRS1 are strictly positive for the original positive finite critical coupling. The weaker CRB construction remains valid, while CRS provides the more useful variance cost. Neither is a uniform macroscopic lower amplitude.

## 6. Relative radius and integrated scope: CRB6–CRB8, CRB22, CRS3–CRS5

Combining the absolute relative-tail estimate with the first positive lower bound gives the variance cost V_N²/N³ in CRB6. Combining it with CRS2 gives the cost V_N in CRS3. Each exponential coefficient is exp(U²), because the upper-tail and reciprocal lower-bound factors each contribute exp(U²/2). The factor u² cancels uniformly down to positive u approaching zero.

The deterministic bound |M_N| at most W_(1,N) gives V_N at most 16² N^6. Its square divided by N³ is at most 16^4 N^9. This checks both variance-free cutoffs. Substitution of either stated logarithmic radius leaves a lost fraction K_N/(1+K_N/delta), strictly less than delta; the added one removes any sign issue inside the logarithm. The formulas work for every real N at least one and every delta strictly between zero and one.

For fixed U and delta, either physical radius has order N sqrt(log N) at large N; choosing delta = N^(−p) for fixed p positive has the same order. The strengthened version replaces nine by six inside the logarithm, while retaining the actual u-uniform relative estimate. Both statements are about an event restriction in the complete original source law.

The u-uniform inequalities integrate against any nonnegative deterministic weight. For the weight du/u, nonnegative convergence is legitimate, and the near-zero u² estimate already controls the lower endpoint; the previously adopted OIA bound is also an available finiteness input. No new thermodynamic or source-size exchange is involved.

## 7. Boundaries of the result

The hypotheses and conclusions support the following precise claims only:

- Every ghost occurrence, including the reattached marked root and every residual odd source site, lies in the retained relative occurrence block on the selected event.
- The physical paths joining those sites may leave the block. Their lengths, physical component diameter and multi-arm behavior are not bounded here.
- The full Gaussian source, its original variance, the original critical spin state and the actual response-current normalizer remain unchanged throughout.
- The proved probability lower bound is allowed to vanish with N. It does not pay a scale-uniform positive contact probability, Binder defect, magnetic upper margin, fixed-power normalization, full-sequence field limit or special conformal covariance.
- The stronger two-source argument depends on complete critical single-current component finiteness. It is not a theorem about an arbitrary supercritical infinite-current state or a union of two currents.

The logarithmic enlargement follows from the explicit paid probability cost. The review supplies no fixed multiple of N relative block and no claim that such a block is impossible.

## 8. Publication recommendations

No mathematical repair is required. One clarification would make the weaker local construction's infinite-limit passage self-contained at the point of use: state that the fixed-source finite-edge laws converge as probability laws on a countable discrete space, with the tightness/exponential moments supplied by CC §6.2, hence the odd-count cylinder event passes as well. Bare monotone convergence of increasing finite count sets, without that input, should not be presented as the only reason a finite-volume lower bound survives.

A compact combined main manuscript can use this order:

1. Original law and definitions from CRB1–CRB2 and CRB9, with the repeated-root convention stated immediately.
2. Main contact lower bound CRS1–CRS2, relative tail CRB5 and final cutoff CRS3–CRS5.
3. Moment and Gaussian inputs CRB10–CRB12.
4. Two-source finite-energy proof CRS6–CRS10, retaining the explicit CC finiteness and forbidden-site count.
5. Whole-record moment and shape-tail proof CRB17–CRB21, retaining both marking factors and the J at least four subtraction.
6. Logarithmic radius, integrated consequence, attribution and limitations.

The valid isolated three-site proof CRB13–CRB16 and its weaker CRB4/CRB6–CRB8 consequences may remain as a short appendix or as an archived precursor with an explicit supersession note. A structural merge should preserve the equations and proofs just reviewed; new conclusions or altered constants should be reviewed separately. This recommendation does not modify either author manuscript.

**Final acceptance boundary:** the complete frozen CRB and CRS manuscript pair passes. The sources, true-current law, fixed-source infinite-volume construction, constants, multiplicities and all-real-N/uniform-positive-u quantifiers used in the claims above have been checked. No original-model macroscopic-amplitude or conformal-limit conclusion is accepted beyond their explicitly stated scope.
