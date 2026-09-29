# A field subsequence with radial covariance

Written 2026-09-29. For the exact critical free nearest-neighbor Ising state in [the problem](../input/problem.md), one can select susceptibility-normalized scales whose full covariance limit is nonzero, has no contact term, decays at infinity, and is rotationally invariant. The selection does not assume an exponent, regular variation, uniqueness, or a pure-power normalization. Radiality uses the independently proved [two-power mirror theorem](two-power-mirror.md). This construction alone gives neither higher rotations nor non-Gaussianity. The later [Euclidean tangent theorem](euclidean-tangent-field.md) makes a new scale selection and proves that at least one such field law is Euclidean invariant.

## Statement

Write

\[
G(x)=\langle\sigma_0\sigma_x\rangle_{\beta_c}^{\mathrm f},\qquad
q(n)=G(ne_1),\qquad
\chi_N=\sum_{|x|_\infty\le N}G(x).
\]

There are integers \(N_j\to\infty\) such that the fields

\[
Y_j(f)=\frac{1}{\sqrt{N_j^3\chi_{N_j}}}
\sum_{x\in\mathbb Z^3}\sigma_xf(x/N_j),
\qquad f\in\mathcal S(\mathbb R^3),
\tag{1}
\]

have a subsequence converging in law in strong \(\mathcal S'\), with every mixed Schwartz moment converging along the same subsequence. The covariance of its limit is

\[
\mathbb E[Y(f)Y(g)]
=\iint f(x)g(y)C(y-x)\,dx\,dy,
\tag{2}
\]

where \(C\) is nonnegative, locally Lipschitz away from zero, rotationally invariant, and satisfies

\[
\boxed{
\int_{[-1,1]^3}C(x)\,dx=1,
\qquad
C(x)\le A\begin{cases}
|x|^{-3/2},&0<|x|\le1,\\
|x|^{-1},&|x|\ge1.
\end{cases}
}
\tag{3}
\]

The Euclidean norm is used in the pointwise bound; changing to the maximum norm only changes \(A\). There is no covariance distribution supported at zero. In particular the limiting field is nonzero, its covariance is nonconstant, and its moments cluster under translations by the association argument in [the compactness note](compactness-route.md#clustering-from-covariance-decay).

For every \(r>0\), the normalization also gives the more precise integral bounds

\[
\int_{[-r,r]^3}C(x)\,dx
\le\begin{cases}r^{3/2},&r\le1,\\r^2,&r\ge1.\end{cases}
\tag{4}
\]

These are bounds on a selected tangent profile. Neither exponent in (3) or (4) is asserted to be a critical exponent. The normalization in (1) has not been replaced by a constant times a power of \(N_j\).

## Input

The [susceptibility note](susceptibility-bound.md) proves

\[
cN^{4/3}\le\chi_N\le CN^2,
\qquad
\limsup_{N\to\infty}\frac{\log\chi_N}{\log N}\ge\frac32.
\tag{5}
\]

The second assertion follows from critical bubble divergence and MMS. Indeed, an eventual bound \(\chi_N\le N^\gamma\) with \(\gamma<3/2\) would imply \(G(x)\le C(1+|x|)^{\gamma-3}\), whose square is summable. Thus, for every \(\alpha<3/2\),

\[
\sup_{N\ge1}\frac{\chi_N}{N^\alpha}=\infty.
\tag{6}
\]

Only the unboundedness in (6), rather than divergence along every sequence, will be used. The bubble input is [Duminil-Copin–Panis, Theorem 1.8](https://arxiv.org/html/2404.05700v2), already archived and reviewed in this unit.

The other inputs are nonnegative correlations, MMS, and the unconditional additive gradient estimate from [the two-point note](two-point-regularity.md#additive-gradient-estimate). In particular,

\[
q(m)\le C\frac{\chi_m}{m^3}\quad(m\ge1),
\qquad
|G(x+e_i)-G(x)|\le\frac{C}{|x|_\infty}
q(\lfloor |x|_\infty/4\rfloor)
\tag{7}
\]

outside a fixed neighborhood of zero. The pairing bound and one-test compactness theorem are recorded in [the compactness note](compactness-route.md).

## Selecting both sides of a scale

First fix \(1<\alpha<3/2\) and \(2<\beta<3\). For \(T\ge1\), maximize over integers \(n\ge1\)

\[
M_T(n)=\frac{\chi_n}{n^\alpha+T^{\alpha-\beta}n^\beta}.
\tag{8}
\]

For fixed \(T\), (5) and \(\beta>2\) imply \(M_T(n)\to0\) as \(n\to\infty\), so a maximum exists. Its value tends to infinity as \(T\to\infty\): given \(B\), choose a fixed \(m\) with \(\chi_m/m^\alpha>2B\), using (6), and then take \(T\ge m\). The denominator in (8) at \(m\) is at most \(2m^\alpha\). Consequently every maximizing scale escapes each fixed finite set as \(T\to\infty\).

Let \(N\) be a maximizer and set \(s=(N/T)^{\beta-\alpha}\). Maximality gives, for every integer \(m\ge1\),

\[
\frac{\chi_m}{\chi_N}
\le\frac{(m/N)^\alpha+s(m/N)^\beta}{1+s}
\le\begin{cases}
(m/N)^\alpha,&m\le N,\\
(m/N)^\beta,&m\ge N.
\end{cases}
\tag{9}
\]

The first inequality is exact; no unknown scale-dependent constant appears. The second simply bounds a convex combination by its larger term.

Now choose

\[
\alpha_j\uparrow\frac32,\quad 1<\alpha_0\le\alpha_j<\frac32,
\qquad
\beta_j\downarrow2,\quad 2<\beta_j\le\beta_0<3.
\tag{10}
\]

For each \(j\), choose \(T_j\) sufficiently large that every maximizer of (8), with \((\alpha,\beta)=(\alpha_j,\beta_j)\), exceeds \(j\); denote one by \(N_j\). Existence and escape are applied separately for each fixed pair of exponents. Uniformity of the escape rate in \(j\) is neither assumed nor needed. Equation (9) holds at each \(N_j\).

## Covariance compactness and the origin

At lattice points define

\[
H_j(x/N_j)=\frac{N_j^3}{\chi_{N_j}}G(x),
\qquad
\nu_j=\frac1{\chi_{N_j}}\sum_xG(x)\delta_{x/N_j}.
\tag{11}
\]

Use multilinear interpolation for \(H_j\). The existing gradient argument makes these functions locally equibounded and equi-Lipschitz away from zero, so a subsequence converges locally uniformly there to a nonnegative locally Lipschitz function \(C\).

More explicitly, if \(m=|x|_\infty\ge1\), MMS and (7) give

\[
H_j(x/N_j)\le C\frac{\chi_m/\chi_{N_j}}{(m/N_j)^3}.
\tag{12}
\]

Inserting (9) proves uniform prelimit bounds, away from the lattice cell containing zero, by a constant times

\[
|z|^{\alpha_0-3}+|z|^{\beta_0-3}.
\tag{13}
\]

The constants are uniform in \(j\): all exponents remain in the fixed compact intervals in (10), and the grid-rounding factors are bounded. At each fixed nonzero \(z\), use the sharper exponents \(\alpha_j,\beta_j\) in (12) before taking the limit. This proves the piecewise pointwise bound (3).

The discrete measures handle the origin directly. For \(0<r\le1\), if \(\lfloor rN_j\rfloor\ge1\), then

\[
\nu_j([-r,r]^3)
=\frac{\chi_{\lfloor rN_j\rfloor}}{\chi_{N_j}}
\le r^{\alpha_j}\le r^{\alpha_0}.
\tag{14}
\]

If \(rN_j<1\), the left side is \(1/\chi_{N_j}\), which tends to zero. A bound valid in both cases is \(C(r+N_j^{-1})^{\alpha_0}\); here (9) at \(m=1\) gives \(1/\chi_{N_j}\le C N_j^{-\alpha_0}\). Hence no mass can concentrate at zero. Off zero, local uniform convergence and Riemann sums identify the measure limit with \(C(z)\,dz\). Thus the identification holds as a distribution on all of \(\mathbb R^3\), not just on separated tests.

There is also no ambiguity at the boundary of a fixed cube: on a neighborhood of that boundary, the local uniform bound makes a layer of width \(O(N_j^{-1})\) have mass \(O(N_j^{-1})\). Therefore the exact identity \(\nu_j([-1,1]^3)=1\) passes to the first assertion of (3). Applying the same argument to every fixed \(r>0\), and then passing \(\alpha_j\to3/2\), \(\beta_j\to2\) in (9), proves (4). In particular \(C\) is nonzero.

## Field extraction and symmetry

The variance comparison already proved in [the susceptibility note](susceptibility-bound.md#normalization-consequence) gives, for the fixed positive compact normalization test \(\psi\),

\[
\mathbb E\left[\sum_x\sigma_x\psi(x/N)\right]^2
\asymp N^3\chi_N.
\tag{15}
\]

Thus the fields (1), even before selecting scales, satisfy the common Schwartz variance bound and all pairing moment bounds used in the compactness theorem. They are tight in strong \(\mathcal S'\), and a single further subsequence gives law convergence and convergence of every mixed Schwartz moment. The deterministic normalization ratio between (1) and the fixed-test normalization stays between two positive constants; alternatively the compactness proof applies directly using (15).

For compact smooth tests, write the covariance as

\[
\mathbb E[Y_j(f)Y_j(g)]
=\int\left[N_j^{-3}\sum_xf(x/N_j)g(x/N_j+z)\right]d\nu_j(z).
\tag{16}
\]

On bounded displacement sets the bracket converges uniformly to \(\int f(u)g(u+z)\,du\). Equation (14) controls the possible diagonal contribution. This proves (2) for compact tests. Both sides are continuous on Schwartz space: the left side has the common seminorm bound, and the function bound (3) gives the same continuity for the right side. Density of compact smooth tests therefore proves (2) for all Schwartz tests.

Positive definiteness, translations, cubic symmetry, and coordinate and diagonal reflection positivity pass through this moment convergence. For diagonal mirrors, use the same vertex-cut conditional-square argument as in [the reflection note](reflection-rigidity.md#question-and-mirror); tests supported strictly inside a half-space have their lattice supports on that side for all sufficiently large \(j\). The origin estimate above identifies the entire covariance distribution with the function \(C\), as required by the analytic theorem.

The bound (3) is of the form

\[
|C(x)|\le A\bigl(|x|^{-3/2}+|x|^{-1}\bigr).
\tag{17}
\]

The [two-power mirror theorem](two-power-mirror.md) applies with spectral exponents \(\alpha=3/2\), \(\beta=2\). It supplies a positive analytic spectral density away from zero, with bound \(A'(|k|^{-3/2}+|k|^{-2})\), and forces that density to be radial. Fourier uniqueness makes \(C\) rotationally invariant as a distribution, hence pointwise away from zero by continuity. This completes the construction asserted in (1)–(4).

Finally, (3) makes every covariance between a fixed Schwartz smear and a distant translated smear tend to zero. Association and the uniform moment bounds pass from the Ising approximants. The compactness note's polynomial covariance argument consequently proves clustering of every pair of polynomial Schwartz observables. This does not require rotational invariance of their higher moments.

## Additional scale estimate

The selected scales also obey a sharper absolute susceptibility lower bound. Define

\[
A_M=\sum_{k=0}^{M}(k+2)q(k).
\]

For \(1\le k\le N=N_j\), equations (7) and (9) give

\[
q(k)\le C\chi_N N^{-\alpha_j}k^{\alpha_j-3}.
\]

Since \(\alpha_j\ge\alpha_0>1\), summing \((k+2)q(k)\) yields \(A_N\le C\chi_N/N\), uniformly in \(j\). The \(k=0\) term is absorbed using \(\chi_N\ge\chi_1N^{\alpha_j}\), again from (9). For \(N<k\le4N\), monotonicity and (7) give the same total bound. Also (9) gives \(\chi_{4N}\le4^{\beta_0}\chi_N\). The reflected inequality used in [the susceptibility proof](susceptibility-bound.md#imported-inequality) therefore implies

\[
q(N)\ge\frac{c}{\chi_{4N}+NA_{4N}}
\ge\frac{c'}{\chi_N}.
\]

Combining with \(q(N)\le C\chi_N/N^3\) proves

\[
\boxed{\chi_{N_j}\ge cN_j^{3/2}.}
\tag{18}
\]

This assertion concerns the selected scales only. It does not upgrade the all-scale bound \(\chi_N\ge cN^{4/3}\) to a uniform exponent \(3/2\).

For comparison, [Aizenman–Duminil-Copin, Theorem 5.6](https://arxiv.org/html/1912.07973v4#S5.Thmtheorem6) gives the sliding-scale infrared bound \(\chi_L/L^2\le(C/\beta_c)\chi_\ell/\ell^2\) for \(L\ge\ell\ge1\). Its scope includes dimension three, as is explicit in the [archived source](../input/arxiv/1912.07973v4/source/4D_triviality_June_2021_final.tex). Together with (7), this gives an outer \(C/|x|\) bound for every susceptibility-normalized covariance tangent, even without the selection above. The selection's new work is uniform control toward smaller relative scales, removal of a contact term, and compatibility with a nonzero normalized covariance. The two-sided maximization proves its outer bound independently of this additional source input.

## Scope and review

The theorem constructs a selected nonzero field subsequence with a radial, decaying covariance. It does not itself make arbitrary susceptibility-normalized sequences radial, identify one tangent profile, prove homogeneity of the selected covariance, or establish a constant pure-power field normalization. In particular it supplies no contraction between adjacent scales and no non-Gaussian fourth-cumulant lower limit. Subsequent notes establish [radiality for every normalized covariance tangent](arbitrary-tangent-covariance.md) and [existence of a fully Euclidean-invariant field tangent](euclidean-tangent-field.md). Special conformal covariance remains open.

The two-sided selector was independently derived by three investigators and the research lead. Two reviewers and the research lead then read and passed the complete written selection and field-extraction proof, including the variable-exponent choice, uniform small-scale domination, nonzero cube normalization, contact exclusion, Schwartz covariance identification, reflection positivity, clustering, and the selected-scale susceptibility improvement. The analytic extension is documented and reviewed separately in the linked two-power mirror note.
