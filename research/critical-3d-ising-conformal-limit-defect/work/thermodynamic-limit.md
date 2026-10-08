# Thermodynamic limit in a signed critical background

## Result and scope

At the fixed lattice spacing, every deterministic nearest-neighbor sign assignment \(\eta_e\in\{-1,+1\}\) on \(\mathbb Z^3\) defines a unique zero-field Gibbs measure at the homogeneous ferromagnet's critical inverse temperature \(\beta_c\). This includes an infinite twist sheet, without a periodicity, finite-support, or randomness assumption. Finite-volume free and prescribed-boundary measures converge locally along every exhaustion. The conclusion is a corollary of known theorems, not a new uniqueness theorem.

The argument also applies to dimensionless couplings \(\kappa_e\) satisfying \(|\kappa_e|\le\beta_c\). It gives a boundary-sensitivity and clustering modulus uniform over all these couplings. It gives no decay rate, continuum defect limit, or non-Gaussianity conclusion.

## Source and normalization

* C. M. Newman, [Disordered Ising systems and random cluster representations](https://math.nyu.edu/faculty/newman/disordered_ising_systems.pdf), Theorem 2, printed pp. 253–255: uniqueness for the absolute-coupling ferromagnet transfers to each deterministic signed coupling assignment. Its common-mixture identity is (3.3), the spin-product boundary bound is (3.5), and the generalized signed FK comparison is (3.2). Equations (1.1) and (1.4), p. 248, use \(p_e=1-e^{-\beta_N|J_e|}\) and exponent \((\beta_N/2)\sum_eJ_e\sigma_x\sigma_y\), with unordered edges. Thus the present convention is \(\kappa_e=\beta_NJ_e/2\); for \(\kappa_e=\beta_c\eta_e\), choose \(\beta_N=2\beta_c\), \(J_e=\eta_e\).
* M. Aizenman, H. Duminil-Copin, and V. Sidoravicius, [Random Currents and Continuity of Ising Model's Spontaneous Magnetization](https://arxiv.org/pdf/1311.1937), arXiv:1311.1937v3: equations (1.1)–(1.2), pp. 2–3, use the present unordered-edge convention. Conditions C1–C4, p. 3, hold for homogeneous unit nearest-neighbor coupling. Corollary 1.4 and the nearest-neighbor example, p. 8, together with Theorem 1.2, p. 6, give \(m^+(\beta_c)=0\) and critical uniqueness in dimension three. The required random walk is simple random walk on \(\mathbb Z^3\), which is transient; nearest-neighbor coupling is reflection positive. Equivalently, the infrared denominator in (1.17) behaves as \(|p|^2\), whose reciprocal is locally integrable in three dimensions.

Only the homogeneous comparison model uses ferromagnetic positive association or reflection positivity. Neither property is assumed for the signed spin measure. The detailed arguments below derive the transfer, its local consequences, and the treatment of changing sign patterns.

## Specification

For a finite \(\Lambda\subset\mathbb Z^3\), put

\[
\partial\Lambda=\{y\notin\Lambda:\exists x\in\Lambda,\ |x-y|_1=1\}.
\]

Given \(\tau\in\{\pm1\}^{\partial\Lambda}\), define

\[
\gamma_{\Lambda,\kappa}^{\tau}(\sigma)
=\frac1{Z_{\Lambda,\kappa}^{\tau}}
\exp\!\left[
\sum_{\{x,y\}\subset\Lambda}\kappa_{xy}\sigma_x\sigma_y
+\sum_{\substack{x\in\Lambda,\ y\in\partial\Lambda\\x\sim y}}
\kappa_{xy}\sigma_x\tau_y\right].
\tag{1}
\]

The first sum is over nearest-neighbor unordered edges. Free boundary means omitting the second sum. A Gibbs measure satisfies the DLR equation with this kernel in every finite \(\Lambda\). Bounded nearest-neighbor couplings make every kernel a continuous function of finitely many exterior spins. No infinite-volume Hamiltonian or infinite exponential insertion is required.

For \(A\subset\Lambda\), let \(\phi_{\Lambda,c}^{\mathrm w}\) be the homogeneous wired ferromagnetic FK measure with \(q=2\) and \(p_c=1-e^{-2\beta_c}\), on internal edges and edges to \(\partial\Lambda\). Define

\[
q_\Lambda(A)=\phi_{\Lambda,c}^{\mathrm w}(A\longleftrightarrow\partial\Lambda),
\qquad
m_\Lambda^+(x)=\gamma_{\Lambda,\beta_c}^{+}(\sigma_x).
\tag{2}
\]

The event in (2) means that at least one vertex of \(A\) connects to the boundary. The Edwards–Sokal spin assignment gives

\[
q_\Lambda(A)\le\sum_{x\in A}m_\Lambda^+(x).
\tag{3}
\]

For fixed finite \(A\), the right side tends to zero when \(\Lambda\) exhausts \(\mathbb Z^3\). Indeed, each fixed box eventually lies in \(\Lambda\), ferromagnetic plus magnetization decreases when the domain grows, and the box limit is the vanishing critical spontaneous magnetization.

## Common-mixture bound

For two prescribed boundary conditions, and also when either boundary condition is free,

\[
\left\|\gamma_{\Lambda,\kappa}^{b}|_A-
\gamma_{\Lambda,\kappa}^{b'}|_A\right\|_{\mathrm{TV}}
\le q_\Lambda(A)
\le\sum_{x\in A}m_\Lambda^+(x),
\qquad |\kappa_e|\le\beta_c.
\tag{4}
\]

Here total variation is \(\sup_B|\mu(B)-\nu(B)|\), and the same internal couplings are used in both kernels. In particular, for a bounded real observable \(F\) supported in \(A\),

\[
|\gamma_{\Lambda,\kappa}^{b}(F)-\gamma_{\Lambda,\kappa}^{b'}(F)|
\le\operatorname{osc}(F)q_\Lambda(A)
\le2\|F\|_\infty\sum_{x\in A}m_\Lambda^+(x).
\tag{5}
\]

Here is the coupling argument, including the extra conditioning property needed beyond stochastic domination. Give a nonzero coupling its sign \(\eta_e\) and parameter \(p_e=1-e^{-2|\kappa_e|}\). Its joint spin-bond factor is

\[
e^{\kappa_e\sigma_x\sigma_y}
=e^{|\kappa_e|}\left[(1-p_e)+p_e\mathbf1\{\sigma_y=\eta_e\sigma_x\}\right].
\tag{6}
\]

An occupied cluster has fixed relative spin signs. A cluster not fixed by the boundary has one independent fair root spin. Inconsistent occupied cycles or boundary-relative signs have zero weight. Previously exposed open edges induce a partition with relative signs on its blocks; prescribed boundary spins initially form one such block. A compatible unsigned upper model wires at least these blocks together.

To see the comparison under this general conditioning, first suppose the edge parameters coincide. Relative to the upper ferromagnetic FK law, the signed density is proportional to

\[
\mathbf1_{\mathrm{compatible}}\,2^{k_{\theta}(\omega)-k_{\theta'}(\omega)},
\tag{7}
\]

where the lower boundary partition \(\theta\) refines the upper one \(\theta'\). Compatibility is a decreasing event. The difference in component counts in (7) cannot increase on adding an edge: an edge that joins two upper components also joins two lower components, whereas an edge can join lower components already wired together above. Thus (7) is decreasing. Positive association of the upper FK law yields stochastic domination. For \(p_e\le p_c\), the additional density factor has the form

\[
\prod_e r_e^{\omega_e},\qquad
r_e=\frac{p_e/(1-p_e)}{p_c/(1-p_c)}\le1,
\tag{8}
\]

up to a positive constant; this is decreasing as well. Zero parameters mean forcing those edges closed, or follow by continuity. This proves the conditional comparison needed during exploration, including weakened couplings.

Start at \(\partial\Lambda\) and expose the upper wired cluster one edge at a time. Choose the next unexamined edge incident to its currently discovered vertices by a fixed ordering. At each step the conditional lower open probability is at most the conditional upper probability by (7)–(8); use a common uniform random variable to couple their outcomes. The two lower models, if both are present, can use that same upper exploration. Their revealed open partitions remain refinements of the upper partition. Adaptive sampling preserves the respective marginal laws: conditional on each full exploration history, the next-coordinate kernel has the required own-model marginal, and backward induction over the remaining edges verifies the completed marginal.

At the stopping time, let \(C^{\mathrm w}\) be the discovered upper boundary cluster inside \(\Lambda\), and put \(R=\Lambda\setminus C^{\mathrm w}\). Every crossing edge from \(R\) to its complement was revealed closed in the upper and both lower models. No edge with both endpoints in \(R\) was examined. Conditional on the exploration history, the lower spin-bond law in \(R\) is therefore exactly the signed free law with the original internal couplings. It has no dependence on the initial boundary spins or on the revealed history beyond \(R\). Consequently the two lower models can use an identical free sample on \(R\).

Free boundary is included by assigning parameter zero to all lower edges crossing \(\partial\Lambda\), while retaining the upper wired model. On the unexplored \(R\), the same internal free law is again left behind. This device does not assert that a free-boundary spin law is a mixture of fixed-boundary spin laws at the same volume.

Writing \(w_\Lambda(R)=\phi_{\Lambda,c}^{\mathrm w}(\Lambda\setminus C^{\mathrm w}=R)\), the resulting identity for the \(A\)-marginal is

\[
\gamma_{\Lambda,\kappa}^{b}|_A
=\sum_{R\supset A}w_\Lambda(R)\gamma_{R,\kappa}^{\mathrm f}|_A
+q_\Lambda(A)\rho_A^b.
\tag{9}
\]

The first term is the same subprobability measure for all \(b\), with mass \(1-q_\Lambda(A)\); \(\rho_A^b\) is a probability measure when \(q_\Lambda(A)>0\). Subtracting (9) proves (4)–(5). This is the common-mixture mechanism of Newman's (3.3), with its law-level statement and dominated-magnitude extension made explicit.

## Uniqueness and exhaustion

Existence follows by compactness of \(\{\pm1\}^{\mathbb Z^3}\): extend finite-volume measures arbitrarily outside their domains and extract a local weak subsequence. For every fixed \(U\), all sufficiently large domains contain \(U\cup\partial U\), so their conditional kernel on \(U\) is exactly (1). Multiplying the DLR equation by a local exterior observable and passing to the limit proves the DLR equation for the subsequential limit, since all its integrands depend on finitely many spins.

If \(\mu\) and \(\nu\) are two Gibbs measures for the same \(\kappa\), their \(A\)-marginals are mixtures of the kernels \(\gamma_{\Lambda,\kappa}^{\tau}|_A\). Formula (9) gives the same subprobability part to every component in both mixtures, hence

\[
\|\mu|_A-\nu|_A\|_{\mathrm{TV}}\le q_\Lambda(A)\longrightarrow0.
\tag{10}
\]

Equality on every finite marginal proves uniqueness. Denote the state by \(\mu_\kappa\), or by \(\mu_\eta\) when \(\kappa_e=\beta_c\eta_e\). Every subsequential finite-volume limit is this state, so the whole sequence converges along any exhaustion, including nonnested exhaustions for which every finite set is eventually contained. Fixed boundary conditions may vary arbitrarily with the domain. Convex mixtures of such boundary conditions are covered too. Free boundary is covered by the same compactness and local-DLR argument. This is a thermodynamic-volume limit at fixed lattice spacing.

## Uniform clustering

Let \(F\) be supported on finite \(A\subset U\), and let bounded \(G\) depend only on spins outside finite \(U\). For an infinite-volume Gibbs state, or a finite-volume state whose domain contains \(U\cup\partial U\), conditional expectation gives

\[
X:=\mathbb E_\kappa[F\mid\sigma_{U^c}]
=\gamma_{U,\kappa}^{\sigma_{\partial U}}(F).
\]

By (5), the range of \(X\) has length at most \(2\|F\|_\infty q_U(A)\). Since \(G\) is exterior-measurable,

\[
\begin{aligned}
|\operatorname{Cov}_\kappa(F,G)|
&=|\mathbb E_\kappa[(X-\mathbb E_\kappa X)G]|\\
&\le2\|F\|_\infty\|G\|_\infty q_U(A)\\
&\le2\|F\|_\infty\|G\|_\infty
\sum_{x\in A}m_U^+(x).
\end{aligned}
\tag{11}
\]

For \(B_r(x)=\{y:|y-x|_1\le r\}\) and \(U=B_r(A)=\bigcup_{x\in A}B_r(x)\), ferromagnetic domain monotonicity bounds every \(m_U^+(x)\) by \(m_{B_r(0)}^+(0)\). Therefore, whenever \(\operatorname{supp}G\cap B_r(A)=\varnothing\),

\[
\boxed{\quad
|\operatorname{Cov}_\kappa(F,G)|
\le2\|F\|_\infty\|G\|_\infty |A|\,
m_{B_r(0)}^+(0)\xrightarrow[r\to\infty]{}0.
\quad}
\tag{12}
\]

The convergence is uniform over all signed or weakened backgrounds \(|\kappa_e|\le\beta_c\), with no bound on the support size of \(G\) beyond its displayed sup norm. In a finite domain the claimed comparison requires the indicated neighborhood to remain inside the domain. Inhomogeneous backgrounds need not be translation invariant; (12) is decay with spatial separation, not an assertion of translation symmetry.

For two signed edge observables \(X_e=\eta_e\sigma_x\sigma_y\) and \(X_f=\eta_f\sigma_u\sigma_v\), a separation as in (12) gives \(|\operatorname{Cov}(X_e,X_f)|\le4m_{B_r(0)}^+(0)\). This continues to hold under interpolation that only weakens or reverses the couplings within \([-\beta_c,\beta_c]\). Thus separated local shape responses lose correlation at fixed mesh, uniformly in the sheet. There is no decay exponent here: summing these bounds over a line with a diverging number of edges, or differentiating a proposed continuum defect free energy, requires a further estimate.

## Stability of the sign background

Suppose \(\eta^{(n)}_e\) is eventually equal to \(\eta_e\) for every fixed edge. Then

\[
\mu_{\eta^{(n)}}\longrightarrow\mu_\eta
\quad\text{locally, without subsequence extraction.}
\tag{13}
\]

For a proof that also displays uniformity, fix \(A\subset U\). Once the couplings agree on all edges with at least one endpoint in \(U\), the conditional kernels on \(U\) coincide. Their infinite-volume \(A\)-marginals have the same common part in (9), so

\[
\|\mu_{\eta^{(n)}}|_A-\mu_\eta|_A\|_{\mathrm{TV}}
\le q_U(A).
\tag{14}
\]

Choose \(U\) large to make this arbitrarily small, then choose \(n\) large enough for local agreement. The same proof applies to free or prescribed-boundary finite-volume approximants with locally stabilizing couplings and domains exhausting the lattice. Thus finite approximations to an infinite sheet converge whenever their signed edge pattern stabilizes locally. No control of a rescaled sheet as \(a\downarrow0\) follows from (13).

The later [growing-observation comparison](cylinder-observation-transfer.md) uses the simultaneous coupling above to bound Hamming transport by \(\sum_{x\in A}m_U^+(x)\). Marginal finite energy then gives the stronger entropy estimate \(D(P_A\Vert Q_A)+D(Q_A\Vert P_A)\le24\beta_c\sum_{x\in A}m_U^+(x)\) for locally agreeing specifications. Combined with the finite-cylinder scalar fidelity bound, it supplies an explicit growing-interior-observation continuity theorem for the actual infinite softened line. The buffer and shrinking parameter difference remain part of that statement.

## Gauge covariance and local deformation

Let \(g:\mathbb Z^3\to\{\pm1\}\) be any fixed function, with no finite-support assumption, and put

\[
(T_g\sigma)_x=g_x\sigma_x,
\qquad \eta'_{xy}=g_x\eta_{xy}g_y.
\]

Substitution in (1) gives

\[
(T_g)_*\gamma_{\Lambda,\eta}^{\tau}
=\gamma_{\Lambda,\eta'}^{g\tau}.
\]

It gives the same statement for free boundary. The pushforward of a DLR state for \(\eta\) is a DLR state for \(\eta'\), so uniqueness proves

\[
(T_g)_*\mu_\eta=\mu_{\eta'},
\qquad
\mu_{\eta'}\!\left(\prod_{x\in A}\sigma_x\right)
=\left(\prod_{x\in A}g_x\right)
\mu_\eta\!\left(\prod_{x\in A}\sigma_x\right).
\tag{15}
\]

Changing a branch surface is consequently a gauge change precisely when its changed edge signs form such a coboundary. In the full cubic lattice, two sign patterns with identical plaquette holonomies have this property: define \(g_x\) by the product of their sign ratio along a path from a fixed origin to \(x\). Elementary plaquette moves generate finite lattice cycles, making that product path independent. This uses the full simply connected cubic cell complex; a punctured domain or a torus can have additional holonomy sectors. Moving the physical defect changes plaquette frustration and is generally not covered by (15).

For a finite edge set \(D\), flip \(\eta\) on \(D\) to obtain \(\eta^D\), and define

\[
R_D(\sigma)=\exp\!\left[-2\beta_c\sum_{e=xy\in D}\eta_e\sigma_x\sigma_y\right].
\]

The exact infinite-volume change-of-coupling formula is

\[
\mu_{\eta^D}(O)=\frac{\mu_\eta(OR_D)}{\mu_\eta(R_D)}.
\tag{16}
\]

Indeed, multiplying \(\mu_\eta\) by this positive bounded density changes every finite conditional kernel by exactly the altered interactions, including a flipped edge crossing that finite region's boundary. The tilted law is therefore Gibbs for \(\eta^D\), and uniqueness identifies it. Its denominator lies in \([e^{-2\beta_c|D|},e^{2\beta_c|D|}]\). For any exhaustion containing the endpoints of \(D\), local convergence implies that the finite-volume partition-function ratio converges to \(\mu_\eta(R_D)\), and normalized local expectations converge to (16).

This gives unambiguous thermodynamic local-deformation ratios even in an infinite-sheet background. An entire infinite sheet still has no asserted global Radon–Nikodym density with respect to the undefected state; (1) and uniqueness define it directly.

## Relation to the bulk target

For \(\eta\equiv+1\), the state obtained above is exactly the critical free-boundary state specified in [the input problem](../input/problem.md). For nonconstant \(\eta\), this result provides a canonical fixed-mesh defect background, exhaustion independence, gauge covariance, and uniform clustering of bounded local probes. The raw-moment comparison in [the signed FK calculation](fk-domination.md) can consequently be passed to these states by local limits and, at a fixed mesh, absolutely summable truncation.

These statements resolve a prerequisite for studying infinite twist lines and local deformations. They do not provide a scaling exponent, tightness at the required normalization, full-sequence mesh convergence, renormalized defect free energy, conformal covariance, or a strict non-Gaussian lower bound. The new work in this note is the explicit application and transferred consequences for the unit's defect setup; the underlying uniqueness and signed-FK mechanism are established literature.
