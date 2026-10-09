# Routed source matching pays actual first-colour affinity

2026-10-09 UTC. Ising 3.3.4. Author: audit_scale. New author candidate; separate complete nonauthor review is required. All PV, BK, BAC and other frozen objects remain unchanged.

The two nominal sources can have equal projections on a query core even when the physical targets lie in erased one-vertex attachments. Then their actual original Bernoulli kernels agree, their actual target-shifted Bernoulli kernels agree, but their target responses need not agree. Keeping the target-routing factors gives a new explicit geometric affinity certificate. It uses HG's existing complete second-colour account and RB/AD's existing articulation factors. It does not pay an unsigned current amplitude.

A concrete 24-query prefix of the original critical cubic NS process realizes a target-leaf certificate, has nonzero local information, and is outside BT2's nonnegative four-moment mixture cone. Its original four marks are distinct. Its probability is only asserted positive at each fixed Gaussian width; no uniform macroscopic retained frequency is inferred.

## 1. Original laws and the already paid second-colour account

Use the unchanged original NS experiment at a nonzero nonnegative source \(w\). In finite volume the initial graph is a connected free graph with common finite \(J>0\), \(t=\tanh J\). The critical application fixes \(J=\beta_c\) on the full cubic lattice and the complete Gaussian \(w_R\) at one real width. All remaining couplings and source coefficients stay fixed after deletion.

Let \(V=\langle X_w^2\rangle\), \(\delta=-\kappa_4(X_w)/(2V^2)\), \(c=3-2\delta\in[1,3]\), and \(\pi_{xy}=w_xw_yG_G(x,y)/V\). The original generating law \(\mu\) samples \((a,b)\sim\pi\) and independent currents with sources \((a\triangle b,\varnothing)\), then runs the fixed deterministic synchronous NS rule. \(P\) adds an independent original target pair \((x,y)\sim\pi\). The proper first comparison \(Q_1\) starts from the four-spin prior divided by \(c\) and changes the first source by \(xy\); the proper second comparison \(P_2\) keeps the original mark prior and changes the second source by \(xy\). They all follow the same nominal query rule.

Their common \(T\) stops normally or immediately before the next deletion would first separate \(x,y\). That separating answer is not observed. Write \(b_0=G_G(x,y)>0\),
\[
r_{j,k}=\frac{g_{H_k}(S_{j,k}\triangle xy)}{g_{H_k}(S_{j,k})},
\quad
h_{j,k}^2=\sum_{\eta=0,1}
  \left(\sqrt{Q_{j,k}(\eta)}-\sqrt{P_{j,k}(\eta)}\right)^2 .
\tag{RM1}
\]
The squared Hellinger convention is unhalved. \(P_{j,k},Q_{j,k}\) are the true original and target-shifted colour-\(j\) parity probabilities. On a nonseparating forced bridge their distance is zero.

HG4–14 proves the proper second-colour likelihood and its entire chain:
\[
\frac{dP_2}{dP}\bigg|_{\mathcal F_{k\wedge T}}=\frac{r_{2,k\wedge T}}{b_0},
\qquad
E_P\sum_{k<T}\sqrt{\frac{r_{2,k}}{b_0}}\,h_{2,k}^2
\le 2l\le2\delta,
\tag{RM2}
\]
where \(l=E_\mu(1-V_{H_\tau}(w)/V)\) is the original complete variance loss. Any predictable mask in \([0,1]\), initial mark mask or earlier same-record stop may be inserted without renormalizing. This is an adopted proved account, not a new result. Its proof retains the common normal-completion mass and proper terminal probability, not a finite-mean-lifetime assumption.

## 2. Actual one-vertex attachments and both source projections

Fix a legal nonbridge query \(e=uv\) in its actual remaining component \(C\). Select a connected retained graph \(B\) containing \(e\), with a finite collection of genuine connected attachments \(H_z\), each intersecting \(B\) exactly at its root \(z\). Distinct exclusive interiors are disjoint and have no edges between them. Several pieces at the same root must first be merged into one \(H_z\). Their edge sets and \(B\)'s partition the actual component; no extra edges are deleted to manufacture the decomposition. The pieces and \(B\) can be infinite in the later fixed-prefix application.

The targets may be anywhere in \(C\); they need not be retained in \(B\). Let \(\varpi(x)\) be \(x\) when \(x\in B\) and otherwise its attachment root. An internal nonbridge of \(C\) is a nonbridge of \(B\), since attachments give no path between distinct core vertices. Put \(D_B=B-e\).

For each actual component-local source \(S_j=S_{j,k}\cap C\), define
\[
S_{j,z}=S_j\cap(H_z\setminus\{z\}),\quad
\epsilon_{j,z}=|S_{j,z}|\pmod2,\quad
A_{j,z}=S_{j,z}\triangle\epsilon_{j,z}\{z\},
\]
\[
q_{j,z}=g_{H_z}(A_{j,z})>0,\quad
\alpha_j=\prod_zq_{j,z},\quad
S_j^B=(S_j\cap B)\triangle\{z:\epsilon_{j,z}=1\}.
\tag{RM3}
\]
Source membership at an attachment root is counted once in \(S_j\cap B\). The parity correction transfers the exclusive-interior parity, not a duplicate root source. Each \(A_{j,z}\) and \(S_j^B\) is even and feasible.

The zero-field one-vertex spin factorization gives, separately for each colour,
\[
g_C(S_j)=\alpha_jg_B(S_j^B),\qquad
g_{C-e}(S_j\triangle F)=\alpha_jg_{D_B}(S_j^B\triangle F)
\quad(F\subset B\text{ even}).
\tag{RM4}
\]
For completeness, conditional on the root spin,
\(E_{H_z}(\sigma_{S_{j,z}}\mid\sigma_z)=q_{j,z}\sigma_z^{\epsilon_{j,z}}\).
Multiplying over the attachments proves RM4. This is RB9–11/AD's established projection mechanism, applied to both actual colours; neither attachment is required to be source free.

Define the actual routed insertion for a single physical target by
\[
R_{j,x}=
\begin{cases}
1,&x\in B,\\
g_{H_z}(A_{j,z}\triangle x\triangle z)/q_{j,z},
  &x\in H_z\setminus\{z\}.
\end{cases}
\tag{RM5}
\]
These factors are positive. If \(\bar x=\varpi(x)\ne\bar y=\varpi(y)\), set \(R_{j,xy}=R_{j,x}R_{j,y}\). The same conditioning gives
\[
g_{C-e}(S_j\triangle xy\triangle F)
=\alpha_jR_{j,xy}
 g_{D_B}(S_j^B\triangle\bar x\triangle\bar y\triangle F),
\quad F\in\{\varnothing,uv\}.
\tag{RM6}
\]
The corresponding identity without deletion also holds. This is exactly the source-aware RB14 factor; it is not the vacuum factor \(G_{H_z}(z,x)\) unless the branch source permits that equality.

If \(\bar x=\bar y\), both target insertions lie in one fibre. Their combined insertion changes only that attachment factor, leaving the core boundary unchanged. Thus the original and target-shifted query kernels coincide separately for each colour, and \(h_1^2=h_2^2=0\). This includes a target at the attachment root and repeated targets. It is the existing off-route cancellation, not a use of RM6 with an incorrectly factored two-target branch response.

## 3. Equal core sources with physical targets outside the core

The routed matching certificate is
\[
S_1^B=S_2^B.
\tag{RM7}
\]
The equality need not hold in \(C\). When \(\bar x\ne\bar y\), RM4 cancels \(\alpha_j\) from the original parity vectors, and RM6 cancels \(\alpha_jR_{j,xy}\) from the shifted parity vectors. Therefore
\[
p_1=p_2,\qquad q_1=q_2,\qquad h_1^2=h_2^2,\qquad
\frac{r_1}{r_2}=\frac{R_{1,xy}}{R_{2,xy}}.
\tag{RM8}
\]
The responses generally differ. HG20a retains both targets on the query side and therefore has all \(R_{j,x}=1\); RM8 explicitly addresses the missing routed-target factors. If both targets are retained, this reduces to the already covered constant-relative-moment situation and is not claimed as a new algebraic theorem.

On RA's actual retained nodes, the original flags imply
\[
r_1<cM b_0,\qquad G_C(x,y)\ge\rho b_0.
\]
GKS on the actual \(C\) gives \(r_2\ge G_C(x,y)\), for every feasible second source. Hence
\[
\frac{r_1}{r_2}\le\frac{cM}{\rho}\le\frac{3M}{\rho},\qquad
\sqrt{r_1/b_0}\,h_1^2
\le\sqrt{3M/\rho}\sqrt{r_2/b_0}\,h_2^2.
\tag{RM9}
\]
This uses pre-answer flags only. No bound is asserted on either child response, so the last answer causing a likelihood or retention exit remains included. There is no replacement of \(b_0\) by a routed or truncated prior.

Let \(I_{\mathrm{route}}\) be any predictable yes/no selection of a certificate RM3–7, with zero cost on equal target projections. Selection uses the actual reached marked prefix, before the next answer. Counting the existence of several decompositions never multiplies a query. From RM2,
\[
E_P\sum_{k<\sigma}
 I_{\mathrm{route},k}\sqrt{r_{1,k}/b_0}\,h_{1,k}^2
\le 2\sqrt{3M/\rho}\,l.
\tag{RM10}
\]
Here \(\sigma\) is the same RA first-exit stop, with its original macro, likelihood, retention and prospective-clock flags. In original generating coordinates the left side is exactly
\[
\frac1V E_\mu\sum_{x,y}w_xw_y\sqrt{b_0}
 \sum_{k<\sigma(x,y)}
 I_{\mathrm{route},k}\sqrt{r_{1,k}}\,h_{1,k}^2.
\tag{RM11}
\]
The original Gaussian and target-specific stopping mask remain inside this expression.

This sector can be joined to previously paid certificates using a maximum coefficient, not another complete second-colour budget for each certificate. For example, DRC's existing RA union of HG/EA/BT and TC has coefficient \(K^\star=\max(4t^{-3},3M)\) against the same second-colour summand. On RA's choice \(\rho=1/2,\ M\ge1\),
\(\sqrt{3M/\rho}=\sqrt{6M}\le3M\).
Thus adding \(I_{\mathrm{route}}\) leaves that coefficient unchanged. Every complement lower account obtained by subtracting the once-counted \(2K^\star l\) still holds for the smaller complement, with its same original H-family qualification. This is a new permitted geometric exclusion from that remaining sector, not its exhaustion.

## 4. A target-leaf certificate paid without RA cutoffs

There is a simple sharper class. At the actual query prefix let \(q\) be a leaf of \(C\), attached by a surviving edge \(qa\) of coupling \(J\). Put \(B=C\setminus\{q\}\), retain \(a\), and let \(e=uv\) be a nonbridge in \(B\). Take physical targets \((q,y)\) with \(y\in B\setminus\{a\}\). Suppose, for some even feasible core source \(A\) containing \(a\),
\[
S_1=A,\qquad S_2=(A\setminus\{a\})\cup\{q\}.
\tag{RM12}
\]
Sources in other components may differ and cancel locally. More generally RM12 means that in this component the source at \(a\) is moved from colour one to the leaf in colour two, and all other component sources agree.

The two core projections equal \(A\). In colour one the leaf branch has no exclusive source, so \(R_{1,q}=t\). In colour two its normalized even branch source is \(\{q,a\}\), so \(q_{2,a}=t\) and \(R_{2,q}=1/t\). The other target lies in \(B\). Thus, exactly,
\[
p_1=p_2,\quad q_1=q_2,\quad r_1=t^2r_2,\quad
\sqrt{r_1/b_0}\,h_1^2=t\sqrt{r_2/b_0}\,h_2^2.
\tag{RM13}
\]

For any predictable selection \(I_{\mathrm{leaf}}\) of this oriented certificate on the original process and any common \(\sigma\le T\), with no likelihood, source, retention, detour or clock cutoff,
\[
\boxed{
E_P\sum_{k<\sigma}I_{\mathrm{leaf},k}
 \sqrt{r_{1,k}/b_0}\,h_{1,k}^2\le2t\,l\le2t\delta .
}
\tag{RM14}
\]
It is an unnormalized subaccount of the same original \(P\). Swapping the two colours changes the factor to \(t^{-1}\), still a finite fixed-\(t\) coefficient, but that swapped sector is not silently included in RM14's \(2t\) bound.

This pays actual first-colour affinity, not its linear-\(r_1\) KL without another comparison and not the unsigned PV amplitude. The square-root response is the exact quantity in the AF/RA lower chain.

## 5. Exact 24-query cubic realization

Fix the following distinct physical marks and query vertices:
\[
a=(0,0,0),\quad q=(1,0,0),\quad b=(1,1,0),\quad
u=(-1,0,0),\quad v=(-1,1,0).
\tag{RM15}
\]
The original generating ordered pair is \((a,b)\); the target ordered pair is \((q,v)\). The final next query will be \(e=uv\).

Use the simple fourteen-edge cycle with vertices, in order,
\[
\begin{array}{c|rrrrrrr}
i&0&1&2&3&4&5&6\\
\hline
\ell_i&
(1,1,0)&(2,1,0)&(2,0,0)&(2,-1,0)&(1,-1,0)&(1,-1,1)&(1,0,1)
\end{array}
\]
\[
\begin{array}{c|rrrrrrrr}
i&7&8&9&10&11&12&13&14\\
\hline
\ell_i&
(2,0,1)&(3,0,1)&(3,0,0)&(3,0,-1)&(2,0,-1)&(1,0,-1)&(1,1,-1)&b
\end{array}
\]
Here \(\ell_0=\ell_{14}=b\); all other listed cycle vertices are distinct and none is \(a,q,u,v\). Consecutive coordinates differ by one lattice unit.

Prescribe this finite query/answer sequence:

1. Traverse every cycle edge \(\ell_i\ell_{i+1}\), \(i=0,\ldots,13\), with answer \((1,1)\).
2. During that traversal, immediately before departing each of \(\ell_2,\ell_4,\ell_6,\ell_{12}\), first query its edge to \(q\) with answer \((0,0)\).
3. After the cycle returns to \(b\), query \(bq\) with answer \((0,1)\).
4. Traverse \(b\to p_1\to p_2\to p_3\to a\), where \(p_1=(1,2,0),p_2=(0,2,0),p_3=(0,1,0)\), with answer \((1,1)\) on each of its four edges.
5. Query \(au\) with answer \((1,1)\). Do not yet answer \(uv\).

There are exactly \(14+4+1+4+1=24\) answered distinct edges. The deleted set \(F\) is precisely the fourteen cycle edges, the five edges from \(q\) to \(b,\ell_2,\ell_4,\ell_6,\ell_{12}\), the four displayed \(b\)-to-\(a\) path edges, and \(au\). No other edge has been queried. In particular \(qa\) survives, and these are all six neighbors of \(q\); it is now a true leaf.

Choose one deterministic ambient vertex well-order before sampling. Put \(u\) before every other displayed vertex. Put all \(\ell_1,\ldots,\ell_{13},p_1,p_2,p_3\) before \(b\), and put \(b\prec a\prec q\). Order other vertices arbitrarily to extend this finite prescription to an ambient well-order. Only charged vertices participate, so earlier uncharged vertices have no effect.

At \(b\) prescribe the incident order \(b\ell_1\), then \(bq\), then \(bp_1\), before all other incident edges. At each intermediate cycle vertex, put its \(q\)-edge first if it is one of the four specified vertices, then its forward cycle edge, before other edges. The incoming edge is already queried when that vertex is reached. At \(p_i\) put the forward path edge first among edges not already queried. At \(a\) put \(au\) first, and at \(u\) put \(uv\) first. These are mutually consistent separate per-vertex lists. The incoming closing cycle edge at \(b\) is queried from \(\ell_{13}\), so it does not obstruct \(b\)'s later list.

The source evolution proves selection by this fixed policy:

- Initially \((S_1,S_2)=(\{a,b\},\varnothing)\), so \(b\) is the first charged vertex.
- During the cycle, at a moving vertex \(\ell_i\ne b\), the sources are \((\{a,\ell_i\},\{b,\ell_i\})\). The common moving charge precedes \(b,a\). A \((0,0)\) side query leaves these sources unchanged; the next \((1,1)\) edge moves both charges forward.
- Closing the cycle restores \((\{a,b\},\varnothing)\). At \(bq:(0,1)\) they become \((\{a,b\},\{b,q\})\). Thus \(b\) is still the first charged vertex.
- After \(bp_1:(1,1)\), and at each moving \(p_i\), the sources are \((\{a,p_i\},\{q,p_i\})\). Each \(p_i\) precedes \(a,q\).
- Arrival at \(a\) makes the sources \((\varnothing,\{a,q\})\). Since \(a\prec q\), the next query is \(au\).
- After \(au:(1,1)\), the sources are exactly \((\{a,u\},\{q,u\})\). Now \(u\) is first, and its next edge is \(uv\).

At no stage are both sources empty. All earlier queries are therefore followed by an available source, and ordinary extinction has not occurred.

The target pair stays connected throughout in the deterministic remaining graph: the unqueried path
\[
q-a-(0,0,1)-(-1,0,1)-(-1,1,1)-v
\tag{RM16}
\]
uses none of the 24 deleted edges. Therefore the common pre-separation stop \(T\) has not occurred. Also \(uv\) is a genuine nonbridge at the final prefix, because the unqueried alternate path
\(u-(-1,0,1)-(-1,1,1)-v\) remains.
The path
\[
a-(0,0,1)-(-1,0,1)-u
\tag{RM17}
\]
is an unqueried \(a\)-to-\(u\) path avoiding \(v\). It ensures final first-source feasibility; adjoining \(qa\) ensures final second-source feasibility. These graph paths are not assumed occupied by the original sampled currents merely because they remain unread.

The queried component \(C\) contains \(q,a,u,v\). With \(B=C\setminus\{q\}\), the one-edge attachment \(qa\) realizes RM12 with \(A=\{a,u\}\). The core remains connected because deleting a leaf cannot disconnect the remaining component.

The finite prefix has positive probability in every sufficiently large free box and in the actual fixed-source critical law. One explicit current-cylinder witness puts count one in the first current on every prescribed first-odd queried edge and on RM17, and count one in the second on every prescribed second-odd queried edge and on \(qa\) followed by RM17. Their full boundaries are \(ab\) and empty. Fix all other counts incident to the finite union of these paths to zero; leave exterior vacuum completions free. The first current has 22 prescribed units and the second 24. The union has 22 vertices. With \(F_0\) its incident edge set, \(|F_0|\le132\), the finite-box event probability is
\[
J^{46}\frac{\mathbf Z_0(G-F_0)^2}{\mathbf Z_{ab}(G)\mathbf Z_0(G)}
\ge J^{46}e^{-2J|F_0|}\ge J^{46}e^{-264J}>0.
\tag{RM18}
\]
This lower bound follows from \(\mathbf Z_{ab}\le\mathbf Z_0\) and the bounded spin edge-removal tilt, as in PV's finite-energy witness. It passes through a finite integer-cylinder limit. This cylinder fixes more future counts than the prefix, which is harmless for proving that the prefix itself has positive probability; those future counts are not revealed by the policy.

The four original Gaussian marks \(a,b,q,v\) are distinct and have positive prior mass at every fixed real width. They are fixed lattice distances apart, so this does not prove RA's macroscopic separation or retention \(\kappa\ge1/2\) uniformly as \(R\) grows. RM14 is unconditional on those flags and is the applicable nonempty-sector payment.

## 6. Strict local information and exclusion from BT2

Let \(D_B=B-uv\) at the final prefix. Denote \(G_{D_B}(a,u)=A_0\), \(G_{D_B}(a,v)=B_0\), and \(G_{D_B}(u,v)=\gamma\). All are positive. The two original kernels and the two target-shifted kernels are respectively
\[
p_1=p_2=\frac{tB_0}{A_0+tB_0},\qquad
q_1=q_2=\frac{t}{\gamma+t}.
\tag{RM19}
\]
Their difference has the sign of \(A_0-B_0\gamma\). It is strictly positive. Ordinary allocation with total boundary \(au\) gives
\[
G_{D_B}(a,v)G_{D_B}(u,v)
=G_{D_B}(a,u)\,
 P_{D_B}^{au,0}(a\leftrightarrow v).
\]
Under that auxiliary sourced pair, prescribing the three-edge path RM17 in the first current, zero second counts on its incident edges and zero other incident counts isolates its four-vertex root component away from \(v\). Exterior vacuum completions give positive probability, by the same finite cylinder/edge-removal argument. Thus \(P(a\not\leftrightarrow v)>0\) and \(A_0-B_0\gamma>0\), also at the fixed critical prefix. Hence \(h_1^2=h_2^2>0\): the new leaf payment is not solely a zero-information case.

It is not covered by BT2, even as an unlabelled algebraic certificate. Let \(x_2=(a_2,tb_2)^T\) and \(x'_2=(a'_2,tb'_2)^T\) be BT's two strictly positive second-colour moment vectors on \(C-e\). The leaf factorization gives
\[
x_1=t^{-1}x_2,\qquad x'_1=t\,x'_2.
\tag{RM20}
\]
If BT2 held with \(A,B\ge0,A+B>0\), the same matrix
\(L=\left(\begin{smallmatrix}A&B/t\\tB&A\end{smallmatrix}\right)\)
would map both vectors accordingly. For \(B=0\), a scalar matrix cannot have both positive eigenvalues \(t^{-1}\) and \(t\) on nonzero vectors. For \(B>0\), similarity by \(\operatorname{diag}(1,t)\) gives the symmetric matrix with diagonal \(A\) and off-diagonal \(B\). Its eigenvectors of eigenvalues \(A+B,A-B\) have respectively equal and opposite signs. Thus there is only one eigenvalue admitting a strictly positive eigenvector. The two equations in RM20 would require distinct such eigenvalues because \(0<t<1\). Contradiction. No invertibility assumption, generic ratio or numerical calibration is used.

It also lacks HG's whole-component source equality and its stated one-vertex query-and-target-side equality. Any connected retained side containing \(u,v,q\) must contain \(a\), since \(q\) is a leaf attached at \(a\); both differing source labels \(a,q\) remain on that side. Its projected source difference is still \(\{a,q\}\), including if \(a\) or \(q\) is the shared root, by the parity projection rule. It cannot become empty. The old endpoint-complement and target-complement equalities are likewise not obtained on such a side: \(\{a,q\}\) is neither \(\{u,v\}\) nor \(\{q,v\}\). This checks the specified certificate classes, not every possible theorem about this prefix.

The new calculation permits target erasure while retaining physical target weights and then compares the two routed responses. It is therefore a geometric extension of the actual affinity payment; it is not a new proof of HG's chain, RB's factorization or BT's positive-mixture lemma.

## 7. Fixed-prefix critical passage, masks and the remaining task

All local factorizations are first finite identities. At a fixed actual critical prefix, only finitely many edges have been deleted. KS gives the free correlation limits and positive feasible finite-source normalizers. For a selected finite collection of genuine one-vertex pieces, their interface persists under restriction to containing free boxes. Every required finite even source has finitely many connecting paths that are eventually contained. The conditional spin-flip factorization therefore passes with positive limiting branch denominators. Pieces may be infinite, but their number is finite at each certificate; no maximal infinite block tree is required.

The physical targets are always the original \(x,y\), even when their algebraic projections lie in \(B\). Their weights remain \(w_xw_yG_G(x,y)/V\). Formula RM11 makes this explicit. At each fixed prefix the routed factors are finite; no uniform lower bound on branch source normalizers is assumed.

Define certificates directly in the actual critical countable prefix space. A deterministic selection rule or a once-counted existence predicate on that countable space is measurable. No discontinuous certificate indicator is passed through changing finite-box distributions. The finite local identities hold on each such actual prefix; proper HG's chain and nonnegative Tonelli then prove the original-law budgets at each full fixed real Gaussian width. No finite expected number of queries or exchange between growing \(R\) and outer volume is used.

In RM10, all RA flags and their first-exit priority are inherited unchanged. In RM14, \(\sigma\) may simply be the full common \(T\); its separating answer remains unobserved, while the last allowed nonseparating answer is counted even if it triggers an earlier chosen flag. The explicit prefix was proved before \(T\); membership in a particular stronger RA stop is not asserted.

The no-cutoff leaf subaccount is a genuine \(O(l)\) payment of a nonempty actual critical sector. The general routed-matching account gives a further retained sector without a new source threshold. Neither supplies a lower frequency for these certificates on the same-H macroscopic branch. Their complements, including core-mismatched or more general multi-port source differences, remain unpaid. No unsigned-amplitude bound or all-real-scale non-Gaussian conclusion follows.

## 8. Attribution and execution

HG owns the proper second-colour law, complete affinity chain and original source-matching payment. AD/RB owns the one-vertex source projection and target-routing factors. CP already organizes multiple target-retaining attachments along the actual history; the case with both targets retained and equal projected sources is already a constant-relative-moment special case of BT2. Those facts are not new claims here.

The new author derivation is the routed-target comparison RM8–14, together with the exact actual critical prefix, positive local information and BT2 exclusion in RM15–20. Root requested a signed-response continuation after the independent PV review and, after receiving these formulas, requested complete fixed-order and source-scope checks. Root supplied no equation or proof step. The PV review remains separate and does not review this successor.

Fresh reading in this continuation includes all 534 LF of HG and the complete HG-specific review plus final scope at LF180–265 of its combined review; RB LF76–145; CP LF90–145; BT LF13–90 and targeted surrounding-scope searches; RA LF1–72 and170–227. Earlier complete personal readings and precise retained scopes for N/NS/RA/KS/RB/CP/BT are recorded separately in the companion ledger. The latest UG/DG update was read only through the full 108-LF B30 memo; its no-prospective-guard weighted KL accounts are not denied or silently adopted as new premises here.

No mathematical program, enumeration, simulation, symbolic computation or old checker was run. All coordinate adjacency, source parity, query order, path and constant calculations above were checked analytically. File identities and tree matches are metadata operations only. This author candidate requires a separate complete nonauthor review before adoption. The original conformal scaling-limit problem remains open.
