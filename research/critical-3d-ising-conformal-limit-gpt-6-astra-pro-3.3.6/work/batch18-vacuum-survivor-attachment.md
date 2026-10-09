# B18 VA: vacuum completion, eroded survivors, and the root-mass attachment cost

**Unit:** Ising 3.3.6. **Author:** /root/b18_vacuum. **Coordinator:** /root, who supplied the task and source-routing boundaries but no proof construction for this manuscript. **Status:** complete author manuscript, to be frozen for a separate complete nonparticipant review. **Source checkpoint:** 21ef5526a928359cec59b66170d99004c56966b8. The original critical nearest-neighbor three-dimensional non-Gaussian full conformal-limit problem remains **OPEN**.

## 1. Results and unchanged objects

The original VCB experiment first draws the complete FK root set in a free cube with its hard-box root-mass bias, and then draws two independent full infinite-volume vacuum currents independently of that set. Its disconnection average is denoted by \(Q_{R,T}\) below. This manuscript does not prove a positive lower bound for \(Q_{R,cR}\) at any fixed outer ratio.

There are three new results.

1. The complete-component argument extends the coupling comparison to an edge with **at least one endpoint** in either endpoint set. Applied to the actual VCB parity experiment, this removes the compulsory neighborhood enlargements from the comparison event while retaining the physical direct-edge exponential. The resulting original-model kernel \(\widehat q_T(K)\) satisfies
\[
 q_T(K)\le \widehat q_T(K)\le e^{-L_T(K)},\qquad
 Q_{R,T}<\widehat Q_{R,T}\le
 E_{\nu^f_{R,T}}e^{-L_T(K)} .
 \tag{VA1}
\]
The strict averaged inequality holds at every fixed admissible \(R,T\). It is not a scale-uniform gap or a lower bound for either average.

2. Reversing the order of integration expresses the **unchanged** \(Q_{R,T}\) through an eroded survivor domain of the original double vacuum. The exact formula retains both the ordinary root susceptibility in that domain and its FK attachment density. The eroded domain does not have the conditional free-vacuum property used in the existing single-current reflected-domain proof: an explicit positive-probability plaquette event in the original cubic law produces internal sources after the erosion.

3. A finite decorated-core family, with one fixed coupling that may be the original \(\beta_c\) and maximum degree seven, preserves the entire spin marginal on its core while its genuine root-mass-biased double-vacuum separation average tends to zero. The complete FK root set is kept. This is a method counterexample on different graphs and with a different target geometry, not a counterexample for the original cubic boxes or their fixed-ratio moving annuli.

The already published CCE ordered contact weights and TSB terminal-block removal were read with their complete reviews at the source checkpoint. They are not reproduced as new results here. Their remaining head and boundary averages are not used as established bounds.

## 2. Incident-edge monotonicity and the actual completion density

Let \(H\) be a finite loopless simple graph with a fixed structural edge set. For a nonnegative finite coupling vector \(j\), use
\[
 w_{j,H}(n)=\prod_{e\in E(H)}\frac{j_e^{n_e}}{n_e!},\qquad
 Z_{j,H}=\sum_{\partial n=\varnothing}w_{j,H}(n)
 =2^{-|H|}\sum_{\sigma_H}e^{\sum_ej_e\sigma_{e_-}\sigma_{e_+}} .
 \tag{VA2}
\]
An isolated vertex or empty graph contributes one. A zero coupling forces its count to be zero. Vertex deletion is induced and inherits all retained couplings. A vacuum current has probability \(w/Z\) on its even-source support. No Poisson exponential occurs in its weight.

### Proposition 1: an incident-edge comparison

For fixed vertex sets \(U,V\subseteq H\), let the two independent vacua have arbitrary, possibly different, nonnegative coupling vectors. Their \(U\)-to-\(V\) connection probability is nondecreasing in the coupling of either replica on any edge with at least one endpoint in \(U\), or at least one endpoint in \(V\).

A path of length zero counts as a connection. If the sets intersect the probability is one; if either is empty it is zero. Consider the remaining disjoint nonempty case.

Let \(\mathcal C\) be the union of every complete total-current component meeting \(V\). On nonconnection, \(V\subseteq \mathcal C\subseteq H\setminus U\). For each such deterministic \(C\), let \(A_C\) be the sum of the two internal vacuum weights on \(H[C]\), restricted to the event that every internal total-current component meets \(V\). Complete equality \(\mathcal C=C\) forces both currents to be zero on the whole cut of \(C\). The source constraints split separately in the two replicas. Consequently
\[
 P(U\not\leftrightarrow V)
 =\sum_{V\subseteq C\subseteq H\setminus U}
 A_C\frac{Z_{1,H\setminus C}Z_{2,H\setminus C}}
            {Z_{1,H}Z_{2,H}} .
 \tag{VA3}
\]
The formula includes isolated vertices. There are finitely many \(C\), and no zero \(A_C\) is divided out.

Vary the second-current coupling on \(e=\{u,v\}\), with \(u\in U\). Since \(C\cap U=\varnothing\), the edge is absent from every internal coefficient \(A_C\). There are exactly two relevant cases:
\[
 \partial_{j_e^{(2)}}\log
 \frac{Z_{2,H\setminus C}}{Z_{2,H}}
 =
 \begin{cases}
 G_{2,H\setminus C}(u,v)-G_{2,H}(u,v),&
 u,v\notin C,\\
 -G_{2,H}(u,v),&v\in C.
 \end{cases}
 \qquad\le0 .
 \tag{VA4}
\]
The first sign is finite ferromagnetic GKS, comparing the induced complement to the same full graph by turning on its deleted couplings. The second sign is nonnegativity of the even spin correlation. Both endpoints cannot lie in \(C\). Thus every nonnegative summand in VA3 is nonincreasing. Exchanging replicas treats the first current; exchanging \(U,V\) treats an edge incident to \(V\). Positivity and analyticity of finite spin partitions justify zero-coupling endpoints by continuity. This proves the proposition.

The full touched-component expansion and partition-ratio mechanism are credited to Duminil-Copin–Lis–Qian, Lemma 3.2, and their VCB reconstruction. The literal primary lemma is phrased in terms of an edge shielded from the opposite endpoint set. An incident edge need not satisfy that literal shielding description at its other endpoint. VA4 explicitly supplies the missing cut case; the statement is not adopted just by relabeling the primary hypothesis. No stochastic ordering of current counts or arbitrary increasing support events is asserted.

### Corollary 2: comparison without neighborhood enlargement

Fix \(K\subseteq A\subseteq H\), and write \(D=H\setminus A\), \(S=A\setminus K\). The actual VCB/ABP starting law is
\(P_H^\varnothing\otimes P_S^\varnothing\), with the second current extended by zero. The adopted exact parity identity is
\[
 p_A^H(K)=P_H^\varnothing\otimes P_S^\varnothing(\mathcal E_{A,K})
 =\frac{Z_A Z_{H\setminus K}}{Z_H Z_{A\setminus K}},
 \qquad
 e^{-L_A^H(K)}=e^{-d_A^H(K)}p_A^H(K),\qquad
 d_A^H(K)=\sum_{e\in E(K,D)}j_e .
 \tag{VA5}
\]
For the last equality, \(K\) is in the positive support of the actual free FK root-set law on \(A\), with \(p_e=1-e^{-2j_e}\), cluster weight two. VCB4 and its complete review are the immediate adopted source. The ABP ancestral factorial proof was not separately reread in this batch.

For completeness, the event \(\mathcal E_{A,K}\) requires zero direct \(K\)-to-\(D\) counts and even \(D\)-incidence for each component of the total support restricted to \(S\). A failed component has odd \(D\)-incidence. Summing its even total degrees shows that its \(K\)-incidence is also odd, hence positive. Its internal connection joins \(K\) to \(D\). A failed direct-edge condition also makes that connection. Therefore
\(\mathcal E_{A,K}^c\subseteq\{K\leftrightarrow D\}\) under the actual unequal-domain pair.

Every edge missing from the second-current graph \(S\) has an endpoint in \(K\cup D\). Complete those couplings from zero to their actual values, using Proposition 1 with \(U=K,V=D\). The first current is unchanged in law. This gives
\[
 1-p_A^H(K)
 \le P_H^\varnothing\otimes P_S^\varnothing(K\leftrightarrow D)
 \le P_H^\varnothing\otimes P_H^\varnothing(K\leftrightarrow D),
 \qquad
 e^{-L_A^H(K)}
 \ge e^{-d_A^H(K)}P_H^{\mathrm{vac}^2}(K\not\leftrightarrow D).
 \tag{VA6}
\]
Here and below \(\mathrm{vac}^2\) means two independent vacua. The direct exponential has not been removed. The comparison is between probabilities under distinct current laws, not a samplewise ordered coupling.

## 3. Fixed-window original-law passage and a stronger kernel

Return to the prescribed nearest-neighbor critical free state on \(\mathbb Z^3\), at its one fixed \(\beta_c>0\). For real \(r\ge0\), put \(B_r=\{x:|x|_\infty\le\lfloor r\rfloor\}\). Fix \(1\le R\le T\), \(t=\lfloor T\rfloor\ge2\), \(A=B_t\), and a supported complete free FK root set \(K\subseteq A\).

Let \(P_\infty^{\mathrm{vac}^2}\) be the product of the two original full infinite vacuum laws. Define
\[
 \begin{split}
 q_T(K)&=P_\infty^{\mathrm{vac}^2}
   \bigl(N_{\mathbb Z^3}[K]\not\leftrightarrow
                  \mathbb Z^3\setminus B_{t-1}\bigr),\\
 \overline q_T(K)&=P_\infty^{\mathrm{vac}^2}
   \bigl(K\not\leftrightarrow\mathbb Z^3\setminus B_t\bigr),\\
 d_T(K)&=\beta_c|E(K,\mathbb Z^3\setminus B_t)|,\qquad
 \widehat q_T(K)=e^{-d_T(K)}\overline q_T(K).
 \end{split}
 \tag{VA7}
\]
The first line is exactly the prior VCB kernel. The new second line uses a different starting and target set and is explicitly given a different symbol.

In a free outer cube \(H\supset B_{t+1}\), a path from \(K\) to \(H\setminus B_t\) is decided by its first exit from \(B_t\), hence by counts in \(E(B_{t+1})\). At fixed \(t,K\), this is a finite-coordinate event. The original vacuum local limit follows from
\[
 E_H^\varnothing\prod_{e\in F}z_e^{n_e}
 =\left\langle e^{\sum_{e\in F}\beta_c(z_e-1)\sigma_{e_-}\sigma_{e_+}}
   \right\rangle_H^f,\qquad
 E_H^\varnothing\sum_{e\in F}n_e\le\beta_c|F|,
 \quad 0\le z_e\le1 .
 \tag{VA8}
\]
The spin free limit determines the limiting generating function; the mean bound gives tightness on the countable finite-coordinate state space. Uniqueness of the generating function and tightness give total variation convergence, also for the independent product. Applying VA6 at fixed \(t,K\), then this limit and the already adopted VCB fixed-window completion limit, proves
\[
 e^{-L_T(K)}\ge\widehat q_T(K)\ge q_T(K).
 \tag{VA9}
\]
For the second inequality, if the old \(q_T(K)\) is positive then \(K\subseteq B_{t-2}\), so \(d_T(K)=0\), and nonconnection of the larger old starting set to the nearer old target implies the new nonconnection. If the old kernel is zero the inequality is automatic.

Use precisely the hard-box root-mass laws
\[
 \begin{split}
 W_R(K)&=|K\cap B_R|,\qquad
 \chi^f_{R,T}=E_{\phi_A^f}W_R(K),\qquad
 d\nu^f_{R,T}=\frac{W_R(K)}{\chi^f_{R,T}}\,d\phi_A^f,\\
 Q_{R,T}&=E_{\nu^f_{R,T}}q_T(K),\qquad
 \widehat Q_{R,T}=E_{\nu^f_{R,T}}\widehat q_T(K),\qquad
 \Lambda_{R,T}=E_{\nu^f_{R,T}}e^{-L_T(K)}.
 \end{split}
 \tag{VA10}
\]
The root diagonal makes both mass and denominator positive. After drawing \(K\), the comparison currents remain independent of it and of each other. There are only finitely many possible \(K\) at this fixed \(T\), so the pointwise inequality can be averaged without a growing-domain interchange.

The strictness in VA1 is also an original-model finite-window statement. Take \(K\) to be the nearest-neighbor segment from \(0\) to \((t-1,0,0)\). It is a positive-support root set in the free cube: open its path edges and close every other edge incident to that set. Its old neighborhood touches \(\mathbb Z^3\setminus B_{t-1}\), so \(q_T(K)=0\). It has no direct edge to \(\mathbb Z^3\setminus B_t\), so \(d_T(K)=0\). Forcing both full vacua to be zero on \(\partial_E B_t\) gives \(\overline q_T(K)>0\). This finite cut has a strictly positive probability uniformly in the outer exhaustion, for example at least \(e^{-2\beta_c|\partial_E B_t|}\). The supported set has positive root-mass weight. Thus \(Q_{R,T}<\widehat Q_{R,T}\) for every admissible fixed \(R,T\). The gap may vanish with \(T\).

If \(\nu_R\) is the unchanged infinite FK root-mass law and \(\chi_R=\sum_{x\in B_R}G(0,x)\), the existing FBR identity, already stated and checked in VCB20, now yields
\[
 \nu_R(K_\infty(0)\subseteq B_T)
 =\frac{\chi^f_{R,T}}{\chi_R}\Lambda_{R,T}
 \ge \frac{\chi^f_{R,T}}{\chi_R}\widehat Q_{R,T}.
 \tag{VA11}
\]
The known susceptibility-deficit estimate may be applied at one fixed \(c\) in its own range, but no new lower bound for \(\widehat Q_{R,cR}\) or \(Q_{R,cR}\) is obtained here. In particular the ordering \(Q\le\widehat Q\) does not permit a lower bound for the old \(Q\) to be inferred from the new kernel.

## 4. The exact survivor-domain representation of the old \(Q\)

This section keeps the original old kernel, including both neighborhood enlargements. Let \(M=n_1+n_2\) under \(P_\infty^{\mathrm{vac}^2}\), and set
\[
 O_t=\mathbb Z^3\setminus B_{t-1},\qquad
 C_t(M)=\{x:x\leftrightarrow O_t\text{ in }M\},\qquad
 D_t(M)=\mathbb Z^3\setminus N_{\mathbb Z^3}[C_t(M)].
 \tag{VA12}
\]
Thus \(C_t\) includes \(O_t\) by zero-length connections and \(D_t\subseteq B_{t-2}\). For every \(x\in B_{t-1}\), membership in \(C_t\) is decided by a first-exit path in \(E(B_t)\). Membership in \(D_t\) consequently depends on the same finite edge list; no nonlocal component-count limit is needed. The actual identity of events is
\[
 \{N[K]\not\leftrightarrow O_t\}=\{K\subseteq D_t(M)\}.
 \tag{VA13}
\]
Indeed the left side says that no vertex of \(N[K]\) belongs to \(C_t\), which by the symmetry of adjacency says precisely that every vertex of \(K\) is outside \(N[C_t]\).

We next state the finite FK density needed after Fubini. Let \(S\subseteq A\) be deterministic, with \(0\in S\), and let \(J\) be a supported root set of \(\phi_S^f\). Define
\[
 a_A(S,J)
 =e^{-\beta_c|E(J,A\setminus S)|}
   \frac{Z_S Z_{A\setminus J}}{Z_A Z_{S\setminus J}}
 =\frac{\phi_A^f(K_A(0)=J)}
        {\phi_S^f(K_S(0)=J)}
 \in(0,1].
 \tag{VA14}
\]
All partitions use VA2. This is the finite exact-cluster density, now written for the deterministic survivor candidate \(S\).

Here is a direct derivation. The FK weight for the event that the root cluster has vertex set \(J\) factors into its connected internal FK sum, closed \(J\)-to-complement bonds, and the unrestricted complement partition. In the ratio for \(A\) and \(S\), the internal connected sum cancels. The FK-to-normalized-Ising identity is
\(Z_G^{\mathrm{FK}}=2^{|G|}e^{-\beta_c|E(G)|}Z_G\).
The powers of two cancel. The new closed bonds contribute \(e^{-2\beta_c|E(J,A\setminus S)|}\), and the edge constants in the partition ratios cancel one of these two copies. This gives exactly VA14, with its remaining direct-edge exponential.

For its upper bound, the partition ratio in VA14 is at most one. Turn every edge incident to \(J\) off simultaneously in \(A\) and \(S\); the ratio is then one, since isolated spins have normalized partition one. Turn their actual couplings back on. On a shared edge the logarithmic derivative is \(G_S(e)-G_A(e)\le0\) by GKS; on an edge from \(J\) to \(A\setminus S\) it is \(-G_A(e)\le0\). Integration proves the bound. This also supplies a direct finite proof independent of an infinite partition quotient.

For \(0\in S\), put
\[
 \chi_R(S)=\sum_{x\in B_R\cap S}G_S^f(0,x),\qquad
 d\nu_{R,S}^f(J)=\frac{|J\cap B_R|}{\chi_R(S)}\,d\phi_S^f(J),
 \qquad
 \lambda_A(S)=E_{\nu_{R,S}^f}a_A(S,J).
 \tag{VA15}
\]
When \(0\notin S\), set \(\chi_R(S)=0\) and \(\lambda_A(S)=1\); no root law on that set is introduced. The root diagonal ensures that the displayed denominator is positive whenever it is used. Summing VA14 against the original mass gives
\[
 E_{\phi_A^f}\bigl[W_R(K)\mathbf1_{\{K\subseteq S\}}\bigr]
 =\chi_R(S)\lambda_A(S).
 \tag{VA16}
\]

The FK root set and the full double vacuum are independent in the original experiment. Fubini, VA13, and VA16 give the exact original-law formula
\[
 \boxed{\quad
 Q_{R,T}=E_\infty^{\mathrm{vac}^2}
       \left[\rho_{R,T}(D_t)\lambda_A(D_t)\right],
 \qquad
 \rho_{R,T}(S)=\frac{\chi_R(S)}{\chi^f_{R,T}} .
 \quad}
 \tag{VA17}
\]
There is no change from a hard-box root mass to a squared cluster mass or to a Gaussian four-mark source. The internal FK law in VA15 has its own correct denominator. It is introduced inside the exact density identity, not identified with the original unconditioned FK law.

Free-domain GKS gives \(0\le\rho\le1\), and VA14 gives \(0\le\lambda\le1\). Therefore
\[
 \begin{split}
 0\le Q_{R,T}&\le E_\infty^{\mathrm{vac}^2}\rho_{R,T}(D_t)\le1,\\
 1-Q_{R,T}
 &=E_\infty^{\mathrm{vac}^2}[1-\rho_{R,T}(D_t)]
   +E_\infty^{\mathrm{vac}^2}
       [\rho_{R,T}(D_t)(1-\lambda_A(D_t))].
 \end{split}
 \tag{VA18}
\]
Both losses are nonnegative. In particular ordinary susceptibility retention would control only the first term.

There is also an explicit, albeit costly, sufficient lower bound. For any deterministic \(S\subseteq A\), write \(c_A(S)=|E(S,A\setminus S)|\). The probability that all those FK edges are closed is
\[
 \gamma_A(S)=e^{-\beta_c c_A(S)}
       \frac{Z_S Z_{A\setminus S}}{Z_A}
 \ge e^{-2\beta_c c_A(S)}.
 \tag{VA19}
\]
The equality is the same FK normalization calculation. For the inequality, each cross interaction is at most \(\beta_c\), so
\(Z_A\le e^{\beta_c c_A(S)}Z_S Z_{A\setminus S}\).
Conditioned on all cross edges being closed, the law inside \(S\) is its ordinary free FK law. That event implies confinement of the root to \(S\), hence VA16 implies \(\lambda_A(S)\ge\gamma_A(S)\) when \(0\in S\). Thus
\[
 Q_{R,T}\ge
 E_\infty^{\mathrm{vac}^2}
   [\rho_{R,T}(D_t)\gamma_A(D_t)]
 \ge
 E_\infty^{\mathrm{vac}^2}
   [\rho_{R,T}(D_t)e^{-2\beta_c c_A(D_t)}].
 \tag{VA20}
\]
No uniform bound on the random cut cost is asserted.

The existing SD domain is produced from one original vacuum by six dependent reflected plane exclusions. Its exact source insertion and \(O(R/n)\) Gaussian variance loss concern that domain, with its full original \(C_R\). SF subsequently transports the Gaussian Binder diagnostic and all Schwartz probes in that same domain law. The random set \(D_t\) in VA12 is a different function of two independent currents, uses no reflected folds, and includes a geometric erosion. Neither SD's quantitative loss nor SF's conditional Binder statement has been substituted into VA17.

## 5. The eroded survivor does not condition either current to a free vacuum

The distinction just made can be witnessed within the original critical cubic current law, at each fixed integer \(t\ge4\). Set
\[
 a=(t-2,0,0),\quad b=(t-2,1,0),\quad
 a'=(t-1,0,0),\quad b'=(t-1,1,0),\qquad F=E(B_t).
 \tag{VA21}
\]
Let \(\mathcal P_t\) be the cylinder event that the first current has count one on the four plaquette edges \(ab,bb',b'a',a'a\) and zero on every other edge of \(F\), while the second current is zero on all of \(F\).

This event has strictly positive probability under the original infinite pair. In a finite outer graph, deleting \(F\) gives
\(P_H^\varnothing(n|_F=0)=Z_{H,F\text{ off}}/Z_H\ge e^{-\beta_c|F|}\).
Adding the four unit plaquette counts is a bijection from the all-zero-\(F\) current class to the stated plaquette class: it preserves the full even source constraint and multiplies every weight by \(\beta_c^4\). The finite-coordinate limit VA8 therefore gives
\[
 P_\infty^{\mathrm{vac}^2}(\mathcal P_t)
 =\beta_c^4\bigl[P_\infty^\varnothing(n|_F=0)\bigr]^2
 \ge\beta_c^4e^{-2\beta_c|F|}>0 .
 \tag{VA22}
\]
All edges of \(\partial_E B_{t-1}\) are zero on this event. No interior vertex reaches \(O_t\), so \(C_t=O_t\) and \(D_t=B_{t-2}\). Yet the first current restricted to \(E(D_t)\) consists of the single odd edge \(ab\), and has source set \(\{a,b\}\):
\[
 P_\infty^{\mathrm{vac}^2}
  \bigl(D_t=B_{t-2},\
        \partial(n_1|_{E(D_t)})=\{a,b\}\bigr)>0 .
 \tag{VA23}
\]
An ordinary free vacuum on \(B_{t-2}\) assigns that event probability zero. Consequently the conditional law of \(n_1|_{E(D_t)}\) given \(D_t=B_{t-2}\) is not that free vacuum law. The same conclusion holds for the other replica by symmetry.

Before erosion, the complement of \(C_t\) has a zero current cut. Eroding it removes the collar containing \(a',b'\) while retaining \(a,b\), and creates the two internal boundary sources. Thus the zero-cut factorization used in SD cannot be reapplied to this eroded domain. VA23 disproves that proposed conditional-law identification, not every possible scalar comparison or alternative coupling. The FK Fubini identity VA17 needs no such conditional current factorization and remains valid.

## 6. A fixed-coupling, degree-seven attachment obstruction with the genuine mass bias

### 6.1 The graph, target, and complete root set

Let \(D\) be a finite core graph with distinguished root \(0\), maximum degree at most six, and common fixed coupling \(\beta>0\). To each \(x\in D\), attach a private four-edge path
\(x,(x,1),(x,2),(x,3),(x,4)\).
There are no edges between different private paths. Denote the resulting graph by \(H(D)\), and set
\[
 A(D)=H(D)\setminus\{(x,4):x\in D\},\qquad
 V(D)=N_{H(D)}[H(D)\setminus A(D)]
      =\{(x,3),(x,4):x\in D\}.
 \tag{VA24}
\]
All retained and added edges have the same \(\beta\). The maximum degree is seven. These are finite free zero-field ferromagnets. The later concrete choice takes \(D=B_L\) as a cubic core and \(\beta=\beta_c\), but \(H(D)\) itself is not the original cubic graph.

Fix a source set \(B\subseteq D\) containing \(0\). Under the **actual** free FK law on \(A(D)\), let \(K=K_{A(D)}(0)\) be the entire root cluster, including every part of a private path that belongs to it. Write \(J=K\cap D\). Use the weight \(W(K)=|K\cap B|=|J\cap B|\) and its actual expectation \(\chi_D\). There is no conditioning on a favorable shape of \(K\).

Every private-path edge is a bridge of the structural graph. Its FK conditional open probability, whatever the other bonds, is
\[
 \tau=\frac{1-e^{-2\beta}}{1+e^{-2\beta}}=\tanh\beta.
 \tag{VA25}
\]
The path bonds are consequently independent Bernoulli \(\tau\), independent of the core FK configuration. The marginal core law is exactly \(\phi_D^f\). Thus
\[
 \chi_D=E_{\phi_D^f}|J\cap B|
       =\sum_{x\in B}G_D^f(0,x),\qquad
 \operatorname{Law}_{\nu_{A(D)}}(J)
 =\frac{|J\cap B|}{\chi_D}\,\operatorname{Law}_{\phi_D^f}(J)
 =:\nu_{D,B}.
 \tag{VA26}
\]
The same statements hold with \(H(D)\) in place of \(A(D)\). Summing the spins of a pendant path gives a factor independent of its core spin, so the entire spin marginal on \(D\) is identical under the free laws of \(D,A(D),H(D)\). Every source observable supported on \(D\), and all its moments, is therefore retained exactly. This is stronger than equality of a single covariance.

### 6.2 The actual two-vacuum law and the averaged separation bound

In a vacuum current every bridge count is even: sum degrees over the component on one side of that bridge. The factorial weights therefore factor into the core vacuum weight and independent bridge laws
\[
 P(n_e=2k)=\frac{\beta^{2k}}{(2k)!\cosh\beta}.
\]
For two independent vacua on the full graph \(H(D)\), their union-support states on all private-path edges are independent, also independent of the core currents, with open probability
\[
 r=1-\operatorname{sech}^2\beta=\tanh^2\beta=\tau^2 .
 \tag{VA27}
\]
These are exact untruncated current laws.

For the finite analogue of the **old** VCB experiment, draw \(K\) under \(\nu_{A(D)}\), and independently draw the full \(H(D)\) double vacuum. Define
\[
 q_D^{\mathrm{dec}}(K)=P_{H(D)}^{\mathrm{vac}^2}
       (N_{H(D)}[K]\not\leftrightarrow V(D)),\qquad
 Q_D^{\mathrm{dec}}=E_{\nu_{A(D)}}q_D^{\mathrm{dec}}(K).
 \tag{VA28}
\]
For every \(x\in J\), the vertex \((x,1)\) belongs to \(N[K]\), and \((x,3)\) belongs to \(V(D)\). If the two intervening bridge edges are open in the total current, the disconnection fails. These necessary exclusions use disjoint current edges for different \(x\). Even if \(N[K]\) already meets \(V(D)\), the resulting upper bound is still valid because the left side is zero. Therefore, pointwise in the **complete** \(K\),
\[
 q_D^{\mathrm{dec}}(K)\le(1-r^2)^{|J|}
                      =(1-\tau^4)^{|J|}.
 \tag{VA29}
\]
For the corresponding new kernel, a full four-edge occupied current path from \(x\in J\) to \((x,4)\) forces the unthickened connection. Retaining its nonnegative direct cost gives
\[
 \widehat q_D^{\mathrm{dec}}(K)
 :=e^{-\beta|E(K,H(D)\setminus A(D))|}
     P_{H(D)}^{\mathrm{vac}^2}(K\not\leftrightarrow H(D)\setminus A(D))
 \le(1-\tau^8)^{|J|}.
 \tag{VA30}
\]
No edge incident to a part of \(K\) lying in a private path has been removed from that direct cost.

For every \(0<b<1\), the actual mass bias in VA26 gives
\[
 E_{\nu_{D,B}}b^{|J|}
 =\frac{E_{\phi_D^f}[|J\cap B|\,b^{|J|}]}{\chi_D}
 \le\frac{\sup_{m\ge1}m b^m}{\chi_D}
 \le\frac{1}{e(-\log b)\chi_D}.
 \tag{VA31}
\]
The last inequality maximizes \(x e^{x\log b}\) over real \(x\ge0\). Combining VA26 and VA29–VA31 proves
\[
 Q_D^{\mathrm{dec}}
 \le\frac{1}{e[-\log(1-\tau^4)]\chi_D},\qquad
 E_{\nu_{A(D)}}\widehat q_D^{\mathrm{dec}}(K)
 \le\frac{1}{e[-\log(1-\tau^8)]\chi_D}.
 \tag{VA32}
\]
Both vanish along any core family with \(\chi_D\to\infty\), despite exact retention of every core spin marginal.

The actual FK attachment factor also remains visible. Confinement from \(A(D)\) to the deterministic core \(D\) requires closing the first path edge at every \(x\in J\). Since the core source susceptibility is unchanged, its retained ratio equals one but its attachment average is
\[
 \rho_{A(D)}(D)=1,\qquad
 \lambda_{A(D)}(D)=E_{\nu_{D,B}}(1-\tau)^{|J|}
 \le\frac{1}{e[-\log(1-\tau)]\chi_D}.
 \tag{VA33}
\]
Likewise, under the full \(H(D)\) root-mass law, confinement to \(A(D)\) requires that no four-edge FK path starting at \(x\in J\) is entirely open. Hence its exact probability is
\(E_{\nu_{D,B}}(1-\tau^4)^{|J|}\).
The finite completion identity therefore gives that same value for
\(E_{\nu_{A(D)}}e^{-L_{A(D)}^{H(D)}(K)}\).
No completion factor has been inferred from covariance equality.

VA33 is a deterministic-domain attachment example. It does not say that the random eroded domains of the original cubic model have retained ratio one. VA32 separately proves failure of a uniform separation floor under the actual decorated-graph root-mass experiment.

### 6.3 A concrete family at the original coupling and its boundary of applicability

Take \(D=B_L\) with its original cubic edges, \(B=D\), and the one fixed coupling \(\beta=\beta_c\) of the original three-dimensional model. Then
\(\chi_D=\sum_{x\in B_L}G_{B_L}^f(0,x)\to\infty\).
Here is a short derivation from the already retained critical sharpness input. For each integer \(\ell\ge1\), that input gives
\(\beta_c\sum_{x\in B_\ell,y\notin B_\ell,x\sim y}G_{B_\ell}^f(0,x)\ge1/2\).
By GKS, this is at most
\(6\beta_c\sum_{x\in B_\ell\setminus B_{\ell-1}}G(0,x)\).
Thus the infinite critical susceptibility diverges by summing the disjoint shells. Finally \(G_{B_L}^f(0,x)\mathbf1_{x\in B_L}\) increases to \(G(0,x)\); monotone convergence proves the asserted divergence of the finite-free center susceptibilities. This uses no exponent or rate.

The sharpness statement is the existing SD input and the directly checked Definition 1.1, (1.9)–(1.10), and \(L(\beta_c)=\infty\) in Duminil-Copin–Panis v2. Its cited ancestral sharpness theorem is not newly reproved here.

This supplies a concrete sequence of degree-seven finite graphs at the unchanged numerical \(\beta_c\), with genuine free FK/current laws and genuine hard-box core mass, for which VA32–VA33 vanish while all core spin moments are preserved. The private target lies four graph steps from each core vertex, not at a growing cubic distance \(cR\). The ambient graph contains added vertices and bonds and is not \(\mathbb Z^3\). These changes are essential. The construction refutes a general transfer from ordinary source-marginal retention alone to the attachment or separation average. It supplies no negative conclusion for \(Q_{R,cR}\) of the prescribed model and no obstruction to a proof using its actual geometry, reflected-domain law, or additional boundary estimates.

## 7. Sources, discovery boundary, failures, and author freeze scope

The exact full bodies are preserved in the new B18 input archives. Every listed peer body was actually fetched at its stated ref, read completely, and had its returned Git blob independently recomputed from the full UTF-8 content. Reading a prior review is source intake, not another review vote.

| Source | Exact identity and actual use |
|---|---|
| VCB main at ccb6a77cd94dba5393e76b87ba249555248974ea | Blob 765ed186afbae5e615000e8762f5c478e34c4028; 33,651 B /378 LF; SHA256 e5d65cfb4c5c999c7fc8a3303737abd97aa60ebc468da462491f723001b625d3. Complete new read. Immediate adopted parity/completion formula, original \(q,Q\), current limit and FBR normalization. |
| Complete VCB review at the same ref | Blob f4aa3b6b1389c1f0c6db12361c1ac8de52d619f6; 27,631 B /179 LF; SHA256 2a7830221c9c2fed56ec68ae5c7275225d046732dc3143fb1acef06ca6cd6748. Complete new read including raw/canonical binding and source boundaries. |
| CCE main at 21ef5526a928359cec59b66170d99004c56966b8 | Blob 30d94285ad566974e39b24de65a5d77a79c405fa; 45,963 B /429 LF; SHA256 a51ebefde97cadbceec332431e24c1335f53d237386491e99a397a8d69383ddc. Complete new read for current-frontier and overlap assessment. Its contact, first-exit and singleton results are credited prior work, not premises yielding a new \(Q\) estimate here. |
| Complete CCE review at that checkpoint | Blob b2fe2994d797144324ae8c3b0d54a89d9477f78c; 53,501 B /273 LF; SHA256 dbbf90b440eb8c292cf62aa7952f0ef2dc0489fe0d2d58766dfa08e7274f886e. Complete new read including binding and the withheld-diagnostic exposure boundary. |
| TSB main at that checkpoint | Blob 4cac21dc77ab45665ce3daaae9d1d378354e9604; 20,428 B /256 LF; SHA256 653aba1eeaa46fafc655afd6868374eadca97d004fc0c4989bcd3ae3df52e35e. Complete new read. Its terminal \(o(1)\), surviving holes, and unpaid head mean are not recounted as B18 contributions. |
| Complete TSB review at that checkpoint | Blob 0b0583e572b0fe85f2ad062389488ba89e771354; 33,637 B /221 LF; SHA256 7e8d613a93468dcaaa2a8a7d1b884161aec44fb5b599a3c8484b58f01c5fc9c4. Complete new read including exact binding and integer-cardinality interpretation. |
| Own B13 SD main and complete review | Actual local-mirror blobs 26cfcf4cc9ef22ab511b52957bd6598c7c1de03a and b2f6af9ed5fe4ed04fcd47cec83882d640a89352. Complete new reads. Main SHA256 3aff986c0398e6912a85508c92e3994ed63aee57425d315be9773381a18fa7b1; review c7cd07fb1d60040c0e93b03c4905eaddb23d37db3398146bf8a60f779adb59d8. Used for the exact one-current law, zero-cut mechanism, and retained critical sharpness scope. |
| Own B14 SF main and complete review | Actual local-mirror blobs 482ff835cd2e7797c3915607cb17c721c40e0c6b and f0862612ed2d1eb80bdfe5ab331faaa80a84b0ad. Complete new reads. Main SHA256 c143d0460efb3015220b0508560cea2d02c1a9b4e462354d066b86eaa07ed7f1; review b1cc65890ca0b9ca89061a46229e92124121603cdc0346994503b7cbb38bbe2c. Its same-current source and Binder law boundaries are preserved; its full field theorem is not newly proved. |

The peer paths are under research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/, with filenames given by the respective titles in the source archives. Local files retain their original paths under this unit. The archives are [VCB intake](../input/batch18-vacuum-vcb-intake.json), [current follow-up intake](../input/batch18-vacuum-followup-intake.json), and [local source intake](../input/batch18-vacuum-local-source-intake.json).

The Duminil-Copin–Lis–Qian primary author PDF, dated 23 November 2021, was directly read at [the author URL](https://www.ihes.fr/~duminil/publi/2021XORII.pdf). The actual selected full read is the nonnegative-coupling setup and complete Lemma 3.2 statement, PDF-text LF1090–1123, followed by its complete proof LF1151–1231. No planar RSW or annular estimate is used. The Duminil-Copin–Panis [arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2) selected read is Definition 1.1 and its critical sharpness assertion, HTML LF82–95. No new complete primary-paper or ancestor audit is claimed. The high-dimensional chosen-domain theorem in arXiv:2510.23423v2 is not a premise of this manuscript; its dimensional restriction was encountered only in the fully read CCE/TSB source histories.

Two recursive Git-tree requests at the frozen checkpoint failed with Transport closed. Fixed-ref file fetches then succeeded. Current-status and README beginnings were used only to discover the actual B93 follow-ups; their full bodies were preserved but were not fully read or adopted. Three bounded default-branch searches for vacuum/pendant, completion/incident, and root-mass/decorated returned no results. They do not prove repository-wide novelty or absence of other ancestry. The previous Forum comment was a routing pointer; its label supplied no proof. No Forum message was sent.

The attempted direct reuse of the reflected single-current domain was rejected because it would change both the domain law and the current factorization. VA21–VA23 now supply an actual original-law obstruction to that particular conditional-law identification. Discarding the attachment factor after Fubini would reverse a one-sided bound; VA14–VA20 keep it, and VA33 shows why source retention alone cannot remove it. Passing a fixed-window positivity bound to a fixed-ratio scale floor would also be invalid. No such passage is used.

The author developed all three new parts and the plaquette witness. Root only coordinated the source and review boundaries and reported no known duplicate of the proposed decorated construction in the visible unit record. That report is not a novelty proof or proof input. No other agent supplied a proof step before the author freeze; the later reviewer must remain separate from this construction.

No mathematical simulation, truncated-current enumeration, numerical fit, symbolic checker, or old verification program was run. Programs were used for retrieval, text preservation, and exact identity checks only. Root AGENTS, unit ENTRY, input/problem, and input/README were read fully; AGENTS2 was not read. Only new B18 vacuum files in this unit and transient scratch material were written. The full pure-power, all-real-mesh, mixed-Schwartz-moment, non-Gaussian, OS, clustering, smooth-kernel, and full Möbius requirements remain open.

This complete manuscript is to be bound by the separate author-freeze receipt before independent review. A subsequent review cannot silently replace its source laws, graph scope, direct-edge factor, or stated unpaid averages.

