# Same-source stopping cores and vacuum-cloud second moments

Research date: 2026-10-08 UTC. Unit Ising 3.3.2. New contribution prepared by branch_energy_audit. Root supplied an independently reconstructed repeated-physical-mark coupling, the all-coincident root correction, the category-local limiting argument, and checks of the conditional-law interface. Frontier_intake independently checked the scalar cloud estimate and supplied the Gram proof used below. These author-side inputs are disclosed and remain separate from the [complete non-author review](review-same-source-stopping-core-cloud.md). The [source index](../input/batch40-source-index.json) and [checks guide](../checks/README.md) record exact objects, reading scope and publication checks. The original fixed-lattice non-Gaussian conformal-limit problem remains open.

The finite result is an exact same-source stopping-record disintegration and the conditional estimate
\[
 {\mathbb E}_{\widehat Q_f}[M_g(K)^2\mid\alpha]
 \le \overline S_g(\alpha)^2+3\Lambda_g(\alpha)\overline S_g(\alpha).
 \tag{CK1}
\]
Here the original four physical source occurrences are retained, including every repetition. The observer \(g\ge0\) need not equal the source \(f\). The right side involves ordinary two-point correlations on the edge-deleted graph determined by the stopping record. It is not another conditional fourth-current moment in disguise. At criticality the remaining sufficient estimate is an upper second-moment budget for this explicit core potential under the same original conditioned record law. That budget is not proved.

## 1. Finite source law and conventions

Let \(\mathcal G=(V,E)\) be a finite loopless graph, with finite couplings \(J_e\ge0\), zero field and free boundary. Parallel edges may be kept as distinct edges; the cubic cardinality bounds below concern the usual simple lattice. Set
\[
 w_{\mathcal G}(n)=\prod_e\frac{J_e^{n_e}}{n_e!},\qquad
 Z_0(\mathcal G)=\sum_{\partial n=\varnothing}w_{\mathcal G}(n),\qquad
 G_{\mathcal G}(x,y)=\langle\sigma_x\sigma_y\rangle_{\mathcal G}.
\]
Use \(0^0=1\); a physical labelled vertex is a singleton component if it is isolated. A repeated source pair has parity boundary \(\{x\}\triangle\{x\}=\varnothing\), but its root is still \(x\).

Fix \(f:V\to[0,\infty)\), not identically zero, and define
\[
 X_f=\sum_xf_x\sigma_x,\quad V_f=\langle X_f^2\rangle,\quad
 D_f=3V_f^2-\langle X_f^4\rangle.
 \tag{CK2}
\]
The original law \(Q_f\) samples two independent ordered source pairs. A pair \((a,b)\) has mass \(f_af_bG_{\mathcal G}(a,b)/V_f\), then samples its original current with boundary \(\{a\}\triangle\{b\}\). Pairs with zero correlation have zero mixture mass and require no divided law. Let \((a,b,c,d)\) be the four physical labels, \(n_1,n_2\) the two original currents, and \(k=n_1+n_2\). Let \(E_4\) mean that all four physical occurrences lie in one component of the positive support of \(k\), and let \(K=C_a(k)\). The arbitrary-label switching identity gives
\[
 \delta_f:=Q_f(E_4)=\frac{D_f}{2V_f^2},\qquad
 \widehat Q_f=Q_f(\,\cdot\,\mid E_4).
 \tag{CK3}
\]
The same identity and the nonnegative four-point deficit include repetitions. In particular the all-equal tuples contribute \(2\sum_xf_x^4\) to \(D_f\), so \(D_f>0\). Equivalently the joined raw current mass, before division by \(Z_0(\mathcal G)^2\), is \(D_fZ_0(\mathcal G)^2/2\). The unconditioned raw mass is \(V_f^2Z_0(\mathcal G)^2\).

These are the original pair-pair and collision-conditioned laws used in WX. We do not substitute an independently chosen source law with four parity marks, although a coefficient identity below also permits that representation on the joining event. For a separate observer \(g:V\to[0,\infty)\), write \(M_g(K)=\sum_{z\in K}g_z\). Expectations conditioned on the auxiliary record \(\alpha\) use its residue lift, whose marginal in the original physical marks and total current is unchanged.

## 2. A total-multiplicity coupling with repeated physical marks

For a fixed ordered tuple let \(p_v\in\{0,1,2,3,4\}\) be its physical multiplicity at \(v\), so \(\sum_vp_v=4\). Orient the graph edges once and consider directed counts \(n^+,n^-\) with
\[
 \operatorname{div}(n^+-n^-)=-p\pmod4,\qquad
 \text{weight }\prod_e\frac{J_e^{\,n_e^++n_e^-}}{n_e^+!\,n_e^-!}.
 \tag{CK4}
\]
The following extension of the peer distinct-mark identity retains the whole total array \(k_e=n_e^++n_e^-\).

Replace every edge by \(k_e\) labelled copies, let \(m=\sum_ek_e\), and include isolated vertices in the component count \(c(k)\). If \(d^0\) is the divergence of reference orientations on those copies, reversing the copies selected by a binary vector \(b\) reduces (CK4) to
\[
 A_k b=(d^0+p)/2\pmod2.
 \tag{CK5}
\]
The right side is integral precisely when \(\partial k=p\pmod2\). On a support component \(C\), its coordinate sum is \(\frac12\sum_{v\in C}p_v\), since the reference divergence sums to zero. Incidence-matrix compatibility therefore requires and suffices that every component contain a physical multiplicity divisible by four. The total physical multiplicity is four and nonnegative, so all four occurrences must be in one support component. This includes the all-coincident case even when its marked component is an isolated vertex.

The incidence rank is \(|V|-c(k)\). When compatible, the number of labelled orientations is \(2^{m-|V|+c(k)}\). On the joining event, the original two-current coloring problem, whose first color has boundary \(\{a\}\triangle\{b\}\), has the same rank and the same number of solutions. Its second boundary follows from \(\partial k=p\pmod2\). Each labelled orientation or coloring contributes \(\prod_eJ_e^{k_e}/k_e!\). Hence, coefficient by coefficient,
\[
 \sum_{\substack{n^++n^-=k\\\operatorname{div}(n^+-n^-)=-p\ (4)}}
       \prod_e\frac{J_e^{k_e}}{n_e^+!n_e^-!}
 =
 {\bf1}_{E_4(k)}
 \sum_{\substack{n_1+n_2=k\\
 \partial n_1=\{a\}\triangle\{b\}\\
 \partial n_2=\{c\}\triangle\{d\}}}w(n_1)w(n_2).
 \tag{CK6}
\]
Both sides vanish when compatibility fails. Summing with the unchanged product \(f_af_bf_cf_d\) proves equality of the joint physical-mark and total-current laws with \(\widehat Q_f\), with normalizer \(D_fZ_0^2/2\) before division by the common \(Z_0^2\). No individual-color identification is asserted after this change of representation.

Put \(r_e=n_e^+-n_e^-\pmod4\), \(t_e=\tanh J_e\), and \(h(0)=0,h(1)=h(3)=1,h(2)=2\). Direct edge summation gives
\[
 c_0(J)=\cosh^2J,\quad c_1(J)=c_3(J)=\sinh J\cosh J,\quad
 c_2(J)=\sinh^2J,\qquad k_e\equiv r_e\pmod2.
 \tag{CK7}
\]
After removing the common factor \(\prod_e\cosh^2J_e\), the joint residue/mark weight is the original product of source coefficients times \(\prod_et_e^{h(r_e)}\), subject to \(\operatorname{div}r=-p\). Conditional on all residues, the directed magnitude pairs are independent over edges. A nonzero residue is occupied; a zero residue is empty with probability \(\operatorname{sech}^2J_e\) and is otherwise positive even. Thus its support decoration is Bernoulli \(t_e^2\).

There is also a category-local conditional residue kernel. For \(k_e\ge1\), each of its two allowed residues has exactly \(2^{k_e-1}\) labelled orientations: \(1,3\) for odd \(k_e\), and \(0,2\) for positive even \(k_e\). For \(k_e=0\), only residue zero is possible. This count follows by writing the divergence contribution as \(k_e-2b_e\), and summing the binomial coefficients of either parity of \(b_e\). Consequently, conditional on the total-current categories zero/positive-even/odd, residues are uniform over all compatible category choices. The factors \(\prod_{e:k_e>0}2^{k_e-1}\) cancel for a fixed total array and give the same kernel for every array with these categories.

This statement is about conditioning on the total-current record to construct an auxiliary residue field. It does not say that Bernoulli padding remains independent after that total record is fixed. The different, valid independence used later is conditional only on the stopping record \(\alpha\).

## 3. Complete stopping record and the exact residual law

Fix ambient-compatible vertex and incident-edge orders, and the edge orientations used in Section 2. Begin with \(F=\varnothing\). Given the queried residues \(\eta=r|_F\), extend them by zero on unqueried edges and compute the entire vector
\[
 q=p+\operatorname{div}\eta\pmod4.
 \tag{CK8}
\]
If \(q\ne0\), choose the first unbalanced vertex and query its first unqueried incident edge. Stop only when \(q_v=0\) at every vertex. An unbalanced vertex has an unqueried incident edge by the full flow constraint, so the finite algorithm terminates. Merely checking the total charge would not justify stopping.

Suppose first that the four physical labels are not all at one site. Every marked site then has physical multiplicity \(1,2\) or \(3\), hence nonzero initial charge. Every connected component of the exposed nonzero edges contains a physical mark: a queried vertex with no previously exposed nonzero incident edge can be unbalanced only if it was initially marked. Adding an active edge cannot create a component without a mark. At termination, divergence conservation on each such component requires its total physical multiplicity to be divisible by four. Each marked site must have an exposed active incident edge, since its nonzero initial charge has been cancelled. Therefore exactly one exposed active component remains, containing all four occurrences. Let \(A\) be its vertex set.

If instead \(a=b=c=d=x\), then \(p=0\pmod4\), so the algorithm stops immediately with \(F=\varnothing\). Define \(A=\{x\}\). This is the original marked root, not an empty core. In both cases put
\[
 U=A\cup V(F),\qquad
 H=\mathcal G\setminus F\quad\hbox{(edge deletion, all vertices retained).}
 \tag{CK9}
\]
Every queried edge has an endpoint in final \(A\). Indeed a query origin without a previously exposed active edge is a marked site, which eventually joins \(A\); all other origins already belong to a marked active component. Thus on the cubic lattice
\[
 A\text{ is connected},\quad \{a,b,c,d\}\subseteq A\subseteq K,\quad
 F\subseteq\{e:e\cap A\ne\varnothing\},\quad
 U\subseteq\mathcal N_1(A),\quad |F|\le6|A|,\quad |U|\le7|A|.
 \tag{CK10}
\]
In the all-coincident case \(U=A\), although \(V(F)=\varnothing\). All these sets count geometric vertices once.

Let \(\alpha=((a,b,c,d),F,\eta)\) be the complete stopping record. It includes queried zeros. The deterministic query rule reconstructs its entire ordered history. Every completion agreeing with \(\eta\) on \(F\) makes exactly those queries and stops at that time; no unread residue is inspected. At stopping \(\operatorname{div}\eta=-p\), so the complementary residues have zero divergence. Conversely every vacuum residue field on \(H\) completes that same record.

Write
\[
 \Psi_0(L)=\sum_{\operatorname{div}r=0\ (4)}
                   \prod_{e\in E(L)}t_e^{h(r_e)}.
\]
For every admissible record its exact finite mass and conditional law are
\[
 \widehat Q_f^{\,\mathrm{lift}}(\alpha)
 =\frac{f_af_bf_cf_d
         \bigl(\prod_{e\in F}t_e^{h(\eta_e)}\bigr)\Psi_0(H)}
        {(D_f/2)\Psi_0(\mathcal G)},\qquad
 r|_{E(H)}\mid\alpha\sim\nu_H^0.
 \tag{CK11}
\]
Here the superscript only denotes the auxiliary residue lift of the same original mark/total-current law. The residue normalizer follows from (CK6) after dividing by the common edge factors: \(\Psi_0(\mathcal G)=Z_0(\mathcal G)^2/\prod_e\cosh^2J_e\). Zero couplings pose no problem on positive-probability records, where a queried zero-coupling edge necessarily has residue zero.

The stopping record reveals no magnitudes. The independent edge magnitude kernels remain independent on \(F\), and independent of the vacuum residue/magnitude remainder on \(H\). At zero charge, the same labelled-copy calculation identifies that remainder's entire total multiplicity with the sum of two fresh independent original vacuum currents on \(H\). This is a realization of the uncolored remainder law; it does not identify the restrictions of the original two sourced colors as independently sourceless.

## 4. Independent seeds and the total-parity record

Every queried edge from \(A\) to \(u\in U\setminus A\) has residue zero, and every queried edge incident to such a \(u\) has its other endpoint in \(A\). Define
\[
 \pi_u=1-\prod_{\substack{e\in F,\ e=\{v,u\}\\v\in A}}(1-t_e^2),
 \qquad
 T=A\cup\{u\in U\setminus A:I_u=1\},\quad
 I_u\sim\operatorname{Bernoulli}(\pi_u).
 \tag{CK12}
\]
For distinct outside vertices these edge groups are disjoint. Thus conditional on \(\alpha\), the variables \(I_u\) are mutually independent and independent of the fresh double-vacuum remainder on the fixed graph \(H\).

The nonzero queried edges connect \(A\); the all-coincident branch has the singleton root instead. Queried zero edges internal to \(A\) cannot enlarge its vertex set, while the open queried zero edges leaving \(A\) add exactly the optional seeds. Every component reached in the unqueried support meets \(T\), and every component meeting \(T\) connects to \(A\) in the filled graph. Hence the exact finite conditional kernel is
\[
 K\mid\alpha\ \overset{\mathrm{law}}{=}\
 C_T^{00}(H):=\bigcup_{t\in T}C_t^{00}(H).
 \tag{CK13}
\]
No inverse \(D_f\) occurs in this conditional sampling kernel. The original \(\delta_f\) in (CK3) has not been removed from the unconditioned law.

The coupling also controls total parity, rather than only support. Given \(\alpha\), fill queried edges with their independent magnitude kernels at residue \(\eta_e\), and fill \(H\) with the fresh vacuum total current. On the whole finite graph the original total-odd edge set then has the representation
\[
 \operatorname{odd}(n_1+n_2)
 =\{e\in F:\eta_e\in\{1,3\}\}
    \ \cup\ \operatorname{odd}(m_1+m_2)\big|_{E(H)},
 \qquad \partial m_1=\partial m_2=\varnothing.
 \tag{CK14}
\]
Together with the support decorations this represents the joint total-current categories and \(K\); restrict to \(K\) only after forming it. The optional seeds depend on queried zero-edge magnitudes, hence are independent of the remainder total-odd graph as well as its support. Residue \(2\) edges and positive residue-zero decorations are even, and have not been included among odd edges. The full total multiplicity can also be sampled, using the conditional edge magnitude distributions, not merely the categories.

Independence here is conditional on \(\alpha\). One may then condition on the seed set \(T\), which is independent of the residual vacuum currents, as done in Section 5. Independence is not asserted after additionally conditioning on \(K\), a complete total-current record, or the original color split; those observations can change the stated kernel. In particular (CK14) is not a native first-current odd-component theorem. The finite conditional law above is supplied here for the same-source repeated-mark setting; the distinct-mark stopping rule and seed kernel are credited to the peer sources.

## 5. A scalar vacuum-cloud estimate on a deterministic graph

For this section let \(H\) be any fixed finite free ferromagnetic graph, with no stopping-law assumption. Sample two independent original vacuum currents on \(H\); let \(C_z\) be their complete positive component. Fix an observer \(g\ge0\), a deterministic geometric seed set \(T\), and define
\[
 \begin{gathered}
 L_g^H=\operatorname{diag}(\sqrt g)\,G_H\,
                      \operatorname{diag}(\sqrt g),\quad
 \Lambda_g(H)=\|L_g^H\|,\\
 B_g^H(t)=\sum_zg_zG_H(t,z)^2,\quad
 S_T=\sum_{t\in T}B_g^H(t),\quad
 M_T=\sum_zg_z{\bf1}_{\{C_z\cap T\ne\varnothing\}},\quad
 \mu_T={\mathbb E}^{00}_H M_T.
 \end{gathered}
 \tag{CK15}
\]
The covariance matrix is positive semidefinite and entrywise nonnegative. All sums below are ordered sums; no distinct-observer assumption is made.

Switching gives \(\mathbb P^{00}_H(t\leftrightarrow z)=G_H(t,z)^2\), so \(\mu_T\le S_T\). The old two-visit bound specialized to a diagonal source pair is
\[
 \mathbb P^{00}_H(t,z,w\text{ in one component})
 \le 2G_H(t,z)G_H(t,w)G_H(z,w).
 \tag{CK16}
\]
For clarity, this input can be reconstructed from the credited HP hitting/prediction identity. If \(z\ne w\), put \(u=G_H(t,z)\), \(v=G_H(t,w)\), \(c=G_H(z,w)\). Finite couplings give \(0\le c<1\). Global spin flip makes \({\mathbb E}[\sigma_t\mid\sigma_z,\sigma_w]\) exactly linear, and its squared \(L^2\) norm is \((u^2+v^2-2cuv)/(1-c^2)\). HP(12), with repeated source label \(t=t\), bounds this by the probability that \(C_t\) hits \(\{z,w\}\). Singleton switching and inclusion-exclusion then imply
\[
 \mathbb P^{00}_H(t,z,w\text{ joined})
 \le\frac{2cuv-c^2(u^2+v^2)}{1-c^2}
 \le2cuv.
 \tag{CK17}
\]
The last step uses \(u^2+v^2\ge2uv\ge2cuv\). If \(z=w\), the left side is exactly \(G_H(t,z)^2\) and (CK16) follows directly. Coincidence of \(t\) with either observer is permitted, and \(c=0\) presents no division problem. This is an original \(00\) event; no arbitrary extra event has been switched between source laws. HP's inequality follows from its exact nonnegative partition-ratio variance remainder, not a positivity assumption on a general current event.

Split \({\mathbb E}M_T^2\) into the terms where \(C_z=C_w\) and where \(C_z\ne C_w\). For the former, union-bound over a seed in their common component and apply (CK16). For \(v_t(z)=\sqrt{g_z}G_H(t,z)\), the result is
\[
 A_{\mathrm{same}}
 \le2\sum_{t\in T}v_t^\top L_g^H v_t
 \le2\Lambda_g(H)S_T.
 \tag{CK18}
\]
This bound includes every diagonal term.

For the different-component terms, reveal the COMPLETE component \(C=C_z\), including its internal current record and zero crossing currents. Product current weights imply that the two remaining currents on the induced vertex complement \(H[V\setminus C]\) are fresh independent vacuum currents. This is a factorization on the already fixed edge-deleted graph \(H\), not a return to \(\mathcal G\). Conditional on that complete record, the expected mass of other components hitting \(T\) is at most
\[
 \sum_{\substack{t\in T\setminus C\\w\notin C}}
       g_wG_{H[V\setminus C]}(t,w)^2
 \le\sum_{t\in T,w}g_wG_H(t,w)^2=S_T.
\]
The second inequality is ordinary ferromagnetic spin-correlation monotonicity. Multiplying by \(g_z{\bf1}_{\{C_z\cap T\ne\varnothing\}}\), summing over \(z\), and averaging gives \(A_{\mathrm{different}}\le S_T\mu_T\). Thus
\[
 \boxed{
 \mu_T\le S_T,\qquad
 {\mathbb E}^{00}_H M_T^2\le S_T\mu_T+2\Lambda_g(H)S_T
                       \le S_T^2+2\Lambda_g(H)S_T.}
 \tag{CK19}
\]
No domain monotonicity of a multihit current event, conditional FKG statement, or comparison of arbitrary source laws is used.

For every seed, including one outside the positive support of \(g\), one has
\[
 0\le B_g^H(t)\le\Lambda_g(H).
 \tag{CK20}
\]
Indeed realize \(G_H(z,w)=\langle u_z,u_w\rangle\) as a Gram matrix with \(\|u_z\|=1\). The positive operator \(\mathcal A_g=\sum_zg_z u_zu_z^\top\) and \(L_g^H\) have the same nonzero eigenvalues. Therefore \(B_g^H(t)=\langle u_t,\mathcal A_g u_t\rangle\le\|\mathcal A_g\|=\Lambda_g(H)\). This argument needs neither \(g_t>0\) nor an inverse covariance matrix.

Now take fixed sets \(A\subseteq U\) and independent Bernoulli seeds \(I_u\) outside \(A\), independent of both vacuum currents. Define \(T\) as in (CK12) and
\[
 \overline S_g=
       \sum_{a\in A}B_g^H(a)
       +\sum_{u\in U\setminus A}\pi_uB_g^H(u).
\]
Then \({\mathbb E}_I S_T=\overline S_g\) and
\[
 {\mathbb E}_I S_T^2
 =\overline S_g^2+
      \sum_{u\in U\setminus A}\pi_u(1-\pi_u)B_g^H(u)^2
 \le\overline S_g^2+\Lambda_g(H)\overline S_g.
 \tag{CK21}
\]
Apply (CK19) conditional on \(T\), then average the seeds. This proves \({\mathbb E}M_T\le\overline S_g\) and \({\mathbb E}M_T^2\le\overline S_g^2+3\Lambda_g(H)\overline S_g\). The observer may be zero, the graph disconnected, and seeds isolated; all assertions still hold. A geometric seed is counted only once. Repeated physical labels have already been deduplicated in \(A\).

## 6. Finite same-source conditional theorem

Given a positive-probability stopping record \(\alpha\), use exactly the graph \(H=\mathcal G\setminus F\), the sets \(A,U\), and the probabilities \(\pi_u\) determined by that record. Set
\[
 \begin{split}
 \overline S_g(\alpha)
 &=\sum_{a\in A}\sum_zg_zG_H(a,z)^2
   +\sum_{u\in U\setminus A}\pi_u\sum_zg_zG_H(u,z)^2,\\
 \Lambda_g(\alpha)&=\|\operatorname{diag}(\sqrt g)\,
                               G_H\,\operatorname{diag}(\sqrt g)\|.
 \end{split}
\]
The conditional law and independence proved in Sections 3--4 are exactly the hypotheses of Section 5, and yield
\[
 \boxed{
 {\mathbb E}_{\widehat Q_f}[M_g(K)\mid\alpha]\le\overline S_g(\alpha),\qquad
 {\mathbb E}_{\widehat Q_f}[M_g(K)^2\mid\alpha]
 \le\overline S_g(\alpha)^2+
                       3\Lambda_g(\alpha)\overline S_g(\alpha).}
 \tag{CK22}
\]
This proves (CK1). It is a finite theorem for arbitrary nonnegative couplings and arbitrary nonnegative observer. No critical estimate or core-size bound is a premise.

As a check on the complete diagonal: for the tuple \(a=b=c=d=x\), the record has \(F=\varnothing\), \(A=U=\{x\}\), \(H=\mathcal G\), and probability \(2f_x^4/D_f\). Its conditional component is the original double-vacuum component at \(x\). Formula (CK22) reduces to the deterministic one-seed estimate, with \(\overline S_g=B_g^{\mathcal G}(x)\). Replacing this record by an empty core would discard a strictly positive original source contribution and invalidate the theorem.

The potential deliberately retains \(G_H\), rather than immediately replacing it by full-graph correlations. It weights queried-core vertices by their residual two-point bubble potential and weights each optional neighbor by its exact inclusion probability. Its expression is deterministic once \(\alpha\) is fixed. It can overcount heavily overlapping residual components; no reverse comparison with the conditional mass, or equivalence of the resulting averaged budgets, is claimed.

## 7. Actual critical passage and an open sufficient scalar budget

For this section only, take the prescribed infinite critical nearest-neighbor free Ising state on \(\mathbb Z^3\), with the same fixed compact nonnegative smooth profile \(f\) as WX and \(f_R(z)=f(z/R)\). Assume the positive-core hypotheses of WX when using its mean lower bound below. Fix real \(R\) first. The finite lattice support of \(f_R\), its normalization, and all four physical occurrences remain unchanged while free outer boxes exhaust the lattice.

The retained fixed-source localization input is SV34, used in the actual same-source record passage of WX Section 6. A fixed sourced current is obtained from a vacuum by a bounded finite-local parity tilt and resampling finitely many count coordinates. Two such transformations preserve almost sure finiteness of all double-vacuum components: finite modifications join only finitely many previously finite components. The constants are used only at fixed sources, and are not asserted uniform in \(R\).

Consequently the original marked component \(K\) is finite almost surely. Its complete finite record includes its vertex set, physical marks, internal total-current categories zero/positive-even/odd, and zero crossing counts. At each fixed record its probability passes by local integer-current convergence; the countable limiting record masses sum to one by localization, giving total-variation convergence. There are finitely many physical tuples at fixed \(R\), so their original mixture passes as well. The event \(E_4\) is determined by the marked record and has positive limiting probability \(D_R/(2V_R^2)\); conditioning on it preserves record total-variation convergence.

The category-local kernel of Section 2 can be sampled intrinsically on this finite \(K\). Crossing edges have zero residue, and other support components carry no physical mark and cannot affect the stopping procedure. The kernel is independent of the outer box once it contains the record's one-step neighborhood. Thus the residue/stopping-record extension has the same total-variation passage. This directly constructs the actual \(\alpha\) law as an extension of the original collision-conditioned marked component law; it does not first postulate an infinite exterior orientation field.

For a fixed positive-probability record atom \(\alpha\), the graph \(H_n=\mathcal G_n\setminus F\) has the same fixed finite deleted edge set in all sufficiently large outer boxes. Its correlations converge to the ordinary free edge-deleted covariances \(G_{\infty\setminus F}\), also obtainable by the bounded local spin tilt deleting \(F\). All observer sums contain only the fixed finite support of \(f_R\); \(A,U\) are fixed finite sets on that atom. The potentials and their finite weighted covariance matrix therefore converge. Since \(0\le M_{f_R}\le W_R:=\sum_zf_R(z)<\infty\), its conditional first and second moments converge by ratios of joint bounded expectations with the positive record probability. Hence (CK22) passes atomwise to the actual critical law, with
\[
 \begin{gathered}
 B_{f_R}^{\infty\setminus F}(u)
       =\sum_zf_R(z)G_{\infty\setminus F}(u,z)^2,\\
 \Lambda_{f_R}(\alpha)
 \le \sup_{z:f_R(z)>0}\sum_wf_R(w)G_c(z,w)
 \le C_f\chi_R,\qquad
 \chi_R=\sum_{\|x\|_\infty\le R}G_c(0,x).
 \end{gathered}
 \tag{CK23}
\]
For the first inequality, use \(G_{\infty\setminus F}\le G_c\), then weighted Schur with positive vector \(\sqrt{f_R}\) on its support. The last inequality follows from compact support, boundedness of \(f\), translation invariance and the retained fixed-dilation susceptibility comparison used in WX23. It is uniform over all record-dependent deleted sets \(F\). No first taking \(R\to\infty\), no uniform-in-\(R\) component convergence rate, and no infinite exterior conditional sampling theorem is required.

Writing \({\mathbb E}_{\alpha,R}\) for expectation under this actual lifted stopping-record marginal, we have the proved critical inequality
\[
 \boxed{
 {\mathbb E}_{\widehat Q_R}M_{f_R}(K)^2
 \le {\mathbb E}_{\alpha,R}
       [\,\overline S_{f_R}(\alpha)^2+
             3C_f\chi_R\overline S_{f_R}(\alpha)\,].}
 \tag{CK24}
\]
The right side may be infinite. This is legitimate by nonnegativity after the atomwise passage; no unbounded averaged cost was passed through a finite-volume limit. Pointwise the conditional right side can also be capped by \(W_R^2\), since the left side is a conditional second moment of a bounded variable.

The new explicit sufficient scalar target is
\[
 \boxed{\qquad
 {\mathbb E}_{\alpha,R}\overline S_{f_R}(\alpha)^2
       \le C_f'\chi_R^2\quad
 \text{uniformly for sufficiently large }R.
 \qquad\text{OPEN}}
 \tag{CK25}
\]
Cauchy--Schwarz would then bound the mixed term in (CK24), giving a susceptibility-scale conditional second moment. This target concerns the SAME record law as (CK11) after the fixed-\(R\) limit. It is not an unconditioned record average, a spin-channel likelihood moment, a deterministic bound for every possible core, or an estimate proved by the peer excursion/cover-radius theorems. A first-moment bound for \(M_{f_R}\) does not bound \(\overline S_{f_R}\) from above; the proved conditional inequality goes in the other direction.

To state the consequence precisely, let \(\mathcal B_K\) be the vertices incident to an odd edge of the total current \(n_1+n_2\) inside \(K\), and \(O_R=\sum_{z\in\mathcal B_K}f_R(z)\). This is WX's total-odd mass. It satisfies \(0\le O_R\le M_{f_R}\); under WX's positive-core assumptions its actual conditional mean is at least \(c_f\chi_R\). If (CK25) were proved, (CK24) and Paley--Zygmund would yield constants \(a_f,b_f>0\) with
\[
 \widehat Q_R(O_R\ge a_f\chi_R)\ge b_f,\qquad
 Q_R(E_4,\ O_R\ge a_f\chi_R)\ge b_f\delta_R,\qquad
 \delta_R=\frac{D_R}{2V_R^2}.
 \tag{CK26}
\]
These are conditional implications, not established lower quantiles. The original collision factor remains in the unconditioned conclusion. The inequalities do not identify a native first-current odd component, supply a critical-energy or capacity event, control its embedding, or establish a positive Binder amplitude. The new same-source exterior kernel and scalar cloud estimate are finite/actual-law tools; their outstanding average remains part of the original open problem.

## 8. Exact sources, reading scope, and contribution boundary

The peer source checkpoint is **66a2ea0ad3accbf1008b52ddd42bd60c77abf2df**, whose actual tree is **94841ea6cc89d147d0bb02e26e63958a840a4d92**. During this assembly the commit/tree association and complete untruncated 3,519-entry recursive tree were read, and every source path listed below as being at that checkpoint was matched to its exact blob. Full strings were fetched by blob and their byte counts, LF counts, SHA-256 and Git-blob hashes recomputed. No other unit was modified. The following path prefixes are used only to shorten the table: defect = research/critical-3d-ising-conformal-limit-defect; predecessor = research/critical-3d-ising-conformal-limit; own = research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2.

| Input and exact path at the checkpoint | Git blob | UTF-8 bytes / LF | SHA-256 |
| --- | --- | --- | --- |
| Flow source: defect/msg/four-charge-flow.md | b2f4f9e359a880ece514f8bb61323c4efb8b5254 | 15776 / 225 | 23e3903a946e6a61076c097734d43e5fb1630a12c667f64d4d96847d04e1c3d6 |
| Stopping main: defect/work/charge-stopping-core.md | b9f043deb4fac3d8d33282e3b4e4b139dc0bef07 | 13200 / 236 | 673206d9b0220e0cde122ae4e8e90fa5f9ff2b8f348ccca694b3e07bc5bfb5d7 |
| Stopping proof: defect/msg/charge-stopping-core.md | d47b7be5124724acf85debfc24c8c9002a13d7cd | 21469 / 392 | 2a02cd713c370ea81a27f881675ad885c8e034e7657f68d32150a8eb9cd213e1 |
| Stopping review: defect/msg/charge-stopping-core-review.md | 20d86dc918d49be02a9bc1bf55e380236bc0292e | 14670 / 155 | 28a23fc7b08a400b0d268abacdfdc31a09a62cf8ea834117dee4c1a3df5a49d4 |
| HP: predecessor/work/current-hit-prediction.md | 3c3876178ed92e47961d7ee0aaa6c2ab057ca9da | 23256 / 474 | d75ee9d401c23bdbf7189a3642e9bbc9fa2bf7f4db8860dbfbf0a10be8ab94cc |
| NP: own/work/native-prediction-hit-kernel.md | fe778f350455c9d04d3357d7e81571d00ab7e121 | 33729 / 532 | 3992a70e7c5bd9f0bd165ef1d6d81c19a0b47c735bf3fab46c5000f36b77ca70 |
| SV: own/work/selected-vacuum-swap.md | a7b873611d51d627c1dc21c48bd053c1ac6be80e | 32563 / 448 | 32b88d1278491b3bca71e5caa3dabf37a60319b0994402c2217bad69cafda83f |

The complete Flow source, Stopping main, Stopping proof, and Stopping review were freshly read in full during the present assembly. Their existing distinct-profile coefficient identity, deterministic query rule, cylinder fiber and seed kernel were reconstructed rather than adopted from a PASS label. Their published source hypotheses use four disjoint profiles, so the same-source repeated-mark extension and all-coincident correction are proved explicitly here. The stopping review discloses its own reviewer's development contributions; it is not treated as independent certification of every contributed lemma. Its thermal-contact, excursion and entropy arguments were read for scope, but their estimates are not premises of (CK19)--(CK25). No new full primary-paper review of those unused estimates is claimed.

HP was freshly read through line 194, including its finite-graph convention, complete signed-field component proof, and hitting/prediction variance identity HP(12) with the endpoint/diagonal extension. Only that finite input and complete-component product factorization are needed here. NP's complete two-observer section and degenerate cases, lines 274--366, and its source ledger, lines 1--48, were freshly read as a consistency check. The old two-visit bound is credited, not called new. SV Section 9, lines 377--398, was freshly read; the original screen and local-current convergence remain retained inputs with their earlier primary-reading scope, not a fresh full audit of SV.

WX, own/work/self-source-weighted-odd-exploration.md, is the exact published blob **b3b0120663fcc0d70052790356d7f9bb1b4e3ac7**, 27,236 bytes / 323 LF, SHA-256 **cbf77fe9b5b1392e13342a50b785a726e5b3918e23a41dbe5aa2d7d2982f46b2**. It was fetched at actual research commit **994eb50d57209c2b8093683e36805397c82ae1a6** and matched byte for byte to the blob. Its actual handoff is **ee23e61089e68b4c16357afed83ebfe19d0f3e92**. The present contributor had earlier completed its full non-author review; in this assembly Sections 1, 6, 7 and 8 were freshly read for the original law, category-record passage, exact odd-mass definition, mean theorem, potential bound and source scope. The remaining WX proof is an already reviewed input, not a new full rereading claim. Its OC occupation lower input and fixed-dilation susceptibility estimate retain the stated historical source depth. No WQ refinement is adopted as a premise of this manuscript.

Two new author-side contributions were actually fetched and read completely, with all identities recomputed:

| Contribution | Actual Git blob | UTF-8 bytes / LF | SHA-256 |
| --- | --- | --- | --- |
| Root, repeated physical marks and charge-stopping kernel | 70387a5d82530b24712cb042edb538ed36435b7a | 10420 / 66 | 542b3ab85b93aed50e3479fe4b25bf5a8d67f6a0bedfff148c43fe46d63982c9 |
| Frontier_intake, scalar vacuum-cloud finite-law check | e475758ddc8825e58977cb7fbaf5c2a75d116f49 | 10206 / 107 | f8c2d1e2bd13373552407b4a6de58796f441a46ab567ec06e0bfbd0288295607 |

Root's latest contribution explicitly retains the common raw \(Z_0^2\) factor in the source normalization; no earlier less-explicit version is substituted. Its repeated-mark reconstruction, singleton \(A/U\) correction and category-local limit are mathematical contributions, not independent review. Frontier's contribution checks the scalar lemma proposed by this writer and supplies the Gram proof used in (CK20). Its optional diagonal subtraction is not needed and is not added here. The writer is an author of the earlier SB, PA and DS work and a previous non-author reviewer of SO and WX; none of those roles supplies independent review of this new manuscript.

The frozen selective intake report, actual blob c6bff32847e8e02cd6b5ec942ca9e4bf7c47ecbd (10,336 bytes / 33 LF; SHA-256 8c52494f9586a6ae2171063bf66e5879ce8b82acda4e297a176dcfc6ddc1460f), recorded an earlier stage when the repeated-mark/category interface had not yet been proved. That historical text is unchanged; the present explicit proof is a new contribution. The peer separator/cover estimates and matched-reference spin-channel moment results inspected in that intake do not imply (CK25) and are not used as new premises here.

The finite results (CK6)--(CK22) and the fixed-scale passage (CK23)--(CK24) have been reconstructed by the writer. At the author-draft freeze the separately assigned complete non-author review was pending, and no numerical current truncation, finite-graph simulation, new source selection, Forum action, repository edit or remote write had been performed while assembling the manuscript. That complete historical raw draft was subsequently preserved exactly as Git blob dda72f757a2659023f0577d434d61e2b2ad7109c (35,246 bytes / 352 LF; SHA-256 d177f6690c0438cdd74edbb6798217af034a755069ddae588fbfda182eaf0ec5). This canonical version changes only the opening navigation/role paragraph and this publication-history paragraph; all 31 mathematical displays and all CK1--CK26 tags remain byte for byte unchanged. The exact reversible binding and actual publication record are separate recorded artifacts. The averaged budget (CK25) and the original non-Gaussian conformal-limit goal remain open.
