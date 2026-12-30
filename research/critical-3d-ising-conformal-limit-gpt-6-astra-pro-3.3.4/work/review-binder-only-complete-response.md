# Limited independent review of the Binder-only complete-response combination

2026-10-08 UTC. Ising 3.3.4, batch 13. Reviewer: cumulants13.

**Verdict: PASS for BF1–BF8 as a non-author review of the new combination. BF9 passes a transcription and interface check only: I authored its OP14 input, so this section is not a new non-author certificate for OP.** I read the complete BF manuscript and independently checked the strength interval, uniform threshold, error absorption, source and sequence identities, and the consequences for arbitrary admissible strength schedules. No mandatory mathematical correction was found.

The original full non-Gaussian conformal-limit problem remains unresolved. This is an upper reduction using a polynomial Binder floor, not a construction of a positive limiting Binder amplitude.

## RBF1. Exact reviewed version and input roles

The reviewed [binder-only-complete-response.md](binder-only-complete-response.md) is **6349 bytes / 118 LF**, SHA256 **9103930ff23a9fc788181f2eb9ac0010847c1e178852c2c6b4865e08ef4c18c8**, Git blob **518fd0570219a6a1d20a038e5f8640b6fea24b5f**. Author: root. Reading: complete BF1–BF9 and every paragraph. Its frozen candidate header is preserved.

The new combination uses the following exact local inputs; none is represented as present at the inherited remote checkpoint.

| Input | Bytes / LF | SHA256 | Git blob | Role and actual reading |
|---|---:|---|---|---|
| [SW](posterior-strength-window.md) | 5536 / 115 | ce37c22feb4795bd2419aa3658840edd1794ab76a3e2c1ceb71d3e03ec867961 | 278f3231b5b41bd3b34e7c5e42bc3bf0f35d62b7 | Complete theorem already independently reviewed by this reviewer in RCP11; unchanged bytes rechecked |
| [Native main](native-capacity-progress.md) | 29024 / 472 | 306072772d18f76b849ea638c6fec377a5c3643139054d2ddc7d38d9afdb86bd | 84a716901fed75343f73772d5a6297ea49f769b0 | Read lines 1–95 and 278–472 for the actual PC1 floor, full source, SQ sequence, and moment-limit scope; not a fresh complete native proof audit |
| [Root's native review](review-native-capacity-progress.md) | 14552 / 143 | 89f3160cd0c20e106265946006c61698b69e0dbb6ae409a3df5881d98a983b91 | 604dddbf90598adc924a10432563b40395985c37 | Complete review read; its native PC1–PC30 PASS is the explicit prior certificate used here |
| [OP v2](fixed-odd-positive-source-audit.md) | 31717 / 394 | bff3395a9092b6df6f73ed7cc7a3d7d62de184e78d68b655004f59ecfb8b29e5 | e5e536b6dbc6c1cd04536f0403010415a3d68a77 | Own authored work; OP3–OP4 and OP14 interface freshly reread, with no independent-authority claim |

The native main's PC labels are different from those in full-posterior-cubic-reduction.md. Here only the former's same-SQ floor is an additional premise. Root's complete native review and its independent finite checker belong to root's reading and verification record; reading that review does not make those source-paper reads or that checker execution my own. No second native review, if added later, is needed for the present limited certificate or silently counted in its evidence.

The retained peer checkpoint for the upstream source package is commit [3e02da8521761cc4eb9cde1e75f6026c16565fb2](https://github.com/TheorySwampland/ising-model/commit/3e02da8521761cc4eb9cde1e75f6026c16565fb2), tree 45fb2888826361d9261de65d627c3f58cff23fbf. The earlier [PC/PT/SW review](review-full-posterior-cubic-reduction.md), 28215 bytes / 343 LF, SHA256 058d654aa48397adaf4ccfc34defd05fafd918326f4bccec12993e1eda9dac60, blob 88beb4be7d8b9c5f1abe3353592ec1540d60ae17, remains frozen.

## RBF2. Source, state, observations and sequence match exactly

BF1 and SW use the full positive Gaussian source \(w_R(x)=e^{-|x|_2^2/(2R^2)}\), the same critical free zero-field state, \(X_R=\sum_xw_R(x)\sigma_x\), \(\lambda_R=(Gw_R)(0)\), and \(V_R=EX_R^2\). Native §6 uses the identical definitions with the scale variable named \(N\), then explicitly chooses the already retained SB/SQ integer radii. Thus replacing its symbol \(N\) by \(R\) is a notation change, not a new source, a box truncation, or a scale-selector intersection.

The native quantity \(\chi_R=\sum_{|x|_\infty\le R}G(x)\) is an auxiliary susceptibility used to express its lower bound. Its appearance in BF7 does not replace the Gaussian source variance or observation precision by a compact-box source. The adopted comparison \(\lambda_R\asymp\chi_R\) and lower bound \(\chi_R\ge cR^{3/2}\) apply on those same retained radii.

The observation parameters remain \(s_i=\alpha w_R(i)/\lambda_R\), \(\pi_i=s_i/(1+s_i)\). Gaussian data include every coordinate; erasure data include every flag. The benchmark \(q_G\) uses the full closed Gaussian linear span, whereas \(Q_{1,E}\) allows mask-dependent coefficients on the revealed spins. These exactly match the two SW gains. BF does not identify the benchmarks or the two posterior laws.

Accordingly the two certified inputs apply to the same deterministic value of
\[
\delta_R=-\kappa_4(X_R)/(2V_R^2)
\]
at every sufficiently large retained radius. Their source and strength parameters are compatible without a new limit theorem.

## RBF3. Nonempty interval and one uniform scale threshold

Write \(L=1+\log R\), and denote the proposed lower and upper endpoints by
\[
\ell_R=\sqrt L\,R^{-2/3},\qquad u_R=R^{-1/6}/L.
\]
Their ratio is
\[
\frac{\ell_R}{u_R}=L^{3/2}R^{-1/2}\longrightarrow0.
\]
Both endpoints are positive, so \([\ell_R,u_R]\) is nonempty on a fixed eventual tail. This elementary eventual assertion holds for all sufficiently large real \(R\), hence also for the unchanged retained integer radii.

For the constant \(a>0\) in SW, the ratio of the upper endpoint to the SW endpoint is
\[
\frac{u_R}{a/(3\sqrt L)}
=\frac3aR^{-1/6}L^{-1/2}\longrightarrow0.
\]
Therefore every \(\alpha\) in the whole BF interval lies in the SW window at one fixed threshold. The maximum of this threshold, the interval-nonemptiness threshold, and the two input-theorem thresholds is a single \(R_0\). It depends only on their fixed constants, not on \(\alpha\), on a later chosen schedule, or on the unknown numerical value of \(\delta_R\).

The endpoints are included: SW was already checked at its own non-strict endpoint, and the absorption inequalities below remain valid at either BF endpoint. No parameter-dependent deletion of selected radii is needed.

## RBF4. Uniform absorption of both posterior errors

The adopted native lower bound gives
\[
\delta_R\ge c\chi_R^{1/3}/R\ge c_0R^{-1/2}
\quad\Longrightarrow\quad
R^{-1/3}\le c_0^{-2/3}\delta_R^{2/3}.
\]
The two BF endpoints control the two SW errors separately:
\[
\alpha\le u_R\quad\Longrightarrow\quad
\alpha^2L^2\le R^{-1/3},
\]
\[
\alpha\ge\ell_R\quad\Longrightarrow\quad
\frac{\sqrt L}{\alpha R}\le R^{-1/3}.
\]
Consequently the Gaussian SW inequality is bounded by
\(C_{\rm SW}(1+c_0^{-2/3})\delta_R^{2/3}\), and the erasure inequality by
\(C_{\rm SW}(1+2c_0^{-2/3})\delta_R^{2/3}\). This supplies one common constant for BF4 and shows explicitly why it is independent of the defect and of the point chosen in the interval.

Projection nesting supplies the nonnegative sides. No lower bound for either nonlinear gain has been used. The proof does not improve the native floor to a positive constant: \(c_0R^{-1/2}\) still tends to zero.

## RBF5. The stated schedule and quantifier consequences

The deterministic choice \(\alpha_R^*=R^{-1/3}L^{-1/2}\) satisfies
\[
\frac{\alpha_R^*}{\ell_R}=R^{1/3}/L\longrightarrow\infty,
\qquad
\frac{u_R}{\alpha_R^*}=R^{1/6}/\sqrt L\longrightarrow\infty.
\]
It therefore lies in BF3 eventually without any use of a measured or unknown Binder defect. At this choice both SW errors are \(LR^{-2/3}\), and
\[
\frac{LR^{-2/3}}{\delta_R^{2/3}}
\le c_0^{-2/3}LR^{-1/3}\longrightarrow0.
\]
Thus the manuscript's stronger little-o observation is correct, although not needed for its uniform interval theorem.

For any schedule of parameter values \(\alpha_R\in[\ell_R,u_R]\) on the retained tail, set
\[
A_R^G=\Delta_G/(\alpha_R^3V_R),\qquad
A_R^E=\Delta_E/(\alpha_R^3V_R).
\]
The same inequality \(0\le A_R^{G,E}\le C\delta_R^{2/3}\) holds pointwise along the schedule. Consequently:

- If \(\delta_R\to0\) on these radii, both normalized gains tend to zero.
- If one normalized gain is at least a fixed \(g>0\) at every sufficiently large retained radius, then \(\delta_R\ge(g/C)^{3/2}\) at those radii.
- If its limsup is positive, the conclusion is a positive Binder limsup, obtained along the same witnessing subsequence; it is not a Binder liminf conclusion.

The gain in the premise of BF8 is the normalized gain, as specified in its paragraph, rather than the unnormalized difference \(\Delta\). These are statements about the family of experiments indexed by their prescribed strength; they introduce no observation-dependent adaptive channel.

No converse from a positive Binder defect to a positive gain is established by BF1–BF8. Any separately proved Gaussian lower-response estimate is a distinct additional input and is outside this review's frozen scope.

## RBF6. No additional volume or current-event limit

The native input fixes \(R\) and takes genuine free outer boxes for the full Gaussian source restricted only to that outer box. Its final passage is convergence of second and fourth source moments. Its outer-box threshold is allowed to depend on \(R\). The result used in BF7 is already an infinite-state scalar inequality on the retained radii.

The SW input separately completes the source, free-volume and countable-observation passages at each fixed \(R,\alpha\), as checked in RCP10–RCP11. BF applies these two already established infinite-state inequalities algebraically. It neither takes an infinite current-component event limit nor requires the two proofs' finite boxes to satisfy a new simultaneous scale-volume estimate. Uniformity over \(\alpha\) follows from the final input inequalities and the deterministic endpoint bounds.

The bounds remain selected-scale conclusions. BF's argument cannot be applied to a separately chosen Gaussianizing sequence unless those radii already satisfy the adopted SQ premises.

## RBF7. BF9: own-result transcription and interface check

This section is deliberately not a non-author proof review of OP. In OP3–OP4, my \(\mathcal D_m\) is the averaged complete mask-adaptive raw-polynomial gain
\[
\mathcal D_m
=\mathcal Q_{\le2m-1}-\mathcal Q_{\le1}
\]
in the same original erasure experiment. OP14 bounds it by
\[
\frac{\mathcal D_m}{\alpha^3V_R}
\le C_{m,\gamma}(\delta_R^\gamma+R^{-1}),
\qquad m\ge2,\quad 0<\gamma<2/3,
\]
with \(m,\gamma\) fixed and all sufficiently small positive strengths. BF9 transcribes this class and normalization correctly.

The native floor implies \(R^{-1}\le c_0^{-2}\delta_R^2\). Also \(0\le\delta_R\le1\): nonnegativity comes from the retained fourth-current identity, and \(EX_R^4\ge V_R^2\) gives
\[
\delta_R=\frac{3V_R^2-EX_R^4}{2V_R^2}\le1.
\]
The native floor makes it strictly positive on the retained tail. Therefore \(\delta_R^2\le\delta_R^\gamma\) in the displayed \(\gamma\) range, proving the stated absorption. No small-strength lower endpoint is introduced. The inherited all-small-strength range and any fixed-\(m,\gamma\) thresholds stay exactly as in OP14.

The previously adopted cubic and quintic inputs have exponent \(2/3\), and the same absorption preserves it. For higher fixed degrees, BF9 does not claim \(\gamma=2/3\), uniformity in degree, or an infinite-degree summation. Its higher pure-Ursell-sign input is inherited only in this OP branch and is unnecessary for BF4.

The new combination and the statement transfer in BF9 are correct. Independent certification of OP's authored derivations belongs to the coordinator's separate review; it is not supplied by this section.

## RBF8. Reproducibility and final scope

The companion cumulants13-binder-only-review-sources.json records actual bytes, SHA256 and Git blobs, the exact read depths, the retained checkpoint, the adopted native certificate, and the author's/non-author's roles. Its finite native source/checker provenance is inherited from root's native review and is not recast as a fresh execution or full primary-paper reading by this reviewer.

No frozen manuscript, earlier review, or other unit was changed. The present verification is an analytic proof of the parameter combination plus version checks; numerical tests are neither needed nor used for the uniform interval or limiting statements.

BF1–BF8 therefore pass as complete-response upper bounds controlled by the Binder defect alone within BF3. BF9 has the stated correct interface with the authored fixed-degree result. The missing positive-amplitude premise, full-mesh scaling-limit construction, pure-power normalization, OS properties and complete Möbius covariance remain outside this certificate.
