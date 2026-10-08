# A local plaquette floor for retained-edge loss

Research date: 2026-10-08. Every retained response edge sharing an elementary plaquette with a deleted edge has a uniformly positive critical vacuum loss. A fixed positive current pattern proves the bound. The argument does not compare energy covariances under deletion of other couplings. Applied to the original complete stopping record, it identifies a local geometric contribution that every retained-edge observer must pay.

## Finite plaquette bound

Let \(G\) be a finite free subgraph of the cubic lattice, with every present coupling equal to \(\beta>0\). Let \(P\) be an elementary plaquette whose four edges are present, and let \(e=xy\) and \(f=uv\) be two distinct edges of \(P\). Write \(G_{G\setminus f}(x,y)\) for the covariance after deleting only \(f\). Then

\[
\boxed{
G_G(x,y)-G_{G\setminus f}(x,y)
\ge \beta^3e^{-40\beta}.}
\tag{P1}
\]

To prove this, vary only \(J_f=s\in[0,\beta]\), keeping all other present couplings at \(\beta\). Let \(Z(s)\) be the sourceless current normalizer. Pair-source switching gives the exact derivative identity

\[
\partial_sG_{G,s}(x,y)
=\frac1{Z(s)^2}
\sum_{\substack{\partial n=\{x,y\}\triangle\{u,v\}\\\partial m=\varnothing}}
w_s(n)w_s(m)\mathbf1_{\{x\not\leftrightarrow y\text{ in }n+m\}}.
\tag{P2}
\]

This is the covariance identity \(\partial_{J_f}G(x,y)=G_{xyuv}-G_{xy}G_{uv}\), with its connected switched contribution removed. It applies whether the two edges are adjacent or opposite on the plaquette.

Put \(S=V(P)\). In the positive sum (P2), retain only the following configurations:

* Set \(n_g=1\) on the two edges \(g\in E(P)\setminus\{e,f\}\).
* Set \(n_g=0\) on every other edge incident to \(S\).
* Set \(m_g=0\) on every edge incident to \(S\).
* On \(G\setminus S\), use any pair of sourceless currents.

The two prescribed unit edges have boundary \(\{x,y\}\triangle\{u,v\}\), because the whole plaquette has empty boundary. Removing \(e\) and \(f\) from the plaquette separates the endpoints of \(e\). Every crossing edge of \(S\) has been set to zero, so the required disconnection holds in the full summed current as well. The two unit-edge couplings stay equal to \(\beta\) throughout the interpolation. Consequently

\[
\partial_sG_{G,s}(x,y)
\ge \beta^2\left(\frac{Z_{G\setminus S}}{Z(s)}\right)^2.
\tag{P3}
\]

At most twenty cubic edges are incident to the four plaquette vertices: the degree sum is at most twenty-four, and the four plaquette edges are counted twice in that sum. Their total coupling is therefore at most \(20\beta\). Summing the four spins in \(S\) bounds the spin partition function by \(2^4e^{20\beta}\) times the partition function on \(G\setminus S\). Since a current normalizer equals the spin partition function divided by \(2^{|V|}\), the factors \(2^4\) cancel and give

\[
Z(s)\le e^{20\beta}Z_{G\setminus S}.
\]

Thus \(\partial_sG_{G,s}(x,y)\ge\beta^2e^{-40\beta}\). Integrating from zero to \(\beta\) proves (P1). The endpoint \(s=0\) is covered by the finite spin identity, or by continuity. No current multiplicity truncation or numerical comparison is used.

## Arbitrary deletion

Let \(F\) be any finite set of edges of the original homogeneous graph. If \(e\notin F\), \(f\in F\), and both belong to a present plaquette, ordinary GKS gives

\[
G_{G\setminus F}(e)\le G_{G\setminus f}(e).
\]

Therefore

\[
\boxed{
G_G(e)-G_{G\setminus F}(e)
\ge\beta^3e^{-40\beta}.}
\tag{P4}
\]

The order of this comparison matters: first restore all deleted edges other than \(f\), and only then apply the single-edge plaquette interpolation. In particular, the two unit edges in (P3) retain coupling \(\beta\), even if the original deletion set contained one or both of them. This avoids an unsupported monotonicity assertion about the derivative itself.

## Actual critical record

Use the prescribed homogeneous critical free state and the original four source profiles and normalization. For any fixed finite deletion \(F\), let \(G_{c,F}\) denote the covariance obtained by its bounded local deletion tilt. Define the set of distinct retained response edges

\[
\mathcal B_W^\square(F)
=\left\{e\in W\setminus F:
\begin{array}{l}
\text{there is an elementary plaquette }P\text{ with }e\in E(P),\\
\text{and some }f\in F\cap E(P)
\end{array}\right\},
\qquad B_W^\square(F)=|\mathcal B_W^\square(F)|.
\tag{P5}
\]

The edge \(f\) need not belong to the response window. An edge \(e\) is counted only once, even if several plaquettes or deleted edges qualify.

Take a free-box exhaustion containing \(F\) and the finitely many relevant plaquettes. The finite inequalities (P4) pass through local spin-moment convergence and the fixed deletion tilt. Hence, with

\[
t_c=\tanh\beta_c,\qquad a_c=\frac{t_c}{1-t_c^2},\qquad
c_\square=2a_c\beta_c^3e^{-40\beta_c}>0,
\]

the actual retained-edge vacuum loss satisfies

\[
\boxed{
\mathcal M_W^{\mathrm{ret}}(F)
=2a_c\sum_{e\in W\setminus F}[G_c(e)-G_{c,F}(e)]
\ge c_\square B_W^\square(F).}
\tag{P6}
\]

All other retained-edge terms are nonnegative. This proves the bound for every finite deterministic \(F\), before it is applied to a random query record.

Now let \(F\) be the almost surely finite complete charge-stopping record under the original critical law \(\zeta_0\). The pointwise bound applies to each record, regardless of the query order and of the observed residues. In particular, queried zero-residue edges contribute to (P5) in the same way as queried active edges. For every fixed source scale and finite response window,

\[
\boxed{
\mathbb E_{\zeta_0}\mathcal M_W^{\mathrm{ret}}(F)
\ge c_\square\mathbb E_{\zeta_0}B_W^\square(F).}
\tag{P7}
\]

Both quantities are bounded in terms of \(|W|\); no moment of the full query count is required. This uses the accepted actual stopping-record law and fixed-record spin limits, not a newly constructed infinite residual-current law.

## Refined observer and scope

The [refunded observer theorem](../work/queried-edge-cost-refund.md#retained-edge-observer) defines

\[
\mathfrak R_W(F)
=\min\{\mathfrak C_W^{(v)}(V(F)),\mathcal I_W^{(v)}(V(F))\}
-v_c|F\cap W|
\]

and proves \(\mathfrak R_W(F)\ge\mathcal M_W^{\mathrm{ret}}(F)\). Thus the same local floor applies to that explicit upper certificate:

\[
\boxed{
\mathfrak R_W(F)\ge c_\square B_W^\square(F),
\qquad
\mathbb E_{\zeta_0}\mathfrak R_W(F)
\ge c_\square\mathbb E_{\zeta_0}B_W^\square(F).}
\tag{P8}
\]

This identifies a concrete remaining mechanism: controlling the retained loss requires controlling unqueried response edges next to queried plaquettes. A query policy can change the distribution of this boundary, but cannot avoid the pointwise cost of a boundary edge once it occurs. The result does not identify \(B_W^\square(F)\) with the query count; for example, its definition vanishes when every response edge is queried. No unsupported relation between these two counts is used.

No source-scale estimate for the mean plaquette boundary, no upper bound on \(\sqrt{\tau_R}\,\mathbb E|F\cap W_R|\), and no asymptotic obstruction to the full refunded certificate is established. The original profiles, thermal window, and staircase are unchanged. The finite pattern and normalization were independently checked during development; the [complete actual-file review](retained-plaquette-cost-floor-review.md) separately passed (P1)–(P8), the switching event and constant, deletion order, critical passage, and observer scope. No numerical experiment, navigation edit, or commit was used.
