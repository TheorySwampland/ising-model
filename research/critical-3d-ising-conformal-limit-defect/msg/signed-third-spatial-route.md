# A uniform analytic route to signed row summability

Research date: 2026-10-08. A positive-reference bootstrap supplies a uniform complex neighborhood in every finite square-summable row direction, including at saturated couplings. A finite-difference estimate and cumulant symmetry then prove absolute double summability of the third row-energy response for every critically dominated signed background. The result improves the earlier logarithmic covariance modulus to a Lipschitz bound and gives a third derivative of the actual softened pressure. It does not require or prove the signed Gaussian triangle inequality.

The first version of this route imposed a strict row-coupling margin. The positive-reference bootstrap below removes that restriction; the theorem includes row values equal to either \(\beta_c\) or \(-\beta_c\).

## Statement and constant

Use the disjoint transverse row \(e_j\) and canonical critical states of [line-response continuity](../work/line-response-continuity.md). Set \(E_j=\sigma_{e_j}\), hold all off-row couplings fixed in \([-\beta_c,\beta_c]\), and allow arbitrary row couplings \(k_j\) in the same interval. Write

\[
\mathsf C(k)_{ij}=\operatorname{Cov}_{\mu_k}(E_i,E_j),
\qquad
T_{ijk}(k)=\operatorname{cum}_{\mu_k}(E_i,E_j,E_k).
\]

Define

\[
h(n)=\frac1{1+|n|},\qquad
q=\|h\|_2=\sqrt{\frac{\pi^2}{3}-1},\qquad
B=\max\{1,2K_{\rm IR}\},
\]
\[
\rho=\frac1{8qB},\qquad A_0=8B^2,
\qquad L_* =\frac{48B^2+5}{\rho}.
\tag{1}
\]

Then, uniformly in the signed background and including repeated indices,

\[
\boxed{
\left\|(T_{ijk})_{k\in\mathbb Z}\right\|_2
\le L_*h(i-j)^{8/5}.
}
\tag{2}
\]

Let

\[
C_{\rm tail}=\frac{4\sqrt5 L_*}{1-2^{-1/10}},
\qquad S_*=3\sqrt3 L_*+C_{\rm tail}.
\tag{3}
\]

For each integer \(R\ge1\),

\[
\boxed{
\sup_i\sum_{\max\{|j-i|,|l-i|\}>R}|T_{ijl}|
\le C_{\rm tail}R^{-1/10},
\qquad
\sup_i\sum_{j,l}|T_{ijl}|\le S_*.
}
\tag{4}
\]

In particular, for any two admissible row profiles with the same off-row background,

\[
\boxed{
\|\mathsf C(k')-\mathsf C(k)\|_{\ell^2\to\ell^2}
\le S_*\|k'-k\|_\infty.
}
\tag{5}
\]

No stationarity, sign restriction, interior margin, or square-summability of \(k'-k\) is assumed in (5).

## Positive enhancement of one row

Start in a finite free cubic graph. On every edge take the homogeneous positive reference \(\beta_c\), and add \(s a_l\) to row edge \(e_l\), where \(a_l\ge0\) has finite support and \(\|a\|_2=1\). Denote the resulting positive spin correlation by \(G_s\). For endpoints of row edges \(e_i,e_j\), the initial infrared comparison gives

\[
G_0(x_i,x_j)\le Bh(i-j),
\]

including either endpoint choice and coincident vertices. Let \(M_s\) be the maximum of \(G_s(x_i,x_j)/h(i-j)\) over the finitely many row endpoints present in the graph.

The normalized energy comparison is valid at arbitrary finite coupling strength. Differentiating the positive correlation therefore gives

\[
\frac{d}{ds}G_s(x_i,x_j)
\le2M_s^2\sum_l a_lh(i-l)h(j-l).
\tag{6}
\]

The elementary triangle inequality implies

\[
h(i-l)h(j-l)
\le h(i-j)[h(i-l)+h(j-l)].
\]

Cauchy–Schwarz thus bounds the sum in (6) by \(2q h(i-j)\). The upper Dini derivative of the finite maximum obeys

\[
D^+M_s\le4qM_s^2,\qquad M_0\le B.
\]

Riccati comparison gives

\[
\boxed{
G_s(x_i,x_j)\le\frac{B}{1-4qBs}h(i-j)
\le2Bh(i-j),\qquad 0\le s\le\rho.
}
\tag{7}
\]

This is an entrywise argument for a finite maximum. It invokes neither a matrix differential order nor an infinite strengthened-line Gibbs state.

## Real and complex normalized tilt

Fix any admissible signed baseline, and a finitely supported real \(v\) with \(\|v\|_2=1\). Put \(S_v=\sum_lv_lE_l\). For real \(x\), the absolute couplings of the finite tilt \(k+xv\) are dominated by the positive reference just constructed, with \(a_l=|v_l|\) and \(s=|x|\). Hence (7) and the signed energy comparison imply, for \(|x|\le\rho\),

\[
|\operatorname{Cov}_{k+xv}(E_i,E_j)|
\le A_0h(i-j)^2,
\qquad
\operatorname{Var}_{k+xv}S_v\le A_0q^2.
\tag{8}
\]

The real tilted couplings need not remain in the original critical interval on the selected finite row support. Their positive comparison in (7) is precisely what justifies (8) there. The proof first uses finite graphs; fixed finite local tilts pass through the established free-volume limit. No thermodynamic limit for an infinite supercritical row is needed.

For complex \(z\), define

\[
\langle O\rangle_z
=\frac{\mu_k(Oe^{zS_v})}{\mu_k(e^{zS_v})}.
\tag{9}
\]

The observable \(S_v\) is bounded because its support is finite. Write \(z=x+iy\), and center \(S_v\) in the real tilted law \(\mu_x\). Since \(|e^{iu}-1-iu|\le u^2/2\), equation (8) gives

\[
\left|\mu_xe^{iy(S_v-\mu_xS_v)}\right|
\ge1-\frac{y^2}{2}\operatorname{Var}_{\mu_x}S_v
\ge1-\frac{\rho^2A_0q^2}{2}
=\frac{15}{16}
\quad(|z|\le\rho).
\tag{10}
\]

Thus the exact partition denominator has no zero on the disk. Each normalized expectation of a spin product has modulus at most two there. Consequently

\[
f(z)=\langle E_iE_j\rangle_z
-\langle E_i\rangle_z\langle E_j\rangle_z
\]

is holomorphic and satisfies \(|f(z)|\le6\), while its real values satisfy the stronger spatial bound \(|f(x)|\le A_0h(i-j)^2\). Its derivative is the genuine directional third cumulant,

\[
f'(0)=\sum_lv_lT_{ijl}.
\tag{11}
\]

The denominator in (10) is essential: no unnormalized numerator comparison is substituted for (9).

## Finite difference and duality

Abbreviate \(H=h(i-j)\), and set \(\delta=\rho H^{2/5}/4\). The stencil samples lie in \([-\rho/2,\rho/2]\). Cauchy's estimate on circles of radius \(\rho/2\) gives

\[
\sup_{|x|\le2\delta}|f^{(5)}(x)|
\le6\cdot5!\left(\frac2\rho\right)^5.
\]

Taylor expansion through degree four proves

\[
\left|f'(0)-
\frac{f(-2\delta)-8f(-\delta)+8f(\delta)-f(2\delta)}{12\delta}\right|
\le\frac{\delta^4}{18}\sup|f^{(5)}|.
\tag{12}
\]

The absolute fifth-order remainder weights sum to \(80\delta^5\). The real spatial bound controls the stencil by \(6A_0H^{8/5}/\rho\); the remainder is at most \(5H^{8/5}/\rho\). Therefore

\[
|f'(0)|\le\frac{6A_0+5}{\rho}H^{8/5}=L_*H^{8/5}.
\]

Taking the supremum over all finite \(\ell^2\)-unit directions in (11) proves (2). This duality is uniform over the size and location of the direction's support.

## Symmetric dyadic summation

Fix \(i\). On the annulus

\[
R<\max\{|j-i|,|l-i|\}\le2R,
\qquad R\in\mathbb N,
\]

symmetry in \(j,l\) permits a factor-two bound with \(R<|j-i|\le2R\) and \(|l-i|\le2R\). There are \(2R\) possible far indices \(j\), and at most \(4R+1\) indices \(l\). Applying Cauchy–Schwarz to each row of (2) gives

\[
\sum_{\text{annulus}}|T_{ijl}|
\le4R\sqrt{4R+1}\,L_*(1+R)^{-8/5}
\le4\sqrt5 L_*R^{-1/10}.
\tag{13}
\]

Summing dyadic annuli proves the tail in (4). The central square \(|j-i|,|l-i|\le1\) contributes at most \(3\sqrt3L_*\), again by (2), proving the stated full sum. This uses only cumulant symmetry in addition to the directional estimate; the older diameter-square third-response bound is unnecessary.

## Covariance and pressure consequence

For a finite row difference \(d=k'-k\), the admissible straight path gives

\[
\mathsf C(k')_{ij}-\mathsf C(k)_{ij}
=\int_0^1\sum_l d_lT_{ijl}(k+td)\,dt.
\]

The uniform double sum and the Schur bound prove (5), in fact in the absolute row-sum norm. Infinite-support differences follow by finite truncation, canonical local convergence, and Fatou; the profiles outside the chosen row remain fixed throughout.

For the actual homogeneous softened straight-line family, the rung coefficient is \(-\beta_c+2\beta_ct\), \(0\le t\le1\). Its previously established pressure satisfies \(p''(t)=4\beta_c^2\chi(t)\), with \(\chi(t)=\sum_j\operatorname{Cov}_t(E_0,E_j)\). The uniform double tail in (4) justifies differentiation of this sum, including continuous one-sided endpoint derivatives:

\[
\boxed{
p'''(t)=8\beta_c^3\sum_{j,l\in\mathbb Z}
\operatorname{cum}_t(E_0,E_j,E_l),
\qquad p\in C^3([0,1]).
}
\tag{14}
\]

For example, finite row interpolation gives the difference of \(\chi\); the absolute double tail passes the truncation limit, and local canonical continuity makes the resulting third-cumulant sum continuous in \(t\). The same bounds are uniform in finite transverse width. Together with joint local convergence, they pass the third derivatives of the strip pressures to (14). For actual finite-segment pressures, the third derivative is the normalized triple sum in the finite tilted segment law. Cut off the two relative offsets, remove a fixed boundary layer, use local convergence at the remaining centers, and then remove the cutoff using (4). This is the same finite-segment Cesàro passage as at second order, with a uniform double tail replacing the single covariance tail. It gives uniform third-derivative convergence; the already established lower-derivative limits yield convergence in \(C^3\).

## Scope

This is a uniform signed row theorem, including saturated backgrounds. The positive enhancement in (7) is a finite-direction comparison tool, not an assertion about infinite uniformly strengthened rows. The result supplies no pointwise signed Gaussian triangle, general higher-order spatial cumulant diagram, infinite-line analyticity, or unrestricted three-dimensional sum. It also gives no critical bulk scaling limit or non-Gaussian amplitude lower bound.

The earlier interior-margin restriction is resolved by (7)–(10). The finite complex normalization and the symmetric dyadic tail are both required for the uniform endpoint conclusion.
