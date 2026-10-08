# Spatial three-energy response

Research date: 2026-10-08. Positive clock monotonicity strengthens the existing local response bounds to a spatial bound for three connected energy insertions. In every finite ferromagnetic zero-field Ising model, the absolute third energy cumulant is bounded by the eight Gaussian cycle contractions, with optimal coefficient one. On a straight critically dominated positive row this gives absolute summability in both extra insertion positions and Lipschitz continuity of the energy covariance operator. The arbitrary-signed pointwise Gaussian cycle bound remains unproved; the later [signed row theorem](signed-spatial-third-response.md) proves double summability and the Lipschitz conclusion by a different analytic argument, including saturated frustrated rows.

## Finite theorem

Let \(J\ge0\) be finite couplings on a finite free graph. Write \(G_J(x,y)=\langle\sigma_x\sigma_y\rangle_J\), and fix three energy probes

\[
E_i=\sigma_{x_i}\sigma_{y_i},\qquad i=1,2,3.
\]

The probes need not be interaction edges. Their couplings may be zero, and endpoint labels or entire probes may repeat. Define

\[
\mathcal T_J(E_1,E_2,E_3)
=
\sum_{\substack{(a_i,b_i)=(x_i,y_i)\ \mathrm{or}\ (y_i,x_i)\\i=1,2,3}}
G_J(b_1,a_2)G_J(b_2,a_3)G_J(b_3,a_1).
\tag{1}
\]

The sum has eight labeled terms. These are the perfect matchings of the six endpoint slots which induce a triangle on the three energy probes. Repeated endpoint labels are evaluated literally, with \(G_J(x,x)=1\); multiplicities in the sum are retained.

Then

\[
\boxed{
\left|\operatorname{cum}_J(E_1,E_2,E_3)\right|
\le\mathcal T_J(E_1,E_2,E_3).
}
\tag{2}
\]

The coefficient one is optimal over finite graphs and couplings. There is no partition-ratio loss, positive lower-coupling assumption, or factor depending on the probe separation. Each extra probe position appears in two of the three propagators.

## Clock proof

For the first two probes, put

\[
p_\pm=\delta_{x_1}+\delta_{y_1}
\pm(\delta_{x_2}+\delta_{y_2}),
\qquad
c_\pm=\left\langle\cos(p_\pm\cdot\theta)\right\rangle_J^{\rm clk}.
\]

The established [four-state clock identity](signed-energy-product.md) gives

\[
\operatorname{Cov}_J(E_1,E_2)=c_--c_+,
\qquad
c_-+c_+=
G_J(x_1,x_2)G_J(y_1,y_2)
+G_J(x_1,y_2)G_J(y_1,x_2).
\tag{3}
\]

Let \(D_3\) differentiate the coupling of \(x_3y_3\), adding that pair at zero coupling if necessary. Positive clock covariance implies \(D_3c_-\ge0\) and \(D_3c_+\ge0\). Therefore

\[
\boxed{
\begin{aligned}
|\operatorname{cum}_J(E_1,E_2,E_3)|
&=|D_3c_--D_3c_+|\\
&\le D_3(c_-+c_+)\\
&=D_3\!\left[
G_J(x_1,x_2)G_J(y_1,y_2)
+G_J(x_1,y_2)G_J(y_1,x_2)\right].
\end{aligned}
}
\tag{4}
\]

This intermediate estimate retains an additional cancellation. For every spin pair \(u,v\), the proved energy covariance bound gives

\[
0\le D_3G_J(u,v)
\le
G_J(u,x_3)G_J(v,y_3)
+G_J(u,y_3)G_J(v,x_3).
\tag{5}
\]

Expanding the derivative of the two products in (4), then using (5) for each of its four differentiated factors, gives exactly the eight terms in (1). This proves (2). All derivatives are finite-volume derivatives of normalized expectations. If \(x_3=y_3\), the probe is constant, and its derivative and cumulant vanish; the same bound remains valid.

For finite real energy weight functions, cumulant multilinearity consequently gives

\[
\left|\operatorname{cum}_J
\left(\sum_i a_iE_i,\sum_j b_jE_j,\sum_k c_kE_k\right)\right|
\le
\sum_{i,j,k}|a_i b_j c_k|\,
\mathcal T_J(E_i,E_j,E_k).
\tag{6}
\]

The weights are fixed during differentiation. The inequality passes through local limits for fixed finite probe sets because it involves only finitely many spin moments.

## Positive critical row

Consider the cubic row of disjoint transverse bonds

\[
e_i=\{(0,0,i),(1,0,i)\},\qquad E_i=\sigma_{(0,0,i)}\sigma_{(1,0,i)},
\qquad i\in\mathbb Z.
\]

Let the entire background satisfy \(0\le J_e\le\beta_c\). The canonical state exists by the established [critical uniqueness theorem](thermodynamic-limit.md). Ferromagnetic comparison and the critical infrared bound imply, for any endpoint of \(e_i\) and any endpoint of \(e_j\),

\[
G_J(x_i,x_j)\le B\,k(i-j),
\qquad
k(n)=\frac1{1+|n|},
\qquad
B=\max\{1,2K_{\rm IR}\}.
\tag{7}
\]

The same bound holds on finite free subgraphs, uniformly in their size. Equations (1)–(2) therefore give

\[
\boxed{
|\operatorname{cum}_J(E_i,E_j,E_k)|
\le8B^3\,k(i-j)k(j-k)k(k-i).
}
\tag{8}
\]

Unlike the previously proved fixed local \(\coth\) bound, this kernel is summable in both extra row positions:

\[
\sum_{j,k\in\mathbb Z}k(j)k(k)k(j-k)=\pi^2+1.
\tag{9}
\]

To check the constant, divide the \((j,k)\) lattice into the six closed sectors separated by \(j=0\), \(k=0\), and \(j=k\). Each sector has sum

\[
\begin{aligned}
\sum_{a,b\ge0}\frac1{(a+1)(b+1)(a+b+1)}
&=2\sum_{m\ge1}\frac{H_m}{m(m+1)}\\
&=2\zeta(2).
\end{aligned}
\]

The six nonzero boundary rays are counted twice, contributing excess \(6[\zeta(2)-1]\); the origin has excess five. Subtracting gives (9). Thus

\[
\boxed{
\sup_i\sum_{j,k}
|\operatorname{cum}_J(E_i,E_j,E_k)|
\le C_3,
\qquad C_3=8B^3(\pi^2+1).
}
\tag{10}
\]

This is uniform in every nonnegative critically dominated background; translation invariance of that background is not needed.

## Covariance operator continuity

Let \(J^{(0)},J^{(1)}\) be two such nonnegative backgrounds which agree away from the row, and put

\[
\delta=\sup_i|J^{(1)}_{e_i}-J^{(0)}_{e_i}|.
\]

Their row covariance matrices define bounded operators on \(\ell^2(\mathbb Z)\), by the already proved inverse-square energy covariance bound. They satisfy

\[
\boxed{
\left\|\mathsf C_{J^{(1)}}-\mathsf C_{J^{(0)}}\right\|_{\ell^2\to\ell^2}
\le C_3\delta,
\qquad
\mathsf C_J(i,j)=\operatorname{Cov}_J(E_i,E_j).
}
\tag{11}
\]

First suppose the two fields differ on finitely many row bonds. Interpolate linearly between them; all backgrounds remain nonnegative and at most \(\beta_c\). Normalized differentiation gives

\[
\frac{d}{dt}\mathsf C_{J^{(t)}}(i,j)
=\sum_k
(J^{(1)}_{e_k}-J^{(0)}_{e_k})
\operatorname{cum}_{J^{(t)}}(E_i,E_j,E_k).
\]

Equation (10) bounds every absolute row sum of this derivative by \(C_3\delta\). Symmetry bounds the column sums as well, so the Schur estimate followed by integration proves (11). The derivative formula in the canonical state follows from the finite local tilt; it does not differentiate an infinite partition function.

For infinitely many changed row couplings, truncate the change to finite intervals. Canonical uniqueness identifies every local subsequential limit with the target field \(J^{(1)}\). The finite-change operator bound passes first to quadratic forms of finitely supported vectors, and hence to the bounded operators on \(\ell^2\). This proves (11) without requiring the row difference to be summable.

This result concerns a nonnegative path. It supplies no Lipschitz estimate for the frustrated straight-defect interpolation and does not by itself assert differentiability of an infinite line pressure.

## Optimal scale and excluded tree bound

The exact positive-cycle family in [the obstruction note](../msg/spatial-energy-obstruction.md) shows both optimality of (2) and failure of a stronger-looking energy-tree expression. On a cycle of length \(3L\), with fixed edge tangent \(t\in(0,1)\) and probe edges spaced \(L\) apart,

\[
\operatorname{cum}(E_1,E_2,E_3)
=
\frac{t^{3L-3}(1-t^2)^3(1-t^{3L})}
{(1+t^{3L})^3}.
\tag{12}
\]

As \(L\to\infty\),

\[
\mathcal T_J(E_1,E_2,E_3)
\sim t^{3L-3}(1+t^2)^3,
\qquad
\frac{\operatorname{cum}(E_1,E_2,E_3)}{\mathcal T_J}
\longrightarrow
\left(\frac{1-t^2}{1+t^2}\right)^3.
\tag{13}
\]

Letting \(t\downarrow0\) afterward makes this ratio tend to one, proving optimality of the universal coefficient.

In contrast, if \(H_{ij}\) is the two-propagator covariance envelope in (3), then \(H_{ij}\sim2t^{2L}\) on this family. Consequently

\[
\frac{\operatorname{cum}(E_1,E_2,E_3)}
{H_{12}H_{23}+H_{12}H_{13}+H_{13}H_{23}}
\sim\frac{(1-t^2)^3}{12t^3}\,t^{-L}\longrightarrow\infty.
\tag{14}
\]

No graph-uniform prefactor repairs that proposed energy-tree bound. A cubic square embedding permits fixed \(J=\beta_c\) on the cycle and zero couplings elsewhere. The reference in this counterexample is that same positive cycle, not the larger fully coupled homogeneous \(G_c\); the latter comparison is not disproved.

## Signed scope

At a signed background, the clock identities (3) remain exact, but \(D_3c_\pm\ge0\) is unavailable. Comparing normalized character values cannot be differentiated into a comparison of their derivatives. Indeed, the stronger signed version of the intermediate estimate (4) is false: on a frustrated triangle with coupling signs \((+,+,-)\) and common magnitude tending to infinity, the absolute third edge cumulant tends to \(16/27\), whereas the positive-reference derivative on the right of (4) tends to zero. The exact calculation is retained in [the analytic source note](../msg/spatial-energy-analytic.md).

That example does not refute the Gaussian cycle bound itself, whose reference right-hand side tends to eight. The arbitrary-signed analogue of (2), including the actual frustrated rung path, remains a separate problem. The positive theorem, its row summability, and the energy-tree obstruction make no claim about that extension.

## Review

The finite positive proof and the exact cycle calculation received independent reciprocal actual-file audits, recorded in [the analytic source](../msg/spatial-energy-analytic.md) and [the obstruction source](../msg/spatial-energy-obstruction.md). The canonical statement and its positive-row corollary are reviewed in [the spatial response review](../msg/spatial-energy-response-review.md). No finite scan or external higher-cumulant theorem is used.
