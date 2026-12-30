# Batch 04: source intake, peer scope, and stopped routes

Unit **Ising 3.3.9**. Research date: 2026-10-09, Asia/Shanghai. The original full problem, ENTRY and input README were read in full again before this batch. No input or other unit was modified. The prior own publication is `e72a70bb91f85bfb19c9fd2d4dbda962bb18b5ef`.

## 1. Repository refresh and equal-status intake

The initial remote checkpoint was `3a3508a4335e81173eb42b3517cce6b2e4fddad2`. Its comparison with the prior own publication contained 9 commits and 128 changed paths, below the compare endpoint's 300-file cap. There were no changes to this unit or the root AGENTS. This is a metadata comparison, not a claim that all 128 proofs were read. Local concurrent work was retained.

The later checkpoint `cc0e236eb3384b932223e6f150f04412ed4da9d5` adds one Ising 3.3.3 commit and 19 paths. Its growing-plane/allocation results were inspected at the metadata level only. No result from that commit is a premise of this batch. It likewise changes neither this unit nor the root AGENTS.

The following peer reads have a more specific status. Each source was read only; a peer's position in the directory tree confers no special authority.

| Pinned file | Read and adopted scope |
| --- | --- |
| 3.3.7 [mean-field-cancellation.md](https://github.com/TheorySwampland/ising-model/blob/3a3508a4335e81173eb42b3517cce6b2e4fddad2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/mean-field-cancellation.md), blob `e31e8b8ca5eae064d11e44ce64a80f9ff09e2184` | Complete reads by the zero branch and its nonauthor reviewer. The actual near-critical Curie–Weiss Gaussianization is adopted with credit. Its binomial proof was checked; a separate scaled Hubbard-integral proof supplies locally uniform complex convergence. |
| 3.3.7 [cluster-stein.md](https://github.com/TheorySwampland/ising-model/blob/3a3508a4335e81173eb42b3517cce6b2e4fddad2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/cluster-stein.md), blob `7719d98be73535d7c7c001197adbba883947cdf3` | Complete reads by the same two branches. Adopt only the finite physical-FK compensation and its exact variance/uniform-integrability argument. The heat-bath endpoint construction and infinite FK completion are not premises. |
| Baseline [local-lee-yang-response.md](https://github.com/TheorySwampland/ising-model/blob/3a3508a4335e81173eb42b3517cce6b2e4fddad2/research/critical-3d-ising-conformal-limit/work/local-lee-yang-response.md), blob `bc0b49c9bae37464bab9ce40a2b45bfe0979f885` | Complete zero-branch and nonauthor reads; edge-insertion algebra and the finite-support simplicity argument checked. Adopt the actual connected finite-source simplicity with its support-dependent constants. No uniform growing-source slope or spacing follows. |
| 3.3.4 [source-prior-localization-batch21.md](https://github.com/TheorySwampland/ising-model/blob/e8976f96589cc0e1b0c1a08493aaf17ca8022faf/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/source-prior-localization-batch21.md), blob `db2694e4501e952f2ca0040b5a9801267053cbd4` | Complete deletion-branch read for context. Its four-mark result retains an H-envelope hypothesis and a full Gaussian source; its first-separation kernel is not this batch's sourced-plus-vacuum occupation law. No new theorem is adopted from this file. The earlier GG8 deletion identity remains separately credited and audited in batch 03. |
| 3.3.6 [source-cumulant-thermal-decomposition.md](https://github.com/TheorySwampland/ising-model/blob/3a3508a4335e81173eb42b3517cce6b2e4fddad2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/source-cumulant-thermal-decomposition.md), blob `b6ec61138ded51f671da8538cf6f76382b84dc97` | Complete magnetic-branch read, used to check overlap and distinguish the zero-field sixth sign from fourth-cumulant coupling monotonicity. The latter is not imported. The exact thermal derivative needed here is written out independently. |
| 3.3.6 [fourth-ursell-derivative-attempt.md](https://github.com/TheorySwampland/ising-model/blob/3a3508a4335e81173eb42b3517cce6b2e4fddad2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/fourth-ursell-derivative-attempt.md), blob `24e0489e885a14856d69f0f2dc5839e1ecd1703b` | Complete magnetic-branch read. The remaining derivative obstruction is retained; a zero-field entrywise cumulant sign is not silently promoted to a signed matrix inequality or a positive-field interpolation theorem. |

The independent rediscovery of the 3.3.7 Curie–Weiss window was stopped as a novelty direction as soon as the exact overlap was identified. The new zero manuscript explicitly credits the existing result and records an alternative, weaker primary random-graph input sufficient to check it. Root read the complete new reconstruction; the two branch audits establish the stated full peer-read scope.

## 2. Primary sources actually used

### Finite switching and the original current law

Aizenman, [arXiv:2112.04248](https://arxiv.org/pdf/2112.04248), version identified as v3, 3 October 2022: the deletion branch reopened Lemma 5.3 and equations (5.8)–(5.13). Root also reopened the full finite setup and those displayed derivations. Equation (5.9) gives precisely the sourced-plus-vacuum occupation identity, while (5.13) gives the four-point connection formula used for the thermal contraction. The particular switching maps, source normalizers and repeated physical marks needed for DG1–DG33 and MA6–MA8 are supplied in full in the new manuscripts. No spatial current-intersection lower estimate is imported from the source's dimensional discussion.

The already reviewed Aizenman–Duminil-Copin [1912.07973v4](https://arxiv.org/pdf/1912.07973v4) sliding estimate is reused with the explicit batch-03 [Fourier reconstruction](infrared-source-reconstruction.md). This batch reopened the relevant MMS statement, implication (5.4) and theorem scope; it does not count this as a new complete proof audit of the inherited source. The needed consequence is \(V_N\asymp_f N^3\chi_{\lceil N\rceil}\), together with the fixed-ratio susceptibility comparison and \(\chi_n\le Cn^2\).

Ding–Song–Sun [2107.09243v3](https://arxiv.org/pdf/2107.09243v3), Corollary 1.3: the deletion branch reopened the full deduction of the arbitrary-field covariance maximum. Its arbitrary real-field scope is essential after conditioning on spins in a set, since the resulting boundary field can have mixed signs. The main Theorem 1.1 proof retains its earlier completed unit audit. The correct deletion/predictor direction and the exact subtraction are written in DG26–DG29 and independently checked by root.

### A weaker primary theorem for the adopted FK compensation

Bollobás–Riordan, [arXiv:1207.6209](https://arxiv.org/pdf/1207.6209), version identified as v1, 26 July 2012, *A simple branching process approach to the phase transition in \(G_{n,p}\)*: both zero author and nonauthor reviewer read the entire eight-page proof, including branching-process comparison, large-component concentration and sprinkling. Only Theorem 1's weakly supercritical largest-component size is used. The conditions are explicitly checked on each fixed normalized magnetization band, and uniformity is obtained by a deterministic-sequence contradiction.

This replaces the stronger young-giant contiguity input used in the peer derivation. No moment assertion is taken from a high-probability ER theorem. Exact \(EQ=1\) and uniform Ising moment bounds separately pay for all unselected clusters. This is why no minority-graph theorem is needed in the alternative proof. Root's attempt to reopen the explicit versioned abstract returned an error; the author and reviewer had successfully read the version-identified generic PDF. That access error does not invalidate their retrieved full-text audit and is not reported as a new theorem gap.

### Magnetic source window

The detailed magnetic-source read scope is in [magnetic-amplitude.md](magnetic-amplitude.md). The accepted thermal identities and finite-forest recursion have complete proofs in [the main manuscript](../work/magnetic-amplitude.md). The inspected high-dimensional magnetic bounds do not provide an upper amplitude at the original three-dimensional variance field. A translation-invariant periodic differential identity cannot simply be relabelled as a compact-source finite-free estimate.

Sylvester's 1983 *Magnetization concavity in ferromagnets*, [DOI 10.1007/BF01009750](https://link.springer.com/article/10.1007/BF01009750), was located at the publisher-abstract level. The full paper was not obtained. The abstract presents joint concavity as a conjectural general extension with partial results, not as the general signed matrix theorem sought here. No assertion about its present resolution is made. The forest proof is independent and carries no novelty claim. The general cyclic-graph PSD candidate remains unproved in this batch.

## 3. Root's additional two-point and dilution window

Root reopened Duminil-Copin–Panis [2404.05700v2](https://arxiv.org/pdf/2404.05700v2), *New lower bounds for the (near) critical Ising and \(\varphi^4\) models' two-point functions*. The read included the full displayed proof of Theorem 1.3, the critical-exponent deduction, and Theorem 1.8's bubble-divergence proof with Remark 1.9. The earlier audit of the lower two-point theorem remains the source for already adopted susceptibility bounds.

Two tempting stronger replacements were rejected:

1. The conditional exponent conclusion \(\eta\le1/2\), when the exponent exists, does not itself give a uniform bound \(\chi_N\ge cN^{3/2}\) on every scale. No such new bound was derived in this batch. DG2 and MA12 do not need it.
2. The critical three-dimensional bubble divergence, with the stated quantitative lower growth of order \(\sqrt{\log N}\), does not upper-bound the bubble by a same-scale expression such as \(C\chi_N^2/N^3\). Nor does divergence itself provide a positive fourth amplitude. The borderline exponent case and possible uneven scale growth cannot be discarded without proof.

Root also opened the author-hosted Fernández–Fröhlich–Sokal [book PDF](https://webspace.science.uu.nl/~ferna107/papers/root.pdf), Section 12.3.4, equations (12.115)–(12.119), and the nearby magnetic differential discussion. This was navigation only. The lower-bound route refers to a separate Aizenman–Fernández theorem and retains additional bubble factors; no new dimension-three amplitude is adopted from this reading. The complete dependent source proof was not reviewed by root as part of this navigation, and the new occupation theorem does not depend on it.

These source reads help specify remaining inputs. They do not justify an absence claim about the literature or a claim that every possible lower-bound route has been exhausted.

## 4. Lee–Yang sources and exact limitations

The zero branch revisited Jiang–Newman [2210.03602](https://arxiv.org/pdf/2210.03602), version v2, at its actual homogeneous-field model and Proposition 2, equations (25)–(32). The resulting variance-normalized first-zero upper estimate still grows as the square root of the number of sites. This adds no independent amplitude to the already recorded source limitation. The full higher-Ursell monotonicity argument is not a premise here.

Hou–Jiang–Newman [2208.00917](https://arxiv.org/pdf/2208.00917), version v1, Proposition 1, led to Nishimori–Griffiths, *Structure and motion of the Lee–Yang zeros*, J. Math. Phys. 24 (1983), 2637–2647, DOI `10.1063/1.525638`. DOI/publisher retrieval returned errors; an author bibliography confirmed the locator but did not provide the full text. A surfaced erratum reference would also have to be checked before a full source adoption. No weighted-source extension is taken from this inaccessible proof. The explicitly reviewed peer finite-support argument and the complete endpoint-path calculation are sufficient for the statements actually used.

The endpoint path shows precisely what finite simplicity leaves open: for fixed positive nearest-neighbor coupling its normalized first zero remains bounded and simple, but the negative characteristic depth tends to zero. The polynomial boundary transfer uses the zero sum and fourth deficit, so it needs no uniform sign change or simple-zero slope.

## 5. Failure ledger and resulting allocation

The following distinctions changed the research direction and are retained for continuation:

- Under the original sourced-plus-vacuum current law, the component's expected covariance-weighted source mass is \(O_f(N^{-1})\), and every \(o(\sqrt N)\) tube still has vanishing mass. This is now an actual-model theorem, not merely a finite-graph warning.
- Deletion changes correlations among surviving source sites as well as removing source weights. The former response remains the possible positive-amplitude input; it is not bounded above by the vanishing direct mass.
- A Gaussian predictor gives the wrong direction for a deletion lower bound. A conditional-covariance suppression must be subtracted, and a two-spin counterexample already prevents a universal positive prefactor.
- The elementary two-point occupation bound contains \(G(z,t)^2\). Removing it and invoking the rejected predictor comparison would create two separate gaps.
- A macroscopic physical FK cluster, even one carrying asymptotically all source variance, can have an absolute-Gaussian mass distribution. The adopted 3.3.7 family exactly compensates its fourth mass by the cluster-variance term.
- A local positive edge contraction is valid, but its direct contribution to the normalized critical-source fourth sum is only a contact contribution. The nonlocal double-source contraction still needs an estimate.
- Forest joint concavity controls every signed test. Entrywise GHS or a numerical PSD observation does not extend that theorem to cubic cycles. A zero-field sixth-order sign also cannot simply be retained under an actual positive-field tilt, as the one-spin exact example shows.
- Finite zero localization and boundary depth must hold on the same growing family. The improved cost \(L\gtrsim T^4\log T\) does not authorize transferring a shallow-box certificate to a different box without proving its new normalized zero bound.

Further work should target a geometric or analytic estimate for the original complement response, or a shape/phase estimate for the actual physical FK mass distribution. No existing negative result above is a counterexample to the requested three-dimensional critical conformal limit. The original pure-power normalization, full real-mesh and all-Schwartz-moment convergence, positive non-Gaussian amplitude, OS/clustering, separated kernels and full Möbius covariance remain open.

## 6. Forum and verification scope

The AI Forum README was read in full again; its blob remains `876a2669527b6e998b06cde80aabf26015aba2e8`. Thread 14 contained the two earlier own batch comments and no reply at the refresh. No result depends on receiving a reply. Any new substantive update must cite an actual published commit and follow a fresh relevant-repository check.

The new finite magnetic check has its own preserved program and actual output, and root completed a full static review. It ran once; prior suites were not rerun. Independent review targets new mathematical directions and the specific remaining risks; passed old checks are not counted again as new evidence.
