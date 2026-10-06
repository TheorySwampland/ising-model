# Posterior disagreement review

Date: 2026-10-06. Independent mathematical review of [Bayesian pinning and disagreement geometry](posterior-disagreement-obstruction.md). Scope: its finite posterior representation, Bayesian normalization, native two-pin obstruction, and infinite-volume strictness argument.

**Verdict: pass.** The note rules out the two stated replacement laws. It does not establish or disprove the desired macroscopic slab-screening estimate.

## Representation check

The map from an ordered replica pair to \((D,\zeta_D,\eta_{D^c})\) is bijective. Edges crossing between \(D\) and \(D^c\) cancel, the surviving edge couplings double, and the field vanishes on \(D\). Thus Eq. (2) has the correct two partition factors and no extra power of two. With exact pins, \(D\cap A=\varnothing\); including pinned-to-pinned edges in both partition functions makes Eq. (3) exact.

The replica covariance identity is

\[
\operatorname{Cov}(U,V\mid\mathcal Y)
=\frac12\mathbb E[(U(\sigma)-U(\tau))(V(\sigma)-V(\tau))\mid\mathcal Y].
\]

Each difference is twice its \(\zeta\)-sum. Hence the factor in Eq. (4) is \(2\), including repeated-site contributions. The free disagreement-spin system has couplings \(2J\), so its FK edge parameter is \(1-e^{-4J}\). The connectivity expression retains every coefficient \(w_xv_y\); it is a weighted sum of connectivity probabilities.

For Bayesian reveals, the common pin value has law \(\mu_A\). Summing Eq. (5) over either replica recovers \(\mu\); summing over both gives one. Multiplying Eq. (3) by \(Z_\Lambda^b(J)/Z_\Lambda(J,0)\) gives precisely Eq. (6), with one inverse constrained partition function remaining. The conditional disagreement-spin factor is independent of the record and survives this average.

For Gaussian records, the density of \(h=s\sigma+\sqrt{s}Z\) relative to the centered Gaussian law is \(\exp(h\cdot\sigma-\frac12\sum s_i)\). Averaging over \(\sigma\) proves Eq. (7). Combining it with two posterior densities leaves one inverse \(Z_\Lambda(J,h)\), as stated.

## Two-pin check

For \(A=\{i,j\}\), the normalization of the agreement-only event is

\[
\mathbb P_{\mu\otimes\mu}(\sigma_A=\tau_A)
=\sum_b\mu_A(b)^2=\frac{1+g^2}{4}.
\]

This gives the two different common-pin laws used in Eq. (13). The three-spin marginal yields Eq. (12); direct squaring gives both disagreement probabilities, and their difference factors exactly as printed.

For nonadjacent pins, conditioning the remaining replica spins leaves only linear terms from the original energies. Since

\[
(1+g b_i b_j)^{-1}
=(1-g^2)^{-1/2}\exp[-\operatorname{arctanh}(g)b_i b_j],
\]

the conditional odds ratio is \(((1-g)/(1+g))^2<1\). This is a violation of the conditional FKG lattice condition. The note does not infer an unproved failure of every form of unconditional association.

## Native strictness check

The shortest native witness uses \(x=0\), \(i=-e_1\), and \(j=e_1\) in symmetric free boxes. Reflection gives \(a=b=h>0\), and Eq. (13) becomes

\[
d_{\mathsf B}(0)-d_{\mathsf L}(0)
=\frac{g h^2(1-g)}{(1+g)(1+g^2)}>0.
\]

Griffiths monotonicity gives \(h\geq\tanh\beta_c\); GKS gives \(g\geq h^2\). The single-site Gibbs conditional expectation has absolute value at most \(\tanh(6\beta_c)\), which proves \(g\leq\tanh(6\beta_c)<1\). These bounds are uniform in the outer free box, so the strict witness persists in the critical cubic free-state limit. The conditional two-pin odds ratio also passes directly through the local Gibbs specification.

The one-site event \(x\in D\) therefore disproves stochastic domination of the Bayesian disagreement subset by the agreement-only disagreement subset. This is the precise comparison rejected; no conclusion about every macroscopic cross-source comparison follows.

## Wording check

The final elementary path argument uses only a lower bound of order \(\varepsilon/a\) on crossing length. Its resulting exponent is of order \(\alpha\varepsilon a^{2-p}\). A particular path can be longer; the argument supplies no bound excluding that possibility. The author has made this distinction explicit.

## Shape extension review

Additional independent review on 2026-10-06: the complete shape extension, equations (15)–(23), passes after the incorporated conventions defining \(c_S=0\) off \(\{A\subset S\}\) and requiring positive finite couplings in the strict path witness. This is a separate check of the shape marginal; the earlier antiferromagnetic conditional interaction in the joint-spin law does not establish it.

The Bayesian normalization in (15) is correct. Conditional on an independent-replica shape containing the pins, the common pin value has distribution \((1+c_Sb_ib_j)/4\). Summing its ratio to the original pin marginal gives \(4(1-gc_S)/(1-g^2)\). An independent normalization check is

\[
\mathbb E_{\rho_0}\mathbf1_{\{A\subset S\}}=\frac{1+g^2}{4},
\qquad
\mathbb E_{\rho_0}\!\left[\mathbf1_{\{A\subset S\}}c_S\right]=\frac g2.
\]

The second identity follows by expanding the two agreement indicators under independent replicas and multiplying by \(\sigma_i\sigma_j\). These identities make the total mass of (15) exactly one.

On the five-vertex path, the products of the four forest partition functions give equality in (16). Only the union agreement graph connects the pins. Its additional factor \(1-g\prod_e\tanh(2J_e)\) therefore makes the lattice determinant strictly negative. Conditioning the middle agreement coordinate leaves exactly that positive two-bit table, whose covariance is negative. This argument proves a lattice-condition failure and a conditional association failure, without presuming an unconditional association failure.

The finite cubic plane witness also has the stated exact factorization. Its disagreement components lie in opposite half-boxes, while each agreement insertion attaches a two-edge pendant chain to the same plane vertex. Summing the inserted chain spins gives the multiplier \(2\cosh^2(2\beta_c)\) relative to its isolated pin, independently of the rest of the agreement graph. When both chains are present their endpoint correlation is \(\tanh^4(2\beta_c)\).

The finite-cylinder construction was checked separately against the cubic nearest-neighbor geometry. For \(W=[-4,0]\times[-2,2]^2\), the sites \(i=-2e_1\) and \(x=-e_1\) are interior, \(0\) belongs to its vertex boundary, and \(y=e_1,j=2e_1\) are exterior. The prescribed disagreement neighbors do not conflict with the agreement shell or pins. The all-agreement shell blocks every disagreement edge between the interior and exterior. Each pin has all agreement neighbors removed until its toggle is inserted; each inserted toggle has exactly its pin and \(0\) as agreement neighbors.

Consequently the \(x\)-dependent disagreement partition factor is entirely interior, and its agreement attachment contributes only a constant factor. This proves factorization of the prior \(x,y\) table even after summing every unspecified exterior shape coordinate. The induced pin correlation is exactly \(c_*uv\), independent of that exterior. The Bayesian table (21) follows. For any positive two-bit table, its covariance is its normalized lattice determinant; substitution gives precisely (22), including its denominator and negative sign.

The infinite-volume passage uses a fixed finite cylinder, not conditioning on agreement across an infinite plane. For every one of its four toggle extensions, choose compatible local assignments in both replicas with the same pin values. The original single-site finite-energy lower bound gives a positive probability for each such assignment, uniformly in the outer free box. Formula (5) divides the independent-replica probability by a pin marginal at most one, preserving a positive lower bound. Hence all four cylinder probabilities stay positive. Their convergence follows from the prescribed finite-spin free-state convergence and positive limiting pin marginals. The conditional odds ratio passes to the limit, and \(g\ge\tanh^4\beta_c>0\) preserves strictness.

Finally, differentiating the normalized table under the tilt \(e^{tu}\) gives \(\frac{d}{dt}\mathbb E_t[v\mid C]\big|_{t=0}=\operatorname{Cov}(u,v\mid C)\). Thus (23) has the correct normalization and proves the claimed failure of local agreement monotonicity under this coordinate conditioning.

The extended verdict is limited to log-supermodularity, conditional association, and the stated conditional tilt. Unconditional positive association of the averaged shape law is not settled. No stochastic comparison or macroscopic screening conclusion is inferred from this finite-coordinate obstruction. Exploratory searches for an unconditional association counterexample are not used as evidence for these proved statements.
