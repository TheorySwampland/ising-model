# Two-hub cancellation obstruction

Research date: 2026-10-08. This exact finite-tree calculation limits proposed estimates of the partition mass \(H_{zw}\) in [two-hub switching](two-hub-switching.md). It has six distinct marked vertices, with the source set disjoint from the two hubs. It does not disprove an estimate restricted to the homogeneous critical cubic model.

## Tree calculation

Take the five edges

\[
a-w,\qquad w-b,\qquad b-z,\qquad z-c,\qquad b-d,
\]

with respective hyperbolic tangents \(\alpha,u,v,\gamma,\delta\in(0,1)\). Set

\[
L=\alpha\gamma\delta,\qquad P=Luv,\qquad C=(a,b,c,d).
\]

On a zero-field tree, the bond variables \(\eta_{xy}=\sigma_x\sigma_y\) are independent, with means \(\tanh J_{xy}\). Hence \(G_{zw}=uv\), \(G_C=P\), and every product \(G_{ij}G_{k\ell}\) from a pairing of \(C\) equals \(P\). Therefore

\[
g=uv,\qquad Q_C=2P.
\tag{1}
\]

Every edge has odd parity in the current with sources \(C\). In the \((C,\varnothing)\) ensemble all six marks consequently belong to one component for every current pair. The actual partition masses are exactly

\[
T_{zw}=P,\qquad H_{zw}=D_{zw}=0.
\tag{2}
\]

The source coordinates and hubs are all distinct. In particular, this vanishing of \(H\) is not caused by a coincident source and hub.

To calculate \(F_{ij}=\operatorname{Cov}(\sigma_i\sigma_j,\sigma_z\sigma_w)\), cancel the common edges in the two bond products. This gives

| Source pair | Covariance |
| --- | --- |
| \(ab\) | \(\alpha v(1-u^2)\) |
| \(cd\) | \(\gamma\delta u(1-v^2)\) |
| \(ad\) | \(\alpha\delta v(1-u^2)\) |
| \(bc\) | \(\gamma u(1-v^2)\) |
| \(ac\) | \(\alpha\gamma(1-u^2v^2)\) |
| \(bd\) | \(0\) |

Thus

\[
\boxed{
\sum_{ij\mid k\ell}F_{ij}F_{k\ell}
=2P(1-u^2)(1-v^2)>0=2H_{zw}.
}
\tag{3}
\]

For example, taking every edge tangent equal to \(1/2\) gives \(T=1/32\), \(Q_C=1/16\), and \(\sum FF=9/256\). The table and (2) are direct tree identities, independent of the two-hub partition formula.

## Bond response

Let \(\partial_{J_{zw}}\) denote addition of a coupling between the two hubs, as in the two-hub note. The edge is absent in the tree at the evaluation point. Differentiate

\[
Q_C=\sum_{ij\mid k\ell}G_{ij}G_{k\ell}-G_C,
\qquad
\partial_{J_{zw}}G_A=G_{Azw}-gG_A.
\]

The table, \(G_{Czw}=L\), and the tree two-point functions give

\[
\partial_{J_{zw}}Q_C=2L(u^2+v^2-2u^2v^2),
\]

\[
g^2Q_C+g\partial_{J_{zw}}Q_C
=2P(u^2+v^2-u^2v^2).
\tag{4}
\]

Equations (3) and (4) add to \(2P=2T\), as required by the exact partition identity. They show that retaining the bond response does not make the \(FF\) term universally disposable. Indeed, with \(u=v=\varepsilon\),

\[
\frac{2T}{g^2Q_C+g\partial_{J_{zw}}Q_C}
=\frac1{2\varepsilon^2-\varepsilon^4}\longrightarrow\infty.
\tag{5}
\]

There is consequently no finite universal constant \(K\) such that

\[
2T_{zw}\le K\bigl(g^2Q_C+g\partial_{J_{zw}}Q_C\bigr)
\]

for all finite zero-field Ising ferromagnets. There is also no universal positive constant \(c\) such that \(H_{zw}\ge c\sum FF\).

## Shifted deficit

For the shifted sum already appearing in the two-hub note, put

\[
S_{zw}=\sum_{i\in C}\left[G_{iz}Q_{C\setminus i,w}+G_{iw}Q_{C\setminus i,z}\right].
\]

Direct four-point tree moments give

\[
S_{zw}=2L(u^2+v^2+6u^2v^2),
\qquad U_6(C,z,w)=16Lu^2v^2.
\tag{6}
\]

These also verify \(\partial_{J_{zw}}Q_C=S_{zw}-U_6\) independently. If \(R_{zw}=\sum FF-2H_{zw}\), then setting \(u=v=\varepsilon\) yields

\[
\frac{R_{zw}}{S_{zw}}
=\frac{(1-\varepsilon^2)^2}{2+6\varepsilon^2}
\longrightarrow\frac12,
\qquad g=\varepsilon^2.
\tag{7}
\]

Thus a universal estimate \(R_{zw}\le K g^\theta S_{zw}\) fails for every \(\theta>0\) and every finite \(K\). A bound without a positive power of \(g\) is not disproved by this example, but its coefficient would have to be at least \(1/2\). Such a bound is not proved here, and removing the factor \(g\) from the shifted-deficit budget would worsen its presently available critical scale estimate.

## Replica interpretation

For independent replicas \(\sigma,\tau\), let \(s=(\sigma+\tau)/2\), \(d=(\sigma-\tau)/2\), and let \(A=\{x:s_x\ne0\}\) be the allocation set. Conditional on \(A\), the two colors are independent ferromagnets at couplings \(2J\) on their induced subgraphs. Define

\[
p_{xy}(A)=\mathbf1_{\{x,y\in A\}}G^{A,2J}_{xy}.
\]

The exact covariance expansion is

\[
\begin{aligned}
F_{ij}=2\mathbb E_A\bigl[
&p_{iz}(A)p_{jw}(A^c)+p_{iw}(A)p_{jz}(A^c)\\
&+p_{jz}(A)p_{iw}(A^c)+p_{jw}(A)p_{iz}(A^c)\bigr].
\end{aligned}
\tag{8}
\]

Each summand is nonnegative. The products \(F_{ij}F_{k\ell}\), however, use independent allocation draws. They cannot in general be replaced by the product of their channels in a single draw. In this tree, the nonzero \(F_{ab}\) channel with \(w\in A\), \(z\in A^c\) requires \(a,w\in A\) and \(b,z\in A^c\). The corresponding \(F_{cd}\) channel requires \(c,z\in A^c\) and \(d,b,w\in A\), because the path from \(d\) to \(w\) passes through \(b\). These requirements conflict at \(b\). The two channels have positive separate expectations and zero simultaneous product. Allocation FKG cannot supply the needed positive covariance: each channel contains increasing and decreasing factors.

There is also an exact representation of the actual partition mass. Define the single-current connector

\[
h_{ij}^{z}(A)
=\mathbf1_{\{i,j,z\in A\}}G^{A,2J}_{ij}
\mathbb P_{\mathrm{single},A,2J}^{ij}(i\leftrightarrow z).
\]

If the source partition function vanishes, define this expression by its unnormalized current sum divided by the sourceless partition function, giving zero.

Then, for the usual allocation law \(\nu\),

\[
\boxed{
\mu_C(ijz\mid k\ell w)
=4\mathbb E_\nu\bigl[h_{ij}^{z}(A)h_{k\ell}^{w}(A^c)\bigr].
}
\tag{9}
\]

Summing (9) over the six terminal partitions gives \(H_{zw}\). To verify the formula, color each component of the total current \(m=n_1+n_2\) independently with two colors. Its unnormalized weight is

\[
\frac{2^{k(m)-|V|}w_{2J}(m)}{Z_\varnothing(J)^2}.
\]

For a fixed admissible coloring \(A\), the probability \(2^{-k(m)}\) cancels the component factor. Conditional on \(A\), the currents on \(A\) and \(A^c\) are therefore independent single currents at \(2J\), with sources \(C\cap A\) and \(C\cap A^c\). The allocation density for the unnormalized measure \(\mu_C\), relative to \(\nu\), is \(G^{A,2J}_{C\cap A}G^{A^c,2J}_{C\cap A^c}\). On the indicated partition, the two marked components receive the prescribed opposite colors with probability \(1/4\). This proves (9), including its normalization.

The current in (9) is single, which is essential. Switching instead gives

\[
p_{iz}(A)p_{jz}(A)
=\mathbf1_{\{i,j,z\in A\}}G^{A,2J}_{ij}
\mathbb P_{A,2J}^{ij,\varnothing}(i\leftrightarrow z)
\ge h_{ij}^{z}(A).
\tag{10}
\]

The inequality follows by adding an independent sourceless current; it has the opposite direction from the proposed lower comparison. Thus (9) exposes two separate requirements for an allocation proof: control of the joint allocation channels and a lower estimate for their single-current hub connectors. Neither follows from the positive terms in (8).

The obstruction also persists if all four sources are leaves. Replace the central source \(b\) by an unmarked vertex \(o\), and attach a new source leaf \(b\) to \(o\) with tangent \(\rho\in(0,1)\). Use edges \(a-w,w-o,o-z,z-c,o-d,o-b\). All aggregate formulas above remain valid after replacing \(L\) by \(\rho L\); individual covariances involving source \(b\) acquire a factor \(\rho\). In particular, all sources and hubs remain distinct, \(H=D=0\), and (5) and (7) are unchanged. Arbitrary subdivisions of the source arms give the same effective tree calculation.

## Audit and scope

The [independent review](two-hub-cancellation-review.md) records the branch proof agent's checks of forced-current parity, the scalar \(FF\) sum, and the derivative formula, plus the replica agent's independent covariance, shifted-sum, allocation-conflict, and exact single-current normalization audits. The [retained exact checker](../work/two-hub-cancellation-check.py) and [result](../work/two-hub-cancellation-check.json) independently check the tree at \(e^J=3/2\), hence \(\tanh J=5/13\), including \(H=0\) and \(\sum FF=129600000/10604499373\). These finite enumerations supplement the symbolic proof.

The result excludes a universal cancellation based solely on \(H\), including a proposed error consisting only of the retained bubble and bond-response terms. It does not exclude estimates using critical cubic geometry, an additional connected source-path contribution, or other quantitative information unavailable on arbitrary finite trees. No improved conditional occupation bound is obtained here.
