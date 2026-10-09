# Publication91 report: complete scope and transcription review

Unit Ising 3.3.2. Reviewer: `/root/batch90_magnetic`. This is a complete review of the publication report, against the exact frozen mathematical bodies and their existing complete reviews. It is **not another independent mathematical proof review**. In particular, this reviewer authored MCF, already supplied the one complete nonauthor BFA review, and read TCP and its existing review for this report preparation.

**Final verdict: PASS for report v2. Required report corrections remaining: zero. Scope blockers remaining: zero. Original problem: OPEN.** Two necessary precision corrections were identified in report v1, accepted by root, and written into a separate v2. The unchanged v1 remains historical evidence. None of the six frozen mathematical main/review bodies was modified by these report corrections.

## 1. Exact report subjects and complete reading

| Subject | UTF-8 bytes | Literal LF | CR | SHA256 | Git blob |
| --- | ---: | ---: | ---: | --- | --- |
| Original report v1 | 24158 | 264 | 0 | f939913766576b64dd5edbd14fca20a95482854f2ce03e2a4b5bbb87ec115761 | af27e1d44d17e29d021de62f753c14e7de9cbe04 |
| Accepted report v2 | 24403 | 264 | 0 | e09cf05ee4c79da5b99bb058781d901574693839c8995dc3349c7a4993b6c360 | 960121d8c606d1c868367ff6ecb53d864b71484f |
| Supporting resumption v1 | 14208 | 106 | 0 | 83380523592c3f038be8b4bcd71640f33f0c72f202068d3f81759ae745db077f | 1c55b25283f500c50547df578cf1a869f6eeb663 |

The exact local subjects are `intake/batch91-report-v1.md`, `intake/batch91-report-v2.md`, and `intake/batch91-resumption-v1.md`, relative to `/workspace/scratch/cdace60ee3c4/`. All have a terminal LF. Complete immutable reviewer copies are retained under `intake/batch90-magnetic/report91-review-source/`.

The complete v1 report was read before the two corrections were sent to root. The complete v2 report was then read in LF1–180 and LF181–264, with untruncated output. The supporting resumption was read in complete LF1–106. The complete v1/v2 textual difference contains only the two corrections described in section 2 below. Neither the v1 reading nor the v2 reading is inferred solely from that difference.

The final report assessment covers the introductory status/links, all eight numbered sections, every displayed formula, all table rows, the original-problem statement, source credits, roles, and prospective execution boundary. The resumption is a supporting source for the report's late-reading declarations, not a separately awarded mathematical review subject.

## 2. Required v1 corrections and their actual v2 resolution

**Correction R1 — scalar-envelope hypotheses.** Report section 4 originally introduced only a “homogeneous reference mean” before the scalar MCF inequality. MCF Lemma 2 needs the actual finite reference-site domination and the sublinearity property used at the larger comparison field. Without stating those conditions, the report could be read as allowing an arbitrary reference mean unrelated to the finite base model.

V2 now expressly assumes that `m_0(v)` dominates every site mean of the actual finite base models at field `v` and satisfies `m_0(av) <= a m_0(v)` for `a >= 1`. Together with the displayed nonnegative row budget and `D m_0(h)/h < 1`, these are the properties used to set `v=h/(1-k)`, bound `m_0(v)`, and apply the finite vector barrier. The actual original critical and subcritical envelopes in MCF satisfy the fuller stated Lemma 2 setup by the existing GKS/GHS input. The report now presents a sufficient, correctly scoped consequence.

**Correction R2 — which vanishing statements are equivalent.** The original first row of the section 7 outstanding-estimate table could identify BFA33 with the CE event-mean objective. BFA33 is a sufficient nonnegative upper estimate. Neither BFA nor CE proves the converse equivalence between that sufficient upper estimate and the bounded-response mean.

V2 now calls BFA33 a sufficient upper bound, and separately identifies vanishing of the CE event mean with vanishing of `H_E(f)` through the paid CE comparison error. This is valid on the same family, where `ell_R <= delta_R -> 0`. Indeed, `0 <= H_E(chi)-H_E(f) <= b(ell_R)` with `b(ell)->0`; the existing fixed covariance guard also provides the pointwise comparison `rho chi <= f <= chi`. No equivalence with BFA33 is asserted after the correction. The resumption's final paragraph likewise presents the two possible upper-payment tasks without calling their upper integrands equivalent.

Both corrections concern report precision. They supply no repair, new estimate, or new assumption to a frozen mathematical main. Root wrote the v2; this reviewer did not edit either report subject.

## 3. Binding to the three accepted mathematical results

| Mathematical object | Bytes / LF | SHA256 | Git blob |
| --- | ---: | --- | --- |
| BFA main | 26677 / 474 | 3711c188476612fce858415ec59de4ddc9615bc07c46083044f9ba78c1681720 | 9145436b5f7cca57b50f8c2cdb2d3f5555c377ef |
| BFA full review | 27819 / 281 | c7dd2e44f1c72ae7c814304a13ebb5cc8ada906b20d5982c0dbfc55230fbef27 | 375baf1ce9a4c74ffb23f572f2cbba1600e31ee3 |
| MCF main | 26555 / 464 | e599be96936c0bed681af067b42dc5066d7516d9f16d358af1824b92747b253d | 6921ea8f2ec0c44e11e004a46bbaa1dc554749e0 |
| MCF full review | 26178 / 234 | 0b4d9b83a96211f4751e6ebd91f5abee413510042cc425303c10a10971d29e41 | 417e3535791f0278512e68403f92564509e39a68 |
| TCP main | 17092 / 213 | aae211fbe753035915a3f0711020b5935b7c711e02c50704300b71b8e7d5fa31 | 592321df6fef2adfc0835be94473388e693e7cc5 |
| TCP full review | 24552 / 167 | 12c381e87d8b94587e5106df57c0d9d61652c230b56d452b37ca5f40e0f81888 | 49bda869579233e4178346638f16ceadd50b50f6 |

All six objects were already personally read completely in this continuation in their appropriate roles, and their entire current bytes were rehashed for this report review. They match the previous freezes. Each has zero CR and a terminal LF. The report's six Git identities and three PASS statements agree with these actual objects. The existing complete reviews find zero required corrections within their stated mathematical scopes.

This review reuses my own complete prior readings without calling them fresh independent votes. The BFA main was read for its full nonauthor review, including its direct source proofs and scope audit. MCF is my authored frozen body; I subsequently read the complete independent MCF review and its identity JSON and accepted PASS without modification. TCP main LF1–213 and full review LF1–167 were read for publication preparation, with a separate reading receipt. The final source/identity JSON records these roles separately.

### S1 — Original problem and equal source status

Section 1 preserves the fixed original cubic nearest-neighbor zero-field free critical Ising state, the single constants `c > 0` and `Delta_sigma in (1/2,1)`, and the pure-power field `c a^(3-Delta_sigma) sum sigma_x f(ax)`. Its all-real-mesh convergence in `S'(R^3)` is stated without subsequence extraction. The same field still needs the original non-Gaussian, scalar OS/clustering, separated smooth Schwinger, normalized Riesz two-point, and full allowed finite-image Möbius/SCT conclusions.

The report does not reintroduce a separate mixed-moment uniform-integrability gap after the appropriately normalized field-law limit. This preserves the adopted implication rather than registering an ancestor result as new. The thirteen units remain equal in evidentiary status, and only this unit is designated writable. None of the conditional or finite-graph results is reported as closing the original target.

### S2 — BFA actual law, denominator and complete future balance

Report section 2 correctly keeps the original generating-pair and independent physical-target law, full positive Gaussian window, symmetric-difference source labels, and proper likelihood only through its existing pre-target-separation stop. The definitions of `R`, `kappa`, `Q`, and `f=Q/(1+Q)` match BFA1–BFA6. The physical marks are not erased when source labels cancel.

The actual completed mass uses original answered decrements `h`, and the expectation sums only `k < nu`. This matches the original-heavy-answer OC completion. A future-dependent score remains under `E_P sum h F`; only predictable scores may use the old compensator. The report explicitly distinguishes the ACT affinity completion, so the late future conditions are not inserted into a predictable budget.

The same frozen prefix source is retained throughout the future expansion. The equality `Q=T+A^sh-B^src-K` preserves `G_0 s_k` in every unbarred term; division by the same selected-prefix `1+Q_k` is correctly applied. The bounds `bar T+bar A^sh <= 1`, `bar B^src+bar K <= 1`, pointwise complete absolute mixed variation at most two, and integrated bound at most `2 H_E(1) <= 6` agree with BFA. The report establishes absolute integrability before discussing the signed rearrangement, without assuming an expected lifetime or discarding the mixed sign.

Terminal frozen-source infeasibility and the ordinary loss term are both controlled by the actual target loss `d_beta`. Since each lies in `[0,d_beta]`, their combined absolute error has coefficient one. The displayed Holder error is exactly `B_p ell_R^(1-1/p)`. The report correctly removes the old likelihood-cap multiplier from this bound while retaining the initial IP-H moment and the original source normalization. It does not infer a new source-free ordinary variance budget.

### S3 — BFA conditional positive mass and actual-history probability

Section 3 explicitly assumes the same H/IP-H deficit-collapse family, `0 < delta_R -> 0`, old proper cap/stop, old FD exponent restrictions and positive crossing `n_A >= n_0 > 0`. It does not construct that family or prove the crossing premise. The positive constant `c_*=n_0-log(1+n_0)` is correct.

The compact positive-Q sector is credited to the old PQ lower response and FP positive-power budget, not advertised as a new PQ or FP theorem. The threshold removal costs `B_p delta_R^((1-1/p)(1-zeta))`, for each of the two terminal bad conditions, match the actual complete-record Holder removal. The NQ input is explicitly its padding/prediction result; its later quadratic-response theorem is not made a premise.

The retained query conditions match BFA26–BFA30: positive actual decrement, supported genuine nonbridge, both first prospective answers feasible, both original source kernels below the old `delta_R^gamma`, and both shifted kernels bounded by `((1+t)^2/t)(q_++1) G_0 delta_R^gamma`. Here `t=tanh beta_c`; the report separately distinguishes the later radial parameter. The additional source exponent is credited to the old small-`G_0` condition rather than a new mark-separation hypothesis.

Terminal NQ control preserves free variance at every actual later prefix, including the terminal graph, and the report does not broaden the core/one-endpoint observer outside its exact NQ definition. The two future alternatives and the `f_-/2` coefficient agree with the normalized decomposition. They are complete-record conditions, not a newly predictable stop.

The original-P probability bound `(c_*/(2 B_p))^(p/(p-1))` follows from selected mass at least `c_*/2` and `sum h <= 1_A xi`. The analogous branch bound uses `4 B_p`; the report correctly allows that branch to vary with scale. Positive existence of a supported actual query is not converted into a lower bound for each individual discrepancy, occupancy of an old specified cycle, or an unconditioned theorem without the stated family.

The sufficient BFA33 integrand is nonnegative and at most one. Its vanishing is explicitly unpaid; no signed cancellation, weak-source upper bound, or small terminal ordinary variance is said to prove it. The v2 table correction preserves this distinction from CE's equivalent bounded objective.

### S4 — MCF finite coupling flow and field/domain scope

Report section 4 correctly counts each unordered Ising pair once. Its derivative inequality is the GHS covariance-matrix bound with `Delta m+b'`, and its row budget has no factor two. The vector barrier requires the initial mean domination and a nonnegative compensated path. The final assertion is a magnetization comparison; the finite intermediate Gronwall coefficient can contain the volume without leaving a volume-dependent error in that assertion.

Correction R1 restores the scalar reference-site envelope and sublinearity used by MCF Lemma 2. The nonuniform finite row-sum setup and final scalar denominator agree with MCF8–MCF14. The report makes no stochastic-order claim for spin configurations or current supports. In the actual application the finite graphs are free; it does not silently replace a plus-boundary mean by an infinite free zero-field mean.

The exact radial density keeps `q=t+6 beta_c` at boundary sites, the original nearest-neighbor interaction, and the actual homogeneous field. It is the RP/GW state, with genuine free exhaustion first at each fixed positive `t,h`; the report does not require uniqueness of every radial Gibbs state. The lower and upper comparisons are inherited through inequalities and fixed-parameter thermodynamic passages, not infinite-volume differentiation.

The constants `d=6 beta_c`, `s_t^2=q/t`, `a_t=min(1,(t+1)/q)`, `D_t^+=d^2/q`, and `D_t^-=d(d-1)_+/q` all agree with MCF15. No numeric critical coupling or assumed sign of `d-1` is needed. The lower bound is unconditional, including the large-response subcritical-reference case; the upper bound retains both `h/t` and its explicit positive-denominator condition.

### S5 — MCF relative response, all-real scale and unpaid margin

The displayed relative error `K/t (1+m(h)/h)` is correctly restricted to a bounded positive field range and the condition `D_t^+ m(h)/h <= 1/2`. Its sufficient regime `m(h)/(t h)->0` and example `t(h)=sqrt(m(h))/h` are correctly described without a magnetic exponent. Critical continuity gives both products in that example tending to zero; the original lower bound `m(h)>=tanh h` ensures `t(h)->infinity`.

Section 5 preserves the entire original Gaussian `w_R`, original mass `W_R`, and original Ising variance `C_R`. Both responses use that same variance. The identity `m(h)/h=lambda_R E_R(u)` with `lambda_R=C_R/W_R` is exact at `h=u/sqrt(C_R)`.

The theorem requires `t_R/lambda_R->infinity` through every real R and a uniform bound on either response over a fixed positive compact amplitude interval. The report correctly obtains an original bound from the unconditional lower comparison first if only the radial response is bounded, and only then applies the upper comparison. Thus the small denominator is not assumed circularly. The relative error `K'(1+lambda_R)/t_R` and its convergence agree with MCF27–MCF28.

The fixed-amplitude margin statement is an equivalence of existence of eventual margins, allowing a weaker constant below one after transfer. Neither margin is established. The all-real adopted estimate `lambda_R <= C R^2` supports `t_R=R^(2+epsilon)`. The intrinsic schedule `lambda_R R^epsilon`, for `0<epsilon<1/2`, has `t_R/sqrt(C_R)->0` by the credited original-source estimate `sqrt(C_R)/W_R=O(R^(-1/2))`. This is a conditional improvement over RFM's sufficient regime, not an original amplitude theorem.

The LC deficit coefficient `3/u_0^2 (theta^(-1)-1)` is transcribed correctly. LC's implication, MR's original-source estimates, and RP/GW/RFM's finite and thermodynamic comparisons remain credited ancestors. No radial GHS, radial Lee–Yang statement or zero-field fourth-derivative exchange has been inserted.

### S6 — TCP exact conditional law and finite-family boundary

The two-row induced graph, terminal vertices, `n>=2`, and `2n+4` cycle edges match TCP. Its second current is the vacuum on the two middle paths, not on the full cycle. The report preserves this actual unequal-domain law.

The factors `rho=1-sech beta_c`, `r_n=t^(2n+4)` and `a_n=rho^2 t^(2n)` are correct. The odd cycle parity sector has every edge occupied, two middle channels and failure. The even sector always succeeds; each row channel has probability `a_n`, with independent rows. The cut edges are supplied only by the first current, while an internal edge is occupied by the union with probability `t^2`.

The reported unconditional success, two-channel probability, conditional atom and sharpness ratio all match the exact law. In particular `a_n^2/r_n=rho^4 t^(2n-4)`, so the displayed conditional success tends to zero and the failure-to-two-channel ratio tends to one at fixed beta_c. The report credits the earlier ABP cycle partition identity and identifies the new complete conditional calculation.

The rare conditioning event itself tends to zero, while unconditional success tends to one and cost tends to zero. Thus the finite induced-family obstruction does not refute an original full-box root-mass lower sector. The deterministic path number inequality `kappa>=M`, smaller sufficient success event `{kappa<=1}`, and lack of a current-law comparison from support monotonicity are all in TCP's stated direction. The report leaves a multichannel VCB extension open.

## 4. Late VCB and CE sources: full personal report-check reading

The four late mathematical/review bodies were extracted from the declared `late_sources` entries of root's `intake/batch91-baseline.json`, pinned at `f477889e237eb88fff6a5b3a64a7beedbb36f338`. Their entire reconstructed UTF-8 bytes match the recorded actual Git objects. The cache is `intake/batch90-magnetic/report91-late-source/`.

| Late object | Bytes / LF | SHA256 | Git blob |
| --- | ---: | --- | --- |
| VCB canonical | 33651 / 378 | e5d65cfb4c5c999c7fc8a3303737abd97aa60ebc468da462491f723001b625d3 | 765ed186afbae5e615000e8762f5c478e34c4028 |
| VCB complete final review | 27631 / 179 | 2a7830221c9c2fed56ec68ae5c7275225d046732dc3143fb1acef06ca6cd6748 | f4aa3b6b1389c1f0c6db12361c1ac8de52d619f6 |
| CE main | 27373 / 350 | 3384ab0d9ac68ed0190a42fb631da7722853a1da3de7dca09718a3bbb4842210 | 6a2fa624bb439879c99a224837abe566b779cc5c |
| CE complete P45 review | 34321 / 313 | c8813d452b0c5b4b03fd5b367e38fe3e61e2bf7bb31576ed49e60301492aa69e | d438772f9f594438851e67169fe8a31f9b6ebb55 |

I personally read VCB canonical LF1–378 and CE main LF1–350 completely. I then read the complete VCB review in LF1–100 and LF101–179, and the complete CE review in LF1–165 and LF166–313; those review outputs were untruncated. These are complete late-body readings for the aggregate report, not new independent nonauthor mathematical votes or complete rereadings of every primary ancestor.

### S7 — VCB late adoption, actual laws and canonical boundary

The section 7 inequalities `exp(-L_T(K)) >= q_T(K)` and the original infinite root-mass confinement bound with `(1-delta_R,T) E_(nu_R,T^f) q_T(K)` match VCB16–VCB21. The finite-free root bias and infinite root bias use their own normalizers; the report does not swap them. The direct-edge completion factor remains essential: the nontrivial comparison uses disjoint thickened endpoint sets, which force the direct sum to vanish; otherwise the comparison probability is zero. No positive direct factor is silently deleted.

VCB's full touched-component argument concerns one set-connection event and nonnegative coupling changes internal to the structural thickened endpoint sets. Its factorization/GKS proof allows the particular second-current domain completion. It is not an ordered-support coupling or a comparison of every increasing event. The report accurately preserves that restriction when discussing TCP's unpaid multichannel extension.

The fixed-window first-exit connection depends on a fixed finite edge set, allowing the current-coordinate passage before the root-mass averaging. The report does not use a simultaneous growing-window/infinite-volume passage or substitute cylinder convergence for an arbitrary infinite connection event. The actual fixed-ratio positive mean `Q_R,cR>=q_0` remains the missing hypothesis; the crude fixed-window surface bound is not reported as such a uniform estimate.

I also compared the entire canonical against the preserved older raw `dc9eb89ceb7ef6aa2db2cb7670e6cfa1819c317d`, 32675 B /378 LF, SHA256 `5ae5e610a4f3e29176afba45789e1e59fb25d2cfb4aab297bca0d6f349a6fd65`. Both have 378 lines. The only unequal lines are LF3 and LF378; each canonical line begins with its entire old line text and then appends the disclosed history/navigation. Every other line, including all mathematical displays, is identical. Both complete appended passages were read. This independently confirms the report's limited raw/canonical statement without a new direct read of the historical reversible map.

The full existing final review itself binds the same canonical and its raw-stage review. That prior review remains one VCB vote. It is not recounted as a new TCP or publication91 proof vote, and the later canonical does not retroactively become a pre-freeze source at the earlier 3f checkpoint.

### S8 — CE current event, logarithmic comparison and remaining source cost

The report identifies the correct auxiliary test pair `(S triangle X, empty)` at the original prefix. It does not replace the actual original residual pair `(S,S_2)` or proper shifted pair `(S triangle X,S_2)` by that test pair. The auxiliary target-disconnection probability is `chi=Q/R`, and its actual selected mean retains the original answered measure.

The stated logarithmic error `ell_R[1+log(3/ell_R)]`, extended by zero at zero, matches CE9a and its full review. Its pathwise logarithmic telescope uses the actual nonincreasing common mass and `E xi<=3`; the weighted Jensen estimate needs no extra initial IP-H moment. The report restricts that improvement to the `chi-f` comparison and does not give BFA's different infeasible-source/ordinary-loss error the same rate without proof.

The common-kernel potential balance retains `e_A=E 1_A(xi-1)` and a terminal potential. For the full initial mark sector the initial stock is `2-2 delta_R`, generally of order one. CE's small ordinary injection does not make that initial stock vanish. The report accurately leaves the event mean unpaid.

The actual CE prefix mean preserves the target covariance, second-source factor, determinant, common mass and inverse shifted-source normalization. Exposing both test target-root components generally leaves first source `S\K` outside; it does not produce SP's source-cleared terminal law. The report also does not identify the independent prefix test kernels with a single globally shared current or assert at-most-once disconnection. Repeated-target null events and the original proper stop remain inside the sources' stated scope.

The CE complete review covers its main and its separate author ledger. This report-check reader read the main and review only, not that separate ledger and not every ancestor mentioned in its reading table. The root-reported main/review adoption is valid at that declared depth; no ledger-reading credit or new external primary-proof verification is invented.

### S9 — Other peer reports stay at report level

The report and supporting resumption explicitly attribute the P333 and P334 late information to root's complete report readings. They do not adopt those reports' underlying new main proofs or mathematical reviews in BFA, MCF or TCP. I did not newly read those three peer reports or their underlying proofs in this scope review; the exact roots and read-depth declarations were read in the resumption.

The statement that P334 reports a linear routing cost superseding the earlier cubic bound, and a linear ordinary-variance budget at the actual first-mismatch query graph, is presented as report-level frontier context. It does not establish an available bound on BFA's normalized future-source terms. The proper-Q clock, prospective graph and further complete-history costs remain distinguished. Consequently the older cubic bound is neither falsely described as latest nor silently used as a new theorem here.

The resumption preserves the magnetic author's previously limited late RLC/MS10 intake: only the first 11000 characters of each were read after MCF freeze, and neither peer review was newly adopted. That limited intake is not enlarged by this report review. Pure reports, source names, tree entries and review provenance remain distinct from direct theorem adoption.

## 5. Remote history, mathematical roles and preservation scope

### S10 — Two historical pins and bounded metadata verification

The report preserves separate formation and late pins. The three new proofs/reviews retain their actual 3f formation history even though an intervening own batch90 VCB publication requires the present publication number 91. No stopped-session unpublished output or old batch88 payload is presumed.

I checked the selected local late-baseline metadata: actual commit `f477889e237eb88fff6a5b3a64a7beedbb36f338`, root tree `6b6d9defdf95a3eb89c9ae39383b2c9f3686b9ac`, 11607 complete recorded leaves, 1083 own leaves, and 153 recorded changes partitioned into 12 own and 141 peer paths. The 12 own changes divide into seven new leaves and five existing leaves. These reproduce the report's late inventory counts. The baseline projection is a bookkeeping check of root's supplied record, not my fresh remote Git-tree traversal or independent witnessing of its historical writes.

A first attempted whole-baseline output was truncated and supplies no full semantic read claim. The relevant four exact late bodies and selected metadata were then extracted explicitly and read or counted at the scopes recorded above. No AGENTS2 body was read. The report's first checkpoint traversal, full original-problem ancestry, and observed prior publication operations remain attributed to root's formation/resumption evidence; I have not relabeled them as new personal remote observations.

Root subsequently reported a still-later metadata-only parent guard at main prefix `5a056161`, with an extra P333 peer commit and unchanged own tree/ENTRY. That report does not alter either historical pin reviewed here or any frozen mathematical input. Its actual parent-tree preservation and eventual publication verification remain root's separate operation; this review does not certify unseen later remote writes.

### S11 — Exactly three prior proof reviews, no new tally

The roles in report section 8 agree with the frozen objects: BFA was authored by batch90_current with root's disclosed author-side contribution and reviewed completely by batch90_magnetic; MCF was authored by batch90_magnetic with root's disclosed discussion and reviewed completely by batch90_boundary; TCP was authored by batch90_boundary and reviewed completely by batch90_current. The report does not treat root's adoption or any author's acceptance as another independent vote.

My exact MCF author acceptance is `b553554766e35f8865336d9e5085403f4f398a07`, 6056 B /159 LF, SHA256 `5a2f9af694f5860f8db988a84712fcaf3226bc408fc8987447fa38552b527607`. It records complete personal reading of the MCF review/identity and acceptance without revision. My TCP preparation receipt is `425e7c6ff45273f8470b89b03b750720029f5004`, 2902 B /71 LF, SHA256 `3a5cb34a54f18d984729bf49a4c003701a863420fbfb633565621b05f376cf70`. Neither is a new mathematical vote. Root's statements of the other actors' complete readings and acceptances remain those actors' recorded acts rather than readings personally witnessed by this reviewer.

The earlier bounded-response lower theorem, fractional-power estimate, finite source/energy identities, original-source susceptibility bounds, Lee–Yang/Jensen consequence, radial comparison construction, ABP parity formula, and BPC coefficient are credited as existing results. BFA's bounded full future account/actual-history alternative, MCF's magnetic coupling-flow improvement, and TCP's complete conditional fixed-coupling calculation are the identified new content. This is a bounded source-attribution check within the read bodies, not an exhaustive literature-priority or all-history repository audit.

### S12 — Execution and final logical boundary

The six main/review bytes are suitable for a byte-identical publication mapping, which remains subject to actual write/readback checks. The report's section 8 expressly leaves the latest-parent guard, nonforce expected-parent update, exact changed-body readback and separate ENTRY/receipt handoff to later observed operations. Its publication wording is assessed as the content of that intended publication artifact; this review certifies no remote publication operation.

Only assigned intake review/source-copy files were written by this reviewer. No author main, old review, report subject, existing unit file, peer file or remote ref was edited. All mathematical checking was analytic. Python was used via `uv run` solely for source/text identity, JSON selection, exact line differences and inventory bookkeeping. No mathematical program, simulation, graph/spin/current enumeration, numerical fit, symbolic/formal checker or old checker rerun was used.

The report's outstanding tasks remain the exact original-history bounded response upper payment, original fixed-ratio root-mass comparison mean, actual fixed-amplitude magnetic margin, and original complete pure-power all-real-mesh field theorem. The fixed pure power, non-Gaussian limiting amplitude, full field-law uniqueness and full OS/Möbius conjunction remain open. V2 contains no assertion that the conditional alternatives or finite-family obstruction solve them.

**Final report verdict: PASS.** Both v1 precision issues are resolved in the exact v2 bound above. There are no remaining required report revisions or scope blockers in this review. This document adds no mathematical independent-review vote. Exact final review identity, complete source identities, actual reading depths, and unchanged-target checks are recorded in the companion identity JSON after complete review-body readback.
