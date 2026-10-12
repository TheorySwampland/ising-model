# Native bulk prediction at polynomially growing strength

Date: 2026-10-12, from batch baseline `5bde89b9`. The [entry](../ENTRY.md) was reread in full. This note develops the bulk version of the inherited native current-clearing flow. It gives a polynomial growing-strength bound for the nonlinear prediction excess of the complete microscopic record. The target is an unchanged classical spin source, whose support may lie outside the observed region.

Let \(d_N\) be the raw classical envelope fourth cumulant defined in (2). For the actual Gaussian bulk record at site precision \(t/N^2\), with its optimal full linear predictor \(\widehat U_{N,t}^{\,G}\),

\[
\boxed{
\sup_{0\le t\le T}
E_\mu\left|
E_\mu[U_N\mid Y_{N,t}]
-\widehat U_{N,t}^{\,G}
\right|^2
\le C T^2(1+T)^3d_N^{2/3}.
}
\tag{1}
\]

In particular \(T_N=o(d_N^{-2/15})\) is allowed. The same bound controls the complete independently revealed-spin posterior and the native mean current-clearing gap in the ordered finite-box sense specified below. It uses the exact lattice covariance at each scale. It is a mean-square prediction theorem, not a total-variation or entropy theorem for the growing record, nor a theorem about its whole random conditional law.

This development does not improve the actual energy-recovery bound. The energy and \(T_\theta\) insertion require an even-observable estimate beyond the linear-source current identity used here.

## Unchanged source and envelope

Fix a bounded open box \(D\), retain every full cell \(Q_{N,x}\subset D\), and denote their site set by \(I_N\). Choose a real \(f\in C_c^\infty(\mathbb R^3)\) and one \(g\in C_c^\infty(\mathbb R^3)\), \(g\ge0\), such that \(g\ge1+|f|\) on a neighborhood of \(\overline D\cup\operatorname{supp}f\). Put

\[
U_N=N^{-5/2}\sum_x f(x/N)\sigma_x,\qquad
G_N^{\rm env}=N^{-5/2}\sum_x g(x/N)\sigma_x,\qquad
d_N=-\kappa_{4,\mu}(G_N^{\rm env}).
\tag{2}
\]

All source coefficients retain this original classical normalization. No source variance is reset under deletion, observation, or changing strength.

The [full classical field theorem](classical-field-limit.md) gives \(d_N\to0\) along all real \(N\to\infty\), on both amplitude alternatives. As in [growing-bulk-response.md](growing-bulk-response.md), repeated-site fourth coefficients give \(d_N\ge c_gN^{-7}>0\) eventually. The argument below never divides by a limiting source variance, so it does not require \(A_c>0\).

Write \(a=N^{-2}\), let \(G_{I_NI_N}\) be the actual original spin covariance matrix, and define

\[
K_0=aG_{I_NI_N},\qquad
(f_0)_i=\sqrt a\,\operatorname{Cov}_\mu(U_N,\sigma_i),
\qquad v_0=\operatorname{Var}_\mu U_N.
\tag{3}
\]

Here \(f_0\) is a vector, distinct from the test function \(f\). The native deterministic prediction benchmark is

\[
q_N(t)=t f_0^{\mathsf T}(I+tK_0)^{-1}f_0.
\tag{4}
\]

This is exactly the explained variance of the best linear predictor using every Gaussian observation

\[
Y_{N,t,i}=\sqrt{at}\,\sigma_i+\xi_i,\qquad
\widehat U_{N,t}^{\,G}
=\sqrt t\,f_0^{\mathsf T}(I+tK_0)^{-1}Y_{N,t}.
\tag{5}
\]

No finite selection of smooth record statistics is made.

## Finite current experiment and inherited identity

First let \(H\) be a finite free nearest-neighbor graph containing \(I_N\) and the source supports. Start with two independent sourceless currents in \(H\), each with its actual normalized current weight
\(\prod_e J_e^{n_e}/n_e!\) restricted to even degree at every vertex. Give each observed site an independent first-arrival clock of rate \(a\). At the arrival of an alive root, remove its complete component in the sum of the two current records. Arrivals at already removed roots are skipped.

The same complete-component factorization used in [plane-clearing-covariance-flow.md](../../critical-3d-ising-conformal-limit-2/msg/plane-clearing-covariance-flow.md) leaves the conditional double-vacuum current kernel on the current induced remainder \(A_t\). Its finite rooted identities and backward-ridge identity do not require the observed set to be a plane. The changes made below are the three-dimensional spatial estimates and their resulting strength exponent.

Every source is restricted to \(A_t\) by deleting its removed coefficients, without retuning any surviving coefficient. Extend covariances by zero on deleted sites. With

\[
v_t=\operatorname{Var}_{A_t}(U_N|_{A_t}),\qquad
(f_t)_i=\sqrt a\,\operatorname{Cov}_{A_t}(U_N|_{A_t},\sigma_i),
\qquad K_t=aG_{A_t,I_NI_N},
\qquad \ell_t=v_0-v_t,
\tag{6}
\]

the finite semimartingale identities are

\[
dK_t=-K_t^2\,dt+d\mathsf M_t,\qquad
df_t=-K_tf_t\,dt+d\mathsf N_t,\qquad
d\ell_t=\|f_t\|_2^2dt+d\mathsf m_t.
\tag{7}
\]

The martingales start at zero. These are the inherited rooted covariance identities in the raw source normalization; multiplying the former variance-normalized identities by the corresponding powers of the original variance gives (7).

For clarity, the rooted identity behind the first two equations is
\[
E_{z,A}\bigl[C_A(u,v)-C_{A\setminus\mathcal K}(u,v)\bigr]
=C_A(u,e_z)C_A(v,e_z).
\tag{8}
\]
Here \(\mathcal K\) is the entire queried current component and \(E_{z,A}\) includes its true normalized current law. Sources \(u,v\) may coincide, and bilinearity extends this quadratic identity to signed sources. No realized spin-conditioned covariance is identified with \(G_{A_t}\).

We first use nonnegative \(f\); signed tests will be restored at the end. For nonnegative sources the inherited mixed annealed fourth-defect contraction gives, with
\(\mathcal D_A(u_1,u_2,u_3,u_4)=-\kappa_{4,A}(M_{u_1},M_{u_2},M_{u_3},M_{u_4})\),

\[
\boxed{
E\sum_{0<s\le T}\|\Delta f_s\|_2^2
\le a^2T\sum_{y,z\in I_N}
G_H(y,z)\mathcal D_H(U_N,U_N,e_y,e_z).
}
\tag{9}
\]

This is the profile estimate in the cited note, with the original source variance factor removed. Its exact repeated-label identity retains a nonnegative coordinate-deletion term; discarding only that term gives (9). The contraction is applied to the same fixed positive tensor after each adapted rooted deletion, not to a reselected source or an independently resampled exterior.

## Three-dimensional profile budget

On the cell space let

\[
C_{N,H}(u,v)=NG_H(y,z),\qquad
\mathcal U_{N,H}(u,v)
=N\mathcal D_H(U_N,U_N,e_y,e_z)
\tag{10}
\]

when \(u\in Q_{N,y}\), \(v\in Q_{N,z}\), and extend both by zero off retained cells. Then the coefficient on the right of (9) is exactly

\[
a^2\sum_{y,z}G_H(y,z)\mathcal D_H(U_N,U_N,e_y,e_z)
=\int_{D^2} C_{N,H}\mathcal U_{N,H}.
\tag{11}
\]

The infrared bound and free-domain comparison give
\[
0\le C_{N,H}(u,v)\le
\frac{C}{|u-v|+N^{-1}}.
\tag{12}
\]
The adopted fixed-pair fourth-Hessian positivity, including its repeated-spin diagonal, gives
\[
0\le \mathcal U_{N,H}(u,v)
\le 2\,\operatorname{Cov}_H(U_N,\varphi_N(u))
       \operatorname{Cov}_H(U_N,\varphi_N(v))
\le C_f.
\tag{13}
\]
Indeed \(\operatorname{Cov}_H(U_N,\sqrt N\,\sigma_y)\le
CN^{-2}\sum_{x\in\operatorname{supp}f(\cdot/N)}(1+|x-y|)^{-1}\le C_f\).
This uses the original classical source, not a variance-normalized source with an unproved lower variance.

Let \(P_N=N^{-5/2}\sum_{i\in I_N}\sigma_i\). Nonnegativity of the fourth tensor and the coefficient domination by \(g\) imply
\[
\int_{D^2}\mathcal U_{N,H}
=\mathcal D_H(U_N,U_N,P_N,P_N)
\le C_f\,d_{N,H},
\qquad
d_{N,H}=-\kappa_{4,H}(G_N^{\rm env}).
\tag{14}
\]

For \(0<\varepsilon\le1\), split (11) at \(|u-v|=\varepsilon\). The near contribution is at most \(C\varepsilon^2\), by (12)--(13) and three-dimensional radial integration. The far contribution is at most \(Cd_{N,H}/\varepsilon\), by (12), (14). Taking \(\varepsilon=d_{N,H}^{1/3}\) when \(d_{N,H}\le1\), and adjusting a constant otherwise, proves

\[
\boxed{
E\sum_{0<s\le T}\|\Delta f_s\|_2^2
\le CTd_{N,H}^{2/3}.
}
\tag{15}
\]

The estimate includes the coincident lattice cells; no mesh-dependent cutoff is needed. It is valid at every finite \(T\), with a constant independent of \(T,N,H\).

Apply the same argument to the positive box source \(P_N\). Denote its corresponding profile by \(f_t^p\). Its coefficients are bounded by those of the same envelope and its covariance potential has the same uniform bound. Thus

\[
E\sum_{0<s\le T}\|\Delta f_s^p\|_2^2
\le CTd_{N,H}^{2/3}.
\tag{16}
\]

There is no plane-trace comparison and no additional fractional power of the envelope deficit in (16).

## A ridge coefficient on every actual remainder

The covariance block
\[
\begin{pmatrix}v_t&f_t^{\mathsf T}\\ f_t&K_t\end{pmatrix}\succeq0
\tag{17}
\]
is the covariance of the restricted source and the observed spins scaled by \(\sqrt a\). GKS gives \(v_t\le v_0\le C_f\). For \(\eta>0\), put
\[
\beta_{\eta,t}=(K_t+\eta I)^{-1}f_t.
\tag{18}
\]
Block positivity and the spectral bound \(x/(x+\eta)^2\le1/(4\eta)\) imply
\[
\|\beta_{\eta,t}\|_2^2\le\frac{v_t}{4\eta}\le\frac{C_f}{\eta}.
\tag{19}
\]

There is stronger spatial control in the bulk than in the earlier plane argument. On every remainder,
\[
\|K_t\|_{2\to\infty}^2
=\max_i\sum_j(K_t)_{ij}^2
\le CN^{-4}\sum_{|z|\le C_DN}(1+|z|)^{-2}
\le CN^{-3},
\qquad
\|f_t\|_\infty\le C_fN^{-3/2}.
\tag{20}
\]
The matrix inequality used here is only the entrywise free-domain comparison \(0\le G_{A_t}\le G_H\le G_c\); no Loewner comparison of different domain covariances is asserted.

Use the exact identity \(\eta\beta_{\eta,t}=f_t-K_t\beta_{\eta,t}\), then (19)--(20), to obtain
\[
\boxed{
\|\beta_{\eta,t}\|_\infty
\le C_fN^{-3/2}(\eta^{-1}+\eta^{-3/2}).
}
\tag{21}
\]

At any current query the entries of \(-\Delta K_t\) are nonnegative. The box-source profile has the exact raw normalization
\[
f_t^p=N^{-3/2}K_t\mathbf1_{I_N},
\qquad
\Delta K_t\mathbf1_{I_N}=N^{3/2}\Delta f_t^p.
\tag{22}
\]
Consequently every predictable vector \(b_t\), possibly signed, with
\(\|b_t\|_\infty\le BN^{-3/2}\) satisfies the pathwise jump inequality
\[
\boxed{\|\Delta K_t b_t\|_2\le B\|\Delta f_t^p\|_2.}
\tag{23}
\]
This bound retains the actual pre-query coefficient and actual post-query covariance.

## Exact backward-ridge cost

Fix a deterministic finite horizon \(T>0\), set
\(\eta(t)=(T-t)^{-1}\) for \(0\le t<T\), and define
\[
r_{\eta,t}=v_t-f_t^{\mathsf T}(K_t+\eta I)^{-1}f_t.
\tag{24}
\]
For one jump, freeze \(\beta=(K_{t-}+\eta I)^{-1}f_{t-}\). Completing the square gives
\[
\begin{aligned}
\Delta r_\eta
={}&\Delta v-2\beta^{\mathsf T}\Delta f
+\beta^{\mathsf T}\Delta K\beta\\
&-(\Delta f-\Delta K\beta)^{\mathsf T}
(K_t+\eta I)^{-1}(\Delta f-\Delta K\beta).
\end{aligned}
\tag{25}
\]
The inverse in the last term is evaluated after the query.

Equation (8) says that the mean rate of the first line is
\(-\|f-K\beta\|^2=-\eta^2\|\beta\|^2\). The time derivative of the ridge contributes
\(\eta'\|\beta\|^2\). They cancel exactly because \(\eta'=\eta^2\). At the endpoints,
\(r_{\eta(0),0}=v_0-q_{N,H}(T)\), while \(r_{\eta(t),t}\to v_T\) as \(t\uparrow T\).
The finite graph has finitely many queries and no arrival exactly at deterministic \(T\). Taking expectations therefore gives the inherited identity in its present raw normalization:

\[
\boxed{
E\ell_T-q_{N,H}(T)
=E\sum_{0<t<T}
(\Delta f_t-\Delta K_t\beta_{\eta(t),t-})^{\mathsf T}
(K_t+(T-t)^{-1}I)^{-1}
(\Delta f_t-\Delta K_t\beta_{\eta(t),t-})
\ge0.
}
\tag{26}
\]

Write \(\tau=T-t\). The inverse in (26) has norm at most \(\tau\), and (21)--(23) bound its summand by
\[
C_f\left[
\tau\|\Delta f_t\|_2^2
+\tau^3(1+\sqrt\tau)^2\|\Delta f_t^p\|_2^2
\right].
\tag{27}
\]
Combining (15)--(16) with (27) proves
\[
\boxed{
0\le\sup_{0\le t\le T}
[E\ell_t-q_{N,H}(t)]
\le C_f[T^2+T^4(1+\sqrt T)^2]d_{N,H}^{2/3}
\le C_fT^2(1+T)^3d_{N,H}^{2/3}.
}
\tag{28}
\]
The supremum is outside the expectation. No Gronwall exponential or inverse-OU continuation is used.

## Complete revealed-spin posterior

Independently reveal every observed site with probability \(p_t=1-e^{-at}\), retaining both the mask and all revealed spin values. Denote the full record by \(Z_t(i)=\mathbf1_{\{i\ {\rm revealed}\}}\sigma_i\), its posterior mean by \(m_t^E=E_H[U_N\mid Z_t]\), and its best linear predictor by \(\widehat U_t^E\). The exact record covariance gives
\[
\operatorname{Var}(\widehat U_t^E)
=q_{N,H}\!\left(\frac{e^{at}-1}{a}\right)
\ge q_{N,H}(t).
\tag{29}
\]

The inherited finite [current-hit prediction inequality](../../critical-3d-ising-conformal-limit/work/current-hit-prediction.md) bounds the explained variance of the complete revealed-spin posterior by the mask-averaged current-hit mass, which equals \(E\ell_t\) in this clearing experiment. Orthogonal projection onto the full linear span of the record therefore gives the exact sandwich
\[
q_{N,H}(t)
\le\operatorname{Var}(\widehat U_t^E)
\le\operatorname{Var}(m_t^E)
\le E\ell_t,
\]
\[
\boxed{
E_H|m_t^E-\widehat U_t^E|^2
\le E\ell_t-q_{N,H}(t).
}
\tag{30}
\]

The mask law agrees with the terminal first-arrival mask law. This does not identify a realized current remainder with a spin posterior.

## Transfer to the complete Gaussian record

Only an explained-variance comparison is needed; no Blackwell relation or coupling of the two posterior means is asserted.

For one symmetric binary-input channel, write its two output densities as \(k_\pm\), let
\(\nu=(k_++k_-)/2\), and let \(h=(k_+-k_-)/(k_++k_-)\). Put \(q=E_\nu h^2\). Conditional on all other coordinate outputs, write
\(m=E[\sigma_i\mid O]\) and \(c=\operatorname{Cov}(U_N,\sigma_i\mid O)\).
The exact binary regression identity gives additional explained variance
\[
c^2E_\nu\frac{h^2}{1-m^2h^2}
\le\frac{c^2q}{1-m^2}.
\tag{31}
\]
The right side is exactly the gain of an independent reveal with probability \(q\). Degenerate conditional priors have \(c=0\) and zero gain. Replacing coordinates successively proves the erasure upper comparison for arbitrary dependent binary priors and arbitrary square-integrable targets. This scalar comparison is inherited from [native-channel-universality.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/native-channel-universality.md); (31) records its needed scope.

For the Gaussian coordinate \(\sqrt s\,B+\xi\) with a fair sign \(B\), let \(q(s)\) be its explained variance. In its Brownian sufficient-statistic version the scalar posterior mean satisfies
\[
dm_s=(1-m_s^2)\,dI_s,\qquad
q'(s)=E(1-m_s^2)^2\le1-q(s),\qquad q(0)=0.
\tag{32}
\]
Thus
\[
\boxed{q(s)\le1-e^{-s}\qquad(s\ge0).}
\tag{33}
\]
This matches the clearing mask exactly, at every strength, and avoids a small-precision approximation.

Applying (31)--(33) to every coordinate of (5) gives
\[
\operatorname{Var}_H(E_H[U_N\mid Y_{N,t}])
\le\operatorname{Var}_H(m_t^E)
\le E\ell_t.
\tag{34}
\]
The optimal full Gaussian-record linear predictor in (5) has explained variance exactly \(q_{N,H}(t)\). Its nonlinear excess is the corresponding orthogonal-projection difference, so
\[
\boxed{
E_H\left|E_H[U_N\mid Y_{N,t}]
-\widehat U_{N,t}^{\,G}\right|^2
\le E\ell_t-q_{N,H}(t).
}
\tag{35}
\]
Equations (28), (30), and (35) prove both posterior bounds with the same native growing-time cost.

## Actual critical passage and polynomial window

At each fixed real \(N\), first choose any finite deterministic \(T_N\), then exhaust the free outer boxes. The source and observed site sets are finite at this stage. Their moments converge to the prescribed critical state, hence \(d_{N,H}\to d_N\), \(K_{0,H}\to K_0\), and \(f_{0,H}\to f_0\).

For each fixed strength, the finite spin marginals and their Gaussian-mixture or erasure output laws give convergence of their bounded-target posterior risks. In (28), (30), and (35), the bound is already uniform through the chosen finite horizon; passing at each strength and taking the supremum afterward preserves that bound. It is unnecessary to construct an infinite adaptive current history, to assume a spatial limit for a random remainder, or to demand an exhaustion rate uniform in \(N\).

Every subsequent mean current-gap statement has the explicit meaning
\[
\mathfrak G_N(t)=\limsup_{H\uparrow\mathbb Z^3}
\left[E_H\ell_{H,t}-q_{N,H}(t)\right].
\]
Thus (28) gives \(\sup_{t\le T}\mathfrak G_N(t)\le
C_fT^2(1+T)^3d_N^{2/3}\). This notation does not define an adaptive current process in the infinite state.

For a signed test, write \(f=(g_1+f)-g_1\), with one fixed smooth \(g_1\ge|f|\), and enlarge the fixed envelope in (2) to dominate both nonnegative tests and the observed box. Conditional expectation and each full linear predictor are linear in the source. The squared triangle inequality therefore gives the same estimate, with a changed constant, for the original signed source. The same argument handles a fixed finite family and its mixed averaged conditional covariances.

Consequently (1) holds in the actual state. In particular,
\[
\boxed{
T_N=o(d_N^{-2/15})
\quad\Longrightarrow\quad
\sup_{0\le t\le T_N}
E_\mu\left|E_\mu[U_N\mid Y_{N,t}]
-\widehat U_{N,t}^{\,G}\right|^2\longrightarrow0.
}
\tag{36}
\]
The complete erasure posterior has the same conclusion. One explicit choice is
\[
T_N=d_N^{-1/15},\qquad
\sup_{0\le t\le T_N}
E_\mu\left|E_\mu[U_N\mid Y_{N,t}]
-\widehat U_{N,t}^{\,G}\right|^2
\le C_f d_N^{1/3}
\tag{37}
\]
for large \(N\).

The bound also says that the averaged posterior covariance of any fixed finite source vector differs from its exact lattice Gaussian Schur complement by \(o(1)\), uniformly on the same interval. It does not say that the random conditional covariance or the full conditional law converges on that growing interval.

For a source supported entirely inside the observed set, a supplementary bound is available. First in each finite outer box,
\[
f_t=K_t h_N,\qquad
(h_N)_i=N^{-3/2}f(i/N),\qquad
\|h_N\|_2\le C_f.
\tag{38}
\]
Thus \(\|\beta_{\eta,t}\|_2\le\|h_N\|_2\), and (20) improves (21) to
\(\|\beta_{\eta,t}\|_\infty\le C_fN^{-3/2}\eta^{-1}\).
The same jump proof, followed by the stated finite-box passage, gives \(\mathfrak G_N(t)\le C_f(t^2+t^4)d_N^{2/3}\).
Independently, linear reconstruction gives
\[
0\le \mathfrak G_N(t)\le v_0-q_N(t)
=h_N^{\mathsf T}K_0(I+tK_0)^{-1}h_N
\le C_f/t .
\tag{39}
\]
Splitting at \(t=d_N^{-2/15}\) proves a uniform all-strength bound
\[
\boxed{
\sup_{t\ge0}
E_\mu\left|E_\mu[U_N\mid Y_{N,t}]
-\widehat U_{N,t}^{\,G}\right|^2
\le C_f d_N^{2/15}.
}
\tag{40}
\]
The corresponding erasure and mean current-gap bounds hold as well. The large-strength tail in (39) is elementary linear reconstruction; the current estimate pays the small and moderate strengths. For sources outside \(D\), that tail argument is unavailable, and (36) is the relevant conclusion.

## Uniformity through the actual cooling crossover

The same estimate is uniform in the actual zero-field cooling law
\[
E_B=\beta_c\sum_{e:\,e\cap B_N\ne\varnothing}\sigma_e,\qquad
dQ_s=\frac{e^{-sE_B}}{\mu e^{-sE_B}}\,d\mu,\qquad 0\le s\le1,
\tag{41}
\]
including every edge meeting the buffered box. Indeed GKS gives \(G_{Q_s}\le G_c\), and the adopted raw fourth-deficit comparison gives
\(-\kappa_{4,Q_s}(G_N^{\rm env})\le d_N\). All spatial, moment, and current estimates above use just these two majorants. The finite current identities also hold with the actual weakened couplings. At fixed \(N,s\), free exhaustion gives exactly the bounded local tilt (41) with its displayed normalizer.

Let \(\widehat U_{N,s,t}^{\,G}\) use the exact covariance of \(Q_s\) in (3)--(5), retaining the original source coefficients in (2). For the true crossover \(s_N^*\), the result is therefore
\[
\boxed{
\sup_{0\le s\le s_N^*}\sup_{0\le t\le T}
E_{Q_s}\left|
E_{Q_s}[U_N\mid Y_{N,t}]
-\widehat U_{N,s,t}^{\,G}
\right|^2
\le C_fT^2(1+T)^3d_N^{2/3}.
}
\tag{42}
\]
The erasure conclusion and the supported-source refinement are uniform as well. This preserves the actual cooling law and gives a growing-strength source-prediction statement throughout its crossover. It does not differentiate the comparison in \(s\).

## The critical Gaussian comparator at diverging strength

For the original translation-invariant critical law, the microscopic linear benchmark has a further rate-free limit. This section concerns that law only; the cooled comparison in (42) continues to retain its own exact covariance. Write \(\mathcal G=\mathsf G_{A_c}\) for the already constructed classical Gaussian field, and let
\[
\mathscr F_D^{\mathcal G}
=\sigma\{\mathcal G(\phi):\phi\in C_c^\infty(D)\},
\qquad
M_D(f)=E[\mathcal G(f)\mid\mathscr F_D^{\mathcal G}],
\qquad
q_D(f)=E M_D(f)^2.
\tag{43}
\]
The field and these quantities are zero when \(A_c=0\). For every deterministic sequence \(t_N\to\infty\), without a rate restriction,
\[
\boxed{q_N(\infty)\longrightarrow q_D(f),
\qquad q_N(t_N)\longrightarrow q_D(f).}
\tag{44}
\]
Here \(q_N(\infty)\) is the explained variance of the best linear predictor from all actual spins in \(I_N\). It is also the complete-data Gaussian Schur prediction for their matched covariance; it is not the explained variance of their full nonlinear spin posterior.

### Native Fourier coercivity on the positive branch

Assume first \(A_c>0\). Let \(g_c(k)\) be the actual critical Fourier density and \(\mathscr E(k)=2\sum_j(1-\cos k_j)\). The [native axis construction](native-momentum-response.md) gives a Stieltjes atom of mass \(4\pi A_c\) at zero, and retains the small-momentum lower comparison
\[
g_c(k)\ge S_c\bigl(2(1-\cos\|k\|_1)\bigr)-C_0.
\]
The atom bounds the right side below by \(c|k|^{-2}\) at sufficiently small nonzero \(k\). Away from zero, the same note's finite-energy bound \(g_c\ge c_*>0\) supplies the remaining lower bound. The ordinary infrared estimate supplies the upper bound. Thus, almost everywhere on the whole Brillouin zone,
\[
\boxed{\frac c{\mathscr E(k)}\le g_c(k)
\le\frac C{\mathscr E(k)}.}
\tag{45}
\]
The constants may depend on the positive amplitude. This is derived from the original critical density; it is not imposed on an auxiliary Gaussian model.

Use Fourier convention \(\widehat h(p)=\int e^{-ip\cdot x}h(x)\,dx\), with integration factor \((2\pi)^{-3}\). For a finite sequence of real cell charges \(q_x\), define the step density
\[
h_N(x)=N^3q_j\quad\text{on }Q_{N,j},
\qquad
D_{h,N}(p)=\sum_jq_j e^{-ip\cdot j/N}.
\]
Its field variable is \(\sqrt N\sum_jq_j\sigma_j\). Its native covariance energy is exactly
\[
\mathcal E_N(h_N)
=N\sum_{i,j}q_iq_jG_c(i-j)
=\int_{[-\pi N,\pi N]^3}
F_N(p)|D_{h,N}(p)|^2\,\frac{dp}{(2\pi)^3},
\qquad F_N(p)=N^{-2}g_c(p/N).
\tag{46}
\]
Extend \(F_N\) by zero outside this zone. For
\(b(k)=\prod_j e^{-ik_j/2}\operatorname{sinc}(k_j/2)\), the exact cell formula is
\(\widehat h_N(p)=b(p/N)D_{h,N}(p)\).
On the central zone \(|b|\ge(2/\pi)^3\); furthermore
\(\sum_{m\in\mathbb Z^3}|b(k+2\pi m)|^2=1\).
The last identity is Parseval for the Fourier coefficients of the unit-cell exponential, coordinate by coordinate. Since the central representative minimizes \(|p+2\pi Nm|\), these identities show
\[
\|h_N\|_{\dot H^{-1}}^2
\asymp\int_{[-\pi N,\pi N]^3}
\frac{|D_{h,N}(p)|^2}{|p|^2}\,\frac{dp}{(2\pi)^3}.
\]
Equation (45) and \(N^2\mathscr E(p/N)\asymp|p|^2\) on that zone therefore give the uniform form comparison
\[
\boxed{c\|h_N\|_{\dot H^{-1}}^2
\le\mathcal E_N(h_N)
\le C\|h_N\|_{\dot H^{-1}}^2.}
\tag{47}
\]
This controls every microscopic linear filter, including filters concentrated near the observation boundary. No smoothness of an optimizing filter has been assumed.

### Variational passage with boundary charges retained

The existing full Schwartz covariance convergence implies that the positive measures \(F_N(p)\,dp\) converge vaguely to \(4\pi A_c|p|^{-2}\,dp\). One can test this directly with band-limited Schwartz functions: their sampled Fourier sums have no noncentral alias in the Brillouin zone for sufficiently large \(N\), and polarization gives arbitrary smooth compact frequency tests. The infrared majorant \(F_N(p)\le C|p|^{-2}\) controls the origin. No pointwise full-momentum asymptotic is needed.

Suppose step densities \(h_N\) are supported in the retained observation cells and have bounded \(\mathcal E_N(h_N)\). By (47), a subsequence converges weakly in \(\dot H^{-1}\) to a distribution \(h\) supported in \(\overline D\). Their Fourier transforms converge uniformly on each bounded frequency set. Indeed, choose one smooth compact cutoff equal to one near \(\overline D\); the pairing with that cutoff times \(e^{-ip\cdot x}\) gives pointwise convergence, and the bounded \(\dot H^{-1}\) norms give uniform bounds on the frequency derivatives there. The same local convergence holds for \(D_{h,N}=\widehat h_N/b(p/N)\), since \(b(p/N)\to1\) locally uniformly.

For any nonnegative smooth compact frequency cutoff \(\chi\le1\), vague convergence and this uniform convergence give
\[
\int\chi F_N|D_{h,N}|^2\,\frac{dp}{(2\pi)^3}
\longrightarrow
4\pi A_c\int\frac{\chi(p)|\widehat h(p)|^2}{|p|^2}\,\frac{dp}{(2\pi)^3}.
\]
Increasing the cutoffs proves
\[
\liminf_N\mathcal E_N(h_N)\ge\mathcal E(h),
\qquad
\mathcal E(h)=4\pi A_c\|h\|_{\dot H^{-1}}^2.
\tag{48}
\]

Let \(f_N\) be the step density with value \(f(j/N)\) on each full lattice cell, so its field variable is exactly \(U_N\). Poisson summation gives
\[
D_{f,N}(p)=\sum_{m\in\mathbb Z^3}\widehat f(p+2\pi Nm).
\]
On the central zone this has a uniform Schwartz tail: for every fixed \(M\),
\(|D_{f,N}(p)|\le C_{f,M}(1+|p|)^{-M}\), for \(N\ge1\).
Frequency Cauchy–Schwarz, the infrared majorant, and the bounded energy of \(h_N\) make the cross-energy tail uniformly small. The preceding local convergence therefore also proves
\[
\mathcal E_N(f_N,h_N)\longrightarrow\mathcal E(f,h).
\tag{49}
\]

For a box \(D\), the closure of \(C_c^\infty(D)\) in \(\dot H^{-1}\) is exactly the set of \(\dot H^{-1}\) distributions supported in \(\overline D\). To see the nontrivial inclusion, contract a supported distribution slightly toward the center of the box and then mollify inside the remaining gap. Translation and dilation are strongly continuous in \(\dot H^{-1}\), and mollification is strongly continuous there. This also explains why boundary-supported charges must be retained in (48).

The finite and continuum variational formulas are consequently
\[
q_N(\infty)
=\sup_{h_N\ {m on}\ I_N}
\{2\mathcal E_N(f_N,h_N)-\mathcal E_N(h_N)\},
\]
\[
q_D(f)=\sup_{h\in\overline{C_c^\infty(D)}^{\dot H^{-1}}}
\{2\mathcal E(f,h)-\mathcal E(h)\}.
\tag{50}
\]
A finite optimizer satisfies \(\mathcal E_N(h_N)=q_N(\infty)\le v_0\). Apply (47)--(49) to these optimizers to obtain the upper limit in (44). For the lower limit, sample any fixed \(h\in C_c^\infty(D)\); its support lies in retained cells for large \(N\), and the original covariance theorem passes both energies in (50). Density then gives the full lower bound. This proves \(q_N(\infty)\to q_D(f)\).

At each fixed \(T\), the already paid fixed-strength covariance comparison gives \(q_N(T)\to q_D(T)\), the continuum Gaussian prediction with precision \(T\) in \(D\). Spectral monotone convergence gives \(q_D(T)\uparrow q_D(f)\). For any \(t_N\to\infty\),
\[
q_N(T)\le q_N(t_N)\le q_N(\infty)
\]
eventually. Sending \(N\to\infty\), then \(T\to\infty\), proves the second part of (44). If \(A_c=0\), both parts follow immediately from \(0\le q_N(t)\le v_0\to0\). Thus (44) holds on either amplitude alternative, without a quantitative covariance convergence rate.

### Actual prediction at infinite continuum precision

On \(A_c>0\), let \(h_*\) be the continuum projection in (50), so \(M_D(f)=\mathcal G(h_*)\), defined by \(\dot H^{-1}\) completion. Choose \(h_j\in C_c^\infty(D)\) tending to \(h_*\) in its covariance norm. Each smooth readout
\[
R_{N,t}^{(j)}
=\frac{N^{-3/2}}{\sqrt t}
\sum_{i\in I_N}h_j(i/N)Y_{N,t,i}
=\Phi_N(h_j)+\frac{N^{-3/2}}{\sqrt t}\sum_i h_j(i/N)\xi_i
\tag{51}
\]
is a linear statistic of the actual complete record. The noise variance is \(t^{-1}N^{-3}\sum_i h_j(i/N)^2\), which tends to zero when \(t=t_N\to\infty\). Optimal linear projection gives exactly
\[
E\left|\widehat U_{N,t_N}^{\,G}-R_{N,t_N}^{(j)}\right|^2
=q_N(t_N)+\operatorname{Var}R_{N,t_N}^{(j)}
-2\operatorname{Cov}(U_N,R_{N,t_N}^{(j)}).
\tag{52}
\]
By (44) and the original field covariance convergence, its limit is
\(\mathcal E(h_*-h_j)\). First send \(N\to\infty\), then \(j\to\infty\). The full classical field theorem and this mean-square approximation prove joint convergence of the predictor with every fixed finite family of classical field probes to \(M_D(f)\) and those probes. The zero-amplitude case is again immediate by the variance bound.

Finally combine this with the actual nonlinear prediction estimate (36). For every
\[
t_N\longrightarrow\infty,
\qquad t_N=o(d_N^{-2/15}),
\]
one obtains, jointly with any fixed finite set of original classical field probes,
\[
\boxed{
\left(U_N,E[U_N\mid Y_{N,t_N}],
U_N-E[U_N\mid Y_{N,t_N}]\right)
\Longrightarrow
\left(\mathcal G(f),M_D(f),\mathcal G(f)-M_D(f)\right).
}
\tag{53}
\]
All fixed mixed moments of the actual variables in (53), and of the additional fixed field probes, converge as well. The original pairing bound gives uniform moments of every fixed order for each classical source, while conditional Jensen gives \(E|E[U_N\mid Y]|^p\le E|U_N|^p\), uniformly in the observation strength. Higher moments therefore supply the required uniform integrability after joint weak convergence. The last Gaussian residual is independent of \(\mathscr F_D^{\mathcal G}\); for a finite source family, the limiting averaged posterior covariance is the corresponding Gaussian conditional covariance. The proof gives the explicit mean-square smooth-readout approximation (51)--(52), together with the error in (1).

This does not give convergence of the full random posterior law, random conditional variance, or residual independence from arbitrary changing microscopic-record statistics. A joint Gaussian limit of the displayed variables and convergence of averaged prediction risk do not exclude further even information in that record. The proof does not compare the actual posterior conditioned on every spin in \(I_N\) with its continuum counterpart: \(q_N(\infty)\) in (44) remains a linear benchmark.

## Remaining energy and covariance obligation

The matrix \(K_0\), vector \(f_0\), and predictor in (3)--(5) retain the exact original lattice covariance in the quantitative estimate. Equations (44)--(53) additionally pay its rate-free, diverging-strength critical limit. They use translation invariance and the positive-branch Fourier coercivity, with the zero branch handled separately. No such limiting comparator is asserted uniformly over the inhomogeneous cooled family (42).

The present polynomial window is larger than the previously paid complete-likelihood window. The conclusions are also different: (36) controls the nonlinear excess of a linear spin source in the complete record, while [growing-bulk-response.md](growing-bulk-response.md) controls the law of the record itself. Neither result is promoted to the other.

The actual even energy \(E_B\), the insertion \(T_\theta\), and its slow heat-bath component are not linear spin sources. Their full-spin covariance comparison does not supply the rooted profile bracket (9) with a vanishing positive fourth tensor. Likewise the uniform thermal endpoint total variation cannot be differentiated without paying its energy-weighted derivative budget. No improved bound on \(E\operatorname{Var}(\theta_N^*E_B\mid Y)\), no vanishing covariance-transported thermal Fisher length, and no non-Gaussianity contradiction have been proved here. The full research target remains unresolved.
