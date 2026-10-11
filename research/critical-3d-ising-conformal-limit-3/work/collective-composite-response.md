# Collective composite response and a slow energy insertion

Written 2026-10-12 from baseline `36dd5e1c01205d9a62dc71c9704ccd316e4aabaa`. The complete [entry](../ENTRY.md) was reread. This note continues the actual native-energy crossover in [renormalized-thermal-response.md](renormalized-thermal-response.md). It keeps the original source, normalization, cooling law, and observation noise.

There is a quantitative upper bound on the actual crossover parameter on the \(A_c>0\) branch:

\[
\boxed{\theta_N^*(b_*)\le C_{f,b_*}
\left(\frac{\log N}{N}\right)^{2/3},
\qquad \theta_N^*(b_*)\sqrt N\longrightarrow0.}
\tag{1}
\]

This permits an actual growing-time heat-bath filter of the crossover-normalized energy while preserving its noisy collective projection. An explicit filtered insertion carries that same projection and, up to a vanishing full \(L^2\) error, has heat-bath spectrum in a shrinking interval at zero. Its remaining low-frequency variance is not controlled.

A separate local calculation uses the new strict DLR coefficient to construct an even insertion whose response to every positive pair-heating direction is nonnegative. It has a positive integrated quadratic response through the true crossover. The calculation removes a sign ambiguity at this level, but supplies no sign after quadratic regression. Neither result excludes \(A_c>0\) or proves a non-Gaussian shape floor.

## Actual cooled law

Fix the original critical free state \(\mu\) and a nonzero nonnegative compact smooth source \(f\). At every sufficiently large real \(N\), put

\[
w_x=f(x/N),\qquad V_N=E_\mu\left(\sum_xw_x\sigma_x\right)^2,
\qquad a_x=w_x/\sqrt{V_N},\qquad X=\sum_xa_x\sigma_x,
\quad q_N=\sum_xa_x^2.
\tag{2}
\]

Let \(B_N\) be the fixed buffered containing cube, let \(F_B\) consist of every nearest-neighbor edge with an endpoint in \(B_N\), and define

\[
E_B=\beta_c\sum_{\{u,v\}\in F_B}\sigma_u\sigma_v,
\qquad
dQ_\theta=Z_N(\theta)^{-1}e^{-\theta E_B}\,d\mu,
\qquad 0\le\theta\le1.
\tag{3}
\]

Write \(b_N(\theta)=E_\theta X^2\) and \(\mathcal A_N(\theta)=\operatorname{Cov}_\theta(X^2,E_B)\). Then \(b_N'=-\mathcal A_N\), \(b_N(0)=1\), and \(b_N(1)=q_N\to0\). For fixed \(b_*\in(0,1)\), \(\theta_N^*(b_*)\) is the unique parameter where \(b_N=b_*\). Its convergence to zero was already proved in the preceding note. Abbreviate \(\theta_N^*=\theta_N^*(b_*)\).

On the positive classical branch the adopted [field theorem](classical-field-limit.md) and [momentum theorem](native-momentum-response.md) give

\[
V_N\asymp_f N^5,\qquad q_N\asymp_f N^{-2},
\qquad D_{N,0}:=3-E_\mu X^4\longrightarrow0.
\tag{4}
\]

Every observation below uses \(Z=X+\varepsilon G\), with fixed \(\varepsilon>0\) and an independent standard Gaussian. The source coefficients in (2) do not change with \(\theta\).

At each fixed \(N\), the density in (3) is a bounded positive function of finitely many spins. Thus \(Q_\theta\) is also the free-exhaustion limit of finite zero-field Ising laws with coupling \((1-\theta)\beta_c\) on \(F_B\) and \(\beta_c\) elsewhere. This retains spin-flip symmetry and the inherited GKS and ordered Wick comparisons. The new channel and filter estimates hold for every fixed \(\varepsilon>0\); the preceding quadratic-posterior theorem is imported only in its proved range \(\varepsilon>1\).

## An upper bound on the true crossover

### Off-critical input at the Coulomb endpoint

The following deductions extend the proofs in [native-offcritical-mass.md](../../critical-3d-ising-conformal-limit-2/msg/native-offcritical-mass.md#bubble-estimate-and-integration) and [current-local-growth.md](../../critical-3d-ising-conformal-limit-2/msg/current-local-growth.md#sharp-length-bound) to \(p=1\). Their written power corollaries start above one, so the endpoint calculation is included rather than imported by continuity of constants.

Let \(\chi_\beta=\sum_xG_\beta(x)\), \(\mathcal B_\beta=\sum_xG_\beta(x)^2\), and \(\delta=\beta_c-\beta>0\). The native infrared upper bound and GKS give

\[
\mathcal B_\beta
\le C R+C R^{-1}\chi_\beta
\le C\sqrt{\chi_\beta},
\tag{5}
\]

after taking \(R=\sqrt{\chi_\beta}\). The already adopted finite-response argument gives the same-temperature susceptibility inequality

\[
\beta\mathcal B_\beta\chi_\beta'
\ge\chi_\beta(\chi_\beta-\mathcal B_\beta).
\tag{6}
\]

Since \(\chi_\beta\to\infty\), equations (5)–(6) imply \(\chi_\beta'\ge c\chi_\beta^{3/2}\) near criticality. Integrating the derivative of \(\chi^{-1/2}\) to \(\beta_c\) proves

\[
\chi_{\beta_c-\delta}\le C\delta^{-2}.
\tag{7}
\]

For completeness, write \(g_\beta(k)=G_\beta(ke_1)\), and let \(\ell(\beta)\) denote the sharp length. MMS gives \(\sum_{k\ge0}(k+1)^2g_\beta(k)\le C\chi_\beta\) and \(\chi_\beta\ge cn^3g_\beta(n)\). Therefore

\[
\sum_{k\ge0}(k+2)g_\beta(k)
\le CR+C\chi_\beta/R\le C\sqrt{\chi_\beta}.
\tag{8}
\]

The dimension-three pointwise theorem and sharp-length decay in [Duminil-Copin–Panis, Theorem 1.3 and equation (1.11)](https://arxiv.org/html/2404.05700v2) give, for the permitted \(n\le\ell(\beta)\),

\[
g_\beta(n)\ge\frac c{\chi_\beta+n\sqrt{\chi_\beta}},
\qquad
G_\beta(x)\le C e^{-c|x|/\ell(\beta)}.
\tag{9}
\]

These are the two primary statements used here, both valid in dimension three. In Theorem 1.3 the range is \(N_1\le n\le\ell(\beta)\), and its denominator is \(\chi_{4n}(\beta)+n\sum_{k\le4n}(k+2)g_\beta(k)\); equation (8) bounds the latter sum. The factor \(1/\beta\) is harmless near \(\beta_c\). Their separate correlation-length theorem restricted to \(d\ge4\) is not applied. Combining the first part of (9) with the MMS susceptibility bound gives

\[
\chi_\beta^2+n\chi_\beta^{3/2}\ge cn^3.
\]

In either alternative \(\chi_\beta\ge cn^{4/3}\). Taking \(n\) comparable to \(\ell(\beta)\), then using (7), yields

\[
\boxed{\ell(\beta)\le C\chi_\beta^{3/4}
\le C(\beta_c-\beta)^{-3/2}.}
\tag{10}
\]

Only the critical infrared upper bound was needed for (5)–(10); the positive-amplitude branch enters the source normalization and the following buffer estimate.

### The actual critical exterior is retained

Let \(\beta'=(1-\theta)\beta_c\). Conditional on the exterior of \(B_N\), its inside Gibbs law has coupling \(\beta'\) and boundary fields between the all-minus and all-plus values. Couple these laws and the free \(\beta'\) box law monotonically. At a source site \(x\), the disagreement probability between an arbitrary-boundary and free sample is at most the plus-boundary magnetization \(m_x^+\).

GHS bounds this magnetization by its zero-field response to the boundary fields. The source is a distance at least \(\kappa_fN\) from the boundary, so (9) gives

\[
m_x^+
\le\beta'\sum_{u\in\partial B_N}d_{\mathrm{out}}(u)
G_{B_N,\beta'}^{\mathrm f}(x,u)
\le CN^2e^{-cN/\ell(\beta')}.
\tag{11}
\]

For a pair product, the coupling bounds its expectation difference by twice the sum of the two disagreement probabilities. Sum against \(w_xw_y\). With \(s_2=\sum_xw_x^2=O(N^3)\), \(W=\sum_xw_x=O(N^3)\), and the free row-sum bound, this proves

\[
E_{Q_\theta}\left(\sum_xw_x\sigma_x\right)^2
\le\chi_{\beta'}s_2+CW^2N^2e^{-cN/\ell(\beta')}.
\]

Divide by \(V_N\asymp N^5\). The result is the buffered comparison

\[
\boxed{b_N(\theta)
\le C_f\frac{\chi_{\beta'}}{N^2}
+C_fN^3e^{-c_fN/\ell(\beta')}.}
\tag{12}
\]

In particular the exterior of the actual critical state has not been replaced by free boundary conditions.

Take \(\theta=A(\log N/N)^{2/3}\), with a fixed sufficiently large \(A\). Equations (7), (10), and (12) give

\[
b_N(\theta)
\le C_fA^{-2}N^{-2/3}(\log N)^{-4/3}
+C_fN^{3-c_f'A^{3/2}}\longrightarrow0.
\tag{13}
\]

Monotonicity proves (1). Integer rounding of the source and buffer changes only constants, so this holds on all sufficiently large real scales.

The old lower bound \(\theta_N^*N^2\sqrt{D_{N,0}}\ge c\), combined with (1), gives only \(D_{N,0}\ge cN^{-8/3}(\log N)^{-4/3}\). This does not improve the inherited original deficit bound. The useful consequence of (1) here is \(\theta_N^*\sqrt N\to0\), which pays the dynamical filter below.

## A Gaussian channel bound for the heat-bath generator

At each cooled law \(Q_\theta\), let \(E_x\) be conditional expectation given all spins except \(\sigma_x\), and define the closed heat-bath Dirichlet form

\[
\mathcal D_\theta(F)=\sum_xE_\theta\operatorname{Var}_x(F).
\tag{14}
\]

It is the monotone sum of the closed forms of the projections \(I-E_x\). Let \(K_\theta\ge0\) be its associated self-adjoint operator and \(P_s^\theta=e^{-sK_\theta}\). On local observables \(K_\theta=\sum_x(I-E_x)\); this is the actual reversible heat-bath generator with its sign reversed. No spectral-gap or mixing-time estimate is assumed.

Define the Gaussian channel operators

\[
(Th)(\sigma)=E_Gh(X(\sigma)+\varepsilon G),
\qquad
\Pi_\theta F=E_\theta[F\mid Z].
\tag{15}
\]

Thus \(T:L^2(Q_\theta^Z)\to L^2(Q_\theta)\) and \(T^*=\Pi_\theta\). In the next display, \(\Pi_\theta K_\theta^{1/2}\) denotes its bounded extension from \(\operatorname{Dom}(K_\theta^{1/2})\). For every \(\varepsilon>0\),

\[
\boxed{\|K_\theta^{1/2}T\|_{\mathrm{op}}
=\|\Pi_\theta K_\theta^{1/2}\|_{\mathrm{op}}
\le\frac{\sqrt{q_N}}{\varepsilon}.}
\tag{16}
\]

This estimate needs neither ferromagnetic inequalities nor a Gaussian-limit premise.

To prove it, condition on all spins except \(\sigma_x\), with its conditional probability of plus denoted by \(p\). Write the remaining source as \(y\), and let \(f_+,f_-\) be the Gaussian densities with means \(y+a_x,y-a_x\) and variance \(\varepsilon^2\). Set \(m=pf_++(1-p)f_-\). Weighted Cauchy–Schwarz gives

\[
\operatorname{Var}_x(Th)
\le\left(\int h^2m\right)
\int\frac{p(1-p)(f_+-f_-)^2}{m}.
\tag{17}
\]

The pointwise inequality

\[
\frac{p(1-p)(f_+-f_-)^2}{pf_++(1-p)f_-}
\le(\sqrt{f_+}-\sqrt{f_-})^2
\tag{18}
\]

follows by expanding the nonnegative square
\((p\sqrt{f_+}-(1-p)\sqrt{f_-})^2\).
The last integral in (17) is consequently at most

\[
2\left(1-e^{-a_x^2/(2\varepsilon^2)}\right)
\le a_x^2/\varepsilon^2.
\tag{19}
\]

Average over the conditioning and sum \(x\). The first factor in (17) averages to \(\|h\|_{L^2(Q_\theta^Z)}^2\), proving \(\mathcal D_\theta(Th)\le q_N\|h\|_2^2/\varepsilon^2\). Approximation and closedness extend the calculation from bounded \(h\) to all of \(L^2\), proving (16).

## Filtering the native energy with its noise cost paid

Center the energy at the actual cooled state:

\[
E=E_B-E_\theta E_B,
\qquad v_E=\operatorname{Var}_\theta(E_B),
\qquad d_E=\mathcal D_\theta(E_B).
\tag{20}
\]

Let \(\nu_{E,\theta}\) be its spectral measure for \(K_\theta\). Equation (16) and spectral calculus give

\[
\begin{aligned}
\|\Pi_\theta(E-P_s^\theta E)\|_2
&\le\frac{\sqrt{q_N}}{\varepsilon}
\left[\int\frac{(1-e^{-s\lambda})^2}{\lambda}
\,d\nu_{E,\theta}(\lambda)\right]^{1/2}\\
&\le\frac{\sqrt{q_N}}{\varepsilon}
\sqrt{s\min\{v_E,s d_E\}}.
\end{aligned}
\tag{21}
\]

At \(\lambda=0\), the integrand is assigned zero. The last step uses both \((1-e^{-s\lambda})^2/\lambda\le s\) and its upper bound \(s^2\lambda\).

### Native spectral moment bound

Only \(O(N^3)\) sites affect \(E_B\), and every conditional difference is bounded by a model-dependent constant. Hence

\[
d_E\le C_fN^3.
\tag{22}
\]

There is also a useful second spectral moment. Put \(S_x^B=\sum_{y:\{x,y\}\in F_B}\sigma_y\) and

\[
j_x=\tfrac12(I-E_x)E_B
=\frac{\beta_c}{2}S_x^B(\sigma_x-E_x\sigma_x),
\qquad J=\sum_xj_x=\tfrac12K_\theta E.
\tag{23}
\]

If \(x\ne y\) are not nearest neighbors, \(j_y\) is measurable without \(\sigma_x\), while \(E_xj_x=0\). Thus \(E_\theta j_xj_y=0\) exactly. Since the degree is six,

\[
\operatorname{Var}_\theta J
\le7\sum_xE_\theta j_x^2
=\frac74d_E.
\]

\[
\boxed{\int\lambda^2\,d\nu_{E,\theta}(\lambda)
=4\operatorname{Var}_\theta J\le7d_E\le C_fN^3.}
\tag{24}
\]

All boundary terms are present in \(S_x^B\). This uses the nearest-neighbor pure-cooling law; a nonlocal quadratic source tilt is not silently added to its generator.

For every \(\lambda_0>0\), (24) gives the full, unprojected estimate

\[
\|\theta_N^*P_s^\theta\mathbf1_{\{K_\theta\ge\lambda_0\}}E\|_2
\le C_f\theta_N^*N^{3/2}
\frac{e^{-s\lambda_0}}{\lambda_0}.
\tag{25}
\]

### An explicit shrinking spectral sector

On \(A_c>0\), choose

\[
s_N=N^{1/12},\qquad
\lambda_N=2(\log N)N^{-1/12}.
\tag{26}
\]

Equations (1), (4), (21), and (22) prove, uniformly for \(0\le\theta\le\theta_N^*\),

\[
\|\Pi_\theta[\theta_N^*(E-P_{s_N}^\theta E)]\|_2
\le C_{f,\varepsilon}\theta_N^*s_N\sqrt N
\le C_{f,\varepsilon}N^{-1/12}(\log N)^{2/3}
\longrightarrow0.
\tag{27}
\]

Since \(e^{-s_N\lambda_N}=N^{-2}\), equation (25) also gives

\[
\sup_{0\le\theta\le\theta_N^*}
\|\theta_N^*P_{s_N}^\theta
\mathbf1_{\{K_\theta\ge\lambda_N\}}E\|_2\longrightarrow0.
\tag{28}
\]

Consequently the explicit insertion

\[
\mathscr E_{N,\theta}^{\mathrm{slow}}
=\theta_N^*P_{s_N}^\theta
\mathbf1_{\{K_\theta<\lambda_N\}}
(E_B-E_\theta E_B)
\tag{29}
\]

satisfies

\[
\boxed{\sup_{0\le\theta\le\theta_N^*}
\left\|\Pi_\theta\left[
\mathscr E_{N,\theta}^{\mathrm{slow}}
-\theta_N^*(E_B-E_\theta E_B)\right]\right\|_2
\longrightarrow0.}
\tag{30}
\]

Every operator and expectation here belongs to the actual cooled Gibbs law. The filter time grows and the retained spectral interval shrinks. Equation (28) pays removal of its complementary energy in full \(L^2\); (27) separately pays the observation error of filtering. Neither step identifies an arbitrary function of continuum Gaussian fields with the energy.

The same preservation holds in the preceding variance clock \(\eta=-\log b\): since \(d\theta=(b/\mathcal A_N)d\eta\),

\[
\int_0^{\log(1/b_*)}
\left\|\frac b{\mathcal A_N}\Pi_\theta(E-P_{s_N}^\theta E)\right\|_2d\eta
\le C_{f,\varepsilon}s_NN^{3/2}\sqrt{q_N}\,\theta_N^*
\longrightarrow0.
\tag{31}
\]

The cutoff error has the same property: integrate the full norm from (25) against \(d\theta\), obtaining at most \(C_f\theta_N^*N^{3/2}e^{-s_N\lambda_N}/\lambda_N=o(1)\). Therefore, for \(\varepsilon>1\), the paid quadratic posterior theorem of the preceding note transfers to the slow insertion, with its appropriate clock normalization, in the stated integrated norm. More explicitly, in the \(\eta\)-clock use \((b/\mathcal A_N)P_{s_N}^\theta\mathbf1_{\{K_\theta<\lambda_N\}}E\), and in the unit crossover clock use (29). The estimate does not create a positive residual after quadratic projection.

### The remaining low-frequency norm

The full variance needed for tightness is still

\[
(\theta_N^*)^2
\int_{[0,\lambda_N)}e^{-2s_N\lambda}
\,d\nu_{E,\theta}(\lambda).
\tag{32}
\]

Lebowitz and the infrared bound give only \(\int d\nu_E\le C_fN^4\), while (22) and (24) control its first two positive spectral moments by \(C_fN^3\). These bounds do not control concentration of \(\nu_E\) near zero. Equivalently, away from a possible zero spectral component, (23) rewrites the filtered norm as

\[
4(\theta_N^*)^2\int e^{-2s_N\lambda}\lambda^{-2}
\,d\nu_{J,\theta}(\lambda),
\tag{33}
\]

whereas the Dirichlet budget pays only \(4\int\lambda^{-1}d\nu_J=d_E\). The extra inverse power is not supplied by the local innovation bound. No tightness or exponential-integrability assertion for (29) is made.

## A sign-controlled local even insertion

The strict coefficient from [native-local-mass.md](native-local-mass.md#positive-nonlinear-remainder) gives another concrete channel. In that note's critical isotropic star, the conditional mean has odd Walsh coefficients \(c_1,c_3,c_5\), with \(c_3<0<c_5\), and

\[
c_3+c_5\sum_{\substack{P\subset\mathcal N(y)\setminus B\\|P|=2}}
E\sigma_P\le-d_*<0
\quad(|B|=3).
\tag{34}
\]

The bound was proved using \(E\sigma_i\sigma_j\le\tanh^2(6\beta_c)\) for two distinct neighbors of one site. That latter bound holds in every cooled law here by bipartite conditioning.

Let \(Y_B\) contain every endpoint of \(F_B\). At a possibly inhomogeneous boundary star write its actual conditional mean as

\[
m_y=E_y\sigma_y
=\sum_{\substack{A\subset\mathcal N(y)\\|A|\text{ odd}}}
c_{y,A}(\theta)\sigma_A.
\]

For \(i\sim y\), define its conditional influence and the even insertion

\[
M_{y,i,\theta}
=\frac{m_y(\sigma_i=+1)-m_y(\sigma_i=-1)}2
=\sum_{A\ni i}c_{y,A}(\theta)\sigma_{A\setminus\{i\}},
\]

\[
T_\theta=-\sum_{y\in Y_B}\sum_{i\sim y}M_{y,i,\theta}.
\tag{35}
\]

These are fixed finite-spin observables at each displayed \(\theta\). In covariance derivatives below their coefficients are held fixed; differentiating the conditional kernel itself under a new perturbation would add different terms.

### Uniform sign at boundary stars

Each local coupling changes by at most \(\beta_c\theta\), so the Lipschitz bound for \(\tanh\) gives

\[
|c_{y,A}(\theta)-c_{|A|}|\le6\beta_c\theta.
\tag{36}
\]

For a pair \(P\subset\mathcal N(y)\setminus\{i\}\), group the coefficient

\[
d_{y,i,P}
=c_{y,\{i\}\cup P}
+\sum_{\substack{C\subset\mathcal N(y)\setminus\{i\}\\|C|=4,\ P\subset C}}
c_{y,\{i\}\cup C}\,E_\theta\sigma_{C\setminus P}.
\tag{37}
\]

There are three terms in the sum. The same bipartite upper bound used in (34), together with (36), yields

\[
d_{y,i,P}\le-d_*+24\beta_c\theta.
\]

Therefore, with

\[
\theta_0=\min\left\{\frac12,\frac{d_*}{48\beta_c},
\frac{c_5}{12\beta_c}\right\},
\tag{38}
\]

every \(0\le\theta\le\theta_0\) has \(d_{y,i,P}\le-d_*/2\), positive degree-five coefficients, and negative degree-three coefficients, uniformly over all boundary patterns of cooled and unchanged bonds. This does not rely on continuity of the infinite Gibbs law.

Let \(F=\sum_{u<v}t_{uv}\sigma_u\sigma_v+\mathrm{constant}\), with finitely many nonzero \(t_{uv}\ge0\), be a pair-heating observable; \(X^2\) has this form. Write \(W_4(C)=\sum_{\pi\in\mathcal P_2(C)}\prod_{\{u,v\}\in\pi}E_\theta\sigma_u\sigma_v-E_\theta\sigma_C\) for the raw four-spin Wick remainder at a neighbor quartet, and \(\partial_F\) for differentiation under the tilt \(e^{tF}\) at \(t=0\). Differentiating this moment identity, then grouping by the affected pair, gives exactly

\[
\operatorname{Cov}_\theta(M_{y,i,\theta},F)
=\sum_Pd_{y,i,P}\operatorname{Cov}_\theta(\sigma_P,F)
-\sum_Cc_{y,\{i\}\cup C}\,\partial_FW_4(C).
\tag{39}
\]

GKS makes the pair covariances nonnegative, and the inherited ordered Wick theorem makes \(\partial_FW_4(C)\ge0\). Thus each displayed covariance is nonpositive.

For \(F=X^2\), put

\[
\mathcal S_\theta=
\sum_{y\in Y_B}
\sum_{\substack{P\subset\mathcal N(y)\\|P|=2}}
\operatorname{Cov}_\theta(\sigma_P,X^2).
\tag{40}
\]

Each star pair occurs for four choices of the excluded neighbor \(i\). Equations (37)–(39) prove the lower bound in

\[
\boxed{2d_*\mathcal S_\theta
\le\operatorname{Cov}_\theta(T_\theta,X^2)
\le4\mathcal S_\theta.}
\tag{41}
\]

For the upper bound, expand (35) directly. Drop its nonpositive degree-four covariance contribution, using the positive degree-five coefficients and GKS. Each remaining coefficient is at most one in absolute value, and every pair appears four times. This gives the upper bound with no uncontrolled higher response.

### Positive coefficient at the actual crossover

The previous heat-bath observable is

\[
\mathcal H_{B,\theta}=\frac{\beta_c}{2}\sum_yS_y^Bm_y,
\qquad E_B=\mathcal H_{B,\theta}+J.
\tag{42}
\]

At each star, \(|S_y^Bm_y|\le6\), so all its even Walsh coefficients have absolute value at most six. For a local quartet, the ordered Wick derivative bounds its covariance with \(X^2\) by the sum of the six local pair covariances. For a sextet it bounds it by three times the sum of its fifteen pair covariances. For each fixed pair, the total coefficient from degree two, four, and six is therefore at most \(6+6\cdot6+3\cdot6=60\). Consequently

\[
|\operatorname{Cov}_\theta(\mathcal H_{B,\theta},X^2)|
\le30\beta_c\mathcal S_\theta.
\tag{43}
\]

Here the needed degree-two innovation bound has a short direct proof. Abbreviate \(b=b_N(\theta)\). At a source site put \(S_x=\sum_{i\sim x}\sigma_i\), \(Y_x=X-a_x\sigma_x\), \(k=(1-\theta)\beta_c\), \(\psi_x=S_x\operatorname{sech}^2(kS_x)\), and \(F_x=E_\theta(\sigma_xX)\). Conditional integration in the Dirichlet pairing gives

\[
\operatorname{Cov}_\theta(J,X^2)
=\beta_c\sum_xa_xE_\theta[\psi_xY_x].
\]

Only sites with \(a_x>0\) contribute; at all such sites the buffer ensures \(S_x^B=S_x\) and all six incident couplings equal \(k\). The odd function \(\psi_x\) has absolute value at most six. Hence both \(6\sum_{i\sim x}\sigma_i+\psi_x\) and \(6\sum_{i\sim x}\sigma_i-\psi_x\) are coordinatewise increasing: a positive flip of one neighbor increases the linear part by twelve and changes \(\psi_x\) by at most twelve. FKG with the increasing odd observable \(Y_x\), and spin-flip symmetry, imply

\[
|E_\theta[\psi_xY_x]|
\le6\sum_{i\sim x}E_\theta[\sigma_iY_x]
\le6\sum_{i\sim x}F_i.
\]

For \(\theta\le1/2\), GKS across the edge \(xi\) gives \(F_i\le F_x/\tau\), where \(\tau=\tanh(\beta_c/2)\). Since \(\sum_xa_xF_x=b\), this proves \(|\operatorname{Cov}_\theta(J,X^2)|\le36\beta_cb/\tau\). Equations (41)–(43) yield

\[
\boxed{
\operatorname{Cov}_\theta(T_\theta,X^2)
\ge\frac{d_*}{15\beta_c}\mathcal A_N(\theta)
-\frac{12d_*}{5\tau}b_N(\theta).
}
\tag{44}
\]

Eventually \(\theta_N^*\le\theta_0\). Integrating \(-b_N'=\mathcal A_N\) through the actual crossover proves

\[
\boxed{
\int_0^{\theta_N^*}\operatorname{Cov}_\theta(T_\theta,X^2)\,d\theta
\ge\frac{d_*}{15\beta_c}(1-b_*)
-\frac{12d_*}{5\tau}\theta_N^*.
}
\tag{45}
\]

This is a positive integrated coefficient of an explicit finite-range even insertion. Its scalar noisy posterior also has a paid lower bound: \(\operatorname{Var}(Z^2)\le2(1+\varepsilon^2)^2\), so

\[
\liminf_N\int_0^{\theta_N^*}
\|E_\theta[T_\theta-E_\theta T_\theta\mid Z]\|_2\,d\theta
\ge\frac{d_*(1-b_*)}{15\sqrt2\beta_c(1+\varepsilon^2)}.
\tag{46}
\]

The lower bound is obtained by pairing with \(Z^2\); it is explicitly quadratic information. It does not survive subtraction of that quadratic projection by any argument given here. Nor is \(T_\theta\) substituted for \(E_B\) in a Gibbs exponential.

## Remaining collective question

The crossover upper bound makes the growing-time filter (29) an actual construction with its observation cost paid. The local DLR sign also yields the even positive-response channel (45), including boundary stars. These are different advances: one locates the retained energy at small heat-bath frequencies, while the other resolves a local sign before quadratic regression.

The missing integrability is the low-frequency mass in (32). The missing shape input is a positive response orthogonal to the observed quadratic statistics. Neither follows from the positive first and second spectral moments, from the local coefficient \(1-6\alpha>0\), or from the quadratic lower bound (46). The current crossover upper bound is too weak to improve the original fourth-deficit floor, and it does not imply the necessary energy-tightness bound \(\theta_N^*N^{3/2}=O(1)\) from the preceding anti-concentration theorem.

The inherited inputs are the finite susceptibility response inequality, MMS and infrared comparisons, the dimension-three sharp-length estimates, the ordered Wick theorem, and the strict local DLR coefficient. The buffered crossover upper bound, Gaussian-channel generator estimate, paid growing-time spectral filter, innovation spectral moment, and the boundary-uniform even insertion are the new deductions. No non-Gaussian conformal limit or contradiction to the positive classical branch is asserted.
