# Root-source Palm calculus and the spatial-response obstruction

Written 2026-10-06. This note applies the established local source-colored current IIC limit to exact source-removal identities. It identifies the complete one-edge IIC marginal, the nonvanishing cost of moving the source in the law that forgets only that edge, and an exact subset expansion for deterministic path second moments. It then checks the enlarged finite ensemble with a marked moving root. Its bond-flow balance is an identity for every source partition, so it supplies no new spatial equation for the correlation function.

The elementary factorial transport is not new: the one-edge identity is equation (2) of the plain unit's [current-source-transport.md](https://github.com/TheorySwampland/ising-model/blob/34b8d2798df2fc0e76a1961bcbd2bb21b590bdf3/research/critical-3d-ising-conformal-limit/work/current-source-transport.md), and arbitrary walks, including repeated edges, already occur in [current-endpoint-response.md](current-endpoint-response.md), equations (5)–(6). That note's §5 already proves a long-path second-moment obstruction when \(J<1\), and §5b gives an endpoint-support obstruction for arbitrary nonnegative path mixtures. The present subset formula and its lower bound apply at every positive coupling; they are not claimed to improve the old numerical lower bound at the actual critical coupling. No new worm algorithm, dynamical limit theorem, first-order spatial rate, or conformal conclusion is claimed.

## 1. Conventions and the actual critical input

Let \(G=(V,E)\) be a finite connected graph with finite couplings \(J_e>0\), no external field, and current weights

\[
w_G(n)=\prod_{e\in E}\frac{J_e^{n_e}}{n_e!},
\qquad
Z_A(G)=\sum_{\partial n=A}w_G(n),
\qquad
\mu_A^G(n)=\frac{w_G(n)}{Z_A(G)}\mathbf1_{\{\partial n=A\}}.
\tag{1}
\]

Here \(A\) is even, \(g_A(G)=Z_A(G)/Z_\varnothing(G)\), and \(G_{xy}=g_{\{x,y\}}\). Connectedness and positive couplings make every even-source partition positive. These are the standard current normalization and spin-correlation identity in Aizenman–Duminil-Copin, [arXiv:1912.07973v4, §3.1, equations (3.1)–(3.5)](https://arxiv.org/html/1912.07973v4#S3.SS1). Every calculation below sums all nonnegative integer counts.

For an odd finite set \(P\), put \(A_x=P\mathbin\triangle\{x\}\) and \(f_x=g_{A_x}\). When the root avoids \(P\), this is \(A_x=P\cup\{x\}\). Keeping symmetric difference is necessary in the marked-root ensemble of §6, where the root is allowed to enter \(P\).

The infinite-volume statements concern the prescribed critical free nearest-neighbor state on \(\mathbb Z^3\), with \(J_e=J=\beta_c\), \(t=\tanh J\), and nearest-neighbor correlation \(g_{\rm nn}=G_{0,e_1}>0\). For finite fixed sources, \(\mu_A\) denotes the free-exhaustion current law. The input from [local-odd-cluster-source-channel.md](local-odd-cluster-source-channel.md), equations (6), (28), (34), and (35a), is

\[
\mu_{\{x\}\cup P}|_{E(S)}
\ \longrightarrow\
\mu_{x\infty}|_{E(S)}
\quad\text{in TV}
\tag{2}
\]

for every fixed finite edge window \(E(S)\), uniformly when a fixed odd number of distinct ports escape the window. For each fixed odd set \(B\),

\[
\frac{g_{B\cup P}}{g_{\{x\}\cup P}}
\longrightarrow\ell(B),
\qquad
\ell(\{y\})=1,
\qquad
\ell(B)\ge g_{B\triangle\{z\}}>0
\tag{3}
\]

for every fixed \(y,z\); the escaping ports eventually avoid all displayed local sets. The local current IIC used there is the one constructed in Panis, [arXiv:2406.15243v1, Theorem 3.1](https://arxiv.org/html/2406.15243v1#S3). No one-endedness assumption or statement about arbitrary unions of infinite currents is used below.

The source parity at every fixed vertex is a finite-coordinate event. Consequently

\[
\partial n=\{x\}\quad \mu_{x\infty}\text{-almost surely}
\tag{4}
\]

as a statement about all finite vertices: each vertex other than \(x\) is eventually not an escaping source, and the countable intersection of these probability-one parity events still has probability one. This does not assert that the IIC has a finite component.

## 2. The bounded parity score is an exterior density, followed by a kernel

Fix \(e=\{u,w\}\), write \(A'=A\triangle\{u,w\}\), and put

\[
J=J_e,\qquad
s_0=\cosh J,\quad s_1=\sinh J,\quad t=s_1/s_0,
\qquad
r=\frac{Z_{A'}}{Z_A}.
\tag{5}
\]

For a configuration \(m\) on \(E\setminus\{e\}\) that can occur under either source law, the parity \(q=q_A(m)\in\{0,1\}\) of the missing edge is fixed. It is determined, for example, by the required source parity at \(u\) and the other counts incident to \(u\). The required parity under \(A'\) is \(1-q\). The set of feasible exterior configurations is the same in the two laws.

Conditional on \(m\), the missing count has the complete law

\[
\rho_q(j)=\frac{J^j}{j!\,s_q}\mathbf1_{\{j\bmod2=q\}}.
\tag{6}
\]

The two exterior masses are \(w_{E\setminus e}(m)s_q/Z_A\) and \(w_{E\setminus e}(m)s_{1-q}/Z_{A'}\). Hence, with

\[
\Psi_e(n)=\frac{s_{1-q}}{s_q}
=t^{\,1-2(n_e\bmod2)},
\qquad
t\le\Psi_e\le t^{-1},
\tag{7}
\]

the exact Radon–Nikodym statement is

\[
\frac{d(\mu_{A'}|_{E\setminus e})}
     {d(\mu_A|_{E\setminus e})}(m)
=\frac{\Psi_e(q_A(m))}{r},
\qquad
E_{\mu_A}\Psi_e=r.
\tag{8}
\]

The notation on the right means that \(\Psi_e\) is recovered from the exterior parity, not that the deleted count is still observed.

Equation (8) is not a density between the two full current laws. Those laws have disjoint source-parity supports whenever \(u\ne w\). A full source move is obtained by tilting the original law by \(\Psi_e/r\), preserving every count off \(e\), and resampling \(n_e\) from \(\rho_{1-q}\). This kernel has exactly law \(\mu_{A'}\). Both zero and positive even counts occur in (6); replacing this operation by a bijective change \(n_e\mapsto n_e\pm1\) would not preserve these weights.

For \(A=A_u\), \(u,w\notin P\), define the fixed local score \(\xi_e=\Psi_e-1\). Then

\[
\boxed{\quad
\frac{f_w-f_u}{f_u}=E_{\mu_{A_u}}\xi_e.
\quad}
\tag{9}
\]

Thus the signed adjacent-root response is an expectation of a bounded fixed local function. The score's mean is a source-partition ratio; it is not a small full-law likelihood.

### Complete count marginal

Let \(p=\mu_A(n_e\text{ odd})\). From (7)–(8),

\[
p=\frac{t(r-t)}{1-t^2},
\qquad
1-p=\frac{1-tr}{1-t^2},
\qquad
t\le r\le t^{-1}.
\tag{10}
\]

Let \(\pi_J(j)=e^{-J}J^j/j!\), the Poisson law of mean \(J\), and define

\[
h_t(j)=
\begin{cases}
-t/(1-t),&j\text{ even},\\
1/(1-t),&j\text{ odd}.
\end{cases}
\]

Combining (6) and (10) gives the exact formula

\[
\boxed{\quad
\mu_A(n_e=j)=\pi_J(j)\bigl[1+(r-1)h_t(j)\bigr].
\quad}
\tag{11}
\]

The coefficients are nonnegative by the interval for \(r\) in (10). We use \(\|\nu-\mu\|_{\rm TV}=\sup_D|\nu(D)-\mu(D)|\). Since the conditional count law within either parity is unchanged, (11) implies

\[
\boxed{\quad
\|\mathcal L_{\mu_A}(n_e)-\pi_J\|_{\rm TV}
=\frac{t}{1-t^2}|r-1|.
\quad}
\tag{12}
\]

In particular, convergence of this one-edge marginal to Poisson and convergence of the adjacent source ratio to one are exactly equivalent, with a fixed proportionality constant.

There is a different answer for the law that forgets only the edge. Equation (8), with its actual two parity masses, gives

\[
\boxed{\quad
\|\mu_{A'}|_{E\setminus e}-\mu_A|_{E\setminus e}\|_{\rm TV}
=\frac{(1-tr)(r-t)}{r(1-t^2)}.
\quad}
\tag{13}
\]

Indeed the density in (8) takes the values \(t/r\) and \(t^{-1}/r\); using (10), half its absolute deviation from one is \((1-p)(r-t)/r\). This also covers the endpoint cases \(r=t\) or \(r=t^{-1}\), where the exterior laws coincide.

## 3. Local uniform integrability and the IIC marginal

For every \(\lambda\ge0\), (6) gives, uniformly in the finite volume and the source set,

\[
E_{\mu_A}e^{\lambda n_e}
\le
M_e(\lambda):=
\max\left\{
\frac{\cosh(J_e e^\lambda)}{\cosh J_e},
\frac{\sinh(J_e e^\lambda)}{\sinh J_e}
\right\}<\infty.
\tag{14}
\]

For a fixed nonempty finite edge set \(D\), Hölder's inequality gives

\[
E_{\mu_A}\exp\!\left(\lambda\sum_{e\in D}n_e\right)
\le
\prod_{e\in D}M_e(|D|\lambda)^{1/|D|}.
\tag{15}
\]

There is no independence assertion in (15). It provides uniform integrability for every fixed polynomial in these counts, including every fixed product of falling factorials.

At fixed finite sources, local free-box convergence and (14)–(15) pass the finite identities below to the infinite critical laws. After this passage, (2), (3), and the same uniform integrability pass fixed local identities to the IIC as the ports escape. The bound is for fixed \(D\) and fixed polynomial degree; no estimate uniform in a growing path or growing observation window is inferred. The one-edge infinite-volume argument was already recorded in [annealed-domain-mixing.md](annealed-domain-mixing.md), equations (O4)–(O5); (15) states the finite-set version needed here.

For an edge \(e=\{u,w\}\) incident to the IIC root, (3) gives \(r=f_w/f_u\to1\). Therefore (11) yields

\[
\boxed{\quad
\mathcal L_{\mu_{u\infty}}(n_e)=\operatorname{Poisson}(J),
\qquad
E_{\mu_{u\infty}}\xi_e=0,
\qquad
\operatorname{Var}_{\mu_{u\infty}}\xi_e
=\frac{(1-t)^2}{t}>0.
\quad}
\tag{16}
\]

The variance follows from the parity probabilities \(1/(1+t)\) and \(t/(1+t)\) and the two values \(t-1\), \(t^{-1}-1\) of \(\xi_e\). The full count has mean and variance \(J\).

These are individual edge marginals, not independence of the incident counts. In particular, (4) fixes the parity of their sum to be odd at the root; independent Poisson incident counts would not have that property.

For bounded cylinder functions of the counts off \(e\), (8) passes to the IIC using the bounded score and \(r\to1\). Equality of finite measures then extends from these cylinders to the full sigma algebra generated by all counts off \(e\). Thus

\[
\boxed{\quad
\frac{d(\mu_{w\infty}|_{\mathbb E\setminus e})}
     {d(\mu_{u\infty}|_{\mathbb E\setminus e})}
=\Psi_e,
\qquad
\|\mu_{w\infty}|_{\mathbb E\setminus e}
  -\mu_{u\infty}|_{\mathbb E\setminus e}\|_{\rm TV}
=\frac{1-t}{1+t}=e^{-2J}.
\quad}
\tag{17}
\]

Here \(\mathbb E\) is the infinite nearest-neighbor edge set, and again the right side is the exterior-parity function for the old root \(u\). The final TV identity is computed directly in the limiting laws, not from an unjustified limit of full-space TV distances. The laws retaining \(e\) remain mutually singular because their source parities differ. Equation (17) is consistent with the nonvanishing one-current cost already isolated in [odd-source-total-current-mixing.md](odd-source-total-current-mixing.md), §6; source-colored information near the moved root is different from total-current information outside a large window.

## 4. The factorial Palm identity and its IIC use

Let \(k:E\to\mathbb Z_{\ge0}\) have finite support. Put

\[
\partial k=\left\{v:\sum_{e\ni v}k_e\text{ is odd}\right\},
\qquad
W_k(n)=\prod_e\frac{(n_e)_{k_e}}{J_e^{k_e}},
\tag{18}
\]

where \((n)_j=n(n-1)\cdots(n-j+1)\), \((n)_0=1\), and \((n)_j=0\) for \(n<j\). For a bounded current observable \(F\),

\[
\boxed{\quad
E_{\mu_A}\!\left[W_k(n)F(n-k)\right]
=\frac{Z_{A\triangle\partial k}}{Z_A}
 E_{\mu_{A\triangle\partial k}}F(n).
\quad}
\tag{19}
\]

A term on the left is set to zero if some \(n_e<k_e\), so \(F\) need not be defined on negative counts. To prove (19), on the remaining terms use

\[
\frac{J_e^{n_e}}{n_e!}\,
\frac{(n_e)_{k_e}}{J_e^{k_e}}
=\frac{J_e^{n_e-k_e}}{(n_e-k_e)!}
\]

and change variables to \(n-k\). Its source set is \(A\triangle\partial k\). This proves the formula with complete weights and all normalizers. Repeated traversals require falling factorials; ordinary powers would not satisfy the identity. An additional independent current can be carried inside \(F\) without changing its law, but none is needed in this note.

For \(k=\mathbf1_e\), \(e=\{u,w\}\), and \(A=A_u\), (19) is the classical count-removal identity

\[
E_{\mu_{A_u}}\!\left[n_e F(n-\mathbf1_e)\right]
=J_e\,\frac{f_w}{f_u}\,E_{\mu_{A_w}}F(n).
\tag{20}
\]

Thus the density \(n_e/(J_e f_w/f_u)\) is a genuine probability tilt on the original source sector whose subsequent removal of one quantum has the target law. It is not a density of the untransformed target law on the original full-current space.

Equations (14)–(15) justify both the fixed-source infinite-volume passage and the IIC passage for bounded cylinder \(F\). In particular,

\[
\boxed{\quad
E_{\mu_{u\infty}}\!\left[n_e F(n-\mathbf1_e)\right]
=J_e E_{\mu_{w\infty}}F(n).
\quad}
\tag{21}
\]

Both sides are finite measures of total mass \(J_e\) when viewed as functionals of \(F\), so this equality extends to all bounded measurable current functions. The extension does not involve a global component event or an infinite path.

More generally, if \(k\) is the traversal multiplicity of a fixed finite walk from \(u\) to \(w\), then \(\partial k=\{u,w\}\) for distinct endpoints and is empty for a closed walk. Equations (19), (2), and (3) give

\[
\boxed{\quad
E_{\mu_{u\infty}}[W_k(n)F(n-k)]
=E_{\mu_{w\infty}}F(n),
\quad}
\tag{22}
\]

with \(w=u\) in the closed case. For a general finite \(k\), taking \(F=1\) in (19) and using the local odd response gives the exact moment formula

\[
E_{\mu_{u\infty}}W_k
=\ell\bigl(\{u\}\triangle\partial k\bigr).
\tag{23}
\]

The odd set on the right is always nonempty. Formula (23) does not assert a new full current limit with an arbitrary local odd source cluster. Such a limit is unnecessary for the moment computation.

Two walks with the same endpoints have equal first moments in each finite source law. Their factorial-weight difference has expectation exactly zero; the corresponding IIC expectation is also zero. A closed walk already has \(E_{\mu_A}W_k=1\) for every finite even source set \(A\). These cancellation identities are old consequences of (19). Their fixed-support uniform integrability does not make their weights small when the walks grow.

## 5. Exact subset moments and a long-path lower bound at all positive couplings

Let \(\gamma\) be a finite simple path, or a simple cycle, and write

\[
W_\gamma(n)=\prod_{e\in\gamma}\frac{n_e}{J_e}.
\]

Every edge is used once. For a subset \(S\subseteq\gamma\), \(\partial S\) is its parity boundary. Expanding \(n_e^2=(n_e)_2+n_e\) and applying (19) to each term proves

\[
\boxed{\quad
E_{\mu_A}W_\gamma^2
=
\sum_{S\subseteq\gamma}
 \left(\prod_{e\in S}J_e^{-1}\right)
 \frac{g_{A\triangle\partial S}}{g_A}.
\quad}
\tag{24}
\]

In the term indexed by \(S\), the factorial order is one on \(S\) and two on \(\gamma\setminus S\); its source boundary is therefore precisely \(\partial S\). This accounts for every term once, including \(S=\varnothing\).

GKS applied to the two spin monomials with index sets \(A\) and \(\partial S\) gives

\[
\frac{g_{A\triangle\partial S}}{g_A}\ge g_{\partial S}.
\]

Repeated use of GKS on the edge monomials \(\sigma_a\sigma_b\), \(e=\{a,b\}\in S\), gives

\[
g_{\partial S}
=\left\langle\prod_{e=\{a,b\}\in S}\sigma_a\sigma_b\right\rangle
\ge\prod_{e=\{a,b\}\in S}G_{ab}.
\tag{25}
\]

Repeated vertices cause the spin factors to cancel modulo two; no disjointness of these monomials is needed. Combining (24)–(25) yields the finite exact lower bound

\[
\boxed{\quad
E_{\mu_A}W_\gamma^2
\ge
\prod_{e=\{a,b\}\in\gamma}
\left(1+\frac{G_{ab}}{J_e}\right).
\quad}
\tag{26}
\]

All factors are strictly greater than one. The inequality holds at every positive coupling, in every finite connected graph, for every even source set. For an open path, \(E_{\mu_A}W_\gamma=g_{A\triangle\partial\gamma}/g_A\), so the variance is bounded below by the right side of (26) minus the square of this ratio. It should not be silently replaced by a mean-one variance statement in an arbitrary finite source sector.

In the actual critical IIC rooted at the initial endpoint \(u\), (23) gives \(E W_\gamma=1\). The exact limiting version of (24) is

\[
\boxed{\quad
E_{\mu_{u\infty}}W_\gamma^2
=
\sum_{S\subseteq\gamma}
 \left(\prod_{e\in S}J_e^{-1}\right)
 \ell\bigl(\{u\}\triangle\partial S\bigr).
\quad}
\tag{27}
\]

For each fixed path this follows from (15), (2), and (3). Alternatively, first pass (24) through free boxes at fixed sources and then let the ports escape. The bound \(\ell(\{u\}\triangle\partial S)\ge g_{\partial S}\) and (25) give

\[
\boxed{\quad
\operatorname{Var}_{\mu_{u\infty}}W_\gamma
\ge
\left(1+\frac{g_{\rm nn}}{J}\right)^{|\gamma|}-1.
\quad}
\tag{28}
\]

The same lower bound holds for a simple cycle in the critical current law with any fixed finite even source set, because its mean is already exactly one. A cycle need not pass through a marked source. Each path or cycle is finite before any limiting step, and (28) is then a statement for every such object; no exchange of an infinite-path and thermodynamic limit is being made.

The earlier support argument in [current-endpoint-response.md](current-endpoint-response.md), equations (16)–(17), gives \(E_{\mu_A}[(W_\gamma/r)^2]\ge r^{-1}J^{-|\gamma|}\) when \(J<1\), where \(r=g_{A\triangle\partial\gamma}/g_A\). When \(r=1\), as for a closed walk or after the fixed-endpoint IIC limit, its corresponding variance bound is \(J^{-|\gamma|}-1\). At the actual \(\beta_c\), this can be stronger than (28). The additions here are the exact subset formulas (24), (27), and the all-positive-coupling form (26), not a claim that the path obstruction itself was previously absent.

The consequence is limited but decisive for the proposed shortcut: the equality of endpoint or closed-cycle first moments cannot be accompanied by an unproved uniform \(L^2\) bound on the individual long-path transport weights. It does not rule out a specifically controlled signed combination, an event-specific covariance cancellation, or another geometric transport mechanism.

## 6. The finite ensemble with a marked root and its bond-flow identity

Fix an odd set \(P\subseteq V\). Enlarge the state space to all pairs

\[
\mathcal X_P=\{(x,n):x\in V,\ \partial n=P\triangle\{x\}\},
\qquad
\mathcal Z_P=\sum_{x\in V}Z_{P\triangle\{x\}},
\]

and define

\[
\pi_P(x,n)=\frac{w(n)}{\mathcal Z_P}
\mathbf1_{\{(x,n)\in\mathcal X_P\}}.
\tag{29}
\]

This is a finite normalizer, since \(V\) is finite and each current partition is finite. The marked-root marginal is

\[
\pi_P(x)=\frac{Z_{P\triangle\{x\}}}{\mathcal Z_P}.
\tag{30}
\]

The states with \(x\in P\) have the source set \(P\setminus\{x\}\); omitting them would change the dynamics and could introduce an absorbing-boundary term.

For a neighboring \(w\), \(e=\{x,w\}\), let \(q=n_e\bmod2\), and use (5)–(7) at this edge's coupling \(J_e\). At rate

\[
c_e(q)=\frac{s_{1-q}}{s_0+s_1}
=\frac{\Psi_e(q)}{1+\Psi_e(q)},
\tag{31}
\]

move the marked root to \(w\), keep all other counts, and choose the new edge count \(j\) from \(\rho_{1-q}\) in (6). The total rate is bounded on a finite graph. The move changes the current boundary by \(\{x,w\}\), so it preserves \(\mathcal X_P\).

For two states related by this move, put \(a=n_e\), \(b=n'_e\), and \(w_e(j)=J_e^j/j!\). The forward joint weight is exactly

\[
\pi_P(x,n)c_e(q)\rho_{1-q}(b)
=
\frac{w_{E\setminus e}(n)\,w_e(a)w_e(b)}
     {\mathcal Z_P(s_0+s_1)}.
\tag{32}
\]

The right side is unchanged when \(x,n,a,q\) and \(w,n',b,1-q\) are exchanged. This is full detailed balance, including the source normalizers and all integer counts. It is a direct marked-source balance calculation, not a new sampling algorithm.

Now write

\[
\chi_e=\frac{t_e}{(1+t_e)^2}.
\]

The two parity values in (31) satisfy \(c_e=\chi_e(1+\Psi_e)\). Applying (8) in the source sector \(A_x=P\triangle\{x\}\) therefore gives the unnormalized stationary flow across the marked bond:

\[
\boxed{\quad
Z_{A_x}E_{\mu_{A_x}}c_e
=\chi_e\bigl(Z_{A_x}+Z_{A_w}\bigr)
=Z_{A_w}E_{\mu_{A_w}}c_e.
\quad}
\tag{33}
\]

This equality holds on each individual bond. Summing these equal incoming and outgoing quantities gives zero for every root, identically, with no residual equation for the function \(x\mapsto Z_{A_x}\). In particular, stationarity does not yield a discrete harmonicity relation or a gradient estimate for \(f_x\).

The quantities \(E_{\mu_{A_x}}c_e\) are conditional stationary mean rates. The marked root alone need not be a Markov chain, since its next jump also depends on the retained current. Treating these averaged rates as if they were the transition rates of a fixed source-independent spatial walk would add an unproved assertion.

There is also a precise obstruction to using the IIC as a global density reference for this ensemble. The tail source set

\[
\partial n\triangle\{x\}=P
\tag{34}
\]

is invariant under every marked-root move. For an IIC current with its root marked, (4) makes this finite-vertex tail set empty. Finite-\(P\) currents and the IIC belong to different invariant source sectors. More directly, at any fixed \(p\in P\) distinct from the root, the source parity at \(p\) is one under \(\mu_{A_x}\) and zero under \(\mu_{x\infty}\). Their full current laws are mutually singular.

Forgetting the distant source locations and restricting to a fixed inner window is essential to (2). It does not produce a full-law Radon–Nikodym derivative, an \(L^2(\mu_{x\infty})\) perturbation, or a controlled spatial boundary energy for the marked-root process. A temporal Dirichlet-form cancellation for a root-moving interpretation would concern a different estimate unless such a spatial connection is supplied. No dynamical limit result is invoked here.

## 7. What is exactly centered, and where the first-order problem remains

For a fixed adjacent edge \(e=\{u,w\}\), the actual lattice identity is

\[
\boxed{\quad
\frac{f_w-f_u}{f_u}
=\int \xi_e\,d(\mu_{\{u\}\cup P}-\mu_{u\infty}),
\qquad
E_{\mu_{u\infty}}\xi_e=0.
\quad}
\tag{35}
\]

The new local source theorem makes (35) uniformly \(o(1)\) for each fixed odd number of escaping ports. Its one-edge content is also exactly quantified by (12). The nonzero variance in (16) and the TV cost in (17) show why a mean-zero local score cannot be treated as a vanishing local random variable or a small source-change likelihood.

For a mesh \(a\) and sources at distance comparable to \(a^{-1}\), a first-order response still involves

\[
\frac1a E_{\mu_{\{u\}\cup P_a}}\xi_e.
\tag{36}
\]

The existing convergence in (2) does not estimate this quantity. The required information is a first-order signed asymptotic of this expectation; a first derivative need not be zero. The Palm identities transport it exactly but do not provide the missing asymptotic. Individual long paths have the explicit second-moment growth above, and the finite marked-root balance collapses to (33) rather than a new spatial equation.

The established additions are the exact IIC one-edge law, the deletion-observation RN and TV formulas, the IIC use of the inherited multifactorial identities, the subset second-moment formula and its positive-coupling lower bound, and the explicit marked-root normalization and bond-flow tautology. They locate the limitation of this route without repeating the strong field projection in [fixed-odd-derivative-matching.md](fixed-odd-derivative-matching.md). They do not invalidate that projection or the already proved source-colored IIC theorem.

This file is a proof note. No mathematical checker, graph enumeration, or truncation experiment was run for this calculation, and no earlier frozen file or index was changed. The parent independently checked the one-edge and path formulas and supplied the strengthened \(G_e/J_e\) form of the product bound. A separate collaborator independently checked the finite edge-move detailed balance; that limited check is not represented as an independent review of the whole manuscript.
