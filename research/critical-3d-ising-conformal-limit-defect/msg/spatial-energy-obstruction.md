# A spatial obstruction for a third energy cumulant

Research date: 2026-10-08. A sum of products of two ordinary energy-covariance envelopes cannot uniformly bound a third connected energy cumulant, even in a ferromagnetic model with one fixed coupling strength. The exact cycle calculation below instead has the decay of a Gaussian triangle with three propagators. It supplies an obstruction and a sharpness check without a finite scan.

## Candidate envelope

For two probe energies \(E_i=\sigma_{x_i}\sigma_{y_i}\), \(E_j=\sigma_{x_j}\sigma_{y_j}\), let the positive-reference coefficient-one envelope be

\[
H_{ij}
=
G(x_i,x_j)G(y_i,y_j)+G(x_i,y_j)G(y_i,x_j).
\tag{1}
\]

The proposed energy-tree expression is

\[
\mathcal T_{\rm energy}
=
H_{12}H_{23}+H_{12}H_{13}+H_{13}H_{23}.
\tag{2}
\]

There is no constant \(C<\infty\), independent of the finite graph, such that

\[
|\operatorname{cum}(E_1,E_2,E_3)|
\le C\,\mathcal T_{\rm energy}
\tag{3}
\]

for all positive zero-field free Ising models. The failure persists when the coupling is fixed in advance. Since the true positive energy covariance is bounded by (1), replacing the \(H_{ij}\) in (2) by those covariances cannot repair (3).

This conclusion specifically concerns the two-propagator energy envelope (1). It is not a claim about every expression that might be called a tree bound.

## Exact cycle formula

Take a cycle of length \(N=3L\), \(L\ge2\), with vertices numbered modulo \(N\). Every edge has the same positive coupling \(J\), and

\[
t=\tanh J\in(0,1).
\]

Choose the three disjoint probe edges

\[
e_1=(0,1),\qquad
e_2=(L,L+1),\qquad
e_3=(2L,2L+1).
\tag{4}
\]

Their six endpoints are distinct. The high-temperature partition function is

\[
Z=2^N\cosh^N J\,(1+t^N).
\]

For three distinct edges, the third energy cumulant is the corresponding mixed derivative of \(\log Z\). With independent edge tangents before specialization, only \(\log(1+\prod_e t_e)\) contributes. Direct differentiation gives

\[
\boxed{
K_L:=
\operatorname{cum}(E_1,E_2,E_3)
=
\frac{t^{3L-3}(1-t^2)^3(1-t^{3L})}
{(1+t^{3L})^3}>0.
}
\tag{5}
\]

For completeness, if \(T=\prod_e t_e\), the mixed derivative with respect to three distinct tangents is

\[
\partial_{t_i}\partial_{t_j}\partial_{t_k}
\log(1+T)
=
\frac{T(1-T)}
{t_it_jt_k(1+T)^3}.
\]

Multiplication by the three factors \(1-t_i^2\) produces (5). No approximation or thermodynamic-limit interchange is used.

The exact spin propagator at cyclic displacement \(d\) is

\[
G_L(d)=\frac{t^d+t^{3L-d}}{1+t^{3L}},
\qquad 0\le d\le3L.
\tag{6}
\]

Cyclic symmetry makes all three quantities (1) equal to

\[
\begin{aligned}
H_L
&=G_L(L)^2+G_L(L-1)G_L(L+1)\\
&=
\frac{t^{2L}
\left[2+2t^{2L}+(2+t^{-2}+t^2)t^L\right]}
{(1+t^{3L})^2}.
\end{aligned}
\tag{7}
\]

Thus \(\mathcal T_{\rm energy}=3H_L^2\), and the ratio in (3) is exactly

\[
\boxed{
\frac{K_L}{3H_L^2}
=
\frac{(1-t^2)^3(1-t^{6L})}
{3t^{L+3}
\left[2+2t^{2L}+(2+t^{-2}+t^2)t^L\right]^2}.
}
\tag{8}
\]

For every fixed \(t\in(0,1)\),

\[
\frac{K_L}{3H_L^2}
\sim
\frac{(1-t^2)^3}{12t^3}\,t^{-L}
\longrightarrow\infty.
\tag{9}
\]

This proves the obstruction, including fixed-coupling and six-distinct-endpoint versions.

## Gaussian triangle scale

For three two-ended energy observables, define the Gaussian triangle sum by choosing, independently at each energy vertex, which endpoint joins the previous and next energy vertices:

\[
\mathcal T_{\triangle}
=
\sum_{\substack{(a_i,b_i)=(x_i,y_i)\ \mathrm{or}\ (y_i,x_i)\\i=1,2,3}}
G(b_1,a_2)G(b_2,a_3)G(b_3,a_1).
\tag{10}
\]

These are the eight distinct connected perfect matchings of the six endpoint slots with no internal energy pair. Each term contains three propagators.

On the cycle (4), counting the choices by the number of swapped endpoint assignments gives

\[
\begin{aligned}
\mathcal T_{\triangle,L}
&=G_L(L-1)^3\\
&\quad+3G_L(L)^2
\left[G_L(L-1)+G_L(L+1)\right]\\
&\quad+G_L(L+1)^3.
\end{aligned}
\tag{11}
\]

For fixed \(t\in(0,1)\), equation (6) now yields

\[
\mathcal T_{\triangle,L}
\sim t^{3L-3}(1+t^2)^3,
\qquad
\frac{K_L}{\mathcal T_{\triangle,L}}
\longrightarrow
\left(\frac{1-t^2}{1+t^2}\right)^3.
\tag{12}
\]

The triangle therefore has exactly the required exponential scale, while the energy tree contains an extra decaying propagator factor. Letting \(t\downarrow0\) after the \(L\to\infty\) limit makes the last ratio approach \(1\). Consequently a graph-uniform Gaussian-triangle theorem must have coefficient at least \(1\). The separately proved positive-clock derivative argument attains that coefficient in the ferromagnetic case; this cycle is a sharpness family for it.

These calculations do not prove an arbitrary-signed Gaussian-triangle theorem. In particular, domination of normalized clock characters cannot simply be differentiated into domination of their covariances.

## Cubic realization and reference distinction

The obstruction can be realized with actual cubic nearest-neighbor edges at a fixed allowed coupling. Take \(L=4m\), so \(N=12m\), and embed the cycle as the boundary of a \(3m\)-by-\(3m\) lattice square in one coordinate plane. Choose the probe edges at the cyclic locations (4). Set all other cubic couplings to zero. Every probe remains a nearest-neighbor bond, the six endpoints remain distinct, and the source separations grow with \(m\).

One may fix \(J=\beta_c\) on the cycle throughout. Thus all couplings satisfy \(0\le\kappa_e\le\beta_c\), and the positive absolute-coupling reference is exactly the same cycle model, with independent spins elsewhere. Equations (5)–(9) apply without alteration.

This refutes a graph-uniform bound with the same-background reference \(G_{|\kappa|}\). It does not refute a bound using the larger propagator \(G_c\) of the fully coupled homogeneous critical cubic lattice: restoring all omitted positive edges changes the right-hand side. The latter question requires its own argument.

The obstruction is already ferromagnetic and does not rely on signed covariance failure, zero-temperature degeneracy, varying coupling strength, or an extensive defect normalization.

## Review

The independent covariance reviewer checked the complete actual file: the third mixed derivative in (5), every coefficient and denominator in (7)–(8), the eight triangle matchings in (11), the fixed-coupling divergence and coefficient-one sharpness, and the cubic realization with its reference distinction. No mathematical correction was required. The complementary [positive spatial theorem](spatial-energy-analytic.md) also passed reciprocal independent review. No numerical scan or finite enumeration was used.
