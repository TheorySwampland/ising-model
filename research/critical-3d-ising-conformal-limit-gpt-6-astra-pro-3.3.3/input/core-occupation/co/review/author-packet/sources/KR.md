# FK domination of compensated native occupation

Ising 3.3.3; author /root/transport_review; 2026-10-09 UTC. New author manuscript, requiring a complete nonauthor review. All earlier frozen objects and repository files remain unchanged.

The actual nominal two-color NS exploration admits a useful domination under DH's exact killed reference. Keeping its second color, its original policy, its initial marked law and its odd-bridge killing, the reference can be coupled to one physical free FK configuration. This proves a full-lifetime compensated Gaussian-origin occupation bound and an explicit compensated late-clock tail. Combining the bound with HC removes the deterministic clock budget from one discounted TV estimate. It does **not** remove the effective factor \(e^C\chi\), pay all original unweighted history cost, or solve the original critical conformal-limit problem.

## 1. The original laws and the exact compensation

First let \(G=(\mathcal V,E)\) be a finite connected loopless free graph whose degrees are bounded by an integer \(\Delta\ge1\), with common finite coupling \(J>0\). Multiple edges can be treated as distinct edges and counted in the degree. Put \(t=\tanh J\), and let \(w\ge0\) be nonzero. Use the original definitions
\[
 W=\sum_z w_z,\quad X_w=\sum_z w_z\sigma_z,\quad
 V=\langle X_w^2\rangle_G,\quad F_z=\langle\sigma_zX_w\rangle_G,
 \quad\pi_{ab}=w_aw_bG_G(a,b)/V,
 \quad c=3-2\delta=\langle X_w^4\rangle_G/V^2,
 \quad\alpha=W^2/V. \tag{KR1}
\]
All ordered and repeated marks remain. The source weights do not change as edges are deleted.

Under \(P\), the generating pair \((a,b)\) has law \(\pi\), the two independent current boundaries are \((a\triangle b,0)\), and an independent indexing pair \((x,y)\) has law \(\pi\). Under \(Q\), the four-mark prior is \(w_aw_bw_xw_y g_G(abxy)/(cV^2)\), the actual first boundary is \(a\triangle b\triangle x\triangle y\), and the second boundary is still zero. Both run N22's **same nominal** \((a\triangle b,0)\) policy: select the first residual-source vertex in either color, then its first unqueried incident edge, and query both bits. The common stop \(T\) is nominal completion or the prefix immediately before the next deletion would separate \(x,y\). The separating edge in this definition is not queried. An allowed answer which later crosses another retained threshold is still counted.

Write \(H_k\) for the remaining graph and \(S_{1,k}\) for the full nominal first boundary at a pre-query prefix. Adopt DH's global correlations and compensator:
\[
 v_k=g_{H_k}(S_{1,k}),\quad
 v'_k=g_{H_k}(S_{1,k}\triangle x\triangle y),\quad b_0=G_G(x,y),
 \quad Z_k=\frac{v'_k}{c b_0v_k},
\]
\[
 C_k=\sum_{j<k\wedge T:\ e_j\ {\rm nonbridge}}
       \log\frac{1+t}{1+tG_{H_j-e_j}(u_j,v_j)},\qquad
 K_k=\frac{e^{-C_k}}{v_k},\qquad
 K'_k=\frac{c b_0e^{-C_k}}{v'_k}. \tag{KR2}
\]
Here \(u_j,v_j\) in the sum denote the endpoints of \(e_j\), not the source correlation \(v_k\). All source correlations in denominators are positive on the common feasible prefix support. DH proves exactly
\[
 Z_kK'_k=K_k,\qquad K_k\,dP|_{\mathcal F_k}=K'_k\,dQ|_{\mathcal F_k},
 \qquad E_PK_0=E_QK'_0=\alpha. \tag{KR3}
\]
These are finite killed measures on prefixes. No terminal mass-preservation assertion is used.

After division by \(\alpha\), their initial marks have law
\[
 (a,b,x,y)\sim (w_a/W)(w_b/W)\pi_{xy}. \tag{KR4}
\]
At a nonbridge the first bit has probability \(q_*=t/(1+t)\) of being odd. At an allowed bridge its nominal forced bit \(\eta\) retains mass \(t^\eta\), with the missing mass killed. The second bit keeps its genuine conditional kernel given **all** preceding answers. In particular its residual source after an exposed odd bit is not replaced by zero. These are DH's already proved kernels, not new NS laws.

## 2. A pre-sampled coupling which preserves both colors

Take the marks in KR4. Independently draw a complete original vacuum parity field \(\zeta_2\) on \(G\), with probability proportional to \(t^{|\zeta_2|}\) on \(\partial\zeta_2=\varnothing\), and independent uniforms \((U_e)_{e\in E}\). Run the nominal policy and the same common stop. At a nonbridge set the first bit to \(1_{\{U_e\le q_*\}}\). At a forced-even bridge set it to zero. At a forced-odd bridge keep the trajectory only when \(U_e\le t\), setting its first bit to one; otherwise send it to a cemetery state. The second answer on every surviving queried edge is the pre-sampled \(\zeta_2(e)\). A prefix is live before its killing query, so that query's origin contributes to pre-query occupation.

This construction realizes the normalized killed reference, including under adaptive choices. Indeed fix a possible preceding two-color cylinder. Its choices, stop flags, nonbridge/bridge status and forced first bits are functions of the marks and the preceding revealed values. The first-color and killing factors restrict only uniforms on previously queried edges. They do not impose a further condition on the unqueried part of \(\zeta_2\). Every vacuum parity completion agreeing with the exposed second bits follows that same preceding cylinder, just as in NS's cylinder argument. Thus its conditional second law is the original vacuum parity law conditioned on the exposed bits, equivalently the law on the remaining graph with its **actual updated second boundary**. The unused uniforms remain independent uniforms. The next first kernel is exactly KR4's Bernoulli kernel or bridge retention factor, independently of that next second bit conditional on the past. Induction proves equality of every live finite prefix cylinder. Killing can be performed before reading the second bit on its failure branch, since no post-killing prefix is retained.

Now set
\[
 \omega=\zeta_2\ \cup\ \{e:U_e\le t\}. \tag{KR5}
\]
Every previously revealed positive first edge on a live trajectory lies in the Bernoulli set, since \(q_*\le t\), and every positive second edge lies in \(\zeta_2\). Thus their positive union is contained in \(\omega\), without forgetting the second color or altering the policy.

The marginal of \(\omega\) is the physical free FK law \(\phi_G\) with \(q=2\) and edge parameter \(p=2t/(1+t)=1-e^{-2J}\). To verify the normalization, for each open edge set \(A\),
\[
 \Pr(\omega=A)=\frac{t^{|A|}(1-t)^{|E|-|A|}}{\mathcal Z_0(G)}
       \#\{\zeta\subseteq A:\partial\zeta=0\},
 \qquad
 \#\{\zeta\subseteq A:\partial\zeta=0\}
       =2^{|A|-|\mathcal V|+k(A)}. \tag{KR6}
\]
The latter is the ordinary binary cycle-space count, including isolated vertices and parallel edges. After removing a constant, these weights are
\(2^{k(A)}(2t)^{|A|}(1-t)^{|E|-|A|}\), exactly the stated FK law. By the usual Edwards–Sokal coloring, \(\phi_G(z\leftrightarrow a)=G_G(z,a)\). This parity derivation reuses the existing current/FK coupling mechanism: FRA13 explicitly reconstructs the current-support-plus-Bernoulli version. The new point here is its compatible use with the particular adaptive killed kernels and original mark cancellation in KR3–4, not a new general FK representation.

## 3. Query origins and full compensated occupation

Let \(z_k\) be the selected query origin. Every live pre-query origin belongs to the revealed positive union component of \(a\) or \(b\), with these roots retained as singleton components. The NS induction applies before each answer: an origin with no preceding incident positive edge can have a nonzero residual bit only from its initial nominal source. Those initial source sites are \(a,b\) in color one and none in color two. Otherwise it belongs to an existing rooted positive component. Every new positive edge attaches to that component. A double-zero answer creates no new component. This proves the claim also before a killing query, without assuming that the first reference bits form a globally sampled original current.

Let \(C_\omega(a)\) denote the FK component in KR5. Since each edge is queried once, each vertex can be a query origin at most \(\Delta\) times. Therefore for every deterministic \(f\ge0\), pathwise in this coupling,
\[
 \sum_{\text{live prequeries }k} f(z_k)
 \le\Delta\sum_z f(z)1_{\{z\in C_\omega(a)\cup C_\omega(b)\}}
 \le\Delta\sum_z f(z)
       [1_{\{z\leftrightarrow a\}}+1_{\{z\leftrightarrow b\}}]. \tag{KR7}
\]
This includes every allowed bridge origin. Additional predictable retention or early stopping can only reduce the left side. If \(a=b\), the nominal initial boundaries both vanish and no query is made; the same inequality remains valid. Repeated targets also cause no change to the proof.

Let \(\mathsf R\) be the auxiliary probability on pre-sampled marks, \(\zeta_2\), uniforms and cemetery trajectories just constructed. Equality of prefix cylinders and nonnegative summation give
\[
 E_Q\sum_{k<T}K'_k f(z_k)
 =E_P\sum_{k<T}K_k f(z_k)
 =\alpha E_{\mathsf R}\sum_{\text{live prequeries }k}f(z_k)
 \le\frac{2\Delta W}{V}\sum_z f(z)F_z. \tag{KR8}
\]
The independent target prior sums to one in this upper bound. The initial generating roots have the independent \(w/W\) law in KR4, rather than \(\pi\); precisely that change and the initial mass \(\alpha\) produce the coefficient in KR8. A predictable spend \(0\le a_k\le f(z_k)\), supported on any subset of allowed prequeries, satisfies the same upper bound. No deterministic bound on its total spend is required.

In particular \(\sum_z w_zF_z=V\), so
\[
 \boxed{\quad E_Q\sum_{k<T}K'_k w(z_k)\le2\Delta W.
 \quad} \tag{KR9}
\]
For the original cubic graph this is \(12W\). There is also the elementary deterministic bound \(\sum_{k<T}w(z_k)\le\Delta W\), since each edge is queried once. HC5 applied to that bound already gives \(E_Q\sum K'_kw(z_k)\le\Delta\alpha W\); one may take the minimum. KR9 improves its source factor when \(\alpha>2\), rather than being the first possible full-lifetime finite bound. It remains a bound in the original law with its explicitly displayed compensation, not an unweighted \(Q\)-occupation bound.

## 4. An explicit late-clock tail from the existing rooted FK moment bound

Define the actual predictable all-query origin clock
\(A_k=\sum_{j<k\wedge T}w(z_j)\). Define the analogous cumulative clock along each live reference trajectory, and let \(L_{\rm tot}\) be its total spend, including a possible killing-query origin. In the coupling put
\(M_a=\sum_{z\in C_\omega(a)}w_z\) and similarly \(M_b\). By KR7,
\(L_{\rm tot}\le\Delta(M_a+M_b)\).

The already proved FRA3–4 imply, for every root and \(0<s<1/2\),
\[
 E_\phi[M_a e^{sM_a^2/V}]
       \le F_a(1-2s)^{-3/2}.
 \quad\text{Thus}\quad
 E_{a\sim w/W,\phi}[M_a e^{sM_a^2/V}]
       \le\frac VW(1-2s)^{-3/2}. \tag{KR10}
\]
This uses the original source \(w\) and FK law of KR6; it does not assume independent components for \(a,b\).

For \(L\ge0\), the spend after the accumulated clock reaches \(L\) is at most \(L_{\rm tot}1_{\{L_{\rm tot}\ge L\}}\). For nonnegative \(x,y\),
\((x+y)1_{\{x+y\ge h\}}\le2x1_{\{x\ge h/2\}}+2y1_{\{y\ge h/2\}}\).
Apply this with \(h=L/\Delta\), use KR10 for each root, and multiply by \(\alpha\) as in KR8. It follows that
\[
 \boxed{\quad
 E_Q\sum_{k<T}K'_k w(z_k)1_{\{A_k\ge L\}}
 \le \mathcal B_s(L):=
 4\Delta W(1-2s)^{-3/2}
       \exp\!\left[-\frac{sL^2}{4\Delta^2V}\right].
 \quad} \tag{KR11}
\]
One may take the minimum with \(2\Delta W\). The event \(A_k\ge L\) is a pre-query event in the original history, so KR3 transfers it exactly. A nonbridge-only past clock is at most \(A_k\) and gives the same upper bound by inclusion. At \(s=1/4,\Delta=6\), the right side is \(48\sqrt2\,W e^{-L^2/(576V)}\).

This tail has scale \(\sqrt V\). For the prescribed Gaussian, on a source-scale family where \(W\asymp R^3\) and \(V\asymp R^3\lambda_R\), taking \(L=s_{\rm clk}\lambda_R\) gives exponent of order \(s_{\rm clk}^2\lambda_R/R^3\). There is no uniform fixed-\(s_{\rm clk}\) decay asserted. The tail is about compensated occupation, not the probability of a terminal separating event or a mass-conservation assertion for \(K'\).

## 5. What this adds to HC, and what it still cannot pay

Use an actual HC/RB retained sector, with pre-query \(Z_k<M\), target covariance ratio at least \(\rho>0\), and its allowed predictable core \(B_k\). The original good-mark masks and any other retained restrictions remain. The prospective Gaussian-clock guard may be present, but is not needed for the following upper estimate. Write
\[
 d_k=|q_k-p_k|,\quad s_{B,k}=g_{B_k}(S_{B,k}),\quad
 \chi_k=v_k/s_{B,k},\quad\Xi_k=e^{C_k}\chi_k,\quad L_*=3M/\rho.
\]
The credited HC3 and HC7 are
\[
 E_Q\sum_{k<\sigma,\ {\rm nb}}s_{B,k}^2d_k\le L_*\delta/c,
 \qquad \Xi_kK'_k=1/(Z_ks_{B,k}). \tag{KR12}
\]
The first uses the actual attachment-routing comparison and source-weighted minor payment; its derivation needs the displayed pre-query band and core conditions, not a clock budget. It may also be used with HC's smaller original loss \(l\) in place of \(\delta\).

From \(Z<M,d\le1\) and KR9,
\(E_Q\sum_{k<\sigma,\ {\rm nb}}w(z_k)Z_kK'_kd_k\le2\Delta MW\).
Apply the same Hölder factorization as HC on the genuine marked-prefix cost measure \(d_k\,dQ\), first at a bounded query horizon. This gives
\[
 \boxed{\quad
 E_Q\sum_{k<\sigma,\ {\rm nb}}
       \left(\frac{w(z_k)}{\Xi_k}\right)^{2/3}d_k
 \le \left(\frac{L_*\delta}{c}\right)^{1/3}
           (2\Delta MW)^{2/3}.
 \quad} \tag{KR13}
\]
For the additional predictable mask \(A_k\ge L\), replace \(2\Delta W\) on the right by \(\min\{2\Delta W,\mathcal B_s(L)\}\). The same nonnegative restriction retains the HC source-weighted bound. The last answer causing a band, covariance or clock exit contributes its complete pre-query cost; no post-answer bound is inserted. Allowed bridges have \(d_k=0\), but their histories and possible killing were essential in deriving the reference bound.

HC9 with its Gaussian prospective budget gives instead
\((L_*\delta/c)^{1/3}(M\alpha s_{\rm clk}\lambda_R)^{2/3}\), and applies to arbitrary predictable spending with a deterministic total. KR13 is specific to origin weights (or spends bounded by them), and needs no additional prospective clock guard. On \(V\asymp W\lambda_R\), its coefficient is of the same \(W^{2/3}\) order for fixed \(s_{\rm clk}\); it removes the factor growing with that clock budget, rather than changing the source-scale power. Over the full lifetime HC's elementary budget \(\Delta W\) gives the same formula with \(2\Delta W\) replaced by \(\Delta\alpha W\). Thus the new full-lifetime improvement is the removal of this extra \(\alpha\) through root averaging and FK geometry, together with KR11's tail, not the mere availability of a deterministic lifetime budget. The minimum of all applicable estimates is legitimate. HC's relative-covariance clock theorem is separate and is not strengthened by claiming a domination of that clock by \(w\).

The remaining change of measure is explicit:
\[
 \frac1{K'_k}=Z_ke^{C_k}v_k=Z_k\Xi_ks_{B,k}. \tag{KR14}
\]
Thus bounded mass or a tail under the reference does not bound the same cost under \(Q\) after this inverse tilt. Even within a fixed likelihood band, \(\Xi=e^C\chi\) has not been canceled. DH's actual-cubic lower bound \(C_k\ge\kappa_*n_{\rm nb}(k)\), with \(\kappa_*>0\), remains valid. The new occupation theorem gives no exponential moment sufficient to offset it. It also gives no estimate of the unbounded entropy secant needed for KL. In particular KR13 cannot be compared with an unweighted compulsory retained lower bound by silently dropping its left-side weight. The complete native/history obligation is still open.

## 6. Fixed critical law, complete Gaussian source, and attribution

For the original free critical cubic law, first fix the four physical marks and a deterministic finite query horizon. Its queried origins lie within that many graph steps of the fixed generating roots; hence only finitely many candidate finite prefixes are relevant. A nonbridge in a fixed edge-deleted infinite graph has a finite alternate-path witness, so its classification stabilizes in a sufficiently large free box; an infinite-graph bridge cannot become a nonbridge in a subgraph. Feasible fixed-source correlations and the edge recurrence converge, as in NS/N22/DH. The common target-separation stop uses the same graph criterion. The pre-sampled vacuum parity and independent uniforms pass to their joint local law; KR6 identifies its union with physical free FK. Therefore equality of every bounded live cylinder and the rooted-containment argument pass without conditioning a whole infinite parity field or replacing a random deleted domain by the original full graph.

Equivalently one can first establish KR8 at bounded horizons directly on those limiting cylinders and use Edwards–Sokal's original critical two-point identity. The full current-lifetime input and fixed-source construction are inherited from NS/N22/DH; the occupation proof itself does not require a finite mean lifetime, absence of reference loss at infinity, or a uniform source-diameter bound. The infinite version of FRA3–4, explicitly proved for fixed summable sources in FRA, supplies KR10. No new arm or attachment estimate is used.

At each fixed real Gaussian width \(R\), restore all nonnegative source and target sums with their original \(V_R,F_R,\pi_R,Q_R\). The exact initial mass is \(W_R^2/V_R<\infty\). Source truncations and free boxes are taken before a growing scale is considered; nonnegative sums and the displayed finite bounds justify their passage. Then increase the deterministic query horizon and use Tonelli for the nonnegative occupation sums. Thresholds such as \(A_k\ge L\) and retained band flags can be evaluated directly on the limiting prefix law; their probabilities are not inferred by passing a discontinuous indicator through an unspecified weak limit. KR8–13 are actual fixed-\(R\) bounds; only the stated scale comparisons subsequently use HC/DH's accepted H/SQ or all-real normalization scope. Nothing enlarges a same-subsequence premise into a new all-scale spatial theorem.

The new author contribution is the pre-sampled two-color realization compatible with DH's odd-bridge killing, the FK domination of all live query origins, KR8–11's compensated full-lifetime occupation and tail, and their KR13 application to HC. NS already proves the rooted-origin induction for its original policy. N22 supplies the original marked P/Q laws and stop. DH supplies all reciprocal/likelihood compensation and its initial cancellation. FRA supplies the existing physical FK coupling mechanism and rooted exponential mass moment; its separate attachment/arm interface is not claimed paid here. HC supplies the source-core payment, exact effective factor and Hölder mechanism. These attributions concern the specified read sources, not an exhaustive repository novelty claim.

Root selected this problem, sent scope/ancestry checks and received candidate formulas, but supplied neither this coupling nor an occupation or tail proof. Earlier author-side communication with foundation concerned DH's already frozen potentials, and the present author wrote the separate THP and RH manuscripts; none of those roles supplies an independent review of KR. The source ledger distinguishes whole main manuscripts, selected source/review ranges and preserved exact metadata. No mathematical program, graph enumeration, simulation, symbolic check or numerical replay was written or run. Only file and identity operations were performed. A complete independent review of this new result remains required.
