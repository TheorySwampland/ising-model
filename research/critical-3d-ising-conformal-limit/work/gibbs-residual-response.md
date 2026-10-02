# Magnetic response of the regular Gibbs field

Written 2026-10-02. The [Gibbs contact decomposition](gibbs-contact-splitting.md) identifies more than an independent white-noise factor. Along its grid construction, the conditional finite-probe law is asymptotically a Gaussian law with the random grid prediction as its mean. This remains true for conditional partition functions and all their derivatives, uniformly on compact sets of finitely many continuum source parameters. The actual microscopic grid therefore realizes a Gaussian location channel whose signal is the regular field.

The regular field also retains ferromagnetic structure under every real Schwartz external source. Its tilted law is associated, and the full Ding–Song–Sun influence inequality survives removal of the Gaussian contact. In particular its tilted covariance has an ordinary density between zero and the original regular covariance kernel. GHS holds for nonnegative sources. The white component has exactly linear magnetic response and supplies an explicit conditional relative-entropy cost; all higher response is carried by the regular field.

These statements concern the specified critical model and existing field tangents. They do not supply a response estimate at source strengths growing with the lattice scale, contact exclusion, a non-Gaussian lower bound, or the full limit in [the problem](../input/problem.md).

## Field and source

Use the prescribed state \(\mu=\mu_{\beta_c}^{\mathrm f}\), a convergent field sequence

\[
X_j(f)=b_j\sum_x f(x/N_j)\sigma_x\ \Rightarrow\ X(f),
\qquad
C=c\delta_0+C_0(x)\,dx,
\tag{1}
\]

and the deterministic slow sequence of even grids from [the splitting proof](gibbs-contact-splitting.md#one-sequence-of-random-distributions). Write

\[
\mathcal G_j=\sigma(\text{grid spins}),\qquad
Y_j(f)=\mathbb E[X_j(f)\mid\mathcal G_j],\qquad
Z_j=X_j-Y_j.
\tag{2}
\]

That proof gives joint strong-\(\mathcal S'\) convergence with every mixed Schwartz moment,

\[
(Z_j,Y_j)\Rightarrow(W_c,Y),\qquad
W_c\perp Y,\qquad X\stackrel{\rm law}=W_c+Y,
\tag{3}
\]

and, for every real Schwartz \(f\),

\[
\left\|\mathbb E[e^{iZ_j(f)}\mid\mathcal G_j]
-e^{-c\|f\|_2^2/2}\right\|_1\longrightarrow0.
\tag{4}
\]

The extension in (4) from the compact dense determining family to all Schwartz tests uses the common covariance seminorm exactly as in that proof.

For a real Schwartz source \(h\), define the lattice and continuum tilted laws by

\[
\frac{d\mu_j^h}{d\mu}
=\frac{e^{X_j(h)}}{\mathbb Ee^{X_j(h)}},
\qquad
\frac{d\nu^h}{d\nu}
=\frac{e^{Y(h)}}{\mathbb Ee^{Y(h)}},
\tag{5}
\]

where \(\nu\) is the law of \(Y\). For compact \(h\), the first law is exactly the critical Ising state with the local site field \(b_jh(x/N_j)\), defined by tilting the prescribed infinite-volume state. For Schwartz \(h\), the lattice field is absolutely summable at each fixed mesh, so the same formula is well defined. All source limits below can first be proved for compact tests and then passed through Schwartz cutoffs.

The [Gaussian moment bound](compactness-route.md#lattice-moment-inequality) gives, for each fixed real Schwartz \(f\) and every finite \(a\),

\[
\sup_j\mathbb E e^{a|X_j(f)|}<\infty.
\tag{6}
\]

Conditional Jensen gives the same bound for \(Y_j(f)\). Cauchy–Schwarz and \(Z_j=X_j-Y_j\) give it for \(Z_j(f)\). These bounds also hold jointly for finitely many probes and uniformly over bounded coefficients. They justify every exponential tilt and uniform-integrability passage below.

## Conditional Gaussian channel

Fix real Schwartz probes \(\mathbf f=(f_1,\ldots,f_r)\), put

\[
Q_{ab}=c\int f_af_b,
\qquad
(P_QF)(y)=\mathbb E_G F(y+G),
\quad G\sim N(0,Q),
\tag{7}
\]

and allow \(Q\) to be singular. Then, for every bounded continuous \(F:\mathbb R^r\to\mathbb R\), every polynomial \(F\), and every \(1\le p<\infty\),

\[
\boxed{
\left\|
\mathbb E[F(X_j(\mathbf f))\mid\mathcal G_j]
-(P_QF)(Y_j(\mathbf f))
\right\|_{L^p(\mu)}\longrightarrow0.
}
\tag{8}
\]

Here and below \(X_j(\mathbf f)\) denotes the finite vector of evaluations. The assertion is about the actual grid predictor, rather than a new conditioning operation imposed on the limiting field \(X\).

To prove it, (4), applied to linear combinations of the probes, gives convergence in probability of the conditional law of \(Z_j(\mathbf f)\) to \(N(0,Q)\). One may use a countable characteristic-function determining family; conditional tightness in probability follows from the unconditional second-moment bound. For bounded Lipschitz \(F\), translating its argument by the random \(Y_j(\mathbf f)\) leaves its bounded-Lipschitz norm unchanged, proving (8) first in probability and then in every finite \(L^p\). For bounded continuous \(F\), tightness of \(Y_j(\mathbf f)\) and of the conditional innovation law allows restriction to a fixed compact set, where uniform continuity gives the same conclusion.

For polynomials, expand the random shift. Conditional polynomial moments of \(Z_j(\mathbf f)\) converge to Gaussian moments in every finite \(L^p\): bounded truncations converge by the preceding argument, while conditional Jensen and (6) make their tails uniformly small in \(L^p\). Hölder and the uniform moments of \(Y_j\) then control every term in the expansion. This proves (8).

In particular, the limiting prediction risk is identified. For bounded continuous or polynomial \(F\),

\[
\begin{aligned}
\lim_j\operatorname{Var}\bigl(\mathbb E[F(X_j(\mathbf f))\mid\mathcal G_j]\bigr)
&=\operatorname{Var}((P_QF)(Y(\mathbf f))),\\
\lim_j\mathbb E\operatorname{Var}(F(X_j(\mathbf f))\mid\mathcal G_j)
&=\mathbb E\operatorname{Var}_G(F(Y(\mathbf f)+G)).
\end{aligned}
\tag{9}
\]

The second equality follows from total variance, joint convergence, and uniform integrability. For a linear probe, the two limits are \(C_0(f,f)\) and \(c\|f\|_2^2\). For nonlinear probes, (9) retains the entire residual law.

## Conditional partition function

Let

\[
A_j(h)=\mathbb E[e^{Z_j(h)}\mid\mathcal G_j],
\qquad
\Lambda_j(h)=\log\mathbb E[e^{X_j(h)}\mid\mathcal G_j].
\tag{10}
\]

Since \(\mathbb E[Z_j(h)\mid\mathcal G_j]=0\), conditional Jensen gives \(A_j(h)\ge1\). The conditional weak convergence and (6) give

\[
A_j(h)\longrightarrow e^{c\|h\|_2^2/2}
\quad\text{in every finite }L^p(\mu).
\tag{11}
\]

For completeness, the truncation error for an exponential-polynomial function of a fixed innovation vector is bounded in conditional \(L^p\) by its unconditional higher exponential moment. For example,

\[
\mathbb E\left[
\mathbb E(e^{|Z_j(h)|}\mathbf1_{\{|Z_j(h)|>R\}}\mid\mathcal G_j)^p
\right]
\le e^{-R}\mathbb E e^{(p+1)|Z_j(h)|}.
\tag{12}
\]

Thus the same convergence holds with any fixed polynomial multiplier and any finite list of probes in the exponential or multiplier.

There is a useful uniform version. Fix a finite-dimensional real subspace \(E\subset\mathcal S\), a basis identifying it with \(\mathbb R^d\), a compact parameter set \(K\subset E\), and a finite derivative order \(k\). Then

\[
\boxed{
\left\|
\max_{|\alpha|\le k}\sup_{h\in K}
\left|\partial^\alpha\left[
\Lambda_j(h)-Y_j(h)-\frac c2\|h\|_2^2
\right]\right|
\right\|_{L^p(\mu)}\longrightarrow0.
}
\tag{13}
\]

Indeed, every derivative of \(A_j\) is a conditional exponential-polynomial moment, so it converges at each parameter by (12). On a fixed larger compact parameter set, its next derivative is bounded by a conditional expectation of \(P(|Z_j(\mathbf h)|)e^{R\sum_a|Z_j(h_a)|}\), where \(P\) is a fixed polynomial and \((h_a)\) is the chosen basis. Equation (6) bounds this random Lipschitz constant in every finite \(L^p\). A finite parameter net proves convergence uniformly on \(K\), at every prescribed derivative order. Finally \(A_j\ge1\), so the chain rule for \(\log A_j\), Hölder, and these derivative bounds transfer the convergence to \(\log A_j\). The identity \(\Lambda_j=Y_j+\log A_j\) proves (13).

Derivatives of \(\Lambda_j\) are the conditional cumulants under the actual tilted law \(\mu_j^h\). In particular, uniformly on such fixed compact parameter sets,

\[
\begin{aligned}
\mathbb E_{\mu_j^h}[X_j(f)\mid\mathcal G_j]
&=Y_j(f)+c\langle h,f\rangle+o_{L^p}(1),\\
\operatorname{Cov}_{\mu_j^h}(X_j(f),X_j(g)\mid\mathcal G_j)
&=c\langle f,g\rangle+o_{L^p}(1),
\end{aligned}
\tag{14}
\]

and every conditional cumulant of fixed order at least three tends to zero. Enlarge \(E\) to contain the displayed probes before applying (13). These errors also tend to zero in \(L^p(\mu_j^h)\): the Radon–Nikodym densities in (5) have uniformly bounded higher moments on compact source sets, and Hölder transfers the estimates. The source parameters are fixed or remain in a fixed finite-dimensional compact set; they do not grow with \(j\).

## Grid marginal under a source

Let \(\mathsf P_j\) be the original law of the grid spins. Its marginal under \(\mu_j^h\) has density

\[
\frac{e^{Y_j(h)}A_j(h)}{\mathbb Ee^{X_j(h)}}
\quad\text{with respect to }\mathsf P_j.
\tag{15}
\]

Compare it with the grid law having density \(e^{Y_j(h)}/\mathbb Ee^{Y_j(h)}\). Equations (6) and (11), followed by Hölder, show that their total variation distance tends to zero. The same holds uniformly on the compact source sets in (13). This is an asymptotic identity of two laws on the actual microscopic grid, even though that grid changes with \(j\).

Joint convergence (3) and exponential uniform integrability also show directly that under \(\mu_j^h\),

\[
(Z_j,Y_j)\Rightarrow(W_c+c h,Y^h),
\qquad W_c\perp Y^h,
\tag{16}
\]

with convergence of every mixed Schwartz moment. Here \(Y^h\) has law \(\nu^h\), and \(c h\) denotes the deterministic distribution \(f\mapsto c\int hf\). The exact limiting partition function is

\[
Z_X(h)=e^{c\|h\|_2^2/2}Z_Y(h),
\qquad Z_Y(h)=\mathbb Ee^{Y(h)}.
\tag{17}
\]

The Gaussian factor in (17) accounts both for the conditional cell partition function and for the deterministic mean shift in (16).

There is an information identity on the original spin space. For real sources \(g,h\), let \(\mathsf P_{j,\mathcal G}^g\) denote the grid marginal under \(\mu_j^g\). The conditional relative entropy between the two actual spin laws is

\[
\begin{aligned}
\mathcal D_j(g,h)
&:=D\bigl(\mu_j^{g+h}(\,\cdot\mid\mathcal G_j)
\,\Vert\,\mu_j^g(\,\cdot\mid\mathcal G_j)\bigr)\\
&=\partial_h\Lambda_j(g+h)-\Lambda_j(g+h)+\Lambda_j(g).
\end{aligned}
\tag{17a}
\]

This is a nonnegative grid-measurable random variable. Substitution of (13) cancels its entire random linear term and gives

\[
\boxed{
\mathcal D_j(g,h)\longrightarrow\frac c2\|h\|_2^2
\quad\text{in every finite }L^p,
}
\tag{17b}
\]

under either \(\mu\) or \(\mu_j^{g+h}\), uniformly on fixed compact finite-dimensional source sets. The grid marginal log-density ratio is \(\Lambda_j(g+h)-\Lambda_j(g)-\log Z_{X_j}(g+h)+\log Z_{X_j}(g)\). Using (13), (16), and exponential uniform integrability identifies its mean. Together with the relative-entropy chain rule this yields

\[
\begin{aligned}
D(\mathsf P_{j,\mathcal G}^{g+h}\Vert\mathsf P_{j,\mathcal G}^{g})
&\longrightarrow D(\nu^{g+h}\Vert\nu^g),\\
D(\mu_j^{g+h}\Vert\mu_j^g)
&\longrightarrow\frac c2\|h\|_2^2+D(\nu^{g+h}\Vert\nu^g).
\end{aligned}
\tag{17c}
\]

Thus the source information lost by retaining only the microscopic grid has exactly the Gaussian contact cost. This compares two source perturbations on the same spin space; it does not assert convergence in relative entropy between a discrete lattice field and a continuum Gaussian law.

## Association and source comparison

For every real Schwartz source \(h\), the residual law \(\nu^h\) is associated on nonnegative probe evaluations. To prove this, first take compact sources and probes. The microscopic tilted spin law \(\mu_j^h\) is ferromagnetic and therefore associated, even when \(h\) has both signs. For every nonnegative probe \(f\), the original zero-field predictor \(Y_j(f)\) remains an increasing function of the grid spins: it is the sum of grid-spin terms and finite-cell magnetizations, each increasing in the imposed boundary spins. This monotonicity is a property of the function \(Y_j(f)\); it does not change when its argument is sampled under a tilted law.

Consequently every finite vector \((Y_j(f_1),\ldots,Y_j(f_r))\), \(f_i\ge0\), is associated under \(\mu_j^h\). Equation (16) passes the inequality for bounded increasing continuous functions to \(\nu^h\). Schwartz approximation and moment bounds extend it to nonnegative Schwartz probes and integrable polynomial consequences. This supplies positivity of the tilted residual covariances without assuming that Gaussian deconvolution preserves association in general.

Write

\[
m_h(f)=\mathbb E_{\nu^h}Y(f).
\]

For arbitrary real \(g\) and nonnegative \(h,f\) in Schwartz space,

\[
\boxed{
0\le m_{g+h}(f)-m_{g-h}(f)
\le m_h(f)-m_{-h}(f)=2m_h(f).
}
\tag{18}
\]

The upper bound is the full influence comparison of [Ding–Song–Sun, Theorem 1.1](https://arxiv.org/abs/2107.09243v3), read in the [archived source](../input/arxiv/2107.09243v3/source/main.tex), Theorem `T:inf`. Apply it on finite free graphs to the site fields \(b_jg(x/N_j)\) and \(b_jh(x/N_j)\), and sum the target spin with coefficients \(b_jf(x/N_j)\ge0\). Exhaust the free graph at fixed lattice scale, then use the exponential moment bounds to pass to the tilted continuum field \(X\). Its mean is

\[
\mathbb E[X(f)e^{X(g)}]/Z_X(g)
=c\langle g,f\rangle+m_g(f).
\tag{19}
\]

The Gaussian contribution to each difference in the comparison is exactly \(2c\langle h,f\rangle\), and cancels. This gives the upper bound in (18). The lower bound follows by integrating the nonnegative covariance from tilted association. Spin-flip symmetry of \(Y\) gives the last equality.

Differentiating (18) with \(h=tk\), \(k\ge0\), at \(t=0\), gives for every real background \(g\),

\[
\boxed{
0\le\operatorname{Cov}_{\nu^g}(Y(f),Y(k))
\le C_0(f,k),\qquad f,k\ge0.
}
\tag{20}
\]

This can also be obtained from Corollary 1.3 of the same source after subtracting the unchanged Gaussian contact. The separate lower bound uses the association just proved.

There is an exact measure interpretation. The lattice tilted covariance measures are positive by FKG and bounded above by the zero-field covariance measures by Ding–Song–Sun. Their limiting kernel \(C_g^X\) therefore satisfies \(0\le C_g^X\le C\). Independence in (16) gives the signed measure identity

\[
C_g^Y=C_g^X-c\,dx\,\delta_x(dy).
\]

Tilted association makes this signed measure nonnegative: test first against products of nonnegative compact functions and then approximate rectangles. Subtracting the same contact from the upper bound gives

\[
\boxed{
C_g^Y(dx,dy)=k_g(x,y)\,dx\,dy,
\qquad
0\le k_g(x,y)\le C_0(x-y)\quad\text{almost everywhere}.
}
\tag{21}
\]

In particular the contact coefficient of the full covariance stays exactly \(c\) under every such source. Equation (21) is an entrywise measure bound; no positive-semidefinite order between the two covariance operators is asserted.

For arbitrary real Schwartz \(f\), (21) implies the useful uniform bound

\[
\operatorname{Var}_{\nu^g}Y(f)\le C_0(|f|,|f|).
\tag{22}
\]

The kernel integral on the right is well defined even though \(|f|\) need not be smooth. Integrating the corresponding mixed bound gives, for arbitrary real sources \(g,h\),

\[
|m_{g+h}(f)-m_g(f)|\le C_0(|f|,|h|).
\tag{23}
\]

Thus the regular covariance alone controls residual magnetic response, uniformly in the background source.

## Nonlinear response and GHS

Let \(f_i\ge0\), and let \(F:\mathbb R^r\to\mathbb R\) have finite coordinate Lipschitz constants \(a_i\). For \(H(y)=\sum_i a_iy_i\), both \(H+F\) and \(H-F\) are increasing. Applying tilted association first with a nonnegative source probe, and then decomposing a signed source into nonnegative envelopes, gives

\[
\left|\operatorname{Cov}_{\nu^g}(F(Y(\mathbf f)),Y(h))\right|
\le\sum_i a_i C_0(f_i,|h|).
\tag{24}
\]

One may approximate positive and negative parts by smooth probes in the kernel norm supplied by (21); equivalently use nonnegative smooth majorants and take their decreasing approximation. Exponential moment bounds justify the linear growth of \(F\). Integrating (24) along the source segment yields

\[
\left|\mathbb E_{\nu^{g+h}}F(Y(\mathbf f))
-\mathbb E_{\nu^g}F(Y(\mathbf f))\right|
\le\sum_i a_i C_0(f_i,|h|).
\tag{25}
\]

For nonnegative \(g,f_1,f_2,f_3\), the ordinary lattice GHS inequality passes through the same exponential-moment limit. The Gaussian term in \(\log Z_X\) has no third derivative, so

\[
\boxed{
\kappa_{\nu^g}(Y(f_1),Y(f_2),Y(f_3))\le0.
}
\tag{26}
\]

The GHS input and its nonnegative-field scope are the ones used in [the finite-size magnetic comparison](lee-yang-route.md#point-to-set-input-sufficient-to-close-this-route); the archived Ding–Song–Sun source also states this implication in Remark `rmk1.4`. In particular, along a nonnegative source increment, the residual covariance between nonnegative probes decreases from its zero-field value. No monotonicity along an arbitrary mixed-sign field ray is claimed; the source gives counterexamples to that stronger inference.

## Uniform local response

Fix a real \(f\in C_c^\infty\), a compact cube \(K\) containing its support, and \(x_0\in\mathbb R^3\). Let

\[
f_\varepsilon(x)=\varepsilon^{-3/2}f((x-x_0)/\varepsilon),
\qquad
r_\varepsilon=C_0(|f_\varepsilon|,|f_\varepsilon|).
\tag{27}
\]

With \(d=\operatorname{diam}_\infty K\) and \(I(r)=\int_{|z|_\infty\le r}C_0(z)\,dz\), the support geometry gives

\[
r_\varepsilon\le\|f\|_\infty^2|K|I(d\varepsilon)
\longrightarrow0.
\tag{28}
\]

The factor \(\varepsilon^{-3}\) from the two probe amplitudes cancels the volume of the original integration region. Only local integrability of \(C_0\) is used.

Let \(X^h\) denote the limiting field tilted by \(e^{X(h)}\). Equations (16), (21), and (22) imply the uniform susceptibility interval

\[
\boxed{
c\|f\|_2^2
\le\operatorname{Var}_{X^h}X(f_\varepsilon)
\le c\|f\|_2^2+r_\varepsilon,
\qquad h\in\mathcal S(\mathbb R^3;\mathbb R).
}
\tag{29}
\]

The quantifier covers every real continuum background source; no sign or size bound on \(h\) is needed. Apply (22) also at each background \(h+t f_\varepsilon\), and integrate the scalar log-partition Hessian along this source line. The centered residual is uniformly sub-Gaussian with variance proxy \(r_\varepsilon\). Independence of the tilted Gaussian factor then gives, for all real \(t\),

\[
\boxed{
0\le
\log\mathbb E_{X^h}\exp\!\left(t[X(f_\varepsilon)-\mathbb E_{X^h}X(f_\varepsilon)]\right)
-\frac{ct^2}{2}\|f\|_2^2
\le\frac{r_\varepsilon t^2}{2}.
}
\tag{30}
\]

Couple the centered variable to its independent white summand. The quadratic Wasserstein distance consequently satisfies

\[
\sup_{h\in\mathcal S(\mathbb R^3;\mathbb R)}
W_2\!\left(
\mathcal L_{X^h}(X(f_\varepsilon)-\mathbb E_{X^h}X(f_\varepsilon)),
N(0,c\|f\|_2^2)
\right)
\le\sqrt{r_\varepsilon}\longrightarrow0.
\tag{31}
\]

This is a local continuum response statement after the tangent has been constructed. It remains valid for \(\varepsilon\)-dependent continuum sources of arbitrary size. It is not a uniform lattice estimate for a source growing with \(j\).

The distinction is concrete. For fixed \(j\) and nonnegative compact \(f_\varepsilon\), sending the source strength \(t\to\infty\) concentrates the finite spin sum \(X_j(f_\varepsilon)\) on its maximum, so its variance tends to zero. For each fixed \(t\), the lattice limit of that variance is instead \(\operatorname{Var}_{X^{t f_\varepsilon}}X(f_\varepsilon)\). GHS makes this continuum variance nonincreasing in \(t\ge0\), and (29) keeps its limit at least \(c\|f\|_2^2\). A positive contact would therefore force these lattice and strong-field limits not to commute. The microscopic finite-energy bound alone cannot exchange them.

## Consequence and remaining estimate

The ordinary probability-law realization is essential to the conclusions above. It permits association of the residual under external sources, identifies nonlinear prediction risks, and realizes the formally contact-subtracted response as an actual tilted field. The Gibbs grid construction provides these properties through increasing microscopic predictors; they are not assumed for a general Gaussian deconvolution.

For every nonnegative \(f\not\equiv0\), (19) and association give

\[
\mathbb E_{X^{tf}}X(f)
=ct\|f\|_2^2+m_{tf}(f)
\ge ct\|f\|_2^2,
\qquad t\ge0.
\tag{32}
\]

Thus a sublinear large-source response for one such probe would exclude contact. The results here give no such large-source estimate: (13) is uniform only on fixed finite-dimensional compact parameter sets. Likewise, the bounds (20)–(26) give signs and upper response control, not a strictly positive non-Gaussian defect. Gaussian regular fields satisfy these bounds with zero higher response.

The prior rotation theorem already worked on the positive OS space without ordinary stochastic positivity. Realizing the regular field therefore does not by itself remove its integrable noncontact-tail premise. FK whole-cluster extraction and the exact critical flux estimate also remain separate questions. The new output is a source-stable probabilistic regular sector, an actual microscopic conditional Gaussian channel, and uniform local continuum response control, available for future response estimates.

## Review

Two independent readers passed the complete written proof, including the conditional Gaussian channel, compact-uniform partition-function derivatives, source relative entropy, tilted association, contact-subtracted Ding–Song–Sun comparison, nonlinear response, GHS scope, and the uniform local continuum-source bounds. The archived Ding–Song–Sun theorem and corollary were checked directly. A further independent audit passed the conditional channel and partition-function argument through the entropy identities (8)–(17c). No estimate uniform in lattice source strengths growing with the mesh scale was inferred.
