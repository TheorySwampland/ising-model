# Two-point regularity and pointwise convergence

**Later strengthening, 2026-09-29.** The [arbitrary-tangent argument](arbitrary-tangent-covariance.md) now proves radiality of every susceptibility-normalized covariance tangent, and an additive angular error tending to zero on every fixed annulus. A [selected-scale construction](radial-tangent-field.md) gives a nonzero off-origin profile with no contact term. Uniqueness, homogeneous scaling, and the target's full pure-power covariance convergence remain unproved.

Written 2026-09-29. The model is the exact nearest-neighbor critical free state specified in the [problem](../input/problem.md). The main deductions below are an unconditional additive gradient estimate, compactness of susceptibility-normalized covariances away from the origin, and a conditional upgrade of the target's smeared covariance convergence to uniform pointwise asymptotics in every direction. They do not prove the target's covariance convergence.

## Source and scope

Let

\[
G(x)=\langle\sigma_0\sigma_x\rangle_{\beta_c}^{\mathrm f},\qquad
q(n)=G(ne_1),\qquad
\chi_N=\sum_{|x|_\infty\leq N}G(x).
\]

The primary source is Aizenman–Duminil-Copin, [1912.07973v4, §5](https://arxiv.org/html/1912.07973v4#S5), [archived TeX](../input/arxiv/1912.07973v4/source/4D_triviality_June_2021_final.tex). Although the paper's main theorem concerns dimension four, Proposition 5.1, Proposition 5.3, the proof of Proposition 5.9, and Theorem 5.12 have the broader dimension scopes stated there. In particular, their nearest-neighbor Griffiths–Simon assumptions include three-dimensional Ising.

The displayed ratio in Proposition 5.9, equation (5.45), appears reciprocal to the ratio obtained by its proof: converting the proof's additive bound into a relative bound uses \(q(n)/q(dn)\), whereas the display has \(q(dn)/q(n)\). No conclusion here uses that displayed relative formula. The following direct argument uses only the positive spectral representation for finitely supported transverse tests and MMS reflections.

## Additive gradient estimate

For every lattice site with \(n=|x|_\infty\geq2\) and every coordinate direction,

\[
\boxed{
|G(x\pm e_i)-G(x)|\leq\frac{16}{n}q(\lfloor n/4\rfloor).
}
\tag{1}
\]

Here is a derivation including directions tangent to a coordinate hyperplane. Coordinate permutations and sign reflections allow the choice \(x=(n,x_\perp)\), with its first coordinate maximal and positive. Fix \(x_\perp\), and set

\[
v_j=G((j,x_\perp)),\qquad w_j=q(j)+v_j.
\]

The positive spectral representation with transverse test \((\delta_0+\delta_{x_\perp})/\sqrt2\) gives

\[
w_j=\int_0^\infty e^{-js}\,d\mu(s).
\tag{2}
\]

This is equation (5.47) in the source. When \(x_\perp=0\), the same formula is simply twice the axial representation. One may first work at \(\beta<\beta_c\), where Proposition 5.3 applies, and pass the resulting inequalities to \(\beta_c\) by convergence of the free correlations. All subsequent constants are independent of \(\beta\). Thus no limiting spectral-measure construction is needed.

MMS implies both \(v_j\geq v_{j+1}\) and \(q(j)\geq q(j+1)\), together with \(v_j\leq q(j)\). For \(m=\lfloor j/2\rfloor\), the elementary inequality

\[
e^{-js}(1-e^{-s})\leq\frac2j e^{-ms},\qquad j\geq1,
\]

therefore yields

\[
0\leq v_j-v_{j+1}
\leq w_j-w_{j+1}
\leq\frac2j w_m
\leq\frac4j q(m).
\tag{3}
\]

For completeness, put \(k=x_i\) with \(i\neq1\), so \(-n\leq k\leq n\). The allowed diagonal MMS reflection across \(y_1+y_i=n+k\) maps \(x-e_1\) to \(x+e_i\); reflection across \(y_1-y_i=n-k\) maps \(x+e_i\) to \(x+e_1\). The origin and the point being reflected are on the same side in each comparison, because the plane offsets are nonnegative. If an offset is zero, reflection symmetry gives equality. Consequently

\[
G(x-e_1)\geq G(x+e_i)\geq G(x+e_1).
\tag{4}
\]

Reflecting the \(i\)-th coordinate proves the same bracket for \(x-e_i\). This is a sharpening, for the cubic nearest-neighbor lattice, of the source's equation (5.50), whose shifts are \(\pm de_1\). In particular, it includes ties between maximal coordinates and vanishing transverse coordinates.

The value \(G(x)\) also lies in the bracket (4). Applying (3) at \(j=n-1,n\) gives

\[
|G(x\pm e_i)-G(x)|
\leq v_{n-1}-v_{n+1}
\leq\frac8{n-1}q(\lfloor(n-1)/2\rfloor)
\leq\frac{16}{n}q(\lfloor n/4\rfloor),
\]

which proves (1). The dominant-coordinate direction is covered by the same two differences.

## Upgrade from smeared covariance

Assume the target's second-moment convergence and its specified separated-point kernel at an exponent \(\Delta\). Write \(p=2\Delta\). The [exponent obstruction](exponent-obstruction.md) already deduces the global estimate

\[
G(x)\leq C(1+|x|_\infty)^{-p}.
\tag{5}
\]

Combining (1) and (5) gives

\[
|G(x\pm e_i)-G(x)|\leq C'(1+|x|_\infty)^{-p-1}.
\tag{6}
\]

Define \(K_a\) at grid points by

\[
K_a(ax)=c^2a^{-p}G(x),\qquad x\in\mathbb Z^3,
\]

and extend it by multilinear interpolation on grid cubes. For every compact \(K\subset\mathbb R^3\setminus\{0\}\), (5) bounds the values uniformly, and (6) bounds every interpolation derivative uniformly on a neighborhood of \(K\): a lattice jump of order \(a\) is divided by the cell width \(a\). Thus the interpolants are locally equibounded and equi-Lipschitz away from zero.

Arzelà–Ascoli and a diagonal argument give locally uniform convergence along subsequences to a continuous function \(K_*\). For smooth compact tests \(f,g\) with separated supports, every displacement in their covariance lies in a fixed compact set away from zero. Hence along that subsequence,

\[
\begin{aligned}
\mathbb E\Phi_a(f)\Phi_a(g)
&=a^6\sum_{x,y}f(ax)g(ay)K_a(a(y-x))\\
&\longrightarrow\iint f(u)g(v)K_*(v-u)\,du\,dv.
\end{aligned}
\tag{7}
\]

The assumed moment limit makes the same expression converge to the integral with \(|v-u|_2^{-p}\). Taking nonnegative unit-integral bumps about any two distinct points and shrinking their supports therefore identifies \(K_*(z)=|z|_2^{-p}\) for every \(z\neq0\). Every convergent subsequence has this same limit, so compactness proves convergence of the full family:

\[
\boxed{
\sup_{\substack{x\in\mathbb Z^3\\ax\in K}}
\left|c^2a^{-2\Delta}G(x)-|ax|_2^{-2\Delta}\right|
\longrightarrow0
}
\tag{8}
\]

for every punctured compact \(K\). No passage through a diagonal singularity is used in this identification.

In particular, setting \(a=1/|x|_2\) and using the unit sphere in (8) proves the exact asymptotic

\[
\boxed{
G(x)=c^{-2}|x|_2^{-2\Delta}(1+o(1))
\quad\text{as }|x|_2\longrightarrow\infty,
}
\tag{9}
\]

where the error is uniform in direction. Likewise, any lattice sequences with \(ax_a\to u\), \(ay_a\to v\), \(u\neq v\), have the requested rescaled two-point limit. This strengthens the purely axial consequence without assuming rotational regularity of the lattice function in advance. It does not make isotropy unconditional: isotropy entered through the hypothesized smeared limit in (7).

## Compactness without an exponent

There is also an unconditional use of (1). For integers \(N\to\infty\), define at grid points

\[
H_N(x/N)=\frac{N^3}{\chi_N}G(x),
\tag{10}
\]

and again use multilinear interpolation. Fix \(t>0\). A cube of side proportional to \(\min(1,t)N\), centered at the origin and contained in \(\Lambda_N\), contains at least \(c_tN^3\) lattice sites and has \(|y|_1\leq\lfloor tN\rfloor\) after decreasing its proportionality constant. On that cube MMS gives \(G(y)\geq q(\lfloor tN\rfloor)\), so

\[
q(\lfloor tN\rfloor)\leq C_t\frac{\chi_N}{N^3}.
\tag{11}
\]

For \(rN\leq|x|_\infty\leq RN\), (11) and (1) imply respectively

\[
\frac{N^3}{\chi_N}G(x)\leq C_r,\qquad
\frac{N^3}{\chi_N}|G(x\pm e_i)-G(x)|\leq\frac{C_r'}N.
\tag{12}
\]

Thus every sequence of scales has a subsequence whose \(H_N\) converge locally uniformly away from zero to a nonnegative, locally Lipschitz function. The construction requires neither a pure power nor the existence of any critical exponent. Its normalization agrees, up to fixed constants for a fixed test, with the variance normalization in the [susceptibility bound](susceptibility-bound.md#normalization-consequence).

Compactness alone does not prevent an off-origin limit from being zero. A useful unconditional nonzero subsequence comes from [Theorem 5.12](https://arxiv.org/html/1912.07973v4#S5.Thmtheorem12): the exact model has infinitely many regular dyadic scales. The theorem applies for \(d>2\), and the critical correlation length is infinite. Its regular-scale properties include constants \(\kappa>0\), \(C<\infty\) with

\[
\chi_{2N}\geq(1+\kappa)\chi_N,
\qquad
G(y)\leq CG(x)
\quad\text{for }x,y\in\operatorname{Ann}(N/2,4N).
\]

For such a scale and any \(x\) in that annulus,

\[
\kappa\chi_N
\leq\sum_{y\in\Lambda_{2N}\setminus\Lambda_N}G(y)
\leq C|\Lambda_{2N}\setminus\Lambda_N|G(x)
\leq C' N^3G(x).
\tag{13}
\]

Every subsequential limit along regular scales is therefore bounded below by a positive constant on \(1/2<|z|_\infty<4\). This proves the existence of nonzero off-origin tangent covariance profiles without choosing an exponent. It does not establish nonzero off-origin profiles along every sequence of scales, exclude a covariance contact term at zero, or identify one universal profile.

## Remaining distinction

The proved gradient estimate controls local variation at an observation scale through the correlation at a smaller fixed fraction of that scale. It does not imply a scale-independent bound on \(q(N/4)/q(N)\), a limit for scale ratios, or a pure-power amplitude. Susceptibility normalization absorbs precisely that missing scale information in (10). Consequently regularity reduces the two-point identification problem to convergence of averaged covariances and control of their normalization; it does not solve those remaining problems. No convergence of derivatives, higher-point smoothness, non-Gaussianity, or conformal covariance is inferred from (1).

The spectral derivation, diagonal-reflection bracket, all-direction convergence argument, and regular-scale nonzero argument were independently reviewed. Source archive hashes and exact version information are recorded in [metadata](../input/arxiv/1912.07973v4/metadata.json).
