# Packing obstructions for plane local time and conductance

Date: 2026-10-07, batch 9. Status: passed the root's [complete independent non-author review](review-plane-conductance-obstruction.md). This is a separate follow-up to [plane-clearing-bridge.md](plane-clearing-bridge.md), whose PB1–PB44 remain unchanged.

The original-source clock gives \(\delta_w\ge p_g^2/(4k_g)\), where \(p_g=E_{Q_w}g(K)\), \(0\le g\le1\), and disjoint components obey \(\sum_i g(K_i)\le k_g\). Normalized through-conductance has optimal budget \(1\), but its original-source mean vanishes. Truncated linear amplification has **exact optimal budget** \(\min\{\alpha,(2R+1)^2\}\). Every monotone scalar transform of this conductance, and every scalar transform of plane vertex count, gives a vanishing certificate. Geometry-dependent tests beyond these classes remain open.

## 1. Original source and all-scale estimate

Use the prescribed infinite-volume free critical state on \(\mathbb Z^3\), with \(G(z)=E\sigma_0\sigma_z\). For every real \(N\ge1\), set
\[
 R=\lfloor N\rfloor,\quad w_N(x)=e^{-|x|^2/(2N^2)},\quad
 V_N=E\Big(\sum_xw_N(x)\sigma_x\Big)^2,\quad
 F_N(z)=\sum_xw_N(x)G(x-z),\quad
 \chi_R=\sum_{|z|_\infty\le R}G(z),\quad q_R=\chi_R/R^3.
 \tag{PC1}
\]
Both magnetic-source indices range over the whole lattice. In a finite free outer box \(H\), first use exactly \(w_N|_H\), its own \(V_{N,H}\), and the genuine source-pair plus vacuum-current law \(Q_{N,H}\); \(K\) is the complete component of the two source marks, including a repeated mark. Exact switching gives
\[
 Q_{N,H}(z\in K)=F_{N,H}(z)^2/V_{N,H}.
 \tag{PC2}
\]
The inherited critical full-component exhaustion used in PB §8 yields \(Q_N\) and the same formula with \(F_N,V_N\). The law and its source normalization stay unchanged.

Here are all-scale bounds, without a selected-radius assumption:
\[
 V_N\asymp\Gamma_R^2\asymp R^3\chi_R,\qquad
 \sup_{|z|_\infty\le R}F_N(z)\le C\chi_R,\qquad
 \sup_{|z|_\infty\le R}Q_N(z\in K)\le Cq_R.
 \tag{PC3}
\]
Here \(\Gamma_R^2=\operatorname{Var}(\sum_{\{0,\ldots,R-1\}^3}\sigma_x)\). To justify the susceptibility comparison explicitly, overlap counting gives \(\Gamma_R^2\le R^3\chi_R\) and \(\Gamma_{4R}^2\ge (3R)^3\chi_R\). Partitioning the side-\(4R\) cube into \(4^3\) translated side-\(R\) cubes and applying the \(L^2\) triangle inequality gives \(\Gamma_{4R}\le4^3\Gamma_R\). Gaussian block tiling, with \(R/N\in[1/2,1]\), gives \(V_N\asymp\Gamma_R^2\), retaining a positive plateau for the lower bound.

The same cover argument yields \(\chi_{\lceil LR\rceil}\le C(L+1)^3\chi_R\). For \(|z|_\infty\le R\),
\[
 w_N(x)\le C\exp[-|x-z|^2/(16R^2)].
\]
Summing dyadic shells and using \(\sum_{j\ge0}2^{3j}e^{-c4^j}<\infty\) proves the endpoint bound in (PC3), hence its last assertion by (PC2). In particular, for any \(A\subset[-R,R]^3\),
\[
 E_{Q_N}|K\cap A|\le C|A|q_R.
 \tag{PC4}
\]
The inherited actual infrared estimate \(\chi_R\le CR^2\) gives \(q_R\le C/R\to0\). No spin-field Gaussianity or pointwise correlation power is assumed.

The limit order is fixed \(N\), then \(H\uparrow\mathbb Z^3\), then \(N\to\infty\). Already (PC3)–(PC4) hold with an extra factor \(2\) for large enough \(H\): \(F_{N,H}\le F_N\) and \(V_{N,H}\to V_N>0\). The full \(w_N\in\ell^1\) justifies the source and moment limits. Only the **observation** is confined to a cube.

## 2. Through-conductance: exact budget one, vanishing mean

Let \(\Omega_R=[-R,R]^3\cap\mathbb Z^3\), let its opposing faces be \(x_1=\pm R\), and put \(n_R=(2R+1)^2\). For a vertex set \(K\), take all nearest-neighbor edges with both endpoints in \(K\cap\Omega_R\), each with conductance \(1\). Define
\[
 c_R(K)=\inf\left\{\sum_{\{x,y\}\subset K\cap\Omega_R,\ x\sim y}
                      (u_x-u_y)^2:
                 u=0\text{ on the left face},\quad
                 u=1\text{ on the right face}\right\}.
 \tag{PC5}
\]
There is no factor \(1/2\): each unoriented edge is counted once. Components meeting at most one face contribute zero. This uses the induced geometric network on \(K\), not current occupation numbers.

The cube has \(n_R\) parallel vertical columns of length \(2R\). Cauchy–Schwarz along each gives energy at least \(1/(2R)\), and \(u_x=(x_1+R)/(2R)\) attains their sum. Thus
\[
 c_R(\Omega_R)=\frac{n_R}{2R},\qquad
 g_R(K)=\frac{c_R(K)}{c_R(\Omega_R)}\in[0,1].
 \tag{PC6}
\]
For disjoint \(K_i\), their induced networks are parallel subnetworks of the cube, so Dirichlet minimization/Rayleigh monotonicity gives
\[
 \sum_i c_R(K_i)\le c_R(\Omega_R),\qquad \sum_i g_R(K_i)\le1.
 \tag{PC7}
\]
Taking \(K=\Omega_R\) proves optimality of budget \(1\). Equivalently, the \(n_R\) disjoint vertical columns each have \(g_R=1/n_R\) and attain equality.

Restricting the same linear potential to \(K\) gives
\[
 g_R(K)\le
 \frac{\#\{\text{vertical edges with both endpoints in }K\cap\Omega_R\}}
      {2R\,n_R}.
 \tag{PC8}
\]
There are \(2Rn_R\) such edges in the whole cube. Bound each edge-occupancy event by the event that its lower endpoint belongs to \(K\), and apply (PC3):
\[
 \boxed{\quad E_{Q_N}g_R(K)\le Cq_R\longrightarrow0.\quad}
 \tag{PC9}
\]
This failure of a positive mean is in the original critical \(Q_N\). It does not use a counterexample from a different Ising graph.

## 3. Exact cost of clipped linear amplification

For any \(\alpha\ge0\), let \(g_{R,\alpha}(K)=\min\{1,\alpha g_R(K)\}\). Equation (PC7) bounds the packing sum by \(\alpha\). Each \(K_i\) with positive conductance contains a path inside \(\Omega_R\) joining the two faces, hence at least \(2R+1\) distinct vertices there. Disjointness allows at most \(|\Omega_R|/(2R+1)=n_R\) such sets. Conversely, the vertical columns give
\[
 \sum_{\text{columns }L}g_{R,\alpha}(L)
       =n_R\min\{1,\alpha/n_R\}.
\]
Therefore, over all finite disjoint connected sets,
\[
 \boxed{\quad k_{R,\alpha}^{\rm opt}=\min\{\alpha,n_R\}.\quad}
 \tag{PC10}
\]
These are feasible source components. Every vertex has positive Gaussian source weight; on any finite connected set take a spanning tree with even occupation \(2\), the other current zero, and a repeated source mark. This gives positive intrinsic activity. Each displayed disjoint family can occur along an actual finite-\(H\) source-deletion history.

Since \(p_{R,\alpha}:=E_{Q_N}g_{R,\alpha}\le C\alpha q_R\), the requirement \(p_{R,\alpha}\ge p_0>0\) forces
\[
 k_{R,\alpha}^{\rm opt}\ge
       \min\{c p_0/q_R,n_R\}.
 \tag{PC11}
\]
On the selected sequence used in PB26, \(\chi_R\ge cR^{3/2}\), so \(q_R^{-1}=o(n_R)\). For fixed \(p_0\), (PC11) rules out \(k_{R,\alpha}=o(R^3/\chi_R)\), even when \(\alpha\) depends on scale. The all-scale statement is (PC11); this last comparison explicitly uses the selected lower bound.

## 4. Every monotone scalar transform of conductance

Let \(\varphi_R:[0,1]\to[0,1]\) be nondecreasing with \(\varphi_R(0)=0\), and suppose \(g(K)=\varphi_R(g_R(K))\) has packing budget \(k\). This includes monotone concave transforms, arbitrary thresholds, and powers. To obtain many exact conductance values, order the \(n_R\) cross-section vertices along a Hamiltonian snake. For each integer \(1\le m\le n_R\), split it into \(\lfloor n_R/m\rfloor\) connected sets \(A_i\) of size \(m\), discarding a remainder. The disjoint prisms \(K_i=[-R,R]\times A_i\) satisfy \(c_R(K_i)=m/(2R)\), by the column lower bound and the same linear potential. Hence
\[
 k\ge\left\lfloor\frac{n_R}{m}\right\rfloor
                   \varphi_R(m/n_R).
 \tag{PC12}
\]
For \(u\ge1/n_R\), choose \(m=\lceil n_Ru\rceil\le2n_Ru\) and use \(\lfloor n_R/m\rfloor\ge n_R/(2m)\); monotonicity gives \(\varphi_R(u)\le4ku\). For \(0\le u<1/n_R\), the case \(m=1\) gives \(\varphi_R(u)\le k/n_R\). Therefore
\[
 p_g\le4kE_{Q_N}g_R+k/n_R
       \le k(Cq_R+n_R^{-1}),\qquad
 k\ge\frac{p_g}{Cq_R+n_R^{-1}}.
 \tag{PC13}
\]
For concave \(\varphi_R\), the first coefficient \(4\) can be replaced by \(1\): \(\varphi_R(u)/u\) is nonincreasing for \(u>0\). On the selected sequence, positive \(p_g\) thus again forces \(k\ge c/q_R\). Moreover **at every scale**, regardless of whether its mean is positive,
\[
 \boxed{\quad
 \frac{p_g^2}{4k}\le C(q_R+n_R^{-1})\longrightarrow0.
 \quad}
 \tag{PC14}
\]
Here \(p_g\le1\) was used; a zero budget means \(p_g=0\). This bounds the certificate, not the actual fourth deficit \(\delta_N\).

## 5. Every scalar transform of plane vertex count

Put \(\Pi_R=\{0\}\times[-R,R]^2\), \(M_R(K)=|K\cap\Pi_R|\), and let \(g(K)=f_R(M_R(K))\), where \(f_R:\{0,\ldots,n_R\}\to[0,1]\), \(f_R(0)=0\). No monotonicity or concavity is needed. Partition a Hamiltonian snake in the plane into connected sets of size \(m\). The same feasibility observation after (PC10) applies, so any packing budget must satisfy
\[
 k\ge\lfloor n_R/m\rfloor f_R(m)\ge\frac{n_R}{2m}f_R(m)
 \quad(1\le m\le n_R).
\]
Using (PC4),
\[
 \boxed{\quad
 p_g\le\frac{2k}{n_R}E_{Q_N}M_R(K)\le Ckq_R,\qquad
 \frac{p_g^2}{4k}\le Cq_R.
 \quad}
 \tag{PC15}
\]
Consequently positive mean requires \(k\ge cR^3/\chi_R\) **at all scales**, for every scale-dependent scalar count transform. This includes the earlier Laplace mark test \(1-e^{-a_R M_R}\). The count is of distinct visited plane vertices, not the multiplicity of traversals of an edge. Neither (PC13) nor (PC15) covers an arbitrary function of the spatial arrangement or of a current's internal record.

## 6. Ordinary random-walk capacity has an even larger packing cost

For completeness, consider \(g_{\rm cap}(K)=\operatorname{cap}(K\cap\Omega_R)/\operatorname{cap}(\Omega_R)\), with standard simple-random-walk capacity in \(\mathbb Z^3\). Use its Green kernel \(\mathfrak G(z)\asymp(1+|z|)^{-1}\) and the charge characterization
\[
 \operatorname{cap}(A)=
 \sup\Big\{\sum_z f(z):f\ge0,\ \operatorname{supp}f\subset A,\quad
                        \mathfrak Gf(y)\le1\ \text{for every }y\Big\}.
 \tag{PC16}
\]
For a vertical column \(L\), uniformly in \(y\),
\(\sum_{z\in L}\mathfrak G(y-z)\le C\log(2+R)\).
The charge \(f=c/\log(2+R)\) on \(L\) is admissible, so \(\operatorname{cap}(L)\ge cR/\log(2+R)\). Any admissible charge on \(\Omega_R\) satisfies \(1\ge\mathfrak Gf(0)\ge c(R+1)^{-1}\sum f\), so \(\operatorname{cap}(\Omega_R)\le CR\). The disjoint columns therefore force
\[
 k_{\rm cap}\ge c\,\frac{R^2}{\log(2+R)}.
 \tag{PC17}
\]
On the selected sequence this is larger than \(R^3/\chi_R\) by a factor at least \(cR^{1/2}/\log(2+R)\to\infty\). Capacity's usual subadditivity has the wrong direction for a bounded packing sum. This is a deterministic obstruction; no claim about a positive original-source mean of \(g_{\rm cap}\) is needed.

## 7. Sources, verification and remaining scope

The source law, one-visit identity, selected lower bound and infrared upper bound are retained inputs from PB §§1–2, 6, 8 and its frozen source chain. PB was read completely; its frozen Git blob before review is 4b94481e9b8049605e01e3c6cf7e88ce84dfe9f4. The Gaussian estimates were reread in [gaussian-linear-heat.md, §§2–4](https://github.com/TheorySwampland/ising-model/blob/52d694c8b02206c991d8d7483f129b8eeddcbb41/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/gaussian-linear-heat.md), blob 69d3fdd2268db928b815f1b003e0f630e01c5d3d, and reconstructed in §1. The optional \(\chi_R\ge cR^{4/3}\) input in even-port-transfer §4 is not used.

For (PC16), the primary source is Lawler–Limic, [Random Walk: A Modern Introduction, author PDF](https://www.math.uchicago.edu/~lawler/srwbook.pdf): Theorem 4.3.1 for the Green asymptotic, and Proposition 6.5.5, equation (6.33), for the charge characterization. Reading depth: the theorem statement and beginning of its proof; the proposition's complete statement and proof. No full-book reading or new proof of the Green asymptotic is claimed. The parallel-column and prism calculations (PC6)–(PC17) are proved above without numerical tests.

An observable depending on more than scalar count or induced through-conductance might still have a positive \(Q_N\) mean and smaller packing budget. None is supplied here; the full original research problem remains open.
