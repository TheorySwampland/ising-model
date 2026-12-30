# Review of the SQ extinction horizon connection

2026-10-08 UTC. Ising 3.3.5, batch 18. Reviewer: concurrency_audit.

**Verdict: PASS, with no mandatory mathematical repair.** The complete frozen [SH manuscript](source-extinction-sq-horizon.md), SH1--SH7 and its scope statements, has been read and independently checked. P23's early-query estimate and RC's local SQ covariance envelope do imply vanishing early response for every deterministic sublinear query horizon on that same SQ sequence. The weighted query law, its near-zero exclusion, fixed linear quantile, and the ES amplification intersection have the stated normalization and quantifiers.

This is a nonauthor review, not a blind review. Root is SH's author and supplied the complete candidate deduction before the manuscript was frozen. I then read the inputs and reconstructed the deduction, including checking the distinction between a selected loss-bearing query and a completed record's stopping count. I did not supply a new proof step to SH, edit its author text, or derive its inputs for the author. The prior FI intake was a separate source-scope assessment and is not a mathematical premise of SH.

## 1. Frozen identity and actual reading

The reviewed author file has 7,890 bytes / 190 LF, SHA256 744e28f9d211bec222ee56ec4d2cf1dbb1a5d580a4f526ac21f29cc64b1b42e2, Git blob d8f6cd6fddcdf01bb5c5e33ff2ecb196f3147a2a. Its complete text was read, and these identities were independently verified at 2026-10-08 17:08:11 UTC. The author manuscript has not been changed during this review.

The direct source scopes are:

| Source | Exact object and actual review reading |
| --- | --- |
| Ising 3.3.1 [ME](https://github.com/TheorySwampland/ising-model/blob/4825e9fab40d862f52de04ed085cb2b318fd624c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-marked-extinction-localization.md) | Complete LF1--356 read from immutable commit 4825e9fab40d862f52de04ed085cb2b318fd624c. 24,179 bytes; SHA256 d030bd204397f08a4d59e4a08c5986859a78fa5f49aaff20aa220757783ba53a; Git blob f11045beddaf1d943b3d9d513d5c3c92d28e0863, independently recomputed from the fetched content. In particular the original law, ME17 first-killing representation, full-lattice passage, ME26 localization, ME28, and the later scale restrictions were all read. |
| [RC](original-component-riesz-capacity.md) | Sections 1--3 completely read, including the exact RC2 record sequence, both MMS uses and the entire RC8 proof; Section 6's fixed-scale passage was also read. 16,021 bytes / 251 LF; SHA256 14d38bba92010b8840d4bf2ddeedd5c7ce51a0b39abd4e94099b25118a88772f; Git blob f69e616b5f9132d285a33df8bd3cc67958c647dd. The rest of RC's capacity theorem is not required for SH. |
| [ES](source-extinction-pairing-separation.md) | Section 4, ES12--ES13 and its complete nonnegative-sum proof, plus Section 5's critical passage for these formulas, directly read. 15,443 bytes / 304 LF; SHA256 747423b7d7a5b0bb23a84773360f56cbf6713eab0f66fecd58ee05bbc25e0cb8; Git blob 4a1be4ba84f75a622f75e97221bc2bc19768674a. This is the only ES consequence added to the horizon estimate. |
| Ising 3.3.1 [P23 review](https://github.com/TheorySwampland/ising-model/blob/4825e9fab40d862f52de04ed085cb2b318fd624c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/review-p23-marked-island.md) | Earlier in this same intake, LF1--65 and LF144--257 were read for provenance and the FI scope. Its 34,747-byte content has SHA256 63518c71050d490eda156e6be5195afbcb1512ecb7ffdc5971ed015ffd9da675 and Git blob e7fb7e01ec6e2609a7018e42b88c36af1bd2b7c0, both independently verified. I do not claim to have read that entire review. SH's author separately reports a full reading. |

The ME and RC primary-current, critical localization, SQ existence, MMS, and susceptibility ancestors remain adopted at their stated scopes. This review does not claim to have freshly audited every ancestor or primary paper. No diagnostic was run or imported. Local hashing and document validation are not mathematical numerical tests.

## 2. The exact original law behind the early budget

ME first constructs the full infinite critical law at each fixed Gaussian radius. Its original ordered physical pair has weight \(w_aw_bG_{ab}/V\), with repeated marks retained; the two-colour query rule is driven by the original charges. The finite mean of the source-normalized response is established before the Gaussian radius is allowed to vary. In particular the identities used in SH are
\[
 E_\mu\mathcal X_1/V=2-2\delta+l,\qquad
 E_\mu\mathcal X_2/V=l,\qquad 0\le l\le\delta.
\]
No finite mean of the number of queries is needed.

I checked why ME28 can legitimately control an original-law expectation even though its proof uses a changed-source experiment. ME17 cancels the original prefix normalizer against the inserted-source numerator at each feasible prefix, and sums the first forbidden original branches. It identifies early original drift mass with first-killing mass, with the killing query numbered from one. This does not replace the original history law by a product of two source-pair histories.

The next step is a deterministic mark constraint. At the first killing, a queried remaining-graph bridge separates the two response marks. On the full cubic lattice one side is finite, all of its original lattice boundary has been queried, and its diameter is bounded by that boundary size. The queried edge is rooted within the number of elapsed queries of an original physical mark. Thus a killing by query \(n\) forces a cross-pair distance at most \(2n\). This is the specific reason ME's four-mark marginal domination may be used. It would not authorize domination of arbitrary coloured history events.

The four cross-pair union bound gives \(4s_R(2n)+4h_R(2n)\); the original Gaussian identities give \(s_R(r)\le\chi_r/\lambda_R\) and \(h_R(r)\le C(r+1)^3/R^3\). These are exactly the law, factors, and normalizers appearing in SH2. The use of a full infinite lattice is essential: a finite free-box exterior would not be a boundary paid for by the queried edge count. SH preserves ME's order of construction.

## 3. The SQ envelope and shell sum

RC2 retains one previously selected record or quasirecord sequence. With \(R=\lfloor n_*/16\rfloor\), \(h=G(n_*e_1)\), its past envelope gives
\[
 G(re_1)\le C_{\rm rec}h
       \left(\frac{n_*+1}{r+1}\right)^{3/2},
       \qquad 0\le r\le n_*.
\]
Lower MMS on \(B_R\) gives \(\lambda_R\ge cR^3h\), with the original full Gaussian source. Upper MMS then gives RC8 on distances at most \(2R\). The integer \(n_*\) defining the SQ record is distinct from SH's query horizon \(n\); no comparison between the two is silently assumed beyond \(n\le R\).

When RC8 is stated for two vertices in \(B_R\), it still gives every displacement with sup norm at most \(2R\). Since these SQ radii are integers, each such integer vector is a difference of two vertices in \(B_R\), coordinate by coordinate. Translation invariance therefore gives SH3 exactly. The record envelope includes \(r=0\), so its bound covers \(G(0)=1\); discarding the diagonal is unnecessary and would change the small-horizon argument.

For \(1\le n\le R\), every shell in \(\chi_{2n}\) lies in this valid region. The sup-norm shell at radius \(r\) has at most \(C(r+1)^2\) sites. Multiplication by \((r+1)^{-3/2}\), followed by the elementary sum of \((r+1)^{1/2}\), gives
\[
 \frac{\chi_{2n}}{\lambda_R}
 \le CR^{-3/2}(n+1)^{3/2}.
\]
Thus SH4--SH5 have the correct exponent and normalization. The constants are deterministic and uniform over this fixed SQ list. No defect hypothesis enters this part.

Every deterministic nonnegative integer sequence \(n_R=o(R)\) eventually obeys \(n_R\le R\). SH5 therefore proves the stated vanishing bound, while \(n_R=0\) is handled by its empty sum. Applying the estimate with a radius-dependent finite horizon after the fixed-radius law has been constructed does not interchange an outer-volume limit and a time or radius limit.

This is a scope-restricted improvement over P23's \(o(R^{2/3})\) consequence: P23's latter estimate holds for all sufficiently large real radii, while SH applies on the explicitly fixed SQ list. SH does not assert that an arbitrary separately chosen small-defect list can be placed in that SQ. The conditional small-defect subsequence used later must actually be a subsequence of it.

## 4. Probability normalization, query numbering, and the two limits

For \(m_R=2-2\delta_R+l_R>0\), nonnegative summation gives
\[
 \sum_{j\ge1}\int
 \frac{\mathbf1_{\{j\le\tau(\beta)\}}L_{1,j-1}(\beta)}
      {V_Rm_R}\,\mu_R(d\beta)=1.
\]
Thus SH6 is a probability on a full original record and a selected loss-bearing query. It first weights records proportionally to their total response and then selects the query proportionally to its response within that record. It is not obtained by independently normalizing every record while leaving its original probability unchanged.

The one-based event \(j\le n\) is exactly the zero-based sum \(0\le k<\min(\tau,n)\). Consequently the probability identity following SH6 is exact, with no off-by-one or replacement of \(j\) by \(\tau\). Repeated physical marks have zero-length traces and hence zero response weight, while still being retained in the original measure and its normalizers.

On a small-defect subsequence of the same SQ, \(0\le l_R\le\delta_R\) gives \(m_R\to2\), so \(m_R\) is bounded away from zero for all sufficiently large radii. For fixed \(0<u\le1\), put \(n=\lfloor uR\rfloor\). When \(n\ge1\), SH5 applies and \((n+1)/R\le u+1/R\); when \(n=0\), the event is empty. Taking the upper limit in radius proves SH7. Letting \(u\downarrow0\) only afterwards gives
\[
 \lim_{u\downarrow0}\limsup_{R}
 \widehat\mu_{1,R}\{j/R\le u\}=0.
\]
This is a near-zero mass exclusion. It requires neither tightness nor an existing limit law of \(j/R\), and permits mass to escape to infinity.

For the fixed quantile statement choose \(u_0\) sufficiently small that the right side of SH7 is strictly less than \(1/2\), for example less than \(1/4\). The definition of upper limit then gives at least half the weighted probability beyond \(u_0R\) at every sufficiently large radius of that subsequence. The phrase “sufficiently small” in SH accommodates this strict margin.

For any sublinear \(n_R\), the early mass tends to zero without a defect assumption; subtracting it from the exact total \(m_R\to2\) gives the claimed late mass tending to two. A fixed positive fraction \(uR\) instead gives the displayed quantitative probability upper bound; it would not justify asserting late mass tends to two at that fixed \(u\).

## 5. Intersection with source amplification escape

ES12 uses the same probability on original records and a selected loss-bearing query, with its index called \(k\). Relabeling it by \(j=k+1\) makes it exactly SH6, not merely a law with the same total mass. On the support of this probability \(L_1>0\); if \(L_2=0\), the ratio is \(+\infty\). For each finite deterministic threshold \(M_R>0\),
\[
 L_1\mathbf1_{\{L_1/L_2\le M_R\}}\le M_RL_2.
\]
Summation and the exact second-response budget give ES13 as
\[
 \widehat\mu_{1,R}\{A_j\le M_R\}
 \le \frac{M_Rl_R}{m_R}
 \le \frac{M_R\delta_R}{m_R}.
\]
If \(M_R\delta_R\to0\), this tends to zero on the same small-defect subsequence. Taking \(M_R\to\infty\) subject to that condition, when desired, gives the stated growing amplification interpretation.

The simultaneous event follows by the ordinary union bound on this very probability space. More explicitly, for fixed \(0<u\le1\),
\[
 \liminf_R
 \widehat\mu_{1,R}\{j>uR,\ A_j>M_R\}
 \ge1-C_4(u^{3/2}+u^3).
\]
For \(n_R=o(R)\) in place of \(uR\), its probability tends to one. Neither assertion requires independence of query number and amplification. Neither compares this weighted measure with the unweighted \(\mu_R\) record law, an independent hard native set, or a fresh-spin posterior.

## 6. Accepted consequence and remaining gap

The new connection consists of the shell-sum refinement and its consequences on the original fixed SQ list. P23 retains priority for the coefficientwise marked-response domination, first-killing representation, early-query geometric localization, original critical ME28 estimate, and its all-real-scale conclusions. RC supplies the already proved local envelope; ES supplies the already proved amplification estimate. FI's terminal-island budgets are separate late intake and were not used in this proof.

The connection shows that a hypothetical vanishing-defect subsequence on this SQ places its response-weighted selected queries beyond every sublinear horizon, with little mass near zero after division by \(R\), and simultaneously beyond slowly growing amplification thresholds. It supplies no unweighted query-count probability lower bound, no many-bridge lower bound, and no transfer of this positive weighted response into original native capacity or information. Those unpaid interfaces and the original non-Gaussian conformal full-limit problem remain open.
