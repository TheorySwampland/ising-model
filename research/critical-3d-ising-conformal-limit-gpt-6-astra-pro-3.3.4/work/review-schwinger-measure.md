# Independent review of Schwinger measure and fourth-defect contact

**第六批撤回说明（2026-10-07）：本审查对 ADC (6.44) 字面全阶上界及旧主稿 (1.2)/(6.1) 的认证不成立。十个重复公平自旋已有 \(944>630\)，有限正耦合不同源也有反例。下文相关来源/全阶推导保留为历史失败记录，不能作为有效证明引用。正 Schwinger 测度、普通 Wick 支配的测度传递、第四接触消失与奇异系数部分不依赖该错误上界，仍保留。Gaussian iff \(Q_4=0\) 及探针判据已由 [gaussian-detection-repair.md](gaussian-detection-repair.md) 与 [独立修复复核](review-gaussian-detection-repair.md) 重新证明；旧 scalar 全阶公式的推导也被替换。**

Date: 2026-10-07. Reviewed artifact: [schwinger-measure.md](schwinger-measure.md). Reviewer: the reflection-deficit research thread, independent of the manuscript's author. This review changes no main proof or canonical status file.

## Verdict

The mathematical argument passes independent review. It proves a positive tempered Radon-measure representation of all even Schwinger distributions, Wick domination as a measure inequality, locally bounded separated densities, and absolute continuity of the negative fourth-cumulant measure on the full configuration space. The exact fourth-moment singular coefficients and the Gaussianity criterion follow with the stated scopes.

One wording correction was requested and incorporated by the author: the former phrase “locally bounded away from zero” in §2 could mean a strictly positive lower bound, which is not available and is incompatible with the admitted pure-contact case. The corrected statement is that \(k_P\) is locally bounded on \(\mathbb R^3\setminus\{0\}\). Every proof in the manuscript uses only that latter statement.

No finite numerical test was used to certify these continuum passages. The finite switching inequality was checked in its primary source, and the limiting measure arguments were reconstructed below.

## 1. Source scope and repeated marks

The reviewer directly opened Aizenman--Duminil-Copin, [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), and inspected §6.3, equation (6.44), with the surrounding text. Its right-hand side is precisely

\[
 -\frac32\sum_{|I|=4}
 S_\beta(\mathbf x_{I^c})\,U_4^\beta(\mathbf x_I).
\]

The spectator factor is the actual \((2m-4)\)-point correlation, not a Wick product assumed in advance. The displayed statement is introduced as a switching-lemma inequality valid for every order, with attribution to Aizenman (1982), Proposition 12.1. Only after (6.44) does the source combine it with a dimension-four improved tree estimate. Using the finite inequality alone in dimension three is therefore consistent with the documented scope.

The distinct-leaf argument correctly extends a distinct-source formulation to marked repetitions. Conditional on an original parent spin, a separate leaf has mean \(\tanh K\) times that spin; different attached leaves are conditionally independent. The original marginal is unchanged after they are summed. Indeed, because each marked leaf appears exactly once in each product, all full correlations scale by \((\tanh K)^{2m}\), as do a fourth cumulant times a spectator correlation. Thus one could cancel this common factor already at any \(K>0\); the manuscript's \(K\to\infty\) continuity argument is also valid. There is no assumption that a repeated mark is removed from the list of observable slots.

The bound \(0\le Q_4\le2G_{ij}G_{kl}\) uses the already reviewed current normalization. Its marked version is consistent, including all four marks at one site, where both sides equal two.

## 2. Positive local mass and full distribution identification

At finite lattice scale, GKS gives a nonnegative coefficient for every even moment atom. A compact subset of configuration space has compact coordinate projections, so one nonnegative smooth compact envelope \(\eta\), at least one on those projections, supplies

\[
 \mathsf S_{2m,L}(K)\le\mathbb E\Psi_L(\eta)^{2m}.
\]

The common positive-source exponential bound is uniform in \(L\), so these local masses are uniformly bounded. Local weak compactness of positive Radon measures applies.

For any compact product test, its integral is a field mixed moment and hence converges along the already chosen field-law subsequence. Such products determine every compact continuous test: choose a product box containing its support, approximate there by finite sums of products, multiply by a fixed product cutoff if needed, and control the uniform approximation error by the local mass bound. Thus no second unrelated limiting Schwinger distribution can appear. The whole chosen field subsequence has the claimed vague limit.

The growth estimate has the right exponent. An envelope of a three-dimensional radius-\(R\) cube has \(p(\eta_R)\le C(1+R)^3\). A moment of order \(2m\) is bounded by a constant times \(p(\eta_R)^{2m}\), giving \(C_m(1+R)^{6m}\). Dyadic annulus summation against a Schwartz seminorm of order greater than \(6m\) controls the tail uniformly in \(L\). This justifies both temperedness and convergence on full Schwartz configuration tests. The argument does not assume convergence only on tensor products is already enough for all tempered distributions without a uniform bound.

The displacement covariance form \(dx\,\mu_P(d(y-x))\) agrees with the earlier two-point theorem. Reflection and translation invariance make the difference-sign convention immaterial here.

## 3. Wick domination and the absence of an undefined product

Every factor in a pairing occupies two distinct labeled coordinates. Different pair factors occupy disjoint coordinates. Therefore the Wick measure is a tensor product of positive locally finite measures followed by a coordinate permutation; it never multiplies distributions in a shared variable.

Tensor-product vague convergence follows by the same compact product-test approximation. The local mass of the product measure on a product box is bounded by the product of the factor masses. This proves that the finite pointwise Wick domination passes to a genuine inequality of Radon measures.

On \(\operatorname{Conf}_{2m}\), every two-point contact in every pairing is absent. Each remaining two-point factor is the actual locally integrable function \(k_P(x_i-x_j)\), locally bounded when the corresponding displacement stays away from the origin. Every compact subset of \(\operatorname{Conf}_{2m}\) has such a common positive separation. Hence the sum of paired products is locally bounded there, and Radon--Nikodym domination gives \(s_{2m,P}\in L^\infty_{\mathrm{loc}}(\operatorname{Conf}_{2m})\).

The globally contact-free covariance case is also correct. For each fixed pairing, the paired differences are independent linear coordinates, and the product of locally integrable \(k_P\) factors is locally integrable on the full product space. Finite summation and domination then give the conditional conclusion in (3.4). None of these steps yields pointwise continuity or derivatives for the higher density.

## 4. The contact limit uses the correct Portmanteau direction

The fourth-defect measures are nonnegative and converge vaguely because both moment and Wick measures do so. On the configuration set their difference has the density stated in §4, with the pointwise current bound inherited as a measure inequality.

The central issue is whether defect mass could concentrate onto a diagonal. The manuscript handles the actual entire near-pair mass. Fix a nonnegative compact \(f\), and weight each defect measure by \(f^{\otimes4}\). These are finite measures with a common compact support. Vague convergence of the unweighted measures gives weak convergence of the weighted ones, including their total mass.

The set

\[
 D_\epsilon=\{\min_{i<j}\|x_i-x_j\|_\infty<\epsilon\}
\]

is open. Thus the Portmanteau inequality is

\[
 (f^{\otimes4}\mathsf Q_{4,P})(D_\epsilon)
 \le\liminf_j(f^{\otimes4}\mathsf Q_{4,L_j})(D_\epsilon).
\]

This is the direction needed for the uniform contact upper bound. The lattice event uses an integer distance at most \(\lceil\epsilon L\rceil\), so the old estimate with \((r+1)/L\) gives the displayed \(C_f(\epsilon+L^{-1})^3\), after changing the fixed constant. No rounding error survives \(L\to\infty\).

The weighted measures are finite, so continuity from above as \(\epsilon\downarrow0\) identifies the union of all exact pair diagonals and makes its mass zero. Compact envelopes at least one on successively larger coordinate boxes remove the cutoff. This proves absence of every singular contact component of \(Q_4\).

The off-diagonal density and local finiteness then give global absolute continuity. Its extension by zero on the diagonal is in \(L^1_{\mathrm{loc}}\); its integral on a compact set is exactly that finite measure's mass. The separate local bound on \(\operatorname{Conf}_4\) remains valid. This proves a stronger statement than simply declaring coincident lattice terms negligible individually.

## 5. Exact fourth singular part

Expand the three covariance Wick products using

\[
 \mathsf S_2=c_P\delta_{ij}+k_{ij}\,dx_i\,dx_j.
\]

Each pairing contributes one regular product, two terms linear in \(c_P\), and one term quadratic in \(c_P\). Across the three pairings this gives six linear terms and three quadratic terms, with exactly the coefficients written in (5.1).

Because \(Q_4\) is absolutely continuous, subtraction changes only the regular density. Therefore the singular part of \(S_4\) is precisely the Wick contact part; no additional singular fourth measure is left. These measures live on pair diagonals and their prescribed intersections; none is a formal product of delta distributions using the same coordinates improperly.

This calculation is not an independent-component decomposition of the field. The manuscript correctly does not infer that the covariance remaining after subtracting \(c_P\delta_0\) is positive semidefinite on signed tests.

## 6. Fourth defect, higher moment, and Gaussianity

After multiplying the finite comparison by configuration weights, every summand on its right is exactly

\[
 \mathsf Q_{4,L}^{\,I}\otimes\mathsf S_{2m-4,L}^{\,I^c}.
\]

The normalization is \(\Gamma_L^{-4}\Gamma_L^{-(2m-4)}=\Gamma_L^{-2m}\). The index sets are disjoint. The previously justified tensor convergence therefore proves (6.1), also if the spectator moment measure has contacts.

If \(Q_4=0\), that inequality gives every even Schwinger measure equal to the covariance Wick measure. All odd measures vanish by spin-flip symmetry. A finite real linear combination of Schwartz evaluations therefore has every centered Gaussian moment with the correct variance. The already established exponential bound, using a nonnegative envelope for a signed test, ensures moment determinacy. Consequently every such linear combination is Gaussian, hence every evaluation vector is jointly Gaussian. The full field law is Gaussian in the precise generalized-random-field sense.

The converse uses only Wick's formula. The proof does not identify a Gaussian covariance with a free-field Green function. It also does not assert that any actual limit is Gaussian or non-Gaussian.

For a repeated nonnegative compact probe, integrating (6.1) gives the factor \(\frac32\binom{2m}{4}\). Bounding the spectator moment by its Wick value contributes \((2m-5)!!V^{m-2}\). Thus the scalar budget (6.3), including \(m=2\) and \((-1)!!=1\), has the correct factors.

## 7. Native-plane witness selection

A nonzero locally integrable nonnegative \(q_P\) has positive mass away from the finite family of hyperplanes where two first coordinates agree. This conclusion genuinely uses full absolute continuity, not merely absence of the smaller three-dimensional coincidence diagonals.

The remaining space is the union of finitely many strict coordinate orderings. Inside an ordering, a rational coordinate plane can be chosen between the middle two first coordinates, and small product neighborhoods retain that separation and pairwise disjointness of all four supports. A countable basis, inner regularity, and positive smooth cutoffs yield a positive mixed cumulant on one fixed quadruple of compact probes. No continuity of \(q_P\) is required.

Translation moves that plane to zero in the stationary limit law. Coordinate reflection invariance, already available before full rotation invariance, is enough for the ensuing reflected-probe construction in [reflection-deficit.md](reflection-deficit.md). Thus the interface with Proposition 2 of that note is legitimate. The argument neither introduces a continuum boundary trace nor assumes an oblique lattice reflection.

The result is a criterion inside the existing compact class of subsequential limit laws. It leaves open the construction of a nonzero fourth-defect density on an actual critical sequence.

## Review boundary

The new limits and measure assertions were checked analytically. The supporting earlier files were used within their reviewed scopes: positive-source uniform moments, full mixed-moment convergence, covariance displacement measure, and the complete weighted contact bound. The reviewer did not reclassify their open inputs as established results.

The §2 wording correction was incorporated and checked. No outstanding mathematical correction was identified. The original pure-power, full-sequence, non-Gaussian conformal-limit problem remains unresolved.
