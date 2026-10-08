# Spatial score concentration review

Date: 2026-10-08. **Verdict: pass after the explicit nonnegative-parameter clarification.** All eighteen numbered equations and their stated interfaces were inspected in the actual [source file](spatial-score-concentration.md), rather than reconstructed from a summary. The reviewed source has SHA-256 `bd217a7780b78477d6349f1fdeb0550b071ea7e52e1098dbba707974d9999253` before its review-status update.

The reviewer was not an author of this source. A separate helper also read the full file and independently checked the finite matrix argument, including the determinant constants. The inherited signed product comparison, row comparison, maximal theorem, complete-law information theorem, and parity lift were read at their actual interfaces; their previously reviewed proofs were not rerun. No numerical scan, canonical edit, navigation change, or commit was made by this review.

## Clarification incorporated

The comparator parameter must obey `s≥0`: the forward cooperative comparison and the nonnegative Neumann series are not assertions for arbitrary negative `s`. The author replaced the condition before (4) by

\[
0\le s<\|P_0\|_{\rm op}^{-1}.
\]

This is now explicit in the actual file. Every application already had `s=|λ|`, so no theorem or constant changed. The added absolute-vector Rayleigh comparison `∥P₀∥op≤r(d)` also correctly makes the uniform Laplace radius explicit. Both edits were inspected. No unresolved mathematical correction remains.

## Finite matrix argument

The labelled endpoint space is valid for arbitrary edge supports. Repeated physical vertices repeat weighted Gram rows; they do not create new bonds. In particular,

\[
(P_sSP_s)_{e\alpha,f\gamma}
=\sqrt{a_ea_f}\sum_g a_g\sum_{\delta=0}^1
G_s(x_e^\alpha,x_g^\delta)
G_s(x_g^{1-\delta},x_f^\gamma).
\]

Each differentiated physical edge occurs once, and the inner sum is precisely its two crossing products. The existing coefficient-one comparison allows all repeated vertices. Ferromagnetic GKS gives the lower derivative bound. The matrix vector field is cooperative on entrywise nonnegative matrices because `S` is a nonnegative permutation. Thus the inherited comparison proof extends without a disjointness assumption.

Let `A=P₀^{1/2}SP₀^{1/2}`. The symmetric resolvent formula uses no inverse of `P₀`, so a kernel is harmless. Since `A≼P₀` and `s≥0`, inverse order followed by congruence proves (5). The trace-square bound follows from ordered nonnegative eigenvalues. It does not require an operator-monotonicity claim for squaring, or a Loewner comparison between `P_s` and `Q_s`.

Direct label expansion gives

\[
\tfrac12\operatorname{Tr}(PSPS)
=\sum_{e,f}a_ea_f
\left[G(e_0,f_0)G(e_1,f_1)+G(e_0,f_1)G(e_1,f_0)\right].
\]

This includes diagonal edge pairs and shared endpoints. Hilbert–Schmidt Cauchy–Schwarz gives the next inequality in (6); entrywise nonnegativity gives `Tr P_s²≤Tr Q_s²`. All factors of two are correct.

For `t=|λ|` and an eigenvalue `p≥0`, the integration is exactly

\[
\frac12\int_0^t(t-s)\frac{p^2}{(1-sp)^2}\,ds
=\frac12[-\log(1-tp)-tp].
\]

The finite critical matrix is entrywise dominated by the full critical compression, so its closed-walk trace coefficients are dominated at every integer power. This proves the regularized-determinant bound and the coefficient `H²/4` in (2). The signed outward tilts remain finite-volume auxiliaries; only bounded fixed-support observables are passed to the actual infinite baseline.

## Spatial estimate

On the physical support, `L` has orthogonal rows with squared row norms `b(x)`. Writing `L=diag(√b)U`, with `UU*=I` after zero rows are removed, identifies the nonzero spectra of `P` and `B`. Equation (8) follows also by expanding the Hilbert–Schmidt sum directly.

The two potential estimates use exactly

\[
(\alpha,p,q)=(1,3/2,3),\qquad (2,6/5,6).
\]

In both cases the outer Hölder shell sum converges because `(3−α)p′>3`. Balancing its bound `FL^{α−3/p}` against the inner bound `ML^α` gives (10), with `L≥1` because `M≤F`. The identity `q(1−αp/3)=p` then permits the inherited maximal bound, which indeed holds for every `p>1`, including `6/5`.

For `H²`, Hölder pairs `b∈ℓ^{3/2}` with its inverse-square potential in `ℓ³`. For `r`, put `f=√b |v|`; then

\[
\|f\|_{6/5}\le\|\sqrt b\|_3\|v\|_2
=\|b\|_{3/2}^{1/2}\|v\|_2.
\]

Duality with the inverse-distance potential proves the operator estimate. Finally `b(x)^{3/2}≤√6∑_{e∋x}a_e^{3/2}`, and summing counts every edge twice. All powers in (11) follow. Direct comparison with the inherited budget gives, for example, `H²≤4𝒬(d)` with its stated `K≥1`; no summability along a row is being imported into dimension three.

## Concentration and complete law

The subgamma parameters are `v=H²/2` and `c=r`. Substitution of the source's `λ=2√t/(H+2r√t)` proves (12). Entropy optimization gives `H√h+rh`; summing `k` independent vacuum Laplace bounds replaces `H` by `√k H` and leaves `r` unchanged. The zero coefficient field is separately handled, and the strict tail event in (12) is correct in that case. The entropy-zero case follows by continuity or equality of the laws.

Finite `𝒬(d)` makes centered truncations Cauchy in `L²`. It also makes the endpoint kernel a positive Hilbert–Schmidt operator; finite compressions converge in Hilbert–Schmidt norm and their trace powers for powers at least two are controlled. Fatou therefore proves the infinite-score local Laplace bound without assuming an enhanced infinite Gibbs law.

The finite-head argument in (15) is sufficient for every exponential parameter. Namely, `𝒬` of the complementary tail tends to zero, hence its `H` and `r` tend to zero. The head is bounded. A larger fixed exponential parameter gives uniform integrability for every truncation beyond that head. Together with convergence in probability this passes exponential moments, polynomially weighted moments, and compact complex-parameter differentiation. The moment-generating function is entire; no globally defined logarithm is inferred.

For admissible alternatives, the inherited information theorem applies to all truncations because each edge takes either its baseline or final admissible value. Its total-variation limit is the canonical endpoint law. Independently, exponential uniform integrability passes the finite densities in `L¹` to `e^{X_d}/E e^{X_d}`, proving their identification in (16). This density is strictly positive and has every real power integrable. Formula (17) correctly uses `R^{1−α}` for the reverse orientation. At order one, `E|X_d|` and `E[R|X_d|]` are finite by (15), so both relative entropies are finite as well.

## Four-replica interface

The parity source is a probability lift on the actual four-Ising product law, with the same full-law relative entropy as its parity marginal. Its source bound and the fixed-profile normalization agree with the cited interface. The four-replica energy difference is exactly the expectation of the sum of four centered scores with coefficients `a_e(u)1_{W_R}`. Equation (14) with `k=4` therefore gives `2H_u√h+r_u h`, proving (18). Independence is required only under the vacuum reference, not under the source lift.

At `u=0`, bounded rates and `|W_R|=O(R³)` give `H_u,r_u=O(R²)`, while the retained critical source estimate gives `h≤6 log R+C`. The energy term is consequently `O(R² log R)`. At cooled parameters, the upper entropy allowance still contains the unknown `L_R(u)`.

The full thermal derivative additionally contains `E[-∂_u log P_R]`, exactly as recorded. Neither this remainder nor the unknown cooled loss is removed by concentration. The review therefore certifies a spatial score and energy-transport theorem, not a positive fourth-amplitude estimate, a thermal exponent, or a solution of the bulk scaling problem.

## Replica-product addendum

Separate audit on 2026-10-08: **equations (14a)–(14d) pass**, after explicitly restoring the real domain `|λ|r(d)<1` immediately before (14c). That correction was inspected in the actual source. This audit covers only the new addendum and revised provenance footer; the eighteen earlier equations were not rechecked.

For each edge, the identity

\[
\prod_{j=1}^k y_j-m^k
=\sum_{j=1}^k\left(\prod_{i<j}y_i\right)m^{k-j}(y_j-m)
\]

is an exact telescoping sum, including negative or zero `m`. Let `𝓕_j` be the sigma-field of the first `j` replicas and let `T_j` be the inner sum in (14b). Given `𝓕_{j−1}`, its coefficient is

\[
c_e^{(j)}=d_e\left(\prod_{i<j}Y_e^{(i)}\right)m_e^{k-j},
\qquad |c_e^{(j)}|\le|d_e|.
\]

The next replica still has the actual baseline law and is independent of `𝓕_{j−1}`. Therefore `E[T_j|𝓕_{j−1}]=0`, and the already proved single-replica score bound applies conditionally. Pad any vanished coefficient by zero on the original endpoint-label space. Its nonnegative kernel is then entrywise bounded by `P(d)`, which controls every closed-walk trace coefficient and the operator norm. No Loewner claim is needed.

Writing

\[
\psi_d(\lambda)=\frac12\sum_{n\ge2}
\frac{|\lambda|^n}{n}\operatorname{Tr}P(d)^n,
\]

one obtains `E[e^{λT_j}|𝓕_{j−1}]≤e^{ψ_d(λ)}` uniformly in the preceding replicas. Since `T_1+⋯+T_{k−1}` is `𝓕_{k−1}`-measurable, integrate the last increment first and iterate. This gives `E e^{λZ}≤e^{kψ_d(λ)}`, precisely (14c). Independence of the increments is neither true in general nor used.

The final subgamma parameters are `v=kH²/2` and `c=r`. The same entropy optimization consequently gives `√k H√h+rh` in (14d), with no factor `k` multiplying the linear term. A finite-support score is bounded, so entropy transport needs no additional integrability assumption. Degenerate zero coefficients and `h=0` are covered by the established limiting conventions.

For `k=4`, multiplying the four bond variables gives exactly `p_{e_-}p_{e_+}` for `p_x=∏_{j=1}^4σ_x^{(j)}`, and its vacuum expectation is `m_e^4`. Thus the result applies to the actual parity-bond score. It does not require FKG of the parity law. The text correctly stops short of identifying this observable with the original fourth-deficit derivative or discarding that derivative's conditional-kernel term.

The revised footer distinguishes the previously certified core from this later addendum and discloses the bulk-bridge proposal and the author's independent reconstruction. That provenance agrees with the audit request; this review supplies the separate check of the resulting actual text. No source edit, canonical edit, numerical scan, or commit was performed by the reviewer.

## Canonical promotion audit

Separate audit on 2026-10-08: **pass**. The complete actual [canonical note](../work/spatial-score-concentration.md) was compared against the complete reviewed [source](spatial-score-concentration.md). The only differences are removal of the historical baseline hash, destination-relative link changes, and the canonical preservation/review footer. Every equation, hypothesis, proof paragraph, and limitation is unchanged, including both parameter-domain clarifications and the replica-product addendum. The rewritten links point to the same established interfaces and the actual review sections. This was a full-file textual comparison, not another proof audit.

The source footer now records both the core and addendum reviews as passed, while retaining the disclosed proposal/reconstruction provenance. This accurately reflects the two separate audits above. The canonical footer's pending comparison status can now be replaced by a link to this audit; that status update is metadata only.

The exact new paragraph under `Review` in [the information theorem](../work/bulk-coupling-information.md#review) was inspected separately. One clarification was requested and then verified in the saved diff: replica entropy transport is now explicitly for **finite-support bond scores** built from sums or products of finitely many replicas. The following sentence assigns the finite-`𝒬` hypothesis specifically to the infinite single-score statements. Thus the pointer neither extends the finite-support product theorem to an unstated infinite-product result nor drops the budget needed for the infinite density and Rényi conclusions. It also preserves the unresolved `𝒮<∞=𝒬` region and the absence of a thermal exponent.

Only this review file was edited during the promotion audit. No source, canonical, navigation, or commit change was made by the reviewer, and no previous mathematical or numerical check was rerun.
