# Fixed-79d34fb fifth-response intake and comparison with frozen QF

Publication note, Ising 3.3.3 batch 41 (2026-10-08 UTC): adopted after the [complete coordinating proof review](review-appell-quintic-and-degree-response.md), with the [exact source audit](../input/quintic-chain-source-audit.md). Changes are limited to this banner and the explicitly recorded character repair, if any; scratch no-write statements and earlier research status describe the original frozen checkpoint. FI1–5, including the pointwise same-mask bound for FS20, were independently reconstructed by the coordinator. The peer source was read only; neither source publication order nor the original observation law is changed.

2026-10-07 UTC. Ising 3.3.3. Read-only scope memorandum by the native/reflection investigator. No peer, repository file or earlier frozen author/review was modified. The primary objects below were fetched through the GitHub connector at the fixed commit, saved with their exact source bytes and read in full. No conclusion is inferred merely from their titles or their review verdict.

## 1. Exact source and reading scope

Repository: TheorySwampland/ising-model. Commit: `79d34fb48d5cc310980f6a5494705d1ed741af4a`. Both files are under `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/`, the plain-pro Ising 3.3.1 unit.

| File | Bytes / lines | SHA256 | Git blob |
|---|---:|---|---|
| fifth-residual-six-point-budget.md | 20,617 / 347 | 61e62357c2bef4891d7bd362a3dcf627abe66fd0b9e11c85540f4cb12c6450c0 | b62514f71c2db74982970636fdd9c6e978971597 |
| review-fifth-residual-six-point-budget.md | 19,046 / 197 | 6d241e5acf24b4d46e820cdee71ca72557852ca4c326227f64c272d10da3a842 | 2257b308c2ff9cabb9fe48d973a8b1cc04da0a56 |

I read all FS1–FS24, all ten review sections, and independently checked the finite identities, counting, bounds and limits. I found no required mathematical correction. The underlying own NK, FC, DS and peer FB proofs were already read to the ranges explicitly recorded in the separate full QF review. The FS author's adjacent manifest and peer AB main/review were not fetched in this intake; their contents are not newly certified here. The direct finite projection and dominated-convergence arguments below do not require an unexamined AB conclusion. The separate bulk-cubic-on-plane-records files in the same parallel batch are outside this intake.

Frozen QF was completed and independently reviewed before these files were fetched: author SHA `fc9d1c7d1ae02fdb08d9c485a1c20571e5de4674a9a8f1717e6daae9069bc095`, blob `89dae7baba7e27eec1769c160c7c964dd6ee7be6`; review SHA `f804d69ae77e313d507ed20737b7ecbedc7858fff9fc5327cdf7f6084422b5ac`. Those scratch objects remain unchanged. FS is already published at this observed checkpoint, while QF has not yet been adopted by the root thread. Publication should therefore explicitly record the contemporaneous independent reconstruction and FS's earlier public availability; the shared direct-response mechanism must not be advertised as QF's exclusive new input. This statement makes no claim about unseen branches or earlier unpublished drafts.

## 2. Same-law finite identities and the complete correction

FS's law and features agree with QF: the actual zero-field ferromagnetic spin law, the whole finite observed set B, unordered distinct feature sites, and formal cumulant labels with cross-feature/source collisions retained. The infinite application is the original critical free state with the same rational independent Gaussian-profile Bernoulli mask. It is not a Gaussian observation-noise experiment or a replacement spin law.

The fifth feature W5 in FS2 is exactly the squarefree Appell coefficient A5 in QF. To verify the coefficients, the inverse exponential moment series contributes minus the ten pair contractions, plus fifteen disjoint two-pair contractions, minus the five fourth-cumulant contractions. Equivalently the inverse ordinary multiaffine moment series has fourth coefficient twice the pair sum minus the fourth moment, which is the pair sum minus the fourth cumulant. Thus the two generating conventions agree without introducing a factor two in FS2.

For any integrable Z, one formal auxiliary Z-variable in the logarithm gives E[Z W5(S)]=κ6(Z,S). Z need not itself be a spin or lie in the observed sigma-field. This identity does not make the Appell family orthogonal to all lower degrees.

Let ψ denote all cubic features after their complete linear projection, S3=Eψψᵀ, and H35=Eψφᵀ with φ the fifth features after their complete linear projection. Direct projection then gives

\[
r_5=t_5-H_{35}^{\mathsf T}S_3^{-1}r_3,
\qquad t_5(S)=\kappa_6(X-P_{\le1,B}X,S).
\tag{FI1}
\]

This is QF's exact identity with u3=(P≤3−P≤1)X and correction coordinates E[u3 A5(S)]. All masks, moments and projection coefficients in FI1 belong to the same law. Spin flip equates the odd target's degree-four and degree-three projections.

I also checked FS7's complete crossing-partition expansion with all eight formal labels. Its possible block sizes and multiplicities are 8:1, 6+2:15, 4+4:30, and 4+2+2:60. A four-block split has a unique block containing one of the three left labels, giving 3·choose(5,3)=30. Two crossing pairs give choose(3,2)·choose(5,2)·2=60. Four crossing pairs cannot cover group sizes three and five. Subtracting the complete linear projections yields FS8. This explains why an entrywise eighth-cumulant expansion appears, but does not force its separate estimation if one has an operator bound for the Appell family.

## 3. Shared six-point contraction and exact path budget

FS9–FS17 reproduce the same valid chain as QF8–QF16 and QF25–QF26. For each forbidden matching edge, apply the finite labelled NK inequality and then sum the absolute source. Only afterwards minimize over edges. This replaces the root edge by the actual positive source potential. NK's arbitrary-weight six-matching lemma applies to those new weights. The root-cut six-cycle becomes a four-edge Hamilton path through five feature vertices. Its 60 unoriented paths versus 120 oriented paths give 576/2=288.

For the complete linear residual, the coefficientwise absolute source envelope is at most 2(I−C_B)⁻¹F_B. Positivity of the path weights and commutation with the symmetric C_B prove the factor 1152/(1−q)². Neither a positive inverse G_B⁻¹ nor PSD of C_B is assumed.

The exact independent-mask expansion uses one inclusion probability per distinct visited site. Its fifteen equality classes produce

\[
E\|C_B^2F_B\|^2
\le S_F\{\kappa^4+6\kappa^2\beta_2+5\beta_2^2
                 +2\kappa\beta_3+\beta_4\}.
\tag{FI2}
\]

The shared proof was independently audited in the QF review, including every equality pattern and an exact 32-mask checker. In this intake I compared every FS table class against that proof. They coincide. The uniform original Gaussian estimates β2≤CαN/λ, β3≤Cαlog(2+N)/λ and β4≤Cα/λ, together with κ≤α and S_F≤αV, give exactly the same five-term direct-response budget. The lower-strength terms represent actual walk collisions and are retained.

FS correctly limits its α⁵ assertion to the direct sixth-cumulant term in a sufficient strength range. Its complete fifth response is FI1, not t5 alone. Its polynomial fixed-scale domination C5≤1296 V E choose(|B|,5) is valid but not uniform in N. The fixed-source/window outer-volume passage, source-cutoff removal and eventual equality of the almost surely finite full mask justify the stated order without optimizer coefficient bounds.

## 4. The precise additional closure supplied by AP and QF

There is a direct operator identification of FS's missing factor. On an original good mask, the normalized DSS all-pin influence bound gives the rate-one heat-bath gap g0=1−q0>0 for the actual observed marginal. The separately proved Appell synthesis bound is

\[
\mathcal A_5:\ell^2\!\binom{B}{5}\longrightarrow L^2(\nu_B),
\quad a\longmapsto\sum_S a_S W_5(S),
\qquad \|\mathcal A_5\|^2\le120g_0^{-5}.
\tag{FI3}
\]

Define the isometry J3 z=zᵀS3⁻¹ᐟ²ψ onto the complete cubic addition. Because ψ is orthogonal to every linear spin, J3* A5=S3⁻¹ᐟ²H35. Consequently, on each complete good mask,

\[
\|S_3^{-1/2}H_{35}\|_{\rm op}^2\le120g_0^{-5},
\quad
\|H_{35}^{\mathsf T}S_3^{-1}r_3\|^2
\le120g_0^{-5}\Delta_{3,B}.
\tag{FI4}
\]

This proves a uniform version of the missing FS20 factor directly in the same law. It neither estimates a random inverse coefficient vector nor factors two correlated mask expectations. Empty cubic spaces satisfy the statement with zero correction. The fifth complete Schur lower bound and the once-only full bad-mask cost then give QF's complete ≤5−≤1 bound, with the explicit all-strength remainder α²N/λ and the O(α³V) consequence on N/λ≤α≤α0.

Thus FS does not already contain the complete QF conclusion. QF's material addition relative to this public FS checkpoint is the original-good-law gap/Appell control of the full cubic correction and its resulting complete fixed-degree bound. The exact source cut, 288 constant, fifteen-pattern budget and direct-term geometry have a concurrently published independent FS proof. AP itself has a separate full non-author review; my authorship of AP is explicitly disclosed in the QF audit.

## 5. Finite calibration and boundaries

For the five-leaf star, the exact conditional-center law gives every distinct even leaf moment t^{2r}. I independently recomputed the raw W3/W5 cross moment as −6t⁴+12t⁶−38t⁸ and the linear-subtracted cross entry as

\[
h_{35}=-\frac{2t^4(1-t^2)(4t^4+9t^2+3)}{1+4t^2}<0.
\tag{FI5}
\]

The cubic response is −2t³(1−t²)/(1+4t²), so the constant triple-vector eigenvalue ρ3>0 gives a strictly positive correction 10h35r3/ρ3. The repeated-label cumulants in FS21 follow directly from ∂_i²logZ=1−(∂_ilogZ)² and the zero-field identities; they are not silently replaced by distinct physical spins. This finite graph embeds as an induced cubic-lattice star, but is not the infinite homogeneous critical model.

The supplementary exact checker enumerates all eight-label set partitions and all 64 star configurations at t=1/3. It reproduces the four partition counts, h35=−5248/85293, r3=−16/351, t5=128/3159, ρ3=14464/9477, and correction 6560/356967>0. These exact finite checks supplement the algebra; they are not evidence for an unproved critical estimate.

The peer finite example rules out dropping the complete cubic correction, as QF already retains. It does not contradict FI4. Neither manuscript proves the complete fifth increment is O(α⁵), an arbitrary-degree or full-posterior tail, a positive critical Binder amplitude, a fixed-power full-grid limit, or the original conformal-limit target. No peer theorem is treated as a hierarchy or authority claim; the comparison is entirely by hypotheses, proof and exact source.
