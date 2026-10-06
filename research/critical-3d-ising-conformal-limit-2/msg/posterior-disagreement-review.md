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
