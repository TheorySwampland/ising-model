# Symmetry improvement of the bundle source response

Research date: 2026-10-08. The exact transverse symmetries of the elementary vector kill every odd joint cumulant. Combining this fact with a quantitative continuity estimate for the third energy response improves its Gaussian source error. The same estimate gives a larger weak-source window for observing the contact-subtracted quadratic form. This note proves the new continuity and Taylor estimate from the already reviewed finite-bundle analytic input and local clock response; no fourth absolute row sum is assumed.

## Common finite reference

Use the bond labels \(A=(i,\alpha)\), \(1\le\alpha\le m\), and raw energies \(E_A\) of [finite-bundle-response.md](../work/finite-bundle-response.md). The physical bonds are distinct translation orbits, but their endpoints may coincide. Write \(h(n)=(1+|n|)^{-1}\) and \(q=\|h\|_2\).

First work in a finite free graph. Suppose one positive reference \(J\) dominates both signed fields \(\kappa,\kappa'\), and every point of their linear interpolation. Suppose also

\[
J_{e_A}\ge\beta_c\quad\text{on every bundle bond},
\qquad
G_J(x_A^u,x_B^v)\le b h(i-j),\quad b\ge1.
\tag{1}
\]

The two signed fields agree off the bundle. Put

\[
\delta=\sup_A|\kappa'_A-\kappa_A|,
\qquad T_\kappa(A,B,C)=\operatorname{cum}_\kappa(E_A,E_B,E_C).
\]

The common reference need not be critically dominated. It is used only on the finite graph. Its positive lower bound on differentiated bundle edges will make the local clock constants uniform.

## Inherited logarithmic tail

The finite-bundle analytic proof applies to every signed field dominated by \(J\). Its covariance along a real unit \(\ell^2\) direction is analytic on a disk of radius

\[
\rho_{m,b}=(8\sqrt m\,qb)^{-1},
\]

bounded there by six, and bounded on the real diameter by
\(a_{AB}=\min\{1,8b^2h(i-j)^2\}\). The proof increases \(J\) by the absolute direction only inside this finite comparison; its scalar propagator estimate uses (1), not a critical upper bound on \(J\).

The [center-Bernstein interpolation](../work/logarithmic-third-response.md#analytic-interpolation-with-one-logarithm) therefore gives

\[
\left(\sum_C|T_\kappa(A,B,C)|^2\right)^{1/2}
\le L_{m,b}\frac{1+\log(1+|i-j|)}{(1+|i-j|)^2},
\quad L_{m,b}=\frac{32b^2\log_2(12)}{\rho_{m,b}}.
\tag{2}
\]

This application uses the same bounded analytic covariance function as the earlier bundle proof; only its one-variable differentiation estimate is strengthened. In particular shared spin endpoints cause no new multiplicity.

Let \(r_0=2^{-1/2}\) and define

\[
\begin{aligned}
C_{\rm tail}(m,b)
&=4\sqrt5\,m^{3/2}L_{m,b}
\left[\frac{1+\log2}{1-r_0}
+\frac{(\log2)r_0}{(1-r_0)^2}\right],\\
C_{\rm sum}(m,b)&=9m^2L_{m,b}+C_{\rm tail}(m,b).
\end{aligned}
\tag{3}
\]

Fix \(A=(i,\alpha)\). On the positional annulus
\(R<\max(|j-i|,|k-i|)\le2R\), \(R\in\mathbb N\), choose either distant label by symmetry. There are at most \(2Rm\) choices of that label and \(5Rm\) choices of the remaining one. Cauchy–Schwarz in the latter label and (2) give the bound
\(4\sqrt5m^{3/2}L_{m,b}R^{-1/2}[1+\log(1+R)]\).
Summing the dyadic annuli yields

\[
\sup_A\sum_{\max(|j-i|,|k-i|)>R}|T_\kappa(A,B,C)|
\le C_{\rm tail}(m,b)R^{-1/2}(1+\log R),
\quad R\ge1,
\tag{4}
\]

and \(\sup_A\sum_{B,C}|T_\kappa(A,B,C)|\le C_{\rm sum}(m,b)\). All type labels are included in these sums. These statements hold at each signed interpolation point with the same constants.

## Absolute continuity of the third tensor

Set

\[
c=\coth\beta_c,
\qquad K_4(b)=8b^2(3+2c+c^2).
\tag{5}
\]

The two-insertion [clock response bound](../work/clock-response-comparison.md#higher-connected-response) applies with the most separated positional pair among four energy labels as its two probes. The two remaining differentiated edges have \(\coth J_e\le c\), by (1). Its distinguished-block constant is at most \(3+2c+c^2\), also for repeated edges. The two crossing propagator products are bounded by \(2b^2h(\operatorname{diam})^2\). Thus

\[
|\operatorname{cum}_\kappa(E_A,E_B,E_C,E_D)|
\le\frac{K_4(b)}{(1+\operatorname{diam}\{i,j,k,l\})^2}.
\tag{6}
\]

The diameter here is that of the longitudinal integer labels, not a physical distance between whole packets. The endpoint envelope in (1) already includes their finite transverse geometry.

For a fixed triple of positional diameter \(d\), summing the majorant over \(D=(l,\zeta)\) gives at most \(3mK_4(b)/(1+d)\). Finite normalized differentiation along the profile interpolation therefore proves

\[
|T_{\kappa'}(A,B,C)-T_\kappa(A,B,C)|
\le\frac{3mK_4(b)\delta}{1+\operatorname{diam}\{i,j,k\}}.
\tag{7}
\]

Inside the radius-\(R\) square around a fixed anchor, the positional reciprocal-diameter sum is at most \(8R+1\). Summing the two type labels supplies a factor \(m^2\). Outside, use the two tails in (4). Hence the stronger absolute tensor estimate, rather than only a difference of signed anchored sums, is

\[
\sup_A\sum_{B,C}|T_{\kappa'}(A,B,C)-T_\kappa(A,B,C)|
\le3m^3K_4(b)\delta(8R+1)
+2C_{\rm tail}(m,b)R^{-1/2}(1+\log R).
\tag{8}
\]

Define

\[
\omega(0)=0,\qquad
\omega(\delta)=\delta^{1/3}[3+\log_+(1/\delta)]^{2/3}\quad(\delta>0),
\]

\[
H_{m,b}=\max\{51m^3K_4(b)+2C_{\rm tail}(m,b),\ 2C_{\rm sum}(m,b)\}.
\tag{9}
\]

The cutoff \(R=\lceil\delta^{-2/3}[3+\log(1/\delta)]^{2/3}\rceil\) for \(0<\delta\le1\) is exactly the one in the reviewed logarithmic row theorem. It bounds the first term by \(51m^3K_4(b)\omega(\delta)\), and the second by \(2C_{\rm tail}(m,b)\omega(\delta)\). For \(\delta>1\), use the two absolute sums. Therefore

\[
\boxed{
\sup_A\sum_{B,C}|T_{\kappa'}(A,B,C)-T_\kappa(A,B,C)|
\le H_{m,b}\omega(\delta).
}
\tag{10}
\]

No fourth derivative of an infinite pressure or absolute sum over all three free fourth-cumulant positions has been introduced.

## Cubic Taylor control of a diffuse score

Return to a critically dominated signed baseline \(\kappa\), and let \(d\) be a real finite bundle array. Use the notation of the bundle theorem:

\[
R_d=\|d\|_2,\qquad\varepsilon=\|d\|_\infty,
\qquad\mathfrak a(d)=\sup_i\sum_{j,\alpha}|d_{j\alpha}|h(i-j),
\qquad
X_d=\sum_Ad_A(E_A-\mu_\kappa E_A).
\]

Let \(B\) be the original critical endpoint constant. For a real parameter \(\lambda\) satisfying

\[
4B\mathfrak a(d)|\lambda|\le\tfrac12,
\tag{11}
\]

the positive finite reference \(J=\beta_c+|\lambda||d|\) on the bundle, and \(\beta_c\) elsewhere, has endpoint propagator at most \(2Bh\), by the weighted scalar comparison. It dominates every signed field on the segment between \(\kappa\) and \(\kappa+\lambda d\), and satisfies the lower bound in (1). Thus (10) applies with \(b=2B\).

Put \(\psi_d(t)=\log\mu_\kappa e^{tX_d}\). For \(t\) between zero and \(\lambda\), contract (10) against the three coefficients. Bound one by \(\varepsilon\), and use \(2|d_Ad_B|\le d_A^2+d_B^2\) on the other two. Symmetry of the tensor allows either squared coefficient to be the anchor. This gives

\[
|\psi_d'''(t)-\psi_d'''(0)|
\le H_{m,2B}\varepsilon R_d^2\omega(|t|\varepsilon).
\tag{12}
\]

The function \(\omega\) is increasing. Integrating (12) against the third-order Taylor kernel proves

\[
\boxed{
\left|\psi_d(\lambda)
-\frac{\lambda^2}2\operatorname{Var}X_d
-\frac{\lambda^3}6\operatorname{cum}_3(X_d)\right|
\le\frac{H_{m,2B}}6\,
\varepsilon R_d^2|\lambda|^3\omega(|\lambda|\varepsilon).
}
\tag{13}
\]

For canonical baselines, first pass finite-support scores from the finite graphs through their bounded local tilts. For a general \(d\in\ell^2\), truncate the coefficients. Their square and sup norms and their potential do not increase. The weighted exponential bound at twice the parameter is uniform on the closed interval (11): its operator radius satisfies \(|\lambda|r\le1/4\). It therefore gives the exponential and polynomial uniform integrability needed to pass the logarithm, variance, and third cumulant. Equation (13) holds for the actual \(\ell^2\) score. This passage does not assert existence of an infinite-volume auxiliary reference \(J\).

## Odd symmetry and the vector application

If the baseline law of \(X_d\) is symmetric, its mean and third cumulant vanish and its logarithmic moment generating function is even. Equation (13) then estimates the quadratic remainder alone. More generally, the same bound applies whenever \(\operatorname{cum}_3(X_d)=0\).

For the fixed elementary vector \(V=(V_x,V_y)\), the exact compensated transverse reflections act by \((V_x,V_y)\mapsto(-V_x,V_y)\) and \((V_x,V_y)\mapsto(V_x,-V_y)\), simultaneously at every longitudinal site. Their composition sends the whole vector process to its negative. Consequently, for any real pair of Schwartz functions \(f=(f_x,f_y)\), every odd moment of

\[
S_a(f)=\sqrt a\sum_k f(ak)\cdot V(k)
\]

is zero. This uses the fixed baseline normalization of the [joint vector theorem](../work/vector-joint-contact.md); no source-dependent observable is substituted.

Its four-energy coefficient array has \(\varepsilon=O_f(\sqrt a)\) and \(R_d^2=O_f(1)\). Its weighted potential tends to zero, so (11) eventually contains every fixed real interval. Combining (13) with the established \(O_f(a)\) variance localization error gives

\[
\boxed{
\sup_{|\lambda|\le\Lambda}
\left|\log\mu_\eta e^{\lambda S_a(f)}
-\frac{\chi_V\lambda^2}2\|f\|_2^2\right|
\le C_{f,\Lambda}\,
a^{2/3}[1+\log(1/a)]^{2/3},
\qquad 0<a\le a_0(f,\Lambda).
}
\tag{14}
\]

The supremum is over real \(\lambda\). This strengthens the previous \(O(\sqrt a)\) logarithmic source error. It is not a fourth-cumulant asymptotic or a rate for arbitrary complex logarithms.

## Weak source after contact subtraction

For a fixed real vector Schwartz profile, define the raw sum
\(F_a(f)=\sum_k f(ak)\cdot V(k)\), and its exact contact defect

\[
Q_a(f)=\chi_V\sum_k|f(ak)|^2-\operatorname{Var}F_a(f).
\tag{15}
\]

The diagonal vector covariance makes this the sum of the two nonnegative scalar contact defects; it is uniformly bounded as \(a\downarrow0\). Let \(t_a\ne0\) be real, with \(t_a\to0\), and assume

\[
|t_a|^{4/3}[1+\log(1/|t_a|)]^{2/3}=o(a).
\tag{16}
\]

The raw source coefficients obey \(\varepsilon=O_f(|t_a|)\) and \(R_d^2=O_f(t_a^2/a)\). The near/far potential estimate gives
\(\mathfrak a(d)=O_f(|t_a|[1+\log(1/a)])\to0\) under (16), so (11) applies at \(\lambda=1\). Equation (13), the odd symmetry, and (15) yield

\[
\boxed{
\frac{\log\mu_\eta e^{t_aF_a(f)}
-\frac{t_a^2\chi_V}{2}\sum_k|f(ak)|^2}{t_a^2}
=-\frac12Q_a(f)+o(1).
}
\tag{17}
\]

For example, every \(|t_a|=a^p\) with fixed \(p>3/4\) satisfies (16). At each fixed mesh the raw source is an absolutely summable coupling change, so this is an actual source partition ratio in the unique Gibbs tilt already constructed, not a formal power series.

Equation (17) transfers any limit of the exact contact-defect quadratic forms to a contact-subtracted weak-source functional. It does not prove that this limit exists along the full mesh family or is nonzero. The remaining spectral scaling question is distinct from the symmetry estimate proved here.

## Review boundary

The established inputs are the finite-bundle endpoint-copy comparison and analytic disk, the center-Bernstein argument, the local clock two-insertion bound, and the exact vector symmetry. The new points are their uniform common-reference combination, the absolute anchored tensor difference, its contracted cubic Taylor estimate, and the two source consequences. The [independent actual-file review](symmetric-bundle-response-review.md) passed equations (1)–(17), including the common-reference inheritance, all type constants, the infinite-score passage, and both source normalizations. A separate source-window check also passed. No numerical scan or previously completed proof is rerun.
