# A vacuum–remote-pair parity comparison on two fixed windows

Ising 3.3.1; complete scratch author lemma, 2026-10-09 UTC. The task and the SD denominator route were posed by root; /root/p39_vacuum_window supplied the finite local geometry, refill, support argument and complete estimate below. Both are author contributors. This is not an independent review. All canonical files, peer units and earlier frozen manuscripts remain unchanged.

The conclusion is a quantitative comparison of **current parity marginals**. It keeps the original critical free nearest-neighbor Ising state and uses no IIC or growing-path insertion. Its finite-window constant is allowed to depend on the window size. The later use in the original NS experiment requires the separate component-transport and finite-history argument; that use is not asserted here.

## 1. Statement and exact scope

Write \(G(z,z')=\langle\sigma_z\sigma_{z'}\rangle\) in the critical free state on \(\mathbb Z^3\), \(t=\tanh\beta_c\in(0,1)\), and \(\mathsf P^A\) for its fixed-finite-source free current law. Only the local parity \(\eta_e=n_e\bmod2\) is used. Total variation is one half of the finite probability mass-function difference.

Fix an integer \(m\ge1\). Let \(W\) be any subset of the internal nearest-neighbor edges of one or two cubes \(c_i+\Lambda_m\), where \(\Lambda_m=\{z:|z|_\infty\le m\}\). For two windows assume \(|c_1-c_2|_\infty>2m+4\). Put

\[
 B_i=c_i+\Lambda_{m+1},\qquad
 K_m=2|E(\Lambda_{m+1})|,
 \qquad q_m=(t/2)^{K_m}>0.
 \tag{VW1}
\]

The factor two gives constants valid for either number of windows. If an edge-window convention includes edges with only one endpoint in \(\Lambda_m\), replace \(m\) throughout by \(m+1\). Let distinct \(x,y\) be outside every \(B_i\). Then

\[
\boxed{
 \left\|\mathsf P^{xy}(\eta_W\in\cdot)
       -\mathsf P^\varnothing(\eta_W\in\cdot)\right\|_{\rm TV}
 \le \min\left\{1,
 \frac{t^{1-2K_m}}{q_m}
 \sum_{e=uv\in W}
 \frac{G(u,x)G(v,y)+G(u,y)G(v,x)}{G(x,y)}\right\}.}
 \tag{VW2}
\]

This is an infinite-volume assertion obtained from fixed-source free-box limits; the proof specifies that passage. Its right-hand side involves only undeleted original-lattice two-point functions.

In particular, take the centers from \(\{a,b\}\), suppose all four marks have sup-norm at most \(MR\), and suppose their six mutual sup-norm distances are at least \(rR\), with \(M\ge1\), \(0<r<1/4\) fixed. On exactly the existing IM-H family, with \(a_R=\Theta_R/R^3\), ID3 and ID7 give, for sufficiently large \(R\),

\[
 G(x,y)\ge c_{H,M}a_R,
 \quad \max_{z\in\cup_i B_i,\,w\in\{x,y\}}G(z,w)
       \le C_{H,r}a_R.
 \tag{VW3}
\]

For the upper estimate one applies the same IM-H bound with distance \(rR/2\); the displacement by a fixed \(m+1\) is absorbed by the sufficiently large \(R\) condition. Consequently

\[
\boxed{
 \left\|\mathsf P^{xy}|_{\eta_W}
       -\mathsf P^\varnothing|_{\eta_W}\right\|_{\rm TV}
 \le C_{m,t,H,M,r}\,a_R\longrightarrow0
 \quad\text{if }a_R\longrightarrow0.}
 \tag{VW4}
\]

The bound is uniform over the window shapes, both window translations, the four marks in that macro sector, and every parity pattern encountered below. ID3 also gives \(a_R\le C_H\delta_R\) on the stipulated collapse branch, so VW4 is then at most \(C_{m,t,H,M,r}\delta_R\). No IP-H moment hypothesis is needed for this lemma itself. Neither existence of that branch nor vanishing outside its assumptions is claimed.

## 2. Local geometry after finitely many exposed edges

Let \(F\subseteq W\), and set \(H_F=\mathbb Z^3\setminus F\). The graph \(H_F\) has one infinite component \(I_F\). Every finite component lies inside one of the inner cubes \(c_i+\Lambda_m\). Here are the elementary geometric facts needed for a uniform proof.

The vertex shell \(S_i=B_i\setminus(c_i+\Lambda_m)\) is connected by its internal lattice edges in dimension three. None of those edges belongs to \(F\). The enlarged cubes are disjoint and separated. A lattice path outside the inner cubes can be continued to an arbitrarily far vertex while avoiding their interiors: whenever a path would cross an inner cube, replace that excursion by a path along its connected shell. The shells do not meet the other inner cube. Thus every vertex outside the inner cubes belongs to the same infinite component. Equivalently the exterior of two disjoint cubes is connected; the preceding shell detours give this directly.

If a vertex in the \(i\)-th inner cube belongs to \(I_F\), take an \(H_F\)-path from it to the exterior and stop at its first exit from that inner cube. This path stays in \(B_i\) and ends in \(S_i\). Therefore the restriction \(H_F\cap B_i\) has exactly one component containing its shell and every local vertex of \(I_F\). All its other components are whole finite components of \(H_F\), contained in the inner cube. No path connecting the two distant windows is required for these local statements.

Now give the exposed edges a parity pattern \(\omega\in\{0,1\}^F\), and let

\[
 C=\partial\{e\in F:\omega_e=1\},\qquad
 C_i=C\cap(c_i+\Lambda_m).
 \tag{VW5}
\]

Every \(C_i\) has even cardinality: it is the boundary of the odd exposed edges in that window, and the two sets of exposed edges have disjoint vertex sets.

**Shared feasibility.** The correlations \(g_{H_F}(C)\) and \(g_{H_F}(C\triangle\{x,y\})\) vanish on precisely the same patterns. Indeed \(x,y\in I_F\); adding them changes no finite-component parity and changes the infinite-component parity by an even number. An odd number of sources in a finite component forces the free correlation to be zero, by its independent global spin-flip symmetry. If every finite component has even source parity, then in each window the shell component has even \(C_i\)-parity too, because \(|C_i|\) and the parities of the other components are even. Pair the sources within each connected component of \(H_F\cap B_i\), join each pair by a path there, and reduce the path union modulo two. This constructs

\[
 \tau\subseteq\bigcup_i E(H_F\cap B_i),
 \qquad\partial\tau=C,
 \qquad |\tau|\le K_m.
 \tag{VW6}
\]

The remote pair \(x,y\) additionally has a finite connecting path in \(I_F\). Thus both source sets have finite T-joins and strictly positive free correlations. This proves both directions of the support claim, including all zero cases. The same reasoning applies with \(F\) replaced by \(F\cup\{e\}\) for the next edge \(e\in W\setminus F\). Hence a next-answer branch has zero probability under one law exactly when it has zero probability under the other.

**Uniform original normalizer.** For any feasible pattern, finite-volume parity summation and the involution \(\eta\mapsto\eta\triangle\tau\) give

\[
 g_{H_F}(C)
 =\mathsf E_{H_F}^{\varnothing}
       t^{|\tau|-2|\eta\cap\tau|}
 \ge t^{|\tau|}\ge t^{K_m}.
 \tag{VW7}
\]

The identity is first evaluated in any free box containing the fixed \(\tau\), and then passed to the fixed-source limit. This proof makes the denominator uniform over all feasible local patterns. A general even source set spread between the two windows need not admit VW6; its even parity **in each** window is essential.

## 3. A remote-pair denominator after the local deletions

The lower bound

\[
\boxed{G_{H_F}(x,y)\ge q_m G(x,y)}
 \tag{VW8}
\]

holds uniformly over \(F\subseteq W\). It must be proved in addition to VW7; monotonicity alone gives the opposite direction.

Work first in a finite free ambient cube large enough to contain \(x,y\) and all \(B_i\) with room outside their boundaries. Write

\[
 \mathcal Z_G^A=\sum_{\partial\eta=A}t^{|\eta|},
 \qquad D_F=\{\eta_e=0\text{ for every }e\in F\}.
 \tag{VW9}
\]

Summing integer-current multiplicities at fixed parity gives a common factor \(\prod_e\cosh\beta_c\), which cancels in spin correlations and in the parity law. Condition the pair-source parity law on all edges outside \(\bigcup_i E(B_i)\). For every feasible exterior assignment, the internal boundary requirement in each \(B_i\) is an even set of shell vertices. The crossing parity is even because neither \(x\) nor \(y\) is in \(B_i\), and summing all vertex boundary parities in that box counts each internal edge twice.

Join those shell vertices inside the connected shell, using no edge of \(F\). Set all other internal edges to zero. This is a feasible refill of that interior boundary. If \(K\le K_m\) is the total number of internal edges in the selected \(B_i\), its weight is at least \(t^K\); every possible internal configuration has weight at most one, and there are at most \(2^K\) configurations. Therefore

\[
 \mathsf P_G^{xy}(D_F\mid\eta_{E(G)\setminus\cup_i E(B_i)})
 \ge(t/2)^K\ge q_m,
 \qquad \mathsf P_G^{xy}(D_F)\ge q_m.
 \tag{VW10}
\]

This is a finite conditional counting proof. It does not presume injectivity of the refill map or independence of the two exteriors. Finite components trapped by \(F\) are filled with zero parity and cause no difficulty here, since the pair sources are outside both boxes.

The exact parity partition identity is

\[
 \frac{G_{H_F}(x,y)}{G_G(x,y)}
 =\frac{\mathsf P_G^{xy}(D_F)}{\mathsf P_G^{\varnothing}(D_F)}
 \ge\mathsf P_G^{xy}(D_F)\ge q_m.
 \tag{VW11}
\]

The denominator is positive; for example the all-zero parity configuration already gives this at finite volume, and the same refill gives a uniform positive bound in the vacuum law too. The probabilities in VW11 are parity events. They are not identified with integer-current events \(n_e=0\); the extra cosh factors for that different event would cancel only in the displayed ratio. Fixed-source exhaustion proves VW8 in the critical infinite lattice.

Finally GKS, or directly the nonnegative double-current feasibility allocation of SD3, gives

\[
 g_{H_F}(C\triangle\{x,y\})
 \ge g_{H_F}(C)G_{H_F}(x,y),
\]
\[
\boxed{
 g_{H_F}(C)g_{H_F}(C\triangle\{x,y\})
 \ge t^{2K_m}q_m G(x,y).}
 \tag{VW12}
\]

For completeness the cited allocation proves the first inequality without a source quotient: at total boundary \(C\triangle\{x,y\}\), the product \(Z_CZ_{xy}\) is the sum of the nonnegative total-current weights times the feasibility indicator for \(C\); \(Z_\varnothing Z_{C\triangle xy}\) is the same sum without that indicator. Division by \(Z_\varnothing^2\) gives the assertion. Fixed-source limits preserve it.

## 4. One conditional parity answer

Expose the edges of \(W\) in any deterministic order. At a common feasible prefix use the notation \(F,C,H=H_F\) above, and let the next edge be \(e=uv\), \(D=H\setminus\{e\}\), \(E=\{u,v\}\), \(X=\{x,y\}\). Put

\[
 A_0=g_D(C),\quad B_0=g_D(C\triangle E),\quad
 A_1=g_D(C\triangle X),\quad B_1=g_D(C\triangle E\triangle X),
 \quad d=1+t g_D(E).
 \tag{VW13}
\]

The conditional odd probabilities under the vacuum and remote-pair laws are respectively \(p=tB_0/(A_0+tB_0)\) and \(q=tB_1/(A_1+tB_1)\). Restoring the edge gives \(A_0+tB_0=d g_H(C)\) and \(A_1+tB_1=d g_H(C\triangle X)\). Thus, including forced branches,

\[
 |p-q|=
 \frac{t|A_0B_1-B_0A_1|}
      {d^2g_H(C)g_H(C\triangle X)}.
 \tag{VW14}
\]

All denominators are positive by the shared-feasibility argument. The finite arbitrary-source determinant SD2 gives

\[
 |A_0B_1-B_0A_1|
 \le g_D(E\triangle X)-g_D(E)g_D(X)
 \le G_D(u,x)G_D(v,y)+G_D(u,y)G_D(v,x).
 \tag{VW15}
\]

The second inequality is the finite Lebowitz four-point inequality; it too follows from the same allocation. At total current boundary \(\{u,v,x,y\}\), the covariance on its left is the total-current sum times \(\mathbf1_{\{u\not\leftrightarrow v\}}\). On this event the even source parity of every support component forces \(u\) to be connected to either \(x\) or \(y\). The two crossed pair products are the corresponding sums with indicators \(\mathbf1_{\{u\leftrightarrow x\}}\) and \(\mathbf1_{\{u\leftrightarrow y\}}\). Indicator domination proves VW15. The four physical vertices here are distinct since the queried edge is local and the two target vertices are outside the enlarged windows.

Two-point ferromagnetic monotonicity gives \(G_D(z,w)\le G(z,w)\). It can equivalently be obtained by restoring each missing edge and using the nonnegative covariance in SD7, followed by the free outer-volume limit. Since \(d\ge1\), combining VW12–VW15 yields the prefix-uniform estimate

\[
\boxed{
 |p-q|\le
 \frac{t^{1-2K_m}}{q_m}
 \frac{G(u,x)G(v,y)+G(u,y)G(v,x)}{G(x,y)}.}
 \tag{VW16}
\]

No positive lower bound for an infeasible source on \(D\) has been introduced. If the next answer is forced, the common support makes both kernels the same forced kernel and its TV is zero; VW14–VW16 remain valid.

## 5. The whole parity window and passage order

The two laws have identical support for every exposed prefix. Couple their next Bernoulli answers maximally whenever the past answers match. Each first-mismatch probability is at most the bound in VW16 for that next edge, independently of the common prefix. Summing over the finite deterministic edge list bounds the probability of any mismatch, and hence the joint parity total variation, by the sum in VW2. Subsequent answers after a mismatch can be generated from each law's own kernels; no conditioning on an unobserved future event is involved. The trivial bound one gives the minimum in VW2. Alternatively this is the elementary finite-chain total-variation telescoping inequality.

The proof is first at fixed physical marks, fixed finite edge set and sufficiently large free ambient volume. Local T-joins and all shell refills are inside the stated enlarged windows. Fixed-deletion correlations are the original free correlations with a bounded positive local spin tilt, so the source identities have their fixed-source outer limits. All parity cylinders involved are finite; their probabilities and conditional kernels at positive limiting prefixes converge by those same partition identities. Shared-zero branches can be omitted under both laws. This proves VW2 directly for the actual critical current parity cylinder laws before taking any scale limit.

Only afterward is the fixed \(m,M,r\) IM-H macro-sector estimate VW3 used as \(R\) tends to infinity. The number of edges and the constants stay fixed. The inequality also controls any common measurable postprocessing of these parity bits and an independent common random seed, by the ordinary data-processing inequality for TV. This covers a finite algorithm whose only revealed current data lie in \(W\), but does not by itself compare different initial-source laws used elsewhere.

In particular, the argument does **not** replace the original first-color \(ab\) law by vacuum. With one original source in each of two windows, the required local source parities can be odd; VW6 would then need a long connection and this proof would no longer give its fixed normalizer. That separate issue belongs to the component-transport argument. Nor does VW4 provide a bound uniform in a growing window radius, a growing deleted history, or an original expected NS lifetime. No terminal energy capture, all-query information payment, or original O1–O5 closure is inferred here.

## 6. Sources, reading and review status

The only adopted quantitative spatial input is ID3/ID7 from the unit's initial-source-disagreement manuscript, read here through LF 1–215. The canonical SD manuscript was freshly read in full (316 LF); its finite allocation SD1–4, arbitrary-source determinant SD2 and edge-restoration identities SD5–8 are the inputs used. The local lower bounds, separated-window geometry, remote-pair denominator and TV consequence above are new author derivations for this task. The familiar GKS/Lebowitz mechanisms are credited as such and reconstructed at the needed finite allocation scope; no claim of foundational novelty is made.

The candidate LM note was read in full (180 LF). Its finite parity-refill discussion suggested a useful comparison, but the two-window refill and its geometry are fully reproved here. No LM theorem, Panis theorem, IIC limit, growing outer toggle, FK association assertion, or unread primary paper is a premise. LM's independent-review status is not assumed. The companion ledger records exact identities and read scopes. This complete manuscript is author-stage only and requires its own nonauthor review before canonical adoption. No mathematical numerical test or simulated counterexample was used.
