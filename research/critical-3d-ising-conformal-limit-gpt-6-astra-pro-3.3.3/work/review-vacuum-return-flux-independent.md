# Independent check of the vacuum return-flux reconstruction

Reviewed 2026-10-06. Read the complete [review-vacuum-return-flux.md](review-vacuum-return-flux.md), SHA-256 `d89a688de55cdcdae11e86f0eea5f9c87f34ac46b1403111f2b7a3b02af62c0c`. Independently reopened van Engelenburg–Garban–Panis–Severo, [arXiv:2510.23423v1](https://arxiv.org/html/2510.23423v1), Definition 5.6, the backbone definitions and properties around (5.13)–(5.17), the stopped-prefix computation (5.50)–(5.58), and Lemma 6.1 with (6.3)–(6.10). The mixed-domain switching statement and its source conventions were also checked.

**Verdict:** (F1)–(F10) are valid with the explicitly chosen crossing-first exploration order and the stated finite-graph and infinite-free-state conventions. The backbone endpoint issue is real, and the special order repairs the precise cut actually used. The resulting three-dimensional bound remains variational; no decay rate for its vacuum flux term follows from this proof. No mandatory correction remains.

This review derives the finite identities from their partition sums rather than treating the source paper's displayed formulas or the preceding audit's verdict as sufficient evidence.

## 1. Exploration order and the admissible cut

The source's exploration is edge self-avoiding and stops at the first visit to its target. It may revisit other vertices. These are different properties.

Order all edges crossing \(S\) before all edges internal to \(S\). Suppose the first exit is the odd edge \(uv\), with \(u\in S\). If \(u\) had been visited earlier, \(uv\) could not already have been explored: an explored odd edge is traversed when first selected, which would have caused an earlier exit. Thus it would still have been an available odd edge on that earlier visit. Its priority over every internal edge would again force an earlier exit. This contradiction proves that \(u\) has not previously been visited.

Consequently \(\gamma\), the prefix ending at \(u\), is a first-target backbone from \(0\) to \(u\). The extended prefix \(\delta=\gamma\circ(uv)\) first visits \(v\) because \(v\notin S\). Both endpoint conventions needed for the factorization are therefore satisfied. Other vertices of \(\gamma\) may still repeat; the argument does not silently require vertex self-avoidance.

If \(u=0\), the preceding statement means the exit occurs immediately and \(\gamma\) is empty. Its weight is one. If the actual source target is \(x_\ell=v\), the stopped prefix is already the full backbone; the same formulas use the empty remaining source set.

The diagnostic in the reviewed note is correct. On a stem, a four-cycle attached at \(u\), and an exit, choose the cycle edges before the exit. An odd current on all six edges has sources at the stem start and exit endpoint. Its exploration goes around the cycle and returns to \(u\) before exiting. Its full six-edge weight, with \(t=\tanh\beta\), is
\[
t^6/(1+t^4).
\]
At \(t=1/3\) this equals \(1/738\). The prefix ending at the *second* visit to \(u\) is impossible for the first-target \(0\)-to-\(u\) exploration and has backbone weight zero. Thus arbitrary later-return cutting is not valid under that definition. The special order suffices; the bound itself is independent of which order proves it.

## 2. Partition-sum normalization: (F2) and (F3)

Let \(K(\delta)\) include every traversed edge and every earlier tested even edge. For a fixed consistent oriented trail and order, this is a fixed edge set. The event of that exploration imposes odd parity on each traversed edge and even parity on the other explored edges.

Removing the explored current changes the source set by the two endpoints of \(\delta\); repeated intermediate vertices have even total trail degree. Summing the explored multiplicities therefore gives
\[
P_\delta=
\prod_{e\in\delta}\sinh J_e
\prod_{e\in K(\delta)\setminus\delta}\cosh J_e.
\]
For a full backbone with the two endpoint sources, the residual current on \(H=G\setminus K(\delta)\) is sourceless. Since the \(Z\)'s are current partition sums, there is no extra factor \(2^{|V|}\). Direct summation gives
\[
\rho_G(\delta)=P_\delta Z_H^\varnothing/Z_G^\varnothing,
\]
which is (F2).

For a prefix from \(0\) to \(v\) of a \(0x\)-current, the remaining source set is \(vx\). Conditional on the explored parity event, its residual law is exactly \(\mu_H^{vx}\). The independent second current is neither explored nor restricted as a law. Its restriction appears only inside the event \(E\). Thus
\[
Q_G^{0x,0x}(\Gamma^S=\delta,E)
=P_\delta\,\frac{Z_H^{vx}}{Z_G^{0x}}\,
Q_{H,G}^{vx,0x}(E).
\]
Multiplication by \(G_G(0,x)=Z_G^{0x}/Z_G^\varnothing\) and substitution of (F2) give exactly (F3). This independently checks every partition-function factor.

If a residual source partition sum vanishes, retain the unnormalized sum identity. There is no need to assign a probability measure to a zero partition function. For \(v=x\), the residual source set is empty and \(G_H(v,v)=1\), as stated.

## 3. Monotonicity and exit weight: (F4)

The derivative argument in the note is valid for an edge not traversed by the backbone.

- For \(e\notin K(\delta)\), both \(H\) and \(G\) contain it, and differentiating the logarithm of (F2) gives
  \[
  G_H(e)-G_G(e)\le0.
  \]
  This is ordinary entrywise GKS monotonicity under adding ferromagnetic couplings.
- For \(e\in K(\delta)\setminus\delta\), the derivative is
  \[
  \tanh J_e-G_G(e)\le0.
  \]
  Comparing with the graph consisting only of edge \(e\) gives the latter inequality.

Edge deletion is obtained by decreasing its coupling to zero. At zero, testing an unused even edge and omitting it entirely give the same remaining exploration with the inherited order. Its \(\cosh 0\) factor is one. This identifies the limiting formula with the backbone weight in the deleted graph, rather than merely an algebraic limit on an unchanged edge list.

At the now-legitimate first visit to \(u\), the explored sets split into the prefix's explored edges and the continuation's explored edges in the remaining graph. Their parity factors and partition ratios telescope:
\[
\rho_G(\gamma\circ(uv))
=\rho_G(\gamma)\rho_{G\setminus\overline\gamma}((uv)).
\]
Delete all unused edges outside \(S\) in the first factor, and all edges other than \(uv\) in the second. The resulting bounds are respectively \(\rho_S(\gamma)\) and \(\tanh\beta\). Hence
\[
\rho_G(\gamma\circ(uv))\le\beta\rho_S(\gamma).
\]
Summing the admissible first-exit prefixes can only decrease the full backbone sum \(\sum_{\gamma:0\to u\ {\rm in}\ S}\rho_S(\gamma)=G_S(0,u)\). This proves (F4), including disconnected choices of \(S\): unreachable \(u\)'s simply have zero terms.

## 4. First switching and event inclusion: (F5)

Partition \(\{0\leftrightarrow T\}\) according to the largest connected boundary label \(x_\ell\). Switching the pair \(0,x_\ell\) in the two sourceless currents inserts the factor
\[
(Z_G^{0x_\ell}/Z_G^\varnothing)^2=G_G(0,x_\ell)^2.
\]
In the switched configuration, connection to \(x_\ell\) is automatic, because a current with those two sources connects them. The exclusion of all larger boundary labels depends only on the total current and is preserved. This proves (F5).

After fixing \(\Gamma^S=\delta\), its odd edges connect \(0\) to \(v\) in the original total current. If \(v\) connected inside \(H\) to a forbidden later boundary label, the original total current would connect \(0\) to that label. Consequently \(E_\ell(0)\) implies \(E_{\ell,H}(v)\). Only an inclusion is used. Restricting to \(H\) may destroy additional connections.

The original source target \(x_\ell\) lies outside \(S\). Therefore every source-dependent exploration has the same stopping rule before the first exit, independently of \(\ell\). For each fixed geometric \(\delta\), both \(\rho_G(\delta)\) and \(H\) are independent of \(\ell\). Impossible continuations are zero unnormalized terms. This is what permits the subsequent last-hit summation with a common measure.

## 5. Mixed-domain switching: (F6) and (F7)

The initial pair has laws \(\mu_H^{vx_\ell}\) and \(\mu_G^{0x_\ell}\). Its first current guarantees a path from \(v\) to \(x_\ell\) **inside \(H\)**. Toggle the colors along such a path, using only common edges in \(H\). The resulting sources are \((\varnothing,0v)\); outside \(H\), the second current is unchanged.

The total current restricted to \(H\), and hence the event \(E_{\ell,H}(v)\), is preserved. Reversing the switch requires the indicator of connection \(v\leftrightarrow x_\ell\) inside \(H\). The normalized identity is therefore
\[
\frac{Z_H^{vx_\ell}Z_G^{0x_\ell}}{Z_H^\varnothing Z_G^\varnothing}
Q_{H,G}^{vx_\ell,0x_\ell}(E_{\ell,H}(v))
=
\frac{Z_G^{0v}}{Z_G^\varnothing}
Q_{H,G}^{\varnothing,0v}
(v\leftrightarrow x_\ell\ {\rm in}\ H,\ E_{\ell,H}(v)),
\]
which is exactly (F6). The connection indicator cannot be enlarged to a path using arbitrary edges of \(G\) in this identity. The second law still lives on \(G\), not on \(H\).

For fixed \(\delta\), the events on the final right side, summed over \(\ell\), partition the event that the \(H\)-restricted component of \(v\) reaches \(T\). Their sum is a probability at most one. The \(0v\)-current may connect its sources through deleted edges and need not reach \(T\) through \(H\), so equality to one is unjustified. This verifies (F7) and the required inequality correction.

Combining (F7) with (F4) proves (F1). The assumption \(\beta>0\) avoids undefined nonempty-source laws; at \(\beta=0\), both the one-arm event and the flux are zero and the bound holds directly.

## 6. Infinite free state and the variational bounds

For fixed \(L\), connection from \(0\) to \(\partial\Lambda_L\) is a cylinder event on the edges of \(\Lambda_L\): any connecting path can be stopped at its first boundary hit. Local convergence of the finite free current laws, including the two independent copies, therefore passes the left side of (F1). For a fixed finite \(S\), its correlations remain fixed and only finitely many full-graph two-point correlations occur on the right. Their free limits give the infinite-volume inequality. This is done before optimizing over \(S\). No random deleted domain or unbounded backbone must be passed through a limit.

For a single vacuum current to cross from \(\partial\Lambda_n\) to \(\partial\Lambda_R\), there is some \(z\in\partial\Lambda_n\) with a path to a vertex at distance at least \(R-n\) from \(z\). Adding an independent vacuum current preserves that path. Stop at its first hit of the sphere of radius \(R-n\) about \(z\), apply (F1) to \(z+S\), and use translation invariance. The union bound over the \(O(n^2)\) starting vertices proves
\[
v_0(n,R)\le|\partial\Lambda_n|\mathcal J_*(R-n).
\]
For each integer \(R-n\ge1\), the possible \(S\subset\Lambda_{R-n-1}\) form a finite nonempty collection, so taking the infimum after the limiting inequality causes no interchange problem. The case \(R=n+1\) simply permits \(S=\{0\}\). This verifies both inequalities in (F9).

The independently reviewed complete-rooted-record comparison for remote sources adds
\[
C_\kappa n^2(m-n)^{-\kappa},
\qquad 0<\kappa<1/3,
\]
at \(R=m\), giving (F10). It is a single-current rooted event, so no unsupported extra-current coupling is invoked.

The variational term is not estimated by (F10). For a cube of radius comparable to \(L\), replacing both correlations by the full-space three-dimensional infrared bound gives \(O(L^2)\) boundary edges times \(O(L^{-1})O(L^{-1})\), merely \(O(1)\). The actual domain correlation \(G_S(0,u)\) is the missing information. The source paper's high-dimensional domain-selection theorem is not imported into dimension three.

## 7. Source corrections and final scope

The reviewed reconstruction retains all necessary corrections: the final step of source (6.8) is an inequality; the second graph in (6.9) stays \(G\); the paths in the application corresponding to (6.10) stay inside \(S\); and the stopped remaining source label is \(vx_\ell\), not the earlier vertex \(u\). The crossing-first choice supplies the additional endpoint qualification needed by the stated first-target backbone convention.

These issues do not refute the source lemma. The independently derived finite identities above prove the needed version and its infinite-free-state consequence. The result supplies an exact domain-dependent target for the unresolved vacuum annulus bound; it does not establish its three-dimensional decay, a non-Gaussian lower anchor, or a conformal Ward cancellation.

