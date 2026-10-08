# Information on separated dense physical blocks

Research date: 2026-10-08. This note bounds both information directions for the actual homogeneous softened-line family observed on an infinite collection of growing dense physical blocks. The new steps are an exact DLR reduction to the blocks' inner boundaries and a reverse reveal order for each finite collection. The observations retain every physical spin inside each block.

The collection remains spatially sparse: it is not a full plane, annulus, or slab. The theorem supplies a concrete geometry beyond isolated observed rays, without assuming a critical boundary-magnetization rate or averaging a conditional quantity under the wrong amplitude.

## A concrete observation

Let \(\mu_\theta\), \(0\le\theta\le1\), be the actual canonical homogeneous softened-line family. Use the fixed gauge and coordinates with changed row bonds \(e_z=\{(0,0,z),(1,0,z)\}\), physical score \(E_z=2\beta\sigma_{(0,0,z)}\sigma_{(1,0,z)}\), and coupling \(-\beta+2\beta\theta\). Put \(\beta=\beta_c\), \(K=K_{\rm IR}\ge1\), and \(c_0=1-\tanh(6\beta)>0\).

For \(R\ge8\), define lattice cubes

\[
c_j=(\lceil Rj^8\rceil,0,0),\qquad
V_j=c_j+\{-j,\ldots,j\}^3,
\qquad
\mathcal O_R=\bigcup_{j\ge1}V_j.
\tag{1}
\]

Let \(P_\theta^{R}\) be the law of every physical spin in \(\mathcal O_R\), and let \(P_\theta^{R,(n)}\) be its restriction to the first \(n\) cubes. The number of observed spins is infinite, and the individual cubes contain \((2j+1)^3\) spins.

Define the explicit model constants

\[
A_*=220480\,\frac{\beta K^2}{c_0},
\qquad C_*=52A_*^2.
\tag{2}
\]

For \(s,t\in[0,1]\), \(d=|t-s|\), every \(\alpha>1\), and both the finite restrictions and the full infinite record,

\[
\boxed{\quad
D_\alpha(P_t^{R}\Vert P_s^{R}),\qquad
D_\alpha(P_s^{R}\Vert P_t^{R})
\le\frac{\alpha C_*}{2R^2}d^2.
\quad}
\tag{3}
\]

The full observed laws are mutually absolutely continuous. Each directed relative entropy has the same bound with \(\alpha=1\), and their Jeffreys divergence is at most \(C_*d^2/R^2\). Likelihood and inverse-likelihood moments of every finite positive order exist. In particular these bounds hold at full strength \(d=1\) and are uniform in the number and volume of observed blocks.

The constants are not optimized. The proof below also treats cube radii \(\lfloor j^a\rfloor\) and center distances \(Rj^p\) whenever \(a\ge0\) and \(p>5a+5/2\). A stronger separation condition gives bounded mutual densities.

## Exact boundary reduction

For a finite lattice region \(V\), let its inner boundary be

\[
\Sigma(V)=\{x\in V:\text{some nearest neighbor of }x\text{ lies outside }V\},
\qquad V^\circ=V\setminus\Sigma(V).
\]

Suppose every coupling touching \(V^\circ\) is the same at the two amplitudes. The finite-region DLR kernel on \(V^\circ\) then depends only on the observed spins in \(\Sigma(V)\), and it is independent of the amplitude. Averaging all other exterior spins preserves that kernel. Consequently the observed marginal on the full region factors as

\[
P_\theta^V(\sigma_V)
=P_\theta^{\Sigma(V)}(\sigma_{\Sigma(V)})
K_V(\sigma_{V^\circ}\mid\sigma_{\Sigma(V)}),
\tag{4}
\]

with the same probability kernel \(K_V\) for every \(\theta\).

For finitely many separated cubes whose source row lies outside their union, the kernels of their interiors factor given all their inner boundaries. Thus (4) applies to the union with the product of those common kernels. Cancellation in the likelihood ratio proves the exact equality

\[
D_\alpha(P_t^{\cup_{j\le n}V_j}\Vert P_s^{\cup_{j\le n}V_j})
=D_\alpha(P_t^{\cup_{j\le n}\Sigma(V_j)}
\Vert P_s^{\cup_{j\le n}\Sigma(V_j)}),
\tag{5}
\]

in both directions, including relative entropy and max-relative entropy. This is a common-kernel identity, not a removal of physical observations or an assumed infinite-plane Markov factorization. It is proved separately for each finite collection.

## Conditional score for a nonplanar finite history

The spatial ghost estimate of [sparse-observation-line-transfer.md](../work/sparse-observation-line-transfer.md) has the same finite-graph proof for arbitrary finite physical pin sets, not only planar ones. For previous pins \(A\), a new vertex \(a\notin A\), and \(G_c\) the positive critical propagator, put

\[
M_A(v)=\min\left\{1,\sum_{b\in A}G_c(v,b)\right\},
\]

\[
\begin{aligned}
\mathcal C_{A,a}(z)
={}&G_c(x_z,a)M_A(y_z)+M_A(x_z)G_c(y_z,a)\\
&+2M_A(a)M_A(x_z)M_A(y_z),\\
\Gamma_A(a)&=\frac{2\beta}{c_0}\sum_{z\in\mathbb Z}\mathcal C_{A,a}(z).
\end{aligned}
\tag{6}
\]

The signed ghost conditioning identity and positive-reference covariance bound give, uniformly over the history and new spin value,

\[
\left|
\mathbb E_\theta[X_z\mid\sigma_A=\xi,\sigma_a=\tau]
-\mathbb E_\theta[X_z\mid\sigma_A=\xi]
\right|
\le c_0^{-1}\mathcal C_{A,a}(z),
\qquad X_z=\sigma_{x_z}\sigma_{y_z}.
\tag{7}
\]

No step of this finite pin comparison uses planarity: the auxiliary positive magnetizations are bounded by \(M_A\), the new site has physical degree at most six, and the signed energy product theorem allows the ghost graph and repeated endpoint vertices.

The actual homogeneous derivative also extends to a nonplanar finite observation. To make this passage explicit, take a finite observation \(F\) of cardinality \(k\) and let \(H=\max_{v\in F}|v_z|\). At row heights \(|z|>H\), every propagator from the row endpoints to \(F\) is at most \(K/(|z|-H)\). The same sequential pin sum as in [pinned-pattern-line-transfer.md](../work/pinned-pattern-line-transfer.md) therefore gives

\[
\left|\mathbb E_\kappa[X_z\mid\sigma_F=\eta]
-\mathbb E_\kappa X_z\right|
\le\frac{C_k}{(|z|-H)^2},
\qquad
C_k=\frac{2K^2(k^3-k)}{3c_0}.
\tag{8}
\]

For a finite segment cutoff \(N>H\), replacing the homogeneous change of size \(v\) by that bounded segment tilt changes each observed log probability by at most \(4\beta C_k|v|/(N-H)\). This follows by integrating (8) over the remote coupling increments; an infinite remote profile is passed through local canonical stability and finite-energy positivity.

At fixed cutoff, bounded-source differentiation is ordinary finite-pattern differentiation. Divide the log-probability comparison by \(v\), let \(v\to0\), then let \(N\to\infty\). The inverse-square tail in (8) identifies the actual homogeneous derivative. Its finite partial sums are continuous by local stability, and their tail is uniform in amplitude, so the derivative is continuous, including one-sided endpoint derivatives.

Subtracting the history score from the history-plus-new-spin score now gives the absolutely convergent identity

\[
\begin{aligned}
\partial_\theta\log\mu_\theta(\sigma_a=\tau\mid\sigma_A=\xi)
=2\beta\sum_z\bigl[
&\mathbb E_\theta(X_z\mid\sigma_A=\xi,\sigma_a=\tau)\\
&-\mathbb E_\theta(X_z\mid\sigma_A=\xi)\bigr],
\end{aligned}
\]

\[
\boxed{\quad
\left|\partial_\theta
\log\mu_\theta(\sigma_a=\tau\mid\sigma_A=\xi)\right|
\le\Gamma_A(a).
\quad}
\tag{9}
\]

Thus the conditional score used below belongs to the actual homogeneous canonical law on the nonplanar boundary spins.

## Reverse reveal order

Consider more generally

\[
r_j=\lfloor j^a\rfloor,\qquad
c_j=(\lceil Rj^p\rceil,0,0),\qquad
V_j=c_j+\{-r_j,\ldots,r_j\}^3,
\qquad
a\ge0,\quad p>5a+\tfrac52,\quad R\ge8.
\tag{10}
\]

These cubes are separated and avoid the source row. Indeed \(p>a+1\), and
\(\lceil R(j+1)^p\rceil-\lceil Rj^p\rceil\ge R(j+1)^{p-1}-1\), which exceeds the sum of the two radii by more than two. Also \(Rj^p\ge8r_j\).

The boundary size obeys

\[
m_j=|\Sigma(V_j)|
=(2r_j+1)^3-(2r_j-1)^3
=24r_j^2+2\le26j^{2a}.
\tag{11}
\]

For a fixed finite collection \(V_1,\ldots,V_n\), reveal its boundary spins in decreasing block index: block \(n\) first, then \(n-1\), down to block one, with any fixed order within each boundary. At a pin in block \(j\), all preceding pins belong to blocks with index at least \(j\). Define the common row envelope

\[
v_j(z)=\frac{2K}{\max\{Rj^p,|z|\}},
\qquad W_j(z)=\sum_{\ell\ge j}m_\ell v_\ell(z).
\tag{12}
\]

Every propagator from a vertex of block \(j\) to either row endpoint is at most \(v_j\). To check the nonplanar part, the transverse separation is at least \(Rj^p-r_j-1\ge3Rj^p/4\); if \(|z|>Rj^p\), its longitudinal separation is at least \(|z|-r_j\ge7|z|/8\). Together these bounds dominate half of \(\max\{Rj^p,|z|\}\).

The prefix magnetizations in (6) are at most \(W_j\) on the row, and \(M_A(a)\le1\). Hence each new pin in block \(j\) has

\[
\Gamma_A(a)
\le\frac{4\beta}{c_0}
\left[\|v_j\|_2\|W_j\|_2+\|W_j\|_2^2\right].
\tag{13}
\]

The use of an infinite envelope in (12) is only a deterministic sum of propagator bounds, not an infinite pinned Gibbs state. The following estimates show it belongs to \(\ell^2(\mathbb Z)\).

For \(r\ge1\), the elementary row kernel satisfies
\(\sum_z\max\{r,|z|\}^{-2}\le5/r\).
Put

\[
q=\frac p2-2a>1,\qquad
Z_q=1+\frac1{q-1}.
\]

The kernel bound and \(\sum_{\ell\ge j}\ell^{-q}\le Z_qj^{1-q}\) give

\[
\|v_j\|_2\le\frac{\sqrt{20}K}{\sqrt R}j^{-p/2},
\qquad
\|W_j\|_2\le\frac{26\sqrt{20}KZ_q}{\sqrt R}j^{1-q}.
\tag{14}
\]

Define

\[
A_{a,p}=\frac{80\beta K^2}{c_0}
\left(26Z_q+26^2Z_q^2\right).
\tag{15}
\]

Inserting (14) into (13), and using \(j^{2a+1-p}\le j^{4a+2-p}\), proves the uniform conditional score bound

\[
\boxed{\quad
\Gamma_A(a)\le\frac{A_{a,p}}Rj^{4a+2-p}
\quad\text{at every pin in block }j.
\quad}
\tag{16}
\]

The boundary-only observation and the reverse block order are both used here. A fixed earlier block close to the line is not left inside every later prefix.

## Finite information bound and infinite observation

The [conditional Bernoulli Rényi theorem](conditional-bernoulli-renyi-transfer.md) applies to the actual scores in (9). For any deterministic reveal order, an upper bound \(\gamma\) on both conditional log-probability derivatives costs at most \((\alpha/2)d^2\gamma^2\) per reveal. It follows by bounding the conditional logit increment by \(2d\gamma\), using the scalar Bernoulli log-normalizer curvature \(\psi''\le1/4\), and conditioning the likelihood product successively on its actual histories.

With (11) and (16), the complete squared budget of the reversed reveal is at most

\[
\begin{aligned}
\sum_{j\le n}m_j\left(\frac{A_{a,p}}Rj^{4a+2-p}\right)^2
&\le\frac{C_{a,p}}{R^2},\\
C_{a,p}
&=26A_{a,p}^2
\left(1+\frac1{2p-10a-5}\right).
\end{aligned}
\tag{17}
\]

The exponent in the summation is \(10a+4-2p<-1\). Therefore both Rényi directions on the boundary union, and by (5) on every physical spin in the cube union, satisfy

\[
\boxed{\quad
D_\alpha(P_t^{R,(n)}\Vert P_s^{R,(n)}),\qquad
D_\alpha(P_s^{R,(n)}\Vert P_t^{R,(n)})
\le\frac{\alpha C_{a,p}}{2R^2}d^2.
\quad}
\tag{18}
\]

For \(a=1,p=8\), one has \(q=2\), \(Z_q=2\), \(A_{a,p}=A_*\), and \(C_{a,p}=52A_*^2=C_*\), proving the constants in (2)–(3) for every finite prefix.

The reveal order used to prove (18) depends on \(n\). This does not obstruct the infinite-record passage. The resulting Rényi moment belongs to the full joint finite marginal and is independent of how its chain rule was evaluated. In the natural increasing sigma-fields generated by cubes \(1,\ldots,n\), the actual likelihood ratios \(dP_t^{R,(n)}/dP_s^{R,(n)}\) are a mean-one martingale. Equation (18) bounds them uniformly in each fixed \(L^\alpha\), \(\alpha>1\). They converge in \(L^1\) to the density of the actual infinite observed law, identified on finite cylinder events. The reversed bound proves the other absolute-continuity direction, and Fatou passes every finite Rényi moment. This proves (3) on the full infinite collection.

## Bounded density under stronger separation

If \(p>6a+3\), the unsquared reveal budget is also summable. Equations (11) and (16) give

\[
\sum_{j\le n}m_j\frac{A_{a,p}}Rj^{4a+2-p}
\le\frac{L_{a,p}}R,
\qquad
L_{a,p}=26A_{a,p}
\left(1+\frac1{p-6a-3}\right).
\tag{19}
\]

Every finite-prefix log likelihood is consequently bounded in absolute value by \(dL_{a,p}/R\). The natural-prefix likelihood martingale is then bounded above and below by the same positive constants, and its limit preserves those bounds. Thus

\[
\boxed{\quad
\left\|\log\frac{dP_t^R}{dP_s^R}\right\|_\infty
\le\frac{dL_{a,p}}R,
\qquad
e^{-dL_{a,p}/R}\le\frac{dP_t^R}{dP_s^R}
\le e^{dL_{a,p}/R}.
\quad}
\tag{20}
\]

For growing cubes of radius \(j\), the simple choice \(p=10\) meets this stronger condition. No bounded-density conclusion is asserted for the main choice \(a=1,p=8\) merely from its square-summable budget.

## Scope and review

The full physical planar squares \(V_j\cap\{z=0\}\), or any other specified subsets of the cubes, inherit the bounds by restriction. The theorem nevertheless remains a separated-block observation result. It proves neither dense-plane equivalence nor a reverse entropy bound on a complete slab. The entire-configuration laws at distinct homogeneous amplitudes remain mutually singular by the established line-coupling criterion; their observed restrictions here need not be singular.

The common interior kernel follows from the finite-region DLR specification with unchanged local couplings. It requires no ferromagnetic order. Signed pin comparisons are made through the previously proved ghost reference, and all actual physical amplitudes stay in their admissible interval. No global exponential density for the infinite line change, infinite pinned reference state, or replacement of actual conditional histories is used.

The present branch derived the reverse block order and exact boundary-screening application. The coordinating lattice-response author checked the mechanism and selected the concrete growing-cube example. The accepted ghost-pinning, actual homogeneous finite-pattern response, conditional Bernoulli transfer, and canonical local stability are used through their stated inputs; the extension to a nonplanar finite observation is justified above. The [independent actual-file source review](dense-block-observation-transfer-review.md) passed all twenty equations, constants, limit passages, and scope qualifications without correction before canonical promotion. Only this message note was written; no canonical file, navigation file, numerical scan, or commit was changed.

## Canonical promotion check

The promoted [canonical dense-block theorem](../work/dense-block-observation-transfer.md) was read in full and compared with this source. All twenty equations, the exact interior-kernel reduction, nonplanar homogeneous derivative, geometry and explicit constants, finite reverse reveal order, infinite natural-prefix limit, and scope agree. Only three dependency links and the source and review paragraph differ. No mathematical or editorial correction was needed.

This is the author's equivalence check. The separate [independent canonical audit](dense-block-observation-transfer-review.md#canonical-promotion-review) also passed the complete actual file after the independent source review had preceded promotion.
