# Overlap revelation and the fourth-defect response

The [positive pin-current extension](overlap-pin-current.md) improves the initial derivative constant to 6, identifies the exact source-color/source-geometry information cancellation, and proves a one-pin four-cluster intersection comparison. Its stronger several-pin extension is now [refuted in general finite graphs](overlap-multipin-obstruction.md); the weaker averaged inverse-bubble estimate remains open. The [replica-overlap channel](replica-overlap-channel.md) proves a positive hidden even-likelihood requirement on the selected Coulomb branch, without establishing a contradiction. The [full Gaussian observation](soft-overlap-response.md) gives a separate continuous response with nonnegative, bubble-controlled initial curvature; its required positive-time stability is also unproved.

Written 2026-10-02. Revealing replica-overlap colors gives an exact decomposition of the negative fourth cumulant into nonnegative conditional responses. At zero pin density, the response is an explicit fourth power of a two-point profile. Its first derivative is bounded below by the response times a local bubble sum. Thus the initial decay has the scale needed for a macroscopic fourth-defect estimate. Extending that derivative control through a fixed interval of rescaled pin densities remains unproved. Along the hypothetical quadratic susceptibility selector, the established Coulomb Gaussian limit instead forces the integrated response on every such interval to vanish.

## Finite-graph setting

First take a finite free graph with nonnegative couplings and zero field. Write \(G(x,y)=\mathbb E\sigma_x\sigma_y\), take an independent replica \(\sigma'\), and set

\[
\rho_x=\sigma_x\sigma'_x,\qquad
T_x=\frac{1+\rho_x}{2},\qquad
a_x=\frac{\sigma_x+\sigma'_x}{2},\qquad
b_x=\frac{\sigma_x-\sigma'_x}{2}.
\tag{1}
\]

For nonnegative deterministic weights \(w_x\), let

\[
M=\sum_xw_x\sigma_x,\qquad
A=\left(\sum_xw_xa_x\right)^2,\qquad
B=\left(\sum_xw_xb_x\right)^2,
\qquad
F_z=\mathbb E[M\sigma_z]=\sum_xw_xG(x,z).
\tag{2}
\]

The [rotated-replica calculation](fk-fourth-defect.md#a-rotated-replica-connection-criterion) gives

\[
\operatorname{Cov}(A,B)=\frac18\kappa_4(M),
\qquad
\operatorname{Cov}(A,T_z)=\frac14F_z^2,
\qquad
\operatorname{Cov}(B,T_z)=-\frac14F_z^2.
\tag{3}
\]

For the second identity, expand the two replicas to obtain \(\mathbb E[A\rho_z]=F_z^2/2\), while \(\mathbb E\rho_z=0\). The sign reverses for \(B\). These formulas include coincident spin labels and probe weights at the pin site.

## Conditional FKG for overlap colors

The law of \(T\) is strictly positive and log-supermodular. Here is a direct finite-graph proof. If \(S=\{x:T_x=1\}\), summing the spins conditional on the colors gives

\[
\mathbb P(T=\mathbf1_S)
\ \propto\ Z_{G[S]}(2\beta)Z_{G[V\setminus S]}(2\beta).
\tag{4}
\]

With couplings included in the interaction, introduce

\[
Z(t)=\sum_{\sigma}\exp\!\left(2\beta\sum_{xy\in E}
J_{xy}t_xt_y\sigma_x\sigma_y\right),\qquad t_x\ge0.
\]

For distinct \(x,y\), the mixed derivative of \(\log Z(t)\) is the sum of \(2\beta J_{xy}\langle\sigma_x\sigma_y\rangle_t\) and the covariance of the two first derivatives of the interaction. Those derivatives are nonnegative linear combinations of even spin monomials. Both contributions are nonnegative by the Griffiths inequalities. Integrating the mixed derivative proves supermodularity. Since

\[
Z(\mathbf1_S)=2^{|V\setminus S|}Z_{G[S]}(2\beta),
\]

the weight in (4) is proportional to \(Z(T)Z(1-T)\). Complementation interchanges meet and join and therefore preserves the lattice inequality. The product is log-supermodular, as claimed. Fixing any set of color coordinates preserves this property and hence the FKG inequality.

Given all colors, the active \(a\)- and \(b\)-spins are independent free Ising systems at coupling \(2\beta\) on their induced color domains. Nonnegative weights and GKS domain monotonicity show that \(\mathbb E[A\mid T]\) is increasing in \(T\), whereas \(\mathbb E[B\mid T]\) is decreasing. Consequently, for every fixed pin set \(S\) and every possible pin pattern,

\[
\operatorname{Cov}(A,B\mid T_S)\le0,
\qquad
\operatorname{Cov}(A,T_z\mid T_S)\ge0,
\qquad
\operatorname{Cov}(B,T_z\mid T_S)\le0
\quad(z\notin S).
\tag{5}
\]

The first statement follows by conditioning again on all colors: the conditional covariance there is zero, and the covariance of the two conditional means is nonpositive by conditional FKG. No monotonicity of the raw squared spin sums is asserted.

## Exact response under random revelation

For \(z\notin S\), define the deterministic, nonnegative quantity

\[
d_z(S)=\mathbb E\!\left[
\frac{\operatorname{Cov}(A,T_z\mid T_S)
[-\operatorname{Cov}(B,T_z\mid T_S)]}
{\operatorname{Var}(T_z\mid T_S)}
\right].
\tag{6}
\]

All finite pin patterns have positive probability, and the conditional variance in the denominator is positive. Set

\[
L(S)=-\operatorname{Cov}\bigl(\mathbb E[A\mid T_S],
\mathbb E[B\mid T_S]\bigr).
\]

Binary regression and total covariance give the exact increment

\[
L(S\cup\{z\})-L(S)=d_z(S).
\tag{7}
\]

Indeed, conditional covariance between the two conditional means after revealing a Bernoulli variable equals the product of their covariances with that variable divided by its variance. Also, (5) gives

\[
0\le L(S)\le-\operatorname{Cov}(A,B)=-\frac18\kappa_4(M).
\tag{8}
\]

The first inequality follows alternatively by summing (7) from \(L(\varnothing)=0\).

Fix a finite set \(D\). For each \(z\in D\), let \(S_s^{(z)}\) be an independent Bernoulli-\(s\) subset of \(D\setminus\{z\}\), independent of the spin replicas, and define

\[
R_D(s)=\sum_{z\in D}\mathbb E_{S_s^{(z)}}d_z(S_s^{(z)}).
\tag{9}
\]

Differentiating the finite Bernoulli-subset polynomial for \(\mathbb E_{S_s\subset D}L(S_s)\) gives \(R_D(s)\). Equations (7)–(8) therefore prove

\[
\boxed{\quad
-\kappa_4(M)\ge8\int_0^tR_D(s)\,ds,
\qquad 0\le t\le1,
\qquad R_D(s)\ge0.
\quad}
\tag{10}
\]

When \(D=V\) and \(t=1\), equality holds because \(A\) and \(B\) are independent given all colors. At the initial density, (3) and \(\operatorname{Var}T_z=1/4\) give

\[
d_z(\varnothing)=\frac14F_z^4,
\qquad
\boxed{R_D(0)=\frac14\sum_{z\in D}F_z^4.}
\tag{11}
\]

This decomposition sums genuine conditional increments. Summing the single-site bound over all sites without the intervening conditioning would not prove (10).

## An exact one-pin formula and an initial derivative bound

For distinct \(u,z\), put

\[
g=G(u,z),\qquad
K_{uz}=\operatorname{Cov}(M^2,\sigma_u\sigma_z).
\tag{12}
\]

Since \(\mathbb E\rho_u\rho_z=g^2\), expansion in the two replicas gives, for \(\varepsilon\in\{-1,1\}\),

\[
\begin{aligned}
\operatorname{Cov}(A,\rho_z\mid\rho_u=\varepsilon)
&=\frac12\left(F_z^2-g^2F_u^2+\varepsilon gK_{uz}\right),\\
-\operatorname{Cov}(B,\rho_z\mid\rho_u=\varepsilon)
&=\frac12\left(F_z^2-g^2F_u^2-\varepsilon gK_{uz}\right),\\
\operatorname{Var}(\rho_z\mid\rho_u=\varepsilon)&=1-g^4.
\end{aligned}
\tag{13}
\]

For example, the even-replica term needed here is
\(\mathbb E[A\rho_u\rho_z]=\tfrac12g\,\mathbb E[M^2\sigma_u\sigma_z]\).
Thus the product in (6) is independent of the revealed sign, and

\[
\boxed{\quad
d_z(\{u\})=
\frac{(F_z^2-g^2F_u^2)^2-g^2K_{uz}^2}
{4(1-g^4)}.
\quad}
\tag{14}
\]

Its nonnegativity also follows from (5). The Griffiths and Lebowitz inequalities, summed with the nonnegative probe weights, imply

\[
0\le K_{uz}\le2F_uF_z.
\tag{15}
\]

GKS also gives \(F_z\ge gF_u\) and \(F_u\ge gF_z\). Hence \(g^2(F_u^4+F_z^4)\le2F_u^2F_z^2\). Subtracting (14) from (11), and using these comparisons and (15), proves the two-sided one-pin loss bound

\[
0\le d_z(\varnothing)-d_z(\{u\})
\le\frac{3g^2F_u^2F_z^2}{2(1-g^4)}.
\tag{16}
\]

For free subgraphs of \(\mathbb Z^3\) at \(\beta_c\), the single-spin conditional mean has absolute value at most
\(q_*=\tanh(6\beta_c)<1\). Hence \(G(u,z)\le q_*\) when \(u\ne z\), uniformly in the free box. Let

\[
\mathcal B_D=\max_{z\in D}\sum_{u\in D}G(u,z)^2.
\]

Differentiation of (9) at zero, followed by (16), the symmetry of \(G\), and \(2F_u^2F_z^2\le F_u^4+F_z^4\), gives the unconditional estimate

\[
\boxed{\quad
0\ge R_D'(0)\ge-C_{\beta_c}\mathcal B_D R_D(0),
\qquad
C_{\beta_c}=\frac{6}{1-q_*^4}.
\quad}
\tag{17}
\]

This is a first derivative at zero. The argument does not prove the same inequality at positive pin density: after previous color pins, the simple replica expansion (13) and the unpinned Griffiths–Lebowitz bound (15) cannot simply be reused with unchanged correlations. Finite-dimensional continuity at zero also gives no interval uniform in the growing observation set.

## Infinite-volume normalization and a sufficient estimate

Return to the prescribed critical free state on \(\mathbb Z^3\). For \(h\in C_c^\infty\), \(h\ge0\), with \(h\ge1\) on \([-2,2]^3\), set

\[
\begin{gathered}
\chi_N=\sum_{|x|_\infty\le N}G(x),\qquad
\gamma_N=(N^3\chi_N)^{-1/2},\qquad
M_N=\gamma_N\sum_xh(x/N)\sigma_x,\\
D_N=[-N,N]^3\cap\mathbb Z^3,\qquad
H_N(z)=\sum_xh(x/N)G(x,z),\qquad
B_N=\sum_{|x|_\infty\le2N}G(x)^2.
\end{gathered}
\tag{18}
\]

For each fixed \(N\), first use a finite free box containing the probe support and \(D_N\), and then exhaust \(\mathbb Z^3\). Every conditional moment in (6) is a finite linear combination of two-replica spin correlations divided by a pin-pattern probability. Finite energy gives a strictly positive lower bound for each fixed pattern, uniformly in the outer box. Thus these quantities, and the finite-subset polynomial (9), have well-defined exhaustion limits. Denote the limiting response by \(R_N(s)\). Equations (10)–(11) and (17) pass to that limit, with \(\mathcal B_{D_N}\le B_N\), giving

\[
\begin{gathered}
-\kappa_4(M_N)\ge8\int_0^tR_N(s)\,ds,\\
R_N(0)=\frac{\gamma_N^4}{4}\sum_{z\in D_N}H_N(z)^4,
\qquad R_N'(0)\ge-C_{\beta_c}B_NR_N(0).
\end{gathered}
\tag{19}
\]

No infinite-graph conditional FK identification is needed. Since \(H_N(z)\ge\chi_N\) on \(D_N\),

\[
R_N(0)\ge c\frac{\chi_N^2}{N^3}.
\tag{20}
\]

A precise sufficient estimate is the following **sparse-pin stability hypothesis**: for some fixed \(0<\alpha\le1\), \(\theta>0\), and all scales under consideration,

\[
R_N(s)\ge\theta R_N(0)
\qquad\left(0\le s\le\frac{\alpha}{B_N}\right).
\tag{21}
\]

Here \(B_N\ge1\), so the displayed interval lies in \([0,1]\). The exact consequence is

\[
\boxed{\quad
-\kappa_4(M_N)
\ge\frac{2\alpha\theta\gamma_N^4}{B_N}
\sum_{z\in D_N}H_N(z)^4
\ge c\alpha\theta\frac{\chi_N^2}{N^3B_N}.
\quad}
\tag{22}
\]

A corresponding lower bound on the integral of \(R_N\), rather than pointwise stability, would suffice as well. Equation (17) verifies the required scale only for the initial slope; it does not establish (21).

## The actual quadratic selector and a collapse constraint

The [quadratic selector](euclidean-tangent-field.md#the-quadratic-upper-growth-branch) under the hypothesis
\(\limsup\log\chi_N/\log N=2\) has an inner envelope with exponents increasing to two and a fixed outer exponent \(\beta>2\). Fix \(a\in(3/2,2)\). At all sufficiently large selected scales,

\[
\frac{\chi_r}{\chi_N}\le(r/N)^a\quad(1\le r\le N),
\qquad
\chi_{2N}\le2^\beta\chi_N,
\qquad
\chi_N\ge\chi_1N^a.
\tag{23}
\]

This does not assert \(\chi_N\asymp N^2\). MMS and (23) give, on an inner shell of radius \(r\),

\[
G(x)\le C\chi_NN^{-a}r^{a-3}.
\]

Since \(2a-4>-1\), summing squared correlations on shells yields

\[
\sum_{1\le|x|_\infty\le N}G(x)^2
\le C_a\chi_N^2N^{-2a}\sum_{r=1}^Nr^{2a-4}
\le C_a\frac{\chi_N^2}{N^3}.
\tag{24}
\]

The shells between \(N\) and \(2N\) satisfy the same bound by the outer doubling estimate and MMS. The diagonal term is absorbed using the last inequality in (23). Conversely, Cauchy–Schwarz on the radius-\(N\) cube gives \(B_N\ge\chi_N^2/(2N+1)^3\). Therefore on the actual selector,

\[
\boxed{\quad
c\frac{\chi_N^2}{N^3}\le B_N
\le C_a\frac{\chi_N^2}{N^3},
\qquad B_N\longrightarrow\infty.
\quad}
\tag{25}
\]

Thus (21) would produce a fixed positive fourth defect along that selector. But the established selector theorem gives a Coulomb Gaussian tangent, with moment convergence, so \(-\kappa_4(M_N)\to0\) after the prescribed extraction. Combining (19), (20), and (25) gives the following necessary behavior, for every fixed \(0<\alpha\le1\):

\[
\boxed{\quad
\int_0^\alpha
\frac{R_N(t/B_N)}{R_N(0)}\,dt
\longrightarrow0.
\quad}
\tag{26}
\]

The integrand is nonnegative, equals one at zero, and has derivative there bounded below by \(-C_{\beta_c}\) in the rescaled variable. There is no contradiction from the first derivative alone. More precisely, put \(r_N(t)=R_N(t/B_N)/R_N(0)\). Since these are polynomials, (26) forces

\[
\boxed{\quad
\min_{0\le t\le\alpha}r_N''(t)\longrightarrow-\infty
\qquad\text{for every fixed }0<\alpha\le1.
\quad}
\tag{27}
\]

Otherwise some subsequence would have \(r_N''\ge-K\) on one such interval. Taylor's formula and (17) would give \(r_N(t)\ge1-C_{\beta_c}t-Kt^2/2\), bounded below by \(1/2\) on a fixed initial interval, contradicting (26). Thus a uniform lower bound on the rescaled second derivative would already exclude the quadratic branch. Neither that bound nor a uniform continuation of the initial-slope control is proved here.

## Scope and review

The exact color law, conditional FKG, revelation decomposition, one-pin formula, initial derivative bound, and selector bubble comparison are unconditional finite-model deductions or consequences of previously established selector hypotheses. The interval stability estimate (21) is an explicit missing premise. This note supplies neither a positive macroscopic fourth defect nor an exclusion of the quadratic branch for the prescribed critical model.

Two independent complete written reviews passed all 27 equations, including conditional FKG, the regression normalization, both sides of the one-pin loss bound, the derivative constant, fixed-scale free-box exhaustion, the actual selector envelope, and the response and curvature collapse constraints. Separate derivation checks of the color law, revelation identity, and one-pin expansion also passed. All reviews retained interval stability as an unproved premise.
