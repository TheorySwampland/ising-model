# Exact root bias of the original endpoint-mixture component law

Unit Ising 3.3.2. Batch143, 2026-10-13 UTC. RRT1--9 and their stated consequences received complete independent nonauthor PASS with zero required corrections; root actually read and accepted that report at2026-10-13 10:45:16 UTC. The original non-Gaussian conformal-limit target remains OPEN.

## 1. Finite source cancellation and the connected internal weight

On a finite free zero-field graph H with positive finite edge couplings J_e, write omega_H(n)=product_e J_e^(n_e)/n_e!, z_H^A=sum_(partial n=A) omega_H(n), and G_H(u,v)=z_H^(u triangle v)/z_H^empty. Fix a physical root o and chi_H(o)=sum_v G_H(o,v). The probability Q_H,o first chooses v with weight G_H(o,v)/chi_H(o), then independent currents with sources empty and o triangle v. C_o is the full positive-count union component, including an isolated root and the repeated-source case v=o.

For a nonempty connected induced vertex set S, define
\[
 A_S(u,v)=
 \sum_{\substack{\partial n_1=\varnothing,\ \partial n_2=u\triangle v\\
       \{n_1+n_2>0\}\ {\rm spans\ and\ connects}\ S}}
       \omega_S(n_1)\omega_S(n_2),\qquad
 r_S(u)=\sum_{v\in S}A_S(u,v).
 \tag{RRT1}
\]
Connectivity for a singleton includes the empty edge set. Every A_S(u,v) is finite, symmetric in u,v, and A_S(u,u) is the same positive number for all u in S. Positivity follows by putting count2 on a spanning tree in a vacuum current. In particular r_S(u)>0. This connected internal source partition is not the ordinary Ising susceptibility row.

For o in S and D=V(H)\S, cancellation of the endpoint normalizer gives
\[
 Q_{H,o}(C_o=S)
 =\frac{(z_{H[D]}^\varnothing)^2}
        {\chi_H(o)(z_H^\varnothing)^2}\ r_S(o).
 \tag{RRT2}
\]
Indeed the product law times G_H(o,v) has denominator (z_H^empty)^2 and sources (empty,o triangle v). The event C_o=S sets every cut count in both colors to zero; parity then forces v in S. Both exterior source sets are empty. Summing exterior currents gives exactly (z_D^empty)^2, and the remaining internal sum is RRT1. This keeps the original cut, vacuum current and all positive even counts.

## 2. A total-current form and exact tree diagnostic

For fixed total current m on connected S, regard its m_e parallel copies of edge e as distinguishable. Choosing color1 has one independent bit per copy. The vertex parity map has rank |S|-1 over F_2 because the positive support connects S. Each admissible color1 parity, in particular the empty parity, has exactly 2^(sum_e m_e-|S|+1) preimages. Combining this number with the factorial coefficient for each edge proves
\[
 A_S(u,v)=2^{-(|S|-1)}
 \sum_{\substack{\partial m=u\triangle v\\
                 \{m>0\}\ {\rm spans\ and\ connects}\ S}}
       \prod_{e\in E(S)}\frac{(2J_e)^{m_e}}{m_e!}.
 \tag{RRT3}
\]
This is an analytic coloring identity, not a numerical or enumerative calculation. It also holds for the singleton, where the factor and empty product are1.

If the full induced S is a tree, every edge must have positive total count. Its parity is odd precisely on the unique u--v path and even elsewhere. Summing these independent edge factors, sinh(2J_e) on the path and cosh(2J_e)-1 elsewhere, gives
\[
 A_S(u,u)=\prod_{e\in E(S)}\sinh^2 J_e,\qquad
 \frac{A_S(u,v)}{A_S(u,u)}
   =\prod_{e\in{\rm path}(u,v)}\coth J_e .
 \tag{RRT4}
\]
These formulas concern the full induced tree, not a chosen spanning tree inside a graph with extra edges.

For a homogeneous three-vertex path, put c=coth(beta)>1. Dividing by the common diagonal A gives r(endpoint)/A=1+c+c^2, whereas r(middle)/A=1+2c. Thus root weights differ even on a genuine induced lattice path. On an induced straight path with2L edges, the endpoint/middle ratio is
\[
 \frac{\sum_{j=0}^{2L}c^j}{1+2\sum_{j=1}^{L}c^j},
\]
which is asymptotic to c^L/2 at fixed beta as L grows. This rules out a uniform bound on that root-weight ratio over all such finite induced sets. It is not a counterexample to a separate annealed bound on kappa_S.

## 3. Fixed-subcritical original infinite-volume law

Now use exactly the homogeneous nearest-neighbour free model on Z^3 with0<beta<beta_c. Let chi=sum_y g_beta(y)<infinity and Q=chi^(-1)sum_y g_beta(y)P_beta^(empty,0 triangle y), as in OC/DPB/GBN. Its complete root component is finite almost surely by the retained fixed-subcritical contract.

For a fixed finite connected S, let E_cut(S) be the genuine nearest-neighbour cut. In the actual two-vacuum current law define
\[
 \alpha(S)=
 \frac{P_\beta^{\varnothing,\varnothing}
       \{n_{1,e}=n_{2,e}=0\text{ for every }e\in E_{\rm cut}(S)\}}
      {(z_S^\varnothing)^2}.
 \tag{RRT5}
\]
The use of a two-vacuum probability here defines a deterministic partition factor; Q itself is unchanged. In finite containing boxes the numerator equals (z_S^empty z_D^empty/z_H^empty)^2. At this fixed S the actual local-current passage therefore gives alpha(S)=lim_H(z_D^empty/z_H^empty)^2. The partition ratio also lies between exp(-sum_cut J_e)/z_S^empty and1/z_S^empty: the ratio z_H/(z_S z_D) is the expectation of exp(sum_cut J_e sigma_p sigma_a) under the product of the two free spin systems, bounded above by exp(sum_cut J_e) and below by Jensen's inequality and their zero means. Hence alpha is strictly positive. It is invariant under lattice translation.

The already retained fixed-beta complete-component and original endpoint-mixture passage (OC12--13 and its stated EFNR contract) passes RRT2 to
\[
 \boxed{\quad Q(C_0=S)=\frac{\alpha(S)r_S(0)}{\chi}
       \quad (0\in S,\ S\ {\rm finite\ connected}).\quad}
 \tag{RRT6}
\]
No uniform estimate over growing S or beta approaching beta_c is used. The source sum is the same original chi-normalized sum. In particular it is not a Gaussian-endpoint mixture, IIC law, FK law or a new tilt.

## 4. What rerooting actually preserves

Let Q^unif be the law of S-p when S has the component law Q and, conditionally on S, p is uniform in S. All finite sets below contain0. Summing over the finitely many possible old roots in a given translated set T and using translation invariance of alpha gives
\[
 \frac{dQ^{\rm unif}}{dQ}(T)
   =\frac{\sum_{u\in T}r_T(u)}{|T|\,r_T(0)}.
 \tag{RRT7}
\]
This density has expectation1 by the construction. It is not identically1: the three-vertex path in Section2 has positive Q mass by RRT6 and unequal root weights. Thus uniform rerooting does not preserve the actual component law.

There is an exact preserving kernel. Put R_S=sum_u r_S(u), choose p in S with probability r_S(p)/R_S, and translate S to S-p. Its detailed balance relation is
\[
 Q(S)\frac{r_S(p)}{R_S}
 =Q(S-p)\frac{r_{S-p}(-p)}{R_{S-p}}
 =\frac{\alpha(S)r_S(0)r_S(p)}{\chi R_S}.
 \tag{RRT8}
\]
A finite nonempty set has no nonzero translational period, so no extra multiplicity is hidden in identifying a move and its reverse. This proves stationarity on the component-set law. It is not a prescribed coupling or stationarity assertion for the full colored current records and endpoint marks.

For any nonnegative translation-covariant transport f(S,u,v), the same reindexing and Tonelli give
\[
 E_Q\sum_{v\in S}\frac{r_S(v)}{r_S(0)}f(S,0,v)
 =E_Q\sum_{u\in S}f(S,u,0),
 \tag{RRT9}
\]
with equality in [0,infinity]. No finite expectation or unjustified removal of a root weight is needed.

## 5. The remaining susceptibility obstruction is explicit

Write a_S(p)=sum_(v in S)G_S(p,v) and kappa_S=max_p a_S(p), with the genuine induced free covariance. The already paid OC8 occupation identity and induced-graph GKS give
\[
 E_Q a_S(0)\le\sum_v g_beta(v)Q(v\in S)
 =\sum_v g_beta(v)^2=B.
\]
Stationarity RRT8 equivalently yields E_Q[sum_p r_S(p)a_S(p)/R_S]<=B. It does not replace that source-weighted mean by kappa_S. For instance, writing theta_S=(sum_p r_S(p)a_S(p))/(R_S kappa_S), the exact conclusion is E_Q(theta_S kappa_S)<=B, with0<theta_S<=1. No useful uniform lower bound or original-Q lower-tail control of theta_S has been proved here. The long-path root-weight diagnostic alone does not prove that such an annealed estimate is impossible.

The candidate supplies the exact original-law change-of-root factor and a reversible component kernel. It pays no needed joint lower estimate for G_S, true-complement Gaussian potential and completed cut cost; no magnetic contradiction, Binder floor, pure-power field limit or conformal statement follows.

## 6. Source depth and formation record

Root derived the finite connected-source sum, its total-count form, the tree factors and the component rerooting identities. /root/forest_response_frontier supplied complete forming scrutiny of the frozen122-LF main and90-LF companion; root actually accepted that whole forming report at2026-10-13 10:00:21 UTC, with zero required changes and zero independent votes. /root/cfr137_focused_review independently reviewed both complete objects during2026-10-13 10:07:31--10:35:30 UTC; root actually read and accepted the full report at2026-10-13 10:45:16 UTC. Main RRT PASS and conditional ARM PASS are distinct scopes, not two RRT votes. The [complete review reader](review-original-component-root-bias-and-rerooting.md) and [source records](../input/batch143-source-records.json) preserve the actual messages and receptions. Root's old complete OC read and fresh OC75--250 read retain the fixed-beta passage and occupation identities; the independent reviewer reused actual OC88--229 and GT1--120 readings. No new whole EFNR primary/ancestor audit is claimed.

For overlap orientation only, root freshly read lines1--105 of three own files atcommit6d2daf3a975aa96cfd455549b91d57b489534825: work/review-root-source-palm.md blobb08e72118b73d627b3e013a62426ad04891300c4; work/original-component-mass-spectral-mixture.md bloba555917e380c13b7fb9cffe40219809ac2b0b44b; work/source-averaged-component-deletion-loss.md blob027d0788db1f93ab6521018840646a2b10378eaa. The earlier marked-source balance, Gaussian two-endpoint mixture and component factorization retain their credits and different laws. These bounded navigation reads are not whole-proof adoptions or an exhaustive priority search.

No mathematical program, graph/current enumeration, numerical probe, simulation, CAS, formal checker or received helper was used. All derivations above are analytic. Text/JSON/native Git operations only. All other units remain equal and read-only; original target OPEN.
