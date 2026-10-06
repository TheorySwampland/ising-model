# Rooted connection source order: a conditional obstruction and a controlled repair

Written 2026-10-06. This note continues the single-bridge criterion in [reflected multipoint response](reflected-multipoint-response.md), without changing that frozen note or its checker/report. The unconditioned rooted source ordering proposed below is **not proved or disproved here**. The definite results are a tree-graph theorem, an exact counterexample to freezing the first current in a proposed three-color proof, and a compensated signed transport bound with error term \(f_u Q_A(M_w>0)\). Retaining the positive root-component union-bound slack removes the root multiplicity from this error for every odd number of ports. The error has the already proved critical \(m^{-\kappa}\) control, but does not close the strict reflected pairing inequality.

## 1. The proposed comparison and its exact three-current form

Let \(G=(V,E)\) be a finite connected zero-field ferromagnet with positive couplings. Use the current weights and partition functions

\[
w(n)=\prod_e\frac{J_e^{n_e}}{n_e!},\qquad
Z_A=\sum_{\partial n=A}w(n),\qquad
g_A=Z_A/Z_0.
\]

Write \(Q^{A,B}=\mu_A\otimes\mu_B\), and interpret every connection in the support of the indicated current sum. Fix distinct \(u,p,w\), and an even set \(B\) disjoint from these three vertices. The question relevant to the single-bridge criterion is

\[
Q^{up,B}(u\leftrightarrow w)
\stackrel{?}{\ge}
Q^{up,0}(u\leftrightarrow w)
=\frac{G_{uw}G_{wp}}{G_{up}}.
\tag{1?}
\]

The final equality is ordinary switching: switching \(u,w\) changes the sources \((up,0)\) to \((wp,uw)\), and the latter first/second source paths make the required connection certain. This source-exact identity was already proved and attributed in [current endpoint response, Eq. (3)](current-endpoint-response.md).

After clearing the positive normalizers, (1?) is equivalent to

\[
Z_0\!
\sum_{\partial n_1=up,\,\partial n_2=B}
w(n_1)w(n_2)\mathbf1_{\{u\leftrightarrow w\text{ in }n_1+n_2\}}
\stackrel{?}{\ge}Z_BZ_{uw}Z_{wp}.
\tag{2?}
\]

Equivalently, under three independent currents with sources \(up,B,0\),

\[
\mathbb E\left[
\mathbf1_{\{u\leftrightarrow w\text{ in }n_1+n_B\}}
-\mathbf1_{\{u\leftrightarrow w\text{ in }n_1+n_0\}}
\right]\stackrel{?}{\ge}0.
\tag{3?}
\]

The two events in (3?) share the same first current. They cannot be compared by declaring a general source-conditioned support domination.

## 2. What the published partial monotonicity actually says

The primary source inspected was Duminil-Copin–Lis–Qian, [*Conformal invariance of double random currents II: tightness and properties in the discrete*, author PDF dated November 23, 2021](https://www.unige.ch/~duminil/publi/2021XORII.pdf), §3.2, Lemma 3.3 on printed p. 17, together with the preceding cluster-factorization proof on printed pp. 15–17. Its source monotonicity requires the **added source set to be contained in one target set of the connection event**. The discussion at the start of §3.2 explicitly distinguishes these selected monotonicities from positive association of the double current.

For (1?), the added sources \(B\) are disjoint from \(u,p,w\); the requirement is absent. Taking a larger target set is legitimate, but adds precisely the event that becomes the error in §5. This source pin is not a proof of (1?).

The relevant finite cluster argument is elementary and will be proved directly below. It uses ordinary GKS after deleting a component whose vertex set avoids the added sources. It does not compare the full laws of source-conditioned currents.

## 3. A rigorous tree version

**Proposition.** On a finite tree, replacing the second vacuum current by a current with any admissible even source set \(B\) admits a coupling that increases its entire positive support. Consequently (1?) holds, and so does the corresponding inequality for every increasing function of the union with an arbitrary independent first current.

**Proof.** Delete an edge \(e\), and let \(V_e\) be either resulting vertex component. Every current with sources \(B\) must have

\[
n_e\bmod2=|B\cap V_e|\bmod2.
\tag{4}
\]

Conversely these edge parities satisfy all vertex source constraints, so they completely specify the parity sector on a tree. Current counts are therefore independent across edges, with each count a Poisson-type weight \(J_e^n/n!\) conditioned on its prescribed parity. In the vacuum sector every edge is even, and its positive-support probability is

\[
1-\frac1{\cosh J_e}.
\]

On an edge where (4) is odd, the sourced count is positive with probability one; on an edge where it is even, its support law equals the vacuum support law. Use the same support variable on unchanged edges and force presence on the odd edges. Independently sample the correct count conditional on each resulting support/parity state. This gives both current marginals and a pointwise inclusion of their supports. Retaining the same independent first current proves the assertion. \(\square\)

Cycles remove the unique-parity step in this proof. Indeed full source-support domination fails already for a four-cycle: at \(e^J=2\), a vacuum current has all four edges positive with probability \(41/353\), while a current sourced at two opposite vertices has that event with probability \(1/25\). These exact values follow by summing zero, positive even, and odd counts with weights \(4,1,3\). This is a counterexample to a general support ordering, not to the rooted two-current comparison (1?).

## 4. Freezing the first current gives a strict counterweight

Take vertices \(b,c,u,p,w\). Let \(H\) have the six edges of \(K_{2,3}\), with bipartition \(\{b,c\}\) and \(\{u,p,w\}\). Add the edge \(up\). All couplings can be any positive numbers. Under the three-current law in (3?) with \(B=\{b,c\}\), condition on

\[
n_1=\mathbf1_{\{up\}},\qquad
n_B+n_0=\mathbf1_H.
\tag{5}
\]

This event has positive probability. Each edge of \(H\) carries one labeled quantum in exactly one of the two remaining colors, and all four admissible colorings have the same weight \(\prod_{e\in H}J_e\). The vacuum color is an even subgraph of the theta graph \(H\), hence is exactly one of:

* the empty subgraph;
* the cycle made from the \(u\)-branch and \(p\)-branch;
* the cycle made from the \(u\)-branch and \(w\)-branch;
* the cycle made from the \(p\)-branch and \(w\)-branch.

The sourced color is the complementary edge set. The first current already joins \(u\) to \(p\). With the sourced color, \(u\) reaches \(w\) only in the first case, when all six edges belong to that color. With the vacuum color, it reaches \(w\) in exactly the last two cases. Therefore

\[
\boxed{
\mathbb P(u\leftrightarrow w\text{ in }n_1+n_B\mid(5))=\frac14,
\qquad
\mathbb P(u\leftrightarrow w\text{ in }n_1+n_0\mid(5))=\frac12.
}
\tag{6}
\]

Thus no proof may first freeze the complete \(up\)-current record and the other two colors' total, and then assert the desired connection ordering within each remaining two-color fiber.

This does **not** disprove the proposed full three-color compensation. If one conditions only on the total of all three currents, with one quantum on each of the seven edges, there are thirteen admissible colorings. Ten connect \(u,w\) in \(n_1+n_B\), while six connect them in \(n_1+n_0\). The finer fiber (5) contributes counts \((4,1,2)\), and its remaining nine colorings contribute \((9,9,4)\). The total conditional difference is therefore \(4/13>0\). A useful global recoloring would need the compensating changes to the first color; they cannot be discarded by conditioning.

The graph and conditioning in (5) are finite native current objects. Equation (6) is a conditional counterexample only. It asserts neither a counterexample in the unconditioned infinite critical state nor an impossibility theorem for all three-color arguments.

### What deletion of a root component controls

Let \(C_u\) be the component of \(u\), and let \(S\) avoid \(B\). Component factorization and GKS give

\[
Q^{up,B}(C_u=S)
=Q^{up,0}(C_u=S)\frac{g_B(G\setminus S)}{g_B(G)}
\le Q^{up,0}(C_u=S).
\tag{7}
\]

The source pair lies in \(S\) whenever either side is nonzero. All crossing edges have zero count in both currents; the two internal sums agree, and the outside second-current sums differ by the indicated source ratio. This is the same source-excluding component identity already proved in [current endpoint response, Eq. (2)](current-endpoint-response.md).

Equation (7) even decreases individual records on which the desired root-to-observation connection occurs. On the uniform five-cycle \(0,1,2,3,4,0\) with \(e^J=2\), take \(up=01\), \(w=2\), \(B=\{3,4\}\), and \(S=\{0,1,2\}\). Exact full-current summation gives

\[
Q^{01,0}(C_0=S)=\frac{900}{7999},\qquad
Q^{01,34}(C_0=S)=\frac{36}{361},\qquad
\frac{Q^{01,34}(C_0=S)}{Q^{01,0}(C_0=S)}=\frac{421}{475}<1.
\tag{8}
\]

For a precise residual, put \(E=\{w\in C_u\}\), \(H_B=\{C_u\cap B\ne\varnothing\}\), and \(r_B(S)=g_B(G\setminus S)/g_B(G)\) on \(S\cap B=\varnothing\). Then

\[
\begin{aligned}
Q^{up,B}(E)-Q^{up,0}(E)
={}&Q^{up,B}(E\cap H_B)-Q^{up,0}(E\cap H_B)\\
&-\mathbb E_{Q^{up,0}}[
\mathbf1_{E\cap H_B^c}(1-r_B(C_u))].
\end{aligned}
\tag{9}
\]

GKS controls the nonnegative loss in the last line and the total mass transferred to \(H_B\); it does not specify how much transferred mass also hits \(w\). This is the precise missing allocation in a direct root-record argument.

## 5. A valid comparison with a nonroot-hit error

There is a useful repair of (1?) that follows from the published partial source monotonicity, or directly from the same finite component argument. Put \(V_*=\{u,p\}\cup B\). For a possible \(w\)-component \(S\) avoiding \(V_*\), all sources are outside \(S\), so

\[
Q^{up,B}(C_w=S)
=Q^{up,0}(C_w=S)\frac{g_B(G\setminus S)}{g_B(G)}
\le Q^{up,0}(C_w=S).
\]

Indeed, inside \(S\) both currents are sourceless under both laws, their constrained inside weight is identical, and every crossing edge has zero count. The complete first-current outside factor \(Z_{up}(G\setminus S)\) cancels. The only surviving difference is \(Z_B(G\setminus S)/Z_0(G\setminus S)\), divided by its full-graph counterpart; GKS domain monotonicity bounds this ratio by one. If an outside source partition vanishes, the unnormalized factorization gives the same inequality directly.

Summing proves \(Q^{up,B}(w\leftrightarrow V_*)\ge Q^{up,0}(w\leftrightarrow V_*)\). The latter event contains \(w\leftrightarrow u\). Under the former law, the first pair current connects \(u,p\), so the target-hit event is the disjoint union of \(u\leftrightarrow w\) and

\[
E_B=\{w\leftrightarrow B,\ u\not\leftrightarrow w\}.
\]

Consequently

\[
\boxed{
Q^{up,B}(u\leftrightarrow w)
\ge Q^{up,0}(u\leftrightarrow w)-Q^{up,B}(E_B).
}
\tag{10}
\]

Unlike (1?), (10) is proved for arbitrary finite ferromagnetic graphs in the stated source geometry. Its proof retains the source locations throughout component deletion.

### Exact weighted conversion to a single all-source ensemble

Let \(P\) be odd of size \(k\), with \(u,w\notin P\) distinct, and set

\[
A=\{u\}\cup P,\quad f_u=g_A,\quad
h_p=g_{P\setminus\{p\}},\quad
Q_A=Q^{0,A}.
\]

For every \(x\notin P\), use \(f_x=g_{\{x\}\cup P}\), in particular \(f_w=g_{\{w\}\cup P}\).

In a total current under \(Q_A\), write

\[
K_u=|P\cap C_u|,
\qquad
M_w=|P\cap C_w|\,\mathbf1_{\{u\notin C_w\}}.
\tag{11}
\]

Thus \(K_u\) is odd and at least one, while \(M_w\) is zero or even and at least two. These are exactly the root and nonroot multiplicities in [source multiplicity response, Eqs. (2), (4)](source-multiplicity-response.md).

For each \(p\in P\), let \(B_p=P\setminus\{p\}\) and \(E_p=\{w\leftrightarrow B_p,\ u\not\leftrightarrow w\}\). Switching \(u,p\) and preserving this total-current event gives

\[
\begin{aligned}
G_{up}h_p Q^{up,B_p}(E_p)
&=f_u Q_A(u\leftrightarrow p,\ w\leftrightarrow B_p,\ u\not\leftrightarrow w)\\
&=f_u Q_A(u\leftrightarrow p,\ M_w>0).
\end{aligned}
\tag{12}
\]

The normalizing factor is exactly \(G_{up}h_p/f_u=Z_{up}Z_{B_p}/(Z_0Z_A)\). The event equivalence in the second line is also exact: when \(u\leftrightarrow p\) but \(u\not\leftrightarrow w\), the port \(p\) cannot belong to \(C_w\), so a hit on \(B_p\) is precisely a hit on \(P\). Summing (12) yields

\[
\boxed{
\sum_{p\in P}G_{up}h_pQ^{up,B_p}(E_p)
=f_u\mathbb E_{Q_A}[K_u\mathbf1_{\{M_w>0\}}].
}
\tag{13}
\]

This is one common-ensemble expectation, not a comparison between unrelated source-conditioned probabilities.

### Compensated pinned Gaussian and Ursell transport bounds

Put \(H=\{u\not\leftrightarrow w\}\), \(\alpha_p=G_{up}h_p\), \(q_p=Q^{up,B_p}(u\leftrightarrow w)\), and \(q_p^0=Q^{up,0}(u\leftrightarrow w)\). Define

\[
L=f_u Q_A(H)=f_u-G_{uw}f_w,
\qquad
R=\sum_p\alpha_p(1-q_p^0)
=\sum_p(G_{up}-G_{uw}G_{wp})h_p.
\]

The two equalities in spin correlations follow by switching \(u,w\), respectively in \(Q_A\) and in the pair-current identity (1). Switching \(u,p\) while retaining \(H\) also gives the exact identity \(\sum_p\alpha_p(1-q_p)=f_u\mathbb E_{Q_A}[K_u\mathbf1_H]\). Consequently the root-component union bound has an explicit nonnegative slack:

\[
\begin{aligned}
R-L
&=f_u\mathbb E_{Q_A}[(K_u-1)\mathbf1_H]
+\sum_p\alpha_p(q_p-q_p^0)\\
&\ge f_u\mathbb E_{Q_A}[(K_u-1)\mathbf1_H-K_u\mathbf1_{\{M_w>0\}}]\\
&=f_u\mathbb E_{Q_A}[(K_u-1)\mathbf1_{H\cap\{M_w=0\}}]
-f_u Q_A(M_w>0)\\
&\ge-f_u Q_A(M_w>0).
\end{aligned}
\tag{14}
\]

The first inequality uses (10) and the exactly normalized sum (13). The next equality uses \(\{M_w>0\}\subset H\): on this event the difference \((K_u-1)-K_u\) is exactly \(-1\). The remaining expectation is nonnegative because every root component contains at least one port. This compensation works for every odd \(k\); replacing its positive term by zero before combining the errors would lose this improvement.

The resulting spin inequality is

\[
\boxed{
f_u-G_{uw}f_w
\le\sum_p(G_{up}-G_{uw}G_{wp})h_p
+f_u Q_A(M_w>0).
}
\tag{15}
\]

The left side is \(\operatorname{Cov}(\sigma_u,\sigma_P\mid\sigma_w=+1)\); the terms in the sum are \(\operatorname{Cov}(\sigma_u,\sigma_p\mid\sigma_w=+1)\,\langle\sigma_{P\setminus\{p\}}\rangle\). These identifications use zero-field spin-flip symmetry, which leaves all even moments unchanged under the indicated single-spin conditioning.

Define \(D(x;P)=\sum_pG_{xp}h_p-f_x\ge0\); indeed ordinary switching gives \(D(x;P)=f_x\mathbb E_{Q^{0,xP}}[K_x-1]\). Rearranging (14) proves the signed transport estimate

\[
\boxed{
\begin{aligned}
D(u;P)-G_{uw}D(w;P)
&\ge f_u\mathbb E_{Q_A}[(K_u-1)\mathbf1_{\{u\not\leftrightarrow w,\ M_w=0\}}]
-f_u Q_A(M_w>0)\\
&\ge-f_u Q_A(M_w>0).
\end{aligned}
}
\tag{16}
\]

At three ports \(D=-U_4\). This proves an approximate version of the single-bridge necessary condition, with a specified nonnegative error; it does not prove its zero-error version.

The root-excluding estimate proved in [source multiplicity response, Theorem 1, Eq. (7)](source-multiplicity-response.md) now gives

\[
\boxed{
Q_A(M_w>0)
\le\sum_{\{s,t\}\subset P}
\omega_{st}(A)q_w^{st},
\quad
\omega_{st}(A)=\frac{G_{st}g_{A\setminus\{s,t\}}}{f_u},
\quad q_w^{st}=\frac{G_{ws}G_{wt}}{G_{st}}.
}
\tag{17}
\]

Its short proof remains explicit: switching \(w,s\) on \(\{w\leftrightarrow s,w\not\leftrightarrow u\}\) leaves a second current with sources \(w,u,P\setminus\{s\}\). Its \(w\)-component avoids \(u\), so it contains some \(t\in P\setminus\{s\}\). A union bound, addition of a fresh vacuum current, and switching \(w,t\) give

\[
Q_A(w\leftrightarrow s,w\not\leftrightarrow u)
\le\sum_{t\in P\setminus\{s\}}
\frac{G_{ws}G_{wt}g_{A\setminus\{s,t\}}}{f_u}.
\]

Sum over \(s\) to bound \(\mathbb E M_w\), and use \(M_w\ge2\) on its positive event. This proves (17). No source stochastic ordering is used. At \(k=1\) the error is identically zero. For every larger odd \(k\), the multiplicity \(K_u\) has already been removed from the error by (14), before the pair sum is applied.

### Actual critical rate and remaining limits

All source sets and observation points are fixed before the infinite-volume passage. For the quantitative consequence, first combine the finite inequalities (16)–(17). The resulting statement contains only finitely many spin correlations and positive source-correlation denominators, so free-box exhaustion passes it directly to the prescribed critical bulk state. This passage does not assume convergence of an unrestricted three-current connection event. If the native interpretation of the error in (13) or (16) is desired, only the marked components of \(Q_A=\mu_0\otimes\mu_A\) are needed: their local convergence and almost sure finiteness, audited in [the annealed note](annealed-domain-mixing.md) and [source multiplicity response](source-multiplicity-response.md), justify the corresponding finite-component-record exhaustion. No finiteness of a general three-current union is assumed.

For the actual nearest-neighbor critical model on \(\mathbb Z^3\), if every port has distance at least \(m\) from \(w\), the established bridge bound gives \(q_w^{st}\le C_\kappa m^{-\kappa}\) for every fixed \(0<\kappa<1/3\). Since \(0\le\omega_{st}\le1\),

\[
D(u;P)-G_{uw}D(w;P)
\ge-C_\kappa\binom{k}{2} f_u m^{-\kappa}.
\tag{18}
\]

The estimate is uniform in the mutual directions and separations of the ports. It is a bulk critical estimate; applying the same rate to a free half-space graph would require its own bridge input.

For the artificial one-matching-edge construction of the preceding reflection note, the exact slack is \(D(u;P)-tG_{uw}D(w;P)\). Since \(D(u;P)\ge0\), writing this as \((1-t)D(u;P)+t[D(u;P)-G_{uw}D(w;P)]\) shows that its possible negative part is bounded by \(t\) times the error in (16). A decaying error is still an error. These bounds neither establish the strict single-bridge sign nor control all matching edges of an actual mirror simultaneously. They supply no special-conformal cancellation after dividing by a mesh.

## 6. Exact checks and their limited scope

[The checker](../code/check_rooted_connection_source_order.py) and [its report](../output/rooted-connection-source-order-checks.json) retain a minimal collection of exact certificates. For two current counts on an edge with \(e^J=2\), the five compressed states—both zero, occupied parity \(00\), \(10\), \(01\), \(11\)—have integer weights

\[
16,\ 9,\ 15,\ 15,\ 9.
\]

These sum all current counts analytically. The checker verifies their source partition functions, the vacuum rooted-connection identity, and the exact weighted \(B\)-hit identity (13), including its common \(Z_0^2\) normalization. On the same configurations it also checks (15) and the stronger first line of (16), retaining the positive root-component slack. The retained five five-vertex graphs are the cycle, cycle with a chord, \(K_{2,3}\), house, and wheel, all at \(e^J=2\). Their 150 disjoint-source rooted comparisons have no counterexample to (1?). The report also verifies (6), (8), the four-cycle support counterexample, and all 64 simple five-vertex total graphs with prescribed four-source boundary: 58 admit the required three-colorings, with 352 admissible colorings in total and no negative full-total fiber.

A bounded exploratory check additionally tested nine specified nonuniform five-vertex fixtures and six six-vertex fixtures; these also gave no violation. They are not used to establish an inequality or to infer a general positivity claim, and the retained executable intentionally focuses on the minimal certificates above. No randomized search was performed for this continuation. The three-color total-current inequality (3?) remains open in this work; only the conditional shortcut (5)–(6) has been refuted.
