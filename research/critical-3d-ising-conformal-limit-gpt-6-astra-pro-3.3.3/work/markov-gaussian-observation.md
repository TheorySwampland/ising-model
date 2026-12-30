# The signed boundary remainder as an Ising response integral

Written 2026-10-07 by the current-mixing investigator, unit Ising 3.3.3. The original source checkpoint is [f245ef496b4de1c8fba44871c6b1f1f2afa9163c](https://github.com/TheorySwampland/ising-model/commit/f245ef496b4de1c8fba44871c6b1f1f2afa9163c). No peer or frozen manuscript was modified.

The full signed gluing error has an exact representation as a time integral of responses in the original finite Ising graph, with explicitly sampled fields on its separating plane. For a signed linear predictor, the integrand uses only truncated two-point functions. Ding–Song–Sun and finite energy give an exponential time tail whose constant is independent of the exterior box. Under an additional two-point power upper bound, the remaining interval has length \(O(\log(1/a))\). The linear vanishing criterion is a contradiction interface under hypothetical joint Gaussian trace moments; the separately established Riesz two-point lower bound prevents it from being a prospective linear smallness estimate in that regime. The open strong-approximation problem retains nonlinear polynomial predictors in the exact identity GF7.

The last two sections rigorously exclude two shortcuts: comparison with the zero-field signed response alone, and treating Gaussian observations of arbitrary coarse sums as field-only perturbations of the same ferromagnetic graph. Neither exclusion concerns the truth of the original critical three-dimensional conjecture.

## 1. Observe the microscopic plane through independent Gaussian channels

First let \(\Gamma=(V,E)\) be any finite graph, with zero-field ferromagnetic Ising law

\[
\mu_0(\sigma)=Z_0^{-1}\exp\!\left(\sum_{ij\in E}K_{ij}\sigma_i\sigma_j\right),
\qquad K_{ij}\ge0.
\]

Fix a vertex set \(B\subset V\). Sample \(\sigma\sim\mu_0\), and independently sample standard Brownian motions \(W_z(s)\), \(z\in B\). The observation process and its filtration are

\[
Y_z(s)=s\sigma_z+W_z(s),\qquad
\mathcal F_s=\sigma\{Y_z(u):z\in B,\ 0\le u\le s\}.
\tag{GF1}
\]

The filtration is given the usual completion. All expectations \(\mathbf E\) below average both the originally sampled spins and the observation noise. For a deterministic finite field \(h\in\mathbb R^B\), let \(\langle\cdot\rangle_h\) be the Ising law on the same graph, with the same couplings and additional fields \(h_z\) on \(B\), zero elsewhere. It is not an independent random-field model: in the expressions below its field is sampled by GF1 and therefore is correlated with the planted spin configuration.

For every \(s\ge0\), the posterior is exactly

\[
\mathbb P(\sigma=\tau\mid\mathcal F_s)
=\frac{\mu_0(\tau)\exp\{\sum_{z\in B}Y_z(s)\tau_z\}}
{\sum_{\omega}\mu_0(\omega)\exp\{\sum_{z\in B}Y_z(s)\omega_z\}}
=\mu_{Y(s)}(\tau).
\tag{GF2}
\]

Here is a finite proof, including why the full observation history adds nothing at a fixed time. Conditional on \(\sigma=\tau\), successive observation increments on a finite time partition are independent Gaussian vectors with mean \(\tau_B\,du\) and covariance \(du\,I\). Their likelihood ratio relative to zero drift is

\[
\exp\!\left\{\sum_{z\in B}\tau_zY_z(s)-\frac{s}{2}\sum_{z\in B}\tau_z^2\right\}.
\]

The quadratic sum equals the constant \(|B|\). The formula is independent of the interior partition times. Bayes' rule first proves GF2 for any finite observation partition ending at \(s\); rational partitions and continuity then give it for \(\mathcal F_s\). In particular, the quadratic likelihood term does not alter a single coupling.

This is the finite-spin specialization of the Bayesian form of stochastic localization. The general construction is discussed by Klartag–Putterman, *Spectral monotonicity under Gaussian convolution*, [arXiv:2107.09496v2](https://arxiv.org/pdf/2107.09496v2), §4, Proposition 4.1 and (46)–(50). That proposition is written for a density on Euclidean space. The finite proof above supplies the discrete version actually used here, without a density or log-concavity premise.

## 2. An exact energy identity, with the entire gluing denominator retained

Let \(R=R(\sigma)\) be any real observable on the finite spin space. Set

\[
F_R(h)=\langle R\rangle_h,
\quad m_z(h)=\langle\sigma_z\rangle_h,
\quad r_z(h)=\operatorname{Cov}_h(R,\sigma_z).
\]

Finite differentiation gives

\[
\partial_{h_z}F_R=r_z,
\qquad
\partial_{h_z}^2F_R=-2m_zr_z.
\tag{GF3}
\]

The second identity follows by differentiating the first and using \(\sigma_z^2=1\). It holds whether or not \(R\) itself contains \(\sigma_z\), and whether or not its coefficients have signs.

Define the innovations

\[
\overline W_z(s)=Y_z(s)-\int_0^s m_z(Y(u))\,du.
\]

They form a Brownian vector in \(\mathcal F_s\). Indeed, GF2 and the tower property make each increment a martingale increment; subtracting the finite-variation drift does not change the quadratic covariations \(\langle\overline W_z,\overline W_w\rangle_s=s\mathbf1_{z=w}\). The continuous martingale characterization of Brownian motion applies. All drift terms are bounded at this finite stage.

Itô's formula and GF3 now give the explicit posterior-mean martingale

\[
M_s:=\mathbf E[R\mid\mathcal F_s]=F_R(Y(s)),
\qquad
dM_s=\sum_{z\in B}r_z(Y(s))\,d\overline W_z(s).
\tag{GF4}
\]

The \(m_zr_z\,ds\) drift from \(dY_z\) cancels its Itô second-derivative term. Since the finite observable is bounded, this is a bounded, square-integrable martingale.

Almost surely, \(Y_z(s)/s\to\sigma_z\) for every \(z\in B\). The limiting observation sigma-field therefore contains \(\sigma_B\); after these spins are known, the observations reveal only the independent Brownian motions. Thus \(M_s\to\mathbb E_{\mu_0}[R\mid\sigma_B]\) in \(L^2\). The martingale isometry proves

\[
\boxed{
\mathbb E_{\mu_0}\left|\mathbb E_{\mu_0}[R\mid\sigma_B]\right|^2
=(\mathbb E_{\mu_0}R)^2
+\int_0^\infty\mathbf E\sum_{z\in B}
\operatorname{Cov}_{Y(s)}(R,\sigma_z)^2\,ds.
}
\tag{GF5}
\]

For each finite \(T\), its tail has the independent interpretation

\[
\int_T^\infty\mathbf E\sum_z r_z(Y(s))^2\,ds
=\mathbf E\left|\mathbb E[R\mid\sigma_B]-\mathbf E[R\mid\mathcal F_T]\right|^2.
\tag{GF6}
\]

Now take the symmetric free nearest-neighbor box and separating site plane of [markov-boundary-gluing.md](markov-boundary-gluing.md), SG1–SG4. Let \(X\) be a positive-half linear spin sum and \(P=P(\sigma_B)\) any real plane observable. In the notation of that manuscript, \(m=U_X/V\), \(V>0\), and \(d\mu_B=V^2d\mu_B^0/\|V\|_0^2\). Apply GF5 to \(R=X-P\). It gives exactly

\[
\boxed{
\frac{\|U_X-PV\|_0^2}{\|V\|_0^2}
=(\mathbb E[X-P])^2
+\int_0^\infty\mathbf E\sum_{z\in B}
\operatorname{Cov}_{Y(s)}(X-P,\sigma_z)^2\,ds.
}
\tag{GF7}
\]

In particular, the mean term is zero for an odd (P). Under global spin-flip symmetry the optimum approximation to the odd \(m\) can be taken odd, so the centering term is not an obstacle to the polynomial projection formulation. GF7 keeps the full \(V\) and all signed cancellations in \(U_X-PV\). It is not a truncation of positive source coefficients or a replacement of the true plane marginal.

For a signed linear predictor \(P=L=\sum_{z\in B}\ell_z\sigma_z\), write

\[
R=X-L=\sum_{i\in V}a_i\sigma_i.
\]

The integrand is then expressed entirely through actual truncated two-point functions:

\[
\operatorname{Cov}_{Y(s)}(R,\sigma_z)
=\sum_i a_i\bigl(\langle\sigma_i\sigma_z\rangle_{Y(s)}
-\langle\sigma_i\rangle_{Y(s)}\langle\sigma_z\rangle_{Y(s)}\bigr).
\tag{GF8}
\]

The sum in GF8 is taken with its signs before squaring. At a single time \(s\), all expectations in the integral may equivalently be evaluated with \(Y(s)=s\sigma_B+\sqrt{s}\,\xi\), where \(\xi\) is an independent standard Gaussian vector. No simulation of a whole path is needed to define this finite expectation. For a nonlinear (P), GF7 still holds, but GF8 is replaced by covariance with that nonlinear observable; it is not then a two-point-only statement.

## 3. DSS supplies a single-site variance factor

Let

\[
G_\Gamma^0(i,z)=\langle\sigma_i\sigma_z\rangle_0,
\qquad A_z(R)=\sum_i|a_i|G_\Gamma^0(i,z),
\qquad K_\Gamma(R)=\sum_{z\in B}A_z(R)^2.
\tag{GF9}
\]

For every finite field \(h\), let

\[
v_z(h)=\operatorname{Var}_h(\sigma_z)=1-m_z(h)^2.
\]

Ding–Song–Sun [arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3), Theorem 1.1, with a virtual \(+\infty/-\infty\) field only at \(z\), gives

\[
0\le\langle\sigma_i\mid\sigma_z=+1\rangle_h
-\langle\sigma_i\mid\sigma_z=-1\rangle_h
\le2G_\Gamma^0(i,z).
\tag{GF10}
\]

For \(i=z\) this is the elementary equality \(2=2G_\Gamma^0(z,z)\). For \(i\ne z\), the theorem allows the arbitrary finite background \(h\); the comparison graph is the original graph with the background fields set to zero. No observations have pinned or removed a vertex in GF1. The pin in GF10 is used only to compute a conditional jump.

Writing \(p=\mathbb P_h(\sigma_z=+1)\), the binary covariance identity is

\[
\operatorname{Cov}_h(R,\sigma_z)
=2p(1-p)\left(\langle R\mid\sigma_z=+1\rangle_h
-\langle R\mid\sigma_z=-1\rangle_h\right).
\]

Taking absolute coefficients in the jump and using \(v_z=4p(1-p)\) proves

\[
\boxed{\quad
|\operatorname{Cov}_h(R,\sigma_z)|\le v_z(h)A_z(R).
\quad}
\tag{GF11}
\]

In particular, there is no division by a possibly small conditional single-spin variance. The same DSS jump is used in peer 3.3.5, *boundary-response.md*, §1; GF11 retains its exact binary variance factor for continuous noisy observation instead of taking \(p(1-p)\le1/4\) immediately.

## 4. Uniform exponential time tail from finite energy

Assume

\[
J_*:=\max_{z\in B}\sum_{i:iz\in E}K_{iz}<\infty.
\]

This bound is independent of the outer box for the homogeneous cubic lattice: \(J_*\le6\beta\). Integrating every spin except \(\sigma_z\) gives

\[
m_z(h)=\tanh\bigl(h_z+b_z(h_{B\setminus\{z\}})\bigr),
\qquad |b_z|\le J_*.
\tag{GF12}
\]

To see the bound, separate \(e^{h_z\sigma_z}\) in the two partial partition functions \(Z_+,Z_-\). Flipping \(\sigma_z\) changes each configuration weight by a factor in \([e^{-2J_*},e^{2J_*}]\), independently of all other fields. Thus \(|\tfrac12\log(Z_+/Z_-)|\le J_*\).

For \(s\ge4J_*\), on \(|Y_z(s)|\ge s/2\) one has \(|Y_z(s)+b_z|\ge s/4\). Since \(\operatorname{sech}^4 x\le16e^{-4|x|}\),

\[
v_z(Y(s))^2\le16e^{-s}
\quad\hbox{on this event}.
\]

Conditionally on the original \(\sigma_z\), \(Y_z(s)=s\sigma_z+\sqrt{s}\xi_z\). Therefore

\[
\mathbb P(|Y_z(s)|<s/2)\le2e^{-s/8}.
\]

No independence between \(b_z(Y_{-z}(s))\) and \(Y_z(s)\) is needed. Enlarging the constant to cover \(s<4J_*\),

\[
\mathbf E\,v_z(Y(s))^2\le C_{J_*}e^{-s/8}
\quad(s\ge0),
\tag{GF13}
\]

where, for example, \(C_{J_*}=18e^{J_*/2}\) works. Combining GF11–GF13 gives

\[
\mathbf E\sum_{z\in B}\operatorname{Cov}_{Y(s)}(R,\sigma_z)^2
\le C_{J_*}e^{-s/8}K_\Gamma(R),
\tag{GF14}
\]

and hence

\[
\boxed{
\int_T^\infty\mathbf E\sum_z\operatorname{Cov}_{Y(s)}(R,\sigma_z)^2\,ds
\le8C_{J_*}e^{-T/8}K_\Gamma(R).
}
\tag{GF15}
\]

There is also the short-time bound

\[
\int_0^{s_0}\mathbf E\sum_z\operatorname{Cov}_{Y(s)}(R,\sigma_z)^2\,ds
\le s_0K_\Gamma(R),
\tag{GF16}
\]

directly from GF11 and \(v_z\le1\). These bounds are finite-model results. They do not assert that the signed response decreases with the field or with time.

## 5. Keep the exterior-volume limit outside the finite experiment

Return to zero-field critical free boxes \(\Gamma=\Lambda_N\) in \(\mathbb Z^3\). Fix a lattice spacing \(a>0\), a positive-half finite spin sum \(X_a\), and a deterministic finite-support plane linear sum \(L_a\), whose coefficients do not depend on \(N\). Put \(R_a=X_a-L_a\). Reflection and finite Gibbs factorization give

\[
\begin{aligned}
D_{a,L_a,N}
&:=\mathbb E_N|\mathbb E_N[X_a\mid\sigma_{B_N}]-L_a|^2\\
&=\mathbb E_N[X_aX_a^-]-2\mathbb E_N[X_aL_a]+\mathbb E_N[L_a^2].
\end{aligned}
\tag{GF17}
\]

Every term on the last line has fixed finite support at fixed \(a\), so its prescribed critical free-volume limit exists. This is the fixed-predictor version of SG4a. Denote that limit by \(D_{a,L_a}^\infty\).

Suppose a bound \(K_{\Lambda_N}(R_a)\le K_a<\infty\) holds for all sufficiently large \(N\). Define the finite experiment's integral

\[
I_{a,L_a,N}(T)=\int_0^T\mathbf E_N\sum_{z\in B_N}
\operatorname{Cov}_{Y(s)}(R_a,\sigma_z)^2\,ds.
\]

GF5 and GF15 imply, without assuming any limit for the random-field laws,

\[
\limsup_{N\to\infty} I_{a,L_a,N}(T)
\le D_{a,L_a}^\infty
\le\liminf_{N\to\infty} I_{a,L_a,N}(T)
+C_\beta e^{-T/8}K_a.
\tag{GF18}
\]

For clarity, the integral and its planted expectation are computed separately in each finite box. Taking a limsup or liminf of those real numbers requires no coupling of their Brownian motions, no infinite-plane Gaussian field, no limiting random-field Gibbs measure, and no conditional-independence assertion for infinite half-spaces.

## 6. A logarithmic cutoff under an explicitly additional power bound

Fix prospective parameters \(c>0\), \(1/2<\Delta<1\), and write \(p=2\Delta\in(1,2)\). Assume, only in this section and its uses, the uniform two-point upper bound

\[
G(x)=\langle\sigma_0\sigma_x\rangle_{\beta_c}^0
\le C(1+|x|)^{-p}.
\tag{P}
\]

This is not presently an unconditional input for the actual model with the target exponent. The usual \(C(1+|x|)^{-1}\) upper bound alone does not give the plane-square summability below.

Let \(f\in C_c^\infty(\{x_1>0\})\) have support a positive distance from the plane, let \(h\in C_c^\infty(\mathbb R^2)\) be real, and put

\[
X_a=c\,a^{3-\Delta}\sum_x f(ax)\sigma_x,
\qquad L_a=T_a(h)=c\,a^{2-\Delta}\sum_z h(az)\sigma_{(0,z)}.
\tag{GF19}
\]

Griffiths monotonicity gives \(G_{\Lambda_N}^0\le G\). For \(z\in\mathbb Z^2\), the resulting absolute response envelope satisfies

\[
\begin{aligned}
A_{(0,z)}(R_a)
&\le c a^{3-\Delta}\sum_x|f(ax)|G(x-(0,z))\\
&\quad+c a^{2-\Delta}\sum_y|h(ay)|G((0,y-z))\\
&\le C_{f,h}\,a^\Delta(1+|az|)^{-p},
\end{aligned}
\tag{GF20}
\]

uniformly in \(N\) once the supports are inside its box. Here and below the constants may depend on \(c,\Delta,C,f,h,\beta_c\), but not on \(a,N,z\).

For completeness, take a fixed ball containing the scaled supports. When \(az\) stays in a fixed enlargement of that ball, the positive distance of the bulk support from the plane makes its first sum at most \(C a^{3-\Delta}a^{-3}a^p=C a^\Delta\). For the plane sum, the two-dimensional shell estimate

\[
\sum_{|y-z|\le C/a}(1+|y-z|)^{-p}\le C'a^{p-2}
\]

uses \(p<2\) and gives \(C a^{2-\Delta}a^{p-2}=C a^\Delta\). It includes the on-site term. Outside a fixed larger ball, every source is at distance at least \(c_0|az|/a\) from \((0,z)\); its total absolute bulk or plane coefficient mass then gives the displayed extra factor \((1+|az|)^{-p}\). These two regions prove GF20.

Squaring and summing over the entire infinite plane gives

\[
K_{\Lambda_N}(R_a)\le
C_{f,h}a^p\sum_{z\in\mathbb Z^2}(1+|az|)^{-2p}
\le C_{f,h}a^{p-2}.
\tag{GF21}
\]

The last sum is \(O(a^{-2})\) precisely because \(2p>2\). Both restrictions \(p<2\) and \(p>1\) are thus used, at different steps.

For any fixed \(\varepsilon>0\), choose

\[
T_a=8(2-p+\varepsilon)\log(1/a),\qquad 0<a<1.
\tag{GF22}
\]

Equations GF15, GF18 and GF21 prove the uniform finite-time reduction

\[
\boxed{
0\le D_{a,L_a}^\infty
-\limsup_{N\to\infty} I_{a,L_a,N}(T_a)
\le C_{f,h}a^\varepsilon.
}
\tag{GF23}
\]

The same upper bound holds with liminf in place of limsup. The outer volume is taken at each fixed \(a\) and its fixed \(T_a\). GF23 is a quantitative theorem about the full signed conditional remainder under (P); it does not bound the retained interval by a quantity tending to zero.

## 7. A two-point response condition for the original strong approximation

Fix the smooth plane probe family \(h_1,h_2,\ldots\) and polynomial spaces \(\mathcal P_{a,M}\) used in SG4b. For each \(M\), choose deterministic coefficients \(\ell_{M,1},\ldots,\ell_{M,M}\), independent of \(a,N\), and put

\[
L_{a,M}=\sum_{j=1}^M\ell_{M,j}T_a(h_j),
\qquad R_{a,M}=X_a-L_{a,M}.
\]

At fixed \(M\) this is GF19 with the single fixed test \(h=\sum_j\ell_{M,j}h_j\); the constant \(C_M\) in GF21–GF23 need not be uniform in \(M\). Because the \(a\)-limit comes before the \(M\)-limit, this causes no exchange of quantifiers.

Here is an explicit sufficient condition under (P):

\[
\boxed{
\lim_{M\to\infty}\limsup_{a\downarrow0}\limsup_{N\to\infty}
\int_0^{T_a}\mathbf E_N\sum_{z\in B_N}
\left[\sum_i a_i^{(a,M)}
\operatorname{Cov}_{Y(s)}(\sigma_i,\sigma_z)\right]^2\,ds=0.
}
\tag{GF24}
\]

The coefficients \(a_i^{(a,M)}\) are exactly those of \(R_{a,M}\), including the signed plane predictor. Every law in this formula is specified by GF1–GF2 on the original finite graph. When GF24 is used in a hypothetical Gaussian subsequence argument, every \(a\)-limit in GF24 and its following implication is restricted to that same sequence; no further sequence is selected. If GF24 holds, GF23 gives

\[
\lim_{M\to\infty}\limsup_{a\downarrow0}D_{a,L_{a,M}}^\infty=0.
\]

Since \(L_{a,M}\in\mathcal P_{a,M}\), the infimum in SG4a is at most this fixed-predictor defect. This proves SG4b. No inverse Gram bound for an increasing polynomial family is needed to make this implication.

Before any Gaussian hypothesis, GF24 is a linear sufficient route and need not be equivalent to approximation by nonlinear polynomials. Its advantage as a quantity to estimate is its use of only mixed-field two-point responses and an explicit finite time horizon. It is not asserted to be logically weaker than the original CA or to follow from the bounds already available.

### 7.1 The same Gaussian subsequence and fixed coefficients

Suppose one has a hypothetical Gaussian bulk subsequence with Riesz covariance and, on that same subsequence, joint moment convergence of all fixed bulk/trace test lists as required in the original *markov-non-gaussian-route.md*, (7), (13)–(14). Bulk Gaussian convergence alone does not supply this trace premise. It may instead be deduced by that manuscript's additional locally uniform Riesz two-point asymptotic together with (P).

Let \(C_M^G\) be the covariance matrix of \(T(h_1),\ldots,T(h_M)\) in that Gaussian trace, and \(b_M^G\) their covariance vector with \(X=\Phi(f)\). The Riesz trace norm is strictly positive on nonzero tests, so the stated independent test family gives \(C_M^G>0\). One can make GF24 a condition with no optimization left by choosing

\[
\ell_M=(C_M^G)^{-1}b_M^G.
\tag{GF25}
\]

These coefficients are fixed before the mesh changes. For each fixed \(M\), the finite-predictor defect converges using second moments alone. Joint moments of the fixed polynomial family also make its nonsingular Gaussian Gram matrix and its regression converge. A jointly Gaussian conditional mean is linear, so the two limiting defects agree:

\[
\lim_{a\downarrow0}D_{a,L_{a,M}}^\infty
=\lim_{a\downarrow0}D_{a,M}^\infty
=\mathbb E[XX^-]-(b_M^G)^{\mathsf T}(C_M^G)^{-1}b_M^G.
\tag{GF26}
\]

All limits here are restricted to the one chosen Gaussian/trace subsequence. Thus, within those expressly additional hypotheses, GF24 with GF25 is equivalent to the strong polynomial approximation target. This is a proved equivalence of two interfaces; neither interface has been verified to vanish for the critical model.

The original Riesz calculation gives, for a fixed reflected product test \(f(t,z)=\rho(t)h(z)\), where \(0\le\rho\in C_c^\infty((0,\infty))\) and \(0\le h\in C_c^\infty(\mathbb R^2)\) are both nonzero,

\[
d_f:=\mathbb E[XX^-]-\|\mathbb E[X\mid\hbox{all trace tests}]\|_2^2>0.
\tag{GF27}
\]

Its proof uses \(Q_q(t+u)-Q_q(t)Q_q(u)/Q_q(0)>0\): \(Q_q(t)/Q_q(0)\) is the Laplace transform of a nondegenerate positive distribution of rates, and the difference is the positive covariance of two strictly decreasing exponentials. Consequently GF24, if independently established under this Gaussian hypothesis, would yield precisely the contradiction needed by that earlier route. This file does not establish it.

### 7.2 A positive response budget from two-point data alone

For this separate conclusion, the Gaussian and higher-moment hypotheses can be dropped. Assume (P) and, along one specified sequence \(a\downarrow0\), the locally uniform two-point asymptotic
\[
c^2a^{-p}G(x_a)\longrightarrow |u|^{-p}
\quad\hbox{whenever }ax_a\to u\ne0.
\]
Keep the fixed nonnegative product test used in GF27. The bulk, plane and mixed second moments then converge by the finite Riemann-sum and near-diagonal bounds in the original route, (13)–(14). The symbols \(C_M^G,b_M^G\) and the coefficients GF25 can simply be read as the deterministic Gram matrix and covariance vector computed from the Riesz kernel. No field law, Gaussianity, trace sigma-field or higher-moment limit is required for this use of those matrices.

By GF17, the fixed linear predictor's defect converges to the right side of GF26, which is at least the positive Riesz Hilbert-space number \(d_f\). This statement uses only second moments; the *polynomial* equality in GF26 continues to require its separate joint Gaussian all-moment hypotheses.

For any fixed \(M\) with GF25, let \(C_M\) be a bound in GF21. Using GF16 with \(s_a=\lambda a^{2-p}\) and GF15 with GF22 gives

\[
\int_{s_a}^{T_a}\mathbf E_N\sum_z
\operatorname{Cov}_{Y(s)}(R_{a,M},\sigma_z)^2\,ds
\ge D_{a,L_{a,M},N}-C_M\lambda-C'_Ma^\varepsilon.
\]

Choose a fixed \(\lambda=\lambda_M>0\) sufficiently small that \(C_M\lambda\le d_f/2\). Since the right side of GF26 is at least \(d_f\),

\[
\boxed{
\liminf_{a\downarrow0}\liminf_{N\to\infty}
\int_{\lambda_M a^{2-p}}^{T_a}\mathbf E_N\sum_z
\operatorname{Cov}_{Y(s)}(R_{a,M},\sigma_z)^2\,ds
\ge d_f/2.
}
\tag{GF28}
\]

This identifies an actual finite-model response budget retained at intermediate observation times under the stated two-point premises. Both limits in GF28 follow the specified sequence and the fixed-\(a\) outer-volume order. It is a conditional consequence of (P) and the Riesz two-point asymptotic, not an unconditional bound for all actual scales, and says nothing about a high-probability event or a limiting random-field measure.

## 8. Zero-field signed orthogonality does not control this integral

The DSS comparison used in GF11 contains absolute coefficients. The following seemingly stronger replacement is false for finite ferromagnetic models:

\[
\mathbf E\sum_{z\in B}\operatorname{Cov}_{Y(s)}(R,\sigma_z)^2
\ \le\ F(s)\sum_{z\in B}\operatorname{Cov}_{0}(R,\sigma_z)^2,
\tag{FALSE}
\]

even with a model-dependent finite function \(F(s)\). The point is failure when the right side is exactly zero, not growth of a universal constant.

For an explicit calculation, use the original unit's *boundary-regression-obstruction.md*, (1)–(4): three boundary spins \(b_1,b_2,b_3\), two reflected side spins \(s^+,s^-\), and weight

\[
\exp\{J(s^++s^-)(b_1+b_2+b_3)\},\qquad \tanh J=1/2.
\]

With \(L=b_1+b_2+b_3\) and \(P=b_1b_2b_3\), direct finite summation gives

\[
\mathbb E[s^+\mid B]=\frac5{14}L-\frac17P,
\quad \ell(B)=\frac{25}{78}L,
\quad R=s^+-\ell(B),
\]

\[
\mathbb E[Rb_j]=0\quad(j=1,2,3),
\qquad
\mathbb E\left|\mathbb E[R\mid B]\right|^2=\frac3{247}>0.
\tag{GF29}
\]

In particular, GF5 already proves that the integral of the left side of FALSE is \(3/247\), although its proposed right side is identically zero.

One can identify the creation of the response at arbitrarily small positive times. The same finite identities give

\[
q:=\mathbb E[RP]=-\frac{21}{247}.
\]

For fields \(h=(h_1,h_2,h_3)\) on these boundary spins,

\[
F_R(h)=\frac{\mathbb E[R e^{h\cdot B}]}{\mathbb E[e^{h\cdot B}]}
=q h_1h_2h_3+O(|h|^5),
\qquad
\operatorname{Cov}_h(R,b_j)=q\prod_{i\ne j}h_i+O(|h|^4).
\tag{GF30}
\]

Indeed, spin flip removes even Taylor degrees, all linear terms vanish by GF29, and every cubic with a repeated index reduces to an already vanishing \(\mathbb E[Rb_j]\). The only cubic left is the product of all three coordinates. Finite-spin cumulant bounds give bounded derivatives of each required order, so the derivative remainder can be bounded by \(C|h|^4\) globally.

Substitute \(h=Y(s)=sB+\sqrt{s}\xi\). Conditionally on \(B\), independent noise gives \(\mathbf E[h_i^2h_j^2\mid B]=(s+s^2)^2\) for \(i\ne j\). The remainder terms are \(O(s^3)\), using \(\mathbf E|Y(s)|^6=O(s^3)\) and \(\mathbf E|Y(s)|^8=O(s^4)\). Consequently

\[
\boxed{
\mathbf E\sum_{j=1}^3\operatorname{Cov}_{Y(s)}(R,b_j)^2
=\frac{1323}{61009}s^2+O(s^3)
\quad(s\downarrow0).
}
\tag{GF31}
\]

The signed zero-field response is zero, but a positive response is generated at second order in observation time. The same structural argument applies to the three-boundary-spin nearest-neighbor nine-site cell in that source, (13)–(15), after subtracting its full linear projection: its nonzero cubic coefficient and positive residual ensure a nonzero coefficient in GF30. These finite graphs are not the complete homogeneous critical \(\mathbb Z^3\) model. They refute a graph-general inference from zero-field orthogonality or DSS, and do not refute a new estimate using the full critical lattice geometry.

## 9. Coarse Gaussian probes change the couplings

GF2 works because independent observations of individual spins have constant squared drift norm. This property does not hold for a general family of coarse linear probes. For a deterministic observation matrix \(A\), take

\[
\widetilde Y(s)=sA\sigma_B+\widetilde W(s).
\]

Its posterior likelihood is

\[
\exp\!\left\{\widetilde Y(s)^{\mathsf T}A\sigma_B
-\frac{s}{2}\sigma_B^{\mathsf T}A^{\mathsf T}A\sigma_B\right\}.
\tag{GF32}
\]

For \(Q=A^{\mathsf T}A\), the diagonal part of the quadratic form is constant, but the off-diagonal part changes each boundary pair coupling by \(-sQ_{zw}\). In particular, one positive-weight sum supported on two non-neighboring boundary sites creates a strictly negative pair coupling between them for every \(s>0\). It is no longer an Ising model with the same ferromagnetic couplings and only changed fields, so GF10 cannot be invoked on the unchanged zero-field comparison graph.

The quadratic likelihood is constant on the full spin cube if and only if \(Q_{zw}=0\) for all \(z\ne w\), because the degree-two Walsh functions \(b_zb_w\) are linearly independent. Thus this precise field-only argument permits a diagonal observation Gram matrix, but not arbitrary low-frequency projections. This does not prohibit other estimates for the modified posterior. It identifies the extra proof needed before replacing all microscopic observation channels by finitely many smooth channels.

## 10. What has and has not advanced

The established finite results are GF5–GF16, including the full signed gluing identity, the two-point representation for linear residuals, the retained single-site variance factor and the volume-independent exponential time tail. Under the additional power upper bound (P), GF20–GF23 prove a logarithmic time cutoff uniformly in finite outer boxes. GF24 gives a linear sufficient implication; GF26 records its use as a same-subsequence contradiction interface when joint Gaussian trace moments would reduce the polynomial approximation problem to linear regression. GF28 is a positive response budget under the separately stated Riesz two-point premises, without requiring a Gaussian law. GF29–GF32 exclude two concrete shortcuts.

Under (P) and the Riesz two-point limit, GF17 leaves a defect at least \(d_f>0\) for every fixed finite collection of smooth linear predictors. This lower bound survives the subsequent limit over that collection. Thus GF24 cannot vanish in this regime: its role is to express the contradiction that would follow if SG4b and the hypothetical joint Gaussian all-moment limit in GF26 both held.

The central open task is the strong approximation by nonlinear polynomials in SG4b, equivalently control of the full signed response remainder GF7 for those predictors. The linear absolute-coefficient bound GF21 is of order \(a^{p-2}\), and its exponential tail does not settle this nonlinear problem. Neither that bound nor its time cutoff is asserted for arbitrary polynomial residuals here. Smooth zero-field cumulant convergence, source-number bounds, and the positive source truncations in SG14 have not supplied the missing nonlinear estimate. This manuscript proves no non-Gaussianity, continuum trace existence, fixed-power scaling law, or conformal invariance.

## Source record and read scope

All listed repository sources are read-only. Blobs refer to checkpoint f245ef4 unless a same-session SHA256 is expressly supplied.

| Source | Pinned content | Use and read scope |
|---|---|---|
| Original unit `research/critical-3d-ising-conformal-limit/work/markov-non-gaussian-route.md` | blob `695c16a17507d62f26aa7a051770ab11c870bdd8` | Full note read; finite reflection projection, exact limit order, Gaussian trace passage and strict Riesz screening deficit. |
| Original unit `research/critical-3d-ising-conformal-limit/work/boundary-regression-bound.md` | blob `8869d7cf49d1b57d023c80f8ea7dc925467c58b4` | Full note read; prior mixed-field fourth-cumulant route and its unresolved linear/nonlinear approximation distinction. |
| Original unit `research/critical-3d-ising-conformal-limit/work/boundary-regression-obstruction.md` | blob `9162ad31f6d595ffc49f70bb62cc9fc6494bfa26` | Full note read; exact cell identities and nearest-neighbor version. GF30–GF31 are a new observation-time calculation from these finite identities. |
| Peer 3.3.5 `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/boundary-response.md` | blob `622088025b787697c1551857dc269369bb8f55ed` | Full note read previously; §1–3 reread for DSS jumps, actual finite comparisons and conditional-law scope. |
| Own `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/markov-boundary-gluing.md` | same-session frozen SHA256 `7f620fdd97dcba64120c16152bdc78590a7f5b5bf7014c960efcc52e29a2a772` | SG1–SG4b reread; exact \(U-PV\) norm and outer-volume defect. Kept unchanged. |
| Ding–Song–Sun, *A New Correlation Inequality for Ising models with external fields* | [arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3), Theorem 1.1, Corollary 1.3 | Primary statement and its hypotheses reread. Only the proven pinning comparison is used; no signed quadratic-form domination is inferred. |
| Klartag–Putterman, *Spectral monotonicity under Gaussian convolution* | [arXiv:2107.09496v2](https://arxiv.org/pdf/2107.09496v2), §4, Proposition 4.1 and (46)–(50) | This section and its Bayesian formulation read; attribution for the observation construction. The required finite binary version is reproved here. |
