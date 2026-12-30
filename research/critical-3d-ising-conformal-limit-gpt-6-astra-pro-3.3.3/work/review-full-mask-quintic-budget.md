# Review of the original full-mask complete quintic budget

Publication note, Ising 3.3.3 batch 41 (2026-10-08 UTC): adopted after the [complete coordinating proof review](review-appell-quintic-and-degree-response.md), with the [exact source audit](../input/quintic-chain-source-audit.md). Changes are limited to this banner and the explicitly recorded character repair, if any; scratch no-write statements and earlier research status describe the original frozen checkpoint. One pre-existing carriage-return character in RQ3 was restored to the intended LaTeX command for roman "distinct"; its mathematical content is unchanged. The original f804d69a frozen bytes remain preserved and all other body bytes are identical. The frozen derivation and review preceded acquisition of peer FS, which was already public at [79d34fb4](https://github.com/TheorySwampland/ising-model/blob/79d34fb48d5cc310980f6a5494705d1ed741af4a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/fifth-residual-six-point-budget.md). The original words "new steps" describe that investigation, not exclusive priority: the six-point cut and fifteen-pattern direct budget were independently obtained and published by FS first at the observed checkpoint. The [FI comparison](peer-fifth-response-and-appell-interface.md) identifies the additional complete cubic-correction closure supplied by AP/QF. The QF reviewer authored AP; AP itself has a separate non-author review.

2026-10-07 UTC. Ising 3.3.3. Reviewer: native/reflection investigator. I read all 406 lines of the frozen QF author and independently reconstructed QF1–QF32, the full collision table and the ordered limits. **No mandatory mathematical repair is required.** The author remains unchanged.

The reviewed object is `audit-mixing/quintic-response-probe/full-mask-quintic-budget.md`: 27,694 bytes / 406 lines, SHA256 `fc9d1c7d1ae02fdb08d9c485a1c20571e5de4674a9a8f1717e6daae9069bc095`, Git blob `89dae7baba7e27eec1769c160c7c964dd6ee7be6`.

Participation boundary: I authored the separately frozen AP lemma adopted in QF19–QF22. This review does not present a reread of my own AP proof as a new independent certification. I independently checked its applicability to the original full good mask, the additional Appell-cumulant identity, and every QF source/path/projection combination. The QF author independently found the Appell recursion before reading AP and explicitly retains AP's earlier frozen authorship. The general odd-degree/Binder follow-up discussed while this review was underway is not a premise of QF or of this verdict.

## 1. Exact accepted scope and reading boundary

The approved conclusion is for the prescribed actual critical free zero-field nearest-neighbor model and the unchanged full rational Gaussian mask. For every deterministic nonnegative summable spin-linear X,

\[
0\le\mathcal Q_{\le5,N,\alpha}(X)-\mathcal Q_{\le1,N,\alpha}(X)
\le CV_X\left[\alpha^3(1+\varepsilon_N)+\alpha^2N/\lambda_N\right],
\qquad 0<\alpha\le\alpha_0,
\tag{RQ1}
\]

on one common real-scale tail. Therefore the complete difference is O(α³V_X) on the original FC interval N/λ_N≤α≤α₀, uniformly in the positive target and all mask-adaptive coefficients. This is not an O(α⁵) statement for the complete fifth increment and not a full-posterior estimate. Below the FC strength floor, RQ1 retains its explicit second term.

I directly read the following actual source ranges. Byte identities were recomputed; previously read unchanged full sources are identified as such rather than claimed to be newly fetched primary papers.

| Source | Fixed identity | Reading/use in this review |
|---|---|---|
| Own normal-ordered-kernel-notes.md | c64b99d9bf778c90171b1febc2ddc0c763fab6b7; blob e4a9eca0aedf192fd9c89cd0ad86eaf42a26c2dd; 527 lines | Direct §§1–3 through NK12, including the full six-label cancellation and arbitrary matching-weight argument. No planar power premise or later continuum Gram theorem is imported. |
| Peer 3.3.4 contact-removal, exact f245 cache | f245ef496b4de1c8fba44871c6b1f1f2afa9163c; blob e3a32559d05ae9c9627b264246d94293fdd4fef3 | Direct lines 1–62, including all §1 current recursion and distinct-leaf passage. Later contact/regular-kernel claims are not used. |
| Own FC | 84cedfb2533e6e1cd77379dfbbae4afabcc02dd3; blob 870dc3eb7f17766d8f3598a15075a69361208fdd | All 357 unchanged adopted lines were read immediately before this continuation. FC6–FC18's finite response, exact Bernoulli expansion and original Gaussian estimates are the relevant inputs. |
| Own DS | 124453281b0ab0f722675717893e5a2ae3d5ed6f; blob e22e910d7f158c69dfa4bef3f0b7822006c440e9 | All 226 adopted lines were read immediately before this continuation; I am its author. Its already completed non-author audit is retained. Only the complete d=3 and d=5 coefficient-Schur lower bounds are used. |
| Plain-pro peer FB and review | 23d8f4eb6433e3a8f78d2b8a796b7cb9e176c735; blobs 9697bc826cd3bc51b40f279da1c8e077bfb47168 and 598be03f9ad443d352e9c6f6755f73c36b0c23da | Full 277-line main and 168-line review read immediately before this continuation. The factorial remainder, unforced root factor and all-positive-strength scope were rechecked. |
| Own CR | source checkpoint 73ca70965e348c913d0c0a171b408850c8f5e9bb; blob a72b5e51e9a30c9aa5f7f75e45c3d9eae2aad433 | Direct lines 1–185, including all CR1–CR13. Only original normalized DSS pin influences and the rank-one source budget are imported, not the pruning experiment. |
| Frozen AP | SHA256 cca8ca5cf62fe7dcd3b137b1dc1219fc8bd193819e0c746779ae4ffb8f4db3fe; blob 87ed0b5dad372aec60bc1516036bcd9955f3ad96 | All 234 lines already read as author. AP5–AP9's precise finite gap hypothesis is checked independently against QF17–QF18. |

The QF author's fresh direct ADC primary reading is recorded in its own source section. I do not relabel that as a new primary read performed by this reviewer. The concrete finite switching consequence is fully supplied in the directly read source and independently reconstructed below. The peer AB question/intake is not a mathematical premise of QF1–QF32; its full proof was not newly audited here.

## 2. Switching, six labels, and the source-first contraction

For distinct finite marks, under the sourced-plus-vacuum current pair each component contains an even number of source labels. The component of label 1 thus contains some other source. Switching gives
S_A P^{A,0}(1↔j)=G_{1j}S_{A\{1,j}}. Bounding each probability by one and their sum below by one proves the lower and upper sides of QF8. If source normalizers vanish, finite positive-coupling approximation and continuity give the same undivided inequality. Distinct auxiliary leaves preserve the original spin marginal and yield the repeated-label extension. No spectator cumulant inequality is invoked.

For six labels and forbidden edge 12, I checked the exact identity

\[
U_6=D-A_1-A_2-C+2W^{\neg12},
\qquad0\le D\le A_1,\quad 0\le A_1,A_2,C\le W^{\neg12}.
\tag{RQ2}
\]

The internal-four-label terms in the cumulant expansion cancel twice the matching mass containing 12. Every remaining matching is counted exactly once in each of the three upper budgets. Hence −W^{¬12}≤U₆≤2W^{¬12}, with no assumption on the sign of U₆.

For arbitrary matching weights b_M, the threshold t=min_e max_{M∌e}b_M ensures the threshold family has no common edge. On six labels a pairwise-intersecting family of perfect matchings has a common edge: two distinct intersecting matchings share exactly one edge, and a matching avoiding that edge cannot meet both of their residual two-pair matchings on four vertices. Thus the threshold family contains two disjoint matchings. Each avoid sum has 12 terms, which gives the exact constant 144 in QF10. This is the special six-label combinatorics; no arbitrary-order extension is approved.

For a signed source Z, first bound every point-source absolute cumulant and then sum |z_x|. For each fixed forbidden edge e the resulting source sum is an upper bound. Taking the minimum afterwards is valid. Each matching now has weight H_iG_{jk}G_{ℓm}, where H_i=E[Z_absσ_i]. Applying the arbitrary-weight lemma at this stage is essential: it avoids replacing the source by a square or charging an extra source variance too early.

The union of two disjoint six-label matchings is a six-cycle. Removing the source label leaves one Hamilton path through the five distinct observed labels, with H at its endpoints. There are 60 unoriented paths on a fixed five-set and two orientations of each. Thus 4·144/2=288, giving exactly

\[
\sum_{|S|=5}|\kappa_6(Z,\sigma_S)|^2
\le288\sum_{i_0,\ldots,i_4\ {\rm distinct}}
H_{i_0}\prod_{j=0}^3C_{i_ji_{j+1}}H_{i_4}
\le288\,H^{\mathsf T}C^4H.
\tag{RQ3}
\]

The source label may coincide physically with a selected vertex; the prior leaf/current inequality already covers it. The five feature labels remain physically distinct. In QF13 they receive their five true inclusion factors before the sum is enlarged; the enlarged algebraic path then becomes a quadratic form of (√ΠG√Π)⁴. This is a legitimate nonnegative enlargement, not a replacement of a repeated site's probability by its square. Finally HHᵀ≤Var(Z_abs)G is an actual covariance inequality, and its rank-one operator norm gives S_H≤κVar(Z_abs). Consequently the standalone 288κ⁵Var(Z_abs) response theorem is correct.

## 3. Every four-edge equality pattern

Write L=√ΠC√Π and v_a(j)=√π_j C_aj. Then ∥L∥≤κ and ∥v_a∥²≤β₂. Schur's test gives ∥√ΠC^{∘r}√Π∥≤β_r. These are norm comparisons through nonnegative quadratic-form majorants, not asserted entrywise Loewner orders.

The exact path expansion has endpoints weighted by F and one inclusion probability for each distinct path vertex. My independent contraction checks are:

| Pattern(s) | Exact structure after the true probabilities are inserted | Bound divided by S_F |
|---|---|---|
| abcde | Four ordinary weighted edges | κ⁴ |
| abacd, abcdc | Endpoint backtrack, then a two-edge path | κ²β₂ each |
| abcbd | Middle backtrack between two remaining edges | κ²β₂ |
| abcad, abcdb | Rooted triangle and one remaining edge; triangle vᵀLv≤κβ₂ | κ²β₂ each |
| abcda | Four-cycle rooted at the common endpoint; vᵀL²v≤κ²β₂ | κ²β₂ |
| ababc, abcbc | A cubed edge and an ordinary edge | κβ₃ each |
| abaca | Two squared edges with common source endpoint | β₂² |
| abcba | A two-edge chain of squared edges with common source endpoint | β₂² |
| abacb, abcab, abcac | A squared edge between the source endpoints, and a two-edge return; the latter has sum at most β₂ by Cauchy | β₂² each |
| ababa | One fourth-power edge, equal source endpoints | β₄ |

The counts are 1+6+2+5+1=15. The table proves precisely QF16. For example the rooted-four-cycle term is
Σ_aπ_aF_a² v_aᵀL²v_a≤κ²β₂S_F; no extra π_a is inserted for the repeated endpoint. For a squared-edge/return term, Σ_kπ_k C_akC_bk≤β₂, leaving the weighted squared-edge matrix, whose norm is at most β₂. All dropped distinctness restrictions only add nonnegative terms after the correct initial probabilities have been retained.

The independent `check_four_edge_partitions.py` enumerates all restricted-growth patterns with unequal neighbors and independently averages all 32 masks of a five-site rational example. It obtains the same 15 patterns and the exact equality

\[
E\|C_B^2F_B\|^2
=\sum_{\text{15 patterns}}\text{its exact contribution}
=\frac{357456401}{14778086400000}.
\tag{RQ4}
\]

Every operation in this checker is integer/Fraction arithmetic. The example has symmetric nonnegative C, zero diagonal and maximal row sum 1/5, so I+C is positive definite. The checker verifies only enumeration and the finite Bernoulli identity; the uniform spectral inequalities are proved above, not inferred from this one example.

## 4. Original good mask and the two Schur steps

The original good mask has covariance row sums at most q₀=1−η/2<1. It can have q₀>1/2. The same original DSS normalized pin influence bounds each conditional TV coefficient by G_ij, including after further observed pins. The symmetric covariance majorant gives both row and column bounds q₀. Coupled heat-bath updates contract expected Hamming distance at rate 1−q₀; applying the resulting Lipschitz contraction to nonconstant eigenfunctions proves the rate-one gap g₀=1−q₀. This applies to the **full** good mask and its actual marginal. No CR deletion is performed, and AP's general gap hypothesis requires no q≤1/2 assumption.

The squarefree Appell coefficients in QF19 depend only on moments on S, not on additional observed sites. Their exact half differences give the same-law synthesis bound ∥Σt_SA_S∥²≤5!g₀⁻⁵Σt_S². The adjoint inequality QF22 therefore holds for every observed cubic u₃, without controlling its coefficients.

I separately verified the response identity. Add a formal variable t for X and consider log E[(1+tX)∏(1+z_iσ_i)]. Its t-linear coefficient is E[X∏(1+z_iσ_i)]/Z(z). Its squarefree z_S coefficient is the joint cumulant with X once. The squarefree exponential and ordinary-product generating conventions agree, so QF23 is exact even if X is a source outside the observed marginal or repeats a physical observed spin. Expectations then mean the original joint spin law; its synthesis functions remain measurable on B.

For the full linear residual Y₁, the actual optimizer b has unrestricted signs, but the positive envelope satisfies H≤2(I−C_B)⁻¹F_B. C_B⁴ is entrywise nonnegative and commutes with its own Neumann resolvent. Thus QF25's factor 1152/(1−q₀)² is valid. Only after this pointwise good-mask bound is its indicator removed from the nonnegative walk budget. No expectation of random regression coefficients is factored.

Next u₃ is the orthogonal projection of Y₁ onto the **whole** cubic addition after eliminating all linear features. Odd Appell fifth polynomials differ from their raw monomials only by degrees three and one. Consequently

\[
r_{5,S}=\langle X-P_{\le3,B}X,\sigma_S\rangle
=\kappa_6(Y_1,\sigma_S)-\langle u_3,A_S\rangle,
\qquad \|u_3\|^2=\Delta_{3,B}.
\tag{RQ5}
\]

DS at d=5 controls the actual coefficient Schur matrix after **all** lower degrees. By parity, eliminating constants, degree two and degree four makes no additional change to the odd target response, but those spaces are legitimately included in DS. Combining its inverse bound with the Appell adjoint gives QF29 exactly. This retains the complete cubic correction; it does not confuse κ₆(Y₁,S) with the fifth response after cubic projection. Both Schur operations take place in the same original spin law on the same mask.

In QF30 the whole increment Δ₃+Δ₅ is first divided into good and bad masks. The bad part is bounded by V_X once. The good part combines QF29 and the already proved FC cubic estimate. This avoids both an unnecessary repeated bad-event charge and an invalid transfer between original and pruned polynomial optima.

## 5. Geometry, strength powers, and limits

The original Gaussian potential gives κ≤α and S_F≤αV_X. The elementary annular bound Σ_{annulus(r)}w≤min(Cr³,CN³), valid around every row center, combined with the actual infrared estimate gives β₂≤CαN/λ, β₃≤Cαlog(e+N)/λ and β₄≤Cα/λ. The diagonal is excluded by C_ii=0; the finite near-site remainder is included in these constants. No exponent or tangent law is assumed.

Thus S_FΨ is bounded by V_X times

\[
\alpha^5+\alpha^4N/\lambda+\alpha^3N^2/\lambda^2
+\alpha^3\log(e+N)/\lambda+\alpha^2/\lambda.
\tag{RQ6}
\]

These are QF32's five powers, including the genuine repeated-site term α²/λ. On one common tail N/λ≤1 and log(e+N)/λ≤1; with α≤1, RQ6 is at most C[α³+α²N/λ]. The same bound controls FC's cubic contribution. FB supplies the once-only α³ε_N bad term. This proves RQ1 for every positive strength up to α₀, with no lower restriction hidden in the intermediate estimate.

For N/λ≤α the second term is at most α³. The actual lower bound λ≥cN^(4/3) also makes N^(-1/4) lie in this interval eventually. The optional stronger response-only assertion is correctly limited: α≥max(N/λ,λ^(-1/3)) absorbs every RQ6 term into α⁵ because λ^(1/3) eventually dominates log(e+N). It still says nothing of that order about the cubic Schur correction.

In finite free boxes, the original mask parameters and the original good event stay fixed. Finite covariances and positive source potentials are bounded by the infinite-state ones; their nonnegative walk budgets are correspondingly dominated. The original good event is sufficient for the finite covariance row and conditional influence bounds. The proof makes no claim of a lower susceptibility bound for an arbitrary finite box.

At fixed finite source and observation supports, take the free outer limit first. Finite energy preserves limiting full support, so fixed Gram inverses, Appell coefficients and all projections converge. Then remove the summable positive-source cutoff using its deterministic ℓ¹ tail and projection contraction. Finally increase the observation window under one full independent mask; since Σπ<∞, the realized selected set is finite almost surely and eventually equals its restriction. Its complete projection energies are dominated by V_X. Only after these steps do N and α vary. No optimizer coefficient moment or uniform outer-volume rate is required.

## 6. Verdict and the remaining mathematical boundary

QF1–QF32 are accepted at the exact frozen author identity stated above. The genuinely added finite inputs are the source-first six-cycle contraction, its 288κ⁵V response corollary, the complete four-edge Bernoulli collision budget, and the Appell adjoint control of the full cubic Schur correction. Their prior NK, FC, DS, FB, CR and AP mechanisms are accurately attributed.

The result controls the complete fixed degree-five class above all linear predictors. It does not show that the complete fifth increment is order α⁵, does not extend the special six-label matching argument to arbitrary orders, and does not bound the complete nonlinear posterior or its raw-degree tail. Its upper bound is compatible with a vanishing Binder amplitude. No positive critical amplitude, fixed-power full-grid field law, microscopic-boundary sufficiency or special conformal conclusion is inferred.

The frozen author, imported AP manuscript and all other source files were left unchanged. Only this review, its finite exact checker, checker output and metadata were newly written in the review scratch directory.
