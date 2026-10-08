# Review of the conditional parity information floor

Research date: 2026-10-08. Result: **PASS**, with no mathematical correction requested or unresolved issue. This is a fresh nonparticipating audit of the complete saved [source manuscript](parity-conditional-information-floor.md), including all twenty-one numbered equations and its scope. The reviewed source has SHA-256 `49a59855746c3656b33318b41fd78274010cda2612d5e0e399eab6173ca645f7`.

The reviewer first encountered this proof in the saved manuscript and did not participate in its development. The author's and research lead's prior reconstructions are development checks, not independent evidence for this review. Two additional nonparticipating readers checked the local conditional proof and the source-information/endpoint application separately; both reported no issue. The mathematical reconstruction below is the reviewer's own.

## Accepted input

The [actual-source information theorem](../work/parity-source-information-transfer.md) supplies the original positive source family, its common support and bounded conditional versions, the source Fisher identity, and the two directed entropy disintegrations. Those interfaces were read and matched to the present notation. Their old proofs and verifiers were not rerun or counted as new results.

The [local-score theorem](../work/parity-local-score.md#local-parity-score-and-information-loss) supplies only the stated vacuum upper comparison. Its bound is indeed \(C_H\tanh(\beta_c/2)^{-6}\|d\|_2^2\) in the positive coupling range used here. The [original thermal-collar theorem](../work/fourth-monotone-response.md) supplies the fixed \(P,\eta,\Omega,W_R\), the original four independent source sums and normalization, and the exact capped staircase. The new volume lower bound and its consequence for that staircase were checked directly below.

## Local conditional proof

Equation (1) defines a bounded random variable for every finitely supported field:

\[
|B_d|\le4\|d\|_1.
\]

Consequently all conditional variances and the conditional total-variance formula are legitimate without an integrability assumption on an infinite physical score. Signed \(d_e\) and signed background couplings cause no difficulty in this local part; only the absolute coupling bound is used.

For a supported edge \(e=xy\), the closed neighborhoods both contain \(x,y\), so their union has at most \(7+7-2=12\) vertices. Every conflicting edge meets that union. Summing physical degrees gives at most 72 such edges, including \(e\) itself. Thus conflict degree at most 71, greedy coloring with 72 colors, and the weighted pigeonhole argument prove (3). This selection excludes every physical edge between different selected blocks, not merely supported edges of \(d\).

The conditioning in the manuscript is sufficient. Given all raw exterior spins, the four-replica DLR distribution on the finite set \(\Lambda\) factors over the selected two-vertex blocks. The complete parity field adds only the two parity constraints within each block: its exterior part is already determined by the conditioned raw spins. Restricting a product law to these separate finite constraints preserves the block factorization. This argument makes no Markov assumption about the parity marginal and works directly with the infinite-volume DLR kernel. DLR exceptional configurations remain null under the subsequent conditional total-variance argument.

Equation (4) parametrizes every state of a fixed block parity fiber exactly once by six independent signs under its uniform reference measure. There are 64 such states. A two-vertex block in a simple degree-six graph has at most \(6+6-1=11\) incident physical edges, including the one internal edge. Four replicas therefore give

\[
|h_e|\le44\beta_c,
\qquad
\frac{e^{h_e}}{\mathbb E_{\lambda_e}e^{h_e}}
\ge e^{-88\beta_c},
\]

which proves (5), uniformly in the fixed exterior spins and both parity values.

For (6), the internal edge contributes precisely the four displayed mixed characters. Every other edge incident to the block contributes a function of \(a\) alone or of \(b\) alone after exterior conditioning. Simplicity of the physical graph rules out an additional internal edge with another coefficient. The four internal Walsh characters are distinct, centered, orthonormal, and each has a nontrivial factor in both groups of bits. Hence each is orthogonal to every boundary-only function, irrespective of its coefficient or sign. Their squared coefficients sum to

\[
d_e^2+d_e^2+d_e^2+(p_xp_y d_e)^2=4d_e^2.
\]

This proves (7); boundary cancellation is excluded under the uniform fiber measure before the density comparison is applied.

The variational formula for variance correctly transfers the lower bound through \(q_e\ge e^{-88\beta_c}\lambda_e\). Conditional independence then permits addition of block variances in (8). The constant is exactly

\[
4e^{-88\beta_c}/72=e^{-88\beta_c}/18=c_*.
\]

Finally \(\mathscr P\subset\mathscr G\), so conditional total variance yields (2) almost surely under \(\pi_J\). No finite-volume limit of conditionals given the complete parity field is used. The same lower bound survives any absolutely continuous parity reweighting because it is an almost-sure inequality for the conditional variance itself.

## Parameter and source passage

Equations (9)–(11) retain the accepted original source family and its matching vacuum conditional kernel. The perturbation support remains finite, and the positive physical coupling range is exactly the range of the accepted source theorem. The lift does not alter the conditional raw-spin law on a parity fiber.

The simultaneous statement (12) is justified. Finite bounded tilts give \(\pi_u\sim\pi_0\), while the conditional exponential-moment formula gives a common continuous version of \(U_u(p)\). Apply (2) at rational parameters, transfer the exceptional sets to \(\pi_0\), remove their countable union, and extend the lower inequality by continuity. Every endpoint source law is absolutely continuous with respect to this reference, so the same full set serves all the source expectations on the fixed path. No simultaneous intersection over source-dependent exceptional sets is needed.

The accepted source score identity gives (13) directly from (12). The source-dependent score term cancels because it is parity measurable; no sign or upper estimate for that term is introduced. The imported vacuum upper comparison is used only in its positive-coupling range and is not promoted to a source-weighted upper bound.

## Entropy and reconstruction

For the conditional log normalizer \(A_p\), direct differentiation gives \(A_p''(u)=U_u(p)\). The two conditional divergences are

\[
\begin{aligned}
D(K_t\Vert K_s)
&=(t-s)A_p'(t)-A_p(t)+A_p(s)
=\int_s^t(u-s)U_u(p)\,du,\\
D(K_s\Vert K_t)
&=A_p(t)-A_p(s)-(t-s)A_p'(s)
=\int_s^t(t-u)U_u(p)\,du.
\end{aligned}
\]

Both weights are correct. Their integrals equal \((t-s)^2/2\). Boundedness of \(B_d\) makes these conditional divergences finite and permits integration against the indicated endpoint source laws.

The forward source gap in (14) averages under \(\mu_t^{\rm src}\); the reverse source gap averages under \(\mu_s^{\rm src}\). In contrast, both reconstruction divergences in (15) average under \(\mu_t^{\rm src}\), since both reconstructed and actual measures have that same parity marginal. Thus the distinction between the reverse source gap and reverse reconstruction divergence is preserved. The lower coefficient \(c_*/2\) in all four inequalities is correct, and the accepted common-support input makes the source entropy differences finite differences rather than an undefined subtraction.

For (16), the conditional exponential-family formula gives the affinity exactly as

\[
\exp\!\left[A_p((s+t)/2)-\frac{A_p(s)+A_p(t)}2\right].
\]

Convexity of \(A_p(u)-c_*\|d\|_2^2u^2/2\) bounds the exponent above by \(-c_*(t-s)^2\|d\|_2^2/8\). Both sign and coefficient are correct.

The conditional kernels are supported on their prescribed parity fibers, and the two reconstruction measures share the same parity marginal. Their affinity therefore disintegrates as the exact conditional average used in (17). The inequality

\[
\|P-Q\|_{\rm TV}=1-\int\min(dP,dQ)
\ge1-\operatorname{Aff}(P,Q)
\]

has the manuscript's total-variation convention and no missing factor. This supplies the total-variation lower bound independently of the KL lower bound. It also proves the stated necessary condition \((t_R-s_R)\|d^{(R)}\|_2\to0\) for vanishing error through these baseline kernels; no sufficiency is asserted.

## Original endpoint

The original collar \(\Omega\) is bounded, nonempty, and open. A fixed positive-side cube contained in it contains order \(R^3\) midpoints of edges of any chosen orientation after dilation by \(R\): these midpoints form a translate of the unit cubic lattice. This proves the lower bound in (18). The existing upper bound concerns the same \(W_R\). No collar thickening or window substitution occurs.

Equation (19) is exactly the original staircase, including its cap \(n_R\le\lfloor R\rfloor\). For sufficiently large \(R\) its nonempty index set gives

\[
\frac{\beta_c}{2R}\le s_R\le\frac{\beta_c}{2}.
\]

Thus the original continuous interval \(J_\theta=\beta_c-\theta s_R\mathbf1_{W_R}\) lies in (9), and (20) follows with its stated constant:

\[
s_R^2|W_R|\ge\frac{\beta_c^2c_\Omega}{4}R=a_\Omega R.
\]

Applying (14)–(17) with normalized endpoints \(0,1\) proves every assertion in (21). In particular \(c_*a_\Omega/2=4\kappa_\Omega\), while the affinity exponent has coefficient \(c_*a_\Omega/8=\kappa_\Omega\). The total-variation deficit from one is bounded by \(e^{-\kappa_\Omega R}\).

The Fisher-coordinate distinction is also correct. Since physical cooling is \(s=\theta s_R\), normalized-coordinate Fisher information is \(s_R^2\) times physical-coordinate Fisher information. The respective lower bounds are \(c_*s_R^2|W_R|\ge c_*a_\Omega R\) and \(c_*|W_R|\ge c_*c_\Omega R^3\). The quoted weak initial interval has squared change norm \(O(\varepsilon^2R^{-1})\); this vanishing lower estimate is consistent with its previously accepted vanishing-error upper estimate. It is not substituted for the prescribed endpoint.

## Scope and disposition

All numbered equations (1)–(21), the intervening derivations, and the final qualifications pass. The new conclusion concerns the actual original positive source lift reconstructed through a mismatched physical vacuum conditional kernel, especially the fixed critical \(K_0\). It does not exclude a different parameter-adapting reconstruction kernel, imply a useful sign for another response remainder, strengthen the full thermal-response estimate, or establish a continuum fourth-amplitude or non-Gaussianity result. The uniform conditional floor requires no source density-ceiling estimate.

No concrete mathematical issue was found during this audit, so no source correction was requested. Only this new review was written. No source manuscript, canonical theorem, navigation file, old verifier, numerical scan, or commit was changed or run.

## Canonical correspondence and pointer audit

Research date: 2026-10-08. Result: **PASS**, with no transfer correction requested. This append records a separate nonauthor audit of the frozen promotion after the mathematical review above. The complete saved source and canonical manuscript were read. Their actual-file difference, every equation label, the relative link targets, the source footer, and the exact two existing-file pointer diffs were inspected. The old mathematical proofs were not rerun.

The original cleaned review is retained as the first 11,152 bytes of this file, with SHA-256 `4a18ec0de273c0510f2397f3931f4102ebab2ceac74a4c863a77bb05deaf9950`. The audited promotion files matched the supplied frozen hashes:

| File | SHA-256 |
| --- | --- |
| [Canonical theorem](../work/parity-conditional-information-floor.md) | `c889acce0ac052cfccb06d09d1ca52eaa5bb099cab4a22f3ab645d491a9cdadf` |
| [Complete source](parity-conditional-information-floor.md) | `44da412816873ce88b3dc1bbf0bb0dcd0cf31feb7c648ed5736da959d2bc20b6` |
| [Actual-source information theorem](../work/parity-source-information-transfer.md) | `dd1423e0d2361345836432f3cfc33bdcbd889bd60463917c63e82a0ac7abc036` |
| [Local-score theorem](../work/parity-local-score.md) | `54690afd5993de520a3f426b72c6dfc41f6439c411042baf45705da6d3c9de66` |

The source-to-canonical difference contains six interface-link adjustments for the different directories, the corresponding relative adjustment of the completed-review link, and the final source/canonical metadata paragraph. All mathematical statements, hypotheses, proof steps, constants, source laws, endpoint weights, and scope qualifications agree. Each file has exactly the ordered labels (1)–(21), once each. The complete conditional-block proof, parameter version argument, two source entropy directions, two reconstruction directions, affinity calculation, original capped staircase, and both Fisher coordinates are retained.

The six interface links resolve to the existing source-family, source-Fisher, source-entropy, local-parity-score, fixed-geometry, and deterministic-weakening headings. The source's completed-review link resolves to this review, and its canonical backlink resolves to the new work file. The canonical complete-source and review links resolve back to the correct message files. Its final paragraph marked the correspondence audit as pending at the supplied freeze; this append supplies that audit. Provenance continues to distinguish development reconstructions from the completed nonparticipating mathematical review.

The scoped comparison against `HEAD` contains exactly one added paragraph and its separating blank line in each of the two existing work files. It contains no deletion, alteration of an old proof line, changed equation label, or other addition in those files.

* The [source-information pointer](../work/parity-source-information-transfer.md#weak-initial-segment-of-the-original-cooling) correctly identifies reconstruction through the fixed critical \(K_0\) at the unchanged original staircase endpoint. It retains total-variation error at least \(1-e^{-\kappa R}\), both directed reconstruction KL divergences at least \(cR\), the necessary vanishing of the actual coupling difference in \(\ell^2\), and the express exclusion of an adaptive-kernel impossibility claim. On the finite linear path, the actual difference is \((t-s)d\), so this formulation of the necessary condition is exact. Its new link resolves to the canonical `original-cooling-staircase` heading.
* The [local-score pointer](../work/parity-local-score.md#local-parity-score-and-information-loss) correctly states the almost-sure lower floor, its constant, finite-support requirement, and absolute coupling bound. Its use of the centered \(T_d\) is legitimate because \(T_d=B_d-4\sum_ed_em_e\), so its conditional variance equals that of \(B_d\). The matching vacuum \(\ell^2\) order remains restricted to the positive-coupling regime of the existing upper bound, and the source-averaging statement retains the original source law. Its new link resolves to the canonical `conditional-variance-theorem` heading.

A separate nonparticipating reader also checked these exact two diffs, the centered-score identification, their scope, and both target headings, and reported no issue. This supports the transfer audit without reopening any old proof.

The promotion preserves the original source normalization, original window, original staircase, and the restriction to mismatched physical vacuum kernels. It introduces no stronger conditional-variance upper bound, adaptive reconstruction obstruction, new thermal-response claim, or continuum non-Gaussianity conclusion. No source, canonical file, pointer, shared-navigation file, verifier, or commit was edited by this reviewer. Only this appendix was added to the owned review.

## Final metadata confirmation

Research date: 2026-10-08. **PASS unchanged.** The final canonical file has SHA-256 `aa870c48f6106aff6457f45bbb29dd811cce6067cb9952de47273c22f349e385`. Its sole update replaces the pending correspondence sentence with the completed [nonauthor correspondence and two-pointer audit](#canonical-correspondence-and-pointer-audit) reference. Actual-file reversal of that exact sentence recovers the previously audited canonical hash `c889acce0ac052cfccb06d09d1ca52eaa5bb099cab4a22f3ab645d491a9cdadf`. The relative link resolves to the existing review heading and accurately states the completed audit's scope.

The unchanged proof was not reread or rerun. This confirmation is appended after the complete 16,028-byte review prefix, whose SHA-256 remains `c43350442f721588ee16d2d06cccbb5060d78c71a97622b82224309e31ba36af`. No file outside this review was edited.
