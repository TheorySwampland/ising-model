# Collective clock response at articulations and the cost of cyclic cores

**Unit:** Ising 3.3.9. **Batch:** 09. **Author:** multi_terminal. **Date:** 2026-10-09 UTC. Read-only peer checkpoint: 96ba7624f113684ccb593facf70e3261f019304d. The [complete problem](../input/problem.md) remains open. This manuscript requires its designated nonauthor review before adoption.

There are two results. First, source-bearing ferromagnetic branches attached at single vertices have an exact reduction to a core with nonlinear magnetic fields. The negative pinned third cumulants give a nonnegative correction to the core's actual fourth clock derivative. This works for arbitrarily many branches, and every branch and the core may contain arbitrary internal cycles. It yields a finite lower certificate involving only branch two-point responses and a core two-point response change. Its original-scale upper budget is also proved: the part paid only by the cubic pinned-GHS lower bound still vanishes. A further positive pinned-response input is isolated explicitly.

Second, every finite deletion-only cactus subgraph of the original lattice has a uniform exponential two-point bound with rate \(\rho=\tanh(2\beta_c)<1\). The number and lengths of its cycles and the outer volume are unrestricted. Consequently its original-normalized variance and fourth deficit vanish as \(O(\chi_{\lceil N\rceil}^{-1})\) and \(O(\chi_{\lceil N\rceil}^{-2})\). A further extension allows an arbitrary bounded cycle rank in each biconnected block, even when the connected component has arbitrarily many cycles. Thus a large total cycle count assembled through articulation vertices does not resolve the original source-scale problem.

## 1. Finite convention and adopted inputs

All graphs are finite free pair Ising graphs at zero field, with finite nonnegative pair couplings, unless a pin is explicitly displayed. Internal cycles, coincident attachment roots, and disconnected cores are allowed. Sources are nonnegative. Write
\[
 M_w=\sum_xw_x\sigma_x,\quad
 V_H(w)=E_HM_w^2,\quad
 D_H(w)=-\kappa_{4,H}(M_w)=3V_H(w)^2-E_HM_w^4,
\]
\[
 F_{H,w}(x)=E_H(\sigma_xM_w),\qquad
 {\cal R}_e(H,w)=\partial_{J_e}D_H(w).
\]
The magnetic variable \(h\) is the coefficient in \(e^{hM_w}\), without an extra inverse-temperature factor.

The finite fourth-order interface is FT1 of [fourth-order-transfer.md](fourth-order-transfer.md), with its attribution to Defect's finite four-state clock proof. In this scope \(D\ge0\), and \({\cal R}_e\ge0\). Ordinary GKS gives nonnegative covariances of spin products and hence nondecreasing two-point responses for nonnegative sources. The general finite-pair GHS input at nonnegative site fields, including repeated source labels, is the established interface in Section 1 of [multi-terminal.md](multi-terminal.md). Its classical primary pointer there is Lebowitz, *GHS and other Inequalities*, CMP 35 (1974), (1.8), DOI [10.1007/BF01646608](https://doi.org/10.1007/BF01646608). This manuscript reuses that adopted input; it does not claim a fresh audit of the original GHS proof.

In particular, for a free zero-field branch and a vertex \(u\),
\[
 D_{B,u}:=-\kappa_{4,B}(M_B,M_B,M_B,\sigma_u)
 \ge2F_{B,M_B}(u)^3.
\]
The precise pin calculation is reproduced where it enters below. No sign of a zero-field mixed sixth cumulant or of a pinned fourth cumulant is assumed.

## 2. Exact source reduction at single attachment vertices

Let \(\Gamma\) be a finite core. For each \(j\), let \(B_j\) be a finite branch sharing exactly one vertex \(r_j\) with \(\Gamma\), with no other core vertex in \(B_j\). Distinct branches are disjoint outside their roots, and there are no unlisted edges between them. The graph \(H\) is their union with \(\Gamma\). A branch may have any internal graph. Several branches may have the same root.

Assign each physical root source weight to the core exactly once. Write
\[
 M_H=\sum_{i\in\Gamma}w_i\sigma_i+\sum_jM_j,
 \qquad M_j=\sum_{x\in B_j\setminus\{r_j\}}w_x\sigma_x.
\]
The source may vanish on any branch. Under the free branch law conditioned on \(\sigma_{r_j}=+1\), define
\[
 \psi_j(h)=\log E_j^+e^{hM_j},\qquad
 A_j(h)=\frac{\psi_j(h)+\psi_j(-h)}2,\qquad
 B_j(h)=\frac{\psi_j(h)-\psi_j(-h)}2.
\]
Logs are analytic on a neighborhood of zero and are real and defined for every real \(h\). The notation \(B_j(h)\) for the odd function is distinct from the branch graph \(B_j\).

At zero source field each branch partition, conditional on its root spin, is independent of the root's sign by spin flip. The marginal on \(\Gamma\) is therefore exactly its free zero-field Ising law. Conditional on all core spins, the branches are independent, and their generating functions are \(e^{\psi_j(\sigma_{r_j}h)}\). Consequently the actual generating function is
\[
 \boxed{
 L_H(h)=\exp\!\left\{\sum_jA_j(h)\right\}
 E_\Gamma\exp\!\left\{
 \sum_{i\in\Gamma}\sigma_i
 \left[h w_i+\sum_{j:r_j=i}B_j(h)\right]\right\}.}
 \tag{CCR1}
\]
This is exact for every real \(h\), and locally analytically at zero. It keeps all branch partition factors and all internal cycles.

For another description of the real field, let \(m_{j,r_j}(h)\) be the root magnetization in the actual freely rooted branch tilted by \(e^{hM_j}\). Spin flip gives
\[
 B_j(h)=\operatorname{arctanh}m_{j,r_j}(h),\qquad
 A_j(h)=\log L_j(h)+\tfrac12\log(1-m_{j,r_j}(h)^2).
\]
Finite couplings give \(|m_{j,r_j}(h)|<1\). For \(h\ge0\), GKS gives \(m_{j,r_j}(h)\ge0\), so the effective core fields are nonnegative. These are the actual nonlinear fields. Replacing them by their linear part would change the fourth derivative.

Put
\[
 f_j=E_j^+M_j,\quad
 a_i=w_i+\sum_{j:r_j=i}f_j,\quad
 b_i=-\sum_{j:r_j=i}\kappa_{3,j}^+(M_j),
\]
\[
 C_2=\sum_j\kappa_{2,j}^+(M_j),\qquad
 C_4=\sum_j\kappa_{4,j}^+(M_j).
 \tag{CCR2}
\]
Here \(a_i\ge0\). Pinning one root to \(+1\) removes that spin and induces only the finite nonnegative fields \(J_{r_jx}\) on its neighbors. GHS applies to the remaining pair graph, including its arbitrary internal cycles. Source terms at the pinned root would be constants. Thus
\(b_i\ge0\), and \(C_2\ge0\). **No sign of \(C_4\) is needed or claimed.**

Expand the core field as
\[
 h w_i+\sum_{j:r_j=i}B_j(h)=h a_i-\frac{h^3}{6}b_i+O(h^5).
\]
The quadratic term of the core log MGF is one half its covariance quadratic form. Its cross term between \(ha\) and \(-h^3b/6\) is
\(-h^4\sum_i b_iF_{\Gamma,a}(i)/6\). Its fourth cumulant term is
\(-h^4D_\Gamma(a)/24\). The even branch factors in CCR1 contribute \(C_2h^2/2+C_4h^4/24\). Therefore
\[
 \boxed{
 V_H=V_\Gamma(a)+C_2,\qquad
 D_H=D_\Gamma(a)+4\sum_i b_iF_{\Gamma,a}(i)-C_4.}
 \tag{CCR3}
\]
The minus sign before \(C_4\) is essential. CCR3 does not on its own give the absolute lower bound \(D_H\ge D_\Gamma(a)+4\sum b_iF_i\).

## 3. Positive transmission of the actual clock derivative

Vary only core couplings, leaving all branch couplings and the physical source fixed. The quantities \(a,b,C_2,C_4\) are then fixed. For a core edge \(e\),
\[
 \boxed{
 \begin{aligned}
 {\cal R}_e(H,w)
 &= {\cal R}_e(\Gamma,a)
       +4\sum_i b_i\,
          \operatorname{Cov}_\Gamma(\sigma_iM_a,\sigma_{e_-}\sigma_{e_+})
 \ge {\cal R}_e(\Gamma,a),\\
 \Delta D_H
 &=\Delta D_\Gamma(a)+4\sum_i b_i\Delta F_{\Gamma,a}(i)
 \ge\Delta D_\Gamma(a),\\
 \Delta V_H&=\Delta V_\Gamma(a).
 \end{aligned}}
 \tag{CCR4}
\]
The finite differences compare any two coordinatewise ordered core coupling fields. Every displayed covariance and every \(\Delta F_i\) is nonnegative by GKS, since \(a\ge0\). The first term is the actual positive clock derivative of the isolated core with source \(a\), by the adopted FT interface. The second is a nonnegative, separately identified branch correction. There is no sign assumption on \(C_4\): it disappears under a core derivative or difference because it is fixed.

This allows any number of source-bearing one-vertex attachments. It does not treat branches meeting the core at two or more vertices, nor make two originally connected blocks independent. For an edge lying in a specified biconnected block of a larger finite graph, the components attached to that block at articulation vertices are precisely admissible branches, so CCR4 can be applied with that block as core.

### A bridge branch and an independent finite lower term

Suppose a branch consists of a free zero-field graph \(C_j\), with marked endpoint \(u_j\), joined to its core root \(r_j\) by one edge of transmission \(t_j=\tanh J_{r_ju_j}\in[0,1)\). Its entire source is \(M_j\) on \(C_j\). Use the free law on \(C_j\) to define
\[
 F_j=E_{C_j}(\sigma_{u_j}M_j),\qquad
 D_{j,u_j}=-\kappa_{4,C_j}(M_j,M_j,M_j,\sigma_{u_j}),\qquad
 X_j=D_{j,u_j}-2F_j^3.
\]
Conditional on the exterior root \(r_j=+1\), the exact density on \(C_j\) relative to its free law is \(1+t_j\sigma_{u_j}\). Its normalizer is one. Its first three raw source moments are
\[
 t_jF_j,\qquad V_{C_j}(M_j),\qquad
 t_jE_{C_j}(\sigma_{u_j}M_j^3).
\]
The third cumulant is therefore \(-t_jD_{j,u_j}+2t_j^3F_j^3\).

Independently, pinning \(u_j\) to \(+1\) in \(C_j\) gives first three raw moments \(F_j,V_{C_j},E(\sigma_{u_j}M_j^3)\). Hence
\[
 X_j=-\kappa_{3,C_j\mid\sigma_{u_j}=+1}(M_j)\ge0
\]
by GHS at its nonnegative induced fields. We have proved the exact branch decomposition
\[
 \boxed{
 f_j=t_jF_j,\qquad
 -\kappa_{3,j}^+(M_j)
 =2t_j(1-t_j^2)F_j^3+t_jX_j
 \ge2t_j(1-t_j^2)F_j^3.}
 \tag{CCR5}
\]
Repeated source labels and a source weight at \(u_j\) are included: that weight is a constant in the last pinned cumulant.

If all branches have this bridge form, CCR4 and CCR5 give
\[
 \boxed{
 \Delta D_H=\Delta D_\Gamma(a)
       +Q_H+4\sum_jt_jX_j\Delta F_{\Gamma,a}(r_j)
 \ge Q_H,\qquad
 Q_H:=8\sum_jt_j(1-t_j^2)F_j^3
                  \Delta F_{\Gamma,a}(r_j)\ge0.}
 \tag{CCR6}
\]
The quantities in \(Q_H\) are solely two-point responses in the actual free branches and the actual changed core with the displayed effective source. They do not assume a lower Binder ratio or a mixed sixth-cumulant sign. For example, for one leaf of weight \(\alpha\) attached to a core endpoint with transmission \(t\), \(X_j=0\) and its correction is exactly \(8t(1-t^2)\alpha^3\Delta F_{\Gamma,a}(r_j)\). This is strictly positive whenever \(0<t<1\), \(\alpha>0\), and that core response increases. For a core edge of transmission increased from zero to \(s\), with source \(\beta\) at its other endpoint, \(\Delta F_{\Gamma,a}(r_j)=s\beta\). The correction is \(8st(1-t^2)\alpha^3\beta\), precisely the fourth term lost by replacing the actual leaf field by \(ht\alpha\).

## 4. Original-scale cost and the remaining pinned-response input

Return to the prescribed infinite critical free state on \(\mathbb Z^3\). Fix \(f\in C_c^\infty(\mathbb R^3)\), \(f\ge0\), \(f\not\equiv0\), and, for all sufficiently large **real** \(N\), put
\[
 w_N(x)=f(x/N),\quad n=\lceil N\rceil,\quad
 V_N=E_{\mu_{\beta_c}^{\rm f}}\left(\sum_xw_N(x)\sigma_x\right)^2.
\]
The reviewed original inputs BS16--BS19 and MT29--MT31 give
\[
 V_N\asymp_f N^3\chi_n,\qquad
 \chi_n\longrightarrow\infty,\qquad \chi_n\le Cn^2,\qquad
 \sup_{x\in\mathbb Z^3}\sum_yw_N(y)G_c(x-y)\le C_f\chi_n.
 \tag{CCR7}
\]
The last bound is valid at every endpoint, independently of outer depth; its proof is MT30's convolution-square argument.

Let the bridge-decorated graphs \(H_-\le H_+\) be actual finite subgraphs of the original lattice, with every retained coefficient in \([0,\beta_c]\), and unchanged physical source \(0\le u_N\le w_N\), extended by zero off their vertex set. Only core couplings change. The number, positions and internal cycles of the branches and the outer volume may depend on \(N\). Keep this branch decomposition fixed during the core change.

GKS and CCR7 give \(F_j\le C_f\chi_n\). Also the conditional branch mean is \(t_jF_j\sigma_{r_j}\), so the core response with source \(a\) is exactly the full graph response at every core vertex:
\[
 F_{\Gamma,a}(i)=E_H(\sigma_iM_{u_N}).
\]
In particular the effective source is not being substituted for a different physical source law. Since
\(a_i=u_N(i)+\sum_{j:r_j=i}t_jF_j\) and all core response changes are nonnegative,
\[
 \sum_jt_jF_j\Delta F_{\Gamma,a}(r_j)
 \le\sum_i a_i\Delta F_{\Gamma,a}(i)
 =\Delta V_\Gamma(a)=\Delta V_H\le V_N.
\]
Using this in CCR6 proves the new certificate budget
\[
 \boxed{
 0\le\frac{Q_H}{V_N^2}
 \le C_f\frac{\chi_n^2}{V_N}
 \le C_f\frac{\chi_n}{N^3}
 \le\frac{C_f}{N}.}
 \tag{CCR8}
\]
It is uniform over these actual decorated graphs and over all monotone changes of their cores. If a fixed decorated core is changed in several stages, its response changes telescope, and the same \(Q_H\) is obtained. The proof does not cover changing the branch decomposition or its effective source between such stages and then summing the resulting lower terms without a new budget argument.

CCR8 bounds the part of the branch correction paid by the independent cubic GHS term, not the whole correction in CCR4 or the physical \(D_H\). Unlike MT32, it does not arise from squaring individual microscopic variance increments. The loss here comes from the bounded original source potential and the exact source allocation \(a_i\ge\sum t_jF_j\).

The precise remaining sufficient input in this construction is
\[
 \boxed{
 {\cal A}_N:=
 \frac4{V_N^2}\sum_jt_j
 \left[-\kappa_{3,C_j\mid\sigma_{u_j}=+1}(M_j)\right]
 \left[F_{\Gamma,+,a}(r_j)-F_{\Gamma,-,a}(r_j)\right]\ge0.}
 \tag{CCR9}
\]
All factors are finite, specified actual laws. The pinned law removes one \(+\) spin and has only finite nonnegative induced fields on its neighbors; its full internal graph is retained. Its bracketed curvature can equivalently be read as \(-m_j''(0)\), where
\[
 m_j(s)=\partial_s\log E_{C_j\mid\sigma_{u_j}=+1}e^{sM_j}.
\]
This is an actual nonnegative-source magnetic response in a positive pinned background. It is independent of the subsequently changed core couplings.

For every admissible finite family, CCR6 and \(D_{H_-}\ge0\) prove
\(D_{H_+}\ge V_N^2{\cal A}_N\). Fourth-kernel monotonicity, source nonnegativity, and fixed-source free exhaustion then give \(K_N=D_N/V_N^2\ge{\cal A}_N\) in the original state. Thus a lower bound \(\liminf_{N\to\infty,\ N\in\mathbb R}{\cal A}_N>0\) would pay a genuine original positive fourth amplitude and, through the existing Lee--Yang sum rules, a bounded normalized first zero and a nonzero true real magnetization deficit.

No such lower bound has been proved here. CCR9 is a separately specified pinned-curvature target, with its two-point weights and real-source quantifier exposed. It is not obtained by declaring the whole clock telescoping sum to be bounded below. In particular the universal GHS sign and its explicit cubic lower term, by themselves, do not pay CCR9.

## 5. Uniform exponential decay on every original cactus subgraph

A cactus here is a finite simple graph whose nontrivial biconnected blocks are single edges or simple cycles. Equivalently, distinct simple cycles share at most one vertex. Remove zero-coupling edges before making this classification; distances \(d_H\) are also taken in that positive-coupling graph. Isolated vertices and disconnected graphs are allowed.

**Theorem.** Let \(H\) be any finite nearest-neighbor subgraph of \(\mathbb Z^3\), all its coefficients in \([0,\beta_c]\), whose positive-coupling graph is a cactus. Put \(t=\tanh\beta_c\in(0,1)\) and \(\rho=2t/(1+t^2)=\tanh(2\beta_c)\in(0,1)\). Then
\[
 \boxed{
 G_H(x,y)\le\rho^{d_H(x,y)}
                  \le\rho^{\|x-y\|_1}.}
 \tag{CCR10}
\]
For different connected components \(G_H(x,y)=0\), and the graph-distance expression is interpreted as zero; for \(x=y\) both bounds are one. All cycle lengths, cycle counts, attachment depths and outer volumes are unrestricted.

**Proof of the true block factorization.** At an articulation vertex \(v\), suppose a connected graph is the union of two subgraphs with intersection exactly \(\{v\}\) and no other crossing interactions. Conditional on \(\sigma_v\), the two sides are independent. The zero-field partition on either side conditional on \(\sigma_v\) has the same value for both signs. Each side therefore has its own free marginal, and
\[
 E(\sigma_x\mid\sigma_v)=G_L(x,v)\sigma_v,\qquad
 E(\sigma_y\mid\sigma_v)=G_R(v,y)\sigma_v
\]
for \(x\) and \(y\) on its two sides. Consequently \(G_H(x,y)=G_L(x,v)G_R(v,y)\). Iterating this along the unique block-tree route from \(x\) to \(y\) shows that their correlation is the product of the correlations between the entry and exit vertices of each block, each computed in that block's actual free law. Every off-route branch integrates to a constant. A route cannot leave a block and reenter at a different vertex through off-route blocks: such a route would contradict the articulation decomposition. Hence the intrinsic shortest distances inside these successive blocks add to \(d_H(x,y)\).

For an edge block, the correlation is \(t_e\le t\le\rho\). For a cycle of length \(m\), distinct vertices divide it into arcs of lengths \(\ell\le m-\ell\). Write their transmission products as \(A,B\). The finite high-temperature expansion has two even edge subsets (empty and the whole cycle), and two subsets of odd boundary equal to the two vertices (the two arcs). Thus the exact correlation is
\[
 \frac{A+B}{1+AB}.
\]
This fraction is nondecreasing in each argument in \([0,1]\). Since \(A\le t^\ell\) and \(B\le t^{m-\ell}\le t^\ell\), it is at most
\[
 \frac{2t^\ell}{1+t^{2\ell}}
 =\operatorname{sech}(\ell s),\qquad s=-\log t>0.
\]
Convexity of \(\log\cosh\), whose value at zero is zero, gives
\(\log\cosh(\ell s)\ge\ell\log\cosh s\) for every integer \(\ell\ge1\). Therefore the block correlation is at most
\(\operatorname{sech}(s)^\ell=\rho^\ell\). Equal entry and exit vertices give the identity \(1=\rho^0\). Multiplying the block bounds proves the graph-distance part of CCR10. Every retained path is a nearest-neighbor lattice path, so \(d_H(x,y)\ge\|x-y\|_1\), which proves the second part. \(\square\)

Summing over the ambient lattice gives the completely explicit bound
\[
 \boxed{
 \sup_{x\in H}\sum_{y\in H}G_H(x,y)
 \le\sum_{z\in\mathbb Z^3}\rho^{\|z\|_1}
 =\left(\frac{1+\rho}{1-\rho}\right)^3
 =e^{12\beta_c}.}
 \tag{CCR11}
\]
No numerical value of \(\beta_c\) is needed.

For every nonnegative source restriction \(0\le u_N(x)\le f(x/N)\), with \(f,N,V_N,n\) as in Section 4, symmetry and \(2u_xu_y\le u_x^2+u_y^2\) give
\[
 V_H(u_N)\le e^{12\beta_c}\sum_xu_N(x)^2\le C_fN^3.
\]
Also \(E M^4\ge(E M^2)^2\), so \(0\le D_H(u_N)\le2V_H(u_N)^2\). Using CCR7,
\[
 \boxed{
 0\le\frac{V_H(u_N)}{V_N}\le\frac{C_f}{\chi_n}\longrightarrow0,
 \qquad
 0\le\frac{D_H(u_N)}{V_N^2}\le\frac{C_f}{\chi_n^2}
                                      \longrightarrow0.}
 \tag{CCR12}
\]
These statements are uniform over all such finite \(H\) and source restrictions, for all sufficiently large real \(N\). They include sources missing some or all vertices of the original support. No normalization by a possibly zero restricted variance is made.

This rules out a variance-preserving deletion-only cactus comparator for the prescribed diffuse source. It also rules out obtaining a positive original-normalized fourth certificate from a single such graph, their disconnected union when it remains a cactus, or a convex combination of their individual lower certificates with total weight at most one. It does not bound the original \(D_N\), and it makes no claim about source redistribution, a differently reweighted random graph, or a sum of overlapping certificates lacking such an allocation rule.

## 6. Arbitrarily many bounded-rank blocks still do not retain variance

The preceding obstruction is not confined to single-cycle blocks. For a nontrivial connected block \(B\) write
\[
 r_B=|E(B)|-|V(B)|+1
\]
for its cycle rank. A bridge has rank zero. Suppose every positive-coupling block of a finite original subgraph \(H\) has rank at most an integer \(R\ge0\). The connected component may have unbounded total rank and arbitrarily many blocks.

For distinct vertices in a single block, the elementary cycle-space high-temperature bound from CS34 of [cycle-scale.md](cycle-scale.md) gives
\[
 G_B(x,y)\le2^{r_B}t^{d_B(x,y)}.
\]
For completeness: over \(\mathbb F_2\), even edge subsets form a vector space of dimension \(r_B\); subsets with boundary \(\{x,y\}\) form an affine translate with \(2^{r_B}\) members. Each contains an \(x\)-to-\(y\) path, so its edge product is at most \(t^{d_B(x,y)}\). The even expansion denominator is at least one. This is the same elementary count as CS34, not a new count.

There is a second, length-independent strict bound. Condition on every spin other than \(\sigma_x\). Since block degrees are at most the original lattice degree six,
\[
 G_B(x,y)
 =E_B\!\left[\sigma_y\tanh\!\left(\sum_{z\sim_B x}J_{xz}\sigma_z\right)\right]
 \le q:=\tanh(6\beta_c)<1.
\]
Thus
\[
 \boxed{
 G_B(x,y)\le\min\{q,\,2^R t^{d_B(x,y)}\}
 \quad(x\ne y).}
 \tag{CCR13}
\]
Put
\[
 s=-\log t>0,\qquad a=-\log q>0,\qquad
 \lambda_R=\frac{sa}{a+R\log2}>0,\qquad \rho_R=e^{-\lambda_R}<1.
\]
The scalar minimum in CCR13 is at most \(e^{-\lambda_R d}\). Indeed let \(d_0=(a+R\log2)/s\). If \(d\le d_0\), use \(e^{-a}\le e^{-\lambda_Rd}\); if \(d\ge d_0\), use
\(R\log2-sd\le-\lambda_Rd\). This remains valid when \(R=0\).

The exact free block factorization proved in Section 5 now yields
\[
 \boxed{
 G_H(x,y)\le e^{-\lambda_R d_H(x,y)}
                  \le e^{-\lambda_R\|x-y\|_1},\qquad
 \sup_x\sum_yG_H(x,y)
 \le\coth(\lambda_R/2)^3
 \le C_{\beta_c}(R+1)^3.}
 \tag{CCR14}
\]
Disconnected and diagonal cases have the same conventions as CCR10. For an explicit admissible constant, use \(\coth z\le1+1/z\) for \(z>0\), giving
\[
 C_{\beta_c}=
 \left[1+\frac{2(a+\log2)}{sa}\right]^3.
\]
This constant need not be optimized.

Consequently any sequence of such original subgraphs, with actual maximal block ranks \(R_N\) (zero for an edgeless graph) and source restrictions as in CCR12, satisfies
\[
 \boxed{
 \frac{V_H(u_N)}{V_N}\le
 \frac{C_f(R_N+1)^3}{\chi_n},\qquad
 \frac{D_H(u_N)}{V_N^2}\le
 \frac{C_f(R_N+1)^6}{\chi_n^2}.}
 \tag{CCR15}
\]
In particular \(R_N+1=o(\chi_n^{1/3})\) forces both normalized quantities to vanish. If \(V_H(u_N)\ge\varepsilon V_N\) for a fixed \(\varepsilon>0\), then some block must have
\[
 R_N+1\ge c_f\varepsilon^{1/3}\chi_n^{1/3}.
\]
This is a condition on the cycle interaction inside a single biconnected block. It complements CS6's extensive **local total** cycle-rank condition and is not implied merely by counting many cycles throughout the connected component. Its stated rank is the global maximum over actual retained blocks; no stronger locality of this new bound is asserted. An unbounded rank in a remote block can satisfy this necessary condition without helping the source. Neither growing block rank nor the previous local rank condition has been proved sufficient for a positive amplitude.

## 7. Failed extensions, scope and source record

The three-bridge and original-\(\beta_c\) eight-bridge counterexamples MT28 and MT28a--MT28b remain in force. CCR4 and CCR6 do not assert
\(\Delta D\ge3(\Delta V)^2\) for an arbitrary multi-edge cut. Their positive correction is obtained by differentiating an exact one-vertex source reduction, while keeping the branch laws fixed. A branch with several core terminals cannot be replaced by one of these laws. Its conditional source function depends on several retained spins and generally introduces multi-spin interactions and additional source terms.

The proposed use of just \(2t(1-t^2)F^3\) in every bridge decoration has a definite failure boundary: CCR8. It can give a strictly positive finite correction, but even its full source-allocated sum cannot give an original positive limiting amplitude. The further pinned curvature \(X_j\), or a genuinely multi-terminal core response, remains necessary in this construction. Dropping \(C_4\) in CCR3, discarding the nonlinear part of CCR1, or reusing branch sources after changing the core decomposition would not prove it.

An unnormalized Ginibre-square expansion of the clock covariance was also considered. No volume-independent control of its partition normalizer under a simultaneous bulk coupling change was obtained. It supplies no independent lower term used in this manuscript; a positive unnormalized expansion alone is not a normalized lower-amplitude estimate.

The cactus and bounded-block-rank results are upper bounds on admissible comparison graphs. They are not upper bounds on the original critical Binder ratio. They rely on original bounded edge strengths and on retaining or restricting the original source. They do not permit replacing a physical path by a stronger edge while keeping a new source without accounting for its marginal and source map.

The following reading and adoption boundaries are recorded:

1. Repository AGENTS.md, this unit's ENTRY.md, the complete input/problem.md, and input/README.md were reread in full at the start of batch 09. AGENTS2.md was not read. No other unit or previous manuscript was modified.
2. The complete frozen MT manuscript was read for its real edge identity, positive pin interface, exact many-bridge failures and all-vertex source potential. The complete CY manuscript was read to distinguish its arbitrary attached-tree/core identities and unicyclic current-overlap theorem from the present block-scale statement. CS34's high-temperature rank count is reproduced in full above; the new use is its combination with a strict per-block finite-energy bound and free block factorization. No old checker or numerical scan was rerun.
3. The complete new peer manuscript Ising 3.3.6, [batch14-cycle-source-compensation.md](https://github.com/TheorySwampland/ising-model/blob/96ba7624f113684ccb593facf70e3261f019304d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch14-cycle-source-compensation.md), blob 95f140c4d91008e335dafa7ab60396e7eef1ce1f, 26,026 bytes, was read. It tracks nonnegative effective block sources and exact source-star residual assembly, and leaves its general cycle energy compensation unresolved. That read motivated isolating the response under a core-coupling change. Its unproved general cycle inequality, floating tests and unseen ancestry are not premises here. CCR1--CCR6 have independent finite conditional-MGF derivations.
4. The peer Ising 3.3.5 cactus-source-reduction filename and blob were metadata only for this author and were not read by this author. Root subsequently read its full text; that scope is recorded separately in the batch intake. Its CA5 posterior budget and TP ancestry are not adopted in this manuscript. The concurrent own-unit six-source branch concerns even source insertions at edges in a unique simple cycle. It is not a premise of CCR10--CCR15, and this manuscript makes no six-source extension.
5. The established GKS, GHS, original susceptibility and FT interfaces retain their earlier attributions. No new literature-wide novelty claim is made, and no new primary-paper audit is claimed in this branch.

The original non-Gaussian conformal-limit question remains unresolved. In particular this batch does not produce the independent positive value required in CCR9, a critical pure-power normalization, a full real-mesh limiting field with all real Schwartz mixed moments, OS completion and clustering, separated smooth kernels, or complete Möbius covariance. It does provide exact positive derivative transmission, an independently computable finite response term with its proved scale ceiling, and a uniform obstruction showing why arbitrarily many cycles joined only through small blocks cannot replace a source-relevant interacting cyclic core.
