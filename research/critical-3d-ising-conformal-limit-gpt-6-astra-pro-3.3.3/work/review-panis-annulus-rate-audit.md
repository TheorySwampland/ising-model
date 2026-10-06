# Independent review of the Panis annulus rate audit

Reviewed 2026-10-06. Read the complete final [panis-annulus-rate-audit.md](panis-annulus-rate-audit.md), SHA-256 `f635b5f59661df322ece69f4f5fed33cfadf58667152312aa47ddf9f4e9c8a17`, including its stronger rooted-record theorem (R1)–(R3), and directly reopened [Panis, arXiv:2406.15243v1](https://arxiv.org/html/2406.15243v1), Proposition 2.5, Theorem 2.4, and the relevant proof in §5. The stated critical comparisons and their scope pass. No mandatory correction is needed.

## Source event and limiting scope

Panis's (5.12) concerns an arbitrary crossing component. Figure 4 and (5.14) explicitly retain loop connections after the backbone part is separated. Equations (5.18)–(5.21) leave a sourceless deleted-graph crossing term, bounded using FK and qualitative absence of an infinite critical cluster. These are correctly distinguished from a distinguished source component.

Our bound is at exactly \(\beta_c\), whereas Panis's theorem also quantifies uniformly on a near-critical interval. The proposed replacement concerns the critical inner-crossing part, not the entire theorem. The note uses only the domination justified by Proposition 2.5 in its outer-annulus argument. It does not rely on the apparent equality to conditional FK at the start of Panis's (5.25), or the apparent interchange of annulus labels in (5.23), (5.26).

## Complete rooted records

The stronger theorem (R1) is valid for complete single-current components, not merely their restrictions to a fixed box. Write \(C=C_u\) for the distinguished union component used by the already established exchange coupling. All edges crossing \(C\) have zero count in both original currents, hence also in the transformed sourced current. Outside \(C\), the transformed sourced current agrees exactly with the original vacuum current.

On \(C\cap S=\varnothing\), any support path starting in \(S\) must remain outside \(C\) in either current. The entire collection of components rooted in \(S\) therefore has the same vertices and counts in both currents. Its zero incident edges agree too: exterior ones are shared, and edges from the record into \(C\) are zero in both. The coupling probability of distinct records is thus at most \(Q(C\cap S\ne\varnothing)\). Rooted switching and a union bound give exactly (R1), with the convention \(\mathrm{TV}=\sup_E|\mu(E)-\nu(E)|\) and no factor two.

The record map is measurable because each connectivity statement is a countable union of finite-path events and individual counts are measurable coordinates. Applying this map to the already proved infinite-volume coupling needs no continuity of the record map under finite-volume exhaustion. Finiteness of the specified single-current components also follows from their established critical FK domination, with conditioning on a positive-probability pair event when sources are present. The finite-graph version requires neither a power bound nor criticality.

Taking \(S=\partial\Lambda_n\), every crossing event \(\mathcal A(n,R)\) is a measurable function of the same record, for all \(R>n\). Thus the total-variation estimate holds uniformly over all outer radii, including radii depending on the source locations. The minimum distance from \(S\) to either source is at least \(m-n\), giving \(Cn^2(m-n)^{-1/191}\). This proves (R2) and its specialization (R3) with \(R=m\), without an intermediate observation radius. There is no assumption that the component providing the crossing contains a source.

The limitation concerning an additional independent current is essential and correct. That extra current can have positive edges crossing \(C\); a path in the union can then enter the changed region and return to a root outside it. Equality of the two single-current rooted records consequently does not imply equality of the corresponding records or connection events after adding that extra current. In particular (R1) does not supply the four-source union comparison still needed for the conformal mechanism.

## Localization and the surface factor

For \(n<r\), any finite path from \(\partial\Lambda_n\) to \(\partial\Lambda_r\) can be stopped on its first visit to the outer boundary. Its initial segment then lies in \(\Lambda_r\). Hence \(\mathcal A(n,r)\) is genuinely measurable on the edges with both endpoints in \(\Lambda_r\), even when the original connectivity event was expressed globally. Similarly \(\mathcal A(n,m)\subset\mathcal A(n,r)\) for \(n<r<m\). This does not require identifying which component provides the path.

Under the reviewed exterior-exchange coupling, the transformed \(uy\)-current and the original vacuum current agree on every edge in \(E(\Lambda_r)\) whenever \(C_u\cap\Lambda_r=\varnothing\). Applying the local event implication yields the first inequality in (2).

The source condition \(\|u\|_\infty,\|y\|_\infty\ge m>r\) puts both sources outside the observation box. A finite path in \(C_u\) from \(u\) to any point of \(\Lambda_r\) must first hit \(\partial\Lambda_r\). Thus
\[
Q(C_u\cap\Lambda_r\ne\varnothing)
\le\sum_{z\in\partial\Lambda_r}Q(z\in C_u).
\]
For every such \(z\), both source distances are at least \(m-r\). The uniform rooted bound therefore applies with no assumption on \(\|u-y\|\), and the boundary has \(O(r^2)\) vertices. This checks the exponent and surface factor in (2); a volume-sized union bound is unnecessary.

The same coupling in fact bounds total variation of the entire count law on \(E(\Lambda_r)\) by this surface expression. Accordingly the proof is not merely a comparison of the distinguished component: every local crossing configuration, including source-free components, is represented by the vacuum law on the good coupling event. The vacuum probability on the right is indispensable.

For fixed \(n\), \(v_0(n,r)\to0\) follows from the already established critical FK domination and no infinite cluster. The two-step choice of \(r\), then \(m\), is valid. With integer-rounded \(r=m^\alpha\), \(0<\alpha<1/382\), the explicit error is \(O(m^{2\alpha-1/191})\) and vanishes. There is still no explicit modulus for \(v_0(n,m^\alpha)\), and no uniform assertion when the inner radius also grows follows from this argument.

## The positive vacuum event

Let \(K=V(\gamma)\), with \(\gamma\) a simple finite path. With all incident edges zero, the finite vacuum partition sum on the remaining vertices is \(Z_{\Lambda\setminus K}^{\varnothing}\). Assigning count two to each edge of \(\gamma\), while keeping every other edge incident to \(K\) zero, changes this weight by
\[
\prod_{e\in\gamma}\frac{\beta_c^2}{2!}.
\]
Every source parity remains even, including the two path endpoints. No additional source partition function or factor of two appears. The ratio of the two cylinder probabilities is therefore exactly \((\beta_c^2/2)^{|\gamma|}\). Fixed-hole convergence and positivity of the zero-edge cylinder give (3) in the infinite law.

This cylinder implies the annulus crossing, so the fixed-annulus vacuum probability is strictly positive. Local total variation gives the first limit in (4); the rooted surface bound gives the second. It follows that no universal constant times the distinguished source-hit probability can upper-bound all such fixed-annulus crossing probabilities as the sources recede. This countercheck concerns fixed radii. It supplies no positive lower bound uniform in a growing outer radius.

The estimate (5) uses the correct two-vacuum switching probability \(G(z-w)^2\). Its last infrared bound stays of constant order for fixed \(n\) and large \(r\), so it is inadequate to produce a decay rate. The marked-connection identity (6) has the correct source toggles: both currents acquire \(\{z,w\}\). The general switching identity first holds in finite volume; its free critical extension uses the already established infinite-current switching and finite-component framework. A function of the union current stays unchanged during switching. There is no conversion here to the \((\varnothing,uy)\) ensemble.

## Remaining limitations

For the outer event, current-to-conditioned-FK domination gives
\[
\mu_{xu}(\mathcal A(M,N))
\le \phi_{\beta_c}(\mathcal A(M,N))/G(x-u).
\]
With \(x,u\in\Lambda_M\), the critical lower bound implies \(G(x-u)^{-1}\le CM^2\) for \(M\ge1\), as claimed. It does not estimate the remaining FK event.

The exterior-observation parity obstruction is also exact: if all edges incident to the far source \(y\) lie in the observed exterior, the \(xy\)-current has odd incident parity there and the vacuum has even parity. Their restrictions are mutually singular. This does not obstruct comparison of \(xy\) with \(x'y\), which has the same far-source parity; it only excludes the proposed intermediate comparison with the vacuum on that whole exterior.

The targeted argument proves quantitative comparison of entire rooted single-current records and simplifies one critical annulus comparison while preserving a genuine unestimated vacuum remainder. It gives neither a quantitative first-current exterior mixing modulus nor a special-conformal Ward cancellation. These conclusions follow from the proof itself, not from a finite regression calculation.
