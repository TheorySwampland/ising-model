# Independent-review handoff: IIC capacity

Unit Ising 3.3.7, batch 009. Reviewer /root/lee_yang009, author /root/iic_capacity009. This is the additive handoff for [the complete review](../work/review-iic-capacity.md). The review covers the entire frozen author packet and records **PASS, zero mandatory mathematical/source-scope/limit-order revisions**. It adds one independent IC review and no new ancestor review votes. The original research goal remains OPEN.

## 1. Role, chronology and exact target

The reviewer completed and froze the separate Lee–Yang author packet at 2026-10-09 10:54:56.394816 UTC before starting IC review. IC had already frozen its author packet at 10:50:13.670317 UTC. The reviewer did not contribute to IC, its checker, the old-source attribution correction, or the dimension-four benchmark extension. Root supplied the latter calibration and directed the ADC lower-bound attribution; root is therefore a contributor rather than the independent IC reviewer. No review conclusion was inferred from the author, root, or old PASS labels.

The reviewed main is IC1–IC38, every unnumbered assertion and all 726 LF. Its full 306-LF handoff, 192-LF checker and 70-LF JSON were read. All four exact identities below were independently recomputed and matched /tmp/iic009-author-freeze.json at 11:01:04.892218 UTC. Frozen author bytes remain unchanged.

| Frozen author file | Bytes / LF / CR | SHA256 | Git blob |
|---|---:|---|---|
| work/iic-capacity.md | 31920 / 726 / 0 | 6f1207e62820c56359cf75accae4690b7659f0be4ef86bb2821b7c11107e3f4f | f00a2c28dace6ad589d7073c9679be18ca091cae |
| msg/iic-capacity.md | 18877 / 306 / 0 | 13ac739b68149f20f2266762524bc9fe467edba906802b06ca2862b97a0c571f | 31eee08b9e6b7701a7e9878633608404c01cc574 |
| check/iic_capacity.py | 8434 / 192 / 0 | 0d338bcfe33881d4c8988ed54e0804dc89e5eb7c326f900026c807445fd0f1d4 | 682325fe47a381ab7a8d992bd95a1d3a85ce49f1 |
| check/iic_capacity.json | 2259 / 70 / 0 | 18a27cffd69bb10f47822adc9cbf80bb8ed64914a9968984cb59605170d142ea | ee59d59b9b39696f6b21df76196f71b81c882186 |

The independent review main, written only after the full reading and reconstruction, has 27,406 bytes / 290 LF / 0 CR, SHA256
048ca8858d6a8c1194dfa2ba5110569b0b92e1bb2622042e3acc5b6f85f4c365,
Git blob e05692ef14e1317577e5ed146d87995ab8f6e7cc.
The final identity of this handoff is recorded externally in /tmp/ly009-ic-review-freeze.json, avoiding a self-hash cycle.

## 2. What was independently reconstructed

The review gives complete reconstructions of these linked statements.

1. The finite support-resolved switch retains physical labels after parity cancellation. The deleted-domain first moment has the correct source partitions; conditioning on the whole root component leaves two independent vacua in the complement. Subtracting its squared exterior connection probability yields IC2 with the coefficient-one remainder \(E B_C^2\). The diagonal \(u=v\) reduces exactly to \(p=2p-p\).
2. The old ADC individual chain lower bounds follow from reweighting the complement event by a deleted-domain correlation ratio at most one; the maximum lower bound is correctly credited to (A.12), (A.17). The upper sum is old (A.11). Separating the events where at least one test vertex belongs to the root component gives the outside remainder in IC15.
3. The short-source switch, two-current reflected screen and fixed-source FE complete-record passage supply an absolute return error uniform in the far endpoint after the containing-volume limit. The dimension-four extension uses eight reflecting faces and \(L^{-2}\); its finite reflection and common-torus steps were checked explicitly.
4. The unchanged full Gaussian source escapes every fixed displacement cube and has \(K_R(u)/V_R\to1\) along all real \(R\). Combining local IIC convergence at fixed observation box with the uniform return error gives the old AR one-point identity, the fixed-shift ratio and finite-set membership TV.
5. The Palm formula concerns the total current. Its right side is an ordinary short sourced current plus an independent single-current IIC, rather than a recoloring-preserving identity or a vacuum replacement.
6. For every induced domain, a common monotone sandwich of actual, free, plus and minus boundary measures bounds the covariance error by twice the full-cube plus magnetizations. This is uniform over arbitrary holes. It makes deleted covariance a uniform limit of finite-membership functions and therefore pays IC26, including powers and mixed membership products.
7. The random-hole identity and the strengthened two-site upper bound follow with a legitimate denominator only for \(u\ne v\). The diagonal is separate. Finite-set capacity and two-component certificates use only nonnegative weights and a second-moment inequality; no Markov or positive-semidefinite property of the displayed upper kernel is assumed.
8. For two independent IIC components at fixed roots, \(EZ_R\sim B_R\) and \(EZ_R^2\le4(1+o(1))B_RB_{2R}\). Bubble divergence and the dimension-dependent infrared upper bounds furnish good dyadic radii. Paley–Zygmund and a limsup-event argument give \(1/8\) in \(d=3\) and \(1/4\) in \(d=4\). No zero-one law is invoked.
9. The source-first limit, four colors and absence of a prescribed-annulus estimate are retained. The exact spur ratio only disproves a graph-uniform constant-cost vacuum removal. The dimension-four benchmark is compatible with ADC Gaussianity and prevents interpreting the fixed-root intersection as an original non-Gaussian field certificate.

## 3. Repository-source identities and actual fresh reading

The principal immutable pin is
9f7235e8a95a757cba67f6eb201b43ddcd9e910a
in TheorySwampland/ising-model. The root paths for this table are:

- AR and AR review: research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/.
- FE, FE review, CT and GW: research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/input/averaged-current-and-iic/ar/author/sources/.

AR and its review were freshly fetched through the GitHub read plugin at that exact pin. Their returned Git blobs were c83d3accddd439d086126f9445d7285366a66b03 and 11119708e6e7a1fe94b92e4fb471a5176be1e412, matching the independently hashed local exact copies. The other copies were supplied with the author's captured source metadata and were independently hashed here. Their full mathematical scopes used by IC were then read directly; no remote revision or unread source tail was substituted.

| Source / local exact copy | Bytes / LF / CR | SHA256 | Git blob | Actual fresh reading |
|---|---:|---|---|---|
| short-source-switching-and-gaussian-return.md / /tmp/iic009-AR-0.md | 16698 / 197 / 0 | 4bc147439dd2156c94c8ab8127ba003992215674924ab32c3617e0108fbfa1cf | c83d3accddd439d086126f9445d7285366a66b03 | Complete main, all AR1–AR17 and unnumbered scope statements. |
| review-short-source-switching-and-gaussian-return.md / /tmp/iic009-AR-1.md | 19293 / 116 / 0 | d68be8eba93252372ea3044214759e40ac590792e47d08425095336d404c431a | 11119708e6e7a1fe94b92e4fb471a5176be1e412 | Complete review, including the author's separate historical labeling/screenshot correction and exact prior reading scope. |
| FE.md / /tmp/iic009-FE.md | 17033 / 215 / 0 | 58dd809a96a399b0f42c1581ae5a33bbbb29ddf428dbc32ada47bc0e35c550c3 | ad7106aa37f4f4c93936551281544bfd02c55d45 | Complete FE1–FE18, all fixed-source applications and adoption record. |
| FE-review.md / /tmp/iic009-FE-review.md | 16874 / 139 / 0 | c578f6ea7ba6eb49937ee5b1c35568532aa22ca370e9cfe1dd2ca9a7d45c4cd8 | 785fc45babbcec0e1648d93e2621050436a40b68 | Complete review and its source/limit qualifications. |
| CT.md / /tmp/iic009-CT.md | 20968 / 243 / 0 | af683cb597eceaf8fd0f9831100f8cd7b74166b2605d811bdd69bd948ba1336c | 2b6493be12992cd915ec327625fee959b443fab1 | LF1–115, including the full CT4 Gaussian convolution proof. Later containment/hilbert-tail results not adopted. |
| GW.md / /tmp/iic009-GW.md | 40715 / 1018 / 0 | 45f1206c384a526d29ca36b25b23be9799b6f3da8bc97fb89f28d0ce3fdb8814 | 4e50b2a2418e11e5469f9fcc0b0396da0227aafa | LF1–210, including full GW4 Fourier proof. GW is originally Ising 3.3.5, batch22; its later field-window claims are not adopted. |

The reflected-screen ancestry is pinned at
2031bf161d8620f4025ae10eba535b5b85d5a195
under research/critical-3d-ising-conformal-limit/work/.
Its necessary proof sections were read directly in the following exact copies. No later white-tangent statement enters IC.

| Source / local exact copy | Bytes / LF / CR | SHA256 | Git blob | Actual fresh reading |
|---|---:|---|---|---|
| reflected-current-screen.md / /tmp/iic009-reflected-current-screen.md | 17037 / 375 / 0 | 89dcf6283611897d9788d750b5710130e7e4091899977825312f60a5c4e7bd34 | 0ec822d8f03d4e0daa243ae7cb2a19d7eabbf706 | LF1–247; all finite reflection, coefficient comparison, current identities, common torus and critical-state passage through (18). |
| white-source-occupation.md / /tmp/iic009-white-source-occupation.md | 18206 / 360 / 0 | 546cd4bf49da7ef11c1a1983fc5e9191043a5283b7a8ee98fb169ea1bf55282f | 61fdeddfa35fc7f014c18f5e737ce4c904ee103a | LF88–143; complete unconditional free-graph screen (7)–(11). |
| current-hit-prediction.md / /tmp/iic009-current-hit-prediction.md | 23256 / 474 / 0 | d75ee9d401c23bdbf7189a3642e9bbc9fa2bf7f4db8860dbfbf0a10be8ab94cc | 3c3876178ed92e47961d7ee0aaa6c2ab057ca9da | LF1–120; full finite convention and signed-ghost component proof (1)–(7), including coincident marks. |

The independently stored input metadata is /tmp/ly009-ic-review-input-identities.json. Reading existing reviews did not supply a new independent vote on AR, FE or their ancestors. Neither a source overview such as the earlier peer Palm note nor an unread full GW review is claimed as a fresh proof input here.

## 4. Primary-source reading and scopes

Only primary sources were adopted for published mathematics. The following locators and actual returned ranges were freshly inspected. A returned page excerpt is not represented as a full paper audit.

### Panis, current IIC construction

[arXiv:2406.15243v2](https://arxiv.org/html/2406.15243v2), version dated 27 November 2025.

Fresh reading includes the Ising/free/plus definitions and critical-continuity statement in §1.1; the current weights, source conventions and switching lemma in §2.1; Theorem 2.5's local-mixing statement; and the entire Theorem 3.1 statement with its displayed construction from mixing. The \(s=1,2\) instances supply the independent sourced/vacuum local limits used by IC. Proposition 3.3 was inspected for its \(d\ge4\) scope and was not used for a dimension-three one-endedness assertion. The long §5 mixing proof was not freshly audited.

Actual web reads: initial turn311view0; turn312view0, rendered L222–312; turn312view1, L308–386; turn321view2, L102–166; turn322view1, especially L82–105. The later returns repeated some earlier lines; they are not separate reading votes.

### ADC, finite chain inequalities and four-dimensional benchmark

[arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4).

Fresh reading includes all Appendix A.1 through Corollary A.2's complete proof and all Appendix A.2 through Remarks A.4–A.5. The adopted old bounds are (A.11), and (A.12) with (A.17); the disentangling direction is (A.4). These are checked against IC's finite direct derivations rather than inferred from a snippet. The rendered source's changing dummy labels are not called a verified typesetting error, and no uncertain rendering is used in place of the direct algebra.

For the dimension-four scope comparison I read the preceding field normalization and decay definitions, Definition 1.1, Theorem 1.2, the actual nearest-neighbor Ising specification and its Gaussianity specialization, and Proposition 1.4's statement. The original theorem is a published input for compatibility only; its Gaussianity proof is not newly reconstructed in this IC review.

Actual web reads: turn313view0, L1391–1447; turn319view0, needed continuation through L1486; turn320view0, L1425–1471; turn321view0, L1458–1486; turn321view1, L125–172; turn322view0, L170–252. Portions past these necessary scopes that happened to be returned are not additional premises.

### Duminil-Copin–Panis, critical bubble divergence

[arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2), version dated 10 January 2025.

Fresh reading includes the actual nearest-neighbor Ising model definition; estimates (1.6)–(1.7); Theorem 1.3's statement and displayed deduction from Theorem 1.2; and all of Theorem 1.8 with its displayed proof and Remark 1.9. The result adopted by IC is only critical bubble divergence for \(d=3,4\). Its earlier Theorem 1.2 proof and the underlying reflection-positivity results remain published inputs. No claim of an exact critical exponent is extracted.

Actual web reads: turn313view1, L149–269, including Theorem1.8 and its full proof; turn319view1, L54–110; turn320view1, L98–160; turn320view2, L33–52. The shifted-shell and good-radius arguments are reconstructed independently in the review and do not assume a rate of bubble divergence.

## 5. Checker scope and actual executions

The reviewer read the entire checker and output twice at the relevant stages; the second display only confirmed the precise assertion counts and scope before writing the review. It was not an execution. The author's one retained mathematical run reports 3,540 exact Fraction checks, start 2026-10-09T10:41:12.864802+00:00, completion 2026-10-09T10:41:12.971268+00:00, Python 3.12.14. Its source hash matches the frozen checker.

The full-current zero / positive-even / odd compression has no count cutoff. Independent induced-domain spin sums check the current partitions and deleted correlations. The source-resolved switch, first deletion moment, coefficient-one squared remainder, half-to-full chain estimates, outside remainder, and eight spur equalities are its finite targets. The stronger ADC maximum lower estimate was added analytically after its source correction and is explicitly not in the computation. Neither IIC convergence nor infinite intersection is numerically certified.

**Reviewer mathematical executions: zero.** No finite checker, old checker, exploratory simulation, symbolic package or author's metadata helper was run. No concrete unresolved risk justified a repeat mathematical test. Reviewer Python usage only computes byte identities and freeze metadata:

- Input verification and dependency hash capture at 11:01:04.892218 UTC; all four frozen objects matched.
- Review-main identity capture after writing its complete derivation.
- Final review freeze and unchanged-author identity check; completion and exact handoff identity are recorded in /tmp/ly009-ic-review-freeze.json.

A broad initial combined display exceeded the outer output budget. Its complete AR main was visible; the AR review was then displayed alone in full, and the incomplete primary excerpts were reopened at bounded positions. Full reading claims are limited to the repaired complete displays. All later bounded reads were sufficient for their stated source sections.

The review files were created additively with apply_patch under this own unit. No peer file or frozen author packet was edited. No git operation, remote mutation or forum message occurred. Parent/author/reviewer coordination used only internal team messages.

## 6. Disposition for continuation

Accept the exact frozen IC packet with this one noncontributor PASS. Keep all source attributions and the explicit fixed-root/four-color limitations in any summary. The exact arbitrary-hole second moment and finite-set certificates are reusable; IC37 does not close the original two-current macroscopic connection gap.

There is no requested author repair or further mathematical check. The reviewer is ending this task after the final freeze to release the team slot for root's batch009 synthesis review.

