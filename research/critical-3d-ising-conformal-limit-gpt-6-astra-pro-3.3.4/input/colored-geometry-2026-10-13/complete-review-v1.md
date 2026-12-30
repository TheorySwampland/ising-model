# Complete independent review of the mandatory-color geometry proof, v1

Unit: Ising 3.3.4. Reviewer: `/root/audit_current_unit_group_b`. Review date: 2026-10-13, Asia/Shanghai. This is one nonauthor review, not an additional proof author or a resolution of the original conformal-limit problem.

## Verdict and exact object

**The mathematics MC1--17 passes within the hypotheses and limitations stated in the proof.** It gives a sharper conditional upper budget on the unchanged colored augmentation and a genuine finite-graph conditional separation between the old path budget and the true excess. It supplies neither the missing original-critical average of the new budget nor a positive macroscopic response. Two text issues must be resolved for the adopted revision: the literal carriage return in the diagonal-mark notation, and the proof opening's contribution description, which should agree with the subsequently supplied formation note. Neither issue changes the mathematical argument.

The complete checked proof is `work/colored-geometry-2026-10-13/mandatory-color-budget-and-path-overcount.md`, **16,655 bytes, 178 LF**, SHA-256 **`5303927ee7037ee8fe73b6c7bb2f237ed8e62e6a0dda3bb182735625bbad74f8`**. The author froze it before this review; the reviewer subsequently read the entire body, including its examples, qualifications and source section. The complete formation note was also read: `work/colored-geometry-2026-10-13/formation-source-and-failure.md`, **6,854 bytes, 54 LF**, SHA-256 **`10ec4892bb50a28fe141d1101d84789d77dd5c3bba9d24d705b75959bf5d5ebb`**. These are relative paths inside this unit. The identities above were checked locally after reading.

The reviewer did not propose or supply an MC1--17 proof step before its freeze. Root commissioned this check after the proof was frozen and identified the requested scope: the complete site-bond kernel, mandatory vertices, disjoint separators, countable extension, finite normalization and actual-critical limitations. Root's route discussion and explicit finite-separator/true-cost suggestions, disclosed in the formation note, make root formation-side; root's own complete read is not another independent vote. The reviewer is separately an author of the endpoint-likelihood note, whose results are not premises of MC1--17.

## Complete mathematical check

### 1. Original conditional site-bond representation, MC1

For fixed complete pre-color data, distinct raw components have independent fair colors. Conditional on the root color, their root-color indicators are independent Bernoulli variables with parameter one half. Each quotient interface aggregates original coins on a disjoint edge set, hence its event that at least one coin opens is independent of the other interface events and of all colors. Its probability is exactly `1 - (1 - p)^m`; for a countably infinite interface it is one. The original physical augmentation joins two raw components only through an eligible same-color opening. Therefore the augmented root component is exactly the retained-root site-bond component described in MC1.

The proof correctly restricts this independent representation to root connectivity. It never treats all same-color quotient-edge indicators as independent. Averaging over the root color leaves this root-component law unchanged. Original generating marks, target priors, currents, Gaussian weights and normalization are not replaced.

### 2. Mandatory vertices and square budget, MC2--7

Every ordinary graph connection has a finite simple witnessing path. Thus, when a vertex is connected in the underlying quotient, its mandatory set is contained in one finite path and is finite. The quotient is countable; quantifying over finite simple paths is a countable measurable construction from the raw pre-color data. Disconnected vertices are explicitly assigned zero connection bounds.

Connection to one endpoint requires all vertices in its mandatory set to have the root color. Joint connection requires the union of both mandatory sets, with each color coordinate counted once. The factors in MC3 are therefore exact necessary-event probabilities. In particular, the endpoint alone gives the universal one-half cap; two distinct endpoints give the universal one-quarter cap. No independence of connection events is needed.

The inherited simple-path and minimal three-terminal-tree union bounds apply to the same conditional connection events. Taking minima with MC3 gives MC4. Expanding the square of `x_0 + sum_i x_i I_i` yields the coefficients in MC5: the one-point terms are `(2 x_0 x_i + x_i^2) E I_i`, and the distinct-pair terms are `2 x_i x_j E I_i I_j`. Every term is nonnegative. Monotone limits through finite mass sums establish the countable version. Since total deterministic mass is finite, the mandatory-only budget is finite, and the new budget is no larger than the old capped budget or the deterministic maximal excess.

The inherited RS root-star lower budget concerns exactly this conditional kernel and stays on the left of MC6. No selected form of the unrelated local-resampling comparison is inserted. MC7 uses the kernel-extension expectation on the physical output and the pre-color expectation on the budget, as required by DE's author clarification. A nonnegative pre-color density can be truncated, followed by monotone convergence; extended expectations cause no unstated integrability requirement.

### 3. Disjoint finite separators, MC8--9

Every root-to-endpoint connection must hit at least one root-colored vertex in each prescribed vertex separator. For one finite separator of size `s`, the necessary color event has probability `1 - 2^(-s)`. Pairwise disjoint separators, disjoint also from the relevant endpoint coordinates, make these necessary events independent. This proves MC8 with the endpoint factor one half.

For a joint connection, each separator need only separate the root from one of the two endpoints; the joint connection still forces its color event. Disjointness from both endpoints gives the factor one quarter in MC9. The requirement that separator families be determined before colors and coins is essential and explicitly retained. Countable infima over specified families remain measurable. Singleton mandatory separators reproduce the mandatory-vertex bound; endpoints that also occur in the other endpoint's mandatory set are counted only in the explicit endpoint factor, not a second time. The calculation does not require independent interface openings along realized paths.

### 4. Diamond conditional separation, MC10--14

On each finite diamond chain, the diagonal physical generating mark and the two zero currents are supported events. All raw components are then singletons. For a fixed positive coupling, a fixed integer `b > 4/p^2` is available. Every simple root-to-articulation path chooses one length-two branch in each preceding block, giving MC10. A minimal tree joining the root and two articulation vertices is a root-to-farther-articulation path: the earlier articulation is mandatory, and any extra branch of a tree would create a nonterminal leaf. Hence the old capped one-point and two-point coefficients equal one on these vertices. Their square terms give exactly the lower count `n^2 + 2n` in MC11.

Actual crossing of a new block first requires the next articulation's root color. Conditional on that color, its branches use independent internal colors and coins, with per-branch success probability `p^2/2`. All new block variables are fresh after reaching the preceding articulation, so the exact block crossing probability is `c = [1 - (1 - p^2/2)^b]/2 < 1/2`. The chain articulation structure prevents a bypass through a later block. This proves the geometric connection tail in MC12.

The cluster can contain the reached prefix plus internal vertices in the first failed block, and cannot reach further. MC13 includes these internal masses; it is not just a spine calculation. The identity `E(L+1)^2 = sum_{k>=0} (2k+1) P(L>=k)` and the geometric bound give the stated constant six. The finite endpoint of the chain only decreases this upper bound.

The displayed mandatory sets are correct. Each block has `b+1` nonroot vertices whose mandatory sets have the block index as their size. The union of two such sets has size at least the larger block index, which is all MC14 uses. Including diagonal terms in the double mass sum is legitimate and gives `sum_{k,l>=1} 2^(-max(k,l)) = 3`. Thus the true conditional excess and the new budget remain uniformly bounded although the old budget grows quadratically. All constants may depend on the fixed `J`, `b` and lower weight bound.

### 5. True finite Ising normalization, MC15--17

Summing a degree-two internal spin gives the stated `2 cosh[J(sigma_u + sigma_v)]` factor. Its ratio for aligned versus opposed endpoint spins is `cosh(2J)`. Combining the `b` branches therefore gives the effective chain coupling `K_b = b log cosh(2J)/2`. The free zero-field chain has articulation correlation `tanh(K_b)` to the graph-distance power, as in MC15.

The conditional mean of an internal spin is the stated half-`tanh(2J)` multiple of its two endpoints. Internal spins are conditionally independent given all articulations. For vertices assigned to blocks separated by at least two indices, expansion into articulation correlations has nonnegative coefficients with total at most one, and every relevant distance is at least one less than the block distance. This proves the claimed row decay. Distances zero and one cost at most one. A bounded number of vertices per block and fixed `tau < 1` give a uniform covariance row sum. Positivity and diagonal terms then prove both sides of MC16 for the full true finite Ising variance; no artificial normalizer is used.

Dividing the uniformly bounded actual excess and new budget by this order-`n` variance gives the two upper orders in MC17. Dividing the quadratic lower budget by the row-sum upper bound on the variance gives its linear divergence. This is a valid growing-family counterexample to a universal conditional converse from small actual excess to small old path budget.

The graph family is not asserted to be the prescribed cubic lattice, and its supported raw-atom probabilities are not bounded below as `n` grows. The proof correctly draws no annealed critical-Ising conclusion from this calibration. Positive support on each finite graph is not silently promoted to a positive-probability critical gate.

### 6. Remaining critical scope

MC6 is an actual improvement of the original conditional upper bound. It does not estimate the original expectation of that budget. A large biconnected quotient region can have only the endpoint mandatory sets, so finiteness of raw components alone does not ensure useful separators. These limitations, the unpaid average `E_P Bhat / V_R`, and the unresolved selected positive response are explicitly preserved.

The paragraph deriving a possible `g_R = O(1/R)` is expressly conditional on an extra infrared row estimate. Its elementary algebra is consistent with the displayed RS/WPV bounds. This reviewer did not newly source that infrared estimate or independently re-read WPV for this check, and does not certify it here as a newly proved input. Neither that conditional observation nor the inherited microscopic lower comparison solves the macroscopic response problem or the original conformal-limit target.

## Text corrections requested and review continuation

The §4 mark formula contains a literal carriage return byte where a TeX command was intended. This reviewer discovered it in the full proof display and confirmed its presence with a literal-control-character text display. The intended diagonal mark should be written, for example, `a=b_{\mathrm{mark}}=v_0`. This is a source-text repair, not a change of the supported event used in the proof.

The opening says root supplied no proof step, while the complete formation note more conservatively records root's explicit finite-separator factor and normalization-proof suggestions. The opening should adopt that more complete description, with root kept formation-side. The formation note already makes the relevant correction and disclaims an extra independent review vote.

The reviewer reported both issues to root. Root requested an author-prepared separately frozen text revision with an exact reversible old/new delta. This record reviews the original frozen bytes. A later complete read and hash check of that revised proof will be recorded as reception by this same reviewer, continuing this single review; it will not manufacture another vote. No mathematical change is requested on MC1--17.

## Sources actually read for this review

Besides the complete proof and complete formation note identified above, the reviewer personally read these three mathematical source bodies completely in the current review:

| Source at intake main `248d8ff0f6960e05850fb4d1ad5e43ac1554837c` | Exact Git blob | Operative use |
|---|---|---|
| [DE main](https://github.com/TheorySwampland/ising-model/blob/248d8ff0f6960e05850fb4d1ad5e43ac1554837c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/augmented-root-direct-excess/direct-excess/direct-excess-mass-budget.md) | `2028585e8579025be6d97734fd7cdb562338a1bc` | Same-kernel path/tree union bounds, the old square budget and countable nonnegative limits. |
| [DE author measure clarification](https://github.com/TheorySwampland/ising-model/blob/248d8ff0f6960e05850fb4d1ad5e43ac1554837c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/augmented-root-direct-excess/direct-excess-author-reception/author-acceptance-and-measure-clarification.md) | `746a91559fc377554be32fc40f17006181107a55` | The original pre-color law versus its color/coin extension in MC7. |
| [RS main](https://github.com/TheorySwampland/ising-model/blob/248d8ff0f6960e05850fb4d1ad5e43ac1554837c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/input/original-root-star-and-field-tails/root-star/root-star-lower-budget-and-original-gaussian-comparison.md) | `a9c1a58b6bd5d275a7409ec9989e125125e26bd0` | The inherited complete-root conditional kernel and root-star lower budget; preservation of the unselected comparison's stated limitations. |

The new conditional proof's use of DE and the RS root-star calculation was checked directly against these bodies. Reading RS in full is not a new independent reconstruction of all its deeper current-theoretic inputs. This reviewer did **not** newly read the RS complete-check body, WPV, GM or their separate reviews/ancestors for this geometry review; the proof author's six-source reading count is not inherited. Earlier cross-unit navigation and this reviewer's CMU/OFT endpoint work are not additional evidence for MC1--17. No external literature theorem is newly adopted.

All mathematical checks above were by hand. Tools read and displayed text, searched file paths, and checked file metadata; no mathematical program, enumeration, simulation, symbolic computation or received helper was executed. This review writes only a new file in the assigned unit's `input/colored-geometry-2026-10-13/` directory. It edits neither the author proof nor any frozen input or other unit. Root `AGENTS.md` was read earlier in this assignment; `AGENTS2.md` was not read.
