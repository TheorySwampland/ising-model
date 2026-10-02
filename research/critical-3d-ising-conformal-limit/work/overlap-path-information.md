# Absolute overlap information on a path

Written 2026-10-02. The absolute even-information estimate left open in [the several-pin obstruction note](overlap-multipin-obstruction.md#what-remains-possible) holds on every finite free Ising path, uniformly over its size, finite nonnegative couplings, nonnegative probe weights, and observed vertex set. The constant is universal on each fixed inverse-bubble window. This is the same family on which domination by the sum of exact two-pin information fails.

An elementary comparison, valid for every binary input law and square-integrable target, bounds prediction from independent binary symmetric channels by prediction from independent perfect reveals. It transfers the path estimate to Gaussian observations. Two extensions allow a larger graph: an arbitrary probe with observations on a path and components attached at its vertices, or a probe supported on one geodesic of a tree with observations anywhere in that tree. The second extension uses tree messages and a covariance compression to retain the bubble sum on the actual observation set. A general lattice estimate is not proved, and no Gaussian endpoint is excluded here.

## The absolute estimate

Let \(0,\ldots,L\) be a finite free path with edge couplings \(0\le K_e<\infty\), and let \(\sigma,\sigma'\) be independent zero-field Ising replicas. Write

\[
t_e=\tanh K_e,\qquad
G(x,y)=\mathbb E[\sigma_x\sigma_y]
=\prod_{e\in(x,y]}t_e\quad(x<y),\qquad
\rho_x=\sigma_x\sigma'_x.
\tag{1}
\]

The empty product gives \(G(x,x)=1\), and symmetry defines the other ordering. For nonnegative probe weights and a nonempty observed set \(D\), put

\[
\begin{aligned}
M&=\sum_xw_x\sigma_x,&
V_M&=\mathbb EM^2,&
F_u&=\mathbb E[M\sigma_u]=\sum_xw_xG(x,u),\\
R_D(0)&=\frac14\sum_{u\in D}F_u^4,&
\mathcal B_D&=\max_{u\in D}\sum_{v\in D}G(u,v)^2,&
b_D&=\mathcal B_D-1.
\end{aligned}
\tag{2}
\]

Let \(S_s\subset D\) retain each site independently with probability \(s\), independently of the replicas, and include the realized mask in the observation. Define the unnormalized even information by

\[
\mathcal J_D(s)
=\mathbb E_{S_s}\operatorname{Var}\!\left(
\mathbb E[M^2\mid\rho_{S_s}]
\right).
\tag{3}
\]

Equivalently this is \(\operatorname{Var}(\mathbb E[M^2\mid S_s,\rho_{S_s}])\), since the conditional expectation given the independent mask alone is \(V_M\). If \(V_M>0\), the [source likelihood identity](overlap-pin-current.md#exact-information-balance) gives \(\mathcal J_D(s)=V_M^2\mathbb E\chi^2(q_{S_s}^0\Vert p_{S_s})\).

**Proposition.** If \(s b_D<1\), then

\[
\boxed{
\mathcal J_D(s)
\le
\frac{8s^2b_D}{1-s^2b_D^2}\,R_D(0).
}
\tag{4}
\]

In particular, for every \(0<\alpha<1\),

\[
\boxed{
s\mathcal B_D\le\alpha
\quad\Longrightarrow\quad
\mathcal J_D(s)
\le\frac8{1-\alpha^2}\,s^2\mathcal B_D R_D(0).
}
\tag{5}
\]

When \(b_D=0\), the right side of (4) is zero and the conclusion holds for every \(0\le s\le1\). An empty observed set also gives zero information. No constant in (4)–(5) depends on the temperature, path length, probe, or number of observations. The quantity \(R_D(0)\) is the reveal-response normalization \(\frac14\sum F_u^4\), equal to \(S_D(0)\) in equation (10) of the [Gaussian-response note](soft-overlap-response.md).

## Independent gap coordinates

First assume all \(t_e>0\). For a fixed pin set \(S=\{r_1<\cdots<r_k\}\), the original edge products
\(\eta_e=\sigma_{e-1}\sigma_e\) and their replica copies are mutually independent with means \(t_e\). The initial overlap sign \(\rho_{r_1}\) is fair and independent of all edge products, so it conveys no information about \(M^2\). The remaining pin data are the independent variables

\[
Y_i=\rho_{r_i}\rho_{r_{i+1}}
=\prod_{e\in I_i}\eta_e\eta'_e,
\qquad
I_i=(r_i,r_{i+1}],\qquad
g_i=\prod_{e\in I_i}t_e,
\qquad \mathbb EY_i=g_i^2.
\tag{6}
\]

For \(k\le1\), the posterior mean of \(M^2\) is constant. Suppose \(k\ge2\). For an ordered source pair \(x<y\), set \(P=(x,y]\), and define

\[
a_i(P)=\prod_{e\in I_i\setminus P}t_e^2,
\qquad b_i=g_i^2,
\qquad e_i=\frac{Y_i-b_i}{\sqrt{1-b_i^2}},
\qquad c_i(P)=\frac{a_i(P)-b_i}{\sqrt{1-b_i^2}}.
\tag{7}
\]

All gaps contain an edge, so finite couplings ensure \(b_i<1\). The \(e_i\) are independent, centered, and have variance one. If \(h_A\) and \(h_B\) are the products of \(t_e\) on \(I_i\cap P\) and \(I_i\setminus P\), respectively, then
\(\mathbb E\eta_{I_i\cap P}=h_A\) and \(\mathbb E[\eta_{I_i\cap P}Y_i]=h_Ah_B^2\). Binary regression therefore gives

\[
\mathbb E[\eta_{I_i\cap P}\mid Y_i]
=h_A\frac{1+a_i(P)Y_i}{1+b_iY_i}
=h_A[1+c_i(P)e_i].
\tag{8}
\]

Here \(\eta_A\) denotes the product over \(A\). Multiplying (8) over independent gaps and integrating the edges outside the pinned span yields the exact identity

\[
\mathbb E[\sigma_x\sigma_y\mid\rho_S]
=G(x,y)\prod_{i=1}^{k-1}[1+c_i(P)e_i].
\tag{9}
\]

The useful bound has no temperature denominator. Since \(0\le b_i\le a_i(P)\le1\),

\[
0\le c_i(P)
\le a_i(P)\sqrt{\frac{1-b_i}{1+b_i}}
\le a_i(P)\le1.
\tag{10}
\]

The first inequality follows from \(a-b\le a(1-b)\). If the source interval misses the gap, \(a_i(P)=b_i\) and \(c_i(P)=0\).

## A bound for each orthogonal coefficient

The products \(e_J=\prod_{i\in J}e_i\), for subsets of the gap indices, are orthonormal. Expanding (9) in \(M^2\) gives

\[
\begin{aligned}
\mathbb E[M^2\mid\rho_S]
&=V_M+\sum_{\varnothing\ne J\subset\{1,\ldots,k-1\}} A_J e_J,\\
A_J&=2\sum_{x<y}w_xw_yG(x,y)
\prod_{i\in J}c_i((x,y]),\\
\operatorname{Var}(\mathbb E[M^2\mid\rho_S])
&=\sum_{\varnothing\ne J}A_J^2.
\end{aligned}
\tag{11}
\]

For a nonempty \(J\), let \(u\) be the left endpoint of its first selected gap and \(v\) the right endpoint of its last selected gap. The claim is

\[
0\le A_J\le2G(u,v)F_uF_v.
\tag{12}
\]

For a single selected gap, a contributing source interval intersects that gap, and comparison of the powers of each edge variable gives

\[
G(x,y)a_i((x,y])=G(u,v)G(x,u)G(y,v).
\tag{13}
\]

For two or more selected gaps, a contributing source interval intersects both extreme gaps and covers the entire segment between them. The analogous identity is

\[
G(x,y)a_{\min J}((x,y])a_{\max J}((x,y])
=G(u,v)G(x,u)G(y,v).
\tag{14}
\]

The uncovered portions in (14) are only the left tail of the first gap and the right tail of the last gap. Equations (10), (13), and (14) bound each nonzero summand in (11). The intermediate coefficients are at most one, and nonnegative weights then give

\[
A_J\le2G(u,v)\sum_{x<y}w_xw_yG(x,u)G(y,v)
\le2G(u,v)F_uF_v,
\]

which proves (12). This argument also covers source endpoints outside the pinned span. An interval that merely touches a gap endpoint has no edge intersection and its coefficient is zero. Zero edge couplings follow by continuity of the finite spin probabilities and all terms in the resulting inequality.

## Counting the selected gap and summing the operator

Fix two retained pins \(u<v\), with \(m\) other retained pins strictly between them. There is one gap subset \(J\) with extreme endpoints \(u,v\) if \(m=0\), and \(2^{m-1}\) such subsets if \(m\ge1\): both extreme gaps must be selected and every intermediate gap is optional. If \(n_D(u,v)\) is the number of sites of \(D\) strictly between \(u\) and \(v\), averaging this count over the interior Bernoulli pins gives exactly

\[
\mathbb E[\#J\text{ with span }(u,v)\mid u,v\in S_s]
=\frac{(1+s)^{n_D(u,v)}+(1-s)^{n_D(u,v)}}2
=\sum_{j\ge0}\binom{n_D(u,v)}{2j}s^{2j}.
\tag{15}
\]

The last sum is finite. Combining (11)–(12) with the endpoint retention probability \(s^2\) gives

\[
\mathcal J_D(s)
\le4s^2\sum_{u<v\in D}G(u,v)^2F_u^2F_v^2
\sum_{j\ge0}\binom{n_D(u,v)}{2j}s^{2j}.
\tag{16}
\]

Index matrices by the ordered vertices in \(D\), and put

\[
T_{uv}=\mathbf1_{\{u<v\}}G(u,v)^2,
\qquad Q=T+T^{\mathsf T},\qquad v_u=F_u^2.
\tag{17}
\]

Path multiplication is exact: for every \(n\ge1\),

\[
(T^n)_{uv}
=\mathbf1_{\{u<v\}}
\binom{n_D(u,v)}{n-1}G(u,v)^2.
\tag{18}
\]

Each increasing sequence of intermediate vertices gives the same product \(G(u,v)^2\). Thus (16) becomes

\[
\mathcal J_D(s)
\le4s^2v^{\mathsf T}
\left(\sum_{j\ge0}s^{2j}T^{2j+1}\right)v.
\tag{19}
\]

This series is a finite polynomial because \(T\) is strictly upper triangular. For every integer \(n\ge1\), nonnegative matrix entries imply
\(Q^n\ge T^n+(T^{\mathsf T})^n\) entrywise. Symmetry of the scalar transpose and \(v\ge0\) give

\[
v^{\mathsf T}T^nv
\le\frac12v^{\mathsf T}Q^nv
\le\frac12 b_D^n\lVert v\rVert_2^2.
\tag{20}
\]

For the last step, the symmetric matrix \(Q\) has row sums at most \(b_D\), hence operator norm at most \(b_D\). Positive semidefiniteness of \(Q\) is neither assumed nor needed. Finally \(\lVert v\rVert_2^2=4R_D(0)\), so summing the geometric upper bound in (19) proves (4). Equation (5) follows from \(b_D\le\mathcal B_D\).

## Symmetric observation is dominated by perfect reveal

The following comparison uses no Ising assumption. Let \(X=(X_i)_{i\in D}\) have an arbitrary law on \(\{-1,1\}^D\), and let \(H\) be any square-integrable target jointly distributed with \(X\). Given the input, generate observations independently through binary-input channels. Their noise is also independent of \(H\) given \(X\).

For one channel, let \(k_+,k_-\) be its output densities relative to a common dominating measure, and set

\[
h=\frac{k_++k_-}{2},\qquad
\delta=\frac{k_+-k_-}{k_++k_-},\qquad
r=\int h\delta^2.
\tag{21}
\]

Assume the law of \(\delta\) under \(h\) is symmetric, as for every binary memoryless symmetric channel. Values on the zero-density set are immaterial. The scalar \(r\in[0,1]\) is the explained fraction for a uniform input.

Conditional on any other observations \(\mathcal O\), write \(m=\mathbb E[X_i\mid\mathcal O]\). For \(|m|<1\), binary regression shows that the fraction of the perfect-reveal gain supplied by this channel is

\[
\begin{aligned}
\frac{\operatorname{Var}(\mathbb E[X_i\mid Y_i,\mathcal O]\mid\mathcal O)}{1-m^2}
&=(1-m^2)\int\frac{h\delta^2}{1+m\delta}\\
&=\int h\frac{(1-m^2)\delta^2}{1-m^2\delta^2}
\le r.
\end{aligned}
\tag{22}
\]

The second equality pairs opposite values of \(\delta\). The final inequality follows from \(|\delta|\le1\). The same fraction applies to the prediction gain for \(H\), because \(\mathbb E[H\mid X_i,\mathcal O]\) is affine in the binary input. If \(|m|=1\), both gains vanish.

An independent erasure channel that perfectly reveals \(X_i\) with probability \(r\) has exactly \(r\) times the perfect-reveal gain for every conditional prior. Replacing the site channels one at a time, conditioning on all other observations at each step, proves

\[
\boxed{
\operatorname{Var}(\mathbb E[H\mid(Y_i)_{i\in D}])
\le
\operatorname{Var}(\mathbb E[H\mid S,(X_i)_{i\in S}]),
}
\tag{23}
\]

where the sites of \(S\) are retained independently with their respective probabilities \(r_i\). The mask is observed and is independent of the entire input and target. No independence among the input coordinates and no bound on \(|D|\) is required.

For the homogeneous Gaussian channel \(Y_i=\sqrt\lambda X_i+Z_i\), with independent standard normal noise, the likelihood statistic is \(\delta(y)=\tanh(\sqrt\lambda y)\). Its uniform-input explained fraction obeys

\[
\begin{aligned}
r(\lambda)
&=\mathbb E\tanh^2(\lambda+\sqrt\lambda Z)
=\mathbb E\tanh(\lambda+\sqrt\lambda Z)\\
&\le\lambda,\qquad 0\le r(\lambda)\le1.
\end{aligned}
\tag{24}
\]

The equality follows from the posterior identity \(\mathbb E[X\mathbb E(X\mid Y)]=\mathbb E[\mathbb E(X\mid Y)^2]\) and the symmetry of the two conditional output laws. For the inequality, subtract \(\mathbb E\tanh(\sqrt\lambda Z)=0\) and use the one-Lipschitz property of \(\tanh\). This also covers \(\lambda=0\).

Apply (23) to \(X=\rho_D\), \(H=M^2\), and then (4) with \(s=r(\lambda)\). Whenever \(\lambda b_D<1\),

\[
\boxed{
\operatorname{Var}\left(\mathbb E\left[M^2\mid
(\sqrt\lambda\rho_u+Z_u)_{u\in D}\right]\right)
\le\frac{8\lambda^2b_D}{1-\lambda^2b_D^2}\,R_D(0).
}
\tag{25}
\]

In particular \(\lambda\mathcal B_D\le\alpha<1\) gives the right side \(8\lambda^2\mathcal B_D R_D(0)/(1-\alpha^2)\). The same posterior mean is obtained from the symmetric even target \((M^2+M'^2)/2\), by replica exchange. The channel comparison is valid on arbitrary graphs; the information estimate used after it is proved here only for the path class.

## A component attached at one vertex

The path result extends beyond graphs without cycles. Suppose removing the spine edges \(\{i,i+1\}\), \(0\le i<L\), partitions the finite graph into components \(H_i\), each meeting the spine only at \(i\). Allow arbitrary finite nonnegative couplings inside these components, keep zero field and free boundary, and assume \(D\) lies on the spine. The weights may be supported anywhere in the graph.

Let \(U_i=\sum_{x\in H_i}w_x\sigma_x\). Conditional on the spine spins, the \(U_i\) are independent. Spin-flip symmetry in each component gives

\[
\mathbb E[U_i\mid\sigma_{\mathrm{spine}}]=\beta_i\sigma_i,
\qquad
\beta_i=\sum_{x\in H_i}w_xG(x,i)\ge0,
\qquad
\mathbb E[U_i^2\mid\sigma_{\mathrm{spine}}]=c_i.
\tag{26}
\]

Each component partition function is independent of the sign fixed at its attachment vertex, so the spine marginal is exactly the original free path. With \(\widetilde M=\sum_i\beta_i\sigma_i\) and \(C=\sum_i(c_i-\beta_i^2)\), conditional independence gives

\[
\mathbb E[M^2\mid\sigma_{\mathrm{spine}}]=C+\widetilde M^2,
\qquad
\mathbb E[M^2\mid\rho_S]
=C+\mathbb E[\widetilde M^2\mid\rho_S]
\quad(S\subset D).
\tag{27}
\]

For the second identity, first condition on both replica spine configurations and then use the tower property. Consequently the unnormalized information \(\mathcal J_D(s)\) agrees exactly with that of the projected path probe. Also \(F_u=\mathbb E[\widetilde M\sigma_u]\) for \(u\in D\), and the correlations between observed sites are the spine correlations. Thus \(R_D(0)\) and \(\mathcal B_D\) also agree, and (4)–(5) and (25) hold unchanged. The normalized \(\chi^2\) quantities need not agree, because \(V_M\) changes by the constant \(C\).

This includes every finite ferromagnetic tree when all observed sites lie on one geodesic, and arbitrary components with cycles attached at single spine vertices. Here the probe may be supported anywhere, while the observations stay on the spine. The next extension allows observations throughout a tree when the probe is supported on one geodesic. Neither extension gives the estimate for a general branched probe and a general branched observation set, or for cycles joining different spine vertices.

## Unequal observation probabilities on a path

The path argument also permits independent pin probabilities \(q_v\in[0,1]\) varying with the vertex. Use the path profiles \(F_v\), and define

\[
T_{uv}=\mathbf1_{\{u<v\}}\sqrt{q_u}\,G(u,v)^2\sqrt{q_v},
\qquad Q=T+T^{\mathsf T},
\qquad h_v=\sqrt{q_v}F_v^2,
\qquad \gamma=\lVert Q\rVert_{2\to2}.
\tag{28}
\]

For retained endpoints \(u<v\), the expected number of gap subsets spanning them is now

\[
\frac12\left[
\prod_{u<z<v}(1+q_z)+\prod_{u<z<v}(1-q_z)
\right]
=\sum_{\substack{I\subset(u,v)\\|I|\text{ even}}}\prod_{z\in I}q_z.
\tag{29}
\]

As before, this follows by counting one subset when there is no interior pin and \(2^{m-1}\) when there are \(m\ge1\) interior pins. Products over the original path vertices can include vertices with pin probability zero. Path multiplication now gives

\[
(T^n)_{uv}
=\mathbf1_{\{u<v\}}\sqrt{q_uq_v}\,G(u,v)^2
\sum_{u<z_1<\cdots<z_{n-1}<v}\prod_{j=1}^{n-1}q_{z_j}.
\tag{30}
\]

The endpoint probabilities in (29), together with the coefficient bound (12), therefore give exactly the same matrix estimate as (19). Using (20) with \(\gamma\) in place of \(b_D\) proves, when \(\gamma<1\),

\[
\boxed{
\mathbb E_S\operatorname{Var}(\mathbb E[M^2\mid\rho_S])
\le4h^{\mathsf T}\left(\sum_{j\ge0}T^{2j+1}\right)h
\le\frac{2\gamma}{1-\gamma^2}\sum_vq_vF_v^4.
}
\tag{31}
\]

The first series is finite. The geometric series only bounds it and requires \(\gamma<1\). This statement also covers zero pin probabilities and a path consisting of one vertex.

## A geodesic probe with observations throughout a tree

Let the underlying finite free graph now be a tree, with finite nonnegative couplings and zero field. Suppose the nonnegative probe \(M\) is supported on one geodesic \(P\). The observation set \(D\) may lie anywhere in the tree. At each site of \(D\), observe \(\rho_d\) through an independent binary memoryless symmetric channel whose uniform-input explained fraction is at most \(p\). All channel noise is independent of the replicas. Denote the complete output by \(Y_D\); an erasure output includes its mask. Define \(F_d\), \(\mathcal B_D\), and \(R_D(0)\) on the whole tree by (2).

**Proposition.** For \(p\mathcal B_D<1\),

\[
\boxed{
\operatorname{Var}(\mathbb E[M^2\mid Y_D])
\le\frac{8p^2\mathcal B_D}{1-p^2\mathcal B_D^2}\,R_D(0).
}
\tag{32}
\]

Thus Bernoulli-\(s\) overlap pins satisfy (32) with \(p=s\). Gaussian observations \(\sqrt\lambda\rho_d+Z_d\) satisfy it with \(p=r(\lambda)\), and hence with \(p=\lambda\) whenever \(\lambda\mathcal B_D<1\). The constant on \(p\mathcal B_D\le\alpha<1\) is \(8/(1-\alpha^2)\), with no dependence on the tree size, couplings, or source support along \(P\).

To prove this, remove the edges of \(P\), and let \(T_v\) be the component attached at \(v\in P\). Set

\[
D_v=D\cap T_v,\qquad
A_v=\sum_{d\in D_v}G(d,v)^4.
\tag{33}
\]

The overlap field on a tree is itself a binary broadcast process: its edge products are independent, with means \(t_e^2\). Conditional on \(\rho_P\), the outputs from the different \(T_v\) are independent. The entire output from \(D_v\) is a binary-input symmetric channel for \(\rho_v\); write \(q_v\) for its uniform-input explained fraction.

Two elementary rules control this channel. Passing a binary-input symmetric channel through a preceding binary symmetric edge of reliability \(\theta\) multiplies its explained fraction by \(\theta^2\): its uniform-input likelihood statistic changes from \(\delta\) to \(\theta\delta\). Combining conditionally independent channels for the same binary input gives an explained fraction at most the sum of their fractions. Indeed, (23) replaces them by independent erasures, whose combined reveal probability is \(1-\prod_j(1-r_j)\le\sum_jr_j\).

Apply these rules recursively from the leaves of each attached tree. A directly observed vertex contributes at most \(p\), and every traversed overlap edge contributes \(t_e^4\). Consequently

\[
0\le q_v\le p\sum_{d\in D_v}G(d,v)^4=pA_v.
\tag{34}
\]

This estimate permits the upper bound to exceed one; the actual \(q_v\) remains a channel fraction in \([0,1]\). An empty \(D_v\) gives \(q_v=0\).

The channel replacement also applies to the target \(M^2\). Conditional on both replica spine configurations, the attached-tree output laws depend on those configurations only through \(\rho_P\). Since \(M\) is supported on \(P\), those outputs are therefore independent of the target given \(\rho_P\). Equation (23) replaces the attached-tree channels by independent spine erasures of probabilities \(q_v\), and (31) applies to the original free path marginal on \(P\).

It remains to bound the matrix norm in (28) by the bubble sum on \(D\). Let \(C_P\) and \(C_D\) be the covariance matrices of the overlap field restricted to those sets. Their entries are \(G(u,v)^2\). Define a matrix with rows in \(D\) and columns in \(P\) by

\[
L_{dv}=\mathbf1_{\{d\in D_v\}}G(d,v)^2,
\qquad
K=\operatorname{Cov}(\mathbb E[\rho_D\mid\rho_P])
=LC_PL^{\mathsf T}\preceq C_D.
\tag{35}
\]

The conditional mean identity is \(\mathbb E[\rho_d\mid\rho_P]=G(d,v)^2\rho_v\) for \(d\in D_v\). The last inequality is the law of total covariance and is a positive-semidefinite matrix inequality.

Omit columns with \(A_v=0\), and put \(U=L\operatorname{diag}(A)^{-1/2}\). Its columns have disjoint supports and norm one, so \(U^{\mathsf T}U=I\). Hence

\[
H=\operatorname{diag}(A)^{1/2}C_P\operatorname{diag}(A)^{1/2}
=U^{\mathsf T}KU
\preceq U^{\mathsf T}C_DU,
\qquad
\lVert H\rVert_{2\to2}\le\lVert C_D\rVert_{2\to2}\le\mathcal B_D.
\tag{36}
\]

All entries of \(H\) are nonnegative. From (34), the symmetric nonnegative matrix \(Q\) in (28) satisfies \(0\le Q\le pH\) entrywise, including its zero diagonal. Monotonicity of the spectral radius for nonnegative matrices, and symmetry, therefore imply \(\gamma\le p\mathcal B_D\). This use of entrywise order does not assert a positive-semidefinite inequality between \(Q\) and \(pH\).

Finally the geodesic source support gives the exact profile identity \(F_d=G(d,v)F_v\) for \(d\in D_v\). It follows that

\[
\sum_{v\in P}q_vF_v^4
\le p\sum_{v\in P}A_vF_v^4
=p\sum_{d\in D}F_d^4
=4pR_D(0).
\tag{37}
\]

Insert (36)–(37) into (31) to obtain (32). Zero couplings are allowed throughout the message and covariance argument, and the path coefficient estimate already covers them by continuity.

The compression in (35)–(36) controls messages from all branches without counting the same observation through multiple attachment points. For a probe extending into those branches, its conditional square also contains branch-dependent terms; the present channel replacement does not control those terms. A theorem covering arbitrary source support and arbitrary observations on a tree, or an analogue on the cubic lattice, remains unproved here.

## Review

Three independent complete written reviews passed equations (1)–(27) and their scope statement, after correcting one display delimiter and checking the Gaussian-response normalization against its current definition. The reviews checked every relative source and gap position in (13)–(14), zero couplings, the exact Bernoulli count, the matrix factor eight without a positivity assumption on its spectrum, the arbitrary-target channel replacement, and the component projection through both replicas. The unequal-probability path estimate and geodesic-source tree extension (28)–(37) passed independent derivation reviews, a complete independent written review, and a check by the derivation's original author, including the revised scope statement. These checks covered the two-replica target conditioning, the fourth power in the branch-message contraction, the covariance compression, and the distinction between positive-semidefinite order and entrywise spectral-radius comparison. The result is derived here without an additional external source; the linked notes identify the existing normalizations and the prior obstruction.
