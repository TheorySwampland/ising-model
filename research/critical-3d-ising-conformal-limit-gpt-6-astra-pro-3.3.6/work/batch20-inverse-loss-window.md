# Original inverse-loss response: a single-deficit window and a geometric tail condition

Unit **Ising 3.3.6**, batch **20**, 2026-10-12 UTC. Development: source-loss research branch; integration: Lacia. The [separate nonauthor review](../msg/batch20-review-inverse-loss.md) records its checks and the adopted source depth. The complete original problem remains open.

## 1. Scope and notation

This note combines the finite ordered Wick increment already adopted in B19 NB with the actual homogeneous full-component response identity of P332 LNR. The result removes the separate subcritical fourth-error premise from the small-deficit contradiction scheme. It also gives an alternative tail estimate at a larger field: the required additional geometric input is a small *unnormalized susceptibility row* of components whose full deletion loss is small.

All underlying laws remain the original nearest-neighbor free Ising laws. The Gaussian source and critical normalization are

\[
w_R(x)=e^{-|x|^2/(2R^2)},\quad W_R=\sum_xw_R(x),\quad
X_R=\sum_xw_R(x)\sigma_x,\quad C_R=E_cX_R^2,
\quad\lambda_R=C_R/W_R,
\]
\[
d_R=\frac{3C_R^2-E_cX_R^4}{2C_R^2},\qquad
q_R^{\rm vol}=C_R/W_R^2.
\tag{IW1}
\]

The field variable below is homogeneous and is denoted by \(h=u/\sqrt{C_R}\). It is not NB's inhomogeneous tilt \(h w_R\). The latter supplies the critical Lee--Yang lower comparison only through the field domination explicitly used in LNR12.

Fix every real \(R\ge1\) and \(s>0\) for which

\[
\beta=\beta_R(s)=\beta_c-\frac{s}{6\lambda_R}\in(0,\beta_c).
\]

At this fixed subcritical temperature set

\[
V_{\beta,R}=E_\beta X_R^2,\quad
K_{\beta,R}=3V_{\beta,R}^2-E_\beta X_R^4,\quad
\epsilon_R(s)=K_{\beta,R}/(2C_R^2),\quad
D_R(s)=\chi(\beta)/\lambda_R.
\tag{IW2}
\]

For each \(y\), use the genuine independent zero-field currents with sources \(\varnothing\) and \(\{0\}\triangle\{y\}\). Let \(C_0^{12}\) be their complete positive union root component, including positive even counts. Its free induced-complement source-variance loss is

\[
r(C)=\frac{V_{\beta,R}-V_{\beta,R}^{\mathbb Z^3\setminus C}}{C_R},
\qquad
J_R(s)=\frac1{\lambda_R}\sum_yG_\beta(0,y)
 E^{\varnothing,\{0\}\triangle\{y\}}_\beta[r(C_0^{12})^{-1/2}].
\tag{IW3}
\]

The component contains 0, so its loss is at least 1; hence \(C_R^{-1}\le r\le1\). Thus \(J_R(s)<\infty\) for every fixed parameter pair. Write

\[
Q_R(s,u)=\frac{m_\beta(u/\sqrt{C_R})}{(u/\sqrt{C_R})\lambda_R}.
\tag{IW4}
\]

This notation keeps the normalized homogeneous response distinct from \(q_R^{\rm vol}\).

## 2. Raw fourth monotonicity fixes the thermal error at the original normalization

The finite ordered increment NB6 at order four states

\[
0\le E_KX^4-E_JX^4\le3(C_K^2-C_J^2)
\quad (J\le K,\ w\ge0).
\]

Consequently

\[
0\le K_J:=3C_J^2-E_JX^4\le K_K:=3C_K^2-E_KX^4.
\tag{IW5}
\]

Apply this on the same finite free box with the same restricted full Gaussian source, taking every physical coupling from \(\beta\) to \(\beta_c\). At fixed \(R,\beta\), free-state local convergence and the deterministic summable source tail pass both second and fourth moments. Therefore

\[
\boxed{0\le\epsilon_R(s)\le d_R\le1.}
\tag{IW6}
\]

Only the *raw* negative fourth cumulant is ordered. No monotonicity of \(K_{\beta,R}/(2V_{\beta,R}^2)\) is asserted. The original denominator \(2C_R^2\) is essential.

For completeness, the same finite inequality also gives

\[
\left[d_R-\frac32\{1-(V_{\beta,R}/C_R)^2\}\right]_+
\le\epsilon_R(s)\le d_R,
\tag{IW7}
\]

because the raw fourth-moment increment itself is nonnegative. The new results below only need the upper bound.

The source input is NB6, itself the nonnegative-source smearing of the Defect theorem at order four. The frozen Defect proof explicitly identifies its fourth-order pairing remainder with the negative fourth cumulant; this is within that theorem's actual ordered-coupling scope, not an additional higher-Ursell hypothesis.

## 3. The exact response estimates hold at every positive amplitude

LNR's finite identity and logarithmic estimate give, before the box limit,

\[
\operatorname{Cov}_{H,t\mathbf1}(\sigma_0,\sigma_y)
=G_{H,0}(0,y)E_{H,0}^{\varnothing,\{0\}\triangle\{y\}}
 [\mathcal R_{H,t\mathbf1}(C_0^{12})^2],
\]
\[
\mathcal R_{H,t\mathbf1}(C)^2
\le\min\{1,\exp[-t^2\Delta_C+t^4K_{H,R}/12]\}.
\]

Summing the covariance row and integrating \(0\le t\le u/\sqrt{C_R}\) requires only \(u>0\). The restriction \(u\ge2\) in LNR's presentation is not used in this finite calculation or its fixed-parameter passage. The domination is \(G_\beta(0,y)\), which is summable at the fixed subcritical parameter. Its source moments and complete-component law pass exactly as in LNR Section 3. Hence, for every finite \(u>0\),

\[
Q_R(s,u)\le\frac1{\lambda_R}\sum_yG_\beta(0,y)
 E\left[\frac1u\int_0^u
 \min\{1,e^{-rv^2+\epsilon_R(s)v^4/6}\}\,dv\right].
\tag{IW8}
\]

The lower comparison LNR12 also uses no positive lower cutoff on \(u\): critical source Lee--Yang gives \(E_R(u)\ge(1+d_Ru^2/3)^{-1}\), and the actual homogeneous MCF comparison, including its case \(sQ_R\ge1\), gives

\[
\boxed{Q_R(s,u)\ge\frac1{1+s+d_Ru^2/3}.}
\tag{IW9}
\]

Each thermodynamic passage precedes any choice of an \(R\)-dependent field. No homogeneous infinite-volume partition quotient is introduced.

In particular, whenever \(\epsilon_R(s)u^4/6\le T\),

\[
Q_R(s,u)\le\frac{e^T\sqrt\pi}{2u}J_R(s),
\qquad
J_R(s)\ge\frac{2e^{-T}}{\sqrt\pi}
\frac{u}{1+s+d_Ru^2/3}.
\tag{IW10}
\]

## 4. A single-deficit lower requirement for the inverse-loss row

Take \(d=d_R>0\) and choose the finite field

\[
u_d=(3/(2d))^{1/4}.
\]

By IW6, \(\epsilon_R(s)u_d^4/6\le1/4\), while \(d u_d^2/3=\sqrt{d/6}\). Substitution into IW10 gives

\[
\boxed{
d_R J_R(s)^4\ge
\frac{24}{e\pi^2}\,
\frac1{(1+s+\sqrt{d_R/6})^4}.
}
\tag{IW11}
\]

The constant \(T=1/4\) maximizes \(T^{1/4}e^{-T}\) in the vanishing-deficit limit with \(s\) fixed. No optimality among all uses of the full Laplace row is asserted.

If only the stated \(u\ge2\) version of LNR is adopted, IW11 is already valid for \(d_R\le3/32\), which includes every eventual collapsing-deficit family. Section 3 gives the short all-amplitude extension used here.

A convenient all-parameter corollary is

\[
\boxed{
d_R\big[(1+s)J_R(s)\big]^4\ge c_0,
\qquad c_0=\frac{24}{e\pi^2(1+1/\sqrt6)^4}>0.
}
\tag{IW12}
\]

Thus an actual-model bound \((1+s_R)J_R(s_R)\le M\) on all sufficiently large real scales would give \(\liminf_R d_R\ge c_0/M^4\). There is a sharper implicit version: if \(J_R(s)\le M\), then \(y=d_R^{1/4}\) obeys

\[
(1+s)y+y^3/\sqrt6\ge (24/(e\pi^2))^{1/4}/M.
\tag{IW13}
\]

The right side does not constitute a proved upper bound on \(J_R\). IW11--13 impose necessary inverse-loss growth when a small original deficit is hypothesized.

The full susceptibility gives a separate, exact restriction. Its usual scalar derivative bound implies

\[
\chi(\beta)\ge[6(\beta_c-\beta)]^{-1},
\qquad J_R(s)\ge D_R(s)\ge1/s.
\tag{IW14}
\]

Suppose a proposed quartic-window scheme chooses \(u_R\le A d_R^{-1/4}\) and seeks \(J_R=o(u_R)\) while \(s_R\to0\). It necessarily requires

\[
s_Ru_R\to\infty,\qquad d_R^{1/4}=o(s_R).
\tag{IW15}
\]

If the aim is merely \(J_R\le B u_R\), the corresponding necessary statement is only \(s_R\ge B^{-1}A^{-1}d_R^{1/4}\); strict little-o must not be asserted in this weaker situation. The algebraic window \(d_R^{1/4}\ll s_R\ll1\) is nonempty when \(d_R\to0\). This compatibility does not supply the missing row upper bound. Thermal transfer still requires its true \(s_RQ_R<1\) denominator; replacing \(Q_R\) by \(D_R\) cannot verify it, because \(s_RD_R\ge1\).

## 5. A low-loss tail allows a larger field without a quartic-error cap

For \(0<\rho\le1\), retain the same unnormalized physical row and define

\[
F_R(s,\rho)=\frac1{\lambda_R}\sum_yG_\beta(0,y)
 P_\beta^{\varnothing,\{0\}\triangle\{y\}}(r<\rho),
\]
\[
J_R^{\ge\rho}(s)=\frac1{\lambda_R}\sum_yG_\beta(0,y)
 E_\beta^{\varnothing,\{0\}\triangle\{y\}}
 [r^{-1/2}\mathbf1_{\{r\ge\rho\}}].
\tag{IW16}
\]

If \(\epsilon_R(s)u^2\le3\rho\), then for every \(0\le v\le u\) and \(r\ge\rho\),

\[
-rv^2+\epsilon_R(s)v^4/6
\le-(r-\rho/2)v^2\le-rv^2/2.
\]

Use the trivial bound 1 on \(r<\rho\), and integrate the Gaussian on the other event. IW8 gives

\[
\boxed{Q_R(s,u)\le F_R(s,\rho)
 +\frac{\sqrt{\pi/2}}{u}J_R^{\ge\rho}(s).}
\tag{IW17}
\]

This is not an application of the uniform \(\epsilon u^4\) budget: its field condition is \(\epsilon u^2\le3\rho\). Choosing

\[
u^2=3\rho/d_R
\]

is admissible by IW6. Combining IW9 and IW17 gives

\[
\boxed{
\frac1{1+s+\rho}
\le F_R(s,\rho)
 +\sqrt{\frac{\pi d_R}{6\rho}}J_R^{\ge\rho}(s).
}
\tag{IW18}
\]

In particular, whenever the positive part on the right below is nonzero,

\[
d_R\ge\frac{6\rho}{\pi[J_R^{\ge\rho}(s)]^2}
 \left[\frac1{1+s+\rho}-F_R(s,\rho)\right]_+^2
\ge\frac{6\rho^2}{\pi D_R(s)^2}
 \left[\frac1{1+s+\rho}-F_R(s,\rho)\right]_+^2.
\tag{IW19}
\]

The last inequality uses \(J_R^{\ge\rho}\le D_R/\sqrt\rho\). If \(J_R^{\ge\rho}=0\), IW18 makes that positive part zero, so no division is needed.

This identifies a concrete stronger geometric task. Let \(\mathbb P_{\beta,R}^{\chi}\) be the probability law obtained by choosing \(y\) with probability \(G_\beta(0,y)/\chi(\beta)\), then using the same source-current law. Then

\[
F_R(s,\rho)=D_R(s)\mathbb P_{\beta,R}^{\chi}(r<\rho).
\tag{IW20}
\]

For example, \(F_R\le\theta/(1+s+\rho)\), with fixed \(0<\theta<1\), requires

\[
\mathbb P_{\beta,R}^{\chi}(r<\rho)
\le\frac{\theta}{D_R(s)(1+s+\rho)}
\le\frac{\theta s}{1+s+\rho}.
\tag{IW21}
\]

A fixed positive probability of a large-loss component does not pay this small-loss tail. If IW21 and an actual \(J_R^{\ge\rho}\le M\) were proved, IW19 would give the precise conditional bound
\[
 d_R\ge\frac{6\rho(1-\theta)^2}
 {\pi M^2(1+s+\rho)^2}.
\]
A uniform positive floor of order \(M^{-2}\) additionally requires \(\rho\) bounded below, \(s\) bounded above, and a fixed \(\theta<1\). At present the needed original row and tail upper estimates are not established.

Using only \(F_R\le\sqrt\rho J_R\) in IW18 returns an inverse-fourth-power requirement after optimizing \(\rho\). Thus the exponent change reflects additional control of the real deletion-loss distribution; it is not obtained for free from the inverse half moment.

## 6. Why radius escape alone cannot supply the loss tail

The following auxiliary statement concerns actual deterministic deletions in the original physical laws; its nonvanishing-probability use in a current mixture remains separate.

Let \(P\) be any finite vertex set, of size \(n\), and delete it with all its incident edges. Uniformly over \(0<\beta\le\beta_c\),

\[
\frac{V_{\beta,R}-V_{\beta,R}^{\mathbb Z^3\setminus P}}{C_R}
\le(96\beta_c+8)\,\frac{n\lambda_R}{W_R}.
\tag{IW22}
\]

Here is a direct proof. Put \(v_R(x)=\sum_yG_c(x-y)w_R(y)\). The covariance sequence \(G_c\) is positive definite and the lattice Gaussian has nonnegative Fourier transform, so their convolution is positive definite; hence \(v_R(x)\le v_R(0)\). Reflection symmetry gives the elementary estimate

\[
v_R(x)=w_R(x)\sum_yG_c(y)w_R(y)\cosh(x\cdot y/R^2)
\ge w_R(x)v_R(0).
\]

Consequently

\[
C_R=\sum_xw_R(x)v_R(x)\ge W_{R/\sqrt2}v_R(0),
\quad v_R(0)\le2^{3/2}\lambda_R,
\quad\lambda_R\ge2^{-3/2}.
\tag{IW23}
\]

The two Gaussian mass inequalities follow from the exact Poisson alias formula; the last also uses the diagonal lower bound \(C_R\ge W_{R/\sqrt2}\).

Now decrease every edge incident to \(P\) from \(\beta\) to zero on finite free boxes. Finite Lebowitz, including repeated labels, bounds each source-variance derivative by

\[
\operatorname{Cov}(X_R^2,\sigma_u\sigma_v)
\le2v_R(u)v_R(v)\le2v_R(0)^2.
\]

There are at most \(6n\) such physical edges. After their deletion the \(P\)-spins are independent and contribute at most \(n\) to the source variance. At fixed \(R,P\), the same summable-source passage as NB therefore gives

\[
V_{\beta,R}-V_{\beta,R}^{\mathbb Z^3\setminus P}
\le12\beta_c n v_R(0)^2+n
\le(96\beta_c+8)n\lambda_R^2,
\]

which is IW22 after division by \(C_R=\lambda_RW_R\).

Take the straight lattice path from 0 to \(n_R e_1\), where \(n_R\asymp L_RR\) and \(L_R\ge1\). Since \(W_R\asymp R^3\), IW22 implies

\[
r_{\beta,R}(P_R)\le C L_R a_R,
\qquad a_R:=\lambda_R/R^2.
\tag{IW24}
\]

On any actual scale family on which \(a_R\to0\), choose \(L_R\to\infty\) with \(L_Ra_R\to0\). These actual deletions then have radius divided by \(R\) tending to infinity while their original-normalized full source-variance loss tends to zero. No power exponent is assumed: \(a_R\to0\) is the explicit branch premise. Nothing here claims it for the unresolved alternative branch.

These paths even belong to the support of the genuine source-current component law at each fixed subcritical parameter. On a finite box containing the path, prescribe current 1 to vanish on all incident edges, prescribe current 2 to have count one on every path edge and zero on every other incident edge, and leave the exterior as two vacuum currents. This gives exactly the source pair \(\{0,n_Re_1\}\), with union root component equal to \(P_R\). If \(m\le6|P_R|\) is the incident-edge count, elementary finite-current factorization and the bound \(Z_H^\varnothing/Z_{H\setminus P_R}^\varnothing\le e^{\beta m}\) give probability at least

\[
\beta^{n_R}e^{-2\beta m}>0.
\tag{IW25}
\]

The same fixed-path positive lower bound survives the subcritical complete-component passage. Its decay in path length is explicit. It supplies no positive scale-uniform mass under \(\mathbb P^{\chi}_{\beta,R}\), and hence is not a counterexample to a possible averaged tail theorem IW21. It rules out a deterministic radius-to-macroscopic-loss implication for the actual component support on the stated branch.

OE bounds the actual susceptibility endpoint's observation-scale lower tail by \(CR^2hC_N\), and at thermal distance \(s/(6\lambda_R)\) places its quantile at least at order \(R/\sqrt s\), using the adopted comparison \(\lambda_R\asymp C_R^{\rm cutoff}\). The path test at that radius has

\[
r_{\beta,R}(P_R)\le C a_R/\sqrt{s_R}.
\tag{IW26}
\]

Thus in the explicit regime \(s_R\to0\) and \(a_R^2=o(s_R)\), even the OE escape radius does not enforce a positive loss pointwise. For a simultaneous collapsing-deficit family, the algebraic restrictions \(d_R^{1/4}=o(s_R)\) and \(a_R^2=o(s_R)\) can both hold; for example \(s_R=\max\{d_R^{1/8},a_R\}\) has them when \(d_R,a_R\to0\). The missing ingredient is mass/thickness/capacity under the original susceptibility-weighted source-current law, or a direct full-normalizer response estimate.

## 7. The automatic magnetic-temperature window is incompatible with the single-deficit quartic window

This is a quantitative obstruction to a specific natural scheme, requiring no additional exponent, one-arm rate, or positive Binder floor.

MUI27 supplies an unconditional relative magnetization/pressure transfer when the thermal distance \(\tau_R=\beta_c-\beta_R\) obeys \(0<\tau_R\le K h_R\), for a fixed \(K<\infty\), as \(h_R\to0\). In the unchanged present normalization,

\[
\tau_R=\frac{s_R}{6\lambda_R},\qquad h_R=\frac{u_R}{\sqrt{C_R}},
\qquad\boxed{s_R\le6K u_R\sqrt{q_R^{\rm vol}}.}
\tag{IW27}
\]

Combine this with IW14. For every such fixed \(K>0\),

\[
\boxed{
\frac{J_R(s_R)}{u_R}
\ge\frac1{s_Ru_R}
\ge\frac1{6K u_R^2\sqrt{q_R^{\rm vol}}}.
}
\tag{IW28}
\]

Suppose that the quartic error is paid solely by IW6, through \(d_Ru_R^4\le A\) with fixed \(A<\infty\). Then

\[
\boxed{
\frac{J_R(s_R)}{u_R}
\ge\frac1{6K\sqrt A}
 \sqrt{\frac{d_R}{q_R^{\rm vol}}}
\longrightarrow\infty.
}
\tag{IW29}
\]

The last limit is the already adopted MR20 all-real-scale theorem \(d_R/q_R^{\rm vol}\to\infty\). Hence all three of the following cannot coexist on the original scale family:

* the automatic fixed-ratio temperature window \(\tau_R\le K h_R\);
* a bounded single-critical-deficit quartic budget \(d_Ru_R^4\le A\);
* an inverse-loss upper estimate \(J_R(s_R)=O(u_R)\).

The obstruction is in fact present before replacing the exact logarithmic certificate by \(J_R/u_R\). Let \(\mathcal B_R^{\log}\) be the full right side of IW8. Since \(r\le1\) and \(\epsilon_R\ge0\), for \(u_R\ge1\),

\[
\mathcal B_R^{\log}(s_R,u_R)
\ge\frac{c_1}{u_R}D_R(s_R)
\ge\frac{c_1}{6K\sqrt A}
 \sqrt{\frac{d_R}{q_R^{\rm vol}}}\to\infty,
\quad c_1=\int_0^1e^{-v^2}\,dv>0.
\tag{IW30}
\]

This diverging *upper certificate* is not a lower bound on the actual magnetic response. It proves that improving only the inverse-moment estimate within these three windows cannot close the desired upper response.

If one instead controls the actual subcritical error \(\epsilon_R(s_R)u_R^4\le A\), without replacing it by \(d_R\), IW28 shows precisely what a successful \(J_R\le B u_R\) would require:

\[
\boxed{\epsilon_R(s_R)\le36K^2B^2A\,q_R^{\rm vol}.}
\tag{IW31}
\]

For \(\epsilon_R>0\), this follows from \(u_R^2\le\sqrt{A/\epsilon_R}\) and IW28; for \(\epsilon_R=0\), the conclusion is immediate. Since \(d_R/q_R^{\rm vol}\to\infty\), this is a genuine extra thermal suppression of the raw fourth deficit, far beyond the upper comparison \(\epsilon_R\le d_R\). By IW7, it requires an original-normalized variance change satisfying

\[
1-(V_{\beta_R,R}/C_R)^2
\ge\frac23(d_R-\epsilon_R)
=\frac23d_R(1-o(1)).
\tag{IW32}
\]

No such simultaneous temperature/deficit statement is proved here.

The broader MUI criterion \(\tau_R U(h_R)/h_R\to0\) is not excluded. Writing \(K_R=\tau_R/h_R\), a bounded \(J_R/u_R\) inside \(d_Ru_R^4\le A\) requires \(K_R\ge c\sqrt{d_R/q_R^{\rm vol}}\). Therefore use of that broader automatic envelope with vanishing relative error would require at least

\[
U(h_R)\sqrt{d_R/q_R^{\rm vol}}\longrightarrow0.
\tag{IW33}
\]

Qualitative \(U(h)\to0\) does not supply this rate along the original schedule. Alternatively one must prove the true nonlinear thermal denominator directly, rather than using the automatic \(\tau_R=O(h_R)\) window. These are explicit ways a future argument could leave the obstructed scheme.

## 8. Source and limitation

The new steps are IW6, the single-deficit optimization IW11--15, the loss-sublevel split IW17--21, the deterministic actual-model path test IW22--26, and the incompatible automatic-window budget IW27--33. The basic full-normalizer identity, critical homogeneous lower response, scalar susceptibility derivative, and Wick increment are credited inputs.

Source reading:

* Own B19 `work/batch19-native-nonlinear-response.md`: complete file read, specifically NB5--6, NB14--17, NB23--24 and its fixed-source passage.
* P332 `work/log-normalizer-inverse-deletion-loss.md` at `7ba29d5ef91d706ed84c3a845880e4b312dd9a67`: complete main read. Its predecessor MCF/EFNR sources are adopted only at the explicit LNR/NB source depth, not newly independently recertified here.
* P338 `work/thermal-observation-escape-batch-14.md` and P339 `work/magnetic-upper-input.md` at the same fixed commit: complete mains read. OE is used only for the stated observation-scale comparison, MUI for interpreting the exact positive-field denominator.
* Defect `work/wick-increment-comparison.md`: the branch author read the finite theorem, complete finite derivation and canonical passage at historical pin `11f4cb071a9f4fc96087f31676fd34b64c152979`. Root and the independent reviewer read the current fixed pin `7ba29d5ef91d706ed84c3a845880e4b312dd9a67`. The reviewer directly compared both: they have identical content, Git blob `8adf595f9eb316e9908855e0260afdfddfed08c1`. The fourth-order raw-cumulant scope is explicit. The branch author did not independently reprove the normalized clock premise; root read that complete finite clock proof separately.

No positive original Binder floor is proved without the displayed new row/tail upper conditions. The path construction has only fixed-parameter positive support, not a uniform current-mixture probability. No pure-power normalization, full-field uniqueness, conformal covariance, or resolution of the original joint target is claimed. The separate review records the finite derivations, actual laws, normalization, limit order and stated conditional bounds. The [batch intake](../input/batch20-intake.md) distinguishes direct source reading from adopted antecedents.


Direct repository links: [NB](batch19-native-nonlinear-response.md), [MR](batch15-spatial-magnetic-response.md), [LNR](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/log-normalizer-inverse-deletion-loss.md), [OE](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/thermal-observation-escape-batch-14.md), [MUI](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/magnetic-upper-input.md), [Wick increment](../../critical-3d-ising-conformal-limit-defect/work/wick-increment-comparison.md).
