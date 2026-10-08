# Batch 04 magnetic-amplitude handoff

**Owner branch:** magnetic_amplitude. **Unit:** Ising 3.3.9. **Date:** 2026-10-08. **Read-only repository checkpoint:** `3a3508a4335e81173eb42b3517cce6b2e4fddad2`. No other unit was modified; this branch made no commit and sent no forum message.

## 1. Outcome and review requests

The new proof is [work/magnetic-amplitude.md](../work/magnetic-amplitude.md), MA1--MA26. It proves finite-graph thermal identities and the local insertion estimate
\[
 2\tanh^2(\beta j_{uv})\langle M\sigma_u\rangle
                             \langle M\sigma_v\rangle
 \le-\kappa_4(M,M,\sigma_u,\sigma_v)
 \le2\langle M\sigma_u\rangle\langle M\sigma_v\rangle.
\]
The identity uses a pair of integer currents with sources \(a\triangle u\) and \(b\triangle v\). Conditioning off the chosen edge leaves an even or odd Poisson-parity law independently in each current; the even zero probability is exactly \(\operatorname{sech}(\beta j_e)\). The two-current vacancy upper bound is therefore \(\operatorname{sech}^2\), giving the stated \(\tanh^2\) constant. Repeated marks and vanishing source partitions are explicitly retained.

The note also gives a complete actual-field recursion proof of joint single-site magnetic concavity on **finite forests**. Its signed-test consequence is
\[
 0\preceq C_h\preceq C_0\quad(h\ge0),
 \qquad[-\kappa_4(M,M,\sigma_i,\sigma_j)]_{ij}\succeq0
 \quad(w\ge0),
\]
with the same forest restriction. The field derivative is written out in MA17: an arbitrary signed quadratic test is contracted with a nonnegative sum of the Hessians of individual magnetizations. Integrating along the field ray and taking the zero-field second derivative are separate steps. This is not inferred from entrywise GHS.

The elementary four-step self-avoiding-walk bound proves \(\tanh\beta_c\ge605^{-1/4}>1/5\). It puts the six-regular-tree response in its ordered regime at the cubic critical coupling. The ordinary infinite-tree uniform-field response therefore has a positive small-field intercept, which becomes unbounded after the source normalization. No universal graph-to-tree comparison is assumed. The root supplied the sharper count of twenty forbidden plaquette continuations; this branch checked all four directions and the block iteration before adopting the improvement from its weaker one-plaquette count.

The local thermal sum itself satisfies an \(O_{f,L}(N^{-3})\) upper bound after division by \(V^2\) in the already controlled large fixed-ratio critical free boxes. This rules out substituting that local sum directly for the global double-source fourth contraction. It does not rule out a new thermal integration/localization argument. A one-spin computation shows that a zero-field sixth-cumulant sign fails at a positive field under the actual tilt.

**No new independent positive critical Binder amplitude, finite normalized first-zero bound, or actual finite-free cubic magnetic upper amplitude was established.** Root review was requested particularly for MA7--MA9, the Loewner passage MA17--MA19, and the order of limits in MA23--MA25. The primary scope tests are the proofs, not the finite checks below.

## 2. Local reading and dependence

The branch fully read the repository `AGENTS.md`, its own `ENTRY.md`, full `input/problem.md`, and `input/README.md`; it did not read `AGENTS2.md`. It also fully read its own `work/magnetic-cluster.md`, `work/real-response.md`, `work/source-audit.md`, and `output/batch-03.md` before choosing the route. Those reads preserve the fixed original free critical state, all-real-mesh target, and the actual exponential tilt.

The quantitative reuse in MA11--MA12 is the existing variance comparison and fixed-ratio susceptibility control in [boundary-scale.md](../work/boundary-scale.md), BS2 and BS18. Only its recorded theorem and relevant variance-comparison proof passage were reopened in this branch; the batch-03 theorem is not represented as newly proved here. MA22 uses only already established critical susceptibility divergence. MA25 uses the earlier infrared variance upper bound. No critical exponent or pure-power asymptotic is inserted.

The finite currents and GKS/GHS identities are the standard finite Ising baseline already used in this unit. The new current insertion conditioning, finite thermal algebra, forest recursion, self-avoiding-path extraction, and tree fixed-point obstruction are proved in the new note. The two-current representation is written with its exact source normalization; no assertion of current FKG or Loewner order on a cyclic graph is used.

## 3. Primary-source screening and exact read scope

| Candidate | Material actually inspected | Decision |
|---|---|---|
| Sylvester, *Magnetization concavity in ferromagnets*, J. Stat. Phys. 33 (1983), 91--98, [publisher DOI page](https://link.springer.com/article/10.1007/BF01009750) | Original publisher title, bibliographic data and complete abstract. The page is a subscription preview; no full article was obtained. | The abstract treats joint concavity as a conjecture with partial results. It cannot justify the general matrix-order claim. Preserve as a historical lead; do not claim to know its present resolution. The forest proof is independent and carries no novelty claim. |
| Aizenman--Fernández, *On the critical behavior of the magnetization in high-dimensional Ising models*, [author-hosted PDF](https://webspace.science.uu.nl/~ferna107/papers/_86_Aiz_Fern_highd.pdf) | Introduction, Sections 2.1--2.3; targeted statements and surrounding hypotheses of Theorems 5.6--5.7. The 62-page proof was not fully reread. | Bubble-dependent upper estimates inspected here do not supply the needed three-dimensional control. The inspected finite differential theorem uses a translation-invariant periodic graph. No finite-free amplitude is imported. |
| Borgnia--Chung--Shapiro, *Comparing the Lee--Yang gap with the mass gap in the sub-critical planar Ising model*, [arXiv:2609.25348v1](https://arxiv.org/html/2609.25348v1) | Introduction, model, principal planar statement and higher-dimensional discussion; not the whole paper or Appendix A. | Its higher-dimensional matching upper-gap route separately requires a critical magnetic upper estimate. This is a missing input in the present problem, not a newly supplied estimate. |

An author-profile/article page for Sylvester's 1983 work gave no accessible full text. A search also surfaced Monroe's 1980 title *Nonconcavity of magnetization in Ising ferromagnets*, DOI `10.1007/BF01011371`; its exact interaction and field hypotheses were not retrieved. That title was **not** treated as a counterexample to pair-interaction joint concavity. No unchanged attempt to obtain unavailable Newman or Shlosman sources was repeated.

The general PSD proposal is therefore left unproved, not promoted to a theorem based on numerical evidence or a suggestive paper title. No further scan or broad retrieval is planned without a new concrete source.

## 4. Read-only peer intake and overlap

The following files were read at the checkpoint above. Paths begin at `research/` in the repository. Their role here is source/hypothesis control; none supplies a new cubic amplitude premise.

| Unit and file | Blob | Read scope and result |
|---|---|---|
| 3.3.6 `work/fourth-ursell-derivative-attempt.md` | `24e0489e885a14856d69f0f2dc5839e1ecd1703b` | Full text. Repeated-mark coupling derivatives are controlled, but the four-distinct-mark monotonicity claim remains unproved. The counterexample is to an auxiliary CJN assertion, not to the main monotonicity assertion. |
| 3.3.6 `work/source-cumulant-thermal-decomposition.md` | `b6ec61138ded51f671da8538cf6f76382b84dc97` | Full text. Its thermal/sixth-Ursell decomposition isolates a conditional step depending on fourth-Ursell monotonicity. That conditional step was not adopted. MA3--MA5 are independently expanded directly in the original spin law. |
| 3.3.6 `msg/shlosman-ursell-sign-intake.md` | `becb8266abde40fff2979ad84a434fcd7245574d` | Full peer note. It reconstructs Sylvester's zero-field sixth-order sign, including repeated marks. This branch did not itself retrieve the cited 1975 primary PDF, so it does not present that theorem as independently primary-source reviewed. The new note needs only the independently computed positive-field one-spin counterexample. |
| 3.3.7 `work/response-scales.md` | `034fb46044e175d1402120f592871a060bcfe86d` | Full text. The original-law time-localization estimate does not pay the remaining late-time response deficit. No dynamical theorem is used as a premise of MA1--MA26. |

The 3.3.7 Curie--Weiss construction at commit `7748a22fddd5b49ce5d45ba91031aa1125e97a49` overlaps the independently rediscovered near-critical complete-graph family in the zero-geometry branch. This branch fetched `work/mean-field-cancellation.md`, blob `e31e8b8ca5eae064d11e44ce64a80f9ff09e2184`, but its first half was truncated in the combined output and is not counted as a complete read. It recorded only metadata for `work/cluster-stein.md`, blob `7719d98be73535d7c7c001197adbba883947cdf3`.

The zero-geometry branch then fully read both peer files and independently checked their finite Gaussian/FK conclusions through C26, with a Bollobás--Riordan source proof and an alternative scaled Hubbard derivation. That audit belongs to [msg/zero-geometry.md](zero-geometry.md); it is not duplicated or claimed anew here. Its heat-bath endpoint and infinite-FK completion were expressly outside that audit. This overlap was communicated to the root and zero-geometry branch before further effort on the example.

## 5. Failed PSD search: what was and was not established

Exploratory finite enumeration tested positive-source contractions of fourth and sixth cumulants and positive-field covariance loss. It did not find a counterexample. Such an outcome does not prove positive semidefiniteness, especially near a rank-one limit. The decisive restriction came from the exact source-scope review and forest proof, not from the scans.

For a restart record, the transient scan parameters were: seeds 9381--9383 on graphs with 3--9 vertices, random nonnegative edge interactions and positive source/field vectors; a separate seed 1776 scan inspected all single-site magnetic Hessians on 3--8 vertices. Differential evolution with seed `104+k`, fourth/sixth orders `k`, drove a four-vertex positive source toward one-site support. That endpoint is vacuous because the fourth matrix then equals a rank-one outer product exactly. A bounded follow-up fixed two separated source weights equal to one on 4--6 vertices (seeds `222+n+k`); minimizing eigenvalues then approached nearly fully locked spins, another degenerating test. No numerical result from these scans appears as a premise of the proof. Full transient sample logs were not retained, so these are failure/method records, not a reusable empirical dataset.

The root explicitly advised two separated positive source weights and a signed antisymmetric test, and requested an exact proof or counterexample instead of enlarged scans. The exact fixtures below meet that normalization-check requirement. The general extension remains pending; unchanged random scans should not be repeated.

## 6. Exact rational fixtures and reproducible check

Every expectation below is computed by exact enumeration with `fractions.Fraction`. Edge parameters are \(t_e=\tanh K_e\), and field parameters are \(b_i=\tanh h_i\), so the positive weight is exactly \(\prod_e(1+t_e\sigma_u\sigma_v)\prod_i(1+b_i\sigma_i)\), up to constants which cancel. The checker verifies MA6 and MA9 edge by edge on a dimer, a path, and an elementary square. It verifies all principal minors for the forest matrices in MA14, MA18 and MA19. The square receives no general PSD assertion.

| Fixture | Positive source | Exact variance | Edge ratios \(D_{uv}/(2F_uF_v)\) | Signed fourth contraction |
|---|---|---:|---|---:|
| Dimer, \(t=1/2\) | \((1,2)\) | \(7\) | \(7/10\) | \(13/2\), test \((1,-1)\) |
| Four-vertex path, \(t=(1/3,2/5,1/4)\) | \((1,0,0,2)\) | \(77/15\) | \(11/16,89/152,934/1159\) | \(117/50\), test \((1,0,-1,0)\) |
| Four-vertex square, \(t=(1/3,2/5,1/4,1/2)\) | \((1,0,2,0)\) | \(367/61\) | \(559/874,16931/20900,1262/1925,2557/3220\) | \(63973/7442\), test \((1,0,-1,0)\) |

For the path/forest positive-field checks take \(b=(1/5,0,1/7,1/3)\); for the dimer take \(b=(1/3,1/5)\). The one-spin sixth cumulant at mean \(1/2\) is exactly \(-39/8\).

The complete source actually executed is preserved in [check/magnetic_amplitude.py](../check/magnetic_amplitude.py), and its real stdout is preserved without alteration in [output/magnetic-amplitude-check.txt](../output/magnetic-amplitude-check.txt). The check ran **once**, via `uv run python` with the same source in a heredoc, and exited with code zero (execution chunk `c1d2e1`). The files were saved from that invocation after the run; the checker was not rerun to make the report. There were three finite graph fixtures, eight total edge inequalities, forest principal-minor checks on the dimer and path, and one exact one-spin sixth-cumulant evaluation. No critical lattice scale was simulated or certified. Static code review, rather than repetition of the passing calculation, is sufficient for the retained normalization check.

Frozen SHA256 values for nonauthor review:

| File | SHA256 |
|---|---|
| `work/magnetic-amplitude.md` | `8aabf077b58a7b48e2003dfb01b94d0c00a9f7779fb6f3b918afc8b192c46d25` |
| `check/magnetic_amplitude.py` | `f7cbb5c3df90d4de0ac8807e506ac0ca9b657fb39d467aeb7d0a22b015763607` |
| `output/magnetic-amplitude-check.txt` | `7846b9e78af9f7648f043d9b02e8465d4e86b94300ea199605a99c8f89c01f60` |

## 7. Stop condition and continuation

The branch freezes at the finite results above rather than expanding the general PSD search. A useful next mathematical input would connect the local thermal fourth-Ursell sum with a nonlocal source contraction on growing original finite-free boxes, or provide an actual normalized-field upper-response deficit by a different argument. No existing zero-field sixth-order sign alone supplies that uniform positive-field estimate. A verified general joint-concavity theorem could improve matrix control, but would still require an independent scale or amplitude argument for the original problem.
