# Renormalized native energy at a variance crossover

Written 2026-10-12 from baseline `10ca00b79a25321da9d5e850f9a72963e11e7dde`. The complete [entry](../ENTRY.md) was reread. This note normalizes the actual native energy using a genuine variance crossover, then pays its projection through a fixed Gaussian observation channel.

The resulting visible thermal response is asymptotically quadratic on a vanishing-deficit branch. Its component orthogonal to the observed quadratic statistic has integrated norm \(O(D_{N,0})\), even when the crossover occurs at a diverging multiple of the bare \(N^{-2}\) scale. An exact heat-bath identity further replaces the energy's noisy projection by a signed local composite, with a quantitative error. A separate anti-concentration theorem shows when microscopic energy fluctuations obstruct tightness even after arbitrary noisy-record centering.

These are statements about the actual renormalized thermal insertion. They do not prove a positive collective shape response, identify the remaining composite with a Wick square, or select the sign of \(A_c\).

## Actual variance clock

Fix the prescribed critical free state \(\mu\), a nonzero nonnegative smooth compact source \(f\), and every sufficiently large real \(N\). Keep the original normalization

\[
w_x=f(x/N),\qquad
V_N=E_\mu\left(\sum_xw_x\sigma_x\right)^2,
\qquad a_x=w_x/\sqrt{V_N},\qquad X=\sum_xa_x\sigma_x,
\]

\[
E_B=\beta_c\sum_{\{u,v\}\in F_B}\sigma_u\sigma_v,
\quad
F_B=\{\{u,v\}:u\sim v,\ \{u,v\}\cap B_N\ne\varnothing\},
\quad
dQ_\theta=Z_N(\theta)^{-1}e^{-\theta E_B}\,d\mu.
\tag{1}
\]

The cube \(B_N\) has the established fixed macroscopic buffer around the source. Pair interactions in \(Q_\theta\) are nonnegative for \(0\le\theta\le1\). Write

\[
b(\theta)=E_\theta X^2,\qquad
\mathcal A(\theta)=\operatorname{Cov}_\theta(X^2,E_B),\qquad
\Delta(\theta)=-\kappa_{4,\theta}(X),\qquad D_0=\Delta(0).
\tag{2}
\]

Then \(b(0)=1\), \(b'=-\mathcal A<0\) in the diffuse-source regime, and \(b(1)=q_N:=\sum_xa_x^2\to0\). For a fixed \(b_*\in(0,1)\), let \(\theta_N^*(b_*)\) be the unique parameter where \(b=b_*\). The prior cooled-base comparison in [intermediate-compensation.md](intermediate-compensation.md#local-return-at-genuinely-intermediate-times) gives \(\theta_N^*(b_*)\to0\): every fixed positive cooling makes the normalized source variance tend to zero.

Use the exact variance clock

\[
\eta=-\log b,\qquad
0\le\eta\le\eta_*:=\log(1/b_*),\qquad
\frac{d\theta}{d\eta}=\frac{b}{\mathcal A},
\]

\[
\mathcal E_\eta:=\frac{b}{\mathcal A}
(E_B-E_\eta E_B).
\tag{3}
\]

The first factor in (3) is the actual clock speed, rather than a guessed power of \(N\). For a fixed spin observable \(F\),

\[
\partial_\eta E_\eta F=-E_\eta[\mathcal E_\eta F],
\qquad E_\eta\mathcal E_\eta=0,
\qquad E_\eta[\mathcal E_\eta X^2]=b.
\tag{4}
\]

The final equality records the nonzero thermal response that this normalization is designed to retain.

## The observed renormalized insertion is quadratic

Fix \(\varepsilon>1\), put \(e=\varepsilon^2\), and observe

\[
Z=X+\varepsilon G,
\qquad v_\eta=b_\eta+e,
\qquad m_\eta(z)=E_\eta[\mathcal E_\eta\mid Z=z],
\]

\[
m_{\mathrm G,\eta}(z)
=\frac{b_\eta}{2v_\eta^2}(z^2-v_\eta).
\tag{5}
\]

The Gaussian variable is independent of the spins. The following estimate uses the actual noisy-record law in its norm:

\[
\boxed{
\int_0^{\eta_*}
\|m_\eta-m_{\mathrm G,\eta}\|_{L^2(Q_\eta^Z)}\,d\eta
\le C_\varepsilon D_0.
}
\tag{6}
\]

The constant does not depend on the reached positive endpoint \(b_*\), the scale, or the microscopic clock speed. No Gaussian-limit premise is needed for (6).

### Monotone raw remainder

Put \(\gamma_m=(2m-1)!!\), \(c_m=m(m-1)\gamma_m/6\), and

\[
R_m(\eta)=\gamma_m b_\eta^m-E_\eta X^{2m}.
\tag{7}
\]

The inherited [ordered Wick-increment theorem](../../critical-3d-ising-conformal-limit-defect/work/wick-increment-comparison.md) applies to raw Gaussian pairing remainders, including repeated source labels. Since the present path only cools couplings,

\[
R_m\ge0,\qquad R_m'\le0,\qquad
\int_0^{\eta_*}|R_m'|\,d\eta\le R_m(0)\le c_mD_0.
\tag{8}
\]

Scalar Lee–Yang also gives

\[
R_m(\eta)\le c_m\Delta(\eta)b_\eta^{m-2}
\le c_mD_0b_\eta^{m-2}.
\tag{9}
\]

Here \(\Delta\le D_0\) is the order-four instance of the same raw monotonicity. No higher-cumulant coupling monotonicity is being asserted.

### Actual score denominator

Let \(p_\eta\) be the density of \(Z\), \(g_\eta\) the Gaussian density with variance \(v_\eta\), and \(r_\eta=p_\eta-g_\eta\). With \(\phi_\varepsilon\) the Gaussian density of variance \(e\), Jensen gives

\[
p_\eta(z)\ge e^{-b_\eta/(2e)}\phi_\varepsilon(z)
\ge e^{-1/(2e)}\phi_\varepsilon(z).
\tag{10}
\]

The exact score and Gaussian score are

\[
\partial_\eta p_\eta=-m_\eta p_\eta,
\qquad
\partial_\eta g_\eta=-m_{\mathrm G,\eta}g_\eta.
\]

Their difference yields the necessary denominator correction

\[
\boxed{(m_\eta-m_{\mathrm G,\eta})p_\eta
=-\partial_\eta r_\eta-m_{\mathrm G,\eta}r_\eta.}
\tag{11}
\]

Thus a bound on \(\partial_\eta(p-g)\) alone would not suffice for the posterior assertion.

The Hermite expansion is

\[
r_\eta=-\sum_{m\ge2}\frac{R_m(\eta)}{(2m)!}
\phi_\varepsilon^{(2m)},
\qquad
\|\phi_\varepsilon^{(n)}\|_{L^2(\phi_\varepsilon^{-1})}
=\varepsilon^{-n}\sqrt{n!}.
\tag{12}
\]

For \(n\ge4\), orthogonality and the Gaussian derivative recursion give

\[
\frac{\|(z^2-v_\eta)\phi_\varepsilon^{(n)}\|^2}
{\|\phi_\varepsilon^{(n)}\|^2}
=e^2(6n^2+2n+2)-4enb_\eta+b_\eta^2
\le e^2(6n^2+2n+2).
\tag{13}
\]

All norms in (13) use \(L^2(\phi_\varepsilon^{-1})\). Moreover,

\[
\int_0^{\eta_*}\frac{b_\eta e}{2(b_\eta+e)^2}\,d\eta
=\frac e2\int_{b_*}^1\frac{db}{(b+e)^2}
\le\frac1{2(1+e)}.
\tag{14}
\]

Insert (8)–(14) into (11). One admissible constant in (6) is

\[
C_\varepsilon=e^{1/(4e)}
\sum_{m\ge2}\frac{c_m\varepsilon^{-2m}}{\sqrt{(2m)!}}
\left[1+
\frac{\sqrt{6(2m)^2+2(2m)+2}}{2(1+e)}\right].
\tag{15}
\]

This converges for \(\varepsilon>1\), since \(\gamma_m/\sqrt{(2m)!}\le1\). Finite \(N\) gives a bounded scalar source; the density expansions are actual weighted \(L^2\) identities. The summable integrated bounds justify differentiation and passage through the time integral uniformly in \(N\).

### Exact quadratic projection and total thermal length

Equation (4) implies \(E[m_\eta(Z)Z^2]=b\). Since

\[
\operatorname{Var}_\eta(Z^2)=2v_\eta^2-\Delta(\eta),
\]

the exact orthogonal projection onto the centered quadratic statistic is

\[
\Pi_2m_\eta(Z)
=\frac{b_\eta}{2v_\eta^2-\Delta(\eta)}(Z^2-v_\eta).
\tag{16}
\]

Best approximation and (6) prove the genuine beyond-quadratic estimate

\[
\boxed{\int_0^{\eta_*}
\|m_\eta-\Pi_2m_\eta\|_{L^2(Q_\eta^Z)}\,d\eta
\le C_\varepsilon D_0.}
\tag{17}
\]

Also \(\|m_{\mathrm G,\eta}\|_2=b\sqrt{2v^2-\Delta}/(2v^2)\). Its integrated difference from \(b/(\sqrt2v)\) is at most \(D_0/(4\sqrt2e^2)\). Consequently

\[
\boxed{\int_0^{\eta_*}\|m_\eta\|_2\,d\eta
=\frac1{\sqrt2}\log\frac{1+\varepsilon^2}{b_*+\varepsilon^2}
+O_\varepsilon(D_0).}
\tag{18}
\]

The left side is the actual noisy thermal Fisher length. Its positive limiting value through a fixed variance crossover is exhausted by the quadratic variance response.

For the literal crossover normalization \(\theta_N^*:=\theta_N^*(b_*)\), reparameterize by \(s=\theta/\theta_N^*\in[0,1]\). Equations (6) and (17) equivalently give an integrated posterior comparison for

\[
\theta_N^*(E_B-E_{s\theta_N^*}E_B)
\]

with Gaussian quadratic coefficient \(\theta_N^*\mathcal A(s\theta_N^*)/[2(b(s\theta_N^*)+e)^2]\), and the exact quadratic projection has denominator \(2(b+e)^2-\Delta\). The change of variables cancels the clock speed in the integrated norm. This is a statement about the actual crossover-renormalized energy, not only about a specially chosen time coordinate.

All these error bounds are \(L^1(d\eta;L^2)\), or equivalently the corresponding Fisher-length norm after reparameterization. Monotone total variation does not supply a pointwise bound or an \(L^2\) bound in time; narrow thermal-response spikes are not excluded.

## A paid heat-bath projection reduction

The next result identifies a concrete local observable carrying the remaining energy projection. For the actual cooled Gibbs law, let \(E_x\) denote conditional expectation given all spins except \(\sigma_x\), and let \(\mathcal L_\theta=\sum_x(E_x-I)\) be the heat-bath generator on local observables. Put

\[
S_x^B=\sum_{y:\{x,y\}\in F_B}\sigma_y,
\qquad m_x=E_x\sigma_x,
\qquad
\mathcal H_{B,\theta}=\frac{\beta_c}{2}\sum_xS_x^Bm_x.
\tag{19}
\]

The sum is finite and includes all boundary terms. Direct conditioning gives the exact identity

\[
J_\theta:=E_B-\mathcal H_{B,\theta}
=-\tfrac12\mathcal L_\theta E_B,
\qquad E_\theta J_\theta=0.
\tag{20}
\]

For every fixed \(\varepsilon>1\), uniformly in \(N\) and \(0\le\theta\le1/2\),

\[
\boxed{\|E_\theta[J_\theta\mid X+\varepsilon G]\|_2
\le C_\varepsilon b(\theta).}
\tag{21}
\]

This is a bound for the actual noisy projection, stronger than a fixed-degree moment identity. It does not assert that \(J_\theta\) has bounded full variance.

### All-order native estimate

Only sites where \(a_x>0\) contribute to the generator pairing with a function of \(X\). At these sites all six incident edges have cooled coupling \(k=(1-\theta)\beta_c\). Put

\[
S_x=\sum_{y\sim x}\sigma_y,
\quad Y_x=X-a_x\sigma_x,
\quad \psi_x=S_x\operatorname{sech}^2(kS_x),
\quad F_x=E_\theta(\sigma_xX),
\quad \tau=\tanh(\beta_c/2).
\tag{22}
\]

The Dirichlet identity and the two-point conditional law of \(\sigma_x\) give, for \(m\ge1\),

\[
E_\theta[J_\theta X^{2m}]
=\frac{\beta_c}{2}\sum_x
\sum_{j\text{ odd}}\binom{2m}{j}a_x^j
E_\theta[\psi_xY_x^{2m-j}].
\tag{23}
\]

The bounded odd function \(\psi_x\) on six neighboring spins has 32 odd Walsh monomials, each coefficient of absolute value at most six. For any odd neighbor subset \(A\), GKS positivity gives

\[
\sum_{j\text{ odd}}\binom{2m}{j}a_x^j
E_\theta[\sigma_A Y_x^{2m-j}]
\le2ma_xE_\theta[\sigma_A X^{2m-1}].
\tag{24}
\]

Indeed, expand the right side and retain its even powers of \(\sigma_x\). Their coefficient is \(j\binom{2m}{j}\), and every omitted even spin-product expectation is nonnegative. This avoids an exponential loss from bounding the binomial coefficients separately.

Write \(r=|A|\in\{1,3,5\}\). Every Wick pairing of the \(r\) local legs and \(2m-1\) source legs contains a local/source pair. GKS across the nearest-neighbor edge gives \(F_y\le F_x/\tau\) for \(y\sim x\). After choosing one such pair, the remaining local/source pairs cost at most \(\sqrt b\), source/source pairs cost \(b\), and local/local pairs cost one. Therefore

\[
E_\theta[\sigma_A X^{2m-1}]
\le\tau^{-1}r(2m-1)
\gamma_{m+(r-3)/2}F_xb^{m-1}.
\tag{25}
\]

Repeated labels are allowed in the inherited pairing bound. Since \(\sum_xa_xF_x=b\), equations (23)–(25) prove

\[
\boxed{|E_\theta[J_\theta X^{2m}]|
\le K m(2m-1)(2m+1)\gamma_m b^m,
\qquad K=960\beta_c/\tau.}
\tag{26}
\]

The zeroth moment vanishes by (20), and odd moments vanish by spin-flip symmetry.

For \(Z=X+\varepsilon G\), the density numerator of its conditional innovation is \(\nu(z)=E[J_\theta\phi_\varepsilon(z-X)]\). Hermite orthogonality, (10), and (26) give

\[
\begin{aligned}
\|E[J_\theta\mid Z]\|_2^2
&\le e^{1/(2e)}
\sum_{m\ge1}\frac{|E[J_\theta X^{2m}]|^2}{(2m)!\varepsilon^{4m}}\\
&\le K^2e^{1/(2e)}b^2
\sum_{m\ge1}m^2(2m-1)^2(2m+1)^2\varepsilon^{-4m}.
\end{aligned}
\tag{27}
\]

The series converges for \(\varepsilon>1\), proving (21). All variables are bounded at fixed \(N\), which justifies the exact Hermite identity before using its uniform estimate. No correlation inequality has been applied to a noisy posterior law.

Because \(\theta_N^*\to0\), (21) yields, uniformly through the crossover,

\[
\boxed{
\sup_{0\le s\le1}
\left\|
E_{s\theta_N^*}[\theta_N^*(E_B-\mathcal H_{B,s\theta_N^*})\mid Z]
\right\|_2\longrightarrow0.
}
\tag{28}
\]

The two observables have the same mean by (20). Thus (28) is also a centered posterior replacement. It gives no replacement inside a Gibbs exponential and no full-law \(L^2\) approximation of the energy.

### The surviving composite has mixed signs

At a cooled bulk site, \(m_x=\tanh(kS_x)\). Write \(z=\tanh(2k)\) and \(\mathfrak d=(1+z^2)(1+3z^2)\). The exact six-spin expansion is

\[
S_x\tanh(kS_x)
=d_0+d_2\sum_{|A|=2}\sigma_A
+d_4\sum_{|A|=4}\sigma_A+d_6\prod_{y\sim x}\sigma_y,
\]

\[
d_2=\frac{z(1+2z^2)}{\mathfrak d},\qquad
d_4=-\frac{z^3}{\mathfrak d},\qquad
d_6=\frac{3z^5}{\mathfrak d}.
\tag{29}
\]

The constant term disappears on centering. Boundary terms remain in the exact definition (19). In particular, the quartic coefficient is negative, while the quadratic and sextic coefficients are positive. The generator identity has reduced the projection to an explicit signed microscopic composite. It has not identified its rescaled response with a nonzero continuum Wick square or supplied a sign after quadratic regression. Fixed smooth Gaussian moment convergence does not determine these fused local insertions.

## A tightness obstruction after arbitrary observed centering

The finite-energy method also gives more than a variance lower bound. For the same buffered cooling region, there is a constant \(C\) such that

\[
\boxed{\sup_{a\in\mathbb R}
Q_\theta\{E_B\in[a,a+\ell]\}
\le C(1+\ell)N^{-3/2},
\quad \ell\ge0,\quad0\le\theta\le1.}
\tag{30}
\]

To prove it, choose \(cN^3\) dimers strictly inside \(B_N\), with no edges between different dimers, and condition on all other spins. The dimers are conditionally independent. Each contributes to \(E_B/\beta_c\) a variable of the form

\[
\sigma\tau+h\sigma+g\tau,
\qquad h,g\in\{-5,-3,-1,1,3,5\}.
\tag{31}
\]

Every one of the four spin patterns has conditional probability at least a fixed \(p_0>0\), uniformly in the conditioned spins and \(\theta\). The polynomial in (31) is not constant. Choose two of its values with a nonzero gap; the possible gaps belong to a fixed finite set. A positive fraction of the dimers therefore share one gap.

For each such dimer reserve mass \(p_0\) on each chosen pattern. This represents its contribution as a mixture with probability \(2p_0\) of a fair two-point variable with the common gap. Conditional on the mixture choices and all residual variables, their sum contains that gap times a fair binomial variable. With probability at least \(1-e^{-cN^3}\), a positive fraction of the selected dimers are active. The maximum binomial atom is \(O(N^{-3/2})\), and an interval of length \(\ell\) meets at most \(C(1+\ell)\) atoms. This proves (30) conditionally and hence unconditionally.

Now observe any fixed-dimensional vector

\[
Z_N=Y_N+\varepsilon G_d,
\qquad E_\theta Y_N=0,
\qquad \sup_N E_\theta|Y_N|^2<\infty,
\tag{32}
\]

at any sequence of cooled parameters. The noise is fixed and positive; positive-envelope probe vectors are covered by GKS. For a bounded observation set, its Gaussian likelihood is uniformly bounded above, while Jensen gives

\[
p_{Z_N}(z)\ge
\exp\{-E|Y_N|^2/(2\varepsilon^2)\}\phi_{\varepsilon,d}(z).
\tag{33}
\]

Thus, on \(|z|\le K\), the conditional probability of an energy interval of length \(\ell\), with any center depending on \(z\), is at most \(C_K(1+\ell)N^{-3/2}\).

Let \(r_N>0\). If \(r_NN^{3/2}\to\infty\), then, for every fixed \(R<\infty\) and every measurable function \(h_N\),

\[
\boxed{
Q_\theta\{|r_NE_B-h_N(Z_N)|\le R\}\longrightarrow0.
}
\tag{34}
\]

Indeed the interval length before normalization is \(2R/r_N\), so (30)–(33) make its probability tend to zero on every fixed observation ball. The uniform second-moment bound in (32) makes the complement uniformly small as \(K\to\infty\). This proves escape from every bounded interval, not merely divergent second moments.

For \(r_N=\theta_N^*(1/2)\), tightness of the renormalized energy, even after arbitrary observed centering, consequently requires \(\theta_N^*N^{3/2}=O(1)\). On \(A_c>0\), the preceding [native clock lower bound](collective-shape-response.md#native-thermal-scale-at-the-coulomb-endpoint) supplies the necessary window

\[
N^{-2}D_{N,0}^{-1/2}\lesssim\theta_N^*\lesssim N^{-3/2}
\quad\text{if such tightness holds}.
\tag{35}
\]

Its upper bound is a necessary condition, not an established crossover estimate. Likewise, normalizing by \(\mathcal A_N^{-1}\) does not produce a tight energy statistic if \(\mathcal A_N=o(N^{3/2})\), despite giving unit covariance with \(X_N^2\). A bounded noisy posterior in (6) or (28) does not control this unobserved microscopic spread.

## The positive variance budget and its scope

At \(b_*=1/2\), there is a positive crossover energy budget on every \(D_{N,0}\to0\) branch. Ordered raw fourth monotonicity and \(b_*=1/2\) make the original and cooled source laws converge to \(N(0,1)\) and \(N(0,1/2)\), respectively, by the inherited scalar Lee–Yang criterion. Data processing and lower semicontinuity of relative entropy give

\[
\liminf D(Q_{\theta_N^*}\Vert\mu)
\ge\tfrac12(\log2-1/2),
\qquad
\liminf D(\mu\Vert Q_{\theta_N^*})
\ge\tfrac12(1-\log2).
\tag{36}
\]

The reverse bound is already finite-scale: relative-entropy variation with test \(X^2/2\), and \(E_{\theta_N^*}e^{X^2/2}\le\sqrt2\), prove it without a limit.

The exact Gibbs identity for their sum yields

\[
D(Q_{\theta_N^*}\Vert\mu)+D(\mu\Vert Q_{\theta_N^*})
=\theta_N^*(E_0E_B-E_{\theta_N^*}E_B)
=\int_0^1\operatorname{Var}_{s\theta_N^*}(\theta_N^*E_B)\,ds.
\]

\[
\boxed{\liminf_{N\to\infty}
\int_0^1\operatorname{Var}_{s\theta_N^*}(\theta_N^*E_B)\,ds
\ge\frac14.}
\tag{37}
\]

This lower budget is compulsory quadratic source motion. It is neither an upper integrability theorem for the renormalized energy nor a lower bound on the residual in (17).

The new paid-noise identification shows that passing from bare cooling to its true variance crossover does not itself expose a nonzero higher shape response. The exact generator reduction locates that unresolved response in the signed composite (19), (29). The anti-concentration theorem identifies a regime where even subtracting an arbitrary noisy-record estimator cannot produce a tight energy insertion. A useful next input would control the genuinely collective part of that composite, with a normalization and upper integrability estimate that survive the crossover. No such input, contradiction to \(A_c>0\), or original non-Gaussian floor is proved here.
