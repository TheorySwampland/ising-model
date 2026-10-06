# Current occupation from the actual Gaussian observation

Date: 2026-10-06. This note gives an exact finite identity between the actual Gaussian-record posterior covariance and the occupation of its original augmented source-current component. A nonnegative chi-square correction retains the Bayes denominator. Under the hypothetical full Gaussian pure-power moment branch, the occupation-weighted correction vanishes at each fixed strength, including the surviving endpoint \(p=3/2\). Consequently the inherited source-occupation resolvent law extends to that endpoint. The proof uses the companion [averaged deletion-covariance estimate](augmented-deletion-covariance.md), a deterministic logarithmic bound, and a small-strength inverse-likelihood argument.

Below the endpoint, the occupation law was already proved by [colored-source factorization and replica-product transport](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/source-occupation-resolvent.md). That proof requires the covariance square to be locally integrable. The present endpoint argument does not form the raw replica product. Its positive zero-slab-occupation consequence describes a possible vanishing-mass bridge; it supplies no microscopic screening theorem or Gaussian exclusion.

## Exact observation identity

Let \(H\) be a finite free zero-field Ising ferromagnet, with normalized spin partition function \(Z_H(h)\). For a nonzero nonnegative source \(w\), write
\[
U=\sum_xw_x\sigma_x,\qquad V=E_HU^2>0.
\]
Let \(Q_w\) choose ordered source marks with weights \(w_xw_yG_H(x,y)/V\), and then choose their component \(C\) in an \(xy\)-sourced current plus an independent sourceless current. Repeated source marks retain their labelled vertex. This is the augmented component, not the native odd component.

Observe the complete diagonal channel on a finite set \(I\):
\[
Y_i=\sqrt{s_i}\sigma_i+Z_i,\qquad s_i\ge0,
\qquad P=\mathcal L(Y),
\tag{1}
\]
with independent standard Gaussian noise. For each deterministic \(C\), let \(P_C\) be the corresponding output of the genuine free Ising model on \(H\setminus C\), with signal zero on deleted observed coordinates and fresh standard noise on every coordinate. Set
\[
S_C=\sum_{i\in I\cap C}s_i,
\qquad r_C(h)=\frac{Z_{H\setminus C}(h)}{Z_H(h)},
\qquad h_i=\sqrt{s_i}Y_i.
\]
All fields are restricted to the surviving graph without adding boundary fields. Against the standard Gaussian noise law, the actual and deleted output densities are
\[
\frac{dP}{d\gamma_I}(y)
=e^{-\frac12\sum_i s_i}\frac{Z_H(h)}{Z_H(0)},
\qquad
\frac{dP_C}{d\gamma_I}(y)
=e^{-\frac12\sum_{i\notin C}s_i}
  \frac{Z_{H\setminus C}(h)}{Z_{H\setminus C}(0)}.
\]
Thus
\[
\frac{dP_C}{dP}=e^{S_C/2}\frac{r_C(h)}{r_C(0)},
\qquad
E_P\left(\frac{r_C(h)}{r_C(0)}\right)^2
=e^{-S_C}\bigl[1+\chi^2(P_C\Vert P)\bigr].
\tag{2}
\]
The signed-field component identity in [the finite current-prediction theorem](../../critical-3d-ising-conformal-limit/work/current-hit-prediction.md#signed-field-component-identity) says
\[
\operatorname{Cov}_{H,h}(\sigma_x,\sigma_y)
=\sum_{C\ni x,y}W_{xy}(C)r_C(h)^2.
\]
At zero field the same summands are the unnormalized augmented-component probabilities. Summing with the unchanged source weights and using (2) gives the exact identity
\[
\boxed{
\frac{E_P\operatorname{Var}(U\mid Y)}{V}
=E_{Q_w}\left[e^{-S_C}
   \bigl(1+\chi^2(P_C\Vert P)\bigr)\right].}
\tag{3}
\]
All terms are nonnegative. The denominator inside the chi-square divergence is the actual output law. Replacing it by a Gaussian or dropping its correction is not a finite-volume equality.

For two nonnegative sources \(w,v\) with \(V_{wv}=E[U_wU_v]>0\), use ordered endpoint weights \(w_xv_yG_H(x,y)/V_{wv}\). The identical calculation gives (3) with the posterior cross covariance and \(V_{wv}\). No polarization of an inequality is needed.

## Endpoint scale and deletion transport

Now let \(a\downarrow0\), with arbitrary finite free graphs \(H_a\subset\mathbb Z^3\) containing the required source and observation regions. Assume the critical envelope
\[
G_{H_a}(i,j)\le C(1+|i-j|)^{-3/2}.
\tag{4}
\]
Fix \(c>0\), a bounded observation region \(I\subset\mathbb R^3\), a continuous nonnegative compactly supported profile \(g\) supported there, and a smooth compact source \(f\ge0\) which is bounded below by a positive constant on a neighborhood of \(\overline I\). Use
\[
U_a=c a^{9/4}\sum_i f(ai)\sigma_i,
\qquad V_a=EU_a^2\longrightarrow V>0,
\qquad s_{a,i}=\alpha c^2a^{3/2}g(ai).
\tag{5}
\]
Define the positive atomic occupation
\[
\mu_a^C=c^2a^{3/2}\sum_{i\in C}\delta_{ai},
\qquad S_C=\alpha\mu_a^C(g).
\tag{6}
\]
If cell averages replace the displayed samples of \(g\), use instead the cell-spread occupation assigning the same mass to each occupied cell; then the equality in (6) is again exact. The two conventions have the same limit for continuous tests.
All outer-volume statements below are uniform under (4) and a uniform positive lower bound for the actual \(V_a\). The latter is an explicit assumption, not a consequence of the covariance upper bound.

Let \(X_{a,i}=\sqrt{s_{a,i}}\sigma_i\), and let \(X_a^C\) use the genuine deleted-model spins and zero on deleted coordinates. Put \(K_a=\operatorname{Cov}(X_a)\), \(K_a^C=\operatorname{Cov}(X_a^C)\), and \(\Delta K_a^C=K_a-K_a^C\). The companion theorem proves, with
\[
\ell_a(C)=1-\frac{\operatorname{Var}_{H_a\setminus C}(U_a)}{V_a},
\qquad
\delta_a=\frac{3V_a^2-EU_a^4}{2V_a^2},
\]
that
\[
E_{Q_f}\ell_a(C)=\delta_a,
\qquad
\delta_a\longrightarrow0
\quad\Longrightarrow\quad
E_{Q_f}\|\Delta K_a^C\|_{\rm HS}^2\longrightarrow0
\tag{7}
\]
at every fixed finite \(\alpha\). Its finite deterministic input is
\[
0\le G-G^{\setminus C}\le G,
\qquad
G(i,j)-G^{\setminus C}(i,j)
\le\sum_{x\in C}G(i,x)G(x,j).
\tag{8}
\]
These are entrywise inequalities; no Loewner order for their difference is assumed.

## Deterministic logarithmic control

Put
\[
\psi(z)=(1+\operatorname{dist}(z,I))^{-3},
\qquad M_a(C)=a^{3/2}\sum_{x\in C}\psi(ax).
\]
Then, uniformly over all deterministic deleted sets,
\[
\boxed{\quad
\|\Delta K_a^C\|_{\rm HS}^2
\le C_{I,g}\alpha^2\log(1+M_a(C)).\quad}
\tag{9}
\]
Here and below harmless constants may depend on the fixed normalization \(c\).

For a lattice proof including the diagonal, write
\[
\lambda_a=a^3\sum_{u\in a\mathbb Z^3}\delta_u,
\quad q_a(u)=(|u|+a)^{-3/2},
\quad d_a(u,v)=a^{-3/2}\bigl(G-G^{\setminus C}\bigr)(u/a,v/a).
\]
Equation (8) gives \(0\le d_a\le Cq_a(u-v)\) and
\[
d_a(u,v)\le C\int q_a(u-z)q_a(v-z)\,
                 a^{3/2}\sum_{x\in C}\delta_{ax}(dz).
\tag{10}
\]
The squared matrix norm is bounded by \(C\alpha^2\int_{I^2}d_a^2\,d\lambda_a^2\), including all coincident-site entries.

For \(a\le\varepsilon\le1\), the elementary truncated convolution estimate is
\[
\int_{\substack{u,v\in I\\|u-v|\le\varepsilon}}
q_a(u-v)q_a(u-z)q_a(v-z)\,d\lambda_a(u)d\lambda_a(v)
\le C\psi(z)\varepsilon^{3/2}
       \bigl(1+\log(1/\varepsilon)\bigr).
\tag{11}
\]
For \(z\) within fixed distance of \(I\), set \(h=v-u\). The inner truncated convolution in \(u\) is bounded by \(C[1+\log_+(1/(|h|+a))]\): the two endpoint balls contribute a constant, and each subsequent dyadic annulus contributes a constant. Summation against \(q_a(h)\) over \(|h|\le\varepsilon\) proves (11). Its \(h=0\) term is \(O(a^{3/2}[1+\log(1/a)])\), which is included in the bound. For distant \(z\), the two kernels involving \(z\) have product at most \(C\psi(z)\), and the remaining kernel has mass \(O(\varepsilon^{3/2})\).

Use \(d_a^2\le Cq_ad_a\) on this near region and \(d_a^2\le Cq_a^2\) elsewhere. Their bounds are respectively
\[
CM_a(C)\varepsilon^{3/2}(1+\log(1/\varepsilon)),
\qquad C(1+\log(1/\varepsilon)).
\]
For \(M_a(C)>1\), choose \(\varepsilon=(1+M_a(C))^{-2/3}\) when this is at least \(a\). If it is smaller than \(a\), the global bound \(C(1+\log(1/a))\) is already bounded by \(C\log(1+M_a(C))\). Finally the full triple integral over \(I^2\) in (11), without its cutoff, is bounded by \(C\psi(z)\). It gives \(CM_a(C)\) when \(M_a(C)\le1\). These observations prove (9) in every case.

## Weighted occupation moment

Let \(F_{a,x}=E[U_a\sigma_x]\). Equation (4), compact support of \(f\), and the normalization (5) give
\[
F_{a,x}\le C a^{3/4}(1+|ax|)^{-3/2}.
\]
The exact one-visit identity and the standard two-visit switching bound for the same augmented component are
\[
Q_f(x\in C)=F_{a,x}^2/V_a,
\qquad
Q_f(x,y\in C)\le2G(x,y)F_{a,x}F_{a,y}/V_a
\quad(x\ne y).
\tag{12}
\]
They imply
\[
\boxed{\sup_a E_{Q_f}M_a(C)^2<\infty.}
\tag{13}
\]
For the direct lattice sum, set \(N=a^{-1}\) and \(b_x=\psi(x/N)(1+|x|/N)^{-3/2}\). Since \(I\) is bounded,
\[
b_x\le C_I(1+|x|/N)^{-9/2},\quad
\sum_xb_x\le CN^3,\quad
\sup_x\sum_y(1+|x-y|)^{-3/2}b_y\le CN^{3/2}.
\]
The last estimate splits at \(|x-y|=N\). Equation (12) bounds the off-diagonal second moment by
\(CN^{-9/2}\sum_xb_x\sum_yG(x,y)b_y\le C\).
The diagonal contribution, using the exact first identity instead, is \(O(N^{-3/2})\). All sums can run over \(\mathbb Z^3\), so the bound is uniform in the outer graph. This proof needs only the second moment; the higher occupation-moment argument using an integrable covariance square is unavailable at the endpoint.

## Small-strength inverse likelihood

The dimension-independent bounds from [the matched likelihood theorem](matched-sobolev-audit.md) apply both to the full graph and every induced deleted graph. For a finite such channel, write \(\mathcal G=N(0,I+K)\), whiten it to \(\gamma\), and put \(h(z)=(dP/d\mathcal G)((I+K)^{1/2}z)\). Set
\[
\kappa=\|K\|,\quad B_3=\operatorname{tr}K^3,\quad
C_0=e^\kappa,\quad L=\max\{\kappa,\kappa^2\}.
\]
The established input is an LSI for \(h\gamma\) with constant \(C_0\), a score Lipschitz bound \(L\), a Fisher budget \(E_{h\gamma}|\nabla\log h|^2\le B_3\), and entropy \(E_{h\gamma}\log h\le B_3/6\).

For \(L>0\), define
\[
A=(16C_0L^2)^{-1},\quad
\lambda_*=(4C_0L)^{-1},\quad
B=8(\log2)C_0^2L^2+2C_0B_3.
\]
Score concentration gives \(E_{h\gamma}\exp(A|\nabla\log h|^2)\le\sqrt2e^{2AB_3}\). For
\(\Psi(\lambda)=\log E_{h\gamma}h^\lambda\), the LSI and entropy variational inequality applied to the normalized tilt give
\[
D_\lambda:=\lambda\Psi'(\lambda)-\Psi(\lambda)
\le B\lambda^2,
\qquad |\lambda|\le\lambda_*.
\tag{14}
\]
Indeed LSI first bounds \(D_\lambda\) by \((C_0\lambda^2/2)\) times the tilted score square. The variational inequality bounds that square by \((D_\lambda+\log(\sqrt2e^{2AB_3}))/A\); the chosen radius permits absorption with the stated constant.

Integration in the positive direction yields
\[
E_\gamma h^q\le
\exp\{(q-1)B_3/6+B(q-1)^2\},
\qquad 1\le q\le1+\lambda_*.
\]
For the negative direction, use the exact normalization \(\Psi(-1)=0\). If \(r>0\) and \(r+1\le\lambda_*\), then
\[
\Psi(-r-1)
=(r+1)\int_1^{r+1}\frac{D_{-u}}{u^2}\,du
\le Br(r+1),
\qquad
\boxed{E_\gamma h^{-r}\le e^{Br(r+1)}.}
\tag{15}
\]
At finite dimension the needed negative moments and differentiation follow from a single Gaussian-mixture atom whenever \(r\kappa<1\), which holds throughout this range. The case \(\kappa=0\) is trivial. No upper entropy bound is substituted into a negative entropy term.

For our fixed bounded observation set, Schur and the cubic kernel bound give \(\kappa\le C_{I,g}\alpha\), \(B_3\le C_{I,g}\alpha^3\), uniformly in \(a,C\). Entrywise covariance domination implies the same operator and cubic bounds on every deleted graph. In particular \(\kappa\le1/64\) supplies uniform matched \(L^{16}\) bounds and inverse second moments. The use of small strength is essential here; inverse matched-Gaussian moments need not exist at arbitrary large strength.

## Comparison of the two physical output laws

Use the common physical observation coordinates. Write
\[
\mathcal G_a=N(0,I+K_a),\quad
\mathcal G_a^C=N(0,I+K_a^C),\quad
h_a=dP_a/d\mathcal G_a,\quad
h_a^C=dP_{a,C}/d\mathcal G_a^C,
\]
and \(L_C=d\mathcal G_a^C/d\mathcal G_a\), so \(q_C=h_a^CL_C=dP_{a,C}/d\mathcal G_a\). If
\(D_C=\|\Delta K_a^C\|_{\rm HS}^2\), Gaussian integration gives, for every fixed \(t\),
\[
E_{\mathcal G_a}L_C^t\le\exp(c_tD_C)
\tag{16}
\]
provided \(\alpha\) is sufficiently small depending on \(t,I,g\). To check it, diagonalize
\[
(I+K_a)^{-1/2}(I+K_a^C)(I+K_a)^{-1/2}=I+D.
\]
Its eigenvalues are \(1+d_j\), with \(|d_j|\le C\alpha\) and \(\sum_jd_j^2\le D_C\), and the logarithm of the moment is
\[
-\frac12\sum_j\left[(t-1)\log(1+d_j)
                 +\log(1-(t-1)d_j)\right].
\]
Its linear term cancels, proving (16), including the required integrability condition.

Let \(\eta_C=\|P_{a,C}-P_a\|_{L^1}\in[0,2]\). With the matched \(L^{16}\) and inverse second-moment bounds above, Hölder gives
\[
\|q_C\|_{L^8(\mathcal G_a)}
\le C\exp(c_{15}D_C/16),
\qquad
\chi^2(P_{a,C}\Vert P_a)
\le C\|q_C-h_a\|_{L^4(\mathcal G_a)}^2.
\]
Interpolation between \(L^1\) and \(L^8\), with \(L^1\) exponent \(1/7\), therefore proves
\[
\boxed{
\chi^2(P_{a,C}\Vert P_a)
\le C\exp(3c_{15}D_C/28)\eta_C^{2/7}.}
\tag{17}
\]
Combined with (9) and (13), the exponential factor in (17) is uniformly bounded in \(L^2(Q_f)\) once \(\alpha\) is small enough. Indeed it is bounded by \(C(1+M_a(C))^\beta\) with \(\beta\le1\). Hence
\[
E_{Q_f}\chi^2(P_{a,C}\Vert P_a)
\le C\bigl(E_{Q_f}\eta_C^{4/7}\bigr)^{1/2}.
\tag{18}
\]
This is the required uniform integrability; averaged Hilbert–Schmidt smallness alone would not justify it.

## Deleted likelihood under the Gaussian branch

Assume now the full Gaussian bulk moment branch with covariance \(\mathcal C(x,y)=c_0|x-y|^{-3/2}\), and the associated off-diagonal covariance asymptotic. These are conditional hypotheses. They imply \(\delta_a\to0\), and the [bulk matched-Hessian theorem](bulk-hessian-control.md) gives
\[
\|h_a-1\|_{L^1(\mathcal G_a)}\longrightarrow0.
\tag{19}
\]
The deleted likelihood satisfies the same conclusion in \(Q_f\)-probability. The necessary Gaussian-moment input for the deleted graph deserves an explicit argument.

The inherited [source-adapted FK coupling](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/source-martingale-deletion-coupling.md), also stated in [the product-transport note](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/overlap-product-deletion-transport.md#1-assumptions-and-the-finite-coupling-used), couples the full and deleted fields with nonnegative error covariance. Its integrated error on the source plateau is at most \(C\ell_a(C)\). This finite coupling assertion does not require an integrable covariance square. Choose one fixed smooth nonnegative envelope dominating all observed cells, including their \(O(a)\) overhang, and supported inside that plateau. Its mean-square field error is at most \(C\ell_a(C)\). Uniform fixed-order Wick moment bounds upgrade this to convergence of all its fixed moments whenever \(\ell_a(C)\to0\).

For any deterministic deleting sequence with \(\ell_a(C_a)\to0\), the deleted graph therefore has the same Gaussian positive-envelope moments. Its covariance retains (4), and every geometric constant in the bulk Hessian proof is uniform over deleted graphs. That theorem consequently yields
\[
\|h_a^{C_a}-1\|_{L^1(\mathcal G_a^{C_a})}\longrightarrow0.
\]
Since \(E_{Q_f}\ell_a(C)=\delta_a\to0\), a deterministic-sequence contradiction proves this likelihood convergence in \(Q_f\)-probability. Separately, (7) and the Gaussian relative-entropy formula give \(\|\mathcal G_a^C-\mathcal G_a\|_{L^1}\to0\) in that probability. The triangle inequality with (19) now gives \(\eta_C\to0\) in \(Q_f\)-probability. Since \(0\le\eta_C\le2\), (18) proves, for every sufficiently small fixed positive strength,
\[
\boxed{E_{Q_f}\chi^2(P_{a,C}\Vert P_a)\longrightarrow0.}
\tag{20}
\]

## Occupation law and every fixed strength

Let \(u_f=\mathcal C f\), \(T_g=M_{\sqrt g}\mathcal C_I M_{\sqrt g}\), and \(v_g=\sqrt g\,u_f|_I\). The complete-record source theorem gives at each fixed finite strength
\[
\frac{E\operatorname{Var}(U_a\mid Y_a)}{V_a}
\longrightarrow
\mathcal R_f(\alpha g)
:=1-\frac\alpha V
\langle v_g,(I+\alpha T_g)^{-1}v_g\rangle.
\tag{21}
\]
For a source overlapping the observed region, its auxiliary-record proof remains valid: append independent Gaussian source coordinates, and combine repeated observations at a site by an orthogonal noise rotation. This leaves one native diagonal coordinate with summed precision and independent pure-noise coordinates. The bulk Hessian theorem applies to the resulting fixed bounded amplitude profile, and the auxiliary statistic is still the unchanged source plus independent noise. No separation is required for this extension of the regression argument.

Equations (3) and (20) give
\[
E_{Q_f}e^{-\alpha\mu_a(g)}\longrightarrow\mathcal R_f(\alpha g)
\tag{22}
\]
for all sufficiently small \(\alpha>0\). The first identity in (12) gives a uniform first occupation moment on every compact set, hence tightness of the corresponding finite positive measures. For any subsequential scalar limit of \(\mu_a(g)\), its Laplace transform is holomorphic on \(\{\operatorname{Re}\alpha>0\}\). The bounded positive operator \(T_g\) makes the right side of (22) holomorphic there as well. Equality on a nonempty positive interval and the identity theorem therefore extend (22) to every \(\alpha>0\).

Nonnegative linear combinations of compact continuous tests identify all joint Laplace transforms. The first-moment density bound removes boundary collars and permits the usual smooth approximation. These transforms determine a unique locally finite occupation-measure law \(\mu_f\), along the entire specified Gaussian candidate sequence, with
\[
\boxed{
E e^{-\mu_f(g)}
=\frac{\langle f,\mathcal C_g f\rangle}{\langle f,\mathcal C f\rangle},
\qquad
\mathcal C_g=\mathcal C-
\mathcal C M_{\sqrt g}(I+T_g)^{-1}M_{\sqrt g}\mathcal C.}
\tag{23}
\]
No raw Gaussian square, ordinary Fredholm determinant, or trace-class claim is needed at \(p=3/2\). The resolvent is a bounded-operator expression paired with compact sources.

For arbitrary nonnegative compact sources and any fixed compact observation region, choose a positive plateau source dominating them. The exact source-record domination in [the deletion-covariance theorem](augmented-deletion-covariance.md#observation-covariance) transfers (20) and tightness to their source-current laws when their variance or cross-covariance normalizer has a positive limit. Applying the original-source or cross-source version of (21), then the same analytic continuation, proves (23) without requiring that those original sources have a plateau. For two such sources \(f_+,f_-\), the cross version is
\[
\boxed{
E e^{-\mu_{+-}(g)}
=\frac{\langle f_+,\mathcal C_g f_-\rangle}
       {\langle f_+,\mathcal C f_-\rangle}.}
\tag{24}
\]
This transfer preserves their original endpoint weights; it does not replace the source experiment by its envelope.

Finally subtract (22), now valid at every fixed strength, from the exact posterior identity and use (21). For the original source or positive cross-source law,
\[
\boxed{
E_Q\left[e^{-\alpha\mu_a(g)}
       \chi^2(P_{a,C}\Vert P_a)\right]\longrightarrow0
\qquad(0<\alpha<\infty).}
\tag{25}
\]
The unweighted conclusion (20) is claimed only at sufficiently small strength. Equation (25) uses the nonnegative exact difference and analytic continuation of the limiting occupation transform, not a strong-strength inverse-density bound.

## Positive zero-mass slab bridge

Take nonzero nonnegative sources on opposite sides of a fixed slab \(S_h=\{|x_1|<h\}\), at positive distance from it. On each compact set, the occupation mass is bounded by a constant times \(M_a(C)\); (13) and source-record domination therefore give local uniform integrability. The first-visit identity, or its polarized cross version, then gives the limiting mean occupation density
\[
E\mu_{+-}(dz)
=\frac{u_+(z)u_-(z)}{\langle f_+,\mathcal C f_-\rangle}\,dz.
\tag{26}
\]
The source potential bounds make this density integrable over the entire slab; its tangential tail is \(O(R^{-1})\) at \(p=3/2\), uniformly along the finite approximations. Thus one may increase the compact slab patch in (24), obtaining
\[
E e^{-\alpha\mu_{+-}(S_h)}
=\frac{r_{h,\alpha}}{\langle f_+,\mathcal C f_-\rangle},
\]
where \(r_{h,\alpha}\) is the Gaussian conditional cross covariance for the complete noisy full-slab record. Increasing \(\alpha\), the Gaussian projection converges to exact full-slab conditioning. The [fractional precision comparison](gaussian-locality-transfer.md#positive-residual-from-a-bounded-pair-of-balls) proves \(r_h>0\). Therefore
\[
\boxed{
\mathbb P\{\mu_{+-}(S_h)=0\}
=\frac{r_h}{\langle f_+,\mathcal C f_-\rangle}>0.}
\tag{27}
\]
Every finite nearest-neighbor augmented component joining the two source supports intersects the separating microscopic slab. Its normalized slab mass is nevertheless allowed to tend to zero. Equation (27) identifies precisely that behavior under the Gaussian branch: positive probability of zero limiting occupation does not mean a finite component avoids the slab.

For \(1<p<3/2\), the inherited occupation theorem and the same positive-source extension give (23)--(27), with natural occupation mass \(c^2a^{3-p}\) per occupied vertex; the slab tail there is \(O(R^{2-2p})\). The new work here supplies the endpoint \(p=3/2\), together with the exact actual-observation correction and its fixed-strength vanishing. No infinite marked-current component is postulated: every identity starts in a finite free graph, and boxes are chosen diagonally to retain the stated source moments and covariance limits. No estimate preventing vanishing normalized slab mass has been proved.

## Review

The subsequent [native slab-growth theorem](current-local-growth.md), checked in [its independent review](current-local-growth-review.md), rules out only linear occupied mass in a prescribed separating slab under the original cross-source law for \(5/4<p\le3/2\). Its superlinear lower scale holds with probability tending to one but remains \(o(N^{3-p})\), including a logarithmic loss at the endpoint. It therefore does not contradict the zero limiting normalized mass in (27).

The deterministic logarithmic estimate and weighted second moment received independent audits, including diagonal terms and arbitrarily large outer boxes. The negative likelihood tilt and the random-deletion Hölder exponent received a separate independent audit. The [fresh complete review](current-observation-review.md) passed equations (1)--(27), including how the estimates compose, the actual likelihood denominator, source domination, and the full-slab limit. The research lead also completed an independent full read. Unweighted chi-square convergence is proved at sufficiently small strength; the occupation-weighted correction vanishes at every fixed strength. These audits retain the Gaussian branch as a hypothesis and do not supply the missing microscopic screening estimate.
