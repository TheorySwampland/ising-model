# Complete nonauthor review: two windows and every fixed original horizon

Ising 3.3.1. Reviewer: `/root/p38_nonauthor_review`. P39, 2026-10-09 UTC. This review covers the complete vacuum-window lemma VW1–VW16 and fixed-window manuscript FW1–FW28. It binds adoption to the typographically corrected FW v2, with the precise original-read and exact-difference procedure below.

## 1. Final verdict, independence and exact binding

**PASS for VW1–VW16 and FW1–FW28, under their stated hypotheses and the primary-source qualification in §3.** The new conclusion is that the original finite common-prefix disagreement mass before every fixed number of queries vanishes on the same H/IP-H deficit-collapse family. A deterministic, nonquantitative growing horizon follows. This proves neither an explicit time scale nor a positive original active-energy capture. O1–O5 and the original non-Gaussian conformal scaling-limit problem remain open.

I supplied no mathematical candidate, direction, or repair for either manuscript. Root's component route, online-kernel inequality, and source-free-window question, together with the two authors' constructions, remain author contributions. I reported two literal carriage-return bytes in FW only after completely reading the frozen proof. At root's request the author supplied a distinct v2 correcting those typographic bytes and preserving both originals. Identifying this encoding issue was not a mathematical contribution.

| Adoption target | Bytes | Raw LF | SHA-256 |
|---|---:|---:|---|
| VW manuscript | 16,332 | 213 | `210458079b6baa551657bfab94349dbb883ac604ba8de23dac73b4407cc5f374` |
| VW author ledger | 8,033 | 145 | `5985c0c08b3b2b851590db8137909b0aa33d4d3e93063c0b74a10abc53defe38` |
| FW v2 manuscript | 31,347 | 366 | `253a31f8ca67c97b133b860354368e5b8ade473d269b1067cf442b3590bb2d8c` |
| FW v2 author ledger | 21,243 | 353 | `4a7b3928a4ccf17ad264948f96e3e402f61dacb2c2beacb2477fe7f578b06937` |

VW is `p39-vacuum-parity-window.md`. FW v2 is `p39-fixed-window-source-disagreement-v2.md`. The JSON supplies absolute paths and Git blob identities. The original FW manuscript, 31,345 bytes / 366 LF, SHA-256 `35f47ca65dcf351b04b5e6b160d600453fb54eea2a9f21c7fdc9aaa809dc584f`, was read **completely**, as was its 288-LF author ledger. The v2 manuscript is exactly that original byte sequence with the two CR bytes at old zero-based offsets 8851 and 26166 replaced by ASCII backslash and `r`. Their following `m` bytes are unchanged, restoring the intended LaTeX tokens at raw LF114 and LF317. The other bytes are identical; v2 has no CR and still has 366 LF.

I verified that exact binary transformation and freshly reread v2 LF108–119 and LF311–322. I also read the entire v2 ledger, 353 LF. This gives complete proof coverage of v2 through the original full read plus exact difference and corrected-region reads; it is **not** described as a fresh full reread of v2. The author originals remain intact. Neither an author-stage pending-review statement nor a hash match is counted as an analytic verdict.

## 2. Result and hypothesis boundary

VW compares a vacuum current with a remote-pair current on at most two fixed windows. Its uniform constants depend on their fixed radius. The local boundary has even parity separately in each window, which is the reason its source normalizer can be controlled without a path between the distant windows. The remote-pair normalizer is controlled by a separate shell-refill argument. No Panis or LM theorem is a premise of VW.

FW first compares **unnormalized** local colored-current laws using finite-volume component transport and the ordinary fourth defect. It then applies pair-current mixing and VW to the resulting full pair-current laws. Only after that does it push the local comparison through the unchanged original adaptive record and integrate the original Gaussian source measure. No four-source current is declared to be a sum of two independent pair currents.

The scale inputs are the original-lattice H envelope, its macro upper/lower pair estimates, the complete nonnegative fourth-defect contraction, and the initial Gamma-sector bound. The same existing IP-H/FD setting is retained for the source-mass and hitting conclusions. Existence of a new collapse family, a fixed power normalization, and spatial regularity on arbitrary deleted graphs are not claimed. The additive-gradient part of ID is not needed for the new fixed-window argument.

## 3. Actual primary input and retained correction

FW uses the posted [Panis arXiv:2406.15243v2](https://arxiv.org/html/2406.15243v2), Theorems 2.5 and 3.1. I previously read its complete cached §§2, 3.1 and 5 in my immediately preceding P38 review, directly checked the official theorem text, and retain that exact personal reading here. The statement has `d>=3`, `1<=t<=s`, one local–remote source pair per nonempty color, additive errors, and fixed-local uniformity over remote endpoints. It supplies no three-dimensional growing-window rate. Journal status was not verified. The high-dimensional susceptibility and nonlocal IIC statements are unused.

The P38 primary qualification remains mandatory. Root identified the too-small `Lambda_m` maximum printed in (5.23). I independently verified root's finite replacement

\[
C_M=\max_{w,v\in\Lambda_M}
\phi_{\beta_c/2}(w\leftrightarrow v)^{-1}<\infty,
\qquad
\mathbf P_\beta^{x_i u_i}(H_i)
\le C_M\phi_{\beta_c}
(\partial\Lambda_M\leftrightarrow\partial\Lambda_N).
\tag{PR}
\]

Both source endpoints are in the fixed `Lambda_M`; finite-path positivity gives the finite constant, and after M is fixed, critical FK nonpercolation permits N to grow. This is root's checked local correction, not the literal formula in the source and not a new reviewer-supplied repair. The primary's original regular-scale, backbone, coupling and continuity references are not recursively re-proved by this verdict. The frozen narrative word “published” does not certify an independently verified journal publication or a literal-source PASS.

## 4. VW: complete analytic checks

### 4.1 Local geometry, source support and the first denominator

Deleting only internal edges of two separated radius-m cubes leaves their one-vertex-thick enlarged shells intact and connected. The exterior of the inner cubes is connected: excursions through an inner cube can be replaced by paths along its shell, which does not meet the other cube. Hence all finite components lie in one inner cube. Any inner vertex in the infinite component has a surviving path to that window's shell, stopped at its first exit; this path remains inside the enlarged cube. Thus the shell component of the local restriction contains every local infinite-component vertex.

At a parity prefix F, its boundary C has even cardinality in **each** window. Adding the remote pair changes no finite-component parity and changes the infinite-component parity by two. The vacuum and pair-source laws therefore have the same feasible prefixes and the same zero-probability next branches. On a feasible prefix every finite local component has even C-parity; subtracting those even sets from the window's even boundary leaves even C-parity in its shell component. T-joins can consequently be chosen separately inside the two enlarged windows, with at most `K_m` edges in total.

The bounded parity toggle on those joins proves `g_H(C)>=t^(K_m)` without dividing by any post-answer source. It excludes infeasible prefixes explicitly. This argument would fail for a source boundary odd in each separate window, and VW correctly does not apply it to the original ab-source law.

### 4.2 The remote-pair denominator: VW8–VW12

For fixed exterior parity in a large free ambient box, the induced boundary in each enlarged cube is an even set of shell vertices, because neither remote source lies inside it. Pair those vertices using the intact shell and set the other internal parities to zero. This refill avoids all deleted edges. Its weight is at least `t^K`, and the entire conditional partition is at most `2^K`. No independence of the two exteriors or injectivity of the refill is required.

The exact parity partition ratio is

\[
\frac{G_H(x,y)}{G_0(x,y)}
=\frac{\mathsf P^{xy}(D_F)}{\mathsf P^\varnothing(D_F)}
\ge q_m.
\]

The same refill makes the vacuum denominator positive. These are parity-zero events; integer-zero current events carry a different cosh factor, which is not confused with their probability. Together with GKS and the first denominator this gives exactly

\[
g_H(C)g_H(C\triangle xy)
\ge t^{2K_m}q_mG_0(x,y).
\]

### 4.3 Conditional answer, crossed-pair bound and whole-window TV

The conditional Bernoulli numerator is the same source determinant used in SD2, with both query-edge restoration factors retained in `d^2`. Its pre-answer denominator is strictly positive on a common feasible prefix. SD2 bounds the determinant by the ordinary pair covariance. The crossed-pair upper bound follows from the same labeled-copy allocation: on a total whose local endpoints are disconnected, the even boundary forces the first endpoint to share a component with one remote endpoint. This is valid for the four distinct vertices in VW.

Two-point deletion monotonicity places all crossed factors under the undeleted lattice correlations. Combining the lower denominator with `d>=1` yields VW16 with precisely `t^(1-2K_m)/q_m`. If a branch is forced, support equivalence forces it under both laws; its TV is zero, and the same displayed identity remains valid.

Maximal coupling along the fixed finite edge list gives the sum of the prefix-uniform one-edge bounds and the trivial cap one. The source identities pass first at fixed finite data through free-box exhaustion. Only then do the original macro pair estimates give `O_(m,H,M,r,t)(a_R)`, hence `O(delta_R)` on the stated collapse family. There is no uniformity in a growing m, and no IP-H moment premise is needed for this lemma alone.

## 5. FW: finite total-current transport

### 5.1 Allocation and connected mass: FW6–FW7

For a total current N with labeled edge copies, the incidence map has rank `|V|-k(N)`. Every feasible first boundary therefore has `h(N)=2^(|N|-|V|+k(N))` assignments. Each assignment has the same total weight `w(N)`, and summing them recovers the factorial weights of the two colored currents. Isolated vertices are included.

With four distinct marked vertices, component parity permits either one component containing all four or two components each containing a pair. A disconnected total admits exactly one compatible pair allocation; a connected total admits all three. The four-source-plus-vacuum law has one allocation multiplicity at each total. This proves `U4 Z0^2=2 H_conn` and the multiplicities used later. Repeated physical labels remain in the final Gaussian sums; the fixed-sector transport is only applied where they are distinct, and the sector complement is paid separately.

### 5.2 Both bad-total classes: FW8–FW9

If a wrong marked component meets a root window, the indicated coordinate path of length at most `3m` joins it to that root's marked component. For a cross pairing, an unmarked component meeting both windows is a separate obstruction: two local paths of total length at most `6m` join both marked components to it. In either case the resulting support contains all four marks in one component. The second bad class is necessary to make the later local color map independent of unobserved connecting components.

Only zero total-current edges on those paths are changed to 2. Therefore the boundary is unchanged. If q such edges are added, the factorial weight ratio is `(beta_c^2/2)^q`, while the assignment multiplicity ratio is `2^(2q+k(N')-k(N))>=2^q`, since q added support edges reduce the component count by at most q. Their product is at least `min(1,beta_c^2)^(6m)`.

For a fixed image, the original total agrees outside W. Inside W an image edge of multiplicity 2 had at most the two preimages 0 or 2; every other multiplicity is forced. This bounds all preimages, including all possible deterministic path selections, by `2^(2J_m)`. No arbitrary positive multiplicity was reset. Thus the weighted bad-total comparison FW9 is valid uniformly in the outer volume and distant marks.

### 5.3 Good-sector color involutions and the variation bound: FW10

For pairing `ab|xy`, the entire xy component meets neither root window on the good sector. Swapping its colors sends `(ab,xy)` to `(abxy,empty)` and leaves the local vector unchanged.

For pairing `ax|by`, swap every complete support component meeting the b window. This swaps the by component, leaves the ax component alone, and preserves the empty color boundaries in swapped unmarked components. The two good-total conditions ensure that no swapped component meets the a window. Thus the map induces exactly the deterministic color exchange on all b-window edges and the identity on all a-window edges. On total-zero edges both colors are zero, so this description also covers them. The operation is an involution on labeled assignments at the fixed total; the other cross pairing is identical.

On good disconnected totals the local finite measures agree exactly after this transport. Connected totals have combined mass `4 H_conn/Z0^2` across the two sides; bad disconnected totals have combined mass `2 H_bad/Z0^2`. The triangle inequality therefore gives FW10 with its full variation norm. There is no conditioning or division by a good-event probability.

All component manipulations are finite-volume operations. Their final inequality uses only finite local parity atoms and ordinary correlations, so it passes directly to the fixed-source critical free limit. The proof does not define an infinite `h(N)`, perform an infinite component swap, or require convergence of a nonlocal connectivity event.

## 6. FW: source-free windows and pair-current mixing

FW11–FW15 reproduce VW with a permissible looser constant. The first local normalizer, remote-pair refill ratio, GKS lower bound for `r_C`, and SD source determinant give a conditional one-edge error of order `a_R`. Its numerator is bounded by original-lattice crossed pair correlations after deletion comparison. The source-free finite-window lemma is therefore available for each of the pair currents used next.

The one-pair primary is applied only to genuine pair-current laws. In fixed finite windows its additive atomwise mixing bound gives joint-law TV control after summing a fixed number of parity atoms. Its endpoint replacement gives the same local IIC marginal at either root, using translation and uniformity over remote directions. Strict inner/outer separation is respected by enlarging the cutoff in the qualitative modulus.

The primary's theorem does not state a t=0 case. The author's vacuum deduction is valid: take two independent colors, with one unused local–remote pair current, and place both local events in the vacuum color. Integrating out the unused color leaves exactly the vacuum event probabilities. This supplies the required vacuum decoupling without a new primary assertion.

For `ab|xy`, only the second color is replaced by a vacuum near the two root windows, paid directly by VW on their union. For `ax|by`, the ax current has an IIC marginal near a, a vacuum marginal near b, and controlled dependence between those windows. The independent by current has the converse marginals. After exchanging colors at b, their limiting product is exactly the same two-root law as the original ab/vacuum experiment. Within-current independence is never assumed; it is supplied with error by the primary. Across-current independence is genuine.

The qualitative modulus depends on fixed m only. All requisite pair/window distances in the sector exceed the needed cutoff once R is large. No relation between a growing m and R is inserted into these estimates.

## 7. FW: correct normalization, original history and Gaussian integration

### 7.1 The local law comparison: FW19

FW10 compares `g4 P1` with the sum of three transported pair laws weighted by their full pairing masses. Replacing each transported law by P0 incurs its full weight times the local TV error. The remaining total-mass discrepancy is `W4-g4=U4`, so another U4 controls normalization. After converting the full variation norm to TV, constants absorb the harmless factors two. This proves FW19 without dividing the integrated estimate by a possibly small g4.

### 7.2 The online loss factor and the actual history map: FW20–FW22

For prefix masses a,b and next kernels p,q, adding and subtracting bq when `a<=b` gives FW20. The common-kernel prefix mass is at most `min(a,b)`. Summing the inequality over histories produces `TV(P_(k+1),Q_(k+1))+TV(P_k,Q_k)`, bounded by twice the full m-history TV. Summing k yields the stated **2m** factor. This does not identify the online common coupling with an optimal coupling of entire histories.

Every queried endpoint among the first m answered queries is at graph distance at most m from one of the original roots: a charged vertex is initial or arose along an earlier queried odd edge, and its next edge adds at most one step. Both endpoints of that edge consequently lie in the same radius-m root window. Even queries do not create more distant charges. This argument uses the original nominal charges and works for arbitrary fixed vertex and edge orders.

At fixed U, all CR tests are deterministic functions of the reached local parity history and fixed correlations. A prospective edge used to decide a stopping flag at the m-th prefix might lie just outside the sampled window, but only its deterministic identity and graph correlations are needed; no answer on it is read. Thus including the original pre-separation, completion, crossing and guard flags does not invalidate the common history map. Stop symbols can be padded to a fixed length, and unsupported local vectors may be assigned arbitrary common images.

Data processing bounds that history TV by the joint local parity TV. Multiplication by the original `Gamma(U)=xi(U)P_U(U)` reproduces FD's actual common density recursion, not a differently normalized source law. This proves FW22 for every initial event A.

### 7.3 The full source sum and fixed-m limit: FW23–FW24

The Gamma factor cancels the g4 on the left of FW19. The complete nonnegative U4 contraction contributes `2 delta_R`, and each of the three complete Gaussian pairing sums contributes one after division by `V_R^2`. Masks are dropped only from these nonnegative upper bounds. The sector complement is paid once by FD's initial Gamma-mass domination, without an additional query-count factor.

At fixed m,M,r the same-family collapse makes `a_R` tend to zero and R tend to infinity, so the qualitative mixing modulus vanishes. Only after that are M increased and r decreased. This proves FW24 uniformly over initial events, including R-dependent initial restrictions. It covers all fixed-horizon original query types, including the previously unpaid SQ six-source branch, through comparison of the full local laws rather than an unjustified pointwise simplification of that branch.

## 8. Retained late mass and the diagonal statement: FW25–FW28

The parameters in FW25 match FD20, including `q=alpha+theta/2<1` and `0<s<1/2`. All three FD error exponents are positive. Subtracting the new whole early-mass upper bound gives FW26 with the same original crossing mass n_A and no changed terminal event.

For each integer j, FW24 gives a tail threshold in the **same given collapse family** beyond which `D_all{k<j}<=1/j`. Taking these thresholds increasing and at least `j^2` makes `m_R=max{j:R>=R_j}` finite, divergent, and at most `sqrt(R)`. At its selected index the bound is at most `1/m_R`. This is a consequence of the completed fixed-j limits and removes no further subsequence. The family is assumed to be a collapse family; existence or arbitrary-scale collapse has not been proved.

The cutoff m_R is deterministic at each scale. The first residual-region hit after it is therefore a legitimate observable of the same original CR record. I freshly read the remaining FD proof through its conditional future common-mass argument: the total later disagreement conditional on its first such hit is at most the alive mass there. Then `L_sigma<=1_A xi` and the original initial Holder bound give exactly FW28 once the retained disagreement mass exceeds `n0/2`. Neither a finite mean lifetime nor a late-source moment estimate is used.

The region may also occur at time zero. FW28 states a later occurrence with the deterministic cutoff, not that its uncut first hit is late. The conclusion has no explicit lower growth rate and does not identify spatial location, capacity or residual spin energy after the horizon.

## 9. Actual reading and verification ledger

The companion JSON records every exact containing-file identity. Reused readings below are my own immediately preceding P38 reads, not another agent's history and not fresh full rereads in this task.

| Input | Actual reviewer scope for this verdict |
|---|---|
| VW / ledger | Fresh complete 213 / 145 LF |
| FW original / ledger | Fresh complete 366 / 288 LF |
| FW v2 / ledger | Exact two-byte-location transformation; fresh regions 108–119 and 311–322; fresh complete 353-LF ledger |
| SD | Reuse my P38 LF1–160 of 316; canonical and prior scratch copies newly checked byte-identical |
| ID / ledger | Reuse my P38 complete 302 / 226 LF; used ID3–4,7,10 |
| FD | Reuse my P38 LF1–215; fresh LF216–333 now; cumulative coverage is complete, with the split explicit |
| SP | Reuse my P38 LF1–200 of 278, for the actual nominal policy |
| IH | Reuse my P38 LF1–180 of 420, for the proper shifted law, common support and local answer kernels |
| KS | Reuse my P38 complete 146 LF, for fixed-source and finite-deletion critical passage |
| CR | Reuse my P38 LF1–170 of 323, for the exact original observation and initial source scope |
| IM / HC | Reuse my P38 IM LF1–105,144–204 and HC LF1–120, for the exact H family and amplitude scope |
| Panis v2 | Reuse my complete P38 cached §§2,3.1,5, selected §4.2 LF1–181, direct official checks and verified root finite-box correction |
| ADC v4 | P38 selected MMS, spectral statement, regular-scale proof and complete mixing-proof scopes remain the ancestry boundary; no new quantitative rate is imported |

The VW support and two denominator arguments, both FW bad-current classes, the complete color involution, all normalizations, the actual history map and the diagonal/hitting arguments were reconstructed mathematically. Hashing and the two-byte typography diff only bind those calculations to the files. No numerical experiment, graph enumeration, consistency checker, or remote readback is counted as proof.

## 10. Final adoption scope and integrity

Adopt VW and FW v2 with their explicit finite-window constants, the same H/IP-H collapse premise, the original Gaussian source weights, and the stated primary qualification. No mathematical blocker remains for those claims. The author-stage pending-review wording is preserved as historical provenance; this separate finalized record supplies the current independent review.

The proof sequence is finite current allocation at fixed marks and windows, actual free critical local-law passage, fixed-window pair-current comparison, full original Gaussian integration, completed fixed-m collapse limits, and only then a deterministic diagonal horizon. None of these steps proves an estimate for an arbitrarily prescribed growing window.

I wrote only this unique scratch review and its companion JSON. I did not edit VW, either FW version or ledger, prior reviews, canonical files, other units, repository metadata or a remote ref. Remote publication and its verification remain separate from this analytic verdict. The residual task is still to control disagreement after the horizon or convert it into positive original active-energy capture; the original O1–O5 remain open.
