# Residue parity and logarithmic proximity to the odd graph

Research date: 2026-10-08. For the four unchanged nonnegative smooth profiles with pairwise disjoint compact supports, the actual critical collision component is, with probability at least \(1-C/R\), contained in a logarithmic neighborhood of its own odd-multiplicity edges. The proof derives the exact even-residue law, then uses a different unconditioned current ensemble whose conditional even support is vacuum FK-Ising. Its joining normalization is retained explicitly. No new radius exponent or positive limiting fourth deficit is proved.

## Actual geometric statement

Let \(w_{i,R}(x)=b_Rf_i(x/R)\), with the fixed nonzero \(f_i\in C_c^\infty(\mathbb R^3)\), \(f_i\ge0\), and \(b_R>0\). Use the critical joint law of the filled collision component \(K\) and its internal total-current record \(k\) constructed in [four-charge-flow.md](../work/four-charge-flow.md). Set
\[
B(k)=\{e:k_e\text{ is odd}\},\qquad
\mathcal B_K=\{v\in K:v\text{ is incident to an edge of }B(k)\}.
\tag{RP1}
\]
Thus \(\mathcal B_K\) consists of all vertices incident to odd-multiplicity edges inside \(K\), including vertices in attached vacuum odd components. It does not mean only vertices of odd degree; those are the four marked sources.

Put \(t_c=\tanh\beta_c\) and \(\rho=5t_c^2<1\), using the already verified plane comparison and square-lattice critical value in the [four-charge cycle bound](../work/four-charge-flow.md#cycle-suppression). For an integer \(h\ge1\), let \(\mathcal N_h(A)=\{z:\operatorname{dist}_\infty(z,A)\le h\}\). At every sufficiently large fixed \(R\),
\[
\boxed{
\nu_{R,\mathrm{crit}}
\bigl(z\in K,\ \operatorname{dist}_\infty(z,\mathcal B_K)\ge h\bigr)
\le C R^3\rho^h
\quad(z\in\mathbb Z^3).
}
\tag{RP2}
\]
There is a sharper version retaining the actual source normalizer in (RP16) below. Consequently, for any fixed
\[
A>\frac{19}{|\log\rho|},\qquad h_R=\lceil A\log R\rceil,
\]
there is a constant \(C\), depending only on the fixed profiles and model, such that
\[
\boxed{
\nu_{R,\mathrm{crit}}
\bigl(K\not\subseteq\mathcal N_{h_R}(\mathcal B_K)\bigr)
\le C/R.
}
\tag{RP3}
\]
The four source profiles, their normalization, and the critical Gibbs state are unchanged. The conclusion concerns spatial distance to the odd graph within the actual filled component. It is not a bound on the arclength of even paths or on the diameter of \(K\).

## Exact conditional even residue

First work on a finite free graph with positive couplings \(J_e\). Orient its edges, write \(t_e=\tanh J_e\), and fix four distinct marked vertices, with \(p=\sum_i\mathbf1_{x_i}\). The positive residue-flow law has divergence \(-p\pmod4\) and weight \(\prod_et_e^{h(r_e)}\), with \(h=(0,1,2,1)\), as proved in [the full flow coupling](four-charge-flow.md).

Write uniquely
\[
r_e=b_e+2a_e\pmod4,\qquad b_e,a_e\in\{0,1\}.
\]
If \(B=\{e:b_e=1\}\), the constraint and weight become
\[
\partial b=S,\qquad
\partial a=\eta^b,
\qquad
\eta_v^b=\frac{-p_v-\operatorname{div}b(v)}2\pmod2,
\tag{RP4}
\]
\[
\prod_et_e^{h(r_e)}
=\left(\prod_{e\in B}t_e\right)
\prod_{e\notin B}(t_e^2)^{a_e},
\qquad S=\{x_1,x_2,x_3,x_4\}.
\tag{RP5}
\]
The numerator in (RP4) is even because \(\partial b=S\). On the odd edges, changing \(a_e\) exchanges residues \(1,3\), which have the same weight. Their conditional edge weight is therefore one, not \(t_e^2\).

Contract every component of \((V,B)\), including isolated vertices, to obtain the multigraph \(H_B\). Retain every edge outside \(B\), including loops and parallel edges. Define
\[
g(B)=|B|-|V|+c(B),\qquad
T_B=\left\{C:\frac{|S\cap C|}{2}\equiv1\pmod2\right\},
\]
and, for binary edge subgraphs on a multigraph, write
\[
\mathcal H_T(H;u)
=\sum_{\eta:\,\partial_H\eta=T}\prod_eu_e^{\eta_e}.
\]
For a prescribed assignment on \(E\setminus B\), the incidence equation for the internal \(a\)-bits on \(B\) has exactly \(2^{g(B)}\) solutions if its componentwise parity constraints hold, and none otherwise. Those constraints are precisely \(\partial_{H_B}a=T_B\), since
\[
\sum_{v\in C}\eta_v^b=-|S\cap C|/2\pmod2
\]
and the integer divergence of \(b\) sums to zero on \(C\). Thus the exact conditional normalization is
\[
\boxed{
\sum_{a:\,\partial a=\eta^b}
\prod_{e\notin B}(t_e^2)^{a_e}
=2^{g(B)}\mathcal H_{T_B}(H_B;t^2).
}
\tag{RP6}
\]
Every \(B\)-component contains an even number of marked vertices. Hence \(T_B\) is empty when all four marks lie in one odd component, and consists of two vertices when the marks split into two odd components containing two marks each. Quotient loops contribute factors \(1+t_e^2\); their bits are independent Bernoulli variables with probabilities \(t_e^2/(1+t_e^2)\).

For fixed endpoints, the unnormalized odd-graph weight in the charged flow is therefore
\[
\mathbf1_{\{\partial b=S\}}
\left(\prod_{e\in B}t_e\right)
2^{g(B)}\mathcal H_{T_B}(H_B;t^2).
\tag{RP7}
\]
Multiplying by the original \(\prod_iw_i(x_i)\) gives the joint source mixture. Its full normalization is \(\mathfrak Z_0D_G/2\), where
\[
\mathfrak Z_0=Z_G^2/\prod_e\cosh^2J_e,
\qquad D_G=-\kappa_G(M_1,M_2,M_3,M_4).
\]
Normalized laws are used only when this quantity is positive. The coefficient identities remain valid if it vanishes.

The conditional law on the quotient is the Ising high-temperature subgraph law with \(\tanh L_e=t_e^2\) and sources \(T_B\). In the two-source case its partition ratio to the vacuum is the Ising correlation of those quotient vertices. The quotient generally has unbounded degree. For example, two odd rails with \(N\) connecting even rungs contract to two vertices with \(N\) parallel edges, giving correlation \(\tanh(N\operatorname{arctanh}u)\to1\) at fixed \(u=t^2>0\). Thus \(5t_c^2<1\) is not a uniform subcriticality assertion on the contracted graph.

## Auxiliary current law and vacuum FK support

The useful spatial estimate instead starts before the four-source joining conditioning. Define
\[
\mathcal M_{4,G}=\langle M_1M_2M_3M_4\rangle_G.
\]
Choose the endpoint tuple with probability proportional to
\(\prod_iw_i(x_i)\langle\sigma_S\rangle_G\), normalized by \(\mathcal M_{4,G}\), and then sample two independent currents with sources \((S,\varnothing)\). Denote this auxiliary probability by \(\mathbb P_{\rm aux,G}\). Let \(\mathbb P_{\rm pair,\mathbf w,G}\) denote the original two-pair current mixture, whose tuple weight is \(\prod_iw_i(x_i)G(x_1,x_2)G(x_3,x_4)/(C_{12}C_{34})\). Switching gives
\[
\boxed{
\mathbb P_{\rm aux,G}(E_4)=\frac{D_G}{2\mathcal M_{4,G}},
\qquad
\mathbb P_{\rm aux,G}(\,\cdot\mid E_4)
=\mathbb P_{\rm pair,\mathbf w,G}(\,\cdot\mid E_4)
\quad\text{on endpoints and total-current records}.
}
\tag{RP8}
\]
The filled-component marginal of this common conditional law is \(\nu_{\mathbf w,G}\). Thus the auxiliary ensemble changes neither the target conditioned law nor its original source weights. Its precise normalizer is essential below.

Here is the conditional support law at fixed \(b=k\pmod2\) in this auxiliary ensemble. For fixed labeled total multiplicity \(k\), the current-color count is \(2^{|k|-|V|+c(k)}\), because every support component contains an even number of sources. Sum the multiplicities edge by edge. An odd edge contributes \(\sinh(2J_e)\). An unoccupied even edge contributes one; an occupied even edge contributes \(\cosh(2J_e)-1\). Therefore, conditional on \(B\), the extra occupied edges \(\omega\subseteq E\setminus B\) have weight
\[
\boxed{
2^{c(B\cup\omega)}
\prod_{e\in\omega}\bigl(\cosh(2J_e)-1\bigr).
}
\tag{RP9}
\]
This is a vacuum FK-Ising law with all \(B\)-edges forced open. On complement edges,
\[
p_e^{\rm FK}=1-\frac1{\cosh(2J_e)},\qquad
L_e=\tfrac12\log\cosh(2J_e),\qquad
\tanh L_e=t_e^2.
\tag{RP10}
\]
It has no residual source-connectivity constraint. Such a constraint reappears only when conditioning on \(E_4\).

Equivalently, the auxiliary odd-graph marginal is (RP7) with \(\mathcal H_{T_B}\) replaced by \(\mathcal H_\varnothing\), and its normalization is \(\mathfrak Z_0\mathcal M_{4,G}\). Thus joining at fixed \(b\) has probability \(\mathcal H_{T_B}/\mathcal H_\varnothing\): one or the indicated quotient two-point function. This gives both the exact conditional bridge law and the normalizer that the spatial estimate must preserve.

## Exploration away from the odd graph

Now take a finite free cubic graph with homogeneous coupling \(\beta_c\), and condition on the source tuple and \(b\) under the auxiliary law. Write \(\mathcal B(b)\) for all vertices incident to a \(b\)-edge in that graph. Fix \(z\in\mathbb Z^3\), integer \(h\ge1\), and use the open cube
\[
\Lambda_h(z)=\{v:|v-z|_\infty<h\},
\qquad I=\mathcal B(b)\cap\Lambda_h(z).
\tag{RP11}
\]
Under the vacuum FK law (RP9), reveal the complete clusters meeting \(I\), including their open internal edges and closed boundary edges. Let their union be \(S(I)\). Complete-cluster factorization leaves an FK law on the induced remainder, with free holes and the same forced odd edges that survive outside the revealed set. Every odd edge incident to a remaining vertex inside \(\Lambda_h(z)\) has disappeared: its endpoint there would belong to \(I\subseteq S(I)\).

On \(E_4\), let \(K\) be the component containing all four sources. Consider
\[
\mathcal A_{z,h}
=\{E_4,\ z\in K,\ \operatorname{dist}_\infty(z,\mathcal B_K)\ge h\}.
\]
This event forces \(K\cap I=\varnothing\), hence \(K\cap S(I)=\varnothing\). Every marked source is incident to an odd edge, so on this event all sources lie outside \(\Lambda_h(z)\). Consequently the cluster of \(z\) in the remainder must reach the outer boundary of that cube.

There are no forced odd edges in the remaining cube. Its holes have free, not wired, boundary. Conditional exterior connections induce an arbitrary partition only on the outer boundary, which is dominated by maximal wired boundary for FK-Ising. Restoring the missing interior vertices and their positive complement couplings can only increase that boundary-connection probability. It is therefore at most the plus-boundary Ising magnetization at \(z\) in the full cube with coupling
\(L_c=\operatorname{arctanh}(t_c^2)\).

Here the plus boundary fixes the external neighbors of \(\Lambda_h(z)\), at distance \(h\), to \(+1\), and retains coupling \(L_c\) on the incident crossing edges. For completeness, its high-temperature expansion gives the path bound
\[
\langle\sigma_z\rangle^+_{\Lambda_h(z),L_c}
\le\sum_{\gamma:z\to\partial_{\rm ext}\Lambda_h(z)\ {\rm self\ avoiding}}
\prod_{e\in\gamma}\tanh L_c
\le\sum_{n\ge h}6\cdot5^{n-1}(t_c^2)^n
=C_0\rho^h,
\quad C_0=\frac6{5(1-\rho)}.
\tag{RP12}
\]
To see the first inequality directly, represent the positive boundary by a fixed ghost spin. Every high-temperature graph with sources \(z\) and the ghost contains a simple path from \(z\) to the boundary. Erasing a chosen path leaves an even graph with those path edges absent. Its positive partition sum is at most the original even partition sum. Sum over the possible paths; each has at least \(h\) ordinary lattice edges before reaching the boundary. This also justifies the bound for irregular remaining domains by the preceding wired comparison.

The estimate is uniform in the revealed clusters, the odd graph, the endpoints, and the outer free box. Integrating those conditionings proves
\[
\boxed{
\mathbb P_{\rm aux,G}(\mathcal A_{z,h})\le C_0\rho^h.
}
\tag{RP13}
\]
The factor \(\rho\) comes from the original cubic geometry after removing the local odd vertices, not from a degree bound on the quotient graph.

## Exact normalization and critical passage

Dividing (RP13) by the joining probability in (RP8) gives
\[
\nu_{\mathbf w,G}
\bigl(z\in K,\operatorname{dist}_\infty(z,\mathcal B_K)\ge h\bigr)
\le \frac{2\mathcal M_{4,G}}{D_G}C_0\rho^h.
\tag{RP14}
\]
At each fixed \(R\), the critical joint internal-record law passes the event on the left through total variation. Although its finite proof explored clusters outside \(K\), the resulting event uses only \(K\) and its internal parity record. The two normalizers converge through finite spin moments, with \(D_R>0\). No infinite exterior odd-graph law is needed.

Choose \(C_0'\) containing the four physical supports and set \(m_R=\min_{|v|_\infty\le2C_0'R}G(v)\). The usual four-spin pairing bound gives
\[
\mathcal M_{4,R}\le
\sum_{ij\mid k\ell}C_{ij,R}C_{k\ell,R}.
\]
For each of those three pairings, the retained-pair source star gives
\[
D_R\ge2m_R^2W_{k,R}W_{\ell,R}C_{ij,R},
\qquad W_{i,R}=\sum_xw_{i,R}(x).
\]
Since the original supports are separated by a fixed positive physical distance, the infrared upper bound gives \(C_{k\ell,R}\le C W_{k,R}W_{\ell,R}/R\). Apply the retained-pair lower bound separately to each pairing. This proves
\[
\boxed{
\frac{2\mathcal M_{4,R}}{D_R}
\le\frac{C}{R m_R^2}\le CR^3.
}
\tag{RP15}
\]
The last inequality uses only the already proved critical \(m_R\ge cR^{-2}\). No lower continuum amplitude or assumed critical exponent enters this cancellation.

The exact critical point estimate is therefore
\[
\boxed{
\nu_{R,\mathrm{crit}}
\bigl(z\in K,\operatorname{dist}_\infty(z,\mathcal B_K)\ge h\bigr)
\le C_0\frac{2\mathcal M_{4,R}}{D_R}\rho^h
\le\frac{C\rho^h}{R m_R^2}.
}
\tag{RP16}
\]
This proves (RP2). It handles the rare joining conditioning explicitly, rather than applying a vacuum subcritical estimate directly to a pair-sourced quotient.

The existing escape theorem gives \(\nu_R(K\not\subseteq\Lambda_{R^5})\le C/R\). Inside that cube there are \(O(R^{15})\) possible vertices \(z\). Thus (RP2), followed by a union bound, gives
\[
\nu_R\left(\max_{z\in K}
\operatorname{dist}_\infty(z,\mathcal B_K)\ge h_R\right)
\le C/R+CR^{18}\rho^{h_R}\le C'/R
\tag{RP17}
\]
when \(A>19/|\log\rho|\). The order of limits remains outer free-box exhaustion at fixed \(R\), then \(R\to\infty\).

## Odd-component chain and occupation transfer

On the good event in (RP17), form a graph whose vertices are the connected components of the odd-edge graph with vertex set \(\mathcal B_K\), joining two whenever their vertex sets have \(\ell^\infty\)-distance at most \(2h_R+1\). This proximity graph is connected. Indeed, along any nearest-neighbor path in \(K\), choose an odd-edge vertex within \(h_R\) of each path vertex. Consecutive choices are at distance at most \(2h_R+1\), producing the required component chain. Attached vacuum odd components may occur in that chain.

In particular, for the radii measured from the fixed origin,
\[
\nu_R(\operatorname{rad}K>L+h_R)
\le\nu_R(\operatorname{rad}\mathcal B_K>L)+C/R
\quad(L\ge0).
\tag{RP18}
\]
Thus the even layer and its decorations contribute only a logarithmic spatial discrepancy, with a controlled error; the remaining escape problem is an odd-component proximity problem.

The same event gives, simultaneously for every finite vertex set \(V\),
\[
|K\cap V|\le(2h_R+1)^3
|\mathcal B_K\cap V^{+h_R}|,
\qquad V^{+h}=\mathcal N_h(V).
\tag{RP19}
\]
Assign each vertex in \(K\cap V\) to a nearby odd-edge vertex. Each assigned vertex lies in one cube of radius \(h_R\), proving the count. For the already constructed thermal shell \(V_R\), the [critical contact theorem](fourth-monotone-contact.md), equation (12), consequently yields
\[
\nu_R\left(
|\mathcal B_K\cap V_R^{+h_R}|
\ge\frac{c}{\kappa_R(\log R)^2}
\right)\ge1-C/R.
\tag{RP20}
\]
Here \(\kappa_R\) is exactly the previously proved thermal staircase parameter. Since \(h_R=o(R)\), the enlarged shell remains in a fixed compact source-excluding physical region for all sufficiently large \(R\). No rate for \(\kappa_R\), divergence of the displayed lower bound, or stronger occupation exponent is asserted. A collar separating one source from all the others already has deterministic linear odd-path contact by parity; (RP20) is an additional transfer statement, not an improvement of that fact.

## Scope and verification

The exact contracted law explains both the small local weight and its limitation: contracted odd components can have large boundary degree, and conditioning their two quotient sources to connect can force a long even bridge. The new estimate avoids that false uniform subcriticality claim by exploring under the auxiliary vacuum FK law, then paying the exact, polynomially controlled joining normalization.

The geometric conclusion controls distance to all odd-edge vertices inside \(K\), including attached vacuum odd components. It does not bound the arclength of an even bridge, force the two source-bearing odd components to lie close to one another, estimate the probability of their long proximity chain, or improve the full-component radius exponent. The full non-Gaussian bulk limit remains unresolved.

Two independent preliminary reconstructions passed the conditional FK law, complete-cluster exploration with free holes, open-cube convention, path bound, source normalization, and fixed-scale critical passage. The research lead independently read and passed the complete companion before canonical promotion. The [independent actual-file review](residue-parity-response-review.md) then passed this full derivation and the final canonical manuscript, including the Hausdorff consequence and occupation transfer. No numerical experiment, changed source profile, navigation edit, or commit was used.
