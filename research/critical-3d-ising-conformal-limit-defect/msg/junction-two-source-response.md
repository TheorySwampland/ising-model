# Two-source boundary response at the critical junction

Research date: 2026-10-08. The ratio of the two bond-conditioned half-line source partition functions has an exact limit determined by the homogeneous row pressure. This is an actual local boundary identity for two independently varied half-line couplings, including unequal plateau pressures. The finite-source ratio converges uniformly with an inverse-length error, and its first two derivatives converge to absolutely summed conditional responses. A local clock estimate also gives an explicit rate for this \(C^2\) convergence.

The response contracts whole quadrants of the conditional covariance difference. It does not isolate a fixed-lag half-diagonal, assign it a sign, or settle the native critical inverse-square tail or second inverse-gap moment.

## Physical source and pressure normalization

Use the canonical sharp unit junction and physical bond products \(X_n\) of [junction-ward-response.md](../work/junction-ward-response.md). Put \(\beta=\beta_c\), \(K=K_{\rm IR}\), and

\[
b=\tanh\beta,\qquad v_0=\operatorname{sech}^2\beta,
\qquad\eta=\tanh(6\beta),\qquad
v_*=1-\eta^2,\qquad c_0=1-\eta.
\tag{1}
\]

The original selected row has coupling \(-\beta\) at \(n\le0\) and \(+\beta\) at \(n\ge1\). Its anchor satisfies \(\mu_JX_1=b\), so the conditional laws \(\mu_J^\pm=\mu_J(\,\cdot\mid X_1=\pm1)\) have probabilities \(p_\pm=(1\pm b)/2\).

For integers \(N\ge2\), define the raw source sums

\[
R_N=\sum_{n=2}^{N}X_n,
\qquad L_N=\sum_{n=2-N}^{0}X_n,
\]

and the closed inward parameter rectangle

\[
\mathcal R=[-2\beta,0]\times[0,2\beta].
\]

For \((t,u)\in\mathcal R\), put

\[
\boxed{
Q_N(t,u)=\log\mu_J^+e^{tR_N+uL_N}
-\log\mu_J^-e^{tR_N+uL_N}.
}
\tag{2}
\]

The parameters \(t,u\) are physical coupling increments, not normalized amplitudes: there is no factor \(2\beta\) in (2). The actual full-state finite tilt \(\nu_N(t,u)\) has selected coupling \(\beta+t\) on \(2\le n\le N\), \(-\beta+u\) on \(2-N\le n\le0\), and the original couplings elsewhere. In particular row one remains \(+\beta\), and every physical coupling stays critically dominated.

Let \(p_{\rm soft}(\theta)\), \(0\le\theta\le1\), be the accepted softened pressure normalized by \(p_{\rm soft}(0)=p_{\rm soft}(1)=0\). In raw coupling coordinates set

\[
P(h)=p_{\rm soft}\!\left(\frac{h+\beta}{2\beta}\right),
\qquad -\beta\le h\le\beta.
\tag{3}
\]

The established [pressure theorem](../work/softened-pressure-regularity.md) and [third-response refinement](../work/logarithmic-third-response.md) give \(P\in C^3([ -\beta,\beta])\), \(P(-h)=P(h)\), \(P(\pm\beta)=0\), and

\[
P'(h)=\mu_hX_0,\qquad
P''(h)=\sum_j\operatorname{Cov}_{\mu_h}(X_0,X_j),
\qquad |P'(h)|\le\eta<1.
\tag{4}
\]

Here \(\mu_h\) is the actual homogeneous selected-row state of coupling \(h\). Derivatives at the endpoints are taken from within the admissible interval. The bound in (4) follows by conditioning one endpoint spin of the physical bond; its one-site field has magnitude at most \(6\beta\).

## Exact boundary formula

Write

\[
\ell=-\beta+u,\qquad r=\beta+t,\qquad
\delta=r-\ell,\qquad \pi=P(r)-P(\ell).
\]

Let \(\nu_\infty(t,u)\) be the canonical critically dominated field with selected coupling \(\ell\) at \(n\le0\), \(\beta\) at \(n=1\), and \(r\) at \(n\ge2\), and put \(m_\infty(t,u)=\nu_\infty(t,u)X_1\). No global exponential density is used to define this state.

The limiting source ratio is

\[
\boxed{
Q_\infty(t,u)=-(t+u)+
\log\frac{\sinh((\delta+\pi)/2)}
{\sinh((\delta-\pi)/2)},\qquad\delta\ne0.
}
\tag{5}
\]

The ratio inside the logarithm is positive: (4) gives \(|\pi|\le\eta|\delta|<|\delta|\), so its numerator and denominator have the same nonzero sign. The formula therefore also covers reversed plateaus \(r<\ell\).

At \(\delta=0\), with \(r=\ell=h\), its continuous value is

\[
\boxed{Q_\infty(t,u)=2\operatorname{artanh}P'(h)-2h.}
\tag{6}
\]

To see the regularity across this diagonal, define

\[
\bar a(\ell,r)=\int_0^1P'(\ell+w(r-\ell))\,dw,
\qquad\operatorname{sinhc}(x)=
\begin{cases}\sinh x/x,&x\ne0,\\1,&x=0.\end{cases}
\]

Then \(\pi=\delta\bar a\), \(|\bar a|\le\eta\), and (5)–(6) are equivalently the single nonsingular expression

\[
Q_\infty(t,u)=-(t+u)+2\operatorname{artanh}\bar a
+\log\frac{\operatorname{sinhc}(\delta(1+\bar a)/2)}
{\operatorname{sinhc}(\delta(1-\bar a)/2)}.
\tag{7}
\]

Since \(P\in C^3\), the secant average \(\bar a\) is \(C^2\) on this rectangle. Formula (7) is consequently \(C^2\), with admissible one-sided boundary derivatives.

Here is the physical normalization proof. Bayes' formula applied to the bounded finite source gives, with \(m_N=\nu_NX_1\),

\[
\boxed{Q_N(t,u)=2\operatorname{artanh}m_N(t,u)-2\beta.}
\tag{8}
\]

For the canonical sharp junction with coupling \(\ell\) at \(n\le0\) and \(r\) at \(n\ge1\), the established [unequal-pressure relocation identity](../work/junction-relocation.md#exact-isolated-relocation) is

\[
\mu_{\ell,r}^{\rm sh}(e^{-\delta X_1})=e^{-\pi}.
\tag{9}
\]

Thus its anchor mean is \((\cosh\delta-e^{-\pi})/\sinh\delta\), and its anchor log odds is

\[
\delta+\log\frac{\sinh((\delta+\pi)/2)}
{\sinh((\delta-\pi)/2)}.
\]

Restoring the actual anchor coupling from \(r\) to \(\beta\) is the bounded one-bond tilt \(e^{(\beta-r)X_1}\). It adds \(2(\beta-r)=-2t\) to the log odds. Subtracting the original log odds \(2\beta\) in (8) leaves \(\delta-2r=-(t+u)\), proving (5). When \(r=\ell=h\), the sharp state is homogeneous with anchor mean \(P'(h)\); the same one-bond tilt gives (6).

## Uniform finite-source error and symmetry

Every state just used has \(|\mu X_1|\le\eta\), so \(2\operatorname{artanh}\) is Lipschitz with constant \(2/v_*\) on the relevant interval. The limiting field and \(\nu_N\) differ only at selected rows whose distance from row one is at least \(N\). Along any finite truncation of the linear interpolation between those fields, the signed energy product estimate gives

\[
|\operatorname{Cov}(X_1,X_n)|\le\frac{2K^2}{(n-1)^2},\qquad n\ne1.
\]

Integrate these actual finite-source derivatives and then pass the truncated exterior through canonical local stability. The summable bound gives

\[
|m_N-m_\infty|
\le2K^2(|t|+|u|)\sum_{j=N}^\infty j^{-2},
\]

\[
\boxed{
|Q_N-Q_\infty|
\le\frac{4K^2}{v_*}(|t|+|u|)\sum_{j=N}^\infty j^{-2}
\le\frac{4K^2(|t|+|u|)}{v_*(N-1)}.
}
\tag{10}
\]

The interpolation keeps each coupling in \([-\beta,\beta]\). Its infinite exterior is passed through local canonical states, not treated as a normalized infinite exponential insertion. Formula (10) proves the uniform limit and identifies it with the boundary expression.

The exact [conditional reflection](../work/junction-conditional-response.md#midpoint-and-conditional-reflection) sends \(X_n\) to \(-X_{2-n}\), exchanges \(\mu_J^+\) with \(\mu_J^-\), and sends \((R_N,L_N)\) to \((-L_N,-R_N)\). Therefore

\[
Q_N(t,u)=-Q_N(-u,-t),\qquad
Q_\infty(t,u)=-Q_\infty(-u,-t).
\tag{11}
\]

In particular \(Q_N(t,-t)=Q_\infty(t,-t)=0\) throughout its admissible interval. The evenness of \(P\) gives the same symmetry in (7).

## Actual derivative and absolute tail

For any one of these critically dominated source backgrounds \(\nu\), let

\[
\Delta_\nu(i,j)=\operatorname{Cov}_\nu(X_i,X_j\mid X_1=+1)
-\operatorname{Cov}_\nu(X_i,X_j\mid X_1=-1).
\]

Write \(m=\nu X_1\), \(v=1-m^2\), and \(C_i=\operatorname{Cov}_\nu(X_1,X_i)\). The exact Bernoulli decomposition gives

\[
\boxed{
\Delta_\nu(i,j)=\frac2v\kappa_\nu(X_1,X_i,X_j)
+\frac{4m}{v^2}C_iC_j.
}
\tag{12}
\]

Set \(A=1+4K^2\zeta(2)\), where \(\zeta(2)=\sum_{j=1}^\infty j^{-2}\). The energy comparison gives \(\sum_i|C_i|\le A\) and \(\sum_{|i-1|>R}|C_i|\le4K^2/R\). Let \(C_{\rm sum}^{\sharp}\) and \(C_{\rm tail}^{\sharp}\) be the explicit constants in equations (8), (10), and (11) of the accepted [logarithmic third-response theorem](../work/logarithmic-third-response.md#absolute-double-tail), after the fixed row-coordinate change. It applies uniformly in all the present finite-source and limiting backgrounds. Thus

\[
\sum_{i,j}|\Delta_\nu(i,j)|
\le\frac{2C_{\rm sum}^{\sharp}}{v_*}
+\frac{4\eta A^2}{v_*^2},
\]

\[
\boxed{
\sum_{\max\{|i-1|,|j-1|\}>R}|\Delta_\nu(i,j)|
\le\mathcal D(R):=
\frac{2C_{\rm tail}^{\sharp}}{v_*}R^{-1/2}(1+\log R)
+\frac{32\eta AK^2}{v_*^2R},\qquad R\ge1.
}
\tag{13}
\]

The product tail uses the union of its two coordinate tails, with total at most \(2A(4K^2/R)\). No signed third-cumulant positivity is assumed.

Finite-source differentiation of (2) is legitimate before every limit. With \(I_{N,+}=\{2,\ldots,N\}\), \(I_{N,-}=\{2-N,\ldots,0\}\), and parameters \(v_+=t,v_-=u\), it gives

\[
\partial_{v_a}Q_N
=\sum_{i\in I_{N,a}}
\left[\nu_N(X_i\mid X_1=+1)-\nu_N(X_i\mid X_1=-1)\right],
\]

\[
\boxed{
\partial_{v_a}\partial_{v_b}Q_N
=\sum_{i\in I_{N,a},\ j\in I_{N,b}}\Delta_{\nu_N}(i,j),
\qquad a,b\in\{+,-\}.
}
\tag{14}
\]

Here the conditional tilted laws in the derivative are precisely the conditionals of the actual full finite-source law \(\nu_N\). There is no replacement by a matching homogeneous law.

The conditional mean difference in the first line is \(2C_i/v\), so its half-line tails are uniformly summable by the inverse-square covariance bound. On every fixed row square, local canonical stability and finite energy give uniform convergence of the conditional moments over the compact parameter rectangle. Equation (13) controls the complement uniformly. Consequently the first and second derivatives in (14) converge uniformly to their actual absolutely summed counterparts under \(\nu_\infty\), over the infinite index sets \(I_+=\{2,3,\ldots\}\) and \(I_-=\{\ldots,-1,0\}\).

The resulting functions are continuous, by the same fixed-square approximation. Passing the fundamental theorem of calculus through the finite-source derivatives identifies them with the derivatives of (7), including its one-sided boundary derivatives. In particular,

\[
\boxed{
Q_N\longrightarrow Q_\infty\quad\hbox{in }C^2(\mathcal R),
\qquad
\partial_{v_a}\partial_{v_b}Q_\infty
=\sum_{i\in I_a,j\in I_b}\Delta_{\nu_\infty}(i,j).
}
\tag{15}
\]

This passage uses exact finite-source differentiation and uniform tails, not differentiation of the pointwise boundary limit alone. The same derivative passage could alternatively use the accepted two-spin [finite-pinning contrast](../work/pinned-susceptibility-contrast.md): for even row observables, the two bond conditions equal the physical pin patterns \((+,+)\) and \((+,-)\) by global spin-flip symmetry. The direct estimate (13) retains the stronger available tail without needing that alternative.

## Quantitative second-derivative passage

An explicit rate follows from a local use of the established [higher clock-response bound](../work/clock-response-comparison.md#higher-connected-response); no fourth-cumulant absolute sum is required. Put

\[
c=\coth\beta,\qquad
D_*=2K^2(3+12c+24c^2).
\tag{16}
\]

If \(Y\) is a product of at most three selected row energies at indices in \(I\), and a remote row energy \(X_\ell\) is at distance \(d=\min_{i\in I}|\ell-i|\ge1\), then

\[
|\operatorname{Cov}_\kappa(Y,X_\ell)|\le D_*d^{-2}
\tag{17}
\]

uniformly in the actual critically dominated background. To verify the coefficient, expand

\[
\operatorname{Cov}\!\left(\prod_{i\in I}X_i,X_\ell\right)
=\sum_{\varnothing\ne S\subseteq I}
\kappa(X_\ell,X_i:i\in S)
\mathbb E\prod_{i\in I\setminus S}X_i,
\]

where labels may repeat and are treated as distinct positions in the product. For three labels, the subset sizes one, two, and three occur with multiplicities three, three, and one. The local clock theorem bounds the corresponding cumulants by \(1\), \(4c\), and \(24c^2\) times a two-propagator envelope of at most \(2K^2d^{-2}\). This gives (16)–(17); products of fewer factors have smaller constants.

Fix \(1\le R\le N-2\) and restrict all local indices to \(|i-1|\le R\). Interpolation of the omitted exterior sources, as in (10), changes each raw moment of at most three such energies by at most

\[
\varepsilon_{N,R}
=D_*(|t|+|u|)\sum_{j=N-R}^\infty j^{-2}
\le\frac{D_*(|t|+|u|)}{N-R-1}.
\tag{18}
\]

The comparison is always in the same current interpolated background. The limiting exterior again passes through local canonical stability.

A conditional raw moment given \(X_1=\epsilon\) is
\((M+\epsilon M_1)/(1+\epsilon m)\). If all required raw moments change by at most \(\varepsilon_{N,R}\), its numerator changes by at most \(2\varepsilon_{N,R}\), its denominator by at most \(\varepsilon_{N,R}\), and the denominator is at least \(c_0\). Using the fact that the conditional raw moment itself has absolute value at most one bounds its change by \(3\varepsilon_{N,R}/c_0\). A conditional covariance changes by at most \(9\varepsilon_{N,R}/c_0\), and the difference of its two conditional versions by at most \(18\varepsilon_{N,R}/c_0\).

Each local quadrant square contains at most \(R^2\) pairs. Applying this bound there and (13) to both tails proves the explicit Hessian error

\[
\boxed{
\max_{a,b}|\partial_{v_a}\partial_{v_b}Q_N
-\partial_{v_a}\partial_{v_b}Q_\infty|
\le2\mathcal D(R)
+\frac{18D_*}{c_0}
\frac{(|t|+|u|)R^2}{N-R-1}.
}
\tag{19}
\]

For sufficiently large \(N\), choose \(R=\lfloor[N(1+\log N)]^{2/5}\rfloor\); then \(R\le N/2-1\). Both principal terms in (19) are \(O(N^{-1/5}(1+\log N)^{4/5})\). At the origin, the first-derivative tails are explicitly bounded by

\[
\max_a|\partial_{v_a}Q_N(0,0)-\partial_{v_a}Q_\infty(0,0)|
\le\frac{4K^2}{v_0}\sum_{j=N}^\infty j^{-2}.
\]

Integrating the Hessian difference along line segments in \(\mathcal R\), and using (10) for the function itself, gives

\[
\boxed{
\|Q_N-Q_\infty\|_{C^2(\mathcal R)}
\le C_{\beta,K}N^{-1/5}(1+\log N)^{4/5},\qquad N\ge2.
}
\tag{20}
\]

The constant can be enlarged to include the finitely many small \(N\), using the uniform derivative bounds above. This rate uses a local fourth-order response to finitely many observables, followed by the already proved third-order absolute tail. It asserts no fourth pressure derivative or absolute fourth-row summability.

## Summed response and the remaining tail

As a normalization check and a useful explicit contraction, put \(a=P'(\beta)\) and \(\chi=P''(\beta)\). The derivatives at \((t,u)=(0,0)\) are the admissible inward derivatives. Differentiating the now justified boundary formula gives

\[
\partial_tQ_\infty=\partial_uQ_\infty=\frac ab-1,
\qquad \partial_t\partial_uQ_\infty=0,
\]

\[
\boxed{
\partial_t^2Q_\infty
=\frac\chi b-\frac{av_0}{b^2},\qquad
\partial_u^2Q_\infty
=-\frac\chi b+\frac{av_0}{b^2}.
}
\tag{21}
\]

Equation (15) identifies these as actual right/right, right/left, and left/left sums of the canonical conditional covariance difference. The mixed sum vanishes by reflection; the two same-side sums are opposites. The second-order scalar relation also follows by summing the earlier stationary-energy bridge over every lag. The new statement here is the full nonlinear boundary formula (5)–(7), its controlled finite-source approximation, and its actual derivative passage over the whole admissible rectangle.

The fixed-lag quantity \(\sum_{r\ge2}\Delta(r,r+k)\) is not one of these constant-source quadrant contractions. Weighting the quadrant to select a lag or a first longitudinal moment leaves additional off-diagonal information. Neither the pressure formula nor (20) gives an improved \(k^{-2}\) bound, a half-diagonal sign, or the missing native second inverse-gap moment.

## Scope and review

Every physical background and interpolated source stays critically dominated. The two source coordinates are raw coupling increments, and the original row-one coupling and endpoint odds remain explicit. Unequal plateau pressure is retained with sign \(\pi=P(r)-P(\ell)\); the local anchor correction gives exactly \(-(t+u)\). Formula (7) covers equal and reversed plateaus without a division singularity.

The accepted inputs are canonical uniqueness and local stability, the unequal-pressure finite relocation identity, homogeneous pressure regularity, uniform signed covariance and third-row tails, and the finite local clock-response bound. No old proof, numerical scan, or certificate was rerun, and no infinite enhanced coupling state or infinite exponential density was introduced. The initial boundary reduction was obtained by a delegated analytic calculation and reconstructed by the author and coordinating lattice-response author; the derivative and local-rate arguments were checked during development. The [independent actual-file review](junction-two-source-response-review.md) passed all twenty-one equations, the full parameter rectangle, every response constant, and the quantitative \(C^2\) rate. Its sole requested correction separated the pressure increment \(\pi\) from the covariance-sum constant by writing the latter with \(\zeta(2)\); the saved correction was inspected and no issue remains. No navigation, canonical, or peer file was changed.
