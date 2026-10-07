# Independent review: finite-twist affinity and full-spin separation

Ising 3.3.1, 2026-10-07 UTC. This is a non-author mathematical review of [finite-twist-affinity-obstruction.md](finite-twist-affinity-obstruction.md). The review was written only in scratch; no author, repository, peer, or existing review file was modified.

## Bound manuscript and result

The final author manuscript has 7,317 bytes and 206 lines:

- SHA256 `87eff4c688a8c6ef145e112f5915d868397f27355c8b335aba6899b9fc718003`;
- Git blob `57be83d8f5a17530ecc9f52ebe65591c17293b31`.

Its complete initial draft was independently read after reconstructing the proposed identities. The one requested domain clarification was then read back: TA6 applies to nonempty patches, and the empty patch is treated separately without evaluating `A/P`. The final intake-link change to the same-directory memo was also checked. Reversing exactly those two textual clarifications and that single href change reproduces the SHA256 of the fully read initial draft. Final byte and line counts and both hashes were recomputed.

**Verdict:** TA1–TA11, the stated order-one-half Renyi interpretation, and the scope conclusions pass. No further correction is required. The result is an actual full-spin statistical-separation statement for growing finite planar twists, not an inference about source-current count entropy.

## 1. Fixed-patch laws and the exact affinity

For a finite patch `S`, write `A=|S|` and `T_S=sum_(e in E_S) sigma_e`. In a finite containing free box, reversing its bonds from `+beta` to `-beta` multiplies the original density by `exp(-2 beta T_S)`, whereas deleting them multiplies it by `exp(-beta T_S)`. Therefore

\[
q_S=Z_S/Z_+=E_+e^{-2\beta T_S},\qquad
q_{0,S}=Z_0/Z_+=E_+e^{-\beta T_S}.
\]

At fixed `S`, both insertions are bounded strictly positive cylinder functions. Local convergence of the ordinary critical free state passes their expectations and the corresponding numerator for every cylinder test. It defines the two infinite full-spin probability laws by the densities in TA2. In particular, all three laws concern the same spin configuration space. The symbol `mu+` labels the original positive-coupling *free state*, not plus boundary conditions.

The insertion bounds justify logarithms and mutual absolute continuity for this fixed patch. They are not asserted uniformly over growing patches. No signed-state uniqueness or infinite-volume differentiability is needed.

With the manuscript's affinity convention, direct substitution gives

\[
\begin{aligned}
\mathfrak a_S
&=E_+\sqrt{d\mu^S/d\mu^+}\\
&=e^{F_S/2}E_+e^{-\beta T_S}
=e^{-F_{0,S}+F_S/2}.
\end{aligned}
\]

Thus TA4 is exact. The intermediate coupling is zero on each changed bond, not half of its original positive value. No marginalization, current switch, or covariance inequality is hidden in this identity.

## 2. Deletion cost and its constants

For the finite ferromagnetic interpolation with every changed bond at common coupling `k in [0,beta]`,

\[
\frac{d}{dk}\log Z(k)=\sum_{e\in E_S}E_k\sigma_e.
\]

For any particular edge, comparison with the graph retaining only that edge at coupling k gives `E_k sigma_e>=tanh k` by GKS. All other couplings in the interpolated graph are nonnegative, including the other patch bonds. The upper bound `E_k sigma_e<=1` is pointwise. Integrating proves

\[
A\int_0^\beta\tanh k\,dk
=A\log\cosh\beta
\le F_{0,S}\le\beta A.
\]

This checks TA3, including simultaneous interpolation and the absence of an extra factor two. These are finite-volume estimates with constants independent of the containing box; the endpoint ratios pass through the fixed-patch bounded insertions. There is no exchange of an infinite-volume derivative with an integral.

Also `F_S>=0`: the signed high-temperature even-subgraph sum is at most the all-positive sum with the same absolute edge activities and cosh factors, while the signed spin partition function is strictly positive. This passes to fixed-patch limits. Combining it with TA3 and the exact affinity yields

\[
e^{-\beta A}\le\mathfrak a_S
\le e^{-A\log\cosh\beta+F_S/2}.
\]

Both inequality directions in TA5 are correct. The upper expression may exceed one for some finite patches; the separate universal bound `affinity<=1` follows from Cauchy–Schwarz. The manuscript explicitly records this distinction. For the empty patch the densities are one and both free-energy differences vanish, consistent with every identity.

## 3. Prism input, square rate, and total variation

The inherited prism source is the defect unit's `work/planar-prism-bound.md` at commit `047b2744f581ba861fe41424c559588792a20d72`, Git blob `61fd10a1eeda166376cb027dc6b5f377ce35e992`; the companion report has blob `548d1f50303c8ad39c60cdd8177d3cb6d8c1eba4`. Their full texts and exact materializations were read in the preceding bounded review [review-defect-twist-relative-entropy.md](review-defect-twist-relative-entropy.md), which remains unchanged at SHA256 `332cf6bc9966530a7c8beeb729ee33dfd322a4f02f93e28bc65aca89f0eea415`.

That review checked the normalized coupled-reference comparison, finite prism gauge, two restored layers, mirrored distances, lateral and cap counts, optimization, and fixed-patch endpoint limit. The source's allocation FKG theorem and spatial infrared estimate remain retained inputs; no new complete audit of their primary proofs is claimed here. The companion reports prior reviews rather than supplying those independent drafts.

For nonempty S the required source estimate is exactly

\[
F_S\le\beta K_{\rm IR}P[3+\log(1+2A/P)].
\]

For an `N by N` patch, `A=N^2` and `P=4N`. The factor one half in the affinity identity therefore makes its correction term

`2 beta K_IR N [3+log(1+N/2)]`,

exactly as in TA7. Since `beta=beta_c>0` is fixed, `log cosh beta>0`. The correction is `o(N^2)`, so beyond one finite threshold it is at most `(1/2)N^2 log cosh beta`. This proves TA8 with the displayed exponent. Together with the lower bound in TA5, it indeed establishes area-order bounds on the logarithm of the affinity, without claiming an exact limiting rate.

With total variation equal to the supremum over measurable events, let p and q be densities with respect to any common dominating measure. Then

\[
1-\|\mu-\nu\|_{\rm TV}
=\int\min(p,q)\le\int\sqrt{pq}.
\]

Consequently `TV>=1-affinity`, in the direction used in TA9, and `TV->1`. There is no missing one-half factor: the equivalent density convention is `TV=(1/2)int|p-q|`. The formula `D_(1/2)=-2 log affinity=2F0-F` for Renyi divergence has the correct normalization and yields the claimed area-order lower bound.

Each pair of finite-patch laws remains mutually absolutely continuous. Increasing statistical separation as the patch grows does not contradict that fact, nor does it define an infinite-patch state or prove a mutual-singularity assertion for an unspecified infinite-patch limit.

## 4. KL direction, limit order, and the source-law boundary

TA10 repeats the separately credited K1 identity correctly:

\[
D(\mu^+\Vert\mu^S)
=E_+\log(d\mu^+/d\mu^S)
=2\beta g_{\rm nn}A-F_S.
\]

It is this entropy direction, not its reverse. The ordinary nearest-neighbor correlation obeys `g_nn>=tanh beta>0` by the same isolated-bond comparison. Combining `0<=F_S=O(N log N)` for squares with `A=N^2` gives TA11. The earlier geometry calculation is explicitly credited; the new contribution reviewed here is the affinity/deletion-cost connection and its total-variation consequence.

All limiting arguments have the required order: fix a finite patch, exhaust free boxes using bounded local insertions, and only then increase the patch. No critical exponent, power-law normalization, Gaussian field law, uniform integrability across growing patches, or additional signed correlation theorem is assumed.

For a common measurable observation, KL decreases and affinity increases under pushforward. Thus small *full-spin* affinity and large full-spin KL do not imply corresponding bounds in the same direction for an arbitrary marginal. In addition, the original bulk-source and plane-source current-component count laws are not identified as pushforwards of these two spin laws. This note therefore neither proves nor disproves their dense-count entropy requirement and provides no positive original fourth amplitude by itself. The manuscript maintains this distinction and keeps O1–O5 open.

The review ran only byte-identity checks. No numerical experiment or correlation checker was needed for the exact finite interpolation, reweighting, and elementary information inequalities above. The existing K1–K2 review was left unchanged.
