# Vacuum interaction in the physical two-current transfer

Date: 2026-10-07, batch 9. Author: augmentation_bridge. **Review status: passed [independent non-author review](review-augmentation-transfer.md).** The original critical three-dimensional non-Gaussian conformal-limit problem remains open.

The new finite identity in this note identifies the exact price of replacing the physical pair-current connection by intersection of two independently augmented components. If \(K,L\) are the two complete augmented components, that price is a positive zero-source partition interaction on their disjoint configurations. Its exponent is **two**. The original root and endpoint weights remain unchanged.

The identity also gives an accepted transition from an independent component to the true deletion law, and a weighted exchangeability formula for any finite number of deletions. A separate source-preserving short-bridge estimate gives a usable sufficient physical connection event. None of these results establishes a uniform interaction estimate or a positive macroscopic fourth deficit on the prescribed lattice.

## 1. Fixed source and reading scope

The following four plain-unit files were read completely through the GitHub plugin at the same fixed commit
[52d694c8b02206c991d8d7483f129b8eeddcbb41](https://github.com/TheorySwampland/ising-model/tree/52d694c8b02206c991d8d7483f129b8eeddcbb41).
The author recomputed the finite component factors in PI12–PI17, the finite-vector shift and second-moment steps AO12–AO16, and the ordered-limit distinction. The primary bubble-divergence and local IIC theorems are credited inputs, not newly proved here.

| File | Git blob | Complete read scope |
| --- | --- | --- |
| [augmented-iic-infinite-overlap.md](https://github.com/TheorySwampland/ising-model/blob/52d694c8b02206c991d8d7483f129b8eeddcbb41/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/augmented-iic-infinite-overlap.md) | 220a6e7cd39fa3f1ea5c415f09727e11613ce8e4 | Sections 1–8, AO1–AO18 |
| [review-augmented-iic-infinite-overlap.md](https://github.com/TheorySwampland/ising-model/blob/52d694c8b02206c991d8d7483f129b8eeddcbb41/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/review-augmented-iic-infinite-overlap.md) | 3ba19342a592f186b2ed50382eb82e2c682eff38 | Full independent review |
| [physical-iic-deficit-interface.md](https://github.com/TheorySwampland/ising-model/blob/52d694c8b02206c991d8d7483f129b8eeddcbb41/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/physical-iic-deficit-interface.md) | 4d2714ab3fabe34025249f972edcc2debc9e6768 | Sections 1–7, PI1–PI27 |
| [review-physical-iic-deficit-interface.md](https://github.com/TheorySwampland/ising-model/blob/52d694c8b02206c991d8d7483f129b8eeddcbb41/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/review-physical-iic-deficit-interface.md) | fb0bfb917421d819ea59c1779f940586387eacc1 | Full independent review |

The own-unit [even-port-transfer.md, Sections 2–6](even-port-transfer.md) supplies the original positive current/source weights and the fixed physical heat criterion. [late-iic-refresh.md](late-iic-refresh.md) supplies its separately reviewed moving-root, fixed-relative-target augmented passage. Their object distinctions are retained below.

The primary finite switching identity, its augmentation direction, and the complete-component deletion formula were additionally reopened in [Aizenman–Duminil-Copin, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), (3.11), (3.13), Lemma A.1 and the proof through (A.7). GKS is used below in finite zero-field ferromagnetic graphs, including inhomogeneous and punctured graphs. No reflection positivity is assigned to such graphs.

For orientation, AO3 proves that, for every **fixed** root pair in the prescribed three-dimensional critical state, two independent IIC-plus-vacuum components have infinitely many common vertices with probability at least \(1/2048\). Its finite-radius control requires \(B_R\) large relative to the fixed-shift cost \(L_{y-x}\). Neither an observation radius comparable to a moving root separation nor a reverse transfer to the two original currents is supplied by that theorem.

## 2. Finite normalization and a complete component mass

Let \(H\) be a finite free zero-field ferromagnetic graph, with finite edge couplings \(k_e\ge0\). Every induced graph below inherits those same couplings. Write
\[
 Z_0(H)=\sum_{\partial n=\varnothing}\prod_e\frac{k_e^{n_e}}{n_e!},
 \quad Z_A(H)=\sum_{\partial n=A}\prod_e\frac{k_e^{n_e}}{n_e!},
 \quad G_H(x,a)=Z_{x\triangle a}(H)/Z_0(H).
 \tag{AT1}
\]
An isolated vertex contributes one to \(Z_0\); equivalently this is the spin partition divided by \(2^{|H|}\). For a nonnegative source \(w\), retain its coefficients on surviving vertices and set
\[
 F_x^H=\sum_{a\in H}w_aG_H(x,a),\qquad
 V_H=\sum_{x\in H}w_xF_x^H,\qquad
 \pi_H^x(a)=\frac{w_aG_H(x,a)}{F_x^H},\qquad
 \nu_H(x)=\frac{w_xF_x^H}{V_H}.
 \tag{AT2}
\]
Root laws are used only when \(F_x^H>0\); the original-source law requires \(V_H>0\). A deleted marked vertex has zero potential. A repeated source cancels its parity but its root is retained.

Let \(Q_{w,H}^x\) sample \(a\) with the **original** \(\pi_H^x\), take independent currents of boundaries \(x\triangle a\) and \(\varnothing\), and retain the complete component of \(x\) in their sum. Put \(Q_{w,H}=\sum_x\nu_H(x)Q_{w,H}^x\).

For a nonempty vertex set \(L\), let \(c_{x,a}(L)\) be the raw weight of the two currents inside \(H[L]\), with boundaries \(x\triangle a,\varnothing\), whose union has the complete component \(L\). Set this to zero unless \(x,a\in L\). It depends on the induced internal graph, and therefore does not change when vertices outside \(L\) are deleted. Define
\[
 c_w^x(L)=\sum_{a\in L}w_ac_{x,a}(L),\qquad
 c_w(L)=\sum_{x,a\in L}w_xw_ac_{x,a}(L).
\]
Every edge crossing a complete component has zero count in both currents. The remaining two exterior partition functions give
\[
 \boxed{
 Q_{w,H}^x(L)
 =\frac{c_w^x(L)Z_0(H\setminus L)^2}{F_x^H Z_0(H)^2},
 \qquad
 Q_{w,H}(L)
 =\frac{c_w(L)Z_0(H\setminus L)^2}{V_H Z_0(H)^2}.
 }
 \tag{AT3}
\]
Indeed, the factor \(G_H(x,a)\) in \(\pi_H^x\) cancels the sourced-current normalizer, leaving \(w_a/(F_x^H Z_0(H)^2)\). This proves AT3 including \(a=x\). If \(L=\{x\}\) and both currents vanish, its interior weight is one. Terms with zero pair normalizer have zero endpoint mass and are omitted before division.

## 3. The exact interaction-weighted disjoint law

For disjoint vertex sets \(K,L\subset H\), define
\[
 W_H(K,L)=
 \frac{Z_0(H)\,Z_0(H\setminus(K\cup L))}
      {Z_0(H\setminus K)\,Z_0(H\setminus L)}.
 \tag{AT4}
\]
This expression is symmetric in its sets. It is defined here only on disjoint configurations; every formula containing it includes that restriction.

Fix \(K\), put \(D=H\setminus K\), and compare AT3 on \(D\) and \(H\). Cancellation gives two exact subprobability identities:
\[
 \boxed{
 \frac{F_y^D}{F_y^H}\,Q_{w,D}^y(L)
 ={\bf1}_{\{K\cap L=\varnothing\}}\,
    Q_{w,H}^y(L)\,W_H(K,L)^2,
 }
 \tag{AT5}
\]
\[
 \boxed{
 \frac{V_D}{V_H}\,Q_{w,D}(L)
 ={\bf1}_{\{K\cap L=\varnothing\}}\,
    Q_{w,H}(L)\,W_H(K,L)^2.
 }
 \tag{AT6}
\]
When \(y\in K\) or \(F_y^D=0\), the left side of AT5 denotes the zero subprobability, rather than an undefined probability multiplied by zero. The same convention applies to AT6 when \(V_D=0\). The right sides then vanish: a surviving component carrying the indicated source mass cannot exist. These identities also cover \(K=\varnothing\).

The factor \(F_y^D/F_y^H\), or \(V_D/V_H\), is essential. The normalized law in \(D\) has changed endpoint potentials, but the accepted subprobability restores exactly the original normalization from \(H\). No new source is introduced.

### Physical response in terms of two augmented components

The finite marked switching/deletion identity PI14 is
\[
 1-R_{w,H}(x,y)
 =E_{K\sim Q_{w,H}^x}\frac{F_y^{H\setminus K}}{F_y^H},
 \quad
 R_{w,H}(x,y)=
 -\frac{\kappa_{4,H}(M,M,\sigma_x,\sigma_y)}{2F_x^HF_y^H}.
\]
For completeness, its source-pair version follows by resolving the complete marked \(x\)-component on physical nonconnection under \(\mu_{xa}\otimes\mu_{yb}\). The exterior mass divided by its \(\mu_{xa}\otimes\mu_0\) counterpart is \(G_{H\setminus K}(y,b)/G_H(y,b)\), with zero contribution if either retained mark is deleted. Multiplication by \(\pi_H^y(b)\) cancels the denominator \(G_H(y,b)\), and summation over \(b\) gives the displayed potential ratio. This argument does not replace full two-current union connection by intersection of the individual original components.

Summing AT5 over \(L\) now proves
\[
 \boxed{
 1-R_{w,H}(x,y)
 =E_{Q_{w,H}^x\otimes Q_{w,H}^y}
 \left[{\bf1}_{\{K\cap L=\varnothing\}}W_H(K,L)^2\right].
 }
 \tag{AT7}
\]
The two components on the right are independent augmented components under the original laws before the weight is inserted. There are four current samples in this expression. If \(x=y\), both components contain that root, the right side is zero, and \(R(x,x)=1\) is recovered.

Mixing with \(\nu_H(x)\nu_H(y)\) gives the new source-averaged form
\[
 \boxed{
 1-\delta_{w,H}
 =E_{Q_{w,H}\otimes Q_{w,H}}
   \left[{\bf1}_{\{K\cap L=\varnothing\}}W_H(K,L)^2\right],
 \qquad
 \delta_{w,H}=-\frac{\kappa_{4,H}(M)}{2V_H^2}.
 }
 \tag{AT8}
\]
All factors \(F_x^HF_y^H\) cancel in this last original-root average.

Let \(H_{w,H}(x,y)\) be the unweighted augmented intersection probability under the law in AT7. Section 4 proves \(W_H\ge1\). Therefore
\[
 \boxed{
 H_{w,H}(x,y)-R_{w,H}(x,y)
 =E\!\left[{\bf1}_{\{K\cap L=\varnothing\}}(W_H(K,L)^2-1)\right]\ge0.
 }
 \tag{AT9}
\]
The corresponding averaged identity is \(H_{w,H}^{\rm av}-\delta_{w,H}\) on the left. This gives the exact correction to the familiar augmentation upper comparison. The correction lives on **disjoint** configurations. A positive augmented intersection probability alone does not control it.

## 4. Finite-graph positivity and an explicit bond integral

Put \(U=H\setminus(K\cup L)\). Keep all edges internal to \(K,L,U\) at their original coupling. Let \(E_{KU},E_{LU},E_{KL}\) denote the three cross-edge groups. On the common vertex set \(H\), scale their couplings by \(s,t,r\), respectively, and write \(\mathcal Z(s,t,r)\) for the zero-source partition. Isolated internal blocks remain in this common-vertex convention.

At \(r=0\),
\[
 \begin{split}
 \mathcal Z(1,0,0)&=Z_0(H\setminus L)Z_0(L),\\
 \mathcal Z(0,1,0)&=Z_0(H\setminus K)Z_0(K),\\
 \mathcal Z(0,0,0)&=Z_0(U)Z_0(K)Z_0(L).
 \end{split}
\]
Differentiate \(\log\mathcal Z\). For \(e=\{a,b\}\), let \(B_e=\sigma_a\sigma_b\). The fundamental theorem of calculus yields the exact formula
\[
 \boxed{
 \begin{split}
 \log W_H(K,L)
 ={}&\int_0^1\sum_{e\in E_{KL}}k_e
            \langle B_e\rangle_{1,1,r}\,dr\\
 &+\int_0^1\!\!\int_0^1
       \sum_{\substack{e\in E_{KU}\\f\in E_{LU}}}
        k_ek_f\,\operatorname{Cov}_{s,t,0}(B_e,B_f)\,ds\,dt .
 \end{split}
 }
 \tag{AT10}
\]
The single integral adds the direct cross edges after the two other groups are present. The double integral is the rectangular finite difference of \(\log\mathcal Z(s,t,0)\). GKS makes every term nonnegative. Hence
\[
 \boxed{W_H(K,L)\ge1.}
 \tag{AT11}
\]
This proves the required partition supermodularity using only finite-graph spin inequalities. It does not assume FKG for current supports.

Let \(\overline G\) dominate the two-point function of the full graph \(H\). Coupling monotonicity then dominates every interpolated two-point function by \(\overline G\). The finite Lebowitz inequality, equivalently the nonpositivity of the four-Ursell function from the finite switching formula, gives for \(e=\{a,b\},f=\{c,d\}\)
\[
 0\le\operatorname{Cov}_{s,t,0}(B_e,B_f)
 \le\overline G(a,c)\overline G(b,d)
    +\overline G(a,d)\overline G(b,c).
 \tag{AT12}
\]
Repeated endpoints cause no difficulty: the same indexed cumulant formula holds, and the bound need not be sharp. In particular, no native reflection estimate is applied to the interpolated or punctured graph.

Define the deterministic positive functional
\[
 \begin{split}
 \mathcal I_{\overline G,H}(K,L)
 ={}&\sum_{\{a,b\}\in E_{KL}}k_{ab}\overline G(a,b)\\
 &+\sum_{\substack{\{a,b\}\in E_{KU}\\
                    \{c,d\}\in E_{LU}}}
     k_{ab}k_{cd}\bigl[
       \overline G(a,c)\overline G(b,d)
       +\overline G(a,d)\overline G(b,c)\bigr].
 \end{split}
\]
Then
\[
 \boxed{0\le\log W_H(K,L)\le\mathcal I_{\overline G,H}(K,L).}
 \tag{AT13}
\]
For any finite or induced subgraph of the critical cubic lattice with couplings at most \(\beta_c\), the original infinite-volume critical free \(G\) can serve as \(\overline G\), by GKS and free exhaustion. This is a uniform deterministic domination valid on that graph class. It does **not** bound the random functional uniformly over macroscopic components.

For example, if the disjoint sets have lattice separation \(r\ge3\), there are no \(KL\) edges. The usual critical infrared spatial upper bound, if used, gives only
\[
 \mathcal I_{G,H}(K,L)
 \le C\,|\partial_H K|\,|\partial_H L|\,(r-1)^{-2}
 \quad(d=3).
 \tag{AT14}
\]
Here the two boundaries count cross edges, and the estimate just uses that all four pair distances in AT12 are at least \(r-2\). Its surface factors can be large. AT14 is a bound on the available certificate, not a claim that the true interaction must have that size.

## 5. Accepted deletion and weighted exchangeability

The ordinary two-step deletion law is \(Q_{w,H}(dK)Q_{w,H\setminus K}(dL)\), with the process stopped if its remaining source variance is zero. Multiplying this law by \(V_{H\setminus K}/V_H\), AT6 gives
\[
 \boxed{
 \frac{V_{H\setminus K}}{V_H}
 Q_{w,H}(dK)Q_{w,H\setminus K}(dL)
 =
 {\bf1}_{\{K\cap L=\varnothing\}}W_H(K,L)^2
 Q_{w,H}(dK)Q_{w,H}(dL).
 }
 \tag{AT15}
\]
The right side is symmetric in \(K,L\). This is **weighted** exchangeability of the actual sequential deletions. It does not say the unweighted transitions are independent or exchangeable. Its total mass is \(1-\delta_{w,H}\), by AT8.

There is a finite-step extension. For successive disjoint nonempty complete components \(K_1,\ldots,K_m\), put
\[
 D_j=H\setminus\bigcup_{i\le j}K_i,\qquad D_0=H,
 \quad
 W_H^{(m)}=
 \frac{Z_0(H)^{m-1}Z_0(D_m)}
      {\prod_{i=1}^m Z_0(H\setminus K_i)}.
 \tag{AT16}
\]
Using AT3 in every transition makes the exterior partitions telescope. Consequently
\[
 \boxed{
 \left[\prod_{j=1}^{m-1}\frac{V_{D_j}}{V_H}\right]
 \prod_{j=1}^m Q_{w,D_{j-1}}(dK_j)
 =
 {\bf1}_{\{\text{the }K_i\text{ are pairwise disjoint}\}}
 \bigl(W_H^{(m)}\bigr)^2
 \prod_{i=1}^m Q_{w,H}(dK_i).
 }
 \tag{AT17}
\]
If a required transition has zero remaining variance, the left side is the zero subprobability. Indeed the raw left mass, after the variance weights are inserted, is
\[
 \frac{\prod_i c_w(K_i)\, Z_0(D_m)^2}{V_H^m Z_0(H)^2},
 \tag{AT18}
\]
which proves both the formula and its complete permutation symmetry. Furthermore,
\[
 W_H^{(m)}
 =\prod_{j=2}^m W_H\!\left(\bigcup_{i<j}K_i,K_j\right)\ge1
 \tag{AT19}
\]
by AT11. No independence between successive surviving fields is used.

These formulas identify a concrete common subprobability for the deletion clock and independent augmented component samples. The factor restoring that common law is part of the mathematical object. It cannot be dropped in a proposed comparison with vacuum clearing or an independently sampled component packing.

## 6. An interaction criterion with the original physical heat law

Let \(\rho(x,y)\) be any probability on root pairs with \(F_x^HF_y^H>0\), and, conditional on its roots, sample the two augmented laws in AT7. Write
\[
 \mathcal R_\rho=\sum_{x,y}\rho(x,y)R_{w,H}(x,y),\quad
 h_\rho=P_\rho(K\cap L\ne\varnothing),\quad
 D_\rho=E_\rho[{\bf1}_{\{K\cap L=\varnothing\}}(W_H^2-1)].
\]
Then the exact transfer is
\[
 \boxed{\mathcal R_\rho=h_\rho-D_\rho.}
 \tag{AT20}
\]
Using AT13 supplies the explicit sufficient lower bound
\[
 \boxed{
 \mathcal R_\rho\ge
 \left[
 h_\rho-
 E_\rho\!\left[
 {\bf1}_{\{K\cap L=\varnothing\}}
 (e^{2\mathcal I_{\overline G,H}(K,L)}-1)
 \right]\right]_+ .
 }
 \tag{AT21}
\]
The positive part is allowed since the physical response is nonnegative. This bound uses an identifiable spin-bond interaction of two disjoint components. No smallness of that interaction is presently established for the required current law.

Two alternative versions describe exactly what stronger control would suffice. If \(W_H\le e^\ell\) on every disjoint configuration carrying the law and \(h_\rho\ge h_0\), then
\[
 \mathcal R_\rho\ge[1-e^{2\ell}(1-h_0)]_+.
 \tag{AT22}
\]
More generally, for \(p>1\), if
\[
 \left(E_\rho[{\bf1}_{\{K\cap L=\varnothing\}}W_H^{2p}]\right)^{1/p}
 \le M_p,
\]
Hölder gives
\[
 \mathcal R_\rho\ge
 [1-M_p(1-h_\rho)^{1-1/p}]_+.
 \tag{AT23}
\]
The already known first weighted moment is at most one by AT7. It supplies neither the \(p>1\) hypothesis nor uniform integrability on a rare disjoint event. In particular, an augmented overlap probability close to one cannot be used in AT7 without controlling the interaction weight on its complement.

For the actual source \(w_{N,x}=g(x/N)^2\), take a fixed smooth cutoff \(\chi\) inside a positive source plateau. With the same \(F,V,u_x=\sqrt{w_xF_x}\) as before and the same positive Dirichlet heat kernel \(P_{N,t}\), the original localized heat root law is
\[
 \rho_{N,t}^{\chi}(x,y)=
 \frac{\chi(x/N)\chi(y/N)P_{N,t}(x,y)u_xu_y}
      {V_N b_{N,\chi}(t)} .
 \tag{AT24}
\]
The partners remain independent with \(\pi_{N}^x,\pi_N^y\); neither is replaced by a uniform source position or by an IIC root. The previously proved localized linear certificate is
\[
 \delta_N\ge c_\chi t^{3/2}b_{N,\chi}(t)
              \sum_{x,y}\rho_{N,t}^{\chi}(x,y)R_N(x,y),
 \qquad
 b_{N,\chi}(t)\ge c_0-C_1t .
 \tag{AT25}
\]
Thus a fixed \(t_0>0\) and a positive lower bound in AT21, AT22 or AT23 under this exact heat/source law would give a uniform positive fourth deficit. It is sufficient to bound the corresponding quantities in all sufficiently large free outer boxes for each \(N\), and then take that outer-volume limit first.

If such bounds hold only on an unbounded sequence of source scales, the conclusion applies only along that sequence. No all-scale conclusion is obtained by changing this quantifier. The same criterion with \(\rho=\nu\otimes\nu\) gives the original fourth deficit directly from AT8.

## 7. A source-preserving short-bridge lemma

Finite-energy surgery can be made scale-uniform when the number of modified edges is uniformly bounded and the witness is appropriately measurable. The following form avoids both an unbounded-current-count ratio and an implicit cost for selecting the witness.

Fix finite currents \(n_1\sim\mu_A,n_2\sim\mu_B\), independently, on a graph with \(k_e\ge k_*>0\) on a specified candidate edge set. Conditional on the complete parity vector \(\eta_e=n_{1,e}\bmod2\), the multiplicities \(n_{1,e}\) are independent Poisson weights conditioned to their indicated parities. If \(\eta_e=1\), the edge is positive. If \(\eta_e=0\),
\[
 P(n_{1,e}>0\mid\eta)=1-\frac1{\cosh k_e}
 \ge q_*:=1-\operatorname{sech}k_*>0 .
 \tag{AT26}
\]
The parity vector itself remains random with its actual source constraint; no independence of its entries is claimed.

Let \(\gamma_1,\ldots,\gamma_s\) be deterministic edge-disjoint nearest-neighbor paths, each of at most \(L\) edges, and set \(S=\bigcup_j E(\gamma_j)\). In the physical union with all edges of \(S\) removed, call \(\gamma_j\) **externally certified** if its two endpoints are connected respectively to the two marked roots, in either order. Let \(m_{\rm ext}\) count these certified paths.

Condition on \(\eta\), all of \(n_2\), and the counts of \(n_1\) outside \(S\). The certification status is now determined. Filling all edges of any certified path in \(n_1\) joins the two roots. For each such path the conditional probability is at least \(q_*^L\); these filling events are independent because their edge sets are disjoint. Therefore
\[
 \boxed{
 P^{A,B}(x\leftrightarrow y)
 \ge E^{A,B}\!\left[1-(1-q_*^L)^{m_{\rm ext}}\right]
 \ge [1-(1-q_*^L)^m]\,P^{A,B}(m_{\rm ext}\ge m).
 }
 \tag{AT27}
\]
All changes occur within the original source parity; the proof only resamples positive-even multiplicities when necessary. The same argument holds for within-\(W\) connection if the candidate paths and their certifying external paths lie in that fixed finite \(W\).

The candidate family may also be selected by independent vacuum currents, then conditioned upon before the proof. It must be selected independently of the two physical currents, apart from allowed dependence on their deterministic marks. The external certification may use the physical currents outside the entire candidate edge set. This gives a concrete way to use independent vacuum geometry without replacing the physical law by the augmented law.

Since AT27 is uniform in the endpoint marks, it survives the original \(\pi_H^x\otimes\pi_H^y\) mixture and any positive root average, including AT24. A fixed \(L,m\) and a uniform positive probability for the externally certified event at a fixed physical heat scale therefore suffice in AT25.

### Why a first-intersection selection does not automatically qualify

For a deterministic edge set \(S_0\), conditioning as in AT26 also proves
\[
 P^{A,B}(x\leftrightarrow y)
 \ge q_*^{|S_0|}
 P^{A,B}(x\leftrightarrow y
              \text{ after all edges of }S_0\text{ are opened}).
 \tag{AT28}
\]
If an independently sampled vacuum supplies all positive edges \(S_0\) inside a finite observation box, averaging this inequality is legitimate. The factor is then \(q_*^{|S_0|}\), which can vanish with the box. Neither the box radius nor its number of vacuum edges can be silently removed from that cost.

If a proposed adaptive witness is known only to lie in a family of at most \(M\) independently chosen candidate sets, each of size at most \(L\), a union bound gives at best \(q_*^L/M\) times the probability that some candidate succeeds. A first successful path selected using unrevealed physical-current counts cannot simply be inserted into AT28 with no selection argument.

AT27 avoids that union cost through external certification and simultaneous conditional independence, but the augmented infinite-overlap theorem does not presently establish \(P(m_{\rm ext}\ge m)\ge c>0\) at physical scale. Its overlap paths may use arbitrarily many vacuum links and intermediate unmarked components. Finiteness of each fixed vacuum cluster does not give a uniform length bound under an intersection-biased selection of those clusters.

## 8. Limit order and the remaining dimensional input

All partition identities AT3–AT23 are exact finite-graph statements for complete components. For the actual critical state, fix a finite source \(w_N\), an allowed root pair and the source scale first, then exhaust free outer boxes. The spin-defined \(R_{N,H}(x,y)\) and \(\delta_{N,H}\) converge. Hence the **combined weighted expectations** in AT7 and AT8 have limits by their exact identities.

This does not construct an infinite-volume partition quotient for two infinite IIC components. Individual \(Z_0\)'s would be infinite, and their formal cancellation is not a definition. Nor does local convergence of the four currents pass the global disjointness event or its unbounded interaction weight through a limit.

The interaction formulas require complete components because every crossing current count must be zero. Replacing \(K,L\) by their intersections with an observation box, or by the root components using only the box edges, loses this factorization at the box boundary. Extra boundary records would then have to be retained. By contrast, AT27 may deliberately use finite within-box witnesses and so passes the fixed-box local current limit in the usual direction.

The roots may move with \(N\) throughout every finite identity. The exact original \(F_{N,x}F_{N,y}\) denominators survive that motion. What is missing is a uniform estimate under the heat root law when the root distance and relevant current geometry are proportional to \(N\).

The already established local two-IIC transfer permits sublinear observation windows; [even-port-transfer, (6.1)](even-port-transfer.md) proves that their total fixed-time heat mass tends to zero. Separately, AO16 localizes the augmented fixed-root overlap only after the observation scale dominates a root-dependent shift cost. Neither result proves the physical-scale interaction hypothesis in Section 6 or the short-bridge probability in Section 7.

The augmentation interaction identity and finite-energy lemma are dimension-independent. The actual critical dimension must enter through a probability or interaction estimate at the required moving scale. This is compatible with the source note's dimension-four check: the same fixed-root augmented infinite overlap can coexist there with Gaussian macroscopic limits.

## 9. Exact finite calibration and next input

[augmentation_transfer.py](../check/augmentation_transfer.py) sums every current multiplicity exactly into three edge states: zero, positive even and odd. Choosing rational \(e^{k_e}\) makes their weights \(1,\cosh k_e-1,\sinh k_e\) rational. No cutoff on current multiplicity or numerical fit is used.

The recorded [result](../check/augmentation-transfer-result.json) passes on a path, a cycle with a chord, and a disconnected graph with nonuniform nonnegative sources, including zero source coefficients. Across all induced subgraphs it checks:

- 523 accepted-measure identities AT6 and 523 partition inequalities \(W\ge1\);
- 219 weighted two-step exchanges AT15;
- 166 three-step identities AT17;
- 48 root-pair identities AT7, including repeated roots;
- AT8 and AT9 against an independently expanded fourth spin moment.

Replacing \(W^2\) by \(W\) gives a nonzero residual in every recorded graph. This calibration checks the exterior exponent and source normalization; it is not a proof of any critical-scale estimate. The algebraic proof is Sections 2–5.

The most concrete next geometric question is whether independent vacuum geometry can select a bounded-length edge-disjoint bridge family whose **external** physical certification has positive mass under one fixed original-source heat law. The parallel analytic question is whether the disjoint-component interaction in AT20 can be controlled by its actual bond integral AT10, possibly more sharply than the exponential full-\(G\) estimate AT21.

An answer must control the original moving-root source law or its exact accepted subprobability. Fixed-root augmented overlap, an unweighted sequential-deletion comparison, and finite-energy constants whose support grows with \(N\) do not provide that control. No positive macroscopic fourth deficit, fixed power normalization, full field-law uniqueness, or conformal covariance is claimed.
