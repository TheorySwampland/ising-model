# Source shape under the exact deletion weight

Date: 2026-10-12. The exact deletion law from [free-boundary response](free-boundary-response.md) admits a source-specific bound on its complete auxiliary boundary record. The bound controls every real magnetic parameter, both directions of relative entropy, and the nonconstant part of the original boundary likelihood in the deletion-weighted norm. It uses no positive-amplitude assumption. The scalar free/full partition-function ratio remains undetermined.

The Gaussian channel comparison and its linear-source filtering estimate are inherited from [collective auxiliary locality](auxiliary-collective-locality.md). The additional step here applies filtering to the full exponential source likelihood and closes a differential inequality for its moments. This supplies a finite-strength entropy estimate directly, rather than inferring one from Fisher information alone.

## Setting

Use the notation of [exact deletion](free-boundary-response.md#exact-deletion). In a finite induced graph \(V\subset\mathbb Z^3\), let

\[
B=\lambda I+\beta\mathsf A_V,\qquad \lambda>6\beta,
\qquad C=V\setminus S,
\qquad dQ=\frac{W_S(\phi_S)}{E_PW_S}\,dP,
\quad W_S=\prod_{s\in S}\operatorname{sech}\phi_s.
\tag{1}
\]

The set \(S\) separates a finite interior \(I\subset C\) from \(C\setminus I\). Under \(Q\), the retained spins \(\tau=\sigma_C\) have the free induced-graph law, with independent components \(I\) and \(C\setminus I\). The observed record \(Y=\phi_S\) satisfies exactly

\[
Y=B_{SC}\tau+\xi_S,\qquad
\xi_S\sim N(0,B_{SS})\quad\text{independently of }\tau.
\tag{2}
\]

Let \(U=\sum_{u\in I}w_u\tau_u\), with arbitrary real coefficients. Write

\[
z(t)=E_Qe^{tU}=E_{\mu_I^{\mathrm f}}e^{tU},\qquad
dQ_t=\frac{e^{tU}}{z(t)}\,dQ,
\qquad q_t=\operatorname{Law}_{Q_t}(Y).
\tag{3}
\]

Let \(T=\{x\in C:x\sim S\}\), \(T_I=T\cap I\), and define the zero-field free potential and its boundary square by

\[
F_x=\sum_{u\in I}|w_u|G_I^{\mathrm f}(u,x),
\qquad \mathcal B=\sum_{x\in T_I}F_x^2,
\qquad \theta_\lambda=\frac{36\beta^2}{\lambda-6\beta}.
\tag{4}
\]

The right side involves the actual zero-field free graph. No pointwise bound on the generally nonferromagnetic conditional law given the correlated record \(Y\) is assumed.

## Finite-source bound

For all \(s,t\in\mathbb R\) and \(p>1\), the Rényi divergence satisfies

\[
\boxed{
D_p(q_t\Vert q_s)
\le\frac p2(t-s)^2\theta_\lambda\mathcal B.
}
\tag{5}
\]

Here \(D_p(q_t\Vert q_s)=(p-1)^{-1}\log E_{q_s}[(dq_t/dq_s)^p]\). In particular,

\[
\boxed{
\begin{aligned}
\chi^2(q_t\Vert q_s)&\le
\exp\{(t-s)^2\theta_\lambda\mathcal B\}-1,\\
D(q_t\Vert q_s)&\le
\tfrac12(t-s)^2\theta_\lambda\mathcal B,\\
\|q_t-q_s\|_{\mathrm{TV}}&\le
\tfrac12|t-s|\sqrt{\theta_\lambda\mathcal B}.
\end{aligned}}
\tag{6}
\]

Each bound holds with \(s,t\) exchanged. There is no hidden factor involving the full source variance or an exponential moment of \(U\).

For finitely many sources \(U_i=\sum_u w_{i,u}\tau_u\), the same proof allows arbitrary base parameters \(\boldsymbol s\) and target parameters \(\boldsymbol t\). Replace \((t-s)^2\mathcal B\) throughout (5)–(6) by

\[
\mathcal B(\boldsymbol t-\boldsymbol s)
=\sum_{x\in T_I}
\left(\sum_i|t_i-s_i|\sum_u|w_{i,u}|G_I^{\mathrm f}(u,x)\right)^2.
\tag{6a}
\]

Indeed the posterior fields differ by \(\sum_i(t_i-s_i)w_i\), and (11) bounds the resulting magnetization change by the envelope in (6a).

### Channel comparison

Whiten (2) and put \(L=B_{SS}^{-1/2}B_{ST}\). The operator bounds

\[
B_{SS}\succeq(\lambda-6\beta)I_S,\qquad
\|B_{ST}\|\le6\beta,
\qquad L^{\mathsf T}L\preceq\theta_\lambda I_T
\tag{7}
\]

show that the actual record is a parameter-independent randomization of independent observations \(\sqrt{\theta_\lambda}\tau_x+Z_x\), \(x\in T\). Explicitly, multiply this independent record by \(\theta_\lambda^{-1/2}L\), append independent Gaussian noise of covariance \(I_S-\theta_\lambda^{-1}LL^{\mathsf T}\), and undo whitening. The resulting signal and covariance are exactly (2).

Under every \(Q_t\), the outside component and its independent observations are independent of the interior source, and their law is independent of \(t\). They therefore make no contribution to the likelihood ratio. It remains to bound the independent channel on \(T_I\). Data processing then yields (5) for the actual record.

### Likelihood martingale

Use \(Q_s\) as the base law and reveal the independent interior channel through

\[
dH_x(r)=\tau_x\,dr+dW_x(r),\qquad
x\in T_I,\quad 0\le r\le\theta_\lambda.
\tag{8}
\]

The full path and its terminal value are equivalent experiments for the static spins. Given a path up to time \(r\), the posterior spin law on \(I\) has the original ferromagnetic couplings and fields \(s w_x+H_x(r)\mathbf1_{x\in T_I}\). The quadratic likelihood term is constant because \(\tau_x^2=1\).

Set

\[
\ell=\frac{e^{(t-s)U}}{E_{Q_s}e^{(t-s)U}},\qquad
A_r=E_{Q_s}[\ell\mid H(u),\,0\le u\le r].
\tag{9}
\]

Then \(A_0=1\), and \(A_r\) is the likelihood ratio between the two observed path laws. Finite-state filtering gives

\[
dA_r=A_r\sum_{x\in T_I}\delta m_x(r)\,d\widetilde W_x(r),
\qquad
\delta m_x(r)=E_{Q_t}[\tau_x\mid H_{[0,r]}]
-E_{Q_s}[\tau_x\mid H_{[0,r]}],
\tag{10}
\]

where \(\widetilde W_x\) are the independent innovation Brownian motions under the base observation law. The two posteriors in (10), evaluated at the same observed path, differ only by the field \((t-s)w\).

The arbitrary-field covariance bound of [Ding–Song–Sun, Corollary 1.3, equation (1.4)](https://arxiv.org/html/2107.09243v3#S1), together with FKG, gives

\[
0\le\operatorname{Cov}_h(\tau_u,\tau_x)
\le G_I^{\mathrm f}(u,x)
\qquad\text{for every real field }h.
\tag{11}
\]

Integrating the source derivative of the posterior magnetization therefore yields the pathwise estimate

\[
|\delta m_x(r)|\le|t-s|F_x,\qquad
\sum_{x\in T_I}\delta m_x(r)^2\le(t-s)^2\mathcal B.
\tag{12}
\]

For \(p>1\), Itô's formula and (12) imply

\[
\frac{d}{dr}E_{Q_s}A_r^p
=\frac{p(p-1)}2 E_{Q_s}\!\left[
A_r^p\sum_x\delta m_x(r)^2\right]
\le\frac{p(p-1)}2(t-s)^2\mathcal B\,E_{Q_s}A_r^p.
\tag{13}
\]

At fixed finite \(I,s,t\), the spin likelihood \(\ell\) is bounded above and away from zero, so the martingale and Itô steps require no limiting or integrability assumption. Gronwall's inequality gives

\[
E_{Q_s}A_{\theta_\lambda}^p
\le\exp\!\left\{
\tfrac12p(p-1)(t-s)^2\theta_\lambda\mathcal B\right\}.
\tag{14}
\]

Taking conditional expectation under the channel randomization and applying Jensen preserves this bound. This proves (5). The choice \(p=2\), the limit \(p\downarrow1\), and Pinsker prove (6). Repeating the argument with the two source parameters exchanged proves the reverse bounds.

The finite graph containing \(S\) can now exhaust \(\mathbb Z^3\). The exact deletion representation on the finite interior and observed record persists as in [the infinite-state passage](free-boundary-response.md#infinite-state-passage); all constants in (5) depend only on \(I,S,w,\lambda\). Thus the same estimates hold for the specified critical infinite-volume state.

## Original normalization

Return to the original lifted law \(P\) and put

\[
Z(t)=E_Pe^{tU},\qquad
L_t(Y)=\frac{E_P[e^{tU}\mid Y]}{Z(t)},\qquad
a_t=\frac{z(t)}{Z(t)}.
\tag{15}
\]

Since \(dQ/dP\) is measurable with respect to \(Y\), the conditional source law given \(Y\) is unchanged. Consequently

\[
\frac{dq_t}{dq_0}(Y)
=\frac{E_Q[e^{tU}\mid Y]}{z(t)}
=\frac{L_t(Y)}{a_t},\qquad
E_{q_0}L_t=a_t.
\tag{16}
\]

The nonlinear deletion-weighted shape estimate is therefore

\[
\boxed{
E_{q_0}\left|L_t-a_t\right|^2
\le a_t^2\left[\exp\{t^2\theta_\lambda\mathcal B\}-1\right].
}
\tag{17}
\]

The infinitesimal consequence is

\[
\operatorname{Var}_{q_0}\!\left(E_Q[U\mid Y]\right)
\le\theta_\lambda\mathcal B,
\tag{18}
\]

obtained by dividing the first line of (6), with \(s=0\), by \(t^2\) and letting \(t\to0\). It also follows from the inherited linear-source filtering estimate. In contrast, (17) controls the entire exponential source response, uniformly in real source parameters on compact sets whenever \(\theta_\lambda\mathcal B\to0\) and \(a_t\) is uniformly bounded there.

There is also a source-uniform exponential form of (18). For every \(s,\alpha\in\mathbb R\), the record score

\[
\mathsf S_s(Y)=E_{Q_s}[U\mid Y]-E_{Q_s}U
=\left.\partial_t\log\frac{dq_t}{dq_s}(Y)\right|_{t=s}
\]

satisfies

\[
\boxed{
E_{q_s}e^{\alpha\mathsf S_s}
\le\exp\{\tfrac12\alpha^2\theta_\lambda\mathcal B\}.
}
\tag{18a}
\]

For \(\alpha\ne0\), use (14) after channel randomization with \(t=s+h\), \(p=\alpha/h>1\), and \(h\to0\) through the sign of \(\alpha\). Its left side converges to the left side of (18a), and its exponent converges to \(\alpha^2\theta_\lambda\mathcal B/2\). At fixed finite \(I\), the logarithmic derivative of every observed likelihood is bounded by \(2\|U\|_\infty\), which justifies this limit. The case \(\alpha=0\) is immediate.

Thus the posterior source mean concentrates around the actual tilted free mean with variance parameter \(\theta_\lambda\mathcal B\), uniformly in \(s\). The exact total-variance identity further gives

\[
0\le \operatorname{Var}_{Q_s}(U)
-E_{q_s}\operatorname{Var}_{Q_s}(U\mid Y)
=E_{q_s}\mathsf S_s^2
\le\theta_\lambda\mathcal B.
\tag{18b}
\]

For an explicit sufficient bound, define

\[
\mathcal V=\sum_{u,v\in I}|w_u||w_v|G(u,v)
\tag{19}
\]

using the original infinite-volume covariance. Arbitrary-field covariance comparison, spin-flip symmetry, and free-domain comparison give

\[
1\le z(t),Z(t)\le e^{t^2\mathcal V/2},\qquad
e^{-t^2\mathcal V/2}\le a_t\le e^{t^2\mathcal V/2}.
\tag{20}
\]

Thus a bounded \(\mathcal V\) suffices for compact-source uniformity in (17).

## Conditional curvature

The all-real source bound also controls the conditional variance itself under \(q_0\). Put \(\kappa=\theta_\lambda\mathcal B\) and use the sharper free envelope

\[
\overline V=\sum_{u,v\in I}|w_u||w_v|G_I^{\mathrm f}(u,v)
\le\mathcal V.
\tag{20a}
\]

For \(0<\kappa\le\overline V/e\),

\[
\boxed{
\left\|\operatorname{Var}_Q(U\mid Y)-\operatorname{Var}_Q(U)\right\|_{L^2(q_0)}
\le4e\sqrt{\frac32}
\sqrt{\kappa\overline V\log(\overline V/\kappa)}+4\kappa.
}
\tag{20b}
\]

This statement concerns the zero-source deletion law. It does not assume a Gaussian limit or a small fourth cumulant.

Here is the analytic step. Spin-flip symmetry makes \(U\) symmetric. Absolute coefficient expansion, GKS, and the ordinary Ising Wick bound give

\[
E_QU^{2n}\le(2n-1)!!\,\overline V^n
\qquad(n\ge1).
\tag{20c}
\]

The same argument with repeated source sites is used in [the current-based Wick comparison](conformal-route.md). Define the \(L^2(q_0)\)-valued entire functions

\[
\mathsf F(z)=E_Q[e^{zU}\mid Y]-z_{\!U}(z),
\qquad z_{\!U}(z)=E_Qe^{zU},
\qquad
\mathsf H(z)=\frac{e^{-3\overline Vz^2}\mathsf F(z)}
{z\sqrt{\overline V}},
\tag{20d}
\]

where the value of \(\mathsf H\) at zero is removable. At fixed finite \(I\), entirety is immediate; (20c) also provides the uniform exponential integrability needed in any source limit. For \(z=x+iy\), the centered conditional-expectation operator is an \(L^2\) contraction, so the integral representation of \(e^{zU}-1\) gives

\[
\frac{\|\mathsf F(z)\|_2}{|z|}
\le\int_0^1\sqrt{E_Q[U^2e^{2a xU}]}\,da
\le\sqrt{\overline V(1+4\overline Vx^2)}e^{\overline Vx^2}.
\tag{20e}
\]

The last bound follows by differentiating the even-moment majorant (20c) term by term. Since \(\sqrt{1+4v}\,e^{-2v}\le1\) for \(v\ge0\), this proves \(\|\mathsf H(x+iy)\|_2\le e^{3\overline Vy^2}\).

On the real axis, (6) and (20c) instead give

\[
\|\mathsf F(x)\|_2
\le z_{\!U}(x)\sqrt{e^{\kappa x^2}-1}
\le\sqrt\kappa\,|x|e^{(\overline V+\kappa)x^2/2}.
\tag{20f}
\]

Hence \(\sup_{x\in\mathbb R}\|\mathsf H(x)\|_2\le\delta:=\sqrt{\kappa/\overline V}\). Put \(L=\log(1/\delta)\) and \(b=\sqrt{L/(3\overline V)}\). Applying the three-lines theorem to every scalar projection of \(\mathsf H\), first on \(0\le\operatorname{Im}z\le b\) and then on the reflected strip, yields

\[
\|\mathsf H(x+iy)\|_2
\le\delta e^{2|y|\sqrt{3\overline VL}}
\qquad(|y|\le b).
\tag{20g}
\]

The function is uniformly bounded on each such strip by (20e), so the unbounded horizontal direction introduces no extra hypothesis. Since \(L\ge1/2\), the radius \(r=(2\sqrt{3\overline VL})^{-1}\) is at most \(b\). Cauchy's estimate gives \(\|\mathsf H'(0)\|_2\le2e\delta\sqrt{3\overline VL}\). As

\[
E_Q[U^2\mid Y]-E_QU^2
=\mathsf F''(0)=2\sqrt{\overline V}\,\mathsf H'(0),
\]

its \(L^2(q_0)\) norm is at most \(4e\sqrt{3/2}\sqrt{\kappa\overline V\log(\overline V/\kappa)}\). Finally (18a) at \(s=0\) gives \(E_{q_0}(E_Q[U\mid Y])^4\le16\kappa^2\) by integrating its subGaussian tail. Subtracting the square of the conditional mean proves (20b).

If \(\kappa=0\), (6) makes every real source likelihood constant; analyticity gives exact equality of the conditional and unconditional moments. If \(\overline V=0\), the source vanishes. In a sequence with bounded \(\overline V\) and \(\kappa\to0\), (20b) proves conditional-variance concentration whenever \(\kappa\le\overline V/e\). On its complement \(\overline V<e\kappa\), the crude bound

\[
\|\operatorname{Var}_Q(U\mid Y)-\operatorname{Var}_Q(U)\|_2
\le(\sqrt3+1)\overline V
\]

follows from (20c) with \(n=2\) and also tends to zero. Thus no nondegeneracy assumption on the source variance is needed.

Applying the same estimate to the sum and difference of two sources and polarizing also controls their conditional covariance. In particular, every fixed finite conditional covariance matrix concentrates around the actual free covariance matrix whenever its source envelopes stay bounded and its corresponding \(\kappa\)'s tend to zero.

## Classical source scale

Take a cube \(I_N\) of diameter comparable to \(N\), its one-layer exterior separator \(S_N\), and

\[
U_N=N^{-5/2}\sum_{u\in I_N}f(u/N)\tau_u,
\tag{21}
\]

where \(f\) is fixed, bounded, compactly supported, and its support lies a positive macroscopic distance inside the cube. The native pointwise infrared bound \(G(x)\le C/(1+|x|)\), also used in [the classical field limit](classical-field-limit.md), implies

\[
F_x\le C_fN^{-1/2}\quad(x\in T_{I_N}),\qquad
\mathcal B_N\le C_fN,\qquad
\mathcal V_N\le C_f.
\tag{22}
\]

For the first estimate, the source has \(O(N^3)\) sites, each at distance at least \(cN\) from \(x\); the boundary has \(O(N^2)\) sites. The variance bound follows by summing the same infrared kernel over the source support, including its diagonal.

The lift parameter can be chosen separately at each scale without changing either physical spin law or the exact identity (16). If

\[
\frac{\lambda_N}{N}\longrightarrow\infty,
\tag{23}
\]

then \(\theta_{\lambda_N}\mathcal B_N\to0\). Equations (6) and (17) yield, for every finite \(T\),

\[
\sup_{|t|,|s|\le T}\|q_{N,t}-q_{N,s}\|_{\mathrm{TV}}
\longrightarrow0,\qquad
\sup_{|t|\le T}E_{q_{N,0}}|L_{N,t}-a_{N,t}|^2
\longrightarrow0.
\tag{24}
\]

This is a varying-representation theorem for the exact deleted law. At fixed \(\lambda\), the bulk infrared majorant only gives \(\theta_\lambda\mathcal B_N\le C_\lambda N\), which does not prove disappearance of source information. Any improvement at fixed lift must use sharper free-boundary information or another mechanism.

The companion [actual free-surface theorem](deletion-weighted-response.md#passage-to-the-free-half-space-and-potential-square) now improves the exact budget in (4) to \(\mathcal B_N=o(N)\). Consequently one may instead choose
\[
1+\mathcal B_N\ll\lambda_N\ll N.
\tag{24a}
\]
For example, \(\lambda_N=\sqrt{N(1+\mathcal B_N)}\) has these properties. The same conclusions (24), (18a)–(18b), and conditional covariance concentration then hold with this smaller auxiliary parameter. The choice changes only the exact representation; it does not identify the scalar free/full covariance difference.

## Remaining scalar response

The conclusion of (24) is constancy under the deletion boundary law around \(a_{N,t}\), not around \(1\). The exact identity still reads

\[
\log z_N(t)-\log Z_N(t)=\log a_{N,t}.
\tag{25}
\]

Neither choosing a large auxiliary variance nor suppressing the nonconstant shape determines this scalar. For example, if a separate argument identifies Gaussian limits with variances \(v_{\mathrm f}\) and \(v\) for the free and original sources, respectively, the constant compatible with every estimate above is

\[
a_{N,t}\longrightarrow
\exp\{\tfrac12t^2(v_{\mathrm f}-v)\}.
\tag{26}
\]

It need not equal \(1\). The result pays the source-specific nonconstant deletion-weighted response, including its full source normalizer, but does not establish free-boundary covariance suppression, transfer a typical original record to the deletion law, or rule out \(A_c>0\).
