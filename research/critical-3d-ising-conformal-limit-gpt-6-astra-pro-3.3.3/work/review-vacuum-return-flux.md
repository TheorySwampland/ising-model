# Vacuum one-arm return flux: source audit and a three-dimensional consequence

Written 2026-10-06. This is a targeted independent check of van Engelenburg–Garban–Panis–Severo, [arXiv:2510.23423v1](https://arxiv.org/html/2510.23423v1), Lemma 6.1 and its dependencies. It preserves a usable bound for the unresolved vacuum term in [the annulus audit](panis-annulus-rate-audit.md). It supplies no three-dimensional decay rate.

## 1. Source and scope

The source's Lemma 6.1, equation (6.2), applies for \(d\ge2\), \(\beta\ge0\), \(G\supset\Lambda_{2L}\), and \(0\in S\subset\Lambda_{L-1}\). Its bound is

\[
Q^{\varnothing,\varnothing}_{G,\beta}
(0\leftrightarrow\partial\Lambda_L)
\le
\sum_{\substack{u\in S,\ v\notin S\\u\sim v}}
\beta G_{S,\beta}(0,u)G_{G,\beta}(v,0).
\tag{F1}
\]

The inspected dependencies are Definition 5.6, Lemma 5.7, (5.13)–(5.17), (5.50)–(5.58), and (6.3)–(6.10). Three displayed substitutions are needed: the last equality in (6.8) becomes an inequality, (6.9) keeps its second graph \(G\), and (6.10) keeps \(\gamma\subset S\). The source label in (5.53) must be \(vb_\ell\), as in (5.51).

Lemma 2.17 is stated for \(d>4\); its \(d=4\) modification is in Remark 2.18. Neither supplies the needed three-dimensional choice of \(S\).

## 2. Finite proof reconstructed with an explicit exploration order

Here is a finite-graph derivation that also checks the endpoint convention in the backbone factorization. Work at \(\beta>0\); \(\beta=0\) is immediate. Write \(T=\partial\Lambda_L=\{x_1,\ldots,x_m\}\), \(G_H(a,b)=Z_H^{ab}/Z_H^\varnothing\), and \(Q_{H,G}^{A,B}=\mu_H^A\otimes\mu_G^B\). A pair of equal vertices means the empty source set. Zero correlation factors are handled in unnormalized identities.

Choose a fixed edge order putting every edge crossing \(S\) before every internal edge of \(S\). The usual deterministic odd-edge exploration stops on its first visit to its target. Let \(\rho_G(\delta)=G_G(a,b)\mu_G^{ab}(\Gamma=\delta)\) for a backbone \(\delta:a\to b\).

The order choice has a useful consequence. At the first exit \((u,v)\) from \(S\), the departure vertex \(u\) has not been visited earlier. Otherwise the odd exit edge, still unexamined at that earlier visit, would have preceded every internal continuation, forcing an earlier exit. Thus the prefix \(\gamma:0\to u\) first reaches \(u\) at its end. The factorization at this particular cut is legitimate even when other vertices of the odd trail were revisited.

This qualification avoids a general convention problem: an arbitrary edge-self-avoiding trail need not be vertex self-avoiding. Cutting it at a later return to its endpoint is not the same as the first-target backbone used to define \(\rho\). The convenient order suffices for the argument and changes neither side of (F1).

A finite diagnostic makes this distinction explicit. Attach a square cycle to \(u\), an incoming stem \(x-u\), and an exit \(u-v\), embedded in \(\mathbb Z^2\). Order the cycle before the exit and put odd parity on all six edges. The \(x\)-to-\(v\) exploration traverses the square after first reaching \(u\). Its prefix ending at the later return to \(u\) cannot be a first-target \(x\)-to-\(u\) backbone. With \(\tanh\beta=1/3\), the full six-edge backbone has weight \(1/738>0\), whereas the latter prefix has weight zero under that first-target definition. Thus unrestricted cutting cannot be justified merely by calling both pieces edge-self-avoiding. This diagnoses a convention issue in the intermediate factorization, not a counterexample to (F1).

Let \(K(\delta)=\overline\delta\) be the explored edges, including the tested even edges, and let \(H=G\setminus K(\delta)\). Direct edge factorization gives

\[
\rho_G(\delta)=
\left(\prod_{e\in\delta}\sinh J_e\right)
\left(\prod_{e\in K(\delta)\setminus\delta}\cosh J_e\right)
\frac{Z^\varnothing_H}{Z^\varnothing_G}.
\tag{F2}
\]

The edge order and \(\delta\) determine \(K(\delta)\). This formula proves the full-backbone conditional remainder law in Lemma 5.7: after the explored parity pattern is fixed, the remaining sources are empty and its law is \(\mu_H^\varnothing\). For a stopped prefix \(\delta:0\to v\) of a current with sources \(0,x\), the remaining source set is \(v,x\). Consequently, for any event \(E\) of the remaining current and an independent second current,

\[
G_G(0,x)\,
Q_G^{0x,0x}(\Gamma^S=\delta,\ E)
=
\rho_G(\delta)G_H(v,x)
Q_{H,G}^{vx,0x}(E).
\tag{F3}
\]

In (F3), \(E\) is evaluated after restriction of the total current to \(H\). The second current retains its full law on \(G\); it is not conditioned to avoid the explored edges.

For completeness, the backbone monotonicity needed below follows from (F2) and GKS. Increase a coupling \(J_e\) on an edge not used by \(\delta\). If \(e\notin K(\delta)\), the logarithmic derivative is \(G_H(e)-G_G(e)\le0\). If \(e\in K(\delta)\setminus\delta\), it is \(\tanh J_e-G_G(e)\le0\). Here \(G_G(e)\ge\tanh J_e\) follows by adding that edge to the graph with it removed. Integrating from zero shows that deleting unused edges increases the backbone weight. The order is inherited on every remaining graph.

Concatenation at the first visit to \(u\), followed by deleting unused edges and the one-edge bound, therefore gives

\[
\begin{aligned}
\rho_G(\gamma\circ(uv))
&=\rho_G(\gamma)\rho_{G\setminus\overline\gamma}((uv))\\
&\le \rho_S(\gamma)\tanh\beta
\le \rho_S(\gamma)\beta,\\
\sum_{\gamma:0\to u,\ \gamma\subset S}
\rho_G(\gamma\circ(uv))
&\le \beta G_S(0,u).
\end{aligned}
\tag{F4}
\]

The sum includes only consistent first-exit prefixes on the left; it can be enlarged to all backbones \(0\to u\) on the right. The case \(u=0\) uses the empty prefix. The one-edge estimate follows from monotonicity by deleting every other edge. No assertion that the printed unrestricted-prefix (6.10) holds is needed.

Now let \(E_\ell(a)\) be the event that \(a\) is not connected to any \(x_j\) with \(j>\ell\). Partition according to the last hit of \(T\), then switch the sources \(0,x_\ell\):

\[
Q_G^{0,0}(0\leftrightarrow T)
=\sum_{\ell=1}^m G_G(0,x_\ell)^2
Q_G^{0x_\ell,0x_\ell}(E_\ell(0)).
\tag{F5}
\]

The superscript \(0,0\) in this display denotes two empty source sets, not singleton source sets. On the event \(\Gamma^S=\delta=\gamma\circ(uv)\), the explored path connects \(0\) to \(v\). Thus \(E_\ell(0)\) implies \(E_{\ell,H}(v)\), where only edges of \(H\) are allowed. Use this inclusion and (F3) in (F5).

Mixed-domain switching, with the first current supported on \(H\), then says exactly

\[
\begin{aligned}
&G_H(v,x_\ell)G_G(0,x_\ell)
Q_{H,G}^{vx_\ell,0x_\ell}(E_{\ell,H}(v))\\
&\qquad=
G_G(0,v)\,
Q_{H,G}^{\varnothing,0v}
(v\leftrightarrow x_\ell\text{ within }H,\
E_{\ell,H}(v)).
\end{aligned}
\tag{F6}
\]

This is the labelled switching identity on the smaller edge set; the connection indicator must be restricted to \(H\). Summing the last-hit events over \(\ell\) gives a probability of reaching \(T\) through \(H\), which is at most one. In particular it need not equal one. Hence

\[
Q_G^{\varnothing,\varnothing}(0\leftrightarrow T)
\le
\sum_{\substack{u\in S,\ v\notin S\\u\sim v}}
G_G(0,v)
\sum_{\gamma:0\to u,\ \gamma\subset S}
\rho_G(\gamma\circ(uv)).
\tag{F7}
\]

Equations (F4) and (F7) prove (F1). All uses of exploration, factorization and switching are finite identities or inequalities. This derivation also shows why replacing the deleted-domain connection probability by one is an upper bound, rather than an equality.

For an increasing finite-volume exhaustion, the one-arm event in (F1) is determined by the edges of \(\Lambda_L\): stop a connecting path at its first hit of \(\partial\Lambda_L\). The fixed finite set \(S\) has finitely many boundary edges, and its correlations are fixed while \(G_G(v,0)\) converges. Thus (F1) passes to the prescribed infinite free current laws by local convergence. This passage needs no uniform finite-source tail estimate.

## 3. A variational upper bound for the remaining vacuum annulus

At the three-dimensional critical point define

\[
\mathcal J(S)=
\sum_{\substack{u\in S,\ v\notin S\\u\sim v}}
\beta_c G_{S,\beta_c}(0,u)G_{\beta_c}(v,0),
\qquad
\mathcal J_*(L)=
\inf_{\substack{0\in S\subset\Lambda_{L-1}}}\mathcal J(S).
\tag{F8}
\]

Let \(v_0(n,R)\) be the single-vacuum-current crossing probability from the inner vertex boundary of \(\Lambda_n\) to that of \(\Lambda_R\), as in the annulus audit. For integers \(R>n\ge1\),

\[
\boxed{
v_0(n,R)\le
|\partial\Lambda_n|\,\mathcal J_*(R-n)
\le C n^2
\inf_{\substack{0\in S\subset\Lambda_{R-n-1}}}
\sum_{\substack{u\in S,\ v\notin S\\u\sim v}}
\beta_c G_{S,\beta_c}(0,u)G_{\beta_c}(v,0).
}
\tag{F9}
\]

Indeed, add an independent vacuum current, take a union bound over the first marked vertex \(z\in\partial\Lambda_n\), and stop a path from \(z\) at distance \(R-n\) from \(z\). Apply (F1) to the translated set \(z+S\) and use translation invariance. The infimum is over a finite collection for each \(R-n\); no exchange of an infimum with an infinite-volume limit is involved.

Combining (F9) with the proved rooted-record comparison yields, for \(u,y\notin\Lambda_m\) and \(R=m>n\), every fixed \(0<\kappa<1/3\),

\[
\mu_{uy}(\mathcal A(n,m))
\le C n^2\mathcal J_*(m-n)
+C_\kappa n^2(m-n)^{-\kappa}.
\tag{F10}
\]

This identifies a deterministic domain-dependent quantity that would make this particular annulus route quantitative. The first factor uses the free correlation in the chosen domain \(S\), so the homogeneous bridge bound alone does not control it. Choosing a cube and replacing its free correlation by the full-space infrared bound gives only an order-one upper bound in \(d=3\). No decay of \(\mathcal J_*(L)\), no three-dimensional analogue of Lemma 2.17, and no signed Ward cancellation is asserted.
