# Gaussian-source comparison along logarithmic scale

Date: 2026-10-07. Unit: Ising 3.3.3. The model is the original three-dimensional nearest-neighbor, unit-coupling, zero-field critical free Ising state specified in [the problem](../input/problem.md). Every scale below is an actual real \(N\ge1\).

Using the actual integer-translation balance of Ising 3.3.2, this note proves a fourth-defect upper bound for its complete lattice dissipation and uniform comparison of the original Gaussian log-MGF deficit and Binder defect along logarithmic scale. The proof uses a common deterministic source envelope at the original variance normalization. It does not assume a comparison of Binder defects at different Gaussian widths.

The exact lattice balance, positive-source convexity and covariance inequalities are imported and reconstructed below, with fixed source [091f624db172fa13f313a83af0057b9e04fabb20](https://github.com/TheorySwampland/ising-model/commit/091f624db172fa13f313a83af0057b9e04fabb20). Their construction and priority belong to their sources. The optional surviving-pair response consequence in §4 also follows directly from the already published AP36 bound; its first proof is not attributed to the new logarithmic comparison.

No signed macroscopic dissipation budget, positive limiting Binder defect, fixed-power full-field limit or special conformal covariance is proved.

## 1. Source audit and exact adoption

No mathematical obstruction was found in the new RD1–RD41 lattice dissipation calculation, the GS1–GS12 sign-gap analysis, or the finite-history and response statements H1–H35, with their stated imports. They give actual source identities and useful uniform error bounds. They do not provide the missing signed macroscopic response, a positive limiting fourth defect, or the original fixed-power full-field condition.

The complete main files and their independent reviews were read:

| Main source in Ising 3.3.2/work | Git blob |
|---|---|
| [lattice-deficit-dissipation.md](https://github.com/TheorySwampland/ising-model/blob/091f624db172fa13f313a83af0057b9e04fabb20/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/lattice-deficit-dissipation.md) | 787a49a5d5a88e361ecab75806f2f246ed63573f |
| [gaussian-dissipation-sign-gap.md](https://github.com/TheorySwampland/ising-model/blob/091f624db172fa13f313a83af0057b9e04fabb20/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/gaussian-dissipation-sign-gap.md) | 7efc506510c3527211e8311af8ddf42653f2c97a |
| [true-deletion-horizon.md](https://github.com/TheorySwampland/ising-model/blob/091f624db172fa13f313a83af0057b9e04fabb20/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/true-deletion-horizon.md) | b3821c8aba4263f28fd7b7e0d9e748d979b0797a |
| [review-lattice-deficit-dissipation.md](https://github.com/TheorySwampland/ising-model/blob/091f624db172fa13f313a83af0057b9e04fabb20/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-lattice-deficit-dissipation.md) | e711b9dc417b930ede5fb650c61b39a76333d9cb |
| [review-gaussian-dissipation-sign-gap.md](https://github.com/TheorySwampland/ising-model/blob/091f624db172fa13f313a83af0057b9e04fabb20/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-gaussian-dissipation-sign-gap.md) | f52a4a6538bf8f18e8b9fcd1ba6c6c357e4531c9 |
| [review-true-deletion-horizon.md](https://github.com/TheorySwampland/ising-model/blob/091f624db172fa13f313a83af0057b9e04fabb20/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-true-deletion-horizon.md) | 32b25db90d51e6dfcaaf61d1229bd0c48c3af815 |
| [review-nineteenth-batch-root.md](https://github.com/TheorySwampland/ising-model/blob/091f624db172fa13f313a83af0057b9e04fabb20/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-nineteenth-batch-root.md) | f555b0722dd541691ed00ce419be2eacd26ecc05 |

Also read: the complete fourth-cumulant-matrix-and-field-comparison.md (0737ca3d32e3fbb2078b86e61830b2560bdb92c7); uniform-real-tilt-cumulant-control.md §§1–3, UC1–UC15 (270f374874618814535de6ba772aaec37ca1dda6); finite-tilt-endpoint-response.md §§1–2 and the specific adopted operator identity (415f7e1f84f41b008b0abd9bc1652aef60f71051); and gaussian-pinning-residual.md's precise AP5–AP8 and AP36–AP39 hypotheses and proof scope (0c6f58edae860f97418ff68417417b3cfd7210f9). A fresh reconstruction of every historical input to AP36 is not claimed.

The original unit-2 annealed-defect-deletion.md was fully read at f245ef496b4de1c8fba44871c6b1f1f2afa9163c, blob be85bd3cfddb178eba4159f32a548f4b1445fdb7. Its positive complete-component activity exchange supplies the original unnormalized defect supermartingale and true-history loss estimates. It does not supply deterministic defect domain monotonicity.

The primary [Ding–Song–Sun v3](https://arxiv.org/html/2107.09243v3), Corollary 1.3 and its finite signed-field range were reopened. The Loewner deduction is valid: differentiate the scalar covariance maximum at zero along every signed field vector to obtain the fourth-cumulant PSD matrix; its exact two-pin Schur complement gives the opposite-pin versus aligned-pin covariance ordering; adding two pins realizes any fields H>=|h|. This is a separate quadratic-form deduction, not promotion of entrywise order to Loewner order.

## 2. What the exact original-source balance proves

Write \(E_0\) for the specified critical free state and \(G(x,y)=E_0\sigma_x\sigma_y\). For a real summable source \(r\), set \(M_r=\sum_x r(x)\sigma_x\); the sum is bounded by \(\|r\|_1\). A real field \(h\in\ell^1\) means the actual density \(e^{M_h}/E_0e^{M_h}\), and every tilted covariance below subtracts its actual field-dependent means.

Throughout,
\[
w_N(u)=e^{-|u|^2/(2N^2)},\quad
V_N=\langle w_N,Gw_N\rangle,\quad
b_N=V_N^{-1/2},\quad f_N=b_Nw_N,\quad X_N=M_{f_N}.
\]
\[
H_N(z)=z^2/2-\log E_0 e^{zX_N},\quad
B_N=-\kappa_4(X_N)>0,\quad
D_N(z)=z^2-z\partial_z\log E_0 e^{zX_N}.
\]
For integer translations, \((\tau_xr)(u)=r(u-x)\), set \(\delta_i=\tau_{e_i}-I\) and \(\Delta_d=\sum_i(\tau_{e_i}+\tau_{-e_i}-2I)\). The original lattice dissipation and normalization coefficient are
\[
\begin{aligned}
\mathscr D(h)
&=\sum_{i=1}^3\int_0^1
\left\{
\operatorname{Var}_0(M_{\delta_i h})
-\operatorname{Var}_{(1-t)h+t\tau_{e_i}h}(M_{\delta_i h})
\right\}\,dt,\qquad h\ge0,\\
\lambda_N&=N^2\sum_{i=1}^3\operatorname{Var}_0(M_{\delta_i f_N}).
\end{aligned}
\]
All interpolating fields are nonnegative; the tested differences may be signed. The positive-field covariance theorem makes \(\mathscr D(h)\ge0\). The functions \(f_N\) and their scale derivatives belong to \(\ell^1\), locally uniformly in N, so the source derivatives used below exist. The strictly positive finite-scale bound \(B_N\ge2\sum_x f_N(x)^4>0\) follows from the ordinary four-point defect sign with repeated labels.

The imported RD32–RD34 balance is
\[
\partial_{\log N}H_N(z)
=\lambda_ND_N(z)-N^2\mathscr D(|z|f_N)+\epsilon_N(z),
\qquad |\epsilon_N(z)|\le C N^{-2}|z|^4B_N.
\tag{A1}
\]
The normalization compensation has the positive sign. Opposite translation Bregman remainders combine into one integral with weight one; no extra factor two is present. The actual source residual is
\[
r_N=N^2(\Delta_c-\Delta_d)f_N
-\langle f_N,G N^2(\Delta_c-\Delta_d)f_N\rangle f_N.
\]
It is exactly source-orthogonal. The strict Gaussian envelope width \(1<\alpha<\sqrt2\) supplies \(r_N/f_N\in L^2(\nu_N)\), where \(\nu_N=f_NGf_N\); an envelope at width exactly \(\sqrt2N\) alone would not prove this.

The two main terms in (A1) remain uncontrolled in their difference. For \(z\ne0\), their exact difference is
\[
z^2\operatorname{Cov}_{\nu_N}
\left(|u|^2/N^2,\,
1-\frac{E_{zf_N}\sigma_u}{z(Gf_N)(u)}\right)-\epsilon_N(z).
\tag{A2}
\]
At z=0 the identity extends by continuity. Cubic reflection makes both factors even. Positivity of the endpoint operator does not assign a sign to this centered-to-constant pairing.

GS12, if separately proved for a countable set of nonzero tilts accumulating at zero, would give full convergence of this one variance-normalized Gaussian-source scalar law. It permits its limiting Binder defect to vanish. It does not give all Schwartz cylinders or a fixed pure-power normalization.

## 3. Lattice dissipation and logarithmic comparison

The following consequence uses only the verified RD source calculus, UC11–UC13 and the ordinary covariance bound. It is an interface consequence, without a priority claim over the historical archive.

**Theorem.** There is a constant C, independent of every real N>=1 and real z, such that
\[
0\le N^2\mathscr D(|z|f_N)\le C|z|^4B_N,\qquad
0\le\lambda_N\le C,
\tag{A3}
\]
\[
|\partial_{\log N}H_N(z)|\le C|z|^4B_N.
\tag{A4}
\]

### 3.1 The finite signed-test input and the quartic source comparison

For a finite zero-field ferromagnet, put \(\mathcal B(a,b,c,d)=-\kappa_4(M_a,M_b,M_c,M_d)\). DSS Corollary 1.3 says that \(\operatorname{Cov}_{sv}(\sigma_x,\sigma_y)\) attains its maximum at s=0 for every signed vector v. Its second derivative therefore gives \(\mathcal B(\delta_x,\delta_y,v,v)\ge0\). Contracting the fixed marks against two nonnegative sources a,b gives \(\mathcal B(a,b,v,v)\ge0\). All repeated labels remain in these derivatives.

Thus the raw positive-source quartic functional \(\mathcal B(g,g,g,g)\) is nonnegative and has Hessian
\[
D^2\mathcal B(g,g,g,g)[r,r]=12\mathcal B(g,g,r,r)\ge0
\quad(g\ge0,\ r\text{ signed}).
\]
It is convex on the positive cone. Its fourth root \(\mathfrak q(g)\) is subadditive there: if \(A=\mathfrak q(g)>0\), \(B=\mathfrak q(h)>0\), then
\[
\mathcal B\!\left(\left(\frac{g+h}{A+B}\right)^{\otimes4}\right)
\le\frac{A}{A+B}\mathcal B((g/A)^{\otimes4})
+\frac{B}{A+B}\mathcal B((h/B)^{\otimes4})=1.
\]
Homogeneity gives \(\mathfrak q(g+h)\le A+B\). Nonzero positive sources have positive quartic value, for example by the repeated diagonal contribution \(2\sum g_x^4\). Zero sources are immediate.

The ordinary finite Lebowitz four-point sign, including repeated labels, separately gives \(\mathcal B(\delta_x,\delta_y,\delta_u,\delta_v)\ge0\). Consequently \(\mathfrak q\) is coordinatewise monotone for nonnegative sources. This is a fourth-order statement; it does not use the withdrawn actual-spectator inequality at higher orders.

Finite free-volume limits and source \(\ell^1\) cutoffs pass these properties to the fixed infinite state. Integer translation invariance then gives
\[
\mathfrak q(p*g)\le\mathfrak q(g)
\tag{A3a}
\]
for a probability convolution p. To justify a countable convolution, assign the omitted probability tail to the identity translation; the resulting finite mixtures converge in \(\ell^1\). The fourth cumulant is continuous there because bounded spins bound every magnetization by its \(\ell^1\) norm.

In particular the unnormalized interpolation obeys the exact same-scale comparison
\[
\mathcal B(g_{N,i,t}^{\otimes4})\le B_N,\qquad
g_{N,i,t}=(1-t)f_N+t\tau_{e_i}f_N.
\tag{A3b}
\]
This follows directly from quartic convexity and translation invariance, without a comparison of Binder defects at different Gaussian widths. The bound needed for the signed difference below uses a larger common source envelope; that envelope's quartic comparison is also at the original normalization.

### 3.2 The common envelope keeps the original \(b_N=V_N^{-1/2}\)

Write \(\delta_i f=\tau_{e_i}f-f\). A Gaussian first derivative and a bounded spatial shift give one fixed positive envelope
\[
u_N=C_0V_N^{-1/2}w_{\sqrt2N}
\]
with
\[
0\le g_{N,i,t}\le u_N,\qquad
|N\delta_i f_N|\le u_N
\]
uniformly in i, t in [0,1], and N>=1. To see the second statement, integrate the first derivative along the unit shift; a polynomial times a shifted Gaussian is absorbed by any fixed strictly larger Gaussian width.

Here is the complete quartic envelope comparison. Set
\[
p_N(y)=\frac{w_N(y)}{\sum_xw_N(x)}.
\]
Completing the square gives the exact lattice identity
\[
(p_N*w_N)(u)
=w_{\sqrt2N}(u)
\frac{\sum_y e^{-|y-u/2|^2/N^2}}
     {\sum_y e^{-|y|^2/(2N^2)}}.
\tag{A3c}
\]
The numerator and denominator are between \(cN^3\) and \(CN^3\), uniformly over the center u/2 and every real N>=1. For the lower bound count the lattice points in a cube of side comparable to N centered at u/2, where each weight is bounded below. An ordinary Gaussian shell sum gives the upper bound. Consequently
\[
u_N=C_0b_Nw_{\sqrt2N}\le C_1(p_N*f_N),\qquad
\mathfrak q(u_N)^4\le C_1^4\mathfrak q(p_N*f_N)^4
\le C_1^4B_N.
\tag{A3d}
\]
The factor is \(b_N\) throughout. There is no \(b_{\sqrt2N}\), no ratio \(B_{\sqrt2N}/B_N\), and no assumption of a positive limiting Binder defect in (A3d).

For completeness, with \(v_i=\operatorname{Var}_0(M_{\delta_i f_N})\),
\[
\operatorname{Var}_0(M_{g_{N,i,t}})=1-t(1-t)v_i\ge\tfrac12,\qquad
\operatorname{Cov}_0(M_{g_{N,i,t}},M_{\delta_i f_N})
=(t-\tfrac12)v_i.
\tag{A3e}
\]
Indeed the two translated variances are one and their covariance is nonnegative, so \(0\le v_i\le2\). The difference-envelope bound and the covariance variance comparison below further give \(v_i\le CN^{-2}\). For the tested source \(N\delta_i f_N\), the covariance in (A3e) has an extra factor N and is generally \(O(N^{-1})\). Neither of these directions is declared exactly orthogonal. No projection or re-normalization of \(g_{N,i,t}\) is needed in the next step.

### 3.3 UC11 uses every signed test, without a centering hypothesis

Here is the finite Loewner step used below. In an auxiliary zero-field graph choose distinct connected marks a,b, set \(g=G_{ab}\in(0,1)\), \(u_i=G_{ia}\), \(v_i=G_{ib}\), and let \(D^{ab}_{ij}=-\kappa_4(\sigma_i,\sigma_j,\sigma_a,\sigma_b)\). Section 3.1 gives \(D^{ab}\succeq0\). On the marked coordinates and the other coordinates W,
\[
D^{ab}_{\{a,b\},\{a,b\}}=2g
\begin{pmatrix}1&g\\g&1\end{pmatrix},\qquad
D^{ab}_{W,\{a,b\}}=2g(u\ v).
\]
Let \(C^\pm\) be the covariance on W given \((\sigma_a,\sigma_b)=(1,\pm1)\). Zero-field spin flip gives
\[
E_\pm\sigma_i=\frac{u_i\pm v_i}{1\pm g},\qquad
E_\pm\sigma_i\sigma_j
=\frac{G_{ij}\pm G_{ijab}}{1\pm g}.
\]
Subtracting these actual means from the second moments shows that the Schur complement of the marked block is
\[
D^{ab}_{W,W}
-\frac{2g}{1-g^2}
\{uu^\mathsf T+vv^\mathsf T-g(uv^\mathsf T+vu^\mathsf T)\}
=\frac{1-g^2}{2}(C^- - C^+)\succeq0.
\]
For any prescribed fields \(H_i\ge|h_i|\) on an arbitrary finite ferromagnet, add marks a,b with couplings \(J_{ia}=(H_i+h_i)/2\), \(J_{ib}=(H_i-h_i)/2\), and a positive finite edge ab. The enlarged zero-field graph remains ferromagnetic and \(0<g<1\). Its opposite pins induce h and its aligned pins induce H on the original vertices. The displayed Schur comparison proves \(C_H\preceq C_h\). In particular \(0\le h\le H\) gives \(C_H\preceq C_h\preceq G\). No assertion \(C_h\preceq G\) for arbitrary mixed-sign h is made.

Write \(C_h\) for the covariance at the actual tilt h, with its actual means subtracted. Applying this finite Loewner comparison gives \(C_{zu}\preceq C_{zg}\preceq G\) for \(0\le g\le u\), z>=0. Separately, DSS gives nonnegative entries of \(G-C_{zu}\). Therefore, for every signed r with \(|r|\le u\),
\[
0\le r^\mathsf T(G-C_{zg})r
\le r^\mathsf T(G-C_{zu})r
\le u^\mathsf T(G-C_{zu})u.
\tag{A3f}
\]
The middle-to-last comparison first replaces r by |r| and then uses \(|r|\le u\). The scalar Lee–Yang product for \(U=M_u\),
\[
E e^{zU}=e^{g_uz^2/2}\prod_j(1+a_jz^2),\qquad
\mathfrak q(u)^4=12\sum_j a_j^2,
\]
with \(g_u\ge0\), \(a_j\ge0\) and \(\sum_j a_j<\infty\), gives
\[
\operatorname{Var}_0U-\operatorname{Var}_{zu}U
=2z^2\sum_j a_j^2\frac{3+a_jz^2}{(1+a_jz^2)^2}
\le \frac{z^2}{2}\mathfrak q(u)^4.
\tag{A3g}
\]
The Gaussian factor cancels, and the series is dominated on fixed real-tilt intervals by \(6z^2\sum a_j^2\). This proves precisely UC11. It is a covariance comparison for arbitrary signed r; it has no source-orthogonality assumption. Spin flip treats negative z.

All these bounds pass at fixed N,z through finite sources and free volumes with the original \(b_N\) retained. The spin sums and exponential tilts are bounded at every fixed \(\ell^1\) source. Translation invariance is used only in the actual infinite state, after this passage.

Apply UC11 with positive tilt source \(g_{N,i,t}\), signed tested source \(N\delta_i f_N\), and tilt |z|:
\[
0\le
\operatorname{Var}_0(M_{N\delta_i f_N})
-\operatorname{Var}_{|z|g_{N,i,t}}(M_{N\delta_i f_N})
\le C z^2B_N.
\]
The integrand of \(\mathscr D(|z|f_N)\) has the additional factor \(z^2/N^2\). Sum the three integrals to obtain the first part of (A3).

For its second part,
\[
\lambda_N=\sum_i\operatorname{Var}_0(M_{N\delta_i f_N})
\le3\operatorname{Var}_0(M_{u_N})\le C.
\]
For the last bound, use (A3d) and nonnegative covariance entries:
\[
\operatorname{Var}_0(M_{u_N})
\le C_1^2\operatorname{Var}_0(M_{p_N*f_N})
\le C_1^2.
\]
The second inequality is the ordinary \(L^2\) triangle inequality,
\[
\|M_{p_N*f_N}\|_2
\le\sum_xp_N(x)\|M_{\tau_xf_N}\|_2
=\sum_xp_N(x)=1.
\]
Countable sums pass in \(\ell^1\) and in spin \(L^2\). This step uses the original stationary law and the original variance-one source; it needs no Gaussian-width variance ratio. RD31 gives \(D_N(z)\le |z|^4B_N/6\). Combining these bounds with (A1) proves (A4).

The Lee–Yang representation also gives, for all real z,
\[
\frac{B_Nz^4}{24[1+z^2\sqrt{B_N/12}]}
\le H_N(z)\le\frac{B_Nz^4}{24}.
\tag{A5}
\]
The upper bound follows termwise from \(x-\log(1+x)\le x^2/2\); the lower is RD40. Since \(B_N\le2\), (A4) implies
\[
|\partial_{\log N}\log H_N(z)|\le C(1+z^2),\qquad z\ne0.
\tag{A6}
\]
At each fixed N the source map is smooth in \(\ell^1\), so its local moment Taylor expansion can be differentiated in N. Divide (A4) by z^4 and take z to zero at that fixed N:
\[
|\partial_{\log N}B_N|\le C B_N.
\tag{A7}
\]
Constants remain independent of N. Integrating the logarithmic derivatives gives, for every real \(M\ge N\ge1\),
\[
(M/N)^{-C}\le\frac{B_M}{B_N}\le(M/N)^C,
\]
\[
(M/N)^{-C(1+z^2)}
\le\frac{H_M(z)}{H_N(z)}
\le(M/N)^{C(1+z^2)},\qquad z\ne0.
\tag{A7a}
\]
These estimates give regularity in logarithmic scale. They do not control the variation on a remote interval whose logarithmic length need not tend to zero.

## 4. The retained deletion-response consequence and an alternative inference

To distinguish this from this unit's block normalization \(\Gamma_L\), denote the peer H29 response by
\[
\Gamma_N^{\rm hole}
=\frac{E_{Q_{w_N}}C_N(K)}{V_N}.
\]
The actual dimensionless fourth defect is \(\delta_N=B_N/2\), while \(\gamma_N=V_N/W_N^2\), with \(W_N=\sum w_N\). H30 and the Gaussian potential estimate give
\[
0\le\delta_N-\Gamma_N^{\rm hole}\le C\gamma_N.
\tag{A8}
\]
The finite complete-current formula for this response has denominator \(V_N^2 Z_N^2\): one variance normalizes the ordered source pair, the second normalizes the loss. It counts pairs with both source endpoints surviving the same complete sourced-plus-vacuum deletion.

Adopt exactly the already retained AP5–AP6 implication
\[
\int_1^\infty \frac{\gamma_N}{B_N}\frac{dN}{N}<\infty.
\tag{A9}
\]
This import has not been derived from raw convexity.

Only a finite uniform logarithmic-derivative bound on \(\gamma_N\) is required. It follows from the same positive source envelope without a Fourier alias calculation:
\[
0\le\partial_{\log N}w_N(u)
=\frac{|u|^2}{N^2}w_N(u)
\le C w_{\sqrt2N}(u)\le C'(p_N*w_N)(u).
\]
The nonnegative covariance entries and the \(L^2\) triangle inequality for translations give
\[
0\le\partial_{\log N}V_N
=2\langle\partial_{\log N}w_N,Gw_N\rangle
\le2C'\langle p_N*w_N,Gw_N\rangle
\le2C'V_N.
\]
Summing the same pointwise source bound gives
\[
0\le\partial_{\log N}W_N\le C'W_N.
\]
Consequently
\[
|\partial_{\log N}\log\gamma_N|\le 2C'.
\]
No exact value of this constant is needed.
Together with (A7), \(\rho(t)=\gamma_{e^t}/B_{e^t}\) is positive and has bounded logarithmic derivative. A positive integrable function with bounded logarithmic derivative must tend to zero: peaks of height at least epsilon at arbitrarily large times would each force an interval of fixed width on which it is at least epsilon/2. Selecting infinitely many disjoint such intervals contradicts integrability. Hence
\[
\frac{\gamma_N}{B_N}\longrightarrow0,\qquad
\boxed{\frac{\Gamma_N^{\rm hole}}{\delta_N}\longrightarrow1}
\quad\text{along every real }N\to\infty.
\tag{A10}
\]
The common bound in (A8) makes this convergence uniform over every allowed finite-experiment/subsequential choice of the scalar response. No measurability of an arbitrary choice is needed for the pointwise statement.

The qualitative conclusion (A10) is already an immediate consequence of the published stronger AP36 bound
\[
N^{3/4}\log(2+N)B_N\longrightarrow\infty.
\]
Indeed H33 directly gives
\[
0\le1-\frac{\Gamma_N^{\rm hole}}{\delta_N}
\le\frac{C}{NB_N}
=o\!\left(N^{-1/4}\log(2+N)\right).
\tag{A11}
\]
This derivation of both the qualitative limit and its displayed rate uses only the previously published bound and response estimate. No first-proof or new Binder-lower-bound claim is made for (A10). The preceding logarithmic-comparison argument records that the weaker relative-integrability premise (A9) also suffices. Both routes allow the defect and the surviving-pair response to tend to zero.

The deletion horizon remains distinct: H8 forces order-one loss only at \(m\gamma_N\) of order one, while H3 controls loss only while \(m\delta_N\to0\). In fact (A9) plus (A7) gives \(\gamma_N/\delta_N\to0\), so the occupation-driven forced-loss horizon is asymptotically longer than \(1/\delta_N\). The same-model sparse-source sharpness does not address a fixed dense profile.

## 5. The signed budget a positive Binder theorem would need

For one fixed nonzero real z, define
\[
J_N(z)=
\lambda_N\frac{D_N(z)}{H_N(z)}
-N^2\frac{\mathscr D(|z|f_N)}{H_N(z)}.
\]
RD41 says
\[
\log H_R(z)-\log H_{N_0}(z)
=\int_{N_0}^{R}J_N(z)\frac{dN}{N}
+\int_{N_0}^{R}\eta_N(z)\frac{dN}{N},
\qquad |\eta_N(z)|\le C_zN^{-2}.
\tag{A12}
\]

A finite improper integral of J at one fixed z gives a positive finite limit of H at that z and hence a positive Binder liminf by (A5). It does not by itself prove convergence of B: one scalar MGF value does not determine a law. If convergence has separately been established at a countable set of tilts accumulating at zero, entire-MGF compactness and moment transfer then give a positive Binder limit.

For a positive Binder liminf alone, (A5) and (A12) show that it is equivalent to the primitives of J being bounded below uniformly in R on a tail. A stronger sufficient condition is \(\int J_N(z)^-\,dN/N<\infty\). Neither is proved. This is the opposite-side control from an absolute integrable upper error that merely proves nonnegative H has a limit, possibly zero.

The new lattice dissipation expression supplies the correct object and its integrable discretization error. It does not supply that signed budget. Even such a one-source result would leave the determining field family and the independent fixed-power variance amplitude to establish.
