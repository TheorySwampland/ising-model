# A local floor for retained-edge loss

Research date: 2026-10-08. Every retained response edge sharing an elementary plaquette with a queried edge contributes a uniformly positive amount to the actual critical deletion loss. This provides a necessary geometric cost for the refunded observer. It does not by itself control the boundary's source-scale size.

## Plaquette comparison

In a finite free cubic subgraph, give every present edge coupling \(\beta>0\). If distinct edges \(e=xy\) and \(f=uv\) belong to one present elementary plaquette, then
\[
\boxed{G_G(e)-G_{G\setminus f}(e)\ge\beta^3e^{-40\beta}.}
\tag{1}
\]
Indeed, vary only \(J_f=s\in[0,\beta]\), and let \(Z(s)\) be the sourceless current normalizer. Pair-source switching gives
\[
\partial_sG_{G,s}(e)
=Z(s)^{-2}\sum_{\substack{\partial n=\{x,y\}\triangle\{u,v\}\\\partial m=\varnothing}}
w_s(n)w_s(m)\mathbf1_{\{x\not\leftrightarrow y\text{ in }n+m\}}.
\]
Put unit current in \(n\) on the other two plaquette edges and zero on every other edge incident to its four vertices \(S\). Put \(m=0\) on all edges incident to \(S\), leaving arbitrary two vacuum currents outside. This pattern has the required sources and disconnection, for adjacent as well as opposite edges. Its weight is \(\beta^2Z_{G\setminus S}^2\).

At most twenty cubic edges meet \(S\). Summing its four spins and using the current normalization gives \(Z(s)\le e^{20\beta}Z_{G\setminus S}\). Thus \(\partial_sG_{G,s}(e)\ge\beta^2e^{-40\beta}\), and integration proves (1).

For any deletion set \(F\) with \(e\notin F\), \(f\in F\), GKS gives \(G_{G\setminus F}(e)\le G_{G\setminus f}(e)\). Therefore (1) still lower-bounds the loss caused by \(F\). Restoring all other deleted edges first ensures that the two unit-edge couplings remain \(\beta\) in the comparison. No monotonicity of energy covariance is assumed.

## Critical record and observer

For a finite response window \(W\) and finite deletion set \(F\), let
\[
\mathcal B_W^\square(F)
=\{e\in W\setminus F:\text{ some elementary plaquette contains }e
\text{ and an edge of }F\},
\quad B_W^\square(F)=|\mathcal B_W^\square(F)|.
\]
Each retained edge is counted only once, and its queried witness edge may lie outside \(W\). Fixed-record critical free exhaustion and the local deletion tilt pass (1) to the prescribed state. With
\[
t_c=\tanh\beta_c,\qquad a_c=\frac{t_c}{1-t_c^2},\qquad
c_\square=2a_c\beta_c^3e^{-40\beta_c}>0,
\]
one obtains
\[
\boxed{
\mathcal M_W^{\mathrm{ret}}(F)
=2a_c\sum_{e\in W\setminus F}[G_c(e)-G_{c,F}(e)]
\ge c_\square B_W^\square(F).
}
\tag{2}
\]
Here \(G_{c,F}\) is the critical covariance after deleting \(F\).

Apply (2) to the almost surely finite complete charge-stopping record under the original four-profile critical law \(\zeta_0\). Queried zero residues count as deleted edges, and the inequality holds for every query order. The [refunded observer](queried-edge-cost-refund.md#retained-edge-observer) satisfies \(\mathfrak R_W(F)\ge\mathcal M_W^{\mathrm{ret}}(F)\), so
\[
\boxed{
\mathbb E_{\zeta_0}\mathfrak R_W(F)
\ge\mathbb E_{\zeta_0}\mathcal M_W^{\mathrm{ret}}(F)
\ge c_\square\mathbb E_{\zeta_0}B_W^\square(F).
}
\tag{3}
\]
All quantities are bounded at fixed \(W\); no moment of the full queried set or infinite residual-current law is needed.

## Scope and verification

The result identifies a local cost that remains after the exact queried-edge refund. It does not identify the plaquette boundary with the query count: its definition vanishes if every response edge is queried. No source-scale bound for its mean, upper bound for the retained loss or \(\sqrt{\tau_R}\mathbb E|F\cap W_R|\), or asymptotic obstruction to the full refunded certificate is claimed. The source profiles, normalization, thermal window, and staircase remain fixed.

The later [query geometry and retained-cost theorem](query-retained-cost.md) adds a deterministic crossing tradeoff and an actual-law comparison \(\mathbb E B_W^\square\ge(\kappa/108)\mathbb E|F\cap W^{\mathrm{deep}}|\), with explicit positive \(\kappa\). An auxiliary inner band at the exact original staircase then yields \(\mathbb E\mathcal M_{W_R}^{\mathrm{ret}}\ge c\log R/\tau_R\) in the unchanged target window. This is a lower bound at the guaranteed contact scale, with no upper cost estimate or conclusion about the sign of the full refunded bracket.

The [complete source](../msg/retained-plaquette-cost-floor.md) and [independent actual-file review](../msg/retained-plaquette-cost-floor-review.md) pass the switching event, normalization, deletion order, critical passage, and distinct-edge count. The [canonical addendum](../msg/retained-plaquette-cost-floor-review.md#canonical-consolidation-addendum) passes this complete consolidation and its original-law scope. No numerical experiment, shared-navigation edit, or commit was used.
