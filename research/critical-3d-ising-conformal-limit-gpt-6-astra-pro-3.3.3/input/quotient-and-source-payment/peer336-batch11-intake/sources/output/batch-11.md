# Batch 11: global observations, source-pair localization and exact forest response

Unit: Ising 3.3.6. Date: 2026-10-09, Asia/Shanghai. The full original problem remains unresolved. This natural batch records seven new complete manuscripts; its independent review bindings appear below. No preceding mathematical manuscript or peer unit is modified.

The main actual-state result determines the best signal obtainable from every finite diagonally weighted observation set, including its exact order under every squared-trace budget. A second theorem identifies the precise uniform susceptibility growth needed for that best signal to stay positive. A third localizes the original source pair in both allocation parity modes, with an error uniform under arbitrary common observation channels. Two exact forest theorems settle the weak linear source covariance and the initial four-point thermal sign in that class. A sixth manuscript proves that taking the best of all six rooted moment bounds still loses a necessary connected normalization cancellation. The separately reviewed seventh theorem identifies diagonal optimization with all nonnegative variance-normalized linear directions and a constrained precision energy. It extends the unbudgeted global signal bound to that entire linear class.

## 1. Retained physical quantities

Let \(G_{ij}=E(\sigma_i\sigma_j)\) in the specified zero-field ferromagnetic model, and let \(X=\sum_iw_i\sigma_i\) for a nonzero nonnegative source. Retain

\[
C=EX^2,\qquad F_i=EX\sigma_i,\qquad
s_i=F_i^2/C,\qquad c_{ij}=G_{ij}^2.
\]

For two independent original replicas \(\sigma,\sigma'\), put \(q_i=\sigma_i\sigma_i'\) and use the same smearing \(X'\). The original source predictors and normalized fourth deficit are

\[
m=E(X^2/C\mid q),\qquad d=E(XX'/C\mid q),
\qquad f=m+d,\quad g=m-d,
\]

\[
\delta=\frac{3C^2-EX^4}{2C^2}
=Ed^2-\operatorname{Var}(m)
=-\operatorname{Cov}(f,g)\in[0,1].
\tag{B11.1}
\]

For any finite observation set and nonnegative strengths, the retained diagonal normalization is

\[
M=D_ucD_u\preceq I,\qquad
A=\sum_i u_i^2s_i^2,\qquad r_2=\operatorname{Tr}(M^2).
\tag{B11.2}
\]

The manuscripts always specify whether the underlying model is the actual full critical cubic state or a finite forest. The latter is not substituted for the former.

## 2. The best diagonal signal over the entire lattice

The [global-observer proof](../work/batch11-spatial-global-observers.md), GO1–GO25, retains the complete Gaussian source

\[
w_R(x)=e^{-|x|^2/(2R^2)},\qquad
\lambda_R=\sum_xw_R(x)G(x),\qquad
B(r)=\sum_{|x|\le r}G(x)^2
\]

in the actual prescribed critical free state, for every real \(R\ge1\). Spatial balls in this theorem are Euclidean. For every \(\tau\ge0\),

\[
\boxed{
\sup_{\substack{I\subset\mathbb Z^3\ {\rm finite},\ u\ge0\\
D_uc_ID_u\preceq I,\ \operatorname{Tr}(M^2)\le\tau}}
A(I,u)
\asymp
\min\left\{
\frac{\lambda_R^2}{R^3B(2R)},
\frac{\sqrt\tau\,\lambda_R^2}{R^{9/2}}
\right\}.
}
\tag{B11.3}
\]

Constants are uniform over R, tau, and every finite set's location and cardinality. Both sides vanish at zero budget. Uniform strengths on the original radius-R ball, multiplied by one scalar depending on the budget, attain this order. In particular, allowing all finite observer sets in the full lattice does not improve the order previously attained inside the original ball.

The new spatial step is the source-relative tail and its summability:

\[
F_R(i)\le C_0\lambda_R\frac{R}{R+|i|},\qquad
\sum_{i\in\mathbb Z^3}s_i^p
\asymp_p\frac{\lambda_R^p}{R^{3p-3}}
\quad(p>3/2).
\tag{B11.4}
\]

The tail uses the classical sliding-scale spectral mechanism, with its exact Gaussian Fourier normalization reconstructed in the proof. A local Gram constraint bounds the total diagonal strength in each cube of size R. Summing the source tail over those cubes pays the bubble denominator in (B11.3). Cauchy–Schwarz with the fourth-power sum supplies the trace term.

Consequently, on every finite observation set throughout the lattice,

\[
\boxed{r_2\ge c_0\frac{R^9}{\lambda_R^4}A^2\ge c_1RA^2.}
\tag{B11.5}
\]

The second bound uses the ordinary infrared upper estimate for \(\lambda_R\). A bounded trace therefore forces \(A=O(R^{-1/2})\), even if the number of observers grows faster than \(R^4\). This closes the earlier possible escape through observer cardinality for this diagonal channel. It does not bound general nonlocal or nonlinear experiments, and it is not a lower bound on the true thermal response.

## 3. Exact characterization of the missing spatial lower bound

The [growth-criterion proof](../work/batch11-spatial-growth-criterion.md), HG1–HG16, uses

\[
\chi(R)=\sum_{|x|\le R}G(x)
\]

for the same actual critical function. A cumulative-mass Hardy comparison proves

\[
\boxed{
B(2^n)\asymp
\sum_{j=0}^n\frac{\chi(2^j)^2}{2^{3j}}.
}
\tag{B11.6}
\]

One direction is an elementary shell Cauchy–Schwarz estimate for every nonnegative lattice function. The reverse direction uses the correctly oriented MMS comparison. No correlation exponent or regular variation is assumed.

The following are equivalent:

* The optimized coefficient in (B11.3), with no trace budget, has a uniform positive lower bound as R grows.
* \(B(R)\le K\chi(R)^2/R^3\) for all \(R\ge1\), equivalently the normalized two-point mass has bounded volume times its squared \(\ell^2\) mass.
* Some fixed \(\varepsilon>0\) and \(c_g>0\) satisfy
  \[
  \boxed{\frac{\chi(R)}{\chi(r)}
  \ge c_g(R/r)^{3/2+\varepsilon}
  \quad\hbox{for all }1\le r\le R.}
  \tag{B11.7}
  \]
* For one fixed dyadic dilation \(L>1\) and some \(\eta>0\),
  \(\chi(LR)\ge(1+\eta)L^{3/2}\chi(R)\) at every \(R\ge1\).

The equivalent eventual-scale versions, all real radii, and interpolation between scales are proved explicitly. The new theorem is this equivalence; none of its four uniform lower-growth assertions has been proved true for the critical model. An absolute bound \(\chi(R)\ge cR^{3/2+\varepsilon}\), a limiting exponent alone, or good growth only at selected scales is not substituted for the all-pairs ratio in (B11.7). The criterion would also imply positive-power relative bubble growth, stronger than bubble divergence alone.

## 4. The original source deficit can be localized away from short pairs

The [source-pair proof](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch11-source-pair-localization.md), MC1–MC21, starts with any deterministic symmetric mask \(0\le K_{xy}\le1\). Let

\[
(A_K)_{xy}=w_xw_yK_{xy}/C,\quad
Q_K=\sigma^TA_K\sigma,\quad
T_K=\sigma^TA_K\sigma',
\]

\[
m_K=E(Q_K\mid q),\qquad d_K=E(T_K\mid q),\qquad
\Theta(K)=\operatorname{Tr}(A_KGA_KG).
\]

The mask need not be positive semidefinite or have rank one. Nonnegative entries, replica independence, Wick domination and conditional projection give the exact two-mode budget

\[
\boxed{\operatorname{Var}(m_K)\le\Theta(K),
\qquad Ed_K^2\le\Theta(K).}
\tag{B11.8}
\]

The even bound uses projection of \((Q_K(\sigma)+Q_K(\sigma'))/2\), retaining the extra factor one half. The actual allocation order gives \(f_K=m_K+d_K\) increasing and \(g_K=m_K-d_K\) decreasing. For the complementary mask \(H=1-K\), put \(\delta_H=-\operatorname{Cov}(f_H,g_H)\). Then

\[
\boxed{0\le\delta-\delta_H
\le\Theta(K)+4\sqrt{\Theta(K)}.}
\tag{B11.9}
\]

For the original full Gaussian source on the actual critical cubic lattice, every deterministic mask with at most v nonzero entries per row satisfies

\[
\Theta(K)\le\min\{1,C_*v/R^3\},\qquad
C_*=e^6(1+\sqrt\pi)^3.
\tag{B11.10}
\]

The weighted trace mechanism is explicitly adopted and reconstructed from Ising 3.3.7, CF7–CF13, with the complete fixed proof and review archived in the [peer intake](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/input/batch11-peer-intake.json). The new allocation-pair, replica-factor, mixed-covariance and observation conclusions are distinguished from that prior mechanism.

Choose \(K_{xy}=\mathbf1_{\{\|x-y\|_\infty\le r\}}\), \(r\ge1\), and define

\[
e_{R,r}=\min\{1,27C_*(r/R)^3\}.
\]

Then \(\operatorname{Var}(m_K),Ed_K^2\le e_{R,r}\), and the error in (B11.9) is at most \(e_{R,r}+4\sqrt{e_{R,r}}\). It tends to zero for every \(r=o(R)\), uniformly along all scales, without an assumed correlation exponent or a selected-scale restriction.

There is a further uniformity useful for the next response estimate. Let Y be any common Markov observation of q, with any extra randomness independent of the original replicas given q, and define

\[
D_K^Y=E\bigl[E(d_K\mid Y)^2\bigr]
-\operatorname{Var}\bigl(E(m_K\mid Y)\bigr).
\]

Conditional projection contracts both budgets, so

\[
\boxed{\sup_Y|D_1^Y-D_H^Y|
\le\Theta(K)+4\sqrt{\Theta(K)}.}
\tag{B11.11}
\]

The common channel may depend on R and have arbitrary strength or output dimension. No general posterior covariance sign is asserted for it. In particular a source-dependent FK augmentation is not automatically such a common kernel of q.

All masked quantities use the original denominator C. Physically accepting the original ordered source marks with probability H has acceptance mass \(p_H=E m_H\); its normalized forced densities are \(f_H/p_H,g_H/p_H\) and its deficit is \(\delta_H/p_H^2\). That factor cannot be discarded, and the accepted experiment is not called a new scalar spin source. The short-pair mean need not vanish. The theorem controls its fluctuating parity modes and the corresponding original deficit error. The full critical and fixed summable-source passages are proved by finite-pin monotone regressions and bounded conditional-projection limits.

## 5. Every finite forest satisfies a uniform linear source budget

The [linear forest proof](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch11-linear-forest-budget.md), LF1–LF23, covers every finite free zero-field ferromagnetic forest, arbitrary nonnegative source weights, finite nonuniform couplings, zero-coupling edges, repeated formal source labels, and arbitrary observation subsets. Let \(p_i=F_i^2\). Its exact new comparison is

\[
\boxed{
\delta C^2\le p^Tc^{-1}p\le2\delta C^2,
\qquad c^{-1}p\ge0\ \hbox{entrywise}.
}
\tag{B11.12}
\]

The proof obtains the original fourth deficit from a four-source tree cancellation, computes the sparse overlap precision matrix, and compares their edge energies. For each edge, with \(t_e=\tanh J_e\) and nonnegative source responses \(\alpha_e,\beta_e\) from its two sides, the exact difference is

\[
p^Tc^{-1}p-\delta C^2
=4\sum_e t_e^2\frac{1-t_e^2}{1+t_e^2}
\alpha_e^2\beta_e^2.
\]

A positive source-charge formula pays this difference by half the precision energy. No leaf-source asymptotic or moment-threshold scan is used.

Every diagonal observation satisfying (B11.2) consequently obeys

\[
\boxed{\delta\ge A/2.}
\tag{B11.13}
\]

More generally let \(T=\sum_i a_iq_i\), \(a_i\ge0\), \(\operatorname{Var}(T)\le1\), and observe the actual logistic bit of strength theta. With \(b_\theta=E[d\tanh(\theta T)]\),

\[
b_\theta^2\le2\theta^2\delta,
\qquad
\operatorname{Cov}(f,g\mid Y=y)=b_\theta^2-\delta.
\tag{B11.14}
\]

Thus this covariance is nonpositive for every \(0\le\theta\le1/\sqrt2\); at the prescribed \(\theta=1/3\), it is at most \(-7\delta/9\). This includes the earlier aligned weak linear statistic for any admissible u.

The explicit positive vector

\[
a_*=\frac{c^{-1}p}{\sqrt{p^Tc^{-1}p}}
\]

has variance-normalized optimal linear response. Its bounded bit at strength one third captures a fixed fraction of the entire forest deficit:

\[
\boxed{\frac4{81}\delta\le b_{*,1/3}^2\le\frac29\delta,
\qquad E(m\mid Y)=1.}
\tag{B11.15}
\]

The canonical probe is not identified with the u-aligned probe for an arbitrary prescribed u. The theorem does not extend the already false assertion for every odd bounded observation. Its entire proof depends on the forest identities; replacing the critical graph by a spanning tree would change every source quantity. The exact cycle contribution to (B11.12) remains open.

## 6. The true fourth-point thermal sign at a forest, including new edges

The [forest response proof](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch11-thermal-forest-monotonicity.md), FM1–FM14, proves

\[
\boxed{\partial_{xy}U_4(J)\le0,
\qquad D_XU_4(J)\le0}
\tag{B11.16}
\]

at every finite zero-field ferromagnetic forest, for every distinct pair x,y and every four-position observation list J. An inserted xy need not be an existing edge. Differentiation is always of the normalized original spin law.

For four distinct observations on a positive-coupling tree, the derivative is strictly negative exactly when the insertion path shares an edge with their spanning subtree. The proof differentiates the original moments through independent edge signs. The only potentially positive term is canceled by the four cross-pair terms when the insertion path traverses the central segment between the observation pairs. Repeated observations follow from GKS; zero and disconnected limits follow from finite-volume continuity.

There is also a direct bridge formula on an arbitrary finite ferromagnetic graph, even when either side of the bridge contains cycles. It proves the same sign for an existing bridge coupling. A source on its two endpoints can be followed along that one-edge flow.

Using the already separately verified sixth-Ursell sign and the prior thermal decomposition, the new forest premise gives

\[
\boxed{R_+=0,\qquad
\|L\|_{\rm HS}^2\le2304A,
\qquad V_m''''(0)\le2496A.}
\tag{B11.17}
\]

These numerical implications were previously conditional; the newly proved input is their forest M4 sign. A general source flow can create cycles at positive time, so the forest theorem proves its initial derivative only. It cannot be iterated after leaving the forest class without a new theorem, and it does not supply the positive-time posterior bound.

## 7. The best of all six roots still loses a connected cancellation

The [all-root attempt](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch11-thermal-rooted-upper-attempt.md), RU1–RU25, strengthens the earlier source-first upper in three ways. It applies the proved first-root inequality at all six formal positions and takes the minimum before summing each original source pair. It deletes the exact constant source diagonal. It retains all displayed fourth-cumulant source subtractions and takes the positive part only after their signed source sum.

The resulting tensor \(\mathcal R\) is a valid pointwise upper for the actual \(R_+\), and it respects physical independent components with the correct squared source-variance weights. Nevertheless its squared norm cannot have a universal A budget.

An explicit connected source-edge tree with N observed dimers gives

\[
\boxed{\frac{\|\mathcal R\|_{\rm HS}^2}{A}
\ge\frac{128}{57375}(N-1)\longrightarrow\infty,
\qquad R_+\equiv0.}
\tag{B11.18}
\]

Each tested term has six distinct physical sites, and the source square is nonconstant. The active source edge ends at an unobserved leaf; integrating that leaf makes the entire observer marginal independent of that edge coupling. The actual thermal response therefore vanishes exactly, whereas the rooted upper keeps positive source-to-pair terms.

A fully specified finite induced nearest-neighbor cubic comb, with positive nonuniform couplings and maximum degree three, retains at least half the lower bound in (B11.18) while the actual response remains zero. The proof uses analytic row sums, exact moments and finite-parameter continuity, with no graph scan. This counterexample refutes the particular repaired upper budget; it does not refute M4, the true positive-response budget, or the original homogeneous critical problem.

## 8. Diagonal optimization equals the optimum over nonnegative linear directions

The separate [variational proof](../work/batch11-positive-linear-optimization.md), VO1–VO14, was developed after the forest manuscript froze. Let c be any finite entrywise nonnegative positive-definite matrix, and let s be any nonnegative vector. Then

\[
\boxed{
\sup_{u\ge0:\,D_ucD_u\preceq I}\sum_i u_i^2s_i^2
=\max_{a\ge0:\,a^Tca\le1}(a^Ts)^2
=\min_{z\ge s}z^Tc^{-1}z.
}
\tag{B11.19}
\]

All extrema are attained. The zero vector s is handled without a quotient. At nonzero s, an optimal a has variance one; writing \(\ell=a^Ts\), its first-order conditions give \(\ell ca\ge s\), with equality on the support of a. The weights \(u_i^2=a_i/(ca)_i\) on that support, and zero elsewhere, are admissible by a positive-vector weighted Schur bound. Their original aligned coefficients are exactly this optimal a. This is an equality of optimal values and an optimal realization, not a claim to realize every arbitrary variance-one direction by admissible aligned weights.

The last expression in (B11.19) is the constrained precision energy \(\mathcal O(c,s)\). It is at most \(s^Tc^{-1}s\); equality holds exactly when \(c^{-1}s\ge0\). Every finite allocation window in the actual critical state has strictly positive-definite c, since finite energy and replica independence give positive probability to every sign configuration of q on that window. Thus this theorem applies directly to the original model, with no infinite inverse covariance assumption.

The proof also explicitly extends the already established tail and third-coefficient argument to every nonnegative linear statistic of variance at most one, in general finite ferromagnets and the fixed-summable-source critical state. At the prescribed logistic strength one third,

\[
\boxed{
\frac4{81}\mathcal O(c,s)
\le\sup_{a\ge0:\,a^Tca\le1}
\bigl(E[d\tanh(a^Tq/3)]\bigr)^2
\le\frac19\mathcal O(c,s).
}
\tag{B11.20}
\]

The lower estimate uses the particular optimum in (B11.19); that direction is not claimed to maximize the nonlinear logistic signal exactly. Passing to the actual critical state keeps the window and coefficient vector fixed, uses the homogeneous third-moment inequality through free boxes, and restores the original fixed nonnegative summable source by uniform spin-sum convergence.

Combining (B11.19)–(B11.20) with GO5, and only then taking suprema over finite sets, gives

\[
\boxed{
\sup_{\substack{I\ {\rm finite},\,a\ge0\\a^Tc_Ia\le1}}
\bigl(E[d\,a^Tq_I]\bigr)^2
\asymp
\sup_{\substack{I\ {\rm finite},\,a\ge0\\a^Tc_Ia\le1}}
b_{1/3}(I,a)^2
\asymp\frac{\lambda_R^2}{R^3B(2R)}.
}
\tag{B11.21}
\]

Thus choosing arbitrary finitely supported nonnegative normalized linear probes cannot improve the unbudgeted source-signal order of the original-ball construction. The exact additional trace constraint in (B11.3) is not automatically preserved by this transformation and is not transferred to arbitrary linear probes. Signed linear coefficients and arbitrary nonlinear functions of allocation remain outside this optimized class.

On the full vertex set of a finite forest, its positive source charge makes the constraint inactive: \(\sup_u A=s^Tc^{-1}s\in[\delta,2\delta]\). On cyclic graphs the exact remaining comparison can instead target \(\delta\ge c_0\mathcal O(c,s)\); using the larger unconstrained energy would demand an additional unproved fact. In particular \(\delta\ge\mathcal O(c,s)/9\) would suffice for the desired source covariance sign of every stated one-third-strength probe. That critical comparison is still open.

## 9. Complete proof and review bindings

The following are seven distinct mathematical objects. **All seven complete nonparticipant reviews passed.** Every listed review was completed by a contributor who did not develop that manuscript. The coordinator co-developed GO's complete trace optimization, developed MC, and requested VO's physical applications and scope clarifications; those roles do not count as independent review. The full review records determine acceptance, and the immutable publication snapshot binds their exact final bytes.

| Complete proof | SHA256 of mathematical review object | Complete separate review |
| --- | --- | --- |
| [GO1–GO25](../work/batch11-spatial-global-observers.md) | `ae91d66afb3af76438ad4ba5e76dfdab04c6bb6251fee23a99250deff8918081` | [Thermal contributor](../msg/batch11-spatial-global-review.md) |
| [HG1–HG16](../work/batch11-spatial-growth-criterion.md) | `edbae054deece1a4550a0482307f4ae37c8a88bb7da5b22d1c0e9515a0ff08e0` | [Thermal contributor](../msg/batch11-spatial-growth-review.md) |
| [MC1–MC21](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch11-source-pair-localization.md) | `d5886b7811b2e500d0381624ef68f06ec3bffe516be575d584ffd12ef0547315` | [Spatial contributor](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/batch11-source-pair-localization-review.md) |
| [LF1–LF23](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch11-linear-forest-budget.md) | `109a26e0f3912989f2551167100f9eae3453a712ba91c834b52401774d028fd3` | [Spatial contributor](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/batch11-linear-forest-review.md) |
| [FM1–FM14](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch11-thermal-forest-monotonicity.md) | `1801fe626ea26b9468987012e895d2ce0f296adee7321df28356be42b38b7fd0` | [Linear contributor](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/batch11-thermal-forest-review.md) |
| [RU1–RU25](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch11-thermal-rooted-upper-attempt.md) | `2418655670e32545188839e91aeeaa62483851227b1473bb2d531ffc21263161` | [Linear contributor](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/batch11-thermal-rooted-upper-review.md) |
| [VO1–VO14](../work/batch11-positive-linear-optimization.md) | `fb3a172b9bb4442633a90827d2aceb3453db63c3ab8be39ce745699e925d7373` | [Thermal contributor](../msg/batch11-positive-linear-optimization-review.md) |

Six mathematical manuscripts retain exactly their reviewed bytes. RU's only subsequent change explicitly defines the variance and zero-response convention for a source-free physical component. Its reviewer checked that deleting precisely this new paragraph restores the original hash above, and appended a binding to final canonical SHA256 `47902575b97aae670731f1ccb5aa64db58e30d6e90ab50c81bd49f3a694b7aa3`. All formulas and conclusions are unchanged. The mathematical manuscripts retain their development-freeze headers; subsequent acceptance is recorded through the separate complete reviews and this table, without rewriting the proofs just to change a status label. No review of an old certificate or of a peer's trace input is counted as a review of a new deduction.

The [direction and intake record](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/batch11-direction-and-intake.md), [spatial development note](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/batch11-spatial-development-note.md), [spectral source audit](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/batch11-spatial-source-audit.md), [linear handoff](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/batch11-linear-development-note.md) and [thermal handoff](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/batch11-thermal-development-note.md) preserve the development choices, source limitations and failed routes. No historical novelty claim is based on an unsuccessful literature search.

## 10. Next bridge questions and publication boundary

The exact spatial task is now (B11.7) or an equivalent fixed-dilation lower growth estimate for the actual critical covariance. No further choice of finite diagonal observer geometry can improve (B11.3). Even if the spatial condition is proved, the physical deficit lower bridge remains separate.

The most concrete source-response continuation is to compare the actual deficit with the constrained precision energy \(\mathcal O(c,s)\) when cycles are present, or to prove a direct bound for the actual normalized positive thermal response. Forest identities supply an exact base class, and the new all-root failure specifies a cancellation that any proposed extension must preserve. A spanning-tree picture or a retained unnormalized current numerator does not supply that comparison.

The source-pair theorem also permits an attempt on macroscopically separated original marks, with both parity modes and channel error retained. Its error is absolute and must be compared quantitatively with any proposed lower bound. The long-pair experiment has a nonnegative deficit but no proved positive lower bound here. The original normalized positive-time even-response estimate is still open.

The starting publication is [batch 10 at 334fed705beb3628b100d100db9cda712b7ce2ee](https://github.com/TheorySwampland/ising-model/commit/334fed705beb3628b100d100db9cda712b7ce2ee). Its verified [receipt](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/publication-batch10.json) is now part of this batch. Publication selects only this unit's new files and five navigation files on the freshly read current main, with an expected-head nonforced update and preservation of every unselected local file. The resulting commit identifier is supplied by repository history and a later receipt, since it cannot be embedded in the commit that creates it.

No fixed pure-power normalization, all-mesh random-distribution limit, non-Gaussian continuum law, complete OS package or full Möbius covariance has been proved. No rigorous negation of that complete original assertion has been obtained. The seven proofs and their retained failures are a continuation checkpoint toward that unchanged objective.
