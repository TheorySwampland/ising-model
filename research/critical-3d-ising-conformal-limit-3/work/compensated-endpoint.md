# Polynomial transfer and the fully cooled endpoint

Written 2026-10-12, starting from commit \(aec4f3aa\). The complete entry was reread. The fourth-only clock comparison is used with the scope already established in [local-magnetic-response.md](local-magnetic-response.md); its proof was not re-audited.

The compensated path admits a substantially better transfer than the earlier \(e^{4t}\) estimate:

\[
\boxed{
D_0\ge b_t^4D_t\sqrt{\frac{3-D_t}{3}}
\ge(1+t)^{-4}D_t\sqrt{\frac{3-D_t}{3}}.
}
\tag{1}
\]

Here \(D_0\) is the original variance-one fourth deficit, \(D_t\) is its compensated counterpart, and \(b_t\) is the variance after applying only the endpoint's cooling. Consequently a vanishing-deficit sequence remains Gaussian throughout every admissible time range with \((1+t_N)^4D_{N,0}\to0\), improving the previous logarithmic time range.

The path can also be followed to complete cooling. At that endpoint the source is a weighted independent-spin Curie–Weiss variable, still in the original critical variance normalization. Its endpoint time and deficit can be computed asymptotically. Their profile is governed by

\[
q_N=\frac{\sum_xw_{N,x}^2}{V_N},
\qquad
g_N=\frac{V_N^2\sum_xw_{N,x}^4}{(\sum_xw_{N,x}^2)^4},
\tag{2}
\]

where \(V_N=\mu_{\beta_c}^{\mathrm f}(\sum_xw_{N,x}\sigma_x)^2\). Small \(g_N\) gives a Gaussian endpoint, finite positive \(g_N\) a variance-one quartic density, and diverging \(g_N\) a symmetric two-point endpoint. In every case the endpoint time is asymptotic to \(q_N^{-1}\).

The resulting endpoint lower bound on \(D_{N,0}\) is always no stronger than the exact diagonal floor \(2\sum_xw_{N,x}^4/V_N^2\). Thus the complete endpoint does not yield a new original non-Gaussian amplitude, even when its own deficit tends to two. The polynomial transfer remains useful at intermediate growing times.

## Exact continuation to complete cooling

Use the exact original critical state \(\mu\), a finite nonnegative source, and a box \(B\) containing it, as in the preceding note. Abbreviate

\[
S=\sum_xw_x\sigma_x,\quad V_0=\mu(S^2),\quad
X=S/\sqrt{V_0},\quad a_x=w_x/\sqrt{V_0},\quad q=\sum_xa_x^2<1.
\tag{3}
\]

The local energy \(E_B=\beta_c\sum_{e:\,e\cap B\ne\varnothing}\sigma_e\) removes every original bond touching \(B\) when its coefficient reaches one. Set

\[
dP_{t,\theta}\propto e^{tX^2/2-\theta E_B}\,d\mu.
\tag{4}
\]

The earlier strict covariance argument shows that \(E_{t,\theta}X^2\) decreases strictly in \(\theta\), and that the curve \(E_{t,\theta(t)}X^2=1\) has \(\theta'(t)>0\). At \(\theta=1\), the source spins are independent fair signs before their quadratic tilt. Let \(R_t\) be this weighted independent-spin law tilted by \(e^{tX^2/2}\).

Its variance \(v_{\mathrm{ind}}(t)\) increases strictly from \(q\) toward
\((\sum_xa_x)^2>1\). Hence there is a unique finite time \(T_*\) with

\[
E_{R_{T_*}}X^2=1.
\tag{5}
\]

For every \(0<t<T_*\), the variance at \(\theta=0\) exceeds one and that at \(\theta=1\) is below one. The same implicit-function argument therefore extends the actual compensated path to \(0\le t\le T_*\), with \(\theta(T_*)=1\). It is \(C^1\) through this endpoint as a one-sided curve. All pre-endpoint couplings are ferromagnetic; no continuation beyond full cooling is asserted.

The elementary Riccati comparison gives \(T_*\ge q^{-1}-1\). The asymptotic evaluation below strengthens this to \(T_*q\to1\) for the diffuse original sources. The exterior spin marginal at full cooling is immaterial to (5): the spins carrying the source have been exactly disconnected from it.

## An invariant of the pure quadratic flow

Freeze the cooling parameter at any compensated time \(t\). Let the cooled base have variance \(b=b_t\), raw fourth deficit \(r_b\), and standardized deficit \(d_b=r_b/b^2\). From this fixed base, run only its quadratic tilt over \(0\le s\le t\), ending at variance one and deficit \(D_t\). Write

\[
V_s=E_sX^2,\qquad r_s=-\kappa_{4,s}(X),\qquad d_s=r_s/V_s^2.
\tag{6}
\]

The exact scalar flow and the Lee–Yang power-sum bound give

\[
V_s'=V_s^2(1-d_s/2),
\qquad
d_s'\le2V_sd_s(1-d_s/3),
\qquad 0<d_s\le2.
\tag{7}
\]

For the second bound, the exact derivative is
\(d_s'=V_s(2d_s+d_s^2-15P_{3,s})\), where
\(d_s=3P_{2,s}\) and \(P_{3,s}\ge P_{2,s}^2\).
These are the scalar identities already established in the [Lee–Yang tilt analysis](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/lee-yang-spectrum.md). No mixed sixth-cumulant sign is used.

Define

\[
F(d)=\frac12\log d+\frac14\log(3-d).
\tag{8}
\]

On \(0<d\le2\),

\[
F'(d)=\frac{1-d/2}{2d(1-d/3)}\ge0.
\]

Therefore (7) implies

\[
\frac{d}{ds}\{F(d_s)-\log V_s\}\le0.
\tag{9}
\]

This is valid even if \(d_s\) itself is not monotone. At the endpoints,

\[
\boxed{
D_t\sqrt{3-D_t}
\le\frac{r_b}{b^4}\sqrt{3-d_b}.
}
\tag{10}
\]

The already adopted fourth-only coupling comparison gives \(r_b\le D_0\), since cooling lowers the original pair couplings. Bounding \(\sqrt{3-d_b}\le\sqrt3\) proves the first part of (1). The exact reciprocal variance identity gives \(b_t\ge(1+t)^{-1}\), proving its second part.

Since \(\sqrt{(3-D_t)/3}\ge1/\sqrt3\), a useful upper form is

\[
D_t\le\sqrt3(1+t)^4D_0.
\tag{11}
\]

Every compensated variable has variance one and the positive-source Lee–Yang property. Thus \(D_{N,t_N}\to0\) implies convergence to a standard Gaussian with all fixed moments, by the canonical product and uniform Gaussian moment bounds. Equation (11) establishes this whenever \((1+t_N)^4D_{N,0}\to0\) and \(0\le t_N\le T_{*,N}\). This is a growing-time transfer statement about the actual path, not a premise that the original deficit vanishes.

The fourth power has a natural near-Gaussian saturation. An independent sum with initial variance \(b\), \(n\) equal sign weights, and \(nb^2\to\infty\), tilted until its variance is one, has initial raw deficit \(2b^2/n\) and terminal deficit asymptotic to \(2/(nb^2)\). Their ratio is \(b^{-4}\). This auxiliary calculation is also a special case of the small-\(g\) endpoint theorem below; it is not a replacement for the original critical model.

## Endpoint parameter in the original normalization

For the diffuse family take
\(w_{N,x}=f(x/N)\), with one fixed nonzero \(f\ge0\) in \(C_c^\infty(\mathbb R^3)\), at every sufficiently large real \(N\). Put

\[
s_{k,N}=\sum_xw_{N,x}^k,\qquad
V_N=\mu\left(\sum_xw_{N,x}\sigma_x\right)^2,\qquad
X_N=\frac{\sum_xw_{N,x}\sigma_x}{\sqrt{V_N}}.
\tag{12}
\]

Besides (2), define

\[
b_{N,x}=\frac{w_{N,x}\sqrt{V_N}}{s_{2,N}},
\quad
\varepsilon_N=\max_x b_{N,x},
\quad
h_{6,N}=\sum_xb_{N,x}^6.
\tag{13}
\]

Then

\[
\sum_xb_{N,x}^2=q_N^{-1},\quad
\sum_xb_{N,x}^4=g_N,\quad
q_Ng_N\le\varepsilon_N^2,\quad
h_{6,N}\le\varepsilon_N^2g_N.
\tag{14}
\]

The fixed-source plateau argument gives \(q_N\to0\). The critical infrared bound gives \(V_N\le C_fN^5\), while Riemann sums give \(s_{2,N}\asymp N^3\) and \(\max w_{N,x}=O_f(1)\). Consequently

\[
\varepsilon_N^2\le C_fN^{-1}\longrightarrow0.
\tag{15}
\]

These estimates hold on all real \(N\). They are the only original critical information needed for the endpoint classification. In particular no critical exponent is assumed.

For clarity, the same independent-spin theorem holds for any finite triangular array of nonnegative weights satisfying \(q_N\to0\) and \(\varepsilon_N\to0\), with the same definitions. Its maximal source value is at least \(\varepsilon_N^{-1}\): use
\(\sum b_i^2\le\varepsilon_N\sum b_i\) and \(X_{\max}=q_N\sum b_i\).
Thus its variance-one endpoint exists uniquely for all sufficiently large \(N\).

## Endpoint profile

Let \(D_{*,N}=3-E_{R_{T_{*,N}}}X_N^4\) and
\(\Delta_N=T_{*,N}-q_N^{-1}\). For \(g>0\), let \(\alpha(g)\) be the unique number such that

\[
\nu_g(dx)=Z_g^{-1}
\exp\{\alpha(g)x^2/2-gx^4/12\}\,dx
\quad\text{has variance one},
\tag{16}
\]

and write \(D(g)=3-\int x^4\,d\nu_g\). The endpoint classification is:

| Parameter limit | Time correction | Endpoint law and deficit |
| --- | --- | --- |
| \(g_N\to0\) | \(\Delta_N=-1+g_N+o(g_N)\) | \(X_N\Rightarrow N(0,1)\), \(D_{*,N}=2g_N+o(g_N)\) |
| \(g_N\to g\in(0,\infty)\) | \(\Delta_N\to\alpha(g)\) | \(X_N\Rightarrow\nu_g\), \(D_{*,N}\to D(g)\in(0,2)\) |
| \(g_N\to\infty\) | \(\Delta_N=\frac13g_N(1+o(1))\) | \(X_N\Rightarrow\frac12(\delta_{-1}+\delta_1)\), \(D_{*,N}=2-\frac6{g_N}+o(g_N^{-1})\) |

Every displayed convergence includes all fixed moments. All three cases imply

\[
\boxed{T_{*,N}q_N\longrightarrow1.}
\tag{17}
\]

If \(g_N\) has no limit, apply the classification to its subsequences in the compactification \([0,\infty]\). This also proves (17) without selecting a limit regime.

The quartic profile is strict and monotone. Integration by parts gives

\[
D(g)=3-\frac{3(1+\alpha(g))}{g}.
\tag{18}
\]

The variance is strictly increasing in \(\alpha\), so the parameter in (16) is unique and smooth. Differentiating the fixed-variance condition gives

\[
\alpha'(g)
=\frac{\operatorname{Cov}_{\nu_g}(x^2,x^4)}
{6\operatorname{Var}_{\nu_g}(x^2)},
\]

\[
D'(g)=\frac1{12}
\left[
\operatorname{Var}_{\nu_g}(x^4)
-\frac{\operatorname{Cov}_{\nu_g}(x^2,x^4)^2}
{\operatorname{Var}_{\nu_g}(x^2)}
\right]>0.
\tag{19}
\]

Strict Cauchy–Schwarz applies because \(x^4\) is not affine in \(x^2\) on this positive continuous density. The limits \(D(g)\to0\) at zero and \(D(g)\to2\) at infinity follow from the same analysis as the first and third rows. Thus an endpoint floor is available wherever \(g_N\) stays uniformly away from zero.

## Exact Hubbard coordinate and global control

Here is a derivation of the classification retaining the moving variance normalization. Drop the subscript \(N\), put \(r=tq\), \(\Delta=t-q^{-1}\), and \(\alpha=\Delta/r\). Introduce the exact Gaussian auxiliary variable \(Y\) with conditional law

\[
Y\mid X\sim N(rX,qr)
\tag{20}
\]

under the quadratically tilted independent-spin law. Its marginal density is proportional to \(e^{F_t(y)}\), where

\[
F_t(y)=-\frac{y^2}{2tq^2}+\sum_x\log\cosh(b_xy).
\tag{21}
\]

This follows by completing the square in the joint density
\(\exp\{-y^2/(2tq^2)+yX/q\}\) against the independent signs. At the endpoint,

\[
EY^2=r^2+qr,\qquad
\kappa_4(Y)=r^4\kappa_4(X),
\tag{22}
\]

\[
\operatorname{Var}(Y^2)
=r^4\operatorname{Var}(X^2)+4qr^3+2q^2r^2.
\tag{23}
\]

The usual Gaussian transform and quartic critical mechanism are classical in Curie–Weiss analysis; see [Camia–Jiang–Newman](https://arxiv.org/html/2111.05146v2) for the Ising perturbation and [Dommers et al.](https://arxiv.org/abs/1509.07327) for the inhomogeneous model. Those references are not being used to import this particular variance-one moving endpoint. The derivation below records that endpoint directly.

On every fixed compact set,

\[
F_t(y)=\frac{\alpha y^2}{2}
-\frac{g y^4}{12}+O(h_6y^6).
\tag{24}
\]

A global bound is essential. There is an absolute \(c>0\) such that

\[
\log\cosh u\le\frac{u^2}{2}
-c\frac{u^4}{1+u^2}\qquad(u\in\mathbb R).
\tag{25}
\]

Indeed the ratio of \(u^2/2-\log\cosh u\) to \(u^4/(1+u^2)\) is positive and continuous off zero, tends to \(1/12\) at zero and to \(1/2\) at infinity. Taking its positive minimum proves (25). It yields

\[
F_t(y)\le\frac{\alpha y^2}{2}
-cg\frac{y^4}{1+\varepsilon^2y^2}.
\tag{26}
\]

For \(g\) bounded away from zero and \(\alpha\) bounded above, this gives a uniform Gaussian tail beyond a sufficiently large fixed radius. To see it, for \(|y|\ge R\),
\(y^2/(1+\varepsilon^2y^2)\ge R^2/(1+\varepsilon^2R^2)\); first choose \(R\) and then take \(\varepsilon R\le1\). This proves uniform integrability of every fixed moment. Positive sextic terms from a local Taylor expansion are never used as a global density approximation.

### Finite positive quartic parameter

At a trial time \(t=q^{-1}+c\) with fixed \(c\), \(r\to1\), \(\alpha\to c\), and (24)–(26) give convergence with every moment to the density proportional to \(e^{cx^2/2-gx^4/12}\). Its variance increases strictly from zero to infinity as \(c\) ranges over \(\mathbb R\). Bracket the unique variance-one value \(\alpha(g)\), and use monotonicity of the actual tilted variance in \(t\). This proves the middle row of the table.

### Vanishing quartic parameter

Trial corrections \(\Delta=-1\pm\varepsilon\), \(0<\varepsilon<1\), have \(\alpha<0\) and \(F_t(y)\le\alpha y^2/2\). Gaussian domination and (24) give their limiting variances \(1/(1\mp\varepsilon)\). They bracket the endpoint, so \(\Delta_*\to-1\).

At the endpoint, integration by parts using \(F_t'\), (22), and the global remainder
\(|\tanh u-u+u^3/3|\le C|u|^5\) gives

\[
(\Delta_*+1)r
=\frac g3EY^4+O(h_6EY^6).
\tag{27}
\]

Here \(h_6=o(g)\), \(r\to1\), and \(EY^4\to3\). Hence \(\Delta_*=-1+g+o(g)\). To obtain the deficit, set \(v=-1/\alpha\). Gaussian perturbation of (24) gives

\[
EY^2=v-gv^3+O(g^2+h_6),\qquad
EY^4=3v^2-8gv^4+O(g^2+h_6).
\tag{28}
\]

These expansions can be justified globally: both \(F_t\) and its quadratic-minus-quartic approximation are bounded above by a common negative quadratic, and their difference is bounded by \(Ch_6|y|^6\). The exponential difference is therefore integrable with error \(O(h_6)\). Expanding the negative quartic exponential gives the \(O(g^2)\) remainder. Equations (22) and (28) prove \(D_*=2g+o(g)\).

### Diverging quartic parameter

At trial corrections \(\Delta=cg\), \(c>0\), the bound \(qg\le\varepsilon^2\to0\) gives \(r\to1\) before any endpoint conclusion. On compact sets,

\[
g^{-1}F_t(y)\longrightarrow cy^2/2-y^4/12
\tag{29}
\]

with derivatives through order six. The global bound (26) localizes every moment at the two maximizers \(\pm\sqrt{3c}\). Thus the trial variance of \(X\) tends to \(3c\). Trials \(c=1/6\) and \(c=2/3\) bracket the endpoint. Applying the same localization to convergent subsequences of \(\Delta_*/g\) proves \(\Delta_*/g\to1/3\).

The endpoint potential has a unique positive maximizer \(m\to1\). Uniqueness follows since
\(\sum_x b_x\tanh(b_xy)/y\) is strictly decreasing for \(y>0\). Its local derivatives obey

\[
H:=-F_t''(m)=\frac23gm^2(1+o(1)),
\qquad F_t'''(m)=-2gm(1+o(1)).
\tag{30}
\]

The complement of fixed neighborhoods of the two maximizers is exponentially small in \(g\), by (26) and (29). In either neighborhood, Taylor expansion at the true maximizer and the rescaling \(z=\sqrt H(y-m)\) give a Gaussian integral; derivatives through order six are \(O(g)\). Integrating the first cubic correction gives

\[
EY^2=m^2+\frac1H+\frac{mF_t'''(m)}{H^2}
+o(g^{-1})
=m^2-\frac3g+o(g^{-1}),
\]

\[
\operatorname{Var}(Y^2)=\frac{4m^2}{H}+o(g^{-1})
=\frac6g+o(g^{-1}).
\tag{31}
\]

For example the mode-centered mean shift is \(F_t'''(m)/(2H^2)\), while its centered variance is \(H^{-1}\); these yield the first line. Terms of higher order have integrable Gaussian bounds and are \(o(g^{-1})\). Since \(qg\to0\), the last two terms in (23) are \(o(g^{-1})\). Equations (23) and (31) give \(D_*=2-6/g+o(g^{-1})\).

There is a sharper time description without discarding higher weight moments. Define

\[
A_N(y)=q_N\sum_xb_{N,x}\tanh(b_{N,x}y),
\qquad A_N(y_{0,N})=1,\quad y_{0,N}>0.
\tag{32}
\]

The solution exists uniquely because \(A_N\) is strictly increasing and its limit exceeds one. In the diverging-\(g_N\) regime,

\[
\boxed{T_{*,N}=\frac{y_{0,N}}{q_N}+1+o(1).}
\tag{33}
\]

At the endpoint mode, the saddle equation gives \(A_N(m)=m/r\). Equations (22) and (31), with \(q=o(g^{-1})\), give \(A_N(m)=1+3/(2g)+o(g^{-1})\). Since \(A_N'\to1\) near one, \(m-y_0=3/(2g)+o(g^{-1})\). The saddle-time function \(t(y)=y/[qA_N(y)]\) has derivative \(\frac23g(1+o(1))\) there, proving (33). This form retains all finite corrections from the weight distribution; no unsupported replacement by \(q_N^{-1}+g_N/3+1+o(1)\) is made.

## Which endpoint regime is known for the original critical source

For a fixed compact positive probe, the inherited plateau and fixed-ratio susceptibility comparisons give

\[
V_N\asymp_f N^3\chi_N,\qquad
\chi_N=\sum_{|z|_\infty\le N}G(z).
\]

Together with \(s_{k,N}\asymp_f N^3\) for \(k=2,4\), this implies

\[
q_N\asymp_f\chi_N^{-1},
\qquad
g_N\asymp_f\frac{\chi_N^2}{N^3}.
\tag{34}
\]

Bubble divergence alone supplies a limsup growth exponent at least \(3/2\) for \(\chi_N\); it does not imply \(g_N\to\infty\). No such unconditional conclusion is used in the endpoint theorem.

The stronger Duminil-Copin–Panis pointwise inequality does give the modest quantitative limsup statement

\[
\limsup_{N\to\infty}\frac{\chi_N}{N^{3/2}}\ge c>0,
\qquad
\limsup_{N\to\infty}g_N\ge c_f>0.
\tag{35}
\]

Here is a short proof retaining its limsup scope. Upper MMS gives \(G(ke_1)\le C\chi_k/k^3\). If \(\chi_k\le\varepsilon k^{3/2}\) for all sufficiently large \(k\), then
\(\sum_{k\le4N}kG(ke_1)\le C_\varepsilon+C\varepsilon\sqrt N\).
[Duminil-Copin–Panis, equation (1.13)](https://arxiv.org/html/2404.05700v2) gives

\[
G(Ne_1)
\ge\frac{c}{\chi_{4N}+N\sum_{k\le4N}kG(ke_1)}
\ge\frac{c'}{\varepsilon N^{3/2}}
\]

for all sufficiently large \(N\). This contradicts
\(G(Ne_1)\le C\varepsilon N^{-3/2}\) once \(\varepsilon\) is below a fixed constant. Thus (35) holds. Fixed-factor radius changes do not affect its conclusion.

Combining (35) with the endpoint classification gives an unbounded sequence of original scales on which the changed endpoint has a positive deficit bounded away from zero. This is a positive **endpoint** result, without a pure-power premise. It is not an original deficit floor, nor an all-scale endpoint floor.

Under the additional two-sided strict power envelope
\(G(x)\asymp(1+|x|)^{-p}\), \(1<p<3/2\), one has
\(g_N\asymp N^{3-2p}\to\infty\). The endpoint is then asymptotically two-point with deficit tending to two on all real scales. At the power endpoint \(p=3/2\), \(g_N\) stays between positive finite constants and its convergent subsequences have the quartic profile. Without such additional information, subsequences with \(g_N\to0\) are not excluded by (35).

## What endpoint inversion actually proves

At complete cooling the base variance and raw deficit are exactly

\[
b=q,\qquad r_{\mathrm{ind}}=2\sum_xa_x^4
=\frac{2s_4}{V_0^2},
\qquad
d_{\mathrm{ind}}=\frac{2\sum_xa_x^4}{q^2}.
\tag{36}
\]

The polynomial transfer (1) yields

\[
D_0\ge q^4D_*\sqrt{\frac{3-D_*}{3}}.
\tag{37}
\]

But the sharper invariant (10), applied to the independent base itself, proves at every finite source

\[
q^4D_*\sqrt{\frac{3-D_*}{3}}
\le r_{\mathrm{ind}}
\sqrt{\frac{3-d_{\mathrm{ind}}}{3}}
\le r_{\mathrm{ind}}.
\tag{38}
\]

Therefore endpoint inversion never improves the already available diagonal floor \(D_0\ge r_{\mathrm{ind}}\). In the small-\(g\) regime it approaches that floor, since \(r_{\mathrm{ind}}=2gq^4\) and \(D_*\sim2g\). In the large-\(g\) regime its right side in (37) is asymptotic to \((2/\sqrt3)q^4\), smaller than \(r_{\mathrm{ind}}\) by a factor of order \(g\).

The original diffuse-source estimate in [current-route.md](current-route.md#unconditional-amplification) is already much stronger:
\(D_{N,0}W_N^2/V_N\to\infty\), where \(W_N=\sum_xw_{N,x}\).
Indeed (34) gives

\[
\frac{r_{\mathrm{ind},N}}{V_N/W_N^2}
\asymp_f\chi_N^{-3}\longrightarrow0.
\tag{39}
\]

Thus neither the positive subsequential endpoint floor nor the two-point endpoint under a strict power premise is presented as a new original lower-bound improvement.

The useful surviving statement is the improved intermediate-time transfer. A positive compensated deficit at times \(t_N\) would give the explicit original lower bound (1), and Gaussian preservation now holds up to \(t_N=o(D_{N,0}^{-1/4})\). Reaching full cooling requires time of order \(q_N^{-1}\); its independent-spin endpoint has already lost the original fourth-order information except for what remains in the original variance.

## Source and research boundary

The fixed original state, the positive smooth probe, its original \(V_N\), and all-real source scales were retained. The only newly inspected primary spatial input was the stated Duminil-Copin–Panis lower inequality for (35); weighted Curie–Weiss literature was screened to identify the classical mechanism, while the endpoint formulas were derived above. The fourth-only clock result and existing original defect amplification were used with their prior scopes and were not broadly rechecked.

No numerical experiment was run. The new progress is the invariant (9), polynomial transfer (1), exact endpoint continuation, and variance-matched endpoint classification with its sharp time description and explicit inversion limit. The original critical fourth-deficit floor, pure-power field construction, and full conformal limit remain open.
