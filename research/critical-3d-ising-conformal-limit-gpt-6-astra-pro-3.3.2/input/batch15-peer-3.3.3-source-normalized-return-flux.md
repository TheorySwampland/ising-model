# Source-normalized return flux and the near-pair current tail

Analytical note, 2026-10-06. The finite theorem below extends the already audited vacuum return-flux argument to an arbitrary even source set. Its near-pair specialization retains one full-space pair denominator and gives a new input to the outer-tail term in [quadratic-annular-source-comparison.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/quadratic-annular-source-comparison.md), (5)–(6). It does not provide a three-dimensional decay rate when the source window grows.

The vacuum theorem and its earlier variational applications are already recorded in [review-vacuum-return-flux.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-vacuum-return-flux.md) and [review-vacuum-return-flux-independent.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-vacuum-return-flux-independent.md). They are not new claims of this note. The present proof uses their partition-sum backbone calculation, gives a shorter exit-weight argument, and keeps the additional sources through both switches. No enumeration or mathematical checker was run.

## 1. Finite theorem with arbitrary sources

Let \(\Gamma=(V,E)\) be a finite graph with finite ferromagnetic couplings \(J_e\ge0\), zero field, and free boundary conditions. Write

\[
Z_A(\Gamma)=\sum_{\partial n=A}\prod_{e\in E}\frac{J_e^{n_e}}{n_e!},
\qquad
g_A^\Gamma=\frac{Z_A(\Gamma)}{Z_0(\Gamma)},
\qquad
G^\Gamma_{xy}=g_{\{x\}\triangle\{y\}}^\Gamma.
\tag{1}
\]

Here \(0\) denotes the empty source set. Juxtaposed source labels mean symmetric difference, so \(xx=0\) and \(G_{xx}=1\). Let \(\mu_\Gamma^A\) be the normalized current law and \(Q_{\Gamma_1,\Gamma_2}^{A_1,A_2}=\mu_{\Gamma_1}^{A_1}\otimes\mu_{\Gamma_2}^{A_2}\). Connectivity under \(Q\) always uses the sum of its two currents, with the graph restriction stated when needed. For a vertex set \(S\), write \(G^S=G^{\Gamma[S]}\).

**Theorem 1.** Let \(A\subset V\) be even with \(g_A^\Gamma>0\). Choose any \(a\in S\subset V\), and any finite \(B\subset V\setminus S\). Put \(P=A\triangle\{a\}\), which is odd. Then

\[
\boxed{
Q_\Gamma^{A,0}(a\leftrightarrow B)
\le
\frac{1}{g_A^\Gamma}
\sum_{\substack{u\in S,\ v\notin S\\uv\in E}}
\tanh J_{uv}\,G^S_{au}\,
g_{P\triangle\{v\}}^\Gamma.
}
\tag{2}
\]

Neither \(a\in A\) nor \(A\cap B=\varnothing\) is required. Sources in \(S\), including a second nearby source, remain in a current on the full graph. Replacing \(\tanh J_{uv}\) by \(J_{uv}\) gives a weaker valid bound.

All intermediate zero source partition functions are handled by their unnormalized sums. No law with a zero normalizer is assigned. This convention also covers \(v\in P\), a boundary mark already in \(A\), or coincident endpoints produced by a switch.

## 2. A backbone exit bound without cutting at a revisited vertex

Fix one deterministic edge order. Explore an odd-edge backbone until its first visit to its target. The trail is edge self-avoiding; other vertices can repeat. For a consistent complete backbone \(\delta:a\to v\), let \(K(\delta)\) contain its traversed edges and all earlier tested even edges, and let \(H=\Gamma\setminus K(\delta)\) be an edge-deleted graph on the same vertices. Define

\[
r_\Gamma(\delta)
=G^\Gamma_{av}\,
\mu_\Gamma^{av}(\operatorname{backbone}=\delta)
=P_\delta\,\frac{Z_0(H)}{Z_0(\Gamma)},
\qquad
P_\delta=
\prod_{e\in\delta}\sinh J_e
\prod_{e\in K(\delta)\setminus\delta}\cosh J_e.
\tag{3}
\]

The second equality follows by summing the prescribed explored parities. The \(Z\)'s are current partition sums, so no spin-volume factor occurs.

Deleting edges not traversed by \(\delta\) increases \(r_\Gamma(\delta)\). Indeed, its logarithmic derivative with respect to an unused edge coupling is \(G_H(e)-G_\Gamma(e)\le0\) if \(e\notin K(\delta)\), and \(\tanh J_e-G_\Gamma(e)\le0\) if \(e\in K(\delta)\setminus\delta\). Both signs follow from GKS. At a deleted tested-even edge, \(\cosh 0=1\); omitting this edge with the inherited order leaves the same trail. Thus the limiting expression is the backbone weight in the deleted graph.

Consider all consistent first-exit prefixes from \(S\) whose exit edge is \(uv\). Each such prefix \(\delta\) is itself a complete first-target \(a\)-to-\(v\) backbone, because \(v\notin S\) has not appeared earlier. Retain only \(\Gamma[S]\) and the single edge \(uv\), calling this graph \(\Gamma_{uv}\); the other vertices can remain isolated. Every deleted edge is unused by \(\delta\). Consequently,

\[
\begin{aligned}
\sum_{\delta:\ {\rm first\ exit}\ uv}r_\Gamma(\delta)
&\le \sum_{\delta:\ {\rm first\ exit}\ uv}r_{\Gamma_{uv}}(\delta)\\
&\le G^{\Gamma_{uv}}_{av}
=\tanh J_{uv}\,G^S_{au}.
\end{aligned}
\tag{4}
\]

The last equality integrates the leaf spin at \(v\). The middle sum is bounded by the sum over all \(a\)-to-\(v\) backbones in \(\Gamma_{uv}\).

This proof does not split the trail at its last departure vertex \(u\), and therefore needs no assertion that the prefix first visits \(u\) at its endpoint. It also needs no special edge order. The previously audited crossing-first argument remains valid; (4) is a shorter alternative for the particular exit sum used here.

## 3. Two switches with all remaining sources retained

If \(B=\varnothing\), (2) is immediate. Otherwise order \(B=\{z_1,\ldots,z_m\}\), and let

\[
E_\Gamma(\ell;x)
=\{x\not\leftrightarrow z_j\text{ for every }j>\ell\}.
\]

Partition \(\{a\leftrightarrow B\}\) by its largest connected boundary label. Put the vacuum current first and switch the pair \(a,z_\ell\). Since the resulting first current has those two sources, its connection is automatic. The exact normalized identity is

\[
g_A^\Gamma Q_\Gamma^{A,0}(a\leftrightarrow B)
=
\sum_{\ell=1}^m
G^\Gamma_{a z_\ell}\,
g^\Gamma_{P\triangle\{z_\ell\}}\,
Q_\Gamma^{a z_\ell,P\triangle\{z_\ell\}}
\big(E_\Gamma(\ell;a)\big).
\tag{5}
\]

In particular, the second source set is obtained by symmetric difference, including when \(z_\ell\in A\).

Explore the first \(a z_\ell\) current only until its first exit from \(S\). Write the stopped trail as \(\delta:a\to v\), ending with \(uv\), and put \(H=\Gamma\setminus K(\delta)\). Because \(z_\ell\notin S\), the stopping rule and \(H\) for a fixed \(\delta\) are independent of \(\ell\). The original total contains the positive trail from \(a\) to \(v\). Therefore

\[
\{\operatorname{backbone}^S=\delta\}\cap E_\Gamma(\ell;a)
\subset
\{\operatorname{backbone}^S=\delta\}\cap E_H(\ell;v).
\tag{6}
\]

Here \(E_H\) uses the total restricted to the edges of \(H\). An \(H\)-path to a forbidden later mark would concatenate with the explored trail to give a forbidden original connection. Deletion may destroy connections, so (6) is only an inclusion.

After this inclusion, the event no longer reads the explored first-current multiplicities. Their parity sum is \(P_\delta\), and the remaining first-current source set is \(\{v\}\triangle\{z_\ell\}\). The second current keeps its full-graph law. Thus

\[
\begin{aligned}
&G^\Gamma_{a z_\ell}
Q_\Gamma^{a z_\ell,P\triangle\{z_\ell\}}
\big(\operatorname{backbone}^S=\delta,\ E_H(\ell;v)\big)\\
&\qquad =
r_\Gamma(\delta)\,G^H_{v z_\ell}
Q_{H,\Gamma}^{v z_\ell,P\triangle\{z_\ell\}}
\big(E_H(\ell;v)\big).
\end{aligned}
\tag{7}
\]

For example, before multiplication by \(G^\Gamma_{a z_\ell}\), the explored first-current factor is \(P_\delta Z_{v z_\ell}(H)/Z_{a z_\ell}(\Gamma)\). This checks (7) directly without suppressing the original source normalizer.

Now switch the pair \(v,z_\ell\) using only common edges in \(H\). The complete raw identity is

\[
\begin{aligned}
&Z_{v z_\ell}(H)\,Z_{P\triangle\{z_\ell\}}(\Gamma)\,
Q_{H,\Gamma}^{v z_\ell,P\triangle\{z_\ell\}}
\big(E_H(\ell;v)\big)\\
&\quad =
Z_0(H)\,Z_{P\triangle\{v\}}(\Gamma)\,
Q_{H,\Gamma}^{0,P\triangle\{v\}}
\big(v\leftrightarrow z_\ell\text{ in }H,\ E_H(\ell;v)\big).
\end{aligned}
\tag{8}
\]

A path between the first current's two sources exists in \(H\) on the left. On reversing the switch, exactly that \(H\)-restricted connection must be retained. The edges of the second current outside \(H\) are unchanged. In particular, (8) does not replace its graph by \(H\), and does not replace the displayed connection by unrestricted connectivity in \(\Gamma\).

Divide (8) by \(Z_0(H)Z_0(\Gamma)\). For fixed \(\delta\), its right-hand law \(Q_{H,\Gamma}^{0,P\triangle\{v\}}\) is independent of \(\ell\). The last-hit events are disjoint, and their sum is the event that the \(H\)-restricted component of \(v\) reaches \(B\). Hence

\[
\begin{aligned}
&\sum_{\ell=1}^m
G^H_{v z_\ell}\,g^\Gamma_{P\triangle\{z_\ell\}}\,
Q_{H,\Gamma}^{v z_\ell,P\triangle\{z_\ell\}}
\big(E_H(\ell;v)\big)\\
&\qquad =
g^\Gamma_{P\triangle\{v\}}\,
Q_{H,\Gamma}^{0,P\triangle\{v\}}(v\leftrightarrow B\text{ in }H)
\le g^\Gamma_{P\triangle\{v\}}.
\end{aligned}
\tag{9}
\]

Combine (5)–(9), and then apply (4) for every exit edge. This proves (2). No third current, source-removal domination, or arbitrary-source association is used.

## 4. Pair and pure-spin consequences

For \(A=\{a,b\}\), \(a\ne b\), one has \(P=\{b\}\). Theorem 1 gives

\[
Q_\Gamma^{ab,0}(a\leftrightarrow B)
\le
\frac{1}{G^\Gamma_{ab}}
\sum_{\substack{u\in S,\ v\notin S\\uv\in E}}
\tanh J_{uv}\,G^S_{au}\,G^\Gamma_{vb}.
\tag{10}
\]

This is valid when \(b\in S\). In the proof, \(b\) stays in the full-graph second source set throughout the stopped exploration. There is no term for hitting \(b\) inside \(S\).

For \(A=\varnothing\), (2) gives the already audited vacuum return-flux theorem, with the \(\tanh J\) exit coefficient. For nonempty even \(A\) with \(A\cap S=\{a\}\), take \(B=A\setminus\{a\}\). The component containing \(a\) in any \(A\)-current contains another source, by source parity. Therefore the left-hand probability is one, and

\[
g_A^\Gamma
\le
\sum_{\substack{u\in S,\ v\notin S\\uv\in E}}
\tanh J_{uv}\,G^S_{au}\,
g_{(A\setminus\{a\})\triangle\{v\}}^\Gamma.
\tag{11}
\]

This is a multipoint Simon–Lieb-type consequence of the finite theorem. The two-point Simon–Lieb inequality and the underlying switching method are established literature; no claim of historical novelty is made for (11).

## 5. The actual critical near-pair tail

Now use the critical nearest-neighbor free state on \(\mathbb Z^3\). Set \(t_c=\tanh\beta_c\), \(\Lambda_N=[-N,N]^3\cap\mathbb Z^3\), and retain the notation from the quadratic comparison:

\[
\rho_M(N)=
\max_{\substack{a,b\in\Lambda_M\\a\ne b}}
\mu^{ab}\big(C_a\not\subset\Lambda_N\big),
\qquad
g_*(M)=
\min_{\substack{a,b\in\Lambda_M\\a\ne b}}G_{ab}.
\tag{12}
\]

Here \(C_a\) is the component in a single source current. Adding one independent vacuum current preserves an escaping path. Apply (10) with \(B=\partial\Lambda_{N+1}\) and a fixed \(a\in S\subset\Lambda_N\). Finite free exhaustion then gives

\[
\mu^{ab}(C_a\not\subset\Lambda_N)
\le
Q^{ab,0}(a\leftrightarrow\partial\Lambda_{N+1})
\le
\frac{1}{G_{ab}}
\sum_{\substack{u\in S,\ v\notin S\\u\sim v}}
t_c\,G^S_{au}\,G_{vb}.
\tag{13}
\]

Both left events are cylinder events: a first exit is witnessed inside \(\Lambda_{N+1}\). For fixed \(S\), the right side contains finitely many spin correlations and the positive denominator \(G_{ab}\). Thus the finite inequalities pass directly under local convergence. No limiting backbone, random deleted domain, or assumed tail bound for an arbitrary three-current cluster is needed. We make no claim here that connection to an arbitrary finite target in the whole infinite graph is a cylinder event.

Define the deterministic, pair-dependent flux

\[
\mathcal F_{ab}(N)
=
\min_{a\in S\subset\Lambda_N}
\sum_{\substack{u\in S,\ v\notin S\\u\sim v}}
t_c\,G^S_{au}\,G_{vb}.
\tag{14}
\]

The collection of \(S\)'s is finite for fixed \(N\), so optimization is performed after (13). For \(N>M\ge1\),

\[
\boxed{
\frac{\rho_M(N)}{g_*(M)}
\le
\frac{1}{g_*(M)}
\max_{\substack{a,b\in\Lambda_M\\a\ne b}}
\frac{\mathcal F_{ab}(N)}{G_{ab}}
\le
\frac{\displaystyle\max_{a,b\in\Lambda_M,\ a\ne b}\mathcal F_{ab}(N)}
{g_*(M)^2}.
}
\tag{15}
\]

There is no union factor counting pairs or starting vertices: (13) is applied separately before taking their finite maximum. Equation (15) can replace the outer-tail term in the already proved quadratic comparison. It supplies a deterministic free-domain target, not its decay.

The pure-spin inequality (11) also passes through free exhaustion, since it involves only finitely many spin moments for a fixed finite \(S\) and \(A\).

## 6. A separate reduction to a vacuum one-arm event

There is another exact route, with a different denominator. On a finite graph let \(\mathcal H_T\) denote the event that the root component reaches \(T\). Adding an independent current with the **same** pair sources, followed by the ordinary switch, gives

\[
\begin{aligned}
\mu_\Gamma^{ab}(\mathcal H_T)
&\le Q_\Gamma^{ab,ab}(\mathcal H_T)\\
&=\frac{1}{(G^\Gamma_{ab})^2}
Q_\Gamma^{0,0}(a\leftrightarrow b,\ \mathcal H_T)\\
&\le\frac{Q_\Gamma^{0,0}(\mathcal H_T)}
{(G^\Gamma_{ab})^2}.
\end{aligned}
\tag{16}
\]

The first step is an increasing-event inclusion under an explicit product coupling. The equality preserves the total current, with raw normalizers \(Z_{ab}(\Gamma)^2\) and \(Z_0(\Gamma)^2\). It is not obtained by dropping an existing sourced current.

For \(T=\partial\Lambda_{N+1}\), pass the final inequality in (16) to the free limit. Define

\[
\tau_{00}(R)=Q^{0,0}(0\leftrightarrow\partial\Lambda_R).
\]

An escaping path from \(a\in\Lambda_M\) reaches distance at least \(N+1-M\) from \(a\). Translation invariance and stopping at its first such hit yield

\[
\boxed{
\frac{\rho_M(N)}{g_*(M)}
\le
\frac{\tau_{00}(N+1-M)}{g_*(M)^3}.
}
\tag{17}
\]

Again, no union factor is needed. The earlier vacuum note's (F1) and definition (F8) already give \(\tau_{00}(R)\le\mathcal J_*(R)\). Inserting this into (17) gives another variational estimate, with the displayed extra pair denominator. This does not supply a new bound on \(\tau_{00}\).

## 7. The specific three-dimensional gap

The elementary source-hit identity gives only

\[
\begin{aligned}
\mu^{ab}(C_a\not\subset\Lambda_N)
&\le
\sum_{z\in\partial\Lambda_{N+1}}
Q^{ab,0}(a\leftrightarrow z)\\
&=
\frac{1}{G_{ab}}
\sum_{z\in\partial\Lambda_{N+1}}G_{az}G_{zb}.
\end{aligned}
\tag{18}
\]

For \(N\ge 4M+4\), the three-dimensional infrared estimate \(G(x)\le C/(1+|x|)\) turns the numerator into \(O(N^2)\cdot O(N^{-2})=O(1)\). The proved uniform pointwise bridge bound with exponent \(0<\kappa<1/3\) still has to be summed over these \(O(N^2)\) possible hits; it does not remove that boundary cost.

Equation (15) preserves the finite-domain correlation that (18) lacks. To state the remaining target precisely, suppose \(N\ge8M+8\) and choose a domain satisfying

\[
\Lambda_{\lfloor N/2\rfloor}\subset S
\subset\Lambda_{\lfloor3N/4\rfloor}.
\]

Every outside endpoint of its cut is a distance comparable to \(N\) from each \(b\in\Lambda_M\). Put

\[
\varphi_a(S)=t_c\sum_{\substack{u\in S,\ v\notin S\\u\sim v}}G^S_{au}.
\]

Then the infrared bound on the second leg gives

\[
\mathcal F_{ab}(N)\le \frac{C}{N}\varphi_a(S).
\tag{19}
\]

Choosing a cube and also replacing \(G^S_{au}\) by its full-space upper bound yields only \(\varphi_a(S)\le CN\), hence no decay from (19). A uniform sublinear estimate for \(\varphi_a(S)\) in suitable such domains would improve this route. For scale accounting only: a bound \(\varphi_a(S)\le C N^{1-\varepsilon}\), uniform over the near roots, would imply

\[
\frac{\rho_M(N)}{g_*(M)}
\le \frac{C N^{-\varepsilon}}{g_*(M)^2}
\le C(1+M)^4N^{-\varepsilon},
\tag{20}
\]

using the established critical lower bound \(g_*(M)\ge c(1+M)^{-2}\). Thus this hypothetical flux estimate would allow, for example, \(M=o(N^{\varepsilon/4})\). The hypothesis of (20) has not been proved here. The sharper weighted flux (14) may also be controlled by domains with a different shape; (19) is one explicit sufficient target.

The deterministic-window quantity \(b_W=1-G^W_{ab}/G_{ab}\), with \(a,b\in W\), does not supply the missing tail bound. Its mixed-domain switch gives \(Q_{\mathbb Z^3,W}^{ab,0}(a\leftrightarrow b\text{ inside }W)=1-b_W\). Such an internal connection can coexist with a long branch of the same source component. Exterior marginal total-variation control by \(b_W\) likewise does not control whether an exterior piece attaches to the interior root. These are the already proved meanings of \(b_W\) in [deterministic-window-augmentation-modulus.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/deterministic-window-augmentation-modulus.md), not an escape estimate.

The present results retain qualitative fixed-\(M\) convergence from the previous work. They do not establish a moving-window rate, a three-dimensional one-arm exponent, or the mesh first-order control needed by a conformal mechanism.

## 8. Primary scope, prior work, and collaboration

The primary input is van Engelenburg–Garban–Panis–Severo, [arXiv:2510.23423v2](https://arxiv.org/html/2510.23423v2): Definition 5.6 and the backbone formulas (5.13)–(5.18), the full proof of Lemma 5.7, the stopped-prefix computation (5.48)–(5.58), and the complete proof of Lemma 6.1, (6.3)–(6.10), were read. The source proves the vacuum case. Its last-hit sum is at most one; its (6.8) final equality must accordingly be an inequality. The second graph in the mixed identity stays the original finite graph, and exit prefixes stay in \(S\). Our (4) avoids a separate cut at a possibly revisited departure vertex.

For the dimensional boundary, the same version's Lemma 2.17 assumes \(d\ge4\), and its use in (6.11)–(6.15) retains that assumption. Theorem 1.12 assumes existence of \(\eta\) in \(d=3\) and gives a lower bound; the following paragraph explicitly identifies a polynomial upper FK one-arm bound as open in that version. Those results supply no three-dimensional upper rate here. This is a statement about the inspected source and this proof's inputs, not a claim that every possible estimate of (14) has been ruled out.

The two-point estimates used in (18)–(20) are [Aizenman–Duminil-Copin, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), (5.36)–(5.37) and Corollary 5.8 with its proof, (5.39)–(5.43), specialized to nearest-neighbor critical Ising in three dimensions. The previously used uniform bridge estimate is recorded in [adaptive-spectral-regularity.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/adaptive-spectral-regularity.md) and its application in [panis-annulus-rate-audit.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/panis-annulus-rate-audit.md); no stronger exponent is needed or inferred.

Both earlier vacuum audit files were read completely. A targeted search of the unit's work notes for return-flux and last-hit arguments found those existing vacuum results, not the general source statement (2) or the near-pair interface (15). This local check is not a literature priority search. The quadratic theorem is used at its frozen SHA-256 1d583e82a901b530d883d7ed09029d4cf89e26f8415f766051d39569541a6f0c.

The parent agent proposed the arbitrary-source extension after independently checking the pair case. This author checked the broader symmetric-difference formulation, including \(a\notin A\) and \(A\cap B\ne\varnothing\). The reflected-multipoint agent independently checked that formulation and supplied the leaf-domain proof (4), which this author independently verified. The source-multiplicity agent checked the mixed-domain source normalizers in the pair calculation. These contributions are disclosed; a subsequent full-document review should not describe this development as an unaided independent discovery.
