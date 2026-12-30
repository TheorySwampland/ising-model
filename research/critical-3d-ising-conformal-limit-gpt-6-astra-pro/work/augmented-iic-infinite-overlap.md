# Infinite overlap of two independent augmented current IICs

Written 2026-10-07, unit **Ising 3.3.1**. Research checkpoint: [`030e67a8e1ca0061371c8052e3cebebd818759fa`](https://github.com/TheorySwampland/ising-model/commit/030e67a8e1ca0061371c8052e3cebebd818759fa). The original three-dimensional non-Gaussian conformal scaling-limit problem remains open.

For the prescribed critical nearest-neighbor free Ising state on `Z^3`, two independent components, each formed from **one original current IIC and one independent sourceless current**, have infinitely many common vertices with probability at least `1/2048`. The roots may be any fixed vertices. The proof combines the established augmented one-target identity, the finite two-target current inequality, actual critical bubble divergence, and the Fourier infrared bound. It does not assume a two-point power law.

The probability estimate is obtained from finite observation sets and a uniform second-moment comparison. The conclusion is about four currents in total. Its relation to the physical two-current fourth cumulant and to a source growing at the observation scale is specified in Section 8.

Sources and versioned provenance are recorded in [the source record](../input/sources/augmented-iic-infinite-overlap.json). The [independent review](review-augmented-iic-infinite-overlap.md) checks the written proof. The finite two-target inequality and the bubble-divergence theorem are inherited results. No bibliographic priority claim is made.

## 1. State, current laws, and theorem

Let

\[
 G(z)=\langle\sigma_0\sigma_z\rangle_{\beta_c}^{\rm free},
 \qquad G(a,b)=G(b-a),\qquad
 \Lambda_R=[-R,R]^3\cap\mathbb Z^3,
 \qquad B_R=\sum_{z\in\Lambda_R}G(z)^2.
 \tag{AO1}
\]

Every radius and cube side length below is a positive integer unless stated otherwise. The sums observe the same infinite-volume state; they are not correlations computed in a Gibbs measure on `Lambda_R`.

Write `mu_A` for the original current law with even source set `A`, obtained by exhausting finite free boxes, and `mu_{x infinity}` for Panis's local current IIC rooted at `x`. Set

\[
 Q_x=\mu_{x\infty}\otimes\mu_\varnothing,
 \qquad \mathbb Q_{x,y}=Q_x\otimes Q_y.
 \tag{AO2}
\]

Under `mathbb Q_{x,y}`, all four currents are independent. Let `C_x` be the component of `x` in the sum of the first IIC current and its vacuum, and `C_y'` the component of `y` in the other such sum. Membership always means a finite positive-support path in the indicated total current. A root belongs to its own component.

**Theorem 1.** For every fixed `x,y in Z^3`, including `x=y`,

\[
 \boxed{\mathbb Q_{x,y}\bigl(|C_x\cap C_y'|=\infty\bigr)
 \ge \frac1{2048}.}
 \tag{AO3}
\]

Here infinite overlap means infinitely many common vertices. No connectedness of the intersection or probability-one assertion is included. The constant does not depend on the fixed root pair, while the observation radius used to approach it may depend on that pair.

The one-target input is [fixed-target localization, (IF4)](iic-fixed-target-localization.md):

\[
 Q_x(z\in C_x)=G(x,z).
 \tag{AO4}
\]

The minimal growth input is [Duminil-Copin--Panis, arXiv:2404.05700v2, Theorem 1.8](https://arxiv.org/html/2404.05700v2): `B_R -> infinity` for the actual critical covariance in dimension three. Its derivation (1.35)--(1.41) was read, including the unsquared lower inequality in Theorem 1.3. The stronger peer estimate `B_R >= c log(2+R)` is used only for the optional scale interpretation in Section 7.

## 2. Two-target occupation with the current law and limit order retained

For fixed vertices `x,z,w`, put

\[
 q_x(z,w)=Q_x(z,w\in C_x).
\]

The required upper bound is

\[
 \boxed{q_x(z,w)\le
 G(z,w)\bigl(G(x,z)+G(x,w)\bigr).}
 \tag{AO5}
\]

We give its finite origin and the local passage to the IIC law. This is the full positive support of a sourced current plus an independent vacuum; there is no averaging over source positions in (AO5).

### Finite source inequality

On a finite free zero-field ferromagnetic graph `Gamma`, write `Q_Gamma^{A,B}=mu_{Gamma,A} tensor mu_{Gamma,B}` and give every spin correlation the same finite-graph subscript. For distinct source vertices `x,p` with positive normalizer, the inequality is

\[
 G_\Gamma(x,p)\,
 Q_\Gamma^{xp,0}(x\leftrightarrow z,\ x\leftrightarrow w)
 \le G_\Gamma(x,z)G_\Gamma(z,w)G_\Gamma(w,p)
 +G_\Gamma(x,w)G_\Gamma(z,w)G_\Gamma(z,p).
 \tag{AO6}
\]

This is [Aizenman--Duminil-Copin, arXiv:1912.07973v4, Proposition A.3, (A.11)](https://arxiv.org/html/1912.07973v4). Its finite component calculation (A.12)--(A.16) and the peer [growing-window pair-source proof, Section 4](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/growing-window-pair-source-iic.md) were independently reconstructed as follows.

Initially take four distinct marks in the source pair's connected positive-coupling component. If either target is outside that component, both sides of (AO6) are zero and the claim is immediate. Let `H={z <-> w}` and resolve the entire component `C_w=T` while `z` is outside `T`. Under two vacua write

\[
 \rho_T=Q_\Gamma^{0,0}(C_w=T),\qquad
 a_T=\frac{G_{\Gamma\setminus T}(x,z)}{G_\Gamma(x,z)},\qquad
 b_T=\frac{G_{\Gamma\setminus T}(z,p)}{G_\Gamma(z,p)}.
\]

A numerator is zero if a displayed source is deleted. GKS gives `0 <= a_T,b_T <= 1`. The complete-component record forces all crossing current counts to vanish. Its connected interior partition is the same in the four laws, and the exterior partitions give the exact masses

\[
 Q_\Gamma^{xz,0}(C_w=T)=\rho_Ta_T,\quad
 Q_\Gamma^{0,zp}(C_w=T)=\rho_Tb_T,\quad
 Q_\Gamma^{xz,zp}(C_w=T)=\rho_Ta_Tb_T.
\]

The zero conventions also include records containing `x` or `p`. Summing `a_Tb_T >= a_T+b_T-1` over `T` and taking complements proves

\[
 Q_\Gamma^{xz,zp}(H)
 \le Q_\Gamma^{xz,0}(H)+Q_\Gamma^{0,zp}(H)
       -Q_\Gamma^{0,0}(H).
\]

Switching preserves the total-current two-hit event and gives

\[
 Q_\Gamma^{xp,0}(x\leftrightarrow z,\ x\leftrightarrow w)
 =\frac{G_\Gamma(x,z)G_\Gamma(z,p)}{G_\Gamma(x,p)}
   Q_\Gamma^{xz,zp}(H).
\]

The one-hit identity evaluates the first two terms on the preceding right-hand side. Dropping the nonnegative two-vacuum term proves (AO6). This argument uses a component partition and spin GKS; it does not posit positive association of current supports.

If `z=w`, (AO6) follows from the one-hit identity with a harmless factor two. If a target equals `x` or `p`, one summand is the corresponding one-hit mass and the other is nonnegative. A disconnected finite graph can be restricted to the positive-coupling component of the source pair. Thus no division by a zero source normalizer occurs.

### Local passage

Fix `x,z,w,p` and a finite box `Lambda_s` containing the three observation marks. Bound the event of both connecting paths lying in this box by the global event in (AO6). Exhaust the outer free boxes `Gamma` at this fixed `s,p`. The event on the left is local, and all spin terms on the right converge to their infinite free values.

Next send `p` to infinity along the regular-annulus subsequence used in the proof of (IF4). [Panis, arXiv:2406.15243v1](https://arxiv.org/html/2406.15243v1), Definition 5.2(P2) and Theorem 5.3 supply, simultaneously for this fixed finite set of marks,

\[
 \frac{G(z,p)}{G(x,p)}\longrightarrow1,\qquad
 \frac{G(w,p)}{G(x,p)}\longrightarrow1.
\]

Panis's Theorem 3.1 gives the same local IIC law along that subsequence. The local left-hand probability therefore has the upper bound in (AO5). Finally let `s` increase to infinity. The events increase to the two-target global event, because finitely many finite connecting paths fit in some finite box. This proves (AO5).

Only local events were passed through a weak current limit. A fixed target pair was retained through the outer-box and remote-source limits. Once (AO5) is an inequality for the specified IIC law for every pair of lattice vertices, it may be summed over any finite observation cube and that cube may subsequently grow. This order assumes no convergence theorem uniform for a growing target set.

## 3. A positive-definite cube estimate for the bubble row sums

Set `K(z)=G(z)^2`. This is nonnegative and positive definite. One direct realization uses two independent critical spin configurations: `eta_z=sigma_z sigma_z'` has mean zero and covariance `E eta_z eta_w=K(z-w)`.

For `Q_n={0,...,n-1}^3`, put

\[
 V_n=\left\|\sum_{z\in Q_n}\eta_z\right\|_2^2
 =\sum_{u\in\mathbb Z^3}
   \prod_{i=1}^3(n-|u_i|)_+\,K(u).
\]

For every integer `R >= 1`, displacement counting gives

\[
 V_R\le R^3B_R,\qquad
 V_{4R}\ge(2R)^3B_{2R}.
\]

Partition `Q_{4R}` into exactly `4^3=64` translates of `Q_R`. The `L^2` triangle inequality and translation invariance give `sqrt(V_{4R}) <= 64 sqrt(V_R)`. Independence between the blocks is not required. Consequently

\[
 \boxed{B_{2R}\le512 B_R.}
 \tag{AO7}
\]

For the finite symmetric matrix `A_R=(K(z-w))_{z,w in Lambda_R}`, define its maximal row sum by

\[
 B_R^*=\sup_{z\in\Lambda_R}\sum_{w\in\Lambda_R}K(z-w).
\]

All displacements lie in `Lambda_{2R}`, so

\[
 \boxed{B_R^*\le B_{2R}\le512B_R.}
 \tag{AO8}
\]

This deliberately nonoptimal constant is sufficient. The estimate uses only nonnegativity, positive definiteness, and translation invariance of `K`. In dimension `d`, the same integer-cube argument gives `B_{2R} <= 8^d B_R`.

## 4. Critical Fourier density and a square-summable fixed shift

We need the Fourier infrared bound here. A pointwise estimate on the spatial function alone does not justify the following difference estimate.

Use normalized Haar measure `d lambda(k)=(2pi)^{-3} dk` on the three-dimensional torus. For `beta < beta_c`, exponential decay gives a nonnegative Fourier density `f_beta`, with Fourier coefficients `G_beta(z)`. Aizenman--Duminil-Copin v4, Section 5.2, (5.7)--(5.14), gives

\[
 0\le f_\beta(k)\le\frac{C}{\mathscr E(k)},\qquad
 \mathscr E(k)=2\sum_{i=1}^3(1-\cos k_i),
 \qquad \beta_c/2\le\beta<\beta_c.
\]

The constant is uniform in this interval. The majorant is integrable in dimension three and behaves as `C |k|^{-2}` near zero.

For each fixed `z`, `G_beta(z)` increases to the critical free correlation `G(z)`. This may be checked without a critical Fourier-series assertion: finite free correlations are continuous in `beta`, increase with the domain, and their two increasing suprema over `beta < beta_c` and over free boxes commute. Therefore the spectral measures `f_beta d lambda` converge weakly to the measure whose Fourier coefficients are `G(z)`. Testing against continuous nonnegative functions passes the common integrable majorant to this measure. It follows that

\[
 G(z)=\int e^{ik\cdot z}f_c(k)\,d\lambda(k),\qquad
 0\le f_c(k)\le\frac C{\mathscr E(k)}\quad\text{a.e.}
 \tag{AO9}
\]

In particular the critical spectral measure is absolutely continuous and has no additional zero-mode atom. This is a passage of measures. It does not assert pointwise convergence of the nonsummable critical Fourier series, which the cited source explicitly distinguishes from its subcritical statement.

For a fixed `h in Z^3`, define

\[
 L_h=\sum_{z\in\mathbb Z^3}|G(z-h)-G(z)|^2.
\]

The function `(exp(-ik.h)-1) f_c(k)` is in `L^2`. Indeed, for `h != 0` and `H=||h||_infinity >= 1`, its squared absolute value is bounded by a constant times

\[
 \min\{1,H^2|k|^2\}|k|^{-4}.
\]

The integral near zero is bounded by

\[
 C\int_0^1\min\{1,H^2r^2\}r^{-2}\,dr\le C'H.
\]

The remainder of the torus contributes a bounded amount. Plancherel applied to this difference, rather than to `G` itself, proves

\[
 \boxed{L_h<\infty,\qquad L_h\le C\|h\|_\infty\ (h\ne0),
 \qquad L_0=0.}
 \tag{AO10}
\]

The constant depends only on the prescribed critical model. Bubble divergence is consistent with (AO10): `G` need not be square summable for any fixed difference of its translates to be square summable.

## 5. First and second moments in one observation cube

Translate the first root to zero and put `h=y-x`. On `Lambda_R`, set

\[
 a_z=G(z),\quad b_z=G(z-h),\quad
 B_R^h=\sum_{z\in\Lambda_R}b_z^2,\quad
 T_R=\sum_{z\in\Lambda_R}a_zb_z,\quad
 N_R=|C_0\cap C_h'\cap\Lambda_R|.
\]

Independence of the two augmented IICs and (AO4) give exactly

\[
 \boxed{E_{\mathbb Q_{0,h}}N_R=T_R.}
 \tag{AO11}
\]

The fixed-shift estimate yields, directly in the finite Euclidean vector space indexed by `Lambda_R`,

\[
 |T_R-B_R|\le\sqrt{B_RL_h},\qquad
 |\sqrt{B_R^h}-\sqrt{B_R}|\le\sqrt{L_h}.
 \tag{AO12}
\]

Since `h` is fixed and `B_R -> infinity`,

\[
 \frac{T_R}{B_R}\longrightarrow1,\qquad
 \frac{B_R^h}{B_R}\longrightarrow1.
 \tag{AO13}
\]

For the second moment, independence and (AO5) give

\[
 \begin{aligned}
 E N_R^2
 &=\sum_{z,w\in\Lambda_R}q_0(z,w)q_h(z,w)\\
 &\le\sum_{z,w\in\Lambda_R}
       K(z-w)(a_z+a_w)(b_z+b_w)\\
 &=2\sum_z a_zb_z\sum_wK(z-w)
   +2\sum_{z,w}K(z-w)a_zb_w\\
 &\le 2B_R^*\bigl(T_R+\sqrt{B_RB_R^h}\bigr).
 \end{aligned}
 \tag{AO14}
\]

The last cross-term estimate is the elementary Schur bound. Explicitly, Cauchy--Schwarz with weights `K(z-w)` bounds that term by

\[
 \left(\sum_{z,w}K(z-w)a_z^2\right)^{1/2}
 \left(\sum_{z,w}K(z-w)b_w^2\right)^{1/2}
 \le B_R^*\sqrt{B_RB_R^h}.
\]

Both indices range over the same finite cube. The diagonal terms `z=w` are included in the bound. Combining (AO8), (AO13), and (AO14) proves

\[
 \boxed{\limsup_{R\to\infty}
 \frac{E N_R^2}{(E N_R)^2}\le2048.}
 \tag{AO15}
\]

Thus divergence of the mean is accompanied by the needed uniform asymptotic second-moment comparison.

## 6. From the finite moments to infinite overlap

Fix a nonnegative integer `m`. Cauchy--Schwarz on the event `N_R > m` gives

\[
 T_R\le m+
 \sqrt{E N_R^2\,\mathbb Q_{0,h}(N_R>m)}.
\]

Since `T_R -> infinity`, (AO15) implies

\[
 \liminf_{R\to\infty}\mathbb Q_{0,h}(N_R>m)
 \ge\frac1{2048}.
\]

The counts `N_R` increase to the extended count `N_infinity=|C_0 cap C_h'|`. Consequently

\[
 \mathbb Q_{0,h}(N_\infty>m)
 =\lim_{R\to\infty}\mathbb Q_{0,h}(N_R>m)
 \ge\frac1{2048}.
\]

Now let `m` increase to infinity. Continuity of probability for the decreasing events `{N_infinity > m}` proves (AO3). This second limit is what establishes infinitely many common vertices. An infinite first moment alone was not used as a probability argument. No zero-one law or one-endedness theorem enters the proof.

## 7. What the finite-radius comparison controls

There is a useful quantitative version before either count limit. Put `s_R=sqrt(L_h/B_R)`. If `s_R < 1`, then (AO12)--(AO14) give

\[
 T_R\ge(1-s_R)B_R,\qquad
 E N_R^2\le2048(1+s_R)B_R^2.
\]

For every real `u >= 0`, the same Cauchy--Schwarz argument therefore gives

\[
 \boxed{\mathbb Q_{0,h}(N_R>u B_R)
 \ge \frac{(1-s_R-u)_+^2}{2048(1+s_R)}.}
 \tag{AO16}
\]

The right-hand side is informative when the actual bubble is large compared with `L_h`. This condition is automatic as `R` grows for each fixed `h`; it is not a uniform statement with `R` comparable to the root separation.

For an optional explicit sufficient scale, the equal-standing unit 3.3.3 proves

\[
 B_R\ge c\log(2+R)
\]

in [critical-bubble-hardy-growth.md, Theorem 1, (H2)](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/critical-bubble-hardy-growth.md). Its author proof, Section 2's truncated Hardy estimate and Section 3's summation of the unsquared Duminil-Copin--Panis inequality, was read and reconstructed; its [independent review](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-critical-bubble-hardy-growth.md) records the source audit. At the read checkpoint `fe57bfc53363cba0fb62087e1971d67d8dead930`, the author and review blobs are respectively `fc7b6a9e885b49b49d32bb7dbfece789aa22b1da` and `1ac8e108bdd66cf4eb26aabae48a1ec70af15276`.

Together with (AO10), this optional result gives `s_R^2 <= C ||h||_infinity / log(2+R)` for nonzero `h`. Ensuring a specified small error from these estimates alone may require an observation radius exponential in the root separation. This is an explanation of the proven bound's scale; no exponential lower requirement on the model's true overlap radius is asserted. The proof of (AO3) uses only `B_R -> infinity` and remains independent of the stronger peer estimate.

## 8. Relation to the original-current and deletion questions

The current laws distinguish the new conclusion from the remaining interfaces.

| Object | Current law | Proven use here |
| --- | --- | --- |
| One augmented IIC root component | `mu_{x infinity} tensor mu_0` | Exact one-target value and two-target upper bound |
| The two components in (AO3) | Two independent copies of the preceding law | Four-current infinite overlap with positive probability |
| Original IIC root component | `mu_{x infinity}` | Its occupation is at most the augmented occupation; no matching lower bound is supplied |
| Common-root union in the older bridge analysis | `mu_{0 infinity} tensor mu_{0 infinity}` | A different two-sourced-IIC object, with the older stated power-law and end-structure premises |
| Native finite deletion sample | Positive endpoint mixture of `mu_{ab} tensor mu_0` on the current induced graph | Requires finite growing-source geometry and its induced variance loss |

The earlier [original-IIC mass note](../../critical-3d-ising-conformal-limit/work/original-iic-mass.md), (7)--(12), assumes a two-sided power law with exponent `1 < p <= 3/2`. Its original-current occupation lower comparison permits a square-summable original occupation profile. The augmented two-target estimate above cannot supply the missing lower first moment for that original component.

The earlier [IIC bridge-growth note](../../critical-3d-ising-conformal-limit/work/iic-bridge-growth.md), (1)--(4), obtains a lower occupation bound for the common-root union of two original IICs under its stated hypotheses. Its passage from finite component records uses uniqueness of that union's infinite component. Its resulting four-original-current overlap expectation is a different quantity from (AO11), and it has no inherited augmented two-target upper bound. These earlier files were read at `731a34cea511eda2cdbad84cda6fa59755af6209`, blobs `a63f368541d9fe45a83dd43c8c8f766b6209ea0c` and `dba904802a069600c56ac96cd636d5b48e14950a`, respectively. They remain read-only.

Two specific gaps remain between (AO3) and the original non-Gaussian scaling-limit problem.

**First, the fourth-cumulant event uses two original sourced currents.** For four distinct finite sources, the switching representation is

\[
 -U_4(x,p,y,q)
 =2G(x,p)G(y,q)\,
 P^{xp,yq}(x\leftrightarrow y\text{ in }n_1+n_2).
 \tag{AO17}
\]

The comparison in Aizenman--Duminil-Copin v4, (3.13), has the direction

\[
 P^{xp,yq}(x\leftrightarrow y\text{ in }n_1+n_2)
 \le
 P^{xp,yq,0,0}
 \bigl(C_{n_1+n_3}(x)\cap C_{n_2+n_4}(y)\ne\varnothing\bigr).
 \tag{AO18}
\]

A lower bound on the augmented right-hand probability does not lower-bound the physical left-hand probability. Removing the two added vacua from a lower bound would require an additional theorem. The earlier original-IIC mass note also gives a finite-tree calculation, (13), excluding a graph-uniform positive comparison between original and augmented one-target occupation. It does not refute a comparison using further structure of the full critical lattice.

**Second, the source and observation scales have not been matched.** The theorem fixes the roots, takes the IIC law with the source partners already at infinity, and then expands the observation cube. The prescribed magnetic source in the deletion problem grows on one common scale, with its finite endpoints spread over that scale. Equation (AO16) supplies no bound at that common scale from current inputs. Global overlap far outside the weighted source support also need not remove a fixed fraction of its variance.

This distinction remains present in the native deletion representation even though one finite deletion sample itself uses a sourced current plus a vacuum. The required event is a macroscopic induced-variance loss on the actual sequentially deleted graph. No comparison from the four-current overlap count to that loss, and no estimate uniform over the needed growing sources and deletion histories, has been established here.

As a dimension check, the minimal bubble-divergence input of Duminil-Copin--Panis also holds in dimension four. The cube argument has constant `8^d`, and a fixed Fourier shift is still square summable there. The augmented one-target identity in that dimension is already Panis v1, Proposition 3.2(ii). Thus the same second-moment mechanism applies while [Aizenman--Duminil-Copin v4, Theorem 1.2 and its Ising specialization in Section 1.3](https://arxiv.org/html/1912.07973v4) establish Gaussian scaling limits. The particular fixed-root augmented-overlap property proved here therefore cannot by itself distinguish a non-Gaussian macroscopic field.

The new result closes a fixed-root augmented geometric probability statement. Further work toward the original problem must address the physical-current transfer or the growing-source variance-capture interface just identified.
