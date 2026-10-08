# Weighted row response and diffuse Laplace limit

Research date: 2026-10-08. This note strengthens the [signed row theorem](../work/signed-spatial-third-response.md) by using a weighted row potential in its finite positive comparison. It proves quantitative real Laplace asymptotics for every diffuse square-summable row score, including directions pointing out of the critically dominated coupling interval. It also gives a moderate-deviation principle and, when the exact exponential density represents an admissible change of state, convergence of every real likelihood-ratio power.

The new step is a reference-inheritance observation and a sharper scalar comparison parameter. The previously audited complex differentiation and dyadic argument are accepted inputs. No infinite enhanced-line Gibbs state is constructed.

## Weighted reference

Use the row, endpoint labels, and constants

\[
h(n)=(1+|n|)^{-1},\qquad
q=\|h\|_2,\qquad B=\max\{1,2K_{\rm IR}\}
\tag{1}
\]

from the signed row theorem. For a real row sequence \(d\in\ell^2(\mathbb Z)\), define

\[
R=\|d\|_2,\qquad \varepsilon=\|d\|_\infty,\qquad
a(d)=\sup_i\sum_l |d_l|h(i-l).
\tag{2}
\]

Then \(\varepsilon\le a(d)\le qR\). For every integer \(L\ge1\), separating the near and far terms and applying Cauchy–Schwarz gives

\[
a(d)\le
\varepsilon[1+2\log(L+1)]
+\frac{\sqrt2R}{\sqrt{L+1}}.
\tag{3}
\]

Indeed, the near harmonic sum is at most \(1+2\log(L+1)\), and
\(2\sum_{n>L}(1+n)^{-2}\le2/(L+1)\).
When \(R>0\), choose \(L=\lceil(R/\varepsilon)^2\rceil\). Since \(R/\varepsilon\ge1\),

\[
\boxed{a(d)\le5\varepsilon[1+\log(R/\varepsilon)].}
\tag{4}
\]

The zero sequence is handled separately. In particular, \(a(d_N)\to0\) whenever \(\sup_N\|d_N\|_2<\infty\) and \(\|d_N\|_\infty\to0\).

Initially work on a finite free cubic graph and with a finite row vector. Let \(J_s\) have coupling \(\beta_c+s|d_i|\) on the selected row and \(\beta_c\) elsewhere. Write

\[
M(s)=\max_{i,j,\alpha,\gamma}
\frac{G_{J_s}(x_i^\alpha,x_j^\gamma)}{h(i-j)}.
\]

The kernel inequality from the signed row proof implies

\[
\sum_l|d_l|h(i-l)h(j-l)
\le h(i-j)\sum_l|d_l|[h(i-l)+h(j-l)]
\le2a(d)h(i-j).
\tag{5}
\]

The positive energy-covariance comparison therefore gives
\(M(s)\le B+4a(d)\int_0^sM(u)^2\,du\).
As in the original finite-maximum argument, scalar comparison yields

\[
\boxed{
G_{J_s}(x_i^\alpha,x_j^\gamma)
\le\frac{B}{1-4Ba(d)s}\,h(i-j),
\qquad 4Ba(d)s<1.
}
\tag{6}
\]

Every reference here is finite. The conclusion uses entrywise covariance comparison and a scalar maximum; there is no Loewner-order inference.

## Inherited third-cumulant estimate

The finite signed row proof has the following useful input form. Suppose a finite signed field \(\xi\) is dominated by a nonnegative field \(J\), and the latter satisfies

\[
G_J(x_i^\alpha,x_j^\gamma)\le b h(i-j),\qquad b\ge1.
\tag{7}
\]

Neither \(J\) nor \(\xi\) needs to be critically dominated. Then

\[
\sup_i\sum_{j,k}
|\operatorname{cum}_{\xi}(E_i,E_j,E_k)|
\le C_3(b),
\tag{8}
\]

where the established explicit constant is

\[
\rho_b=(8qb)^{-1},\qquad
L_b=\frac{13}{\rho_b}(8b^2)^{4/5},\qquad
C_3(b)=L_b\left(9+\frac{4\sqrt5}{1-2^{-1/10}}\right).
\tag{9}
\]

To check inheritance, start the existing outward-reference argument at \(J\), replacing its initial bound \(Bh\) by (7). For every unit \(\ell^2\) row direction \(v\), the reference \(J+s|v|\) has endpoint bound \(2bh\) for \(s\le\rho_b\). The signed comparison consequently gives covariance bound \(\min\{1,8b^2h(i-j)^2\}\) and score variance at most \(8b^2q^2\). These are exactly the inputs of the existing zero-free disk, centered differentiation formula, and symmetric dyadic sum. Their constants are (9). The rest of that proof has no use for homogeneity, criticality, or an upper bound on individual couplings. Repeated row positions remain included.

Now let the baseline satisfy \(|\kappa_e|\le\beta_c\). For \(|t|\le\Lambda\), the auxiliary signed field \(\kappa+td\) is dominated by \(J_\Lambda\). If

\[
4Ba(d)\Lambda\le\tfrac12,
\tag{10}
\]

then (6) gives (7) with \(b=2B\). Thus (8) holds along the entire real interval \([-\Lambda,\Lambda]\), uniformly in the box and support. Set \(K_3=C_3(2B)\).

## Real Laplace expansion

In the finite model let

\[
X_d=\sum_i d_i(E_i-\langle E_i\rangle_\kappa),\qquad
\psi_d(t)=\log\langle e^{tX_d}\rangle_\kappa,\qquad
V_d=\operatorname{Var}_\kappa(X_d).
\tag{11}
\]

Normalized differentiation and (8) give

\[
\begin{aligned}
|\psi_d'''(t)|
&\le\sum_{i,j,k}|d_i d_j d_k|\,
|\operatorname{cum}_{\kappa+td}(E_i,E_j,E_k)|\\
&\le\frac{\varepsilon}{2}
\sum_{i,j,k}(d_i^2+d_j^2)
|\operatorname{cum}_{\kappa+td}(E_i,E_j,E_k)|\\
&\le K_3\varepsilon R^2.
\end{aligned}
\tag{12}
\]

The last equality of the two contributions uses cumulant symmetry. Since \(\psi_d(0)=\psi_d'(0)=0\) and \(\psi_d''(0)=V_d\), integration proves, whenever \(4Ba(d)|t|\le1/2\),

\[
\boxed{
\left|\psi_d(t)-\frac{t^2V_d}{2}\right|
\le\frac{K_3}{6}|t|^3\varepsilon R^2.
}
\tag{13}
\]

The corresponding derivative bounds are

\[
|\psi_d'(t)-tV_d|\le\tfrac12K_3t^2\varepsilon R^2,
\qquad
|\psi_d''(t)-V_d|\le K_3|t|\varepsilon R^2.
\tag{14}
\]

Both signs of \(t\) and arbitrary signs of \(d\) are allowed. The tilted couplings need not remain in the critically dominated interval. These estimates are uniform already at finite transverse width.

## Canonical score and integrability

First pass a fixed finite score through the canonical free-volume limit. Its exponential and each differentiated numerator are bounded local functions, so (12)–(14) pass directly. The real tilted law at this stage is simply a finite local reweighting of the canonical baseline; no uniqueness claim for enhanced couplings is needed.

For an infinite \(d\in\ell^2\), use finite truncations \(d^{(m)}\). The accepted row covariance estimate gives \(X_{d^{(m)}}\to X_d\) in \(L^2\), and hence \(V_{d^{(m)}}\to V_d\). The truncations have weighted potential at most \(a(d)\), sup norm at most \(\varepsilon\), and norm at most \(R\).

For a fixed nonzero \(t\) satisfying a strict version of (10), apply (13) at a slightly larger parameter with the same sign. The variances are uniformly bounded by the existing row covariance constant times \(R^2\). This gives an \(L^p\) bound on \(e^{tX_{d^{(m)}}}\) for some \(p>1\), proving uniform integrability and passage of the Laplace transform.

The endpoint \(4Ba(d)|t|=1/2\) is also allowed. Choose a larger parameter \(\Lambda>|t|\) with \(4Ba(d)\Lambda\le3/4\); (6) then gives initial constant \(4B\), and the inherited estimate with \(C_3(4B)\) supplies uniform integrability at \(t\). This larger constant is used only to justify the passage. The desired estimates (12)–(14) retain \(K_3=C_3(2B)\).

An exponential margin also makes the differentiated expressions uniformly integrable: polynomial factors \(|X|^j\) can be absorbed into exponentials at nearby larger and smaller real parameters. Consequently \(\psi_d\) has the derivatives in (12)–(14), with the displayed estimates, throughout the stated closed interval. The same reasoning gives a real analytic Laplace transform on the larger open interval \(4Ba(d)|t|<1\), using \(b=B/(1-4Ba(d)\Lambda)\) on each compact subinterval. This is analyticity for one square-summable score, not analyticity of an extensive line pressure.

## Arbitrary diffuse Gaussian limit

Let \(\kappa_N\) be any sequence of critically dominated signed baselines, and let \(d_N\in\ell^2\) satisfy

\[
\sup_N\|d_N\|_2<\infty,\qquad
\|d_N\|_\infty\longrightarrow0,\qquad
V_N:=\operatorname{Var}_{\kappa_N}(X_{d_N})\longrightarrow v\ge0.
\tag{15}
\]

By (4), every fixed compact real parameter interval eventually satisfies (10). Equations (13)–(14) imply locally uniformly in \(t\in\mathbb R\),

\[
\log\langle e^{tX_{d_N}}\rangle_{\kappa_N}
\longrightarrow\frac{vt^2}{2}.
\tag{16}
\]

The scores therefore converge in law to \(N(0,v)\). For completeness, their uniformly bounded variances give tightness, and the exponential bound at slightly larger positive and negative parameters makes each real Laplace transform uniformly integrable along a weakly convergent subsequence. Equation (16) identifies every such limit by its Laplace transform. The same exponential margin gives convergence of every polynomial score moment.

There is no assumption that \(\kappa_N+d_N\), or any chosen nonzero real multiple of that perturbation, is admissible. Baselines with mixed saturated signs are included. This removes the inward-direction qualification from the previous score Gaussian argument.

If an admissible alternative has the already constructed density
\(W_N=\exp[X_{d_N}-\psi_{d_N}(1)]\), then for every fixed real \(p\),

\[
\boxed{
\langle W_N^p\rangle_{\kappa_N}
\longrightarrow\exp\!\left(\frac{p(p-1)v}{2}\right).
}
\tag{17}
\]

Indeed, its logarithm is \(\psi_{d_N}(p)-p\psi_{d_N}(1)\). Under the alternative law the corresponding power has limit \(\exp[p(p+1)v/2]\), by the density identity. These are statements about the complete Gibbs laws; they supply no new projected-slab or Perron overlap estimate.

## Moderate deviation

Assume (15) with \(v>0\), and choose \(q_N\to\infty\) such that

\[
q_N a(d_N)\longrightarrow0.
\tag{18}
\]

Then \(Y_N=X_{d_N}/q_N\) satisfies the large-deviation upper and lower bounds with speed \(q_N^2\) and rate

\[
\boxed{I(x)=\frac{x^2}{2v}.}
\tag{19}
\]

To prove this directly, note that \(q_N\varepsilon_N\le q_Na(d_N)\to0\). For every fixed real \(t\), (13) yields

\[
q_N^{-2}\psi_{d_N}(tq_N)\longrightarrow\tfrac12vt^2.
\tag{20}
\]

Chernoff's inequality gives exponential tightness and, by a finite cover of each compact set, the upper bound for every closed set.

For the lower bound near a prescribed \(x\), put \(t=x/v\) and tilt the baseline probability law by
\(\exp[tq_NX_{d_N}-\psi_{d_N}(tq_N)]\). This tilt exists by the preceding integrability result. Equations (14) give, under that law,

\[
\mathbb E_tY_N
=q_N^{-1}\psi_{d_N}'(tq_N)\longrightarrow x,
\qquad
\operatorname{Var}_t(Y_N)
=q_N^{-2}\psi_{d_N}''(tq_N)\longrightarrow0.
\tag{21}
\]

Thus its probability of \((x-\delta,x+\delta)\) tends to one. If \(A_\delta=\{Y_N\in(x-\delta,x+\delta)\}\), changing back to the baseline law gives the explicit lower bound

\[
\mathbb P(A_\delta)
\ge e^{-tq_N^2x-|t|\delta q_N^2+\psi_{d_N}(tq_N)}
\mathbb P_t(A_\delta).
\]

Taking logarithms, dividing by \(q_N^2\), then letting \(\delta\downarrow0\) proves the lower bound \(-x^2/(2v)\). Taking the best \(x\) in an open set completes the claim. This is a score-level statement; the auxiliary tilt is a probability reweighting, with no assertion that its coupling field has a canonical enhanced Gibbs state.

A sufficient explicit condition for (18) is
\(q_N\varepsilon_N[1+\log(R_N/\varepsilon_N)]\to0\), by (4). The actual weighted potential can give a larger allowable range.

## Scope

The weighted comparison supplies quantitative all-real Laplace asymptotics, all fixed real likelihood powers when a density represents the chosen alternative, and the stated moderate deviations. It does not prove a fourth pressure derivative, a uniform analytic neighborhood for a constant infinite-row coupling change, the pointwise signed Gaussian triangle, a slab entropy improvement, or a continuum defect or bulk theorem.

The [independent actual-file review](weighted-row-analytic-response-review.md) passes the complete source, including the inherited constants, closed endpoint, infinite-score passage, likelihood powers, and moderate deviations.
