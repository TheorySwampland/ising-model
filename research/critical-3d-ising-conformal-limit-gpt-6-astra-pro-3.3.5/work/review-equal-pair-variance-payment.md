# Development 39: complete independent nonauthor review

2026-10-09 UTC. Unit: Ising 3.3.5. Reviewer: `/root/root_pair_review35`. Authors of the reviewed manuscript: `/root` and `/root/complex_strip_author`.

**Verdict: PASS for the exact frozen package and its stated finite and conditional scope. No mandatory mathematical correction was identified.** I have read and independently hand-reviewed the entire main manuscript, every EQ1–EQ18, all unnumbered definitions and proofs, the full source record, and the full freeze record. This is a new complete nonauthor review of development 39. It supplies no additional vote for development 37 or the separately reviewed batch32 endpoint corollaries. The original three-dimensional critical non-Gaussian conformal full scaling-limit problem remains **OPEN**.

Source provenance: [batch32 source record](../input/batch32-source.json) is the parent's specified future canonical aggregate location for this review's complete source record. The exact standalone scratch record is `batch39-independent-review-source.json`; this review does not create or publish the future aggregate.

## 1. Exact frozen object and independence

All three identities below were independently recomputed from the local bytes and agree with the parent's frozen assignment. Each file has zero CR bytes and no unexpected C0 control bytes. The two JSON files parse as JSON. Byte verification is provenance work, not mathematical verification.

| Frozen file | Bytes | LF | SHA256 | Git blob SHA1 |
| --- | ---: | ---: | --- | --- |
| `batch39-equal-pair-variance-payment.md` | 17182 | 281 | `06a90682aafb95db4a3fbd7c1f448e8d3acfc353d5e5a750468f94e9a80fcd66` | `837ba1e2e6c23d1136bec81ee4c7814d22f1f6f0` |
| `batch39-equal-pair-variance-payment.source.json` | 15440 | 221 | `765a62ce8c1f90f99e3e4b0c169e9fe65f195d2a6a8b5db3109549362c99e313` | `850a8eed155193b7eedf57306844804fdc0a13c8` |
| `batch39-equal-pair-variance-payment.freeze.json` | 3634 | 61 | `7a9c0e81970efe8dab9490301ffea865416cd4e5f00333d635552677d926a020` | `04fe035342cf1d19b5c666eb44b6218078de96c0` |

The actual full reading ranges are main LF 1–281, source LF 1–221, and freeze LF 1–61, all displayed without truncation. The verdict binds this complete body, including its final EQ18 section and all scope statements, rather than an earlier candidate or a list of selected formulas.

I did not contribute to the development-39 author manuscript or its author-side derivation. The source record identifies `two_spin_variance_check39` as an author-side partial checker whose candidate checks excluded the final EQ18 section and the final complete manuscript/source pair. Those checks provide zero independent votes here. The rejected followup to an older thread produced no check. I read those provenance descriptions in the frozen source; I did not treat the descriptions as independent verification of their underlying history or as substitutes for my proof review. No separate child-check file is represented as having been read.

## 2. EQ1–EQ4: original coupled law, source and normalization

The prior is exactly the zero-field two-spin Ising law with coupling \(J=\operatorname{arctanh}\theta\): \(e^{J\sigma_1\sigma_2}/(4\cosh J)=(1+\theta\sigma_1\sigma_2)/4\). Both physical spins have fair marginals and correlation \(\theta\). With the manuscript's equal source, \(F_1=F_2=1+\theta=\lambda\), \(V=E(\sigma_1+\sigma_2)^2=2\lambda\), and the prescribed \(q=1/\lambda\) gives \(q_iF_i=w_i=1\). The covariance of the scaled spin variables \(s_i=\sqrt q\,\sigma_i\) is \(q\begin{pmatrix}1&\theta\\\theta&1\end{pmatrix}\), so its eigenvalues are exactly the two displayed values and \(\rho=1\).

The plus/minus axis description has probabilities \((1+\theta)/2\) and \((1-\theta)/2\), with the two signs on each axis equally likely. It is used only to describe this same prior. EQ2 still observes both original physical coordinates with independent Gaussian noises and the original coupled spin law. The Gaussian likelihood contributes \(\exp\{\sum_i h_i\sigma_i-tq\}\); the penalty is spin independent and the true posterior normalizer is retained. The fields are consequently \(tq\sigma_i+\sqrt{tq}Z_i\), and they are not independent centered random fields under the actual experiment.

The zero-field fourth-cumulant calculations keep repeated occurrences. For four copies of the first spin, the fourth moment and three pairings give \(1-3=-2\). For three copies of the first and one of the second, they give \(\theta-3\theta=-2\theta\). For two of each, they give \(1-1-2\theta^2=-2\theta^2\). Linearity in the single source occurrence gives the four stated \(K\) entries. The ordered-triple counts are \(1,3,3,1\), hence

\[
\mathcal T(0)=q^3\{8\lambda^2+24\theta^2\lambda^2\}
=8q^3\lambda^2(1+3\theta^2),\qquad
J_3=\frac{2(1+3\theta^2)}{3\lambda^2}>0.
\]

This checks every normalization in EQ1–EQ4. The later unnumbered lower bound is also exact:
\(J_3-1/2=(3\theta-1)^2/[6(1+\theta)^2]\ge0\). It belongs to this standalone calibration; it is not a lower bound for the arbitrary-full-source corollary.

## 3. EQ5–EQ9: signed-field conditional algebra and the scalar payment

For a fixed value \(s\) of \(\sigma_1\), the conditional mean of \(\sigma_2\) is \(\tanh(h_2+Js)\). Taking its half-sum and half-difference yields exactly the displayed \(\alpha\) and \(\beta\). The denominator \(D=1-\theta^2y^2\) is positive at all finite real fields. For fixed \(0<\theta<1\), one has \(0<\beta\le\theta\); allowing \(\beta=0\) only closes the field-boundary range. The sign of \(\alpha\) follows the sign of \(y\), and none of the later inequalities assumes a positive sign.

Direct differentiation gives \(\partial_{h_2}\beta=-2\alpha\beta\). For the second relation in EQ6, the two factors are

\[
1-\beta/\theta=\frac{(1-\theta^2)y^2}{D},\qquad
1-\theta\beta=\frac{1-\theta^2}{D}.
\]

Their product is \(\alpha^2\), and the second factor is at most one because \(\beta\ge0\). Thus the bound used later is valid on the whole signed-field range.

Marginalizing the second spin gives \(m=\tanh(h_1+\operatorname{arctanh}(\theta\tanh h_2))\), so \(\partial_{h_1}m=v_1\) and \(\partial_{h_2}m=\beta v_1\). Since \(E_hX=\alpha+cm\), two first-coordinate derivatives give \(-2cmv_1\). Differentiating this once more in the first coordinate gives \(2cv_1(3m^2-1)\). Differentiating it in the second coordinate gives

\[
4\alpha\beta mv_1+2c\beta v_1(3m^2-1).
\]

This is EQ7, including its mixed coefficient derivative. The three field derivatives correspond to the three ordered physical occurrences following the one source occurrence; no extra channel is introduced by repetition.

I checked both pieces of EQ8. For \(0\le x\le1/3\), its nonnegative expression is \(\sqrt{1-x}(1-2x)\le1\). For \(1/3\le x\le1\), the square complement expands to \(16x^3-24x^2+9x=x(4x-3)^2\ge0\), and the expression being squared is nonnegative. Thus there is no sign gap in passing back from the squared inequality.

Set \(x=m^2\). Since \(c=1+\beta\ge1\), Young's inequality gives

\[
\sqrt{v_1}\,|c(3m^2-1)+2\alpha m|
\le c\sqrt{1-x}(|3x-1|+x)+\frac{\alpha^2}{c}\sqrt{1-x}
\le c+\frac{\alpha^2}{c}.
\]

For EQ9, the middle comparison follows from \(\beta/[\theta(1+\beta)]\le1\), itself implied by \(\beta\le\theta\). Consequently

\[
\beta\Bigl(c+\frac{\alpha^2}{c}\Bigr)
\le\beta+\beta^2+\theta-\beta
=\theta+\beta^2\le\theta(1+\theta).
\]

The only denominators used here are the fixed positive \(\theta\), positive \(D\), and \(c\ge1\). There is no division by \(v_1\), by a posterior covariance, or by \(\beta\). At the field-boundary value \(\beta=0\) with fixed coupling, EQ6 gives \(\alpha^2=1\), and the mixed formula in EQ7 vanishes directly. This continuity check does not extend the theorem to either coupling endpoint.

## 4. EQ10: the entire tensor and its variance weight

EQ8 implies \(\sqrt{v_1}|3m^2-1|\le1\). Since \(c\le\lambda\), the pure derivative is bounded by \(2\lambda\sqrt{v_1}\). The preceding calculation bounds the mixed derivative by \(2\theta\lambda\sqrt{v_1}\). Exchanging the two physical coordinates gives the other two bounds with \(v_2\). This exchange is legitimate for the equal source and symmetric pair law at arbitrary exchanged fields.

Squaring and summing with the actual occurrence counts gives

\[
\mathcal T(h)
\le4q^3\lambda^2(1+3\theta^2)(v_1+v_2)
=\frac{\mathcal T(0)}2(v_1+v_2).
\]

Since each physical spin variance is at most one, EQ10 follows. This verifies the coefficient \(1/2\) without discarding mixed entries or changing the tensor norm. At zero field every \(v_i=1\), and the zero-field entries give equality in the resulting tensor bound. The argument before the tensor summation did not use \(q=1/\lambda\); an arbitrary common positive rate can later multiply the same complete sum.

## 5. EQ11–EQ13: averaging on the actual double-output probability space

Let \(\mathcal G_i=\sigma(Y_i)\) and \(\mathcal H=\sigma(Y_1,Y_2)\). The tower identity for a bounded spin and these nested sigma-fields gives exactly EQ11 after taking expectation. The residual conditional-mean square has the displayed positive sign. The full-record conditional variance is precisely \(v_i(h(t))\), because Bayes' rule has already identified that posterior. Unconditional independence of the two records is neither needed nor assumed.

The smaller-record error uses the fair marginal spin in its original one-channel experiment. At \(u>0\), its field density is

\[
\tfrac12\varphi_u(h-u)+\tfrac12\varphi_u(h+u)
=e^{-u/2}\cosh h\,\varphi_u(h).
\]

Multiplying by \(\operatorname{sech}^2h\) leaves one \(\operatorname{sech}h\), proving EQ12 with the exact normalization. Thus \(0<b(u)\le e^{-u/2}\), while at \(u=0\) the direct spin experiment gives \(b(0)=1\). No variance-zero Gaussian density is required.

Averaging EQ10 and using EQ11 for each of the two spins gives \(E\mathcal T/\mathcal T(0)\le b(t/\lambda)\). The full \(6V\) cancels in the displayed ratio because it is the same unchanged normalization in both budgets. Since \(1<\lambda<2\), the final bound by \(e^{-t/4}\) is valid uniformly in the stated coupling interval. At zero, the ratio is one. For every positive strength the exponential bound is below one, and nonnegativity plus this bound gives convergence to zero at large strength. These consequences establish EQ13. They do not imply that the actual ratio decreases between every two positive strengths, and no derivative sign or complete monotonicity is asserted.

## 6. EQ14–EQ17: hidden interactions, one-source cumulants and full variance

The full-prior assumptions in EQ14 suffice even when the hidden interactions have no specified graph form. Global spin flip makes both observed marginals fair and fixes their four pair probabilities from \(\theta\). They are all positive because \(0<\theta<1\). Oddness of the bounded full observable makes its conditional mean on this pair an odd function of the two bits. The odd two-bit function space is exactly the span of \(\sigma_a\) and \(\sigma_b\); the constant and product terms are even.

Writing that mean as \(A\sigma_a+B\sigma_b\) gives \(F_a=A+\theta B\) and \(F_b=\theta A+B\). The balance assumption therefore implies \((1-\theta)(A-B)=0\), and hence \(A=B=F/(1+\theta)=c\). This verifies EQ15 without presuming an equal effective source for a general pair.

Fields supported on exactly this observation set multiply the likelihood by a function of the pair alone. They preserve the conditional law of the full spin configuration given the pair and, in particular, its conditional source mean. Every joint moment involving exactly one \(X\) and observed-spin factors is thus its effective pair moment. In each term of the fourth-cumulant partition formula there is only one block containing that source occurrence. Replacing that block's source mean proves the displayed cumulant transfer, including all repeated triples. There is no claim about a cumulant with two source occurrences.

The actual two-output marginal law also depends only on the original pair marginal, at the given common rate \(r\). Consequently the unweighted equal-source tensor calculation can be multiplied by \(c^2r^3\), yielding

\[
\mathcal T_I(0)=8F^2r^3(1+3\theta^2),\qquad
\mathcal T_I(h)\le\frac{\mathcal T_I(0)}2
\bigl(\operatorname{Var}_h\sigma_a+\operatorname{Var}_h\sigma_b\bigr).
\]

This proves EQ16 with the correct tensor factors. Using the actual variance tower again at \(u=tr\) proves EQ17. Both budgets divide by the full original \(6V\), and their displayed zero-field budget is \(4F^2r^3(1+3\theta^2)/(3V)\). The assumptions \(F>0\) and \(r>0\) make this denominator of the normalized ratio positive; \(F^2\le V\) also proves \(V>0\).

Because \(EX=0\), the conditional-variance decomposition is exactly

\[
V=E\{c(\sigma_a+\sigma_b)\}^2+E\operatorname{Var}(X\mid\sigma_a,\sigma_b)
=2c^2(1+\theta)+E\operatorname{Var}(X\mid\sigma_a,\sigma_b).
\]

The residual variance is not removed from the original normalization. Nor is \(r\) reset to \(1/(1+\theta)\). Hidden source contributions are preserved through \(F\) and \(V\). The entire observer must be the displayed pair: adding observed sites changes the posterior tilt and can invalidate this fixed two-bit conditional-mean argument.

For the unnumbered original-Gaussian application, summability makes \(X_R\) bounded, and it is odd under spin flip. Even weights and the explicitly assumed reflection invariance preserve \(X_R\) under reflection and give \(F_R(x)=F_R(-x)\); the original common normalizer gives the equal original Gaussian rates. The additional hypotheses \(x\ne0\), \(F_R(x)>0\), and \(0<G(x,-x)<1\), together with the given positive Gaussian rates, put this fixed pair within EQ14. The result therefore retains the complete source and \(V_R\), while observing exactly \(\{x,-x\}\). It proves neither those critical-state symmetry/nondegeneracy hypotheses nor a statement about pair entries inside a larger observation record. Its decay is at the fixed original rate; no uniform large-strength conclusion under a simultaneous vanishing-rate or growing-window limit is supplied.

## 7. EQ18 and the unnumbered strip proof

For \(u=tq>0\), the same two-channel likelihood gives the density \(e^{-u}z_\theta(h)\varphi_u(h_1)\varphi_u(h_2)\). Its normalizer is correct: under independent centered Gaussians of variance \(u\), \(E z_\theta=e^u\). This proves EQ18. The identity at zero follows directly from \(z_\theta(0)=1\) and \(h=0\). Finiteness of the Gaussian integral also follows from the established bound \(0\le\mathcal T(h)\le\mathcal T(0)\) and \(E z_\theta=e^u\).

At fixed \(\theta\), the displayed ratio of the wrong-sign and right-sign first-spin weights is
\(e^{-2h_1}\cosh(h_2-J)/\cosh(h_2+J)\). It tends to zero uniformly on any compact interval in \(h_2\). Conditional on the right sign, the second spin has exactly the one-spin field \(h_2+J\). Bounded moment convergence is uniform on the compact interval, and the cumulant is a fixed polynomial of those moments. Hence \(K_{222}\) converges uniformly to the scalar fourth cumulant. The constant contribution of the pinned first spin vanishes from this fourth cumulant, giving exactly the stated \(k_4(h_2+J)\).

Since \(k_4(0)=-2\), continuity gives a fixed interval of positive width about \(h_2=-J\) on which \(|k_4(h_2+J)|\ge3/2\). Uniform convergence makes \(|K_{222}|\ge1\) there for all sufficiently large \(h_1\). Therefore \(\mathcal T(h)\ge q^3\) on that strip. Expanding the first hyperbolic coordinate gives

\[
z_\theta(h)=\tfrac12e^{h_1}(\cosh h_2+\theta\sinh h_2)
+\tfrac12e^{-h_1}(\cosh h_2-\theta\sinh h_2).
\]

Both coefficients are positive for \(0<\theta<1\); the first has a positive minimum on the chosen compact interval. Thus the product \(g_\theta=z_\theta\mathcal T\) is bounded below there by a positive constant times \(e^{h_1}\). Integrating over the positive-width strip proves \(\int_{\mathbb R^2}g_\theta=\infty\).

The proof establishes failure of the Lebesgue \(L^1\) hypothesis for this particular nonnegative raw heat integrand. It precludes importing the singleton's direct ordinary \(L^1\) Fourier-inversion calculation for that integrand. It neither excludes other spectral representations nor disproves complete monotonicity of the interacting ratio. The manuscript draws exactly this limited conclusion.

## 8. Actual source reading, attribution and review limits

The current review freshly read the following local ranges. Complete raw PM, SW and TP bodies were also independently fetched from the immutable pin `554c225a37d738fe91c235387fdd20f64f05e7fe` in `TheorySwampland/ising-model`; each decoded UTF-8 body equals the identified local bytes exactly. These full fetches are recorded only as identity checks, not as complete mathematical readings. Full metadata, immutable URLs and exact ranges are in `batch39-independent-review-source.json`.

| Source | Total LF | Fresh mathematical/text scope in this dev39 review | Use |
| --- | ---: | --- | --- |
| PM, `posterior-martingale-budget.md` | 857 | LF 1–100 and 427–665 | Original full-source/actual-law conventions; PM25–30 initial dissipation and PM31–34 unequal-source same-entry obstruction |
| SW, `posterior-weighted-star-budget.md` | 385 | LF 1–70 | Existing nonsharp all-field and actual bound 4024, including the fully observed two-vertex star |
| TP, `tree-path-source-payment.md` | 398 | LF 1–70 | Existing actual adapted-tree statement \((1+6\sqrt t)^2\), including the standalone pair |
| SB, `batch37-single-observation-spectral-budget.md` | 197 | LF 17–145 | Earlier one-source conditional-mean mechanism, full \(V\), actual singleton density, and the singleton Fourier/Laplace contrast |

The same reviewer previously read and fully reviewed the exact 197-LF SB main during the distinct dev37 review. That earlier complete reading is distinguished from the fresh dev39 range and supplies no dev39 vote by inheritance. Previous PM/SW readings likewise do not enlarge the fresh ranges above. TP beyond LF 70 was not mathematically read for this review. PM's named external innovation precedent is not an input needed for the finite conditional-variance proof here, and no new reading of that external paper is claimed.

The comparison statements agree with the actually read sources. SW and TP already cover weaker pair budgets; PM's initial dissipative slope and its different unequal-source entry obstruction are old results; SB already contains the one-source conditioning mechanism and the singleton positive spectral formula. The new accepted development-39 conclusion is the equal-source variance-weighted tensor payment and its decaying actual two-output bound, including the expressly balanced full-source extension. No claim of global priority or absence across the entire repository is made. Search-only files in the author record were not adopted as proof premises or represented as fully read by this reviewer.

## 9. Final scope and execution record

All EQ1–EQ18 and every unnumbered calculation, probability law, boundary check, comparison and limitation have been covered. In particular, the sign of \(\alpha\), the mixed coefficient derivative, the \(1,3,3,1\) multiplicities, the fixed-coupling \(\beta=0\) field boundary, and the zero-strength values are accounted for. The coupling endpoints remain excluded. The corollary does not assert normalized ratios for a zero source projection or zero rate, nor does it cover unequal rates, unbalanced effective sources, or more observed spins. Its denominator has no standalone uniform lower bound asserted.

This review accepts an all-strength upper envelope, not an unproved derivative sign. It accepts a fixed two-observation statement with arbitrary hidden interactions under the displayed hypotheses, not an interacting complete-observation or growing-window relative budget. It makes no positive-amplitude claim and leaves the original scaling-limit problem OPEN.

The repository guide `AGENTS.md` was read completely, LF 1–31, and its identity reverified; `AGENTS2.md` was not read. Mathematical programs, enumeration, simulation, symbolic/numerical routines, and old checker replays: zero. Python was used only as `uv run python` for text/JSON/byte/hash metadata. The proof checking above was performed by hand. Only the new scratch review and its new source record were written; no frozen author file, canonical repository file, peer/other-unit file or remote resource was modified.

The parent's proposed natural-batch placement is **32, not yet published**; development 39 is explicitly excluded from natural batch 31. The reviewer does not publish or adopt that batch. The possible later canonical review path is `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-equal-pair-variance-payment.md`; this is a mapping only. At the parent's explicit request, the source link above targets the future canonical `../input/batch32-source.json`, where the parent intends to embed this complete record. The scratch source name remains plain text; creating and resolving the future aggregate is a parent adoption action. This complete review and `batch39-independent-review-source.json` are to be fully read back before their final delivery identities are reported.
