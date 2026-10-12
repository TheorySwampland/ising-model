# Arbitrary block packings: an original-history obstruction for all two-endpoint terms

Unit **Ising 3.3.8**, batch 28. Date: 2026-10-12 UTC.
Author: **/root/linear_response**. Full nonauthor review is pending.

**Result.** The local obstruction in [BH26](local-block-response-and-history-obstruction-batch-26.md)
extends to arbitrary sizes and shapes of edge blocks, all their expansion
subsets with exactly two odd-degree vertices, and the best packing of
such blocks chosen separately for each actual history. It uses the
original source-pair/history law and no bound on the number of queries.
For the precise lower certificates defined below,
\[
 0\le E_\nu\mathfrak C_{K_H}(w)
 \le \min\{V,12c_0\lambda F_*^2\}.
 \tag{AP1}
\]
For the original variance-one Gaussian sources this is \(O(N^{-1})\)
for every real \(N\ge4\), uniformly over all block lengths, shapes,
packings and auxiliary restoration orders.

The certificates use the paid denominator \((1+t)^{|B|}\).
The actual density normalizer and terms with four or more odd vertices
are kept distinct. The theorem does not bound the true outside response
from above and does not settle its macroscopic mass or the original
non-Gaussian conformal scaling-limit problem.

## 1. Exact objects and certificate family

Start with a finite free nearest-neighbor subgraph of the cubic lattice,
retaining isolated vertices after every deletion. The coupling is
\(\beta>0\). Infinite statements use exactly the prescribed critical
free state and its free finite-deletion states. Set
\[
 t=\tanh\beta,\quad p=1-e^{-2\beta}=\frac{2t}{1+t},\quad
 \lambda=\frac{t}{1+t},\quad
 c_0=2t(1-t)(1-p)^4>0.
 \tag{AP2}
\]
Fix the nonzero nonnegative source \(w\) before sampling. In infinite
volume require \(W=\sum_xw_x<\infty\). For a graph \(J\), let
\(\varphi_J\) be its free FK law with \(q=2\), and put
\[
 G_J(x,y)=\varphi_J(x\leftrightarrow y),\quad
 F_J(z)=\sum_xw_xG_J(z,x),\quad
 F(z)=F_E(z),\quad F_*=\sup_zF(z),\quad
 V=\sum_{x,y}w_xw_yG_E(x,y)>0.
 \tag{AP3}
\]
Thus \(F_*\le W\). For finite \(K\subset E\) the target is always
\[
 S^K(\omega)=\sum_{x,y}w_xw_y
 1_{\{x\leftrightarrow y\text{ in }\omega\cap(E\setminus K)\}},
 \qquad
 R_K=E_{\varphi_E}S^K-E_{\varphi_{E\setminus K}}S^K.
 \tag{AP4}
\]
FK monotonicity and \(S^K\le S^\varnothing\) give \(0\le R_K\le V\).
The upper law is the original full law, evaluated on the retained-edge
observable; the lower law is the fresh deleted law. This is the same
outside response as BH26, not the full variance loss.

For distinct \(a,b\), define the symmetric maximum
\[
 m_K(\{a,b\})=
 \max_{\substack{(r,s)\in\{(a,b),(b,a)\}\\
                  \{r,z\}\in E\setminus K}}
 w_rF_{H_{K,r}}(z)G_{H_{K,r}}(z,s),\qquad
 H_{K,r}=E\setminus(K\cup\operatorname{star}_E(r)).
 \tag{AP5}
\]
An empty maximum is zero. Each maximum has at most twelve candidates.
The graph in AP5 deletes all of \(K\), and every edge at \(r\);
it does not contain earlier restored edges. Vertices are not removed.

For a finite edge set \(C\), \(\partial C\) denotes its odd-degree
vertices. For every nonempty block \(B\subset K\), define
\[
 \mathcal C_K(B)=
 \frac{c_0}{(1+t)^{|B|}}
 \sum_{\substack{C\subset B\\|\partial C|=2}}
 t^{|C|}m_K(\partial C).
 \tag{AP6}
\]
All such subsets are included, including ones with cycles or other
even-degree components. A packing \(\mathcal B\) is any family of
pairwise edge-disjoint nonempty subsets of \(K\). Its blocks may be
disconnected, may share vertices, and need not cover \(K\). Put
\[
 \mathcal C_K(\mathcal B)=\sum_{B\in\mathcal B}\mathcal C_K(B),
 \qquad
 \mathfrak C_K=\max_{\mathcal B}\mathcal C_K(\mathcal B).
 \tag{AP7}
\]
The empty packing is allowed, with value zero. Since \(K\) is finite,
there are finitely many choices, so this is an actual maximum.
No bound on their cardinality is being assumed.

## 2. Every certificate is a lower bound on the same response

Restore the blocks of a chosen packing in any order, then restore the
remaining edges of \(K\). Keep the one observable \(S^K\) throughout:
\[
 R_K=\sum_i\left(E_{\varphi_{J_i}}S^K-
                         E_{\varphi_{J_{i-1}}}S^K\right).
 \tag{AP8}
\]
Every increment is nonnegative. The restoration index is auxiliary
and is not an observer query index. At a block stage let \(J\) be
the current graph, so \(E\setminus K\subset J\subset E\) and
\(B\cap J=\varnothing\).

Color the \(J\)-open clusters by independent fair signs. Summing the
new bonds, each edge contributes the factor
\((1-p/2)(1+t\epsilon_{C(u)}\epsilon_{C(v)})\).
The constant cancels. The exact density on old edge coordinates is
\[
 \frac{D_B}{E_{\varphi_J}D_B},\qquad
 D_B=\sum_{C\subset B}t^{|C|}I_{\partial C},\qquad
 1\le D_B\le(1+t)^{|B|},
 \tag{AP9}
\]
where \(I_A\) is one when every open cluster contains an even number
of members of \(A\). The sign average gives exactly this indicator.
Each \(I_A\) is increasing: merging clusters preserves even counts
whenever all of them were even. For \(A=\{a,b\}\), it is precisely
\(I_{a,b}=1_{\{a\leftrightarrow b\text{ in }J\}}\).
Since the target ignores \(B\), association gives the actual increment
\[
 \begin{split}
 \Delta_B
 &=\frac{\sum_{C\subset B}t^{|C|}
              \operatorname{Cov}_{\varphi_J}(S^K,I_{\partial C})}
             {E_{\varphi_J}D_B}\\
 &\ge\frac1{(1+t)^{|B|}}
       \sum_{\substack{C\subset B\\|\partial C|=2}}
       t^{|C|}\operatorname{Cov}_{\varphi_J}(S^K,I_{\partial C}).
 \end{split}
 \tag{AP10}
\]
The other covariances are nonnegative. AP10 uses an upper bound on
the denominator; it does not identify the two normalizers.

Here is the retained-leaf estimate, with the current graph specified.
For a subset \(C\) in AP10 and an endpoint \(a\in\partial C\), at least
one edge of \(C\subset B\) incident to \(a\) is absent from \(J\).
Choose any retained \(f=\{a,z\}\in E\setminus K\), and write
\(\partial C=\{a,b\}\). Closing every other currently present edge
at \(a\) requires at most four closures. Its actual probability is
at least \((1-p)^4\), including costs for previously restored edges.

The needed total-covariance sign is part of BH26--BH30 and can be
seen directly. A fixed FK edge pattern leaves an associated
conditional law. Increasing the pattern gives a coarser boundary
partition and stochastically increases the other bits; a common
uniform heat-bath coupling proves this ordering. Conditional
expectations of increasing functions are therefore increasing in
the pattern. Its marginal is associated. Both terms in total
covariance are nonnegative, so the chosen pattern may be retained
with its actual probability.

After the closures, \(a\) is a leaf. With \(L=J\setminus
\operatorname{star}_E(a)\), its bit \(Z=\omega_f\) is independent
of the exterior \(\varphi_L\) law and is Bernoulli\((t)\).
Let \(M\) be the source mass connected to \(z\) using only
the exterior edges outside all of \(K\); let
\(J_b=1_{\{z\leftrightarrow b\text{ in the exterior}\}}\);
and let \(S_{\rm ext}^K\) be the retained target with both indices
different from \(a\). Then exactly
\[
 S^K=S_{\rm ext}^K+w_a^2+2w_aZM,\qquad I_{a,b}=ZJ_b.
 \tag{AP11}
\]
All three exterior quantities are increasing. Expanding the
covariance and using association gives
\[
 \begin{split}
 \operatorname{Cov}(S^K,I_{a,b}\mid\text{closures})
 &=t\operatorname{Cov}(S_{\rm ext}^K,J_b)\\
 &\quad+2w_a\{t(1-t)E(MJ_b)+t^2\operatorname{Cov}(M,J_b)\}\\
 &\ge 2w_at(1-t)\,E(MJ_b)\\
 &\ge 2w_at(1-t)F_{H_{K,a}}(z)G_{H_{K,a}}(z,b).
 \end{split}
 \tag{AP12}
\]
In the last line first use \(E(MJ_b)\ge EM\,EJ_b\), then compare
the current exterior \(L\) with the true smaller graph \(H_{K,a}\).
\(M\) ignores every \(K\) edge, whereas \(J_b\) may use earlier
restorations; on the smaller graph they give exactly the two
quantities in AP12. The source at the isolated \(a\) has zero
contribution to \(F_{H_{K,a}}(z)\).

Paying the closures, and maximizing the allowed endpoint and leaf
for each \(C\) separately, proves
\[
 \operatorname{Cov}_{\varphi_J}(S^K,I_{\partial C})
 \ge c_0m_K(\partial C),\qquad
 \Delta_B\ge\mathcal C_K(B),\qquad
 0\le\mathfrak C_K\le R_K\le V.
 \tag{AP13}
\]
Each covariance inequality is a numerical statement in the same
current law. Summing them does not require the favorable closure
events for different \(C\)'s to occur together. Equations AP8--AP13
prove the assertion for every packing and every restoration order.

## 3. One containing edge pays for all subsets assigned to it

Fix \(B\) and a subset \(C\subset B\) with \(|\partial C|=2\).
If its maximum in AP5 is positive, choose one maximizing
orientation \((a,b)\) and leaf \(z\). Choose one edge \(e(C)\in C\)
incident to \(a\), which exists because \(a\) has odd \(C\)-degree.
If the maximum is zero, choose either odd endpoint and any incident
\(C\)-edge. Break all ties by fixed orders on the finite choices.
Graph monotonicity and \(G\le1\) give
\[
 m_K(\partial C)\le w_aF_*
 \le F_*(w_u+w_v),\qquad e(C)=\{u,v\}.
 \tag{AP14}
\]
The chosen edge must belong to \(C\); assigning the term merely to
some nearby queried edge would not support the following calculation.

For each \(e\in B\), discard the restrictions on all other edges
and on the boundary of \(C\). Since all weights are nonnegative,
\[
 \begin{split}
 \frac1{(1+t)^{|B|}}
 \sum_{\substack{C\subset B,\ |\partial C|=2\\e(C)=e}}t^{|C|}
 &\le\frac1{(1+t)^{|B|}}
              \sum_{\substack{C\subset B\\e\in C}}t^{|C|}\\
 &=\frac{t(1+t)^{|B|-1}}{(1+t)^{|B|}}=\lambda .
 \end{split}
 \tag{AP15}
\]
This is an exact finite binomial sum, not an estimate on the
number of self-avoiding paths. It holds at every \(\beta>0\).
Combining AP6, AP14 and AP15 yields, for every packing and its maximum,
\[
 \begin{split}
 \mathcal C_K(B)&\le c_0\lambda F_*
                              \sum_{\{u,v\}\in B}(w_u+w_v),\\
 \mathfrak C_K&\le
 \min\left\{V,c_0\lambda F_*
                              \sum_{\{u,v\}\in K}(w_u+w_v)\right\}.
 \end{split}
 \tag{AP16}
\]
Edge disjointness is used only when summing the first inequality
over the blocks. Neither disjoint vertices nor independent events
are required. The bound is pointwise before any history averaging;
taking a maximum does not introduce the number of choices.

In particular, for any packing of simple paths \(B_i\) of arbitrary
positive lengths \(\ell_i\), with endpoints \(a_i,b_i\), the original
BH32 certificate satisfies
\[
 c_0\sum_i\lambda^{\ell_i}m_K(\{a_i,b_i\})
 \le\mathcal C_K(\{B_i\})\le\mathfrak C_K.
 \tag{AP17}
\]
Indeed the full subset \(C=B_i\) is one of the positive terms in
AP6. This includes length caps growing at any rate and the
uncapped maximum over all simple-path packings. Alternatively,
for this smaller family alone, assign each path to its oriented
first edge: these edges are distinct across the packing and
\(\lambda^{\ell_i}\le\lambda\), directly giving AP16.

## 4. The unchanged history law pays the edge sum

Return to the original infinite critical state. With its actual
ordered pair kernel, all queries, including zeros, form \(K_h\).
Each edge is queried at most once. Let \(V_h\) be the actual visited
vertices. For a diagonal pair use the actual empty history with
\(K_h=V_h=\varnothing\). The probability is
\[
 \nu(x,y,h)=\frac{w_xw_yG_E(x,y)}{V}\,\pi_{x\to y}(h).
 \tag{AP18}
\]
The fixed-pair kernel is the original deterministic-neighbor-order
parity trail, with the unconditional proper completion adopted
and justified in BH3 and BH6--BH8. Its visited-point estimate is
\[
 \nu(a\in V_H)\le F(a)^2/V.
 \tag{AP19}
\]
This is the actual SP/HS switching input reproduced in BH26,
independent of their later optional field premise M0. In finite
volume, a visit implies connection from the root to \(a\) in the
sourced current plus an independent vacuum current; the labeled-copy
switch gives \(G(x,y)P(x\leftrightarrow a)=G(x,a)G(a,y)\).
For the original infinite law first restrict to completion within
\(L\) queries, pass the finite cylinder events to the free limit,
then let \(L\) increase using proper completion. Summing the
inequality with exactly the weights of AP18 gives AP19.

Assign each actual queried edge to its active endpoint when it
was queried. That endpoint lies in \(V_h\); the other endpoint of
a zero answer need not be visited. At most six distinct edges can
be assigned to any \(a\), so pathwise
\[
 \sum_{\{u,v\}\in K_h}(w_u+w_v)
 \le\sum_{a\in V_h}
              \left(6w_a+\sum_{d:\ |d|_1=1}w_{a+d}\right).
 \tag{AP20}
\]
For each fixed shift \(d\), translation invariance and
Cauchy--Schwarz in the one original spin state give
\[
 0\le\sum_a w_{a+d}F(a)
 =E\!\left[\left(\sum_aw_{a+d}\sigma_a\right)
           \left(\sum_xw_x\sigma_x\right)\right]\le V.
 \tag{AP21}
\]
Both random sums are bounded by \(W\), and the shifted one has
variance \(V\). No spatial summability of critical \(G\) is used.
Tonelli, AP19, and \(F(a)\le F_*\) now give
\[
 \begin{split}
 E_\nu\!\left[F_*\sum_{\{u,v\}\in K_H}(w_u+w_v)\right]
 &\le\frac{F_*}{V}\sum_a
       \left(6w_a+\sum_{|d|_1=1}w_{a+d}\right)F(a)^2\\
 &\le\frac{F_*^2}{V}
       \left(6\sum_aw_aF(a)+
                    \sum_{|d|_1=1}\sum_aw_{a+d}F(a)\right)\\
 &\le12F_*^2.
 \end{split}
 \tag{AP22}
\]
The root-edge assignment in Section 3 and the active-endpoint
assignment here are different maps. The latter is the only one
used to invoke actual visits. Combining AP16 and AP22 proves AP1.

Every history-dependent packing, orientation choice, length cap
or auxiliary restoration order is covered by the pointwise
maximum. Randomization among such choices is also covered.
By AP13 this maximum is integrable without an unweighted moment
of \(|K_H|\), \(|V_H|\) or the number of possible blocks.
There is no conditioning on helpful histories, change of source
weights, replacement of the denominator \(V\), or extra prior.

## 5. Infinite passage, Gaussian consequence and scope

The deterministic comparison was proved in finite volume.
For fixed finite \(K\), first use a finite source and boxes
containing every relevant edge and incident star. Free FK laws
admit an increasing graph coupling. A connection in the limit
has a finite path witness, so the connection indicators converge
in this coupling; the indicators ignoring \(K\) do also.
The fixed closure events have probability at least \((1-p)^4\),
and their conditional expectations pass by probability ratios.
This passes AP9--AP13 without applying weak convergence to an
arbitrary nonlocal event.

Then restore a summable source: removing tail mass \(\epsilon\)
changes a quadratic target by at most \(2W\epsilon\), and a
source field by at most \(\epsilon\). At fixed \(K\) there are
only finitely many blocks, subsets, leaf choices and packings,
so all sums and maxima pass as well. Only after these pointwise
infinite-state comparisons use the already proper law AP18,
whose histories have finite \(K_H\). AP22 uses nonnegative sums
and does not interchange a history-length limit with an
uncontrolled signed expectation.

For the original Gaussian family write
\[
 g_N(x)=e^{-|x|^2/N^2},\quad
 A_N^2=\sum_{x,y}g_N(x)g_N(y)G_E(x,y),\quad
 w_N=g_N/A_N,\quad
 n_{{\rm eff},N}=1/F_{*,N}^2.
 \tag{AP23}
\]
Here \(V_N=1\). The full critical spectral input and Poisson
calculation in PB25--PB31 give
\(n_{{\rm eff},N}\ge c_{\rm eff}N\) for every real \(N\ge4\).
Applying AP1 separately at each such \(N\) proves
\[
 \begin{split}
 E_{\nu_N}\mathfrak C_{K_H}(w_N)
 &\le\frac{12c_0\lambda}{n_{{\rm eff},N}}
 \le\frac{12c_0\lambda}{c_{\rm eff}N}\longrightarrow0,\\
 \nu_N\{\mathfrak C_{K_H}(w_N)\ge\epsilon\}
 &\le\frac{12c_0\lambda}{\epsilon c_{\rm eff}N}
 \quad(\epsilon>0).
 \end{split}
 \tag{AP24}
\]
The constants use the one original \(\beta_c\) and are independent
of \(N\), block sizes and the number of queried edges. No numerical
critical-temperature bound is a hypothesis.

The scope restriction follows directly from the proof. AP15
normalizes the sum over all subsets by \((1+t)^{|B|}\).
The exact current-stage normalizer in AP9 is
\(E_{\varphi_J}D_B\), which can be smaller; replacing the former
by the latter would leave the extra factor
\((1+t)^{|B|}/E_{\varphi_J}D_B\) in this argument, and no uniform
control of that factor is proved here. Also, terms with
\(|\partial C|\ge4\) were discarded in AP10. Their indicators
are collective cluster-parity events, not the two-point indicator
to which the retained-leaf estimate was applied.

Thus AP24 closes the entire stated block/packing certificate
family as a source of a positive macroscopic lower mass.
It gives no upper bound on \(E_{\nu_N}R_{K_H}\). The strictly
positive response for every nonempty finite \(K\) in BH26, and
the decaying quantitative original-history floors in OF/CF,
remain compatible with this obstruction.

## 6. Sources and formation boundary

| Item | Exact adopted scope |
|---|---|
| [BH26 main](local-block-response-and-history-obstruction-batch-26.md), 850 LF, SHA256 d538f898317cc54472921c2b8c25bbeb92e7e5d2778a4cb0c96b28dc7ec0f00e, blob 1e92ba47792b17605cb6ee604724d86c54f0ef52 | Original law and completed-history hit; shifted source covariance; current block density and positive parity expansion; paid conditional leaf estimate and true cavity. The author previously read the complete frozen main and freshly read LF30--240 and LF345--575 here. The arbitrary two-endpoint subset charge AP14--AP16 and all-block maximum are new deductions in this batch. |
| [BH26 full nonauthor review](../msg/review-local-block-history-obstruction-batch-26.md), 321 LF, SHA256 e1544d3d3f45e862e367bde04b2ff97e4e40f7afee123071a7b5007d52355fc7, blob c7e488f93b38de090dafabfdb29b11a714a2db4f | Root / Lacia reviewed all BH1--BH44 and all unnumbered arguments, PASS with zero mandatory changes. This author actually read and accepted the full review before this manuscript. That is source reception, not an additional independent vote. |
| [PB18 main](pinned-prefix-budget-batch-18.md), 746 LF, SHA256 715b95740a00417f86cb901890d257c51479cde511dc091d480289149e3c9406, blob 90601621a72a9435522d2fb255ba101c73c89f33 | PB25--PB31 supply precisely the original Gaussian normalization and the all-real lower bound for effective size. The complete main was previously read; LF410--605 were freshly covered in B26. No new infrared theorem or temperature estimate is adopted here. |

SP/HS switching and HC proper completion retain the precise
source/current-versus-old-freeze boundaries recorded in BH26
and its full review. Their scope is not expanded by a new source
vote here. Related boundary covariance certificates in unit 3.3.1
were compared in BH26 under their different experiment; they are
not premises of AP14--AP24. No priority or exhaustive-literature
claim is made.

All new proofs were formed and written by /root/linear_response.
Root selected the batch and required complete law, denominator
and collective-term accounting; root supplied no mathematical
step or repair. Formation, the abandoned path-counting/temperature
attempt, actual source reads, self-read and later review reception
are recorded separately. No mathematical program was run.
