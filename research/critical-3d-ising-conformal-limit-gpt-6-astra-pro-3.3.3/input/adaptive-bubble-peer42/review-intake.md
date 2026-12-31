# Subsequent source intake: peer batch 42 and frozen AB

第54批保存此42-LF独立范围说明；全部原 full／partial 阅读边界不变。下文复制目录／无发布等为冻结阶段的历史事实。[原文及采用对应](../adaptive-bubble-intake/frozen-manuscripts.json)，[当前来源范围](../adaptive-bubble-source-audit.md)。

Date: 2026-10-08 UTC. Unit Ising 3.3.3. Reviewer: review_native_initial_cost. This is a separate source-range comparison following the independent review of frozen AB. It does not change AB's author bytes or add a premise to that earlier freeze. No peer file was modified and no new remote read or publication was made for this comparison.

The coordinator supplied the actual later intake pin 8126ab8ba2bc6bdfc4ea094c29a7c3038ff025cb in TheorySwampland/ising-model. I read the copies already fetched by current_six_degree_continuation under continuation4/peer42 and independently recomputed their byte, LF, SHA-256 and Git-blob identities. The author's complete peer42-intake-frozen-v1.json was read to bind the cached copies to that pin. I did not repeat its remote collection and do not label the cached intake as a fresh remote readback by this reviewer.

| Source at the supplied immutable pin | Actual identity | Reading here |
| --- | --- | --- |
| [Predictable vacuum-seed cost](https://github.com/TheorySwampland/ising-model/blob/8126ab8ba2bc6bdfc4ea094c29a7c3038ff025cb/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/predictable-vacuum-seed-cost.md) | 21,238 bytes / 240 LF; SHA-256 b25e9d59f8174442aa67a749ce837d54cc6cef7ea163aa6e17e8aea8a58e75cd; blob efe7657d54822b4c6b62abf35a541e13fc6df355 | Entire canonical text, LF 1–240, including the finite proof, fixed-scale passage, source and role paragraphs |
| [Complete VC review](https://github.com/TheorySwampland/ising-model/blob/8126ab8ba2bc6bdfc4ea094c29a7c3038ff025cb/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-predictable-vacuum-seed-cost.md) | 25,851 bytes / 179 LF; SHA-256 18cf91e387dd14f593c781b3dfa81ff9dd4894e7f1f0774243a25f4146540f6e; blob 90c7bac61e4d8ffa186d6ceb02553ac05f23c8f3 | LF 1–40 only: verdict, disclosed earlier roles, exact canonical binding and source-reading limits |
| [Stopping-core overcount](https://github.com/TheorySwampland/ising-model/blob/8126ab8ba2bc6bdfc4ea094c29a7c3038ff025cb/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/stopping-core-overcount.md) | 15,731 bytes / 192 LF; SHA-256 5ea4ec8264f52006a7735d2c7941f0169690ded5795f364195caf91531140ddc; blob a8dd632a920e3303837c0bd06f9b2599b5511135 | LF 1–100 only: exact graph/source/record law, theorem, repeated-tuple normalization and start of the finite-group argument |
| [Complete CO review](https://github.com/TheorySwampland/ising-model/blob/8126ab8ba2bc6bdfc4ea094c29a7c3038ff025cb/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-stopping-core-overcount.md) | 24,745 bytes / 142 LF; SHA-256 197038302e9ba48866d52298931edb8db7509fd8d3b084b2ce23f95bc7552a33; blob bbb6ea8078357d37ce4540195d18e411da9dd5c5 | LF 1–45 only: verdict, roles, immutable CK/CO objects, source/normalizer and finite-graph scope |

## 1. Substantive VC overlap

VC uses the same original CK conditional law, the same optional seeds and the same ordered exposure of complete vacuum components on true induced complements. It skips already removed seeds and defines the predictable drift by the ordinary remaining-domain singleton bubble. Its VC3–VC8 prove the same exact mean and martingale square bound as AB1–AB4:
\[
 E\mathcal A=EM,\qquad
 E(M-\mathcal A)^2
 \le2\Lambda\,EM-E\sum_i b_i^2,\qquad \mathcal A\le S_T.
\]
Its VC9–VC10 prove a one-parameter exponential version containing AB5. Its VC13–VC16 give the same susceptibility-scale difference estimate and conditional equivalence of the two still-open normalized second-moment budgets as AB8–AB9.

VC's fixed-\(R\) passage is explicit: it treats the cost as a function of the complete original category record; a uniform finite-box square bound \(E\mathcal A_{R,n}^2\le6W_R^2\) supplies uniform integrability of the first powers; nonnegative countable-atom Fatou passes the squared difference and exponential. It does not claim square uniform integrability. AB instead proves fixed-record conditional vacuum passage using FE's full colored integer-count record and the positive probability of a finite edge deletion, then averages its atomwise conclusions. The independent AB review verifies that route as written. These are two ways to justify the same needed limiting object, rather than two different source/current experiments.

This overlap must be credited when AB is published. The existence of an unpublished frozen AB draft or a separate non-author review does not establish priority. VC is an already supplied publicly committed comparison source. The review does not claim an exhaustive chronology search or assess historical novelty of predictable compensation.

AB6 gives the direct bounded-mass identity \(E[\mathcal A^2+\sum b_i^2]\le2W_g\,EM\). AB10–AB11 then investigate the ordinary variance telescope, and AB12–AB13 construct the rare Hamilton-path event on the prescribed critical cubic lattice. Those are additional contents of the AB manuscript, while its core successive-bubble budget reformulation has the VC intersection just identified.

## 2. CO has a different obstruction and graph range

The CO theorem as stated in the portions read concerns \(K_{n+1}\), with \(J_n=\operatorname{artanh}(e^{-1/n^2})\), a deterministic query order and the unchanged two-site source/observer \(f_n=\mathbf1_a+\mathbf1_b\). It states that \(M_f\le2\) and \(\Lambda_f\le2\), while the original stopping-record average of \(\overline S_f^2\) is at least \(cn^2\); the first and mixed costs also diverge. Its repeated tuple \((a,a,b,b)\) has an explicitly nonvanishing original conditioned weight. Its full review reports PASS for the finite-group and concentration proof, but that middle proof has not been independently fully read in this comparison and is not adopted as an AB premise.

If used at its stated scope, CO shows that the raw initial seed cost need not be equivalent to the actual mass budget on arbitrary finite graphs, even after averaging over the genuine stopping law. Both graph degree and coupling change with \(n\). It is not a fixed-critical-cubic-lattice averaged counterexample.

AB12–AB13 concern that actual fixed critical cubic lattice and a fixed smooth macroscopic profile. They give a positive-probability event with adaptive cost at least \(cR^3\), despite \(\chi_R\le CR^2\), for every large fixed \(R\) and every fixed legal query order. Their probability may be exponentially small. This forbids a uniform deterministic susceptibility-scale bound, but leaves the averaged square budget open. Neither result can be substituted for the other or promoted to a negative native recovery theorem.

## 3. Reading and remaining boundary

The VC main text was fully read here for range and intersection, while only the stated portions of its independent review and CO were read. This is not a second complete review of VC or CO. The exact read scopes and local intake provenance are retained in the companion source-identities.json. All four peer copies and their identities are also preserved inside this review directory as read-only source snapshots.

The shared remaining task is a genuine estimate of the adaptive covariance-cost fluctuations under the original critical source law. Neither VC's equivalence, CO's varying-graph obstruction, AB's exponential overestimation control nor AB's rare path event closes that estimate. No implication about a native first-current component, a positive Binder amplitude or a non-Gaussian conformal scaling limit is added here.
