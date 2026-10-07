# Boundary comparison review

Status: independent check of the boundary-coupling interface, 2026-10-08. The finite-volume total-variation claim passes. The construction must explore the dominating boundary cluster before sampling the common interior; an arbitrary monotone coupling does not establish the required conditional interior law.

The common-mixture and uniform-clustering sections of [the primary thermodynamic note](../work/thermodynamic-limit.md) were subsequently reviewed once in their written form. Verdict: valid. Equations (4)–(9) correctly handle the stopped exploration, common interior, weakened parameters, and free boundary. Equations (11)–(12) use a valid conservative factor \(2\), which can be retained without revision. The optional sharper covariance estimate below is not needed for that note's conclusions. No error or missing mathematical hypothesis was found in those reviewed sections.

## Source

Charles M. Newman, [Disordered Ising Systems and Random Cluster Representations](https://math.nyu.edu/faculty/newman/disordered_ising_systems.pdf), Theorem 2, printed pp. 253–255, establishes that uniqueness of the associated ferromagnet implies uniqueness for any deterministic real interactions. Equation (3.2) compares signed random-cluster measures with partially wired ferromagnetic measures; (3.3) gives the shared mixture over free interior regions. Equation (3.5) states the resulting monomial bound. The quantitative total-variation form below follows by applying the shared mixture to indicators, or by the explicit simultaneous construction below.

Newman's Hamiltonian convention has a factor \(1/2\), so his \(p_b=1-e^{-\beta|J_b|}\) must be translated. For spin weights \(\exp(\sum_e K_e\sigma_x\sigma_y)\), use \(p_e=1-e^{-2|K_e|}\).

## Claim

Let \(\Lambda\) be finite, with external vertex boundary \(B=\partial\Lambda\), and let \(A\subseteq\Lambda\). Fix deterministic zero-field signed dimensionless couplings \(K_e\) on edges internal to \(\Lambda\). Choose nonnegative comparison couplings \(K_e^*\ge |K_e|\) on internal edges and bounds \(K_e^*\) on boundary edges. Let \(\mu_1,\mu_2\) be signed Ising measures with these same internal couplings, arbitrary deterministic fixed boundary spins, and boundary-edge couplings whose absolute values are bounded by \(K_e^*\). Setting some or all boundary-edge couplings to zero is allowed; in particular either measure can have free boundary conditions.

Write \(\phi_{\Lambda,K^*}^{\mathrm w}\) for the wired ferromagnetic \(q=2\) random-cluster measure on internal and boundary edges, with parameters \(p_e^*=1-e^{-2K_e^*}\). Then, with \(d_{\mathrm{TV}}(\nu,\nu')=\sup_D|\nu(D)-\nu'(D)|\),

\[
d_{\mathrm{TV}}((\mu_1)_A,(\mu_2)_A)
\le q_{\Lambda,A}
:=\phi_{\Lambda,K^*}^{\mathrm w}(A\leftrightarrow B)
\le\sum_{x\in A}\langle\sigma_x\rangle_{\Lambda,K^*}^{+}.
\]

Equivalently, every bounded \(F\) depending on spins in \(A\) obeys

\[
|\mu_1(F)-\mu_2(F)|\le\operatorname{osc}(F)q_{\Lambda,A}
\le2\|F\|_\infty q_{\Lambda,A}.
\]

Here \(\operatorname{osc}(F)=\max F-\min F\). The bound is uniform in the signed internal coupling pattern but compares boundary choices for the same internal pattern. It does not compare two different defect patterns throughout \(\Lambda\).

## Construction

For a fixed boundary assignment, the signed Edwards–Sokal bond weight is the Bernoulli bond weight times \(2^{k_0(\omega)}\mathbf1_{U}(\omega)\), where \(k_0\) counts clusters not meeting the pinned boundary and \(U\) is compatibility of all occupied signed constraints with the boundary assignment. Compatibility is a decreasing event: removing occupied constraints preserves it.

During sequential edge revelation, open revealed bonds contract vertices with their prescribed relative signs, while closed revealed bonds are deleted. Boundary spins can be represented by a single initial block carrying prescribed relative signs. Suppose each signed revealed configuration is edgewise below the revealed ferromagnetic configuration. Its induced partition then refines the ferromagnetic partition. On the remaining edge set, the signed conditional bond law is dominated by the ferromagnetic conditional bond law. Indeed, its density relative to the latter is proportional to

\[
\mathbf1_U(\omega)\,2^{k_{\mathrm s}(\omega)-k_{\mathrm F}(\omega)}
\prod_e r_e^{\omega_e},
\qquad
r_e=\frac{p_e/(1-p_e)}{p_e^*/(1-p_e^*)}\le1.
\]

Each factor is decreasing. For the cluster-count factor, adding an edge either merges both partitions' components, merges neither, or merges only signed components; refinement excludes merging only ferromagnetic components. Thus \(k_{\mathrm s}-k_{\mathrm F}\) cannot increase. The partially wired ferromagnetic measure is FKG, giving the conditional stochastic domination. Edges with \(p_e^*=0\) can simply be removed, and \(p_e=0<p_e^*\) gives the allowed decreasing factor \(\mathbf1_{\{\omega_e=0\}}\).

Now start the upper explored vertex set at \(B\). Query a deterministically selected unexamined edge incident to the currently discovered upper cluster. For that edge, couple its upper Bernoulli conditional occupation probability \(q\) and its two signed conditional probabilities \(q_1,q_2\le q\) using the same uniform variable. An upper open edge adds its endpoint to the explored set. Continue until no unexamined edge is incident to this set. The selected edge order depends only on the revealed upper configuration; all three conditional probabilities are those of their own target measures under their own revealed histories.

The construction is justified recursively on the number of unexamined edges: after a coupled edge decision, apply the same construction to the corresponding conditional target measures. This preserves each target marginal even though the query order is adaptive. A generic Strassen coupling supplies only edgewise domination and is insufficient for the next step.

At termination let \(C\subseteq\Lambda\) be the explored upper boundary cluster and \(R=\Lambda\setminus C\). Every edge incident to \(B\cup C\) has been queried, while every edge entirely inside \(R\) remains unqueried. Every edge from \(R\) to \(B\cup C\) is upper-closed and hence closed in both signed models. Given the full joint exploration history, the conditional target bond laws of both signed models on \(R\) are therefore the same signed free-boundary law with couplings \(K|_{E(R)}\). All exterior factors, pinned clusters, and boundary compatibility constraints factor out. Sample this remaining signed bond configuration once and use it in both lower models. The upper remaining configuration has its ferromagnetic free law on \(R\); if global edgewise domination is desired, couple it monotonically to this shared signed sample.

Finally sample the signed Edwards–Sokal spins, using the same fair orientation coin for each shared cluster in \(R\). Its relative spin signs agree because the internal couplings agree. Exterior signed clusters have their respective conditional orientations; no open edge connects them to \(R\). Thus the two spin configurations agree at every vertex of \(R\). The upper marginal is the wired ferromagnet, so the probability of disagreement somewhere in \(A\) is at most \(\phi^{\mathrm w}(A\leftrightarrow B)\). The union bound and the Edwards–Sokal identity \(\phi^{\mathrm w}(x\leftrightarrow B)=\langle\sigma_x\rangle^+\) finish the claim.

This also proves the common-mixture statement without ambiguity about conditioning on a random region: for either boundary choice, conditional on \(R\) the spins in \(R\) have the same signed free law. It is the stopped exploration construction, followed by the common completion, that establishes this assertion.

## Covariance consequence

Let \(\mu\) be a signed zero-field Gibbs measure, finite or infinite, for the same coupling bounds. Let \(F\) be supported in \(A\subseteq\Lambda\), and let \(G\) be bounded and measurable outside \(\Lambda\). The DLR conditional expectation \(H=\gamma_\Lambda F\) obeys

\[
\operatorname{osc}(H)\le\operatorname{osc}(F)q_{\Lambda,A}.
\]

Since \(\operatorname{Cov}_\mu(F,G)=\operatorname{Cov}_\mu(H,G)\), the elementary bounded-variable covariance inequality yields

\[
|\operatorname{Cov}_\mu(F,G)|
\le\frac14\operatorname{osc}(F)\operatorname{osc}(G)q_{\Lambda,A}
\le\|F\|_\infty\|G\|_\infty q_{\Lambda,A}.
\]

The elementary inequality follows from Cauchy–Schwarz and \(\operatorname{Var}(X)\le\operatorname{osc}(X)^2/4\). Thus the proposed coarser constant \(2\|F\|_\infty\|G\|_\infty\) is safe, but unnecessary. No decay exponent follows without a quantitative ferromagnetic boundary-connectivity estimate.

## Limit

If the comparison ferromagnet has a unique infinite-volume Gibbs measure at the specified couplings, then for each fixed finite \(A\), \(q_{\Lambda,A}\to0\) along an exhaustion. Consequently all fixed and free signed boundary approximations have the same local limit, uniformly over their boundary choices. For homogeneous upper coupling \(K^*\equiv\beta_c\), the sign pattern can be arbitrary and infinite; a finite-support defect hypothesis is unnecessary for this thermodynamic conclusion. Critical uniqueness of that ferromagnet is a separate input and is not supplied by the coupling itself.

This is a fixed-lattice thermodynamic statement. It supplies neither a rate as the support \(A\) grows with mesh refinement nor a continuum defect renormalization or conformal limit.
