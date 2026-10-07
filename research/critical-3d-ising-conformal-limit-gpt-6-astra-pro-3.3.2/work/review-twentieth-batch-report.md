# Independent review of the twentieth-batch reports

Review date: 2026-10-07. Unit: Ising 3.3.2. Scope: the final README/status additions, their mathematical scope, constants and attribution, and the root reconstruction. This is a report review, with the proof reconstruction and source audits identified below; it does not introduce an additional research claim or extend the peer intake beyond its frozen boundary.

**Verdict:** pass for the versions in §1. Two necessary uniform-quantifier corrections to the README were requested and are present in the reviewed final bytes. No outstanding correctness or scope repair was found. All five original obligations remain open as final obligations; neither their solution nor their negation is claimed.

## 1. Exact reviewed versions

The two section files are the additions intended for the unit README and `output/status.md`. The main proof publication copies were checked byte-for-byte against the complete manuscripts read by the assigned reviewers.

| Reviewed object | Bytes | SHA-256 |
|---|---:|---|
| `batch20-readme-section.md` | 6388 | `49232f012538e95168b9057761eab3e893cd10b4ed718b2b38ee0359703e5380` |
| `batch20-status-section.md` | 10324 | `2fbda14565db558fb8dfbf7ed3aa4b846616e85a7dd09762167c9ff743e4e263` |
| `work/review-twentieth-batch-root.md` | 17000 | `55aed1ba78b5873444377df8bc5b722ec92a1758fef94c093e870aef6fa82102` |
| `work/complete-taylor-transport-rate.md` | 21586 | `fb2c1ebc71b274c5140fd0b49bc3d4801e73ced38834d1c98619d2aff99baee7` |
| `work/gaussian-observation-heat-criterion.md` | 15680 | `de93aa01151f711f15cbc9ebde8b0e5cd647038146d05ee4e585119adff3e388` |
| `work/lifetime-surviving-covariance.md` | 10103 | `46a67945ce0e99be463908010328c4f6cf325ee60715411d4f858d7ff399d79c` |
| `work/review-complete-taylor-transport-rate.md` | 14291 | `7fc2d346bbd4ee83e82b2a00be90da750086d432ac68180161e732a6bf594883` |
| `work/review-gaussian-observation-heat-criterion.md` | 15866 | `8f1a61e6451ea9bc6b848b2f21cff3669264f366dbe9750c4994ca957baf306a` |
| `work/review-lifetime-surviving-covariance.md` | 12453 | `ba6ad2a7fea175f83ed90507cc7bce257d3462503ff7387b120d1d599d658469` |

The section Git blobs are respectively `63cee193ecd6bbdcdebf96701caa9bf951242c30` and `2cb13670d781938a297ab67ef17c8ebdcda6048e`. Their hashes bind only these new sections, not an independently reconstructed final concatenation of the entire README/status files. Publication assembly and the final source-index check remain the publisher's separate task.

The Taylor review was first read in its 14280-byte scratch version, SHA-256 `1d2570567242cd7abd39c9ee266858c93c312f3c158571f3199a4b8f61e6da11`. A full diff against the publication copy shows exactly one change, “I also checked” to “The reviewer also checked”. This changes no mathematical statement or review scope.

The present reviewer fully read both report sections, the final root reconstruction, the complete TR and GH manuscripts and their independent reviews, and previously reconstructed LC1–LC15 in the separately bound lifetime review. The substantive frozen intake records for units −2, 3.3.1 and 3.3.4 were also read. This review uses those records for their stated source scope; it does not claim that every older proof in each unit has been re-reviewed here.

## 2. Complete Taylor transport: rate, normalizer and observable

The README statement and B20.1 correctly report TR19–TR25. The source input distinguishes the finite odd-source relative spin-ratio error

\[
C[k/\log R+k^3R^{-c}]
\]

from the complete marked exterior TV error

\[
C[k/\log R+k^2R^{-c}].
\]

Their sufficiently large outer-scale threshold is independent of the finite odd cardinality k. The estimates may have a large right side at large k; they do not require that every order retained in the Taylor sum have a small pointwise error. Under the original positive odd Taylor law the ordered occurrence count has every fixed moment uniformly bounded for the stated bounded positive tilt interval. Consequently the polynomial errors can be integrated over all orders. The conditional list density is exactly ρ/Eρ, and its comparison is controlled using E|ρ−1| before handling that averaged normalizer.

This verifies the reports' claim that there is no Taylor-order cutoff. Excluding repeated or nearby labels on a geometric good event does not silently change the final source law: the comparison restores their original bad-event probabilities. The compared record contains the original ordered list, the total-current exterior integer counts including crossing edges, and its original indexed marked partition. It is not a retained-first-color multi-hole record. The infinite-volume use is a mixture of previously constructed finite-source laws, not a current whose source set is itself infinite.

The stated window is ζ<1/45. In the displayed explicit choice, the converted exponents satisfy

\[
ra=31/1600>1/52,\qquad \nu b=1599/50000>a=31/1000,
\]

\[
\kappa-2b=1/500,\qquad rb=41/400,\qquad rc=1/800.
\]

Thus ζ=1/52, buffer exponent 41/400 and a permissible power remainder 1/800 are consistently reported. The weighted mixture argument uses the higher list moments to preserve the inverse-logarithm leading term for Ω, its function d and the wired count. It does not claim to improve the older stronger scalar profile estimate. The exact local-edge RN comparison is restricted to the observations actually preserved by the common kernel; the reports explicitly exclude arbitrary indexed-partition observables from that additional conclusion.

Both reports correctly state the limitation. Directly summing the available window bound along order N^(1−ζ) windows gives no vanishing macroscopic error. An inverse logarithm itself has divergent integral in dN/N. This identifies an inadequacy of these available bounds, not an impossibility theorem for a better signed estimate. The missing HI43 law and its scale estimate are not supplied by the enlarged complete-total-current record.

## 3. Complete lifetime: the initial variance and the constant

The reported process is the actual repeated complete-component deletion with fresh currents in each surviving domain and the unchanged source restricted to that domain. Each nonempty step removes a positive-source vertex, so every finite experiment has a deterministic source-count bound on its lifetime. No statement about a fixed visited Gaussian core is applied inside the translation-asymmetric remainders.

Let Δ_j=V_j−V_(j+1). The clock input and predictability yield the complete-lifetime estimate with the nonnegative defect supermartingale; its maximum is introduced only after the conditional estimate. The initial variance normalization then gives

\[
J_j=\Delta_j/V_0,\quad \sum_jJ_j=1,\quad
E\sum_jJ_j^2\le A\sqrt{\delta_0},\qquad
A=\frac{10\sqrt2}{3\sqrt3}.
\]

The pure surviving-pair drop obeys 0≤Y_j=C_j/V_0≤J_j. Therefore

\[
P(\max_jY_j\ge\varepsilon)
\le A\sqrt{\delta_0}/\varepsilon^2.
\]

Since A²=200/27, the inverse lower-deficit constant is exactly 27/200. B20.2 and B20.3 preserve this factor and V_0 throughout the entire lifetime, including near extinction. A jump measured only relative to the current V_j would not be the reported witness.

The converse in B20.4 uses the first-step pure response and its omitted endpoint term in the original unperforated Gaussian model. The established source term is O(χ_N/N³)=O(1/N). Thus

\[
\delta_N\le C/N+\varepsilon+(1-\varepsilon)p_N^C(\varepsilon)
\]

does not require a new Gaussian estimate in random domains. The interpolation fixes the realized removed set K after drawing it from the original current law. Integrating the coupling covariance with each original coupling J_e correctly expresses the surviving-pair drop. GKS supplies nonnegativity; it gives no positive integral without further input. There is no substitution of an independent augmented-intersection law.

The Gaussian extension fixes real N first, runs each finite experiment over its whole lifetime, exhausts outer free boxes for a fixed source cutoff, and then removes the cutoff. Both inequalities pass to the same nested limsup event probability because their constants and initial deterministic quantities have the required uniformity and convergence. Neither a unique infinite Gaussian deletion history nor convergence of an event indicator is asserted.

The reports also preserve the scalar nature of the conclusion. Vanishing of δ_N is equivalent to vanishing of every fixed-threshold lifetime event, and through the existing scalar Lee–Yang and moment bounds to a standard-normal limit of this one variance-one Gaussian-source probe. It is not full-field Gaussianity or uniqueness. A uniformly positive liminf at one fixed threshold gives a uniform fourth deficit; a positive limsup gives only a subsequential witness. These are distinct quantifiers, and neither positive event assertion is proved here.

## 4. Observation heat: source preservation and the unresolved response

GH retains the full original summable Gaussian magnetic source in M, F, V, the fourth-cumulant slice and its even-channel response. Only the observation coordinates are multiplied by a fixed smooth cutoff χ. The compressed positive trace-class matrix has a trace bounded below by m_*>0 and Hilbert–Schmidt square bounded above by δ_N. This lower trace is a compression estimate; it is not a replacement of the original source variance by a compactly supported source variance.

The observation vector χ√(w_NF_N) has the stated N²-scaled Dirichlet energy after division by V_N. The proof uses the Gaussian weight, weighted ℓ² and the susceptibility comparison. It does not assume summability of the critical two-point function, a critical exponent, a fixed-power tangent, or a nonzero pre-existing field limit. The spectral Jensen argument is applied to the observation matrix divided by its own trace; it does not renormalize the magnetic source.

The exact even-channel identity is η=2(1−R), with R the normalized Gram kernel and 0≤η≤2. The ordered-pair response and fractional Dirichlet form retain the factor 1/(2V_N). Their heat-trace estimate yields the exponent 3/(2s) in B20.5 for 0<s≤1. Subtracting the established O(1/N) endpoint error gives the same response criterion for every Γ scalar admitted by the prior bounded-statistic limit. This remains a criterion: no uniform upper bound on the actual T response is proved.

B20.6 correctly keeps both the factor t^(3/2) and the positive-part square. One fixed heat time and a bracket bounded below independently of N suffice for a uniform defect. Merely positive brackets depending on N, or a sequence t_N tending to zero without compensating control, do not establish the reported uniform conclusion. The normalized response tending toward two on a Gaussianizing subsequence is an N-first, then small-time statement, compatible with a zero small-time limit at each fixed N.

The final GH25 statement is correctly limited to **direct heat weight**. Its diagonal-strip contribution is at most

\[
C t^{-3/2}\big((h+1)/N\big)^3.
\]

A subpower strip therefore gives vanishing direct weight at fixed positive heat time. This does not exclude transmission of local Gram information. The reports expressly retain the square-root Gram triangle inequality: k local hops whose η is at most ε_N imply endpoint η at most k²ε_N. For order N/h hops, the sufficient local precision ε_N=o((h/N)²) is correctly stated. The current Taylor comparison has neither been identified with this even-channel η nor shown to provide that precision. The corrected fusion assumption 0<α≤2 in GH24 is also retained in the final proof reviewed here.

## 5. Frozen peer intake: what is newly discharged

The original own checkpoint is `091f624db172fa13f313a83af0057b9e04fabb20`. The new intake uses `36721ad31a54f84965e18069de05c8c2c9e664d6` and the later merge `ebb004c0d9f62e2e27cd89c79249941493201241`; the older 3.3.5 transfer has the already recorded `731a34cea511eda2cdbad84cda6fa59755af6209` source boundary. Subsequent repository movement does not retrospectively enlarge this review.

The unit −2 contact theorem (42) at the new frozen source matches the symmetric bond covariance, projection and Dirichlet norm in 3.3.5 HQ. Its discharge is an actual new input. The historical nineteenth-batch statement that the necessary −2 text was unavailable is no longer asserted as a current fact. The transferred r^−5 self-covariance and r^−7/2 mixed ordinary-bond upper bounds, including the stated fixed lattice differences, are unconditional lattice upper estimates under their actual source hypotheses. They do not require introducing a fixed-power tangent as an extra premise.

The reports accurately preserve the other boundaries. Positive ordinary contact disappears on separated reflected supports. The O(N) upper estimate for the squared symmetric OS quantity proves neither a finite positive stress norm nor divergence. The centered, midpoint and outgoing conventions are kept distinct. Axial second-order information is not promoted to a joint o(|k|²) remainder. No Γ lower bound is obtained from these ultraviolet upper estimates.

Relative deletion persistence and the single-vertex visited-loss identity have also been separated correctly. The sufficient relative horizon mT/(DV)→0, or m√δ→0 using the scalar bound, does not prove H24 or T/(DV)=O(δ). The original Gaussian-core visitation estimate is not uniform translation control in a random remainder, nor domination of the full component law. Unit 3.3.1's failures of stronger conditional/intrinsic-cover intermediates do not refute its averaged native comparison conjecture or the actual critical Gaussian-source family. Unit 3.3.4's same-law-subsequence kernel continuity and detector propagation do not manufacture the missing initial detector or identify different field-law subsequences.

The reviewed intake record hashes are −2 `cb6befa46dde304dc8a5bd2fd1d0869cd2528e6fe8a455f48be30caeb5777d3e`, 3.3.1 `0769e2e8a99f0b4f26b51974389959450415f751d4e6d3f14051395cb82bfb11`, and 3.3.4 `1301da4cb5004aaa347152f95d954e52fcca56bde9549fc68c346ebd55d98642`. Their exact fixed-ref blobs and earlier source materialization corrections are recorded in the intake manifests. This report does not repeat the full ancestry audits or treat peer review labels as replacement proofs.

## 6. Root reconstruction and the original five obligations

The final root reconstruction was read in full. Its source-reading declaration distinguishes complete new-main-text reads, work delegated to the independent branches, and retained bounded earlier audit scopes. Its lifetime constants, fixed-time heat quantifier, source-preserving observation construction, and adoption of HQ match the final main proofs. Its identity table matches the three main publication copies; the only Taylor-review wording change is documented in §1 above.

The five original obligations remain accurately open as the requested final conjunction:

1. A fixed pure-power normalization with one nonzero constant and exponent 1/2<Δ<1. The present source-normalized and response estimates do not determine that amplitude.
2. Full-sequence field convergence in the required distribution space with the full required Schwartz mixed-moment conclusions. Existing tightness and subsequential moment-transfer statements do not identify a determining full-field law across all meshes.
3. Non-Gaussianity of the required limit. Neither the positive original-variance lifetime event nor a uniform bound on the actual even-channel heat response has been established.
4. The final required OS conjunction for that same constructed limit. Existing finite-lattice positivity and conditional or subsequential inherited properties do not supply the missing limit construction and all its required properties together.
5. Smooth separated correlations and the complete stated Möbius/special-conformal hierarchy. Local covariance bounds, contact removal and rotation transfers do not establish this final hierarchy.

In addition, the signed or positive-part integrable Gaussian scale drift remains unproved; even a successful single-source scalar drift estimate would leave mixed probes. The reports do not turn either new non-Gaussian criterion into an unconditional lower bound, nor their failure into a negation of the original conjecture.

## 7. Repairs requested and closure

The initial README lifetime paragraph said that a “positive event probability” would be the desired witness without specifying the required scale quantifier. It now explicitly requires a uniformly positive liminf of p_N^C(ε) at one fixed ε. The initial heat paragraph similarly spoke of a “strictly positive bracket”; it now explicitly requires a uniformly positive bracket at one fixed heat time. The status section already expressed these distinctions correctly.

Both corrections were verified in the exact final section hashes in §1. GH's direct-weight scope correction and α range were likewise already present in its bound final version. No outstanding necessary mathematical or attribution correction was found in the two report sections or the root reconstruction. This verdict does not certify later edits, final remote publication, or a solution of the original problem.
