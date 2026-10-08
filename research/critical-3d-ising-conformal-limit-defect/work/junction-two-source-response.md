# Two-source boundary response at the critical junction

Research date: 2026-10-08. Two independently varied half-line couplings give an exact conditional source ratio determined by the homogeneous row pressure and the local anchor correction. The actual finite-source ratios converge uniformly with an inverse-length error and in \(C^2\) with an explicit rate. Their derivatives identify absolutely summed conditional responses on whole quadrants. The fixed-lag half-diagonal and the native critical tail remain uncontrolled.

## Physical source and boundary formula

Use the actual sharp unit junction and raw physical bond products \(X_n\) of [junction-ward-response.md](junction-ward-response.md). Its selected coupling is \(-\beta\) at \(n\le0\) and \(+\beta\) at \(n\ge1\), where \(\beta=\beta_c\). Set

\[
K=K_{\rm IR},\qquad b=\tanh\beta,\qquad
v_0=\operatorname{sech}^2\beta,\qquad
\eta=\tanh(6\beta),\qquad v_*=1-\eta^2,\qquad c_0=1-\eta.
\]

The anchor has mean \(b\), and \(\mu_J^\pm=\mu_J(\,\cdot\mid X_1=\pm1)\) have conditioning probabilities \((1\pm b)/2\). For integers \(N\ge2\), let

\[
R_N=\sum_{n=2}^{N}X_n,\qquad L_N=\sum_{n=2-N}^{0}X_n,
\qquad\mathcal R=[-2\beta,0]\times[0,2\beta],
\]
\[
\boxed{Q_N(t,u)=\log\mu_J^+e^{tR_N+uL_N}
-\log\mu_J^-e^{tR_N+uL_N},\qquad(t,u)\in\mathcal R.}
\tag{1}
\]

These are raw coupling increments, with no factor \(2\beta\) in the source. The actual full finite tilt \(\nu_N(t,u)\) has coupling \(\beta+t\) on \(2\le n\le N\), \(-\beta+u\) on \(2-N\le n\le0\), and the original couplings elsewhere. Row one stays at \(+\beta\); all physical couplings remain in \([-\beta,\beta]\).

Convert the accepted softened pressure to raw coordinates:

\[
P(h)=p_{\rm soft}\!\left(\frac{h+\beta}{2\beta}\right),
\qquad-\beta\le h\le\beta.
\tag{2}
\]

The [pressure theorem](softened-pressure-regularity.md) and [third-response refinement](logarithmic-third-response.md) give \(P\in C^3([ -\beta,\beta])\), \(P(-h)=P(h)\), \(P(\pm\beta)=0\),
\(P'(h)=\mu_hX_0\), and
\(P''(h)=\sum_j\operatorname{Cov}_{\mu_h}(X_0,X_j)\).
Here \(\mu_h\) is the canonical homogeneous selected-row state with coupling \(h\), with the other couplings unchanged. Finite energy gives \(|P'(h)|\le\eta<1\). Endpoint derivatives are taken from within the admissible interval.

Put

\[
\ell=-\beta+u,\qquad r=\beta+t,\qquad
\delta=r-\ell,\qquad \pi=P(r)-P(\ell).
\]

Let \(\nu_\infty(t,u)\) be the canonical field with selected coupling \(\ell\) at \(n\le0\), \(\beta\) at \(n=1\), and \(r\) at \(n\ge2\). The limiting ratio is

\[
\boxed{
Q_\infty(t,u)=-(t+u)+
\log\frac{\sinh((\delta+\pi)/2)}{\sinh((\delta-\pi)/2)},
\qquad\delta\ne0.
}
\tag{3}
\]

Since \(|\pi|\le\eta|\delta|<|\delta|\), the logarithm's ratio is positive for either sign of \(\delta\). Thus (3) includes reversed plateaus. At equal plateaus \(r=\ell=h\), its value is \(2\operatorname{artanh}P'(h)-2h\). More explicitly, define

\[
\bar a(\ell,r)=\int_0^1P'(\ell+w(r-\ell))\,dw,
\qquad\operatorname{sinhc}(x)=\begin{cases}\sinh x/x,&x\ne0,\\1,&x=0.\end{cases}
\]

The nonsingular formula on the whole rectangle is

\[
\boxed{
Q_\infty=-(t+u)+2\operatorname{artanh}\bar a
+\log\frac{\operatorname{sinhc}(\delta(1+\bar a)/2)}
{\operatorname{sinhc}(\delta(1-\bar a)/2)}.
}
\tag{4}
\]

Here \(|\bar a|\le\eta\) and \(\bar a\in C^2\), so (4) is \(C^2\), including admissible one-sided boundary derivatives.

## Local normalization and finite-source error

Bayes' formula expresses the finite ratio as the posterior anchor log odds. With \(m_N=\nu_NX_1\),

\[
Q_N=2\operatorname{artanh}m_N-2\beta.
\tag{5}
\]

For the sharp \((\ell,r)\) junction whose row-one coupling is \(r\), the accepted [unequal-pressure relocation identity](junction-relocation.md#exact-isolated-relocation) gives
\(\mu_{\ell,r}^{\rm sh}(e^{-\delta X_1})=e^{-\pi}\).
For \(\delta\ne0\), its anchor mean is therefore \((\cosh\delta-e^{-\pi})/\sinh\delta\), and its log odds is
\(\delta+\log[\sinh((\delta+\pi)/2)/\sinh((\delta-\pi)/2)]\).
Restoring row one from \(r\) to \(\beta\) is the bounded one-bond tilt \(e^{(\beta-r)X_1}\); it adds \(2(\beta-r)=-2t\) to those log odds. Subtracting \(2\beta\) leaves \(\delta-2r=-(t+u)\), proving (3). At \(r=\ell=h\), the sharp state is homogeneous with mean \(P'(h)\); the same tilt gives the equal-plateau value and hence (4).

Every actual background used has \(|\mu X_1|\le\eta\), by conditioning one endpoint spin whose field has magnitude at most \(6\beta\). Thus \(2\operatorname{artanh}\) has Lipschitz constant \(2/v_*\). The finite and limiting backgrounds differ only at row distances at least \(N\) from the anchor. Along any finite exterior interpolation, the signed energy product theorem gives
\(|\operatorname{Cov}(X_1,X_n)|\le2K^2/(n-1)^2\).
Integrate those finite-source derivatives and pass the exterior truncation through canonical local stability. This proves

\[
|m_N-\nu_\infty X_1|
\le2K^2(|t|+|u|)\sum_{j=N}^\infty j^{-2},
\]
\[
\boxed{
|Q_N-Q_\infty|
\le\frac{4K^2}{v_*}(|t|+|u|)\sum_{j=N}^\infty j^{-2}
\le\frac{4K^2(|t|+|u|)}{v_*(N-1)}.
}
\tag{6}
\]

All interpolated fields stay admissible. No global exponential density for the infinite source is assumed.

The exact [conditional reflection](junction-conditional-response.md#midpoint-and-conditional-reflection) exchanges \(\mu_J^+\) and \(\mu_J^-\) and sends \((R_N,L_N)\) to \((-L_N,-R_N)\). Consequently

\[
Q_N(t,u)=-Q_N(-u,-t),\qquad
Q_\infty(t,u)=-Q_\infty(-u,-t).
\tag{7}
\]

Both vanish on \(u=-t\). The pressure expression has the same symmetry.

## Actual derivative passage

For any present source background \(\nu\), set

\[
\Delta_\nu(i,j)=\operatorname{Cov}_\nu(X_i,X_j\mid X_1=+1)
-\operatorname{Cov}_\nu(X_i,X_j\mid X_1=-1),
\quad m=\nu X_1,\quad v=1-m^2,\quad C_i=\operatorname{Cov}_\nu(X_1,X_i).
\]

The exact Bernoulli identity gives

\[
\Delta_\nu(i,j)=\frac2v\kappa_\nu(X_1,X_i,X_j)+\frac{4m}{v^2}C_iC_j.
\tag{8}
\]

Put \(A=1+4K^2\zeta(2)\), where \(\zeta(2)=\sum_{j\ge1}j^{-2}\). The energy bound gives \(\sum_i|C_i|\le A\) and \(\sum_{|i-1|>R}|C_i|\le4K^2/R\). Use the explicit constants \(C_{\rm sum}^{\sharp},C_{\rm tail}^{\sharp}\) from the [logarithmic third-response theorem](logarithmic-third-response.md#absolute-double-tail). Since \(|m|\le\eta\) and \(v\ge v_*\),

\[
\sum_{i,j}|\Delta_\nu(i,j)|
\le\frac{2C_{\rm sum}^{\sharp}}{v_*}+\frac{4\eta A^2}{v_*^2},
\]
\[
\boxed{
\sum_{\max\{|i-1|,|j-1|\}>R}|\Delta_\nu(i,j)|
\le\mathcal D(R):=
\frac{2C_{\rm tail}^{\sharp}}{v_*}R^{-1/2}(1+\log R)
+\frac{32\eta AK^2}{v_*^2R},\qquad R\ge1.
}
\tag{9}
\]

The product tail is at most twice its total vector norm times its coordinate tail. These bounds hold uniformly in every finite-source and limiting background here.

Let \(I_{N,+}=\{2,\ldots,N\}\), \(I_{N,-}=\{2-N,\ldots,0\}\), and use source coordinates \(v_+=t,v_-=u\). Exact finite-source differentiation yields

\[
\partial_{v_a}Q_N
=\sum_{i\in I_{N,a}}[\nu_N(X_i\mid X_1=+1)-\nu_N(X_i\mid X_1=-1)],
\]
\[
\partial_{v_a}\partial_{v_b}Q_N
=\sum_{i\in I_{N,a},\,j\in I_{N,b}}\Delta_{\nu_N}(i,j),
\qquad a,b\in\{+,-\}.
\tag{10}
\]

The first summand is \(2C_i/v\), with a uniform inverse-square tail. On fixed row squares, canonical local stability and finite energy give convergence of the conditional moments, uniformly on the compact parameter rectangle. The uniform tails then pass both derivatives to the corresponding infinite half-lines. The limits are continuous by the same finite-square approximation. Integrating the finite derivative identities identifies them with derivatives of the already established boundary limit. Thus, for \(I_+=\{2,3,\ldots\}\), \(I_-=\{\ldots,-1,0\}\),

\[
\boxed{
Q_N\longrightarrow Q_\infty\text{ in }C^2(\mathcal R),\qquad
\partial_{v_a}\partial_{v_b}Q_\infty
=\sum_{i\in I_a,j\in I_b}\Delta_{\nu_\infty}(i,j).
}
\tag{11}
\]

The sums are absolute. This is an actual conditional response under \(\nu_\infty\), obtained by finite-source differentiation and uniform tails, not by differentiating a pointwise limit alone. All rectangle-boundary derivatives retain their admissible one-sided meaning.

## Quantitative convergence

The accepted [local clock-response bound](clock-response-comparison.md#higher-connected-response) gives an explicit rate without a fourth-row absolute sum. Set

\[
c=\coth\beta,\qquad D_*=2K^2(3+12c+24c^2).
\]

For a product \(Y\) of at most three row energies, and a remote row energy at distance \(d\ge1\) from all of its indices, \(|\operatorname{Cov}(Y,X_\ell)|\le D_*d^{-2}\). Indeed, distinguish the cumulant block containing \(X_\ell\) in the moment expansion:

\[
\operatorname{Cov}\!\left(\prod_{i\in I}X_i,X_\ell\right)
=\sum_{\varnothing\ne S\subseteq I}
\kappa(X_\ell,X_i:i\in S)\mathbb E\prod_{i\in I\setminus S}X_i.
\]

Labels are positions in the product and may repeat. For three local labels, subset sizes one, two, and three occur three, three, and one times. Their local clock factors are \(1,4c,24c^2\), respectively, each multiplying a two-propagator envelope at most \(2K^2d^{-2}\). This proves the stated constant using only local responses through order four.

For \(1\le R\le N-2\), exterior interpolation changes each required raw moment with indices in \(|i-1|\le R\) by at most

\[
\varepsilon_{N,R}
=D_*(|t|+|u|)\sum_{j=N-R}^\infty j^{-2}
\le\frac{D_*(|t|+|u|)}{N-R-1}.
\]

A conditional raw moment has form \((M+\epsilon M_1)/(1+\epsilon m)\), with denominator at least \(c_0\). Its numerator changes by at most \(2\varepsilon_{N,R}\) and its denominator by at most \(\varepsilon_{N,R}\). Since each normalized conditional moment is bounded by one, its change is at most \(3\varepsilon_{N,R}/c_0\). A conditional covariance therefore changes by at most \(9\varepsilon_{N,R}/c_0\), and \(\Delta_\nu\) by at most \(18\varepsilon_{N,R}/c_0\). Every local quadrant has at most \(R^2\) pairs. Applying (9) to the two exterior tails gives

\[
\boxed{
\max_{a,b}|\partial_{v_a}\partial_{v_b}Q_N-
\partial_{v_a}\partial_{v_b}Q_\infty|
\le2\mathcal D(R)+\frac{18D_*}{c_0}
\frac{(|t|+|u|)R^2}{N-R-1}.
}
\tag{12}
\]

All interpolation estimates use the actual current coupled background. Infinite exteriors pass by local canonical stability as in (6).

For sufficiently large \(N\), choose \(R=\lfloor[N(1+\log N)]^{2/5}\rfloor\le N/2-1\). The two principal terms in (12) are \(O(N^{-1/5}(1+\log N)^{4/5})\), and the remaining \(R^{-1}\) term is smaller. At the origin, the backgrounds coincide, and the initial gradient error is at most \((4K^2/v_0)\sum_{j\ge N}j^{-2}\). Integrate the Hessian error along parameter line segments, and use (6) for function values. Uniform derivative bounds cover the finitely many small \(N\), proving

\[
\boxed{\|Q_N-Q_\infty\|_{C^2(\mathcal R)}
\le C_{\beta,K}N^{-1/5}(1+\log N)^{4/5},\qquad N\ge2.}
\tag{13}
\]

The rate uses local fourth-order response and the existing absolute third-order tail. It asserts neither fourth pressure differentiability nor absolute fourth-row summability.

## Quadrant contraction and scope

Put \(a=P'(\beta)\), \(\chi=P''(\beta)\). At the original corner \((t,u)=(0,0)\), the justified inward derivatives of (4) are

\[
\partial_tQ_\infty=\partial_uQ_\infty=\frac ab-1,
\qquad\partial_t\partial_uQ_\infty=0,
\]
\[
\boxed{\partial_t^2Q_\infty=\frac\chi b-\frac{av_0}{b^2},
\qquad\partial_u^2Q_\infty=-\frac\chi b+\frac{av_0}{b^2}.}
\tag{14}
\]

By (11), these are actual right/right, right/left, and left/left conditional-covariance sums. The mixed sum vanishes, and the two same-side sums are opposites. The second-order scalar identity also follows by summing the previous stationary-energy bridge over all lags; the new statement is the full nonlinear two-source boundary formula and its controlled derivative limit.

The fixed-lag sum \(\sum_{r\ge2}\Delta(r,r+k)\) is not one of these constant-source quadrant contractions. Selecting a lag or a first longitudinal moment retains additional off-diagonal information. No half-diagonal sign, improved native inverse-square tail, or native second inverse-gap conclusion follows from (3)–(14).

The [complete source proof](../msg/junction-two-source-response.md) and its [independent actual-file review](../msg/junction-two-source-response-review.md) passed all twenty-one source equations, the complete raw parameter domain, equal and reversed plateau formulas, every response constant, and the quantitative \(C^2\) rate. The source's sole notation correction separated the pressure increment \(\pi\) from the covariance-sum constant by using \(\zeta(2)\). This compact consolidation adds no mathematics. Its [separate canonical review](../msg/junction-two-source-response-review.md#canonical-promotion-review) passed all fourteen formulas and the continuation pointer, including the final log-odds wording clarification, with no correction remaining. No old proof, verifier, or numerical scan was rerun.
