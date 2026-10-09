# Fixed microscopic coupling does not pay the original NS transverse occupation

2026-10-09 UTC. Ising 3.3.4. Analytic candidate by audit_native, with root's construction and proof-route contribution recorded in Section 8. **Author-frozen; awaiting a complete nonauthor review.** This is a scratch successor to the frozen RB manuscript and does not change RB, batch24, or any repository file.

For every fixed edge tangent \(t\in(0,1)\) and every fixed \(0<\beta<1\), there are finite connected simple zero-field Ising graphs, **all of whose microscopic edges have tangent exactly t**, and nonnegative sources, such that
\[
 0<\delta_L=O_\beta(N_L^{-1})\longrightarrow0,
 \qquad \liminf_{L\to\infty}\mathfrak U_L\ge2\beta^2>0,
 \qquad \mathfrak W_L\ge\mathfrak U_L.
 \tag{UC1}
\]
The functionals are the actual original NS occupations of TV15 and TV18, with the original fixed-order nominal policy, not a new observation, a rare selected record, or an independently resampled probe. Consequently no graph-uniform bound \(\mathfrak U\le C_t\delta\), \(\mathfrak W\le C_t\delta\), or even a graph-uniform vanishing modulus in \(\delta\), holds over this class.

The graphs have unbounded core degrees and a core-supported source. They are not cubic lattice graphs with the original critical Gaussian source. UC1 neither contradicts a theorem restricted to that class nor proves that specifically three-dimensional geometry is the only possible extra hypothesis. It shows that fixed positive microscopic coupling, finite ferromagnet identities, and a small scalar fourth deficit do not suffice by themselves.

## 1. Finite graph law and the ordinary loss account

Let \(G=(\mathcal V,E)\) be any finite connected loopless free graph with the same finite positive coupling \(J=\operatorname{atanh}t\) on every edge. All vertices and source coefficients remain present after edge deletion. For any remaining graph \(H\), write \(g_H(S)=\langle\prod_{s\in S}\sigma_s\rangle_H\) and \(G_H(x,y)=g_H(x\triangle y)\). Let \(w\ge0\) be nonzero, and write
\[
 X=\sum_iw_i\sigma_i,\quad V=\langle X^2\rangle_G,\quad
 \delta=\frac{3V^2-\langle X^4\rangle_G}{2V^2},\quad
 c=3-2\delta,\quad \pi_{ab}=\frac{w_aw_bG_G(a,b)}V.
 \tag{UC2}
\]
Connectedness and positive finite couplings give positive initial two-point correlations. Zero weights have zero prior mass. Repeated physical labels are retained, whereas their spin/source sets are reduced by symmetric difference. Lebowitz and \(\langle X^4\rangle\ge V^2\) give \(0\le\delta\le1\), \(1\le c\le3\).

The original law \(\mu\) draws the physical pair \((a,b)\sim\pi\), then independent currents with sources \((a\triangle b,\varnothing)\). Fix arbitrary deterministic vertex and incident-edge orders. At a queried parity prefix \(\eta_1,\eta_2\) on \(F\), set
\[
 S_1=a\triangle b\triangle\partial\eta_1,\qquad
 S_2=\partial\eta_2.
 \tag{UC3}
\]
If both sources are empty, stop. Otherwise choose the first vertex in \(S_1\cup S_2\) and its first unqueried incident edge, and reveal **both** current parities there. This is exactly the finite NS4 rule, whose original statement already permits arbitrary finite loopless free graphs.

A charged vertex has an unqueried incident edge, because the unqueried actual parity is a completion with that boundary. Thus the completed time \(\tau\) is at most \(|E|\). Every completion of a revealed cylinder follows the same history. At normal stopping both remaining parities are independent vacua on \(H_\tau=G\setminus F_\tau\). If \(\mathcal Z_A(H)\) denotes the high-temperature parity partition, the complete cylinder has weight
\[
 \mu(a,b,F,\eta_1,\eta_2)
 =\frac{w_aw_b}{V}\,t^{|\eta_1|+|\eta_2|}
   \frac{\mathcal Z_0(H_\tau)^2}{\mathcal Z_0(G)^2}.
 \tag{UC4}
\]
No lattice degree or critical premise appears in this derivation.

Let \(\mathscr C\) be the complete positive-support component of the physical root a in the original sourced-plus-vacuum currents. The exposed positive core stays inside \(\mathscr C\): a newly exposed odd edge attaches to a previously charged vertex, and all initially charged vertices are physical roots in that same component. Every query edge touches that exposed core, including queries whose answers are both zero. Hence the induced graph \(G\setminus\mathscr C\), with its covariance extended by zero on removed vertices, is a subgraph of \(H_\tau\).

The finite current switching/component-deletion identity used in peer SR12–13 and two-source deletion \(7\)–\(8\) is
\[
 G_G(a,b)\left[G_G(x,y)
  -E^{ab,0}G_{G\setminus\mathscr C}(x,y)\right]
 =-\frac12\kappa_4(\sigma_a,\sigma_b,\sigma_x,\sigma_y).
 \tag{UC5}
\]
Its finite content can be seen directly: complete-component factorization and transfer of the \(x,y\) sources in the exterior express
\(G_G(a,b)E^{ab,0}G_{G\setminus\mathscr C}(x,y)\)
as \(G_G(a,b)G_G(x,y)\) times the probability, under the actual two currents with sources \(ab,xy\), that the two marked components are disjoint. The usual four-source switching identity expresses the complementary connected mass as minus one half of the four-point cumulant. Source transfer on the disconnected event occurs only in the exterior of the a component. If a repeated label lies in the removed component, the extended covariance is zero; retaining physical singleton roots makes the same identities valid without removing diagonal source terms. This is the credited finite switching identity, not a new switching theorem or a claim about arbitrary current-event stochastic ordering.

Summing UC5 with \(w_aw_bw_xw_y/V^2\), then using GKS for the deterministic graph inclusion above, gives
\[
 l:=E_\mu\left[1-\frac{V_{H_\tau}(w)}V\right]
 \le E^{w,0}\left[1-\frac{V_{G\setminus\mathscr C}(w)}V\right]
 =\delta,\qquad l\ge0.
 \tag{UC6}
\]
Here \(E^{w,0}\) means exactly the original sourced-pair mixture. This proves the required finite loss bound on the new graphs; no degree-six or infinite-volume theorem has been extended by assertion.

## 2. The changed-source comparison has the same finite stopping space

Under P augment \(\mu\) by an independent target pair \((x,y)\sim\pi\). Under Q the four-mark prior is
\[
 Q_0(a,b,x,y)=\frac{w_aw_bw_xw_y g_G(abxy)}{cV^2},
 \tag{UC7}
\]
and the genuine current sources are \((ab\triangle xy,0)\). The latter is a probability because source summation gives \(\langle X^4\rangle/V^2=c\). Q uses the **same nominal** initial sources \((ab,0)\) in UC3 and the same deterministic query policy, not a policy following its changed true charges.

Both laws stop normally if the nominal sources are empty; otherwise, they stop **before observing** the next queried edge if deleting it would separate x and y. Denote this common time by T and the latter event by \(E_{\rm sep}\). At any earlier prefix x and y are in the same remaining component. Toggling \(x\triangle y\) therefore preserves source feasibility on every component. It also preserves feasibility after each allowed next deletion. Thus the positive parity-answer supports under P and Q agree before T. In particular the nominal charged vertex still has a remaining incident edge under Q: an isolated charged vertex would contradict this componentwise feasibility. The histories under both laws stop in at most \(|E|\) queries. No KS infinite-lifetime conclusion is used here.

For an actual prefix with first nominal source S and graph H put
\[
 r_H^{xy}=\frac{g_H(S\triangle xy)}{g_H(S)},\qquad b_0=G_G(x,y).
\]
Both correlations in the ratio are positive at the common stopped prefix. Comparing the finite parity-cylinder partitions, including the four-mark priors, proves
\[
 \frac{dQ_T}{dP_T}=\frac{r_{H_T}^{xy}}{c b_0}.
 \tag{UC8}
\]
Indeed the exposed parity edge factors and the second-color partition cancel, and the first-color residual partition changes by precisely \(r_H^{xy}\). Since the finite set of terminal cylinders partitions both probabilities, this is terminal absolute continuity, not a killed subprobability assertion.

Let \(d=P(E_{\rm sep})\). A target pair separated by a queried deletion has terminal covariance zero; covariance losses are nonnegative for all other pairs. Therefore
\[
 d\le l.
 \tag{UC9}
\]
On normal completion the first nominal source is empty, so \(r_{H_T}^{xy}=G_{H_\tau}(x,y)\). Summing over targets gives
\[
 cQ(E_{\rm sep}^c)=1-l,\qquad
 cQ(E_{\rm sep})=c-1+l=2-2\delta+l=:m.
 \tag{UC10}
\]
For separated targets the terminal covariance is zero, so extending this normal covariance sum over the full completed P record is legitimate. UC8–10 reconstruct exactly the finite N/TV separation interface on general connected graphs; they do not require any H-family prior moment, source separation, clock estimate, or infinite limiting interchange.

## 3. The finite total-variation lower account

Under \(P_0=\pi\otimes\pi\), set
\[
 a_0=\frac{g_G(abxy)}{G_G(a,b)G_G(x,y)},\qquad
 B_G=E_{P_0}\min(c-1,a_0-1).
 \tag{UC11}
\]
GKS gives \(a_0\ge1\), and \(E_{P_0}a_0=c\). Since \(dQ_0/dP_0=a_0/c\),
\[
 \operatorname{TV}(Q_0,P_0)=\frac{c-1-B_G}{c}.
 \tag{UC12}
\]
The convention is \(\operatorname{TV}=\frac12\|Q-P\|_1\).

At an allowed bridge, x and y lie on the same side of that bridge. The source shift therefore leaves its forced parity unchanged, so its answer kernels under P and Q are identical. At a nonbridge let p and q be the actual first-color odd probabilities; the second-color answer kernel is identical under the two laws. Its two-color kernel TV is \( |q-p|\). The finite history TV telescope with deterministic empty answers after stopping gives
\[
 \operatorname{TV}(Q_T,P_T)
 \le \operatorname{TV}(Q_0,P_0)+
 E_Q\sum_{k<T,\ e_k\ {\rm nonbridge}}|q_k-p_k|.
\]
Taking the actual separating event and using UC10–12 yields
\[
 c\mathcal J\ge B_G+l-cd,\qquad
 \mathcal J=E_Q\sum_{k<T,\ e_k\ {\rm nonbridge}}|q_k-p_k|.
 \tag{UC13}
\]
This is the same finite calculation as TV3–4/7–9; the nontrivial later use will be an explicit \(B_G\) limit, rather than an H-family estimate.

For clarity the local T/TV account is also retained. At an actual nonbridge \(e=uv\), put \(D=H-e\), \(S=S_{1,k}\),
\[
 a=g_D(S),\quad b=g_D(S\triangle uv),\quad N=a+tb,
 \quad \gamma=G_D(u,v),
\]
\[
 a_{xy}=g_D(S\triangle xy),\quad
 b_{xy}=g_D(S\triangle uv\triangle xy),\quad
 g=G_D(x,y),\quad h=g_D(uv\triangle xy).
\]
For targets in the query component these numbers are feasible, \(a,b,N>0\), and \(0<\gamma<1\). The actual and endpoint-projected costs are
\[
 J_{xy}=r_H^{xy}|q-p|=\frac{t|ab_{xy}-ba_{xy}|}{N^2},
 \quad A=\frac{a-\gamma b}{1-\gamma^2}\ge0,
 \quad B_* =\frac{b-\gamma a}{1-\gamma^2}\ge0,
 \tag{UC14}
\]
\[
 a^0_{xy}=Ag+B_*h,\quad b^0_{xy}=Ah+B_*g,
 \quad J^0_{xy}=\frac{t|ab^0_{xy}-ba^0_{xy}|}{N^2}.
\]
The two coefficient signs follow separately from GKS. The ordinary edge drop is
\[
 \Delta_{xy}=G_H(x,y)-G_D(x,y)
 =\frac{t(h-\gamma g)}{1+t\gamma}\ge0.
\]
As in the fully credited T9 calculation,
\[
 J^0_{xy}=\frac{|A^2-B_*^2|(1+t\gamma)}
 {[A(1+t\gamma)+B_*(\gamma+t)]^2}\Delta_{xy}
 \le t^{-2}\Delta_{xy}.
 \tag{UC15}
\]
For \(A\ge B_*\) the prefactor is at most \(1/(1+t\gamma)\le1\); for \(B_*>A\) it is at most \((1+t\gamma)/(\gamma+t)^2\le t^{-2}\). No source-odds bound is present.

Define exactly the original occupations
\[
 \mathfrak U_G=\frac1V E_\mu\sum_{k<\tau,\ e_k\ {\rm nonbridge}}
  \sum_{x,y\in C(e_k)}w_xw_y[J_{xy,k}-J^0_{xy,k}]_+,
 \tag{UC16}
\]
\[
 \mathfrak W_G=\frac1V E_\mu\sum_{k<\tau,\ e_k\ {\rm nonbridge}}
 \sum_{x,y\in C(e_k)}w_xw_y
 \frac{t|a_k(b_{xy,k}-b^0_{xy,k})-b_k(a_{xy,k}-a^0_{xy,k})|}{N_k^2}.
 \tag{UC17}
\]
The reverse triangle inequality gives \(\mathfrak U_G\le\mathfrak W_G\). Both are finite on a fixed finite graph. Currently disconnected targets have already stopped; connected targets in another component have zero kernel discrepancy. The prefix version of UC8 cancels the independent target prior:
\[
 \frac{r_H^{xy}}{cb_0}\frac{w_xw_yb_0}{V}
   =\frac{w_xw_yr_H^{xy}}{cV}.
\]
Thus \(c\mathcal J=V^{-1}E_\mu\sum_{k,xy}w_xw_yJ_{xy,k}\). Summing UC15 against this **same original history** and using the ordinary deletion telescope proves
\[
 \mathfrak U_G\le c\mathcal J\le\mathfrak U_G+t^{-2}l.
 \tag{UC18}
\]
Together with UC6,9,13 this gives the finite theorem
\[
 \boxed{\quad
 \mathfrak W_G\ge\mathfrak U_G
 \ge B_G-(t^{-2}-1)l-cd
 \ge B_G-(t^{-2}+2)\delta.
 \quad}
 \tag{UC19}
\]
Everything in UC19 is now established for the specified arbitrary finite connected graph and the unchanged nominal NS rule. This restatement credits N, T, TV and the earlier finite NS/SR ingredients; it does not claim a new general TV or switching mechanism.

## 4. Private paths with a fixed microscopic tangent

Fix \(t\in(0,1)\) and \(0<\beta<1\). For integer \(L\ge2\) sufficiently large, put
\[
 \kappa_L=\operatorname{atanh}(t^L),\qquad
 N_L=\left\lfloor\frac\beta{\kappa_L}\right\rfloor,
 \qquad \beta_L=N_L\kappa_L.
 \tag{UC20}
\]
Then \(N_L\to\infty\), \(0\le\beta-\beta_L<\kappa_L\), and \(\beta_L\to\beta\). Take \(N_L\) core vertices. Replace each edge of their complete graph by a length-L path whose \(L-1\) internal vertices are private to that edge. Every real path edge has coupling \(J=\operatorname{atanh}t\). The resulting graph is finite, connected and simple. Give source weight one to every core vertex and zero to every path-interior vertex.

For a path with fixed endpoint spins \(s,s'\), expanding \(\prod(1+t\sigma_i\sigma_{i+1})\) and summing the interiors leaves a positive constant times \(1+t^L ss'\). Therefore its effective endpoint coupling is exactly \(\kappa_L\). Different interiors are disjoint, so summing all of them gives the **exact** core marginal
\[
 \mathbb P_L(\sigma_{\rm core})\ \propto\
 \exp\left(\frac{\beta_L}{N_L}\sum_{i<j}\sigma_i\sigma_j\right)
 \ \propto\ \exp\left(\frac{\beta_L X^2}{2N_L}\right),
 \qquad X=\sum_{i=1}^{N_L}\sigma_i.
 \tag{UC21}
\]
In particular every core spin correlation and every source moment is exactly that of the stated Curie–Weiss core. **The NS currents and queries in UC16–19 still live on the full subdivided graph.** No claim identifies their parity-record laws with NS on the effective complete graph.

## 5. Uniform fixed-subcritical core estimates proved directly

Write \(N=N_L\), \(b=\beta_L\) only within this section. Eventually b lies in a compact interval inside \(0,1\). The Hubbard representation expresses the core law as conditionally independent spins of common mean \(\tanh h\), where h has density proportional to
\[
 \exp[-Nh^2/(2b)]\cosh(h)^N.
\]
Set \(s^2=b/[N(1-b)]\) and \(h=sz\). The density of z is proportional to
\[
 e^{-z^2/2}e^{R_{N,b}(z)},\qquad
 R_{N,b}(z)=N[\log\cosh(sz)-s^2z^2/2].
 \tag{UC22}
\]
The global inequalities
\[
 0\le u^2/2-\log\cosh u\le u^4/12
\]
follow from \(\log\cosh u\le u^2/2\) and Taylor's formula with \(|(\log\cosh)^{(4)}|\le2\). Hence \(R\le0\) and
\[
 0\le1-e^{R_{N,b}(z)}\le -R_{N,b}(z)\le C_\beta z^4/N.
 \tag{UC23}
\]
Gaussian integration, including the normalizing integral, now proves for every fixed nonnegative integer j that
\[
 E z^j=E Z^j+O_{\beta,j}(N^{-1}),\qquad Z\sim N(0,1).
 \tag{UC24}
\]
Odd moments are exactly zero. This is uniform in the displayed triangular sequence, not an unproved substitution into a fixed-parameter asymptotic.

For distinct core vertices let \(q_2=\langle\sigma_1\sigma_2\rangle\) and \(q_4=\langle\sigma_1\sigma_2\sigma_3\sigma_4\rangle\). Conditional independence, \(|\tanh u|\le|u|\), and \(|u-\tanh u|\le|u|^3/3\) give
\[
 q_2=E\tanh^2(sz)=\frac{b}{N(1-b)}+O_\beta(N^{-2}),
\]
\[
 q_4=E\tanh^4(sz)=\frac{3b^2}{N^2(1-b)^2}+O_\beta(N^{-3}).
 \tag{UC25}
\]
In particular \(q_4/q_2^2=3+O_\beta(N^{-1})\). The exact multiplicity expansion, retaining repeated labels, is
\[
 V=N+N(N-1)q_2=\frac{N}{1-b}+O_\beta(1),
\]
\[
 \langle X^4\rangle
 =N+3N(N-1)
  +[4N(N-1)+6N(N-1)(N-2)]q_2
  +N(N-1)(N-2)(N-3)q_4
 =\frac{3N^2}{(1-b)^2}+O_\beta(N).
 \tag{UC26}
\]
Consequently \(\delta_L=O_\beta(N^{-1})\). Its sign and strict positivity are not inferred from the error term: coefficientwise Lebowitz makes every four-spin cumulant nonpositive, and the all-equal core term is \(\kappa_4(\sigma_i)=-2\). Thus
\[
 3V^2-\langle X^4\rangle\ge2N>0,
 \qquad 0<\delta_L=O_\beta(N^{-1}).
 \tag{UC27}
\]
All these moments are moments of the physical source on the full graph by UC21. No large-graph current limit or numerical enumeration is used.

## 6. The exact original initial overlap stays positive

All marks with nonzero prior mass are core vertices. If either physical pair is internally repeated, \(a=b\) or \(x=y\), then \(a_0=1\) **exactly**, so its UC11 contribution is zero. If both pairs are nonrepeated and all four labels are different, exchangeability gives
\[
 a_0=q_4/q_2^2,\qquad
 P_0(\text{four different})
 =\frac{N(N-1)(N-2)(N-3)q_2^2}{V^2}
 \longrightarrow\beta^2.
 \tag{UC28}
\]
The remaining case consists of two nonrepeated pairs that share at least one label. There are at most \(4N^3\) such ordered tuples, each of P0 weight \(q_2^2/V^2\); UC25–26 therefore bound their total probability by \(O_\beta(N^{-1})\). Their integrand in UC11 lies in [0,2]. Using \(c-1=2-2\delta_L\to2\) and UC25 gives
\[
 \begin{aligned}
 B_{G_L}
 &=\frac{(N)_4q_2^2}{V^2}
     \min(c-1,q_4/q_2^2-1)+O_\beta(N^{-1})\\
 &\longrightarrow 2\beta^2.
 \end{aligned}
 \tag{UC29}
\]
This calculation uses the actual P0 product-pair prior. It does not substitute uniform independent core marks, discard diagonal pairs without accounting for them, or impose the cubic H-family moment bound N5.

Finally UC19, UC27 and UC29 prove UC1 for **every** deterministic vertex/incident-edge order on each finite graph. The order may vary with L, but must be chosen before the current record. In particular it may be the same kind of fixed ordering used in the original NS construction. The proof does not optimize a policy or make it depend on the comparison target.

## 7. What the obstruction does and does not settle

For fixed t and beta, \(\mathfrak U_L\) has a strictly positive liminf while \(\delta_L\to0\). Therefore any claimed bound with a common finite coefficient depending only on t, or a common function \(f_t(d)\to0\) as d tends to zero, fails on these actual experiments. The same conclusion holds for the larger \(\mathfrak W\). This is an averaged original-law obstruction with all records retained; it does not rely on large values on a vanishing conditional fiber.

The counterexample does **not** give a lower bound on the LB/RB localized occupation: those sectors also retain four-mark spatial separation, a particular Gaussian clock, and likelihood/covariance bands in the original cubic model. The present theorem concerns the full occupations UC16–17 only. It does not settle a uniformly bounded-degree version, an embedded cubic version, the retained core frequency in RB, or an original three-dimensional occupation upper bound. There is no replacement of an actual source ratio by an initial ratio: initial overlap enters only the exact TV lower account, whereas every J, E, F and source in the occupation comes from its actual current prefix.

No step depends on subcriticality of the full microscopic graph in any geometric sense. Subcritical beta refers solely to the exactly integrated Curie–Weiss core. Large degree is an explicit part of the construction. Sources vanish on private interiors; no positive lower source envelope or prescribed spatial profile is provided.

## 8. Contribution, sources and verification boundary

Root proposed the fixed-t private-path CW family, the choice \(N_L=\lfloor\beta/\operatorname{atanh}(t^L)\rfloor\), and the route through the four-distinct-mark mass and the TV overlap. Root is a formation contributor and cannot serve as the independent reviewer of this manuscript. Audit_native checked and supplied the finite graph policy/feasibility/common-stop reconstruction, its exact original-law payment interface, the uniform compact-subcritical Hubbard estimates, complete multiplicity accounting and overlap limit. No result here is credited as an independent review by either contributor.

The local projected payment and transverse functional come from audit_scale's frozen T-v2, with its P input; the full-history overlap mechanism is the native TV manuscript, already independently reviewed. The finite NS/SR law and complete-component loss identity predate this new construction. These are adopted mechanisms and are restated to establish the broader finite scope explicitly. No historical priority is claimed for path reduction, Curie–Weiss Gaussian asymptotics, switching or total-variation telescoping.

Exact direct input identities and actual reading scopes are in `next-batch-uniform-coupling-occupation-sources.json`. Newly read finite ranges were NS LF1–140, SR LF1–205 and two-source deletion LF1–175; N LF1–190 and the relevant TV/T sections were freshly reread, in addition to their earlier full reading/author records. These scopes include all newly used finite source-policy, loss and likelihood interfaces, not every later theorem in those sources. No primary DSS paper is newly audited or needed for a new PSD claim here: the only deletion identity used is the finite switching identity UC5, and its complete-component comparison needs GKS.

For overlap comparison, peer 3.3.3 VAR's cached report was read in full. It describes an allocation **even variance** obstruction using private paths with growing microscopic couplings, and credits its own SF mechanism. The own-unit G manuscript was read in full: it proves complete **q-only recovery** approaching one half using a different triangular CW/subdivision regime. Neither text states the present fixed-microscopic-t original-NS occupation result. Their deeper current peer ancestry has not been exhaustively re-audited here, so this is a precise comparison of the read texts, not a universal literature-priority claim. Their nontrivial FK/giant-component theorems are not inputs to UC1.

The proof is analytic. No mathematical checker, old enumeration, simulation or large numerical instance was executed. File hash/tree checks are source identity checks only. The original three-dimensional critical non-Gaussian conformal-limit problem remains open.
