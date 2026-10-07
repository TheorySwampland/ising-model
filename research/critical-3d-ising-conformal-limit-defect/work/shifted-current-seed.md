# Conditional occupation from the shifted current seed

Research date: 2026-10-08. The model is the prescribed homogeneous three-dimensional nearest-neighbor critical free state. The four source profiles are fixed, nonzero, nonnegative, smooth, and compactly supported, with pairwise disjoint supports. The first profile is additionally radial and nonincreasing about a fixed physical center. Its source normalization is unchanged throughout.

## Result

Write
\[
w_{i,R}(x)=b_R f_i(x/R),\qquad
M_i=\sum_xw_{i,R}(x)\sigma_x,\qquad
F_i(z)=\langle M_i\sigma_z\rangle,
\]
where \(b_R>0\) is arbitrary, and
\[
f_1(u)=\varphi(|u-u_0|_2)
\]
for a fixed radial nonincreasing bump. Let \(\Omega_R\) be any finite hub window containing the positive support of \(w_{1,R}\). Under the original four-source current mixture, let \(E_4\) denote joining of the two source pairs, and let \(N_{\Omega_R}\) count vertices of its joining component in \(\Omega_R\).

At each fixed \(R\), take free outer boxes to infinity before varying \(R\). Then
\[
\boxed{
\liminf_{\Lambda\uparrow\mathbb Z^3}
E_{\mathbf w,\Lambda}[N_{\Omega_R}\mid E_4]
\ge c\chi_R\ge c'R^{4/3},
}
\tag{1}
\]
where
\[
\chi_R=\sum_{\|x\|_\infty\le R}G(0,x)
\]
is the truncated susceptibility of the infinite critical state. This is an actual conditional-occupation lower bound. It assumes neither a positive limiting fourth cumulant nor convergence of any nonlocal current event.

The ordinary bubble satisfies \(B_{CR}:=\sum_{\|x\|_\infty\le CR}G(0,x)^2\le C'R\). Consequently,
\[
\boxed{
\frac{\liminf_\Lambda E_{\mathbf w,\Lambda}[N_{\Omega_R}\mid E_4]}
     {B_{CR}}
\ge cR^{1/3}\longrightarrow\infty.
}
\tag{2}
\]
Thus a bubble-sized upper divisor for this occupation is false in the actual critical model with these fixed smooth probes. The finite-tree calibration is not needed for this conclusion.

If \(|\Omega_R|\le CR^3\), even perfect knowledge of this conditional occupation cannot make the product-seed certificate nonzero after standardization: its value is at most \(C/R\) times \(\sqrt{\prod_i\operatorname{Var}(M_i)}\). The geometry restriction matters: this statement concerns windows containing the first source, and does not cover selected thin windows or windows disjoint from that source.

## The exact finite normalization

Use finite free boxes first. Put
\[
D^\Lambda=-\kappa_\Lambda(M_1,M_2,M_3,M_4),\qquad
C_{ij}^\Lambda=\langle M_iM_j\rangle_\Lambda,
\qquad
q^\Lambda(z)=-\kappa_\Lambda(\sigma_z,M_2,M_3,M_4)\ge0.
\]

The source-current mixture chooses the ordered source tuple with probability
\[
\frac{\prod_iw_{i,R}(x_i)\,
G^\Lambda(x_1,x_2)G^\Lambda(x_3,x_4)}
{C_{12}^\Lambda C_{34}^\Lambda},
\]
then samples two independent currents with those pair sources. Let \(\mathcal T_z^\Lambda\) denote the corresponding unnormalized mass of the event that the two source pairs and \(z\) belong to one union component. Switching gives
\[
D^\Lambda=2C_{12}^\Lambda C_{34}^\Lambda P_{\mathbf w,\Lambda}(E_4),
\qquad
c_R^\Lambda:=
E_{\mathbf w,\Lambda}[N_{\Omega_R}\mid E_4]
=\frac{2\sum_{z\in\Omega_R}\mathcal T_z^\Lambda}{D^\Lambda}.
\tag{3}
\]

The stronger part of the [fixed-pivot theorem](current-localization.md), with the four source weights contracted independently, is
\[
2\mathcal T_z^\Lambda\ge F_1^\Lambda(z)q^\Lambda(z).
\]
Consequently,
\[
\boxed{
c_R^\Lambda\ge
\frac{\sum_{z\in\Omega_R}F_1^\Lambda(z)q^\Lambda(z)}
     {\sum_xw_{1,R}(x)q^\Lambda(x)}.
}
\tag{4}
\]
The numerator has a moved first source. The probability law and denominator remain those of the original four sources. Equation (4) is homogeneous in the fourth deficit; it does not by itself force its amplitude.

All current probability normalizers are positive in sufficiently large connected boxes with positive lattice couplings and nonzero sources. The same finite inequality has an unnormalized formulation for degenerate graphs. At fixed \(R\), the limiting \(D\) is strictly positive by the already proved arbitrary-hub lower bound and positivity of the critical two-point function along finite lattice paths. This fixed-scale fact is much weaker than a nonzero normalized continuum deficit.

## Radial convolution lower bound

The model-specific step is the following unchanged-source estimate:
\[
\boxed{
F_1(z)\ge c_\varphi\chi_Rw_{1,R}(z)
\quad\hbox{for every lattice site }z
}
\tag{5}
\]
for all sufficiently large \(R\). The correlations in (5) belong to the infinite critical state; finite outer boxes are not asserted to satisfy its cubic-symmetry proof uniformly near their boundary.

Choose \(r_0>0\) with \(\varphi(2r_0)>0\), and choose a fixed \(\eta>0\) such that
\[
\sqrt3\eta\le\min\{r_0,2r_0/3\}.
\]
Write \(v=z-Ru_0\). Translation invariance gives
\[
F_1(z)=\sum_yG(y)b_R\varphi(|v-y|/R).
\]

If \(|v|<r_0R\), then every \(y\in Q_{\lfloor\eta R\rfloor}\) satisfies \(|v-y|\le2r_0R\). Hence
\[
\varphi(|v-y|/R)
\ge\varphi(2r_0)
\ge\frac{\varphi(2r_0)}{\varphi(0)}\varphi(|v|/R).
\tag{6}
\]
This handles the origin and the whole central region without division by \(v\).

If \(|v|\ge r_0R\), consider the group \(\mathcal G\) of all 48 signed coordinate permutations. For every \(y\), some \(g\in\mathcal G\) aligns a largest absolute coordinate of \(y\) with a largest absolute coordinate of \(v\), with matching signs. Thus
\[
v\cdot gy\ge \|v\|_\infty\|y\|_\infty
\ge |v||y|/3.
\]
For \(y\in Q_{\lfloor\eta R\rfloor}\), one has \(|y|\le2|v|/3\), so
\[
|v-gy|^2\le|v|^2+|y|^2-\tfrac23|v||y|
\le|v|^2.
\tag{7}
\]
Radial monotonicity gives \(w_{1,R}(z-gy)\ge w_{1,R}(z)\). This remains valid arbitrarily close to the support boundary; outside the positive support, the desired lower bound is zero.

Both the displacement cube and \(G\) are invariant under \(\mathcal G\). Averaging over the full group therefore yields
\[
\begin{aligned}
F_1(z)
&\ge \frac1{48}\sum_{g\in\mathcal G}
       \sum_{y\in Q_{\lfloor\eta R\rfloor}}
       G(y)w_{1,R}(z-gy)\\
&\ge \frac1{48}\chi_{\lfloor\eta R\rfloor}w_{1,R}(z).
\end{aligned}
\tag{8}
\]
The bound uses at least one inward image for each displacement; orbit stabilizers do not change the fixed group average. Combining (6) and (8) gives (5) with the smaller susceptibility.

To compare radii, let \(S_r=\sum_{x\in Q_r}\sigma_x\). Nonnegative correlations and covariance Cauchy–Schwarz give, for every translation \(t\),
\[
(r+1)^3\sum_{y\in Q_r}G(t+y)
\le\operatorname{Cov}(S_r,S_r\circ T_t)
\le\operatorname{Var}(S_r)
\le |Q_r|\chi_{2r}.
\tag{9}
\]
Cover \(Q_R\) with a fixed number, depending only on \(\eta\), of translates of cubes of radius \(r=\lfloor\eta R/3\rfloor\). Since \(2r\le\lfloor\eta R\rfloor\), equation (9) gives
\[
\chi_R\le C_\eta\chi_{\lfloor\eta R\rfloor}.
\]
Integer rounding only changes the lower threshold on \(R\) and the fixed constant. This completes (5) using stationarity, covariance positivity, nonnegative correlations, cubic symmetry, and the fixed radial profile. Neither a pointwise critical power nor a susceptibility lower bound enters this convolution step.

## Critical passage and the bubble comparison

Fix \(R\), all source weights, and \(\Omega_R\). Every quantity on the right of (4) is a finite spin-moment sum. Free-box moment convergence and the positive fixed-scale denominator give
\[
\liminf_{\Lambda\uparrow\mathbb Z^3}c_R^\Lambda
\ge
\frac{\sum_{z\in\Omega_R}F_1(z)q(z)}{D}.
\]
Since \(\Omega_R\) contains the positive support of \(w_{1,R}\), positivity and (5) imply
\[
\sum_{z\in\Omega_R}F_1(z)q(z)
\ge c_\varphi\chi_R\sum_z w_{1,R}(z)q(z)
=c_\varphi\chi_R D.
\tag{10}
\]
This proves the first inequality in (1). There is no need to pass a conditional current event or its component law to an infinite-volume limit.

The all-scale bound \(\chi_R\ge cR^{4/3}\) is credited to the neighboring [susceptibility proof](../../critical-3d-ising-conformal-limit/work/susceptibility-bound.md). Its complete derivation, primary-source scope, and fixed-state normalization were independently checked in [susceptibility-growth-audit.md](../msg/susceptibility-growth-audit.md). Its inputs are MMS, the ordinary infrared bound, and [Duminil-Copin–Panis, Theorem 1.3](https://arxiv.org/html/2404.05700v2) at \(\beta_c\). The radius truncates the infinite-state covariance; it does not change the Gibbs state to a finite-box law. The stronger audited strict growth refinement is unnecessary for (1)–(2).

The same ordinary infrared bound gives \(B_{CR}\le C'R\). Combining it with (10) proves (2). The object ruled out is a bubble-only upper bound for the entire joining-component occupation in these source-containing windows. This does not rule out a useful bound for a different intersection observable or a window excluding the source.

## Conditioned endpoint spread

The same argument controls the collision-conditioned first source itself. Define directly from critical spin moments
\[
\pi_R(z)=\frac{w_{1,R}(z)q(z)}{D}.
\tag{10a}
\]
This is a probability distribution because \(q\ge0\) and \(D=\sum_z w_{1,R}(z)q(z)\). In finite boxes it is exactly the first-source marginal conditioned on \(E_4\); its critical limit follows through these finite spin expressions, without passing the current event.

The pointwise bounds \(2\mathcal T_z^\Lambda\ge F_1^\Lambda(z)q^\Lambda(z)\) and \(\mathcal T_z^\Lambda\le D^\Lambda/2\) give \(F_1(z)q(z)\le D\) after the fixed-\(R\) volume limit. On the positive support of \(w_{1,R}\), (5) therefore yields
\[
\boxed{
\pi_R(z)\le\frac{w_{1,R}(z)}{F_1(z)}
\le\frac{C}{\chi_R},
\qquad
\sum_z\pi_R(z)^2\le\frac{C}{\chi_R}\le CR^{-4/3}.
}
\tag{10b}
\]
At a zero source weight, \(\pi_R(z)=0\), so no quotient is needed. Thus two independent draws from this conditioned endpoint marginal coincide with probability at most \(C/\chi_R\). This is a source-biased marginal estimate; it proves neither macroscopic endpoint separation nor a lower bound on the fourth-deficit amplitude.

The subsequent [endpoint diffusion theorem](endpoint-diffusion.md) strengthens this marginal control for all four fixed smooth probes: for every \(\varepsilon>0\), \(\|\pi_{i,R}\|_\infty\le C_\varepsilon R^{-3+\varepsilon}\), and every ball of radius \(R^{1-\delta}\) has uniformly vanishing mass. Its proof uses translation invariance and smooth interpolation of the unchanged source weights and does not need radial monotonicity.

## Product seed with the exact occupation divisor

Now assume additionally \(|\Omega_R|\le CR^3\), and put
\[
L_R^\Lambda=\sum_{z\in\Omega_R}\prod_iF_i^\Lambda(z),
\qquad
V_*=\sqrt{\prod_i\langle M_i^2\rangle}.
\]
The product part of the localized theorem and (3) give, in each finite box,
\[
D^\Lambda\ge\mathcal C_R^\Lambda:=
\frac{2L_R^\Lambda}{c_R^\Lambda}.
\tag{11}
\]
No approximation to the occupation divisor is made here.

The previously proved positive-probe covariance estimate is
\[
\sup_zF_i(z)^2\le C_i\frac{\chi_R}{R^3}\langle M_i^2\rangle,
\]
with fixed-ratio susceptibility constants absorbed for the four fixed tests. Hence
\[
L_R:=\lim_\Lambda L_R^\Lambda
\le C\frac{\chi_R^2}{R^3}V_*.
\]
Together with (1), this proves
\[
\boxed{
\limsup_{\Lambda\uparrow\mathbb Z^3}
\frac{\mathcal C_R^\Lambda}{V_*}
\le C\frac{\chi_R}{R^3}
\le\frac CR.
}
\tag{12}
\]
The last step uses only \(\chi_R\le CR^2\). It bounds the product certificate with its actual conditional occupation, rather than a certificate weakened by a generic second-moment majorant. No convergence of that occupation is assumed. Every subsequential limiting divisor obeys the same conclusion.

This ceiling does not apply to a thinner or disjoint hub window, to the actual fourth deficit, or to the stronger numerator \(\sum F_1q\) in (4). It shows that the stronger localized theorem supplies a necessary source-path occupation cost that the product numerator cannot overcome in this geometry.

## Transport and the remaining amplitude

The shifted seed also implies the sharp finite source-transport inequality
\[
Q(a,b,c,d)\ge G(a,z)Q(z,b,c,d).
\tag{13}
\]
It follows immediately from \(T_z\le Q(a,b,c,d)/2\). In the normalized joining probability, the coefficient is \(G(a,z)^2\), because its source-pair normalization changes. The independent [transport proof](../msg/shifted-source-transport.md) and [review](../msg/shifted-source-transport-review.md) retain these denominators.

At criticality, a source move across distance \(O(R)\) therefore costs only \(cR^{-2}\), rather than the exponential cost from repeated nearest-neighbor moves. However, GKS shows that all positive transport hierarchies starting from exact repeated-label deficits close to the already bounded arbitrary-hub envelope. They do not create an additive source term for the unknown fourth deficit. The operator inequality behind (4) is likewise homogeneous: a large eigenvalue forces a large occupation divisor, not an absolute fourth-cumulant amplitude.

The new actual-model conclusions are the unchanged radial-source convolution bound, the conditional occupation growth (1), the critical bubble obstruction (2), and the exact-divisor product ceiling (12). A nonzero continuum fourth cumulant remains unresolved.

The later [joint-source theorem](joint-endpoint-geometry.md#source-containing-occupation) removes the radial-profile restriction at an arbitrarily small power loss: \(c_R\ge c_\varepsilon R^{-\varepsilon}\chi_R\), and the exact-divisor product certificate is at most \(C_\varepsilon R^{-1+\varepsilon}\) after standardization. The [component escape theorem](collision-component-escape.md) also supplies the actual critical component-set law and convergence of each fixed-window occupation expectation. The sharper radial bounds above keep their advantage of no power loss.

## Verification

The complete finite operator calculation and radial argument are recorded in [shifted-seed-operator.md](../msg/shifted-seed-operator.md). The separate [written review](../msg/shifted-seed-operator-review.md) passed the radial proof, normalization, ordered volume passage, enlarged source-containing window, and exact-divisor product ceiling in both that note and this canonical text. The research lead independently checked the endpoint-spread corollary and its collision-conditioned source law. The susceptibility and source-transport inputs have their own repository-backed reviews. No numerical scan, assumed double-current FKG property, thermal monotonicity of fourth cumulants, or fitted exponent is used.
