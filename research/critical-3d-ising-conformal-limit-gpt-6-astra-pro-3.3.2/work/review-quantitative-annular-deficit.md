# Independent review of the quantitative annular interface

Research date: 2026-10-06 UTC. Reviewer: root, independent unit 3.3.2. The complete 233-line supplement was read and independently reconstructed. Reviewed author file: batch16-interaction-quantitative-annular-deficit.md, 18,913 bytes, SHA256 264650f6065f3417fa5b00653e251bb9a58deb08ebfb410f5bb8bb3bcf92ac8b, Git blob 9617e59493a831b6400763a2f31d5b8df6100582.

## 1. Decision and actual source reading

The stated QA1–QA21 conclusions pass. They give a new quantitative bound for the exact single-current exterior response left in the previous batch and then for the complete odd annular far-source deficit. They do not give an integrable absolute scale budget, a signed primitive, or the original critical-field limit.

Root freshly read all 329 lines of [complete-odd-annular-bound.md](complete-odd-annular-bound.md), including its exact occurrence-level proof and Taylor normalization. Root also freshly read the entire 522-line peer quadratic author proof, all 44 displayed equations, in the byte-exact [previously preserved source](../input/batch15-peer-3.3.3-quadratic-annular-source-comparison.md). Its source is peer unit 3.3.3 at commit 6a427f00b537682e2eef2cadf3c0a1dd7f38467f, Git blob 69250e88477e475c0659aa22615b92fb5910a8e0, SHA256 1d583e82a901b530d883d7ed09029d4cf89e26f8415f766051d39569541a6f0c. The relevant RA16–RA20 portion of the retained review was reread; a new full read of that entire review is not claimed here.

The PM proof and the final independent PM+NI review, including IP8, had already been read completely by root in this batch. Root's full folding, regular-scale, concentration and finite-projection reconstruction remains in [review-quantitative-current-mixing-root.md](review-quantitative-current-mixing-root.md). No additional uninspected primary theorem is needed for the new substitution. The previously adopted adaptive bridge and microscopic gradient used in OA retain their recorded source status.

## 2. The observation space matches exactly

QA1 observes every integer count on \(\mathcal E_S=\mathbb E\setminus E(\Lambda_S)\), including crossing edges. In nearest-neighbor geometry, if an edge is not internal to \(\Lambda_S\), one endpoint has maximum norm at least \(S+1\), and the other has norm at least \(S\). Therefore both endpoints lie outside \(\Lambda_{S-1}\), proving the literal containment

\[
\mathcal E_S\subset O_{S-1}.
\tag{AQ1}
\]

The same far endpoint \(p\notin\Lambda_S\) is eligible for the PM comparison at radius \(S-1\). Projecting IP8 onto \(\mathcal E_S\) gives QA3 with the complete source and observation suprema retained. The intermediate admissible sets depend on the far endpoint and radii, not on the choice of near root. The common \(G(x,p)^{-1}\) factor cancels only inside normalized intermediate weights. Regularity then bounds their variation by \(Ch/m\). This verifies the direct \(C/\sqrt{\log S}\) response without changing an original current into an endpoint-conditioned or surplus-selected law.

## 3. The source tail pays five powers of its inner radius

The old quadratic proof's \(\rho_H(S)\) concerns the complete component of a root in the original single \(\mu_{ab}\) current, with both distinct sources in \(\Lambda_H\). If this component exits \(\Lambda_S\), its path from \(a\) necessarily crosses \(\operatorname{Ann}(2H,S)\). Thus the actual sourced PM outer estimate applies with inner radius \(2H\).

More explicitly, the finite folded witness and its critical first-face limit give

\[
\rho_H(S)
\le \frac C S\left[
H^2+\frac{\sum_{v\in\partial\Lambda_{2H}}
(G(a,v)+G(b,v))}{G(a,b)}\right].
\tag{AQ2}
\]

The surface sum is at most \(CH\). This follows by summing \((1+\|v-a\|)^{-1}\) over each two-dimensional face, uniformly in the center; the same applies to \(b\). The retained critical lower estimate is \(G(a,b)\ge cH^{-2}\). Consequently \(\rho_H(S)\le CH^3/S\).

The quadratic comparison has another coefficient \(g_*(H)^{-1}\), where \(g_*(H)\ge cH^{-2}\). It is not canceled by the outer estimate. The exact resulting budget is

\[
\rho_H(S)/g_*(H)\le CH^5/S.
\tag{AQ3}
\]

The forced connection between \(a\) and \(b\) stays inside the inner source region; the event being bounded is an additional excursion to the much larger outer boundary. No forced source arm is declared rare. At fixed \(S,H\), the source-component first exit is a cylinder event, so the per-face critical passage already justified in PM applies. This argument uses no FK identity, no deleted-domain monotonicity and no assertion of a uniform arm bound on arbitrary finite graphs.

## 4. Reconstructing the quadratic denominator and rate

The peer finite proof was checked beyond its theorem statement. Its retained-color insertion gain fixes the first current and factors the second-current component record. The record avoiding both new sources gets the ratio \(G_{xz}^{\Gamma\setminus T}/G_{xz}^\Gamma\le1\); a record containing only one new source has zero augmented weight and contributes its full loss. The gain is nonnegative even with a bounded test of the retained color.

The exterior strand toggle takes every observed strand and therefore transfers the original first-color exterior count to the second color. It preserves the common labeled-allocation weight, restoring factorial coefficients after summation. Two successive toggles give the ordered double insertion with two errors and the full product of pair-source ratios. The first error sums over the second marker without its hit weight; this is exactly the factor \(|\mathcal A_k|/A_x(k)\le C/g_*(H)\). Treating both errors as if they were normalized probability mixtures would lose this factor and is not done.

For \(U\) of mean one, the signed correction \(2U-U^2\) satisfies \(1-(2U-U^2)=(U-1)^2\). Its replacement error is the variance \(C/L_q\). The positive retained-color gain sums by the rank among separated regular radii. Same-scale markers, including repetitions, are controlled by the two-hit diagram and \(\chi_{4R}\). The ordered-chain mass is \(1+O(1/L_q)\); after normalization the common far-source ratio cancels between every chain weight and its total mass. All nonlocal occupation moments are bounded by finite spin diagrams before taking the limit. Full exterior TV follows from finite count projections, with no exterior-TV limsup inferred from local convergence.

These steps establish the old comparison with the retained \(g_*^{-1}\). Inserting AQ3 yields QA12. Its geometry is \(m\ge6h\), \(H\ge2m\), \(S\ge C H\). The actual critical regular-scale result, valid for each fixed \(\gamma>2\), gives \(L_q\ge c_\gamma\log(H/m)\) when \(H/2\ge m^\gamma\), after fixed-factor thinning.

For any fixed \(0\le\nu<1/10\), choose

\[
\nu<b<a/2<1/10,\qquad 2<\gamma<a/b.
\tag{AQ4}
\]

With \(m=\lceil S^b\rceil\), \(H=\lfloor S^a\rfloor\), and \(h\le S^\nu\), the three errors are \(O(S^{\nu-b})\), \(O(1/\log S)\) and \(O(S^{5a-1})\). The strict exponent gaps absorb all constants and rounding on a sufficiently large tail. This proves the stated \(C_\nu/\log S\) bound, with constants allowed to depend on the gaps. There is no endpoint assertion at \(\nu=1/10\).

## 5. The complete odd source average is unchanged

The full OA proof supplies, before source averaging,

\[
(d_j(P)-1)_+
\le C_\kappa r[\mathfrak m_{2R_j}(s_j)+\eta_j]
+C_\kappa r\binom r2(1+s_j)^2(D-s_j)^{-\kappa}.
\tag{AQ5}
\]

This follows from the exact one-sided relative-multiplicity identity and the root-excluded two-switch bound. Source indices, rather than positions, are removed, so collisions survive correctly. The original odd Taylor probability uses \(H_{N,u}(z)\). Its linear lower term and one-mark pairing bound give

\[
q(r=2k+1)\le (z^2/2)^k/k!,
\tag{AQ6}
\]

uniformly in \(N,u\), and hence the required third source-order moment. Restricting to the far event uses positivity and does not divide by its probability.

The independent unchanged spectator current in the odd-source mixture is appended by a common Markov kernel, so the new single-current TV can be substituted into the actual OA17 modulus. It is not a statement about a single color carrying the whole odd source list. Summing AQ5 under the original \(q\) gives QA18.

For a common buffer \(s\), the weights sum to \((L-1)/L\). Geometric separation gives \(\sum w_jR_j\le CM/L^2\), but the buffer-area contribution is the same for every \(j\) and retains its order-one total weight. This verifies QA19 without importing the proportional-buffer area gain.

The proposed simultaneous choice passes each condition. The gaps

\[
\frac1{256}<\frac1{192},\qquad
2\cdot\frac1{16}-\frac14=-\frac18,\qquad
\frac1{256}-\frac14=-\frac{63}{256}
\tag{AQ7}
\]

give the growing-window condition and both polynomial terms in QA21. Regular annuli between \(D^{1/1024}\) and \(D^{1/256}\) admit \(\gamma=3\), hence \(L\asymp\log D\) after thinning. The construction is not a vacuous one-annulus case. Its bound is uniform in the original Gaussian scale, root and bounded positive tilt because the full odd-law moment estimate is uniform.

## 6. What has been resolved

The previously unquantified exterior-response input in OA24 is now controlled for specified growing windows. The resulting full odd far-source positive deficit tends to zero at inverse-logarithmic rate. Both the original normalizer and the cost of the enlarged common buffer remain explicit.

The comparison is still a far-event subprobability bound; the near-source contribution has its own earlier decomposition. The positive \(1/L_q\) upper-budget term cannot become absolutely integrable merely by choosing different displayed radii, since \(L_q=O(\log D)\). This is a property of the established majorant, not a lower bound on the true deficit. It neither excludes signed cancellation nor supplies it.

The original source-position/sourced-exterior covariance, fixed-power variance primitive, full mixed-probe limit, persistent non-Gaussianity and conformal structure remain open. No mathematical executable, finite-current enumeration or numerical extrapolation was used in this audit. The new estimate was proposed during root–interaction discussion; the independently reconstructed author and reviewer proofs and that collaboration are all retained.
