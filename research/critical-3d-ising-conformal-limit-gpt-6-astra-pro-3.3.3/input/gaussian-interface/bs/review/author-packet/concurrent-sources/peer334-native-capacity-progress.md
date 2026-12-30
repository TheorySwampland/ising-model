# Native gate aggregation, a certificate-capacity obstruction, and the same-SQ fourth-deficit floor

Research batch 13, Ising 3.3.4, 2026-10-08 UTC. Author: native13. **Complete proof candidate; non-author review pending.** Repository sources are fixed at `3e02da8521761cc4eb9cde1e75f6026c16565fb2`. The original full non-Gaussian conformal-limit proposition remains open.

There are three distinct results. First, a chain of parallel-edge gates in the complete contracted original base gives an exact conditional connection lower bound and an original-probability averaged criterion. It permits a growing number of gates if their failure costs stay summable. Second, the fine-path second-moment capacity from [NB](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/native-collision-bridge.md) can vanish even when the conditional physical connection probability stays positive. This is proved with the exact optimum, survives the original two-layer average, and has a legal induced cubic realization at any fixed positive coupling. Its specified parity fibers are exponentially rare; this is a method comparison, not an unconditional critical counterexample. Third, the older native-path capacity mechanism, combined with the already adopted **same SB/SQ sequence** and full Gaussian source, gives the unconditional selected-scale bound

\[
\boxed{\quad
\delta_N\ge
c\frac{\chi_N}{N^2\min\{\log(2+N),\,1+\chi_N^{2/3}/N\}}
\ge c'\frac{\chi_N^{1/3}}N
\ge c''N^{-1/2}.
\quad}
\tag{PC1}
\]

This last result is a new specialization of credited old mechanisms, not a new native/augmented law comparison. It requires no regular-variation or two-sided power-law hypothesis. It still tends to zero in its guaranteed form and supplies no non-Gaussian anchor.

## 1. The original finite law and its exact reserve

Use the finite setup of NB1–NB4. On a finite free graph \(H\) with positive finite couplings \(k_e\) and nonzero source \(w\ge0\), set

\[
M_w=\sum_xw_x\sigma_x,\quad V=E_HM_w^2,\quad
\delta_H=-\frac{\kappa_{4,H}(M_w)}{2V^2},\quad
p_w(a,b)=\frac{w_aw_bG_H(a,b)}V.
\tag{PC2}
\]

Sample two independent ordered pairs with this density and two independent original sourced currents. Retain repeated physical marks when their parity sources cancel. The physical event \(E_4\) is connection of the two marked pairs in the support of their sum. The audited finite switching identity is \(\mathsf P_{w,H}(E_4)=\delta_H\).

Conditional on both complete parity fields, let \(O\) be the edges forced by an odd parity in either current. Every other union edge is independently occupied with probability

\[
p_e=\tanh^2k_e.
\]

Take independent Bernoulli layers with

\[
p_{0,e}=p_e/2,\qquad q_e=p_e/(2-p_e),\qquad
(1-p_{0,e})(1-q_e)=1-p_e,
\quad B=O\cup\mathcal B_0.
\tag{PC3}
\]

The base data consist of the original marks, both full parities, and the complete first layer. The unused reserve \(\mathcal B_1\) remains an independent family with parameters \(q_e\). Write

\[
h(B)=\mathsf P_{w,H}(E_4\mid\text{base data}),\qquad
\delta_H=E_{\mathsf P_{w,H}}h(B).
\tag{PC4}
\]

Every component of \(B\), including unmarked ones, is retained. This is the same enrichment of the original law as NB, with no extra vacuum current.

## 2. Aggregate each parallel gate before multiplying along a chain

Contract every connected component of \(B\), retaining all distinct unobserved edges between contracted vertices. Ignore loops. Let the two marked contracted vertices be \(v_-,v_+\). For distinct contracted vertices \(u,v\), let \(E_B(u,v)\) contain **all** edges outside \(B\) with those endpoint components. If this set is nonempty, put

\[
f_B(u,v)=\prod_{e\in E_B(u,v)}(1-q_e),\qquad
s_B(u,v)=1-f_B(u,v).
\tag{PC5}
\]

Thus \(s_B(u,v)\) is the exact conditional probability that at least one edge across this particular gate opens. The definition uses only base data and the original edge parameters.

Consider a simple path of contracted vertices
\(\gamma=(v_0=v_-,v_1,\ldots,v_\ell=v_+)\), every adjacent gate being nonempty. Gates belonging to different links of this simple path contain disjoint original edges. Hence their opening events are independent under the still-unread reserve. Opening at least one edge at every link connects the marked vertices, even if other reserve connections also exist. Consequently

\[
\boxed{\quad
h(B)\ge\prod_{j=1}^{\ell}s_B(v_{j-1},v_j)
=e^{-\Lambda_B(\gamma)},\qquad
\Lambda_B(\gamma)=\sum_{j=1}^{\ell}-\log s_B(v_{j-1},v_j).
\quad}
\tag{PC6}
\]

The empty path has cost zero if the base marks already coincide. If no underlying connection exists, set the resulting lower bound to zero. Minimizing \(\Lambda_B\) over all simple contracted paths gives a finite measurable quantity. No selection is made after inspecting the reserve. In a general contracted graph PC6 is a lower bound, not an identity for the full connection probability.

For a base event \(A\) with original probability \(\eta>0\), choose such a path on \(A\) using base data. Averaging PC6 and then applying Jensen conditionally on \(A\) gives

\[
\boxed{\quad
\delta_H\ge E[\mathbf1_Ae^{-\Lambda_B}]
\ge\eta\exp\{-E[\Lambda_B\mid A]\}.
\quad}
\tag{PC7}
\]

The last statement is informative when the conditional mean cost is finite. Thus a positive original-probability event and a uniformly bounded mean gate cost would suffice for a positive fourth deficit. The event is not sampled under an augmented-component or collision-conditioned law.

A convenient stronger premise is

\[
\max_j f_B(v_{j-1},v_j)\le\rho<1,\qquad
\sum_j f_B(v_{j-1},v_j)\le K
\quad\text{on }A.
\]

Since \(-\log(1-f)\le f/(1-\rho)\) for \(0\le f\le\rho\), it yields

\[
\delta_H\ge\eta e^{-K/(1-\rho)}.
\tag{PC8}
\]

The number of contracted links need not stay bounded. For constant \(q\), a gate of \(m\) parallel reserve edges has failure probability \((1-q)^m\), so logarithmically many edges per gate can pay for a growing chain. A single reserve edge per link recovers the elementary \(q^{d_{\rm res}}\) bound. There is no claimed pointwise ordering between the optimized gate bound and NB's globally optimized fine-path capacity on arbitrary contracted graphs; either can be retained, and their maximum is still at most \(h(B)\).

For the complete Gaussian source at each fixed real scale \(N\), apply PC7 in genuine free outer boxes first. Summability of that fixed source gives moment convergence and \(\delta_{N,H}\to\delta_N\). In particular the limsup of the finite-box expected optimized gate lower bounds is at most \(\delta_N\). This requires no construction of an infinite contracted-base law and gives no uniform outer-box threshold as \(N\to\infty\).

## 3. Exact optimum of the fine-path capacity on a series of parallel gates

Fix a base whose contracted graph is a chain with \(k\) links and exactly \(m\) parallel unobserved edges at each link. All reserve parameters equal \(q\in(0,1)\). An inclusion-minimal connection certificate chooses exactly one edge from each gate, so the certificate space is \(\{1,\ldots,m\}^k\). Write \(c=(c_1,\ldots,c_k)\) for such a certificate and set \(t=q^{-1}-1>0\).

The NB intersection kernel is

\[
K(c,d)=\prod_{j=1}^k\bigl(1+t\mathbf1_{\{c_j=d_j\}}\bigr).
\]

For any probability \(\nu\) on the certificate space, take independent \(c,d\sim\nu\). Expanding the product gives

\[
\mathcal I(\nu)
=\sum_{J\subseteq\{1,\ldots,k\}}t^{|J|}
\sum_{a\in\{1,\ldots,m\}^{J}}\nu_J(a)^2
\ge\sum_Jt^{|J|}m^{-|J|}
=(1+t/m)^k.
\tag{PC9}
\]

Here \(\nu_J\) is the marginal on the coordinates in \(J\); the inequality is finite Cauchy–Schwarz on its \(m^{|J|}\) possibilities. For \(J=\varnothing\) the contribution is one. The uniform product distribution attains equality simultaneously for every \(J\). Thus this is the exact global minimum, including every correlated choice of certificate distribution. Accordingly,

\[
\boxed{\quad
\operatorname{Cap}_{\rm res}(B)=r_m^k,
\qquad r_m=\frac{mq}{1+(m-1)q},\qquad
h(B)=s_m^k,\quad s_m=1-(1-q)^m.
\quad}
\tag{PC10}
\]

The second formula is exact because in this chain the marks connect if and only if every gate opens. The first formula is not being evaluated only for one trial law: PC9 proves optimality over all fine-path certificates.

Already at a fixed base, if the number of gates grows and \(m\) is logarithmic in that number, \(s_m^k\) can remain positive while \(r_m^k\to0\). A large collection of all fine paths is therefore not enough to make the NB second-moment bound quantitatively equivalent to the union event. Aggregating the parallel gate uses the full probability of its union, rather than its normalized count's second moment.

## 4. The discrepancy persists through the original two-layer average

Start instead with \(n+1\) disjoint parity-forced connected vertex sets in a chain, with \(m\) double-even edges between each successive pair and no other inter-set edges. The marked pairs lie in its two end sets. This geometry is realized in §5 without changing the current law. For constant \(p\in(0,1)\), use exactly \(p_0=p/2\), \(q=p/(2-p)\) from PC3.

A gate is already crossed by the first layer unless all of its \(m\) edges are absent. Let

\[
u_m=(1-p_0)^m,\qquad v_m=(1-q)^m,\qquad
K\sim\operatorname{Bin}(n,u_m).
\tag{PC11}
\]

Conditional on the specified parities, gate first-layer records are independent. After **all** first-layer components are contracted, there are exactly \(K\) unbridged gates, with \(m\) edges at each. Even if several original sets merged, two successive surviving contracted vertices are still separated by one of these original closed gates. PC10 now gives

\[
\begin{aligned}
E[\operatorname{Cap}_{\rm res}(B)\mid\mathcal F]
&=(1-u_m+u_mr_m)^n,\\
\mathsf P(E_4\mid\mathcal F)
&=E[(1-v_m)^K]
=(1-u_mv_m)^n
=\bigl[1-(1-p)^m\bigr]^n.
\end{aligned}
\tag{PC12}
\]

Here \(\mathcal F\) denotes the original endpoint-and-parity fiber, not a new sampling law for the full experiment. Its probability is analyzed below.

Let \(a=-\log(1-p)>0\), \(a_0=-\log(1-p_0)\), and \(\gamma=a_0/a\in(0,1)\). For integers \(n\ge2\), choose the even integer

\[
m_n=2\left\lceil\frac{\log n}{2a}\right\rceil+8.
\tag{PC13}
\]

Then \(\log n/a+8\le m_n<\log n/a+10\) and
\(n(1-p)^{m_n}\le e^{-8a}<1\). In particular

\[
\mathsf P(E_4\mid\mathcal F_n)
\ge(1-1/n)^n\ge1/4.
\tag{PC14}
\]

For the capacity, put \(\mu_n=nu_{m_n}\). It satisfies

\[
\mu_n\ge e^{-10a_0}n^{1-\gamma}\longrightarrow\infty,
\qquad
1-r_{m_n}=\frac{1-q}{1+(m_n-1)q}.
\]

Using \((1-x)^n\le e^{-nx}\) in PC12 gives the quantitative vanishing

\[
E[\operatorname{Cap}_{\rm res}(B)\mid\mathcal F_n]
\le\exp\!\left[-\frac{\mu_n(1-q)}{1+(m_n-1)q}\right]
\le\exp\!\left[-\frac{c_p n^{1-\gamma}}{1+\log n}\right]
\longrightarrow0.
\tag{PC15}
\]

There is also a simultaneous statement for most base records **within this fiber**, stronger than a comparison of their means. Since \(\operatorname{Var}K\le\mu_n\), Chebyshev gives

\[
\mathsf P\{\mu_n/2\le K\le2\mu_n\mid\mathcal F_n\}
\ge1-4/\mu_n.
\tag{PC16}
\]

On this event, PC9 and \(\log(1+x)\ge x/(1+x)\) imply

\[
\operatorname{Cap}_{\rm res}(B)
\le\exp\!\left[-\frac{\mu_n t}{2(m_n+t)}\right]\longrightarrow0.
\]

At the same time, \(v_{m_n}\to0\), \(\mu_nv_{m_n}=n(1-p)^{m_n}\le1\), and, for all sufficiently large \(n\),

\[
h(B)=(1-v_{m_n})^K
\ge\exp[-2K v_{m_n}]
\ge e^{-4}.
\tag{PC17}
\]

Thus a positive conditional connection and vanishing optimal fine-path capacity coexist on a set of base records whose probability tends to one under the specified fiber. This refutes a universal reverse comparison \(h(B)\le C\operatorname{Cap}_{\rm res}(B)\), and even refutes its fiber-averaged form with a fixed \(C\). It does not refute NB7 or NB9, which only assert the correctly directed lower bound.

## 5. A legal induced cubic realization, and explicit rarity

For each even \(m\ge8\), write \(h=m/2-2\ge2\). In the \((y,z)\) plane let

\[
P_m=\{(y,z)\in\mathbb Z^2:0\le y\le h,\ 0\le z\le2,
\quad y\in\{0,h\}\ \text{or}\ z\in\{0,2\}\}.
\]

The induced graph on \(P_m\) is a cycle with \(2(h+1)+2=m\) vertices. Opposite horizontal sides have separation two, and all interior points are omitted, so there is no chord, including at \(h=2\). Define the induced nearest-neighbor graph

\[
H_{n,m}=\{0,1,\ldots,n\}\times P_m\subset\mathbb Z^3.
\tag{PC18}
\]

It has \((n+1)m\) vertices, \((n+1)m\) cycle edges and \(nm\) longitudinal rungs. Its maximum degree is four. Its only inter-cycle edges are the \(m\) matching rungs between each pair of successive coordinate layers. Every present edge has the same fixed coupling \(\beta>0\), which may in particular equal the actual \(\beta_c(\mathbb Z^3)\).

Choose four distinct marks

\[
a=(0,0,0),\quad b=(0,h,2),\quad
c=(n,0,0),\quad d=(n,h,2).
\]

For the first current, prescribe odd parity on an \(a\)-to-\(b\) arc of the first cycle and on each complete cycle in layers \(1,\ldots,n\), and even parity on all other edges. Its boundary is exactly \(a\triangle b\). For the second current, prescribe odd parity on the complete first cycle and on a \(c\)-to-\(d\) arc of the last cycle, and even parity elsewhere. Its boundary is \(c\triangle d\). These specifications force every cycle open in the union and force no rung open. Both parity patterns have strictly positive current weights at every fixed positive finite \(\beta\).

Keep, for example, the original full positive Gaussian source \(w_N|_{H_{n,m}}\) on **every vertex** of this graph, with any \(N>0\). The ordered endpoint event has strictly positive original probability; no source on the two arcs is substituted. Conditional on that event and these parities, the double-even rungs have exactly PC3's independent support and two-layer laws. The entire construction of §§3–4 is therefore a compatible conditional experiment for two original sourced currents, with all intermediate unmarked base components retained.

This graph is an induced cubic subgraph, **not** a full free cubic box. At \(N=n\), the marks within each end pair are only \(O(\log n)\) apart in the family PC13, and hence are not four macroscopically separated continuum marks. These distinctions already prevent this calibration from being an example in the original asymptotic problem.

The parity fiber is also explicitly rare in its own finite original experiment. Put \(t_\beta=\tanh\beta\). A current parity pattern with its prescribed boundary has weight proportional to \(t_\beta^{|\zeta|}\). In the first current, every cycle in layers \(1,\ldots,n\) is completely odd and all rungs are even. Pair the layers \((1,2),(3,4),\ldots\). For each pair choose a perfect matching of the even cycle; every matched cycle edge together with its copy in the paired layer and its two rungs forms a plaquette. These plaquettes have disjoint edge sets, and their number is

\[
J_{n,m}=\frac m2\left\lfloor\frac n2\right\rfloor.
\]

Toggling any one removes its two odd cycle edges and adds its two even rungs, so it preserves both the boundary and the total number of odd edges. Toggling arbitrary subsets gives \(2^{J_{n,m}}\) distinct legal parity patterns, all with exactly the same first-current weight as the specified one. Its conditional probability given its pair is at most \(2^{-J_{n,m}}\). The endpoint probability and the independent second-current parity probability are at most one, so

\[
\boxed{\quad
\mathsf P_{w_N,H_{n,m}}(\mathcal F_{n,m})
\le2^{-J_{n,m}}.
\quad}
\tag{PC19}
\]

This is exponentially small in the graph's vertex count for large \(n\). No claim is made that such parities are typical in a critical box, or that original-probability gate costs are bounded. PC14–PC17 concern conditional law and a limitation of a sufficient certificate. They cannot be inserted into PC7 with a uniform positive original probability.

## 6. Credited native-path capacity and the exact same SQ source

The remaining result concerns the actual infinite critical free state, rather than the conditional graph family above. Set

\[
w_N(x)=e^{-|x|_2^2/(2N^2)},\quad
W_N=\sum_xw_N(x),\quad
F_N=Gw_N,\quad \lambda_N=F_N(0),
\quad\chi_N=\sum_{|x|_\infty\le N}G(x),
\]

and let \(V_N,\delta_N\) be the variance and deficit of that same full Gaussian source. Use exactly the SB/SQ sequence retained in [BQ, §§1–2](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/binder-sensitive-full-quintic-response.md), with its fixed constants and its original integer-scale convention. Its already adopted inputs give

\[
W_N\asymp N^3,\qquad \lambda_N\asymp\chi_N,\qquad
V_N\asymp N^3\chi_N,\qquad
cN^{3/2}\le\chi_N\le CN^2,
\tag{PC20}
\]

and the full-space envelope

\[
G(z)\le
C\frac{\chi_N}{N^3}
\max\left\{1,\left(\frac N{1+|z|_\infty}\right)^{3/2}\right\}.
\tag{PC21}
\]

Always \(0\le G\le1\); the separate actual critical infrared bound is \(G(z)\le C/(1+|z|_\infty)\). These are selected-scale **upper** envelopes and normalization comparisons, not a pointwise two-sided power law. The SQ history bound is not replaced by an intersection of separately chosen record sequences.

The finite current-to-capacity input is the older [3.3.2 native path theorem, (2.7)](https://github.com/TheorySwampland/ising-model/blob/3e02da8521761cc4eb9cde1e75f6026c16565fb2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/native-path-capacity-anchor.md). For a finite graph with the original source \(w\), let \(S\) be the marked odd-edge component of **one** original sourced current, and define

\[
\mathcal C_H(F;S)=
\sup_{\substack{v\ge0,\ v\ne0\\\operatorname{supp}v\subseteq S}}
\frac{(F\cdot v)^2}{v^{\mathsf T}G_Hv}.
\]

The exact inequality is

\[
\delta_H\ge\frac1{4V_H}E_{\rm native}\mathcal C_H(F_H;S).
\tag{PC22}
\]

For clarity, its proof uses an **independent** original source-plus-vacuum component \(K'\), whose one/two-visit formulas apply to \(K'\) alone. Given \(S\), the test \(\sum_{x\in S}(v_x/F_x)\mathbf1_{\{x\in K'\}}\) has first moment \((F\cdot v)/V\) and second moment at most \(2v^{\mathsf T}G_Hv/V\). Thus its hitting probability is at least \(\mathcal C_H/(2V)\). The credited finite native/augmented comparison is \(P(S\cap K'\ne\varnothing)\le2\delta_H-\delta_H^2\le2\delta_H\), giving PC22. No augmented one-visit lower bound is assigned to \(S\), and no additional-current connection is declared equal to the original two-current event. The old theorem's [complete independent review](https://github.com/TheorySwampland/ising-model/blob/3e02da8521761cc4eb9cde1e75f6026c16565fb2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-native-path-capacity.md) was read in full for this use.

## 7. A positive original endpoint event, with no native-mass premise

From PC21 and the shell count \(O((r+1)^2)\), for \(1\le d\le N\),

\[
\chi_d\le C\chi_N\left(\frac{d+1}{N}\right)^{3/2}.
\tag{PC23}
\]

The onsite term is included: PC20 ensures \(\chi_N/N^{3/2}\ge c>0\). Choose a fixed sufficiently small \(\varepsilon\in(0,1/2)\) and put \(d_N=\lfloor\varepsilon N\rfloor\). For all sufficiently large selected scales, \(\chi_{d_N}\le\chi_N/2\).

In the original infinite ordered-pair density \(w_N(a)w_N(b)G(b-a)/V_N\), consider the deterministic finite pair event

\[
A_N=\{|a|_\infty\le N,\quad d_N<|b-a|_\infty\le N\}.
\]

On this event both Gaussian factors are bounded below by fixed positive constants, since \(a\in\Lambda_N\) and \(b\in\Lambda_{2N}\). Summing first over \(a\) and then over the annular displacement gives

\[
P_N(A_N)\ge
\frac{cN^3(\chi_N-\chi_{d_N})}{V_N}
\ge\eta>0.
\tag{PC24}
\]

This is an actual original-pair probability, derived from the retained SQ estimates. Repeated endpoints remain in the full experiment and are merely excluded from this lower-bound event. For every \(|x|_\infty\le2N\), retaining displacement \(y-x\in\Lambda_N\) in the positive convolution also gives

\[
F_N(x)\ge c\chi_N,
\tag{PC25}
\]

because \(y\in\Lambda_{3N}\) has Gaussian weight at least \(e^{-27/2}\).

Now fix \(N\) before taking any current limit, and work in a genuine finite free outer box \(H\), with the **full original Gaussian restricted only to that outer box**. For this fixed \(N\), the event \(A_N\) and the possible query set \(\Lambda_{2N}\) are finite. Finite spin moment convergence, source summability, and pointwise convergence of the positive potentials imply that all sufficiently large outer boxes satisfy

\[
P_{N,H}(A_N)\ge\eta/2,\qquad
F_{N,H}(x)\ge c\chi_N\quad(x\in\Lambda_{2N}),
\qquad V_{N,H}\le V_N.
\tag{PC26}
\]

The constants can be reduced from PC24–PC25; the threshold in the outer-box size may depend on \(N\). No uniform lower bound for finite-box correlations as the two scales grow together is used.

## 8. The SQ path energy and proof of PC1

On \(A_N\), the native odd component joins \(a\) to \(b\). Choose a finite path by a fixed deterministic rule, and take its first vertex \(x_j\) on the shell \(|x-a|_\infty=j\), for \(j=0,\ldots,d_N\). Nearest-neighbor steps ensure these vertices exist, and

\[
x_j\in S\cap\Lambda_{2N},\qquad
|x_i-x_j|_\infty\ge|i-j|.
\tag{PC27}
\]

Only these query vertices need remain in that fixed region; the rest of the native path and component may leave it. This is the same radial transversal mechanism as the older path-capacity papers.

Write \(A_N^{\rm amp}=\chi_N/N^{3/2}\), to distinguish this deterministic amplitude from the pair event \(A_N\). For \(1\le j\le d_N\), PC21, its constant outer tail, and \(G\le1\) give

\[
\sup_{|z|_\infty\ge j}G(z)
\le\min\{1,\ C A_N^{\rm amp}(1+j)^{-3/2}\}.
\]

To bound the sum of this majorant, split at \(\max\{1,\lceil(CA_N^{\rm amp})^{2/3}\rceil\}\). The initial part costs its length; the remaining \(j^{-3/2}\) tail costs at most a constant times that same length. The separate infrared majorant gives the logarithmic bound. Consequently

\[
\begin{split}
1+2\sum_{j=1}^{d_N}\sup_{|z|_\infty\ge j}G(z)
&\le C D_N,\\
D_N&=\min\{\log(2+N),\ 1+(A_N^{\rm amp})^{2/3}\}.
\end{split}
\tag{PC28}
\]

For the indicator test on the \(d_N+1\) selected vertices, finite free-state domination \(G_H(x,y)\le G(y-x)\), PC26, and PC27 now yield

\[
v^{\mathsf T}G_Hv\le C(d_N+1)D_N,
\qquad
\mathcal C_H(F_{N,H};S)
\ge c\frac{\chi_N^2(d_N+1)}{D_N}.
\]

Average PC22 over \(A_N\) only, use PC26 and \(d_N+1\ge\varepsilon N\), and obtain

\[
\delta_{N,H}\ge
c\frac{\chi_N^2N}{V_ND_N}
\ge c'\frac{\chi_N}{N^2D_N}.
\tag{PC29}
\]

At this fixed \(N\), Gaussian summability gives convergence of the second and fourth magnetic moments, hence \(\delta_{N,H}\to\delta_N\). This proves the first inequality of PC1. It passes only moments to the limit, and needs no infinite nonlocal component record.

Finally PC20 gives \(A_N^{\rm amp}\ge c>0\), so

\[
D_N\le1+(A_N^{\rm amp})^{2/3}
\le C(A_N^{\rm amp})^{2/3}
=C\chi_N^{2/3}/N.
\]

Substitution proves the two subsequent lower bounds in PC1. Constants and the selected-scale threshold are fixed for the original Gaussian source and the retained SQ sequence.

An immediate useful consequence is \(N^{-1}\le C\delta_N^2\). Thus the already reviewed complete quintic upper bound from BQ, on this **same** source, scale sequence and original Bernoulli mask, can be written without its explicit spatial remainder:

\[
\boxed{\quad
0\le\frac{\mathcal Q_{\le5,N,\alpha}-\mathcal Q_{\le1,N,\alpha}}
{\alpha^3V_N}
\le C\delta_N^{2/3},\qquad 0<\alpha\le\alpha_0.
\quad}
\tag{PC30}
\]

Indeed BQ's right side is \(C(\delta_N^{2/3}+N^{-1})\), while \(0<\delta_N\le1\) makes \(\delta_N^2\le\delta_N^{2/3}\). Its all-small-strength quantifier and complete-mask class are unchanged. This absorbs a known finite-scale error; it does not prove a positive nonlinear gain.

## 9. Source comparison, novelty boundary, and remaining inputs

The gate construction PC5–PC8 and the exactly optimized, two-layer conditional obstruction PC9–PC19 are proved here from the original NB reserve representation. The finite graph and parity calibration uses no estimate of \(\beta_c\), no current-count truncation, no current-support FKG, and no planar crossing or continuum geometry theorem.

The path mechanism in PC22 and PC27 is credited to the older [3.3.2 native-path-capacity-anchor.md](https://github.com/TheorySwampland/ising-model/blob/3e02da8521761cc4eb9cde1e75f6026c16565fb2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/native-path-capacity-anchor.md) and [3.3.1 native-path-capacity-defect.md](https://github.com/TheorySwampland/ising-model/blob/3e02da8521761cc4eb9cde1e75f6026c16565fb2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/native-path-capacity-defect.md). The latter was screened in its finite/path sections for overlap, not freshly reviewed in full. The first theorem and its complete non-author review were read through the finite certificate, source-distance argument and its limit proof; its later historical radial-growth and geometric discussions are not new assumptions of this note. The related [Gaussian regular-variation specialization](https://github.com/TheorySwampland/ising-model/blob/3e02da8521761cc4eb9cde1e75f6026c16565fb2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/gaussian-rv-native-path-lower-bound.md) was read completely: it gives a stronger form when its extra variance regular-variation premise is supplied, and does not itself supply that premise on arbitrary scales.

PC20–PC21 are inherited from the already reviewed BQ/SB/SQ source package. Their precise full-Gaussian, same-sequence specialization was reread; the new part here is PC23–PC29's deterministic combination, including saturation by \(G\le1\), the positive original endpoint event, and the \(N^{-1/2}\) floor without any regular-variation premise. This does not assert that every large scale, or an arbitrary Gaussianizing subsequence, satisfies the SQ envelope. No historical priority claim is made for the general path-capacity method.

The new [3.3.1 native-mean/ordinary-bubble bridge](https://github.com/TheorySwampland/ising-model/blob/3e02da8521761cc4eb9cde1e75f6026c16565fb2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/native-mean-bubble-bridge.md) and its complete review were read and its observer cancellation reconstructed. It preserves the original source, proves \(m_a^2\le2\mathcal B_a(2\delta-\delta^2)\), and on H/SQ scales still needs a susceptibility-order native mean to give its conditional logarithmic lower bound. PC24 uses a forced path and does not assert that mean premise.

The new 3.3.2 bridge-Gamma, boundary-law-Gamma and weighted-partition-average mains were read for direction and law comparison. Their original double-vacuum observables do not provide a probability lower bound for PC7's original sourced base event. A bridge in one realized support is not an interaction-graph bridge; the finite bridge factorization cannot be applied to it without further work. A negative partition integrand likewise cannot be used as a sign for its full original average. Their separate reviews were not read anew and their exact drivers were not executed; none of those results is a premise of PC1–PC30.

The defect even-current-component and source-core-pruning mains were also read completely for their conditioning and adaptive-root boundaries. Their statements concern the actual collision-normalized four-source component/flow, with the source/core pruning conditions retained. They are not replacements for the original two-current base. The strengthened subcritical even-edge estimate, conditioned exterior sign examples, and upstream primary-paper proofs were not needed or newly adopted in the present proofs.

Exact cached source identities and the actual reading ranges accompany this contribution in the batch source ledger. Failed fetches to two initially mislocated unit-2 paths were corrected by the fixed tree; they supply no mathematical content. No external forum message or repository commit was made by this author.

The [exact finite checker](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/check/native_capacity_progress.py) and its [output](../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/check/native_capacity_progress_result.json) check three induced graphs from Manhattan adjacency, both source boundaries, the forced-cycle union, and 4,144 distinct equal-edge-count plaquette toggles. A separate 16-base by 16-reserve enumeration verifies PC10–PC12 at one rational support parameter. These are 256 conditional Bernoulli cases, not 256 integer-current configurations. The exact capacity optimum is proved analytically in PC9; the checker only evaluates its uniform optimizer. These finite checks supply no critical-temperature estimate or critical probability lower bound.

The strongest original-probability progress is the rigorously stated gate-cost criterion and the same-SQ polynomial fourth-deficit floor. No positive gate-cost event has yet been constructed in actual critical boxes. The old fine-path capacity remains a valid sufficient certificate, while PC15–PC19 show why its failure on a chosen conditional family is not a necessary obstruction to connection. Original positive amplitude, the complete nonlinear positive gain, fixed pure-power normalization, full-sequence uniqueness, and complete conformal covariance remain unproved.
