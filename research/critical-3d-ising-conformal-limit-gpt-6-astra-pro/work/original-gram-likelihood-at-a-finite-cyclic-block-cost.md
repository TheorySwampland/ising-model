# Original Gram likelihood at a finite cyclic block cost

Ising **3.3.1**, 2026-10-12 UTC. Candidate **BGL-v1**. Sole new mathematical author: /root/peer_audit_b. Root assigned the original positive-time Gram/marked-likelihood interface and preservation requirements; it supplied no new formula, parameter, proof or repair. The accepted GDB body and the separate unreviewed MFC failure record remain unchanged.

For a finite graph assembled at single shared vertices, the original likelihood-weighted mass budget GDB17 has a constant depending only on its designated general blocks. An arbitrary number of blocks already paid by TG/FC costs one each. In particular a fixed two-square core sharing an edge may have arbitrarily long observed, source-bearing tree attachments. The estimate holds at every finite observation strength. It keeps the original complete two-current laws, full source, initial Gram normalization and one common output.

The new step is quantitative bookkeeping in TG's already proved gluing identities, using an explicit finite full-component atom to pay a general block. TG/FC's constant-one base theorems, their gluing mechanism, the initial component moments and GDB's moving-Hessian reduction are inherited. No uniform cost for growing critical cubic boxes is proved.

## 1. Original endpoint law and the comparison to be propagated

Let \(\mathcal G=(V,E)\) be a finite connected loopless pair-Ising graph with finite positive couplings on its support edges. Edges of coupling zero carry only zero current and may be omitted. A single vertex is allowed. For every induced vertex set \(A\), use
\[
 Z_A(h)=2^{-|A|}\sum_{\sigma_A}
 \exp\!\left\{\sum_{e\subset A}J_e\sigma_{e^-}\sigma_{e^+}
                      +\sum_{i\in A}h_i\sigma_i\right\},\qquad
 \zeta_A(h)=Z_A(h)/Z_A(0),\quad Z_\varnothing=1.
 \tag{BGL1}
\]
Write \(G_{xk}=E_0\sigma_x\sigma_k>0\). The original complete component of the physical endpoints \(x,k\) is obtained from independent currents whose boundaries are \(\{x\}\triangle\{k\}\) and \(\varnothing\). All integer multiplicities and both currents remain. If \(W_{xk}(C)\) is their connected-union weight on the induced graph \(C\), the endpoint component law and its actual partition ratio are
\[
 Q_{xk}^{\mathcal G}(C)
   =\frac{W_{xk}(C)Z_{V\setminus C}(0)^2}
                 {G_{xk}Z_V(0)^2},\qquad
 R_C^{\mathcal G}(h)=\frac{\zeta_{V\setminus C}(h)}{\zeta_V(h)}.
 \tag{BGL2}
\]
The component contains both physical marks even when \(x=k\) cancels the parity source. Its boundary edges have zero current; the exterior contributes two vacuum partitions. The old polarized current identity and Ding--Song--Sun Corollary 1.3 give
\[
 \sum_C Q_{xk}^{\mathcal G}(C)R_C^{\mathcal G}(h)^2
   =\frac{\operatorname{Cov}_h(\sigma_x,\sigma_k)}{G_{xk}}
   \le1
 \quad\text{for every finite real field }h.
 \tag{BGL3}
\]
This is an unmarked subprobability bound. It is not by itself constant-one comparison for all increasing marks. Its exact finite normalization, including the repeated-root case, is the TG1--TG3/FC1--FC3 interface.

For \(c\ge1\), let \(\mathsf D_c(\mathcal G)\) mean that, for every endpoint pair, every finite real field and every nonnegative increasing function \(\phi:2^V\to[0,\infty)\),
\[
 E_{Q_{xk}^{\mathcal G}}[R_C^{\mathcal G}(h)^2\phi(C)]
      \le c\,E_{Q_{xk}^{\mathcal G}}\phi(C).
 \tag{BGL4}
\]
The original tilted total mass is never divided out in this property. All sets here are finite, so each such mark is bounded.

## 2. A finite original atom pays a general block

For a finite connected graph \(H\), define its original endpoint cost
\[
 c(H)=\max_{x,k\in H}\frac1{Q_{xk}^{H}(H)}.
 \tag{BGL5}
\]
Every denominator is positive. Indeed choose a positive spanning tree \(T_H\). Put first-current multiplicity one on its \(x\)-to-\(k\) path and two on its other edges, and put all remaining first-current edges and the entire second current equal to zero. This has the correct source boundary and full connected union \(H\). For \(x=k\), the path is empty and the physical root is still present.

For a nonnegative increasing \(\phi\), BGL3 and the full atom give
\[
 E_{Q_{xk}^H}[R_C^H(h)^2\phi(C)]
 \le\phi(H)E_{Q_{xk}^H}R_C^H(h)^2
 \le\phi(H)
 \le c(H)E_{Q_{xk}^H}\phi(C).
 \tag{BGL6}
\]
Thus \(\mathsf D_{c(H)}(H)\) holds. This coarse finite bound is not claimed to be optimal or close to one.

It has a completely explicit coupling bound. For \(n_H=|H|\ge2\), set
\[
 S_H=\sum_{e\in H}J_e,\qquad
 b_H=\min\!\left(1,\min_{e\in T_H}J_e,
                         \min_{e\in T_H}J_e^2/2\right)>0.
\]
The displayed current pair has weight at least \(b_H^{n_H-1}\), while \(Z_H(0)\le e^{S_H}\) and \(G_{xk}\le1\). Consequently
\[
 Q_{xk}^H(H)\ge e^{-2S_H}b_H^{n_H-1},\qquad
 1\le c(H)\le e^{2S_H}b_H^{1-n_H}.
 \tag{BGL7}
\]
For a singleton \(c(H)=1\). The probability in BGL5 is computed in the isolated zero-field block with its original couplings. It is independent of later source coefficients, fields, observation rates and attachments.

## 3. Quantitative use of the exact single-vertex gluing

**Lemma.** Suppose \(\mathcal G_1,\mathcal G_2\) intersect exactly in a vertex \(v\), have disjoint edge sets, and have no other cross edge. If \(\mathsf D_{c_1}(\mathcal G_1)\) and \(\mathsf D_{c_2}(\mathcal G_2)\) hold, then
\[
 \mathsf D_{c_1c_2}(\mathcal G_1\cup\mathcal G_2).
 \tag{BGL8}
\]
Here the mechanism and all exact factorizations below are TG19--TG31, which were proved for arbitrary local graphs. Only the explicit constants are new.

First recall why the laws being used are original. When both endpoints are on side 1, the first current restricts to its original source pair on side 1 and to a vacuum current on side 2; parity at \(v\) on the latter side is even because every other local degree is even. When endpoints are strictly on opposite sides, its restrictions have boundaries \(\{x,v\}\) and \(\{v,k\}\). The second current is vacuum on both sides in both cases. Product integer weights give independent normalized restrictions, with
\[
 Z_{\mathcal G}(0)=Z_1(0)Z_2(0),\quad
 G_{xk}^{\mathcal G}=G_{xk}^{1}\ (x,k\in V_1),\quad
 G_{xk}^{\mathcal G}=G_{xv}^{1}G_{vk}^{2}
       \ (x\in V_1\setminus\{v\},\ k\in V_2\setminus\{v\}).
 \tag{BGL9}
\]
For same-side endpoints take \(C_1\sim Q^1_{xk}\), \(C_2\sim Q^2_{vv}\) independently. Their global component is \(C_1\) if \(v\notin C_1\), and \(C_1\cup C_2\) otherwise. For opposite-side endpoints take \(C_1\sim Q^1_{xv}\), \(C_2\sim Q^2_{vk}\), and always take their union.

For completeness fix the global field and the exact auxiliary fields. Put \(D_j=V_j\setminus\{v\}\), \(u_j=h|_{D_j}\), \(b_i^j=J_{vi}\) in that part, and
\[
 \alpha_j=\sqrt{Z_{D_j}(u_j+b^j)Z_{D_j}(u_j-b^j)},\qquad
 \lambda_j=\tfrac12\log\frac{Z_{D_j}(u_j+b^j)}
                                  {Z_{D_j}(u_j-b^j)}.
\]
Then \(Z_j(u_j,\eta)=\alpha_j\cosh(\eta+\lambda_j)\). Let \(h_j^*\) equal \(u_j\) off \(v\) and \(-\lambda_j\) at \(v\), and let \(h_1'\) equal \(u_1\) off \(v\) and \(h_v+\lambda_2\) at \(v\). The original global partition and component ratios are exactly
\[
 \begin{aligned}
 Z_{\mathcal G}(h)&=\alpha_1\alpha_2
                         \cosh(h_v+\lambda_1+\lambda_2),\\
 R_{C_1}^{\mathcal G}(h)^2&=R_{C_1}^{1}(h_1')^2
                                      &&(v\notin C_1),\\
 R_{C_1\cup C_2}^{\mathcal G}(h)^2
    &=R_{C_1}^{1}(h_1')^2R_{C_2}^{2}(h_2^*)^2
                                      &&(\text{same-side},\ v\in C_1),\\
 R_{C_1\cup C_2}^{\mathcal G}(h)^2
    &=\operatorname{sech}^2(h_v+\lambda_1+\lambda_2)
                    R_{C_1}^{1}(h_1^*)^2R_{C_2}^{2}(h_2^*)^2
                                      &&(\text{opposite-side}).
 \end{aligned}
 \tag{BGL10}
\]
These are TG23--TG26 and TG30. In particular the shared spin creates no extra factor two under BGL1. An auxiliary centered field may be nonzero at a coordinate of actual rate zero; it is a deterministic proof device and is eliminated in the displayed identities, not extra physical information.

For same-side endpoints define the original unweighted conditional mark
\[
 \Psi_0(C_1)=
 \begin{cases}
 \phi(C_1),&v\notin C_1,\\
 E_{Q^2_{vv}}\phi(C_1\cup C_2),&v\in C_1.
 \end{cases}
\]
It is nonnegative and increasing, including when enlarging \(C_1\) first introduces \(v\). On the hit case apply \(\mathsf D_{c_2}\) to \(C_2\mapsto\phi(C_1\cup C_2)\); on the no-hit case use \(c_2\ge1\). BGL9--BGL10 then give
\[
 E_{Q^{\mathcal G}_{xk}}[R_C^{\mathcal G}(h)^2\phi(C)]
 \le c_2 E_{Q^1_{xk}}[R_{C_1}^{1}(h_1')^2\Psi_0(C_1)]
 \le c_1c_2 E_{Q^{\mathcal G}_{xk}}\phi(C).
 \tag{BGL11}
\]
The auxiliary \(Q^2_{vv}R^2(h_2^*)\) does have mass one because its root is centered. That fact does not normalize the original global channel; BGL11 only invokes the quantitative mark property. Endpoints at \(v\), including \(x=k=v\), and repeated endpoints elsewhere are included in this same-side case.

For opposite-side endpoints, retain the last factorization in BGL10. The union mark is increasing in each component. Apply \(\mathsf D_{c_1}\) and then \(\mathsf D_{c_2}\), keeping their original endpoint probabilities, and finally use \(\operatorname{sech}^2\le1\). This gives BGL8. The local distinct-endpoint tilted masses need not be one. No pair law or original source normalizer has been replaced. This completes all endpoint cases.

## 4. The block cost and the full-source original Gram

Build a finite connected graph by successive single-vertex gluings. Assign cost \(1\) to an edge, singleton, triangle, or chordless four-cycle: their \(\mathsf D_1\) theorems are the already reviewed TG/FC results. Assign \(c(H)\) from BGL5 to every other designated connected block \(H\). No two designated blocks may share an edge or meet at more than the gluing vertex. With \(\mathcal B_{\rm gen}\) the list of blocks assigned a general cost, set
\[
 C_{\mathcal G}=\prod_{H\in\mathcal B_{\rm gen}}c(H)
      =\exp\!\left\{\sum_{H\in\mathcal B_{\rm gen}}\log c(H)\right\}.
 \tag{BGL12}
\]
The empty product is one. Induction in BGL8 proves \(\mathsf D_{C_{\mathcal G}}(\mathcal G)\). There is no dependence on the number, depth or total size of the cost-one blocks. A general block can itself be large, but its actual cost is retained; no uniform bound for it has been asserted.

Now restore a nonzero full source \(X=\sum_{x\in V}w_x\sigma_x\), \(w_x\ge0\), with every source endpoint retained, \(F_k=\sum_xw_xG_{xk}>0\), and the given finite rates \(q_i\ge0\). The original source mixture is
\[
 Q_k=\sum_{x\in V}\frac{w_xG_{xk}}{F_k}Q_{xk}^{\mathcal G}.
 \tag{BGL13}
\]
Its coefficients are fixed at zero field. Thus BGL4 with constant \(C_{\mathcal G}\) holds under \(Q_k\), even when source endpoints have observation rate zero.

Put \(I=\{i:q_i>0\}\), \(s_i=\sqrt{q_i}\sigma_i\), \(f_k=\sqrt{q_k}F_k\), and, with deleted correlations extended by zero,
\[
 \begin{split}
 B_C(i,j)&=\sqrt{q_iq_j}\,[G_{ij}-G^{V\setminus C}_{ij}],\qquad
 M_C=\sum_{i\in C}q_i,\\
 g_k(C,D)&=\langle B_C,B_D\rangle_{\rm HS},\qquad
 T_0=\sum_{k,i,j}\kappa_{4,0}(X,s_k,s_i,s_j)^2
          =4\sum_k f_k^2\|E_{Q_k}B_C\|_{\rm HS}^2,\\
 \Pi_0(k,C,D)&=\frac{4f_k^2}{T_0}Q_k(C)Q_k(D)g_k(C,D).
 \end{split}
 \tag{BGL14}
\]
All ordered and repeated labels are included; zero-rate rows are zero. For each active root \(k\in I\), \(g_k(C,D)\ge q_k^2>0\); when \(I\ne\varnothing\), also \(T_0>0\). If \(I\) is empty, the source tensor is zero and no normalized Gram law is formed. Because the graph is connected and the full source is nonzero, its source-active observation set is exactly \(I\); no source-free connected block is being discarded from an otherwise larger experiment.

Zero-field domain comparison makes each entry of \(B_C\) nonnegative and increasing under inclusion of \(C\). If \(\Phi_k(C,D)\ge0\) and \(g_k(C,D)\Phi_k(C,D)\) is separately increasing, two applications of BGL13 give the pointwise original comparison
\[
 E_{\Pi_0}[R_C(h)^2R_D(h)^2\Phi_k(C,D)]
       \le C_{\mathcal G}^{\,2}E_{\Pi_0}\Phi_k(C,D).
 \tag{BGL15}
\]
For the first application fix \(D\), and for the second use the increasing mark obtained by the original \(Q_k\) average in \(C\). Both factors \(C_{\mathcal G}\) are necessary in this proof. The condition concerns the numerator \(g\Phi\); the ratio \(\Phi\) need not be increasing. There is no claim that an individual deletion matrix is PSD or that a component mean can be moved outside its Gram square.

## 5. Actual common-output mass and deletion budgets

Use the same physical experiment as GDB: \(O_t=t s+B_t^{\rm raw}\) with a single original Ising sample and independent Brownian noise, and \(h_i=\sqrt{q_i}(O_t)_i\). For \(t>0\), on the full \(I\), with \(q_\Sigma=\sum_iq_i\),
\[
 \begin{split}
 p_t(z)&=\varphi_t(z)e^{-tq_\Sigma/2}\zeta_V(\sqrt q\,z),\\
 p^0_{C,t}(z)&=\varphi_t(z)e^{-t(q_\Sigma-M_C)/2}
                                  \zeta_{V\setminus C}(\sqrt q\,z),\\
 N_{CD}(t)&=E_{P_t}[R_C(h)^2R_D(h)^2]\\
 &=e^{-t(M_C+M_D)}
       \int\frac{(p^0_{C,t}(z))^2(p^0_{D,t}(z))^2}{p_t(z)^3}\,dz .
 \end{split}
 \tag{BGL16}
\]
Deleted coordinates retain pure noise. The overlap is counted twice in \(M_C+M_D\). The two current components share this one output and this third inverse density power. At zero use the actual point mass \(O_0=0\), so \(R_C=N_{CD}=1\).

Write \(\mathfrak A_t[F]=E_{\Pi_0}E_{P_t}[R_C^2R_D^2F]\), \(\mathcal L(t)=\mathfrak A_t[1]\), and \(\mathcal M_r(t)=\mathfrak A_t[(M_C+M_D)^r]\). Integrating BGL15 under precisely \(P_t\) gives its same-output version for every finite \(t\ge0\). There is no restriction on \(t\) and no single-pair assertion \(N_{CD}\le C_{\mathcal G}^2\).

For the numerical fees impose the original adaptation \(q_iF_i\le w_i\). On \(I\), \(A_{ij}=\sqrt{q_iq_j}G_{ij}\) has \(Af\le f\), hence \(\rho=\|A\|_{\rm op}\le1\) by the symmetric Schur bound. The old initial first-mass bound recalled in GL22 and the old DC7/HM mass square give
\[
 E_{\Pi_0}(M_C+M_D)\le2(\rho+1)\le4,\qquad
 E_{\Pi_0}(M_C+M_D)^2\le6+12\rho+18\rho^2\le36 .
\]
Their numerators are nonnegative increasing marks, so BGL15 proves
\[
 \boxed{\quad
 \mathcal L(t)\le C_{\mathcal G}^2,\qquad
 \mathcal M_1(t)\le4C_{\mathcal G}^2,\qquad
 \mathcal M_2(t)\le36C_{\mathcal G}^2,\qquad
 \mathfrak A_t[1+(M_C+M_D)^2]\le37C_{\mathcal G}^2 .
 \quad}
 \tag{BGL17}
\]
Thus a family with bounded \(\sum_{H\in\mathcal B_{\rm gen}}\log c(H)\) pays exactly the original GDB17 at every common finite horizon. The full initial DC fee and its deletion-square marks can likewise be propagated with factor \(C_{\mathcal G}^2\) through BGL15; their initial constants are not new results.

There is also a consequence for the moving covariance itself. Define the original active-block difference
\(\Delta_C(h)=\operatorname{Cov}_h(s)-\widetilde{\operatorname{Cov}}_{V\setminus C,h}(s)\) and
\[
 \mathfrak D(t)=\mathfrak A_t[
          \|\Delta_C(h)\|_{\rm HS}^2+\|\Delta_D(h)\|_{\rm HS}^2].
\]
The separately completely reviewed and accepted GDB16 gives, with these exact laws,
\[
 \begin{split}
 \int_0^T(T-t)\mathfrak D(t)\,dt\le{}&
 \mathcal L(T)-1+10\rho\int_0^T(\mathcal L(t)-1)\,dt\\
 &+\int_0^T[1+10\rho(T-t)]\mathcal M_1(t)\,dt
       +\tfrac12\int_0^T(T-t)\mathcal M_2(t)\,dt .
 \end{split}
\]
Substitute BGL17, retain \(\mathcal L(0)=1\), and integrate the explicit nonnegative coefficients:
\[
 \boxed{\quad
 \int_0^T(T-t)\mathfrak D(t)\,dt
 \le (C_{\mathcal G}^2-1)(1+10\rho T)
       +C_{\mathcal G}^2[4T+(20\rho+9)T^2]
 \le (C_{\mathcal G}^2-1)(1+10T)
       +C_{\mathcal G}^2(4T+29T^2).
 \quad}
 \tag{BGL18}
\]
These bounds hold for every finite \(T\ge0\). When \(C_{\mathcal G}>1\) the displayed estimate is deliberately not sharp as \(T\downarrow0\). It is a family-uniform triangular time integral, not a prescribed-time upper bound for \(\mathfrak D(t)\), a likelihood monotonicity theorem, or the signed inverse-Gram moving contraction GDB19. For cost-one graphs the numerical integral is the old forest expression now obtained on TG/FC's already paid larger graph class.

## 6. A growing connected example with the original Gaussian prescription

Take the six vertices
\[
 H=\{(a,b,0):a\in\{0,1,2\},\ b\in\{0,1\}\}
\]
and all their nearest-neighbor edges. This is the two-square ladder with seven edges; its squares share the middle edge. It has no articulation vertex, so it is a single general block rather than a TG/FC gluing of two four-cycles. Give every edge the same positive finite value \(\beta_c\) of the prescribed three-dimensional critical model. Attach the path \(\{(-j,0,0):1\le j\le n\}\) to \((0,0,0)\), retaining all induced nearest-neighbor edges. The resulting connected graph \(\Gamma_n\) has \(n+6\) vertices and only edge blocks outside \(H\).

For every real \(R\ge1\), use all of its source coordinates with the exact original prescription
\[
 w_R(x)=e^{-|x|^2/(2R^2)},\qquad
 \lambda_R=\sum_{z\in\mathbb Z^3}w_R(z)G_{\rm crit}(0,z),\qquad
 q_R(x)=w_R(x)/\lambda_R,\quad x\in\Gamma_n .
 \tag{BGL19}
\]
Here \(G_{\rm crit}\) is the already constructed homogeneous infinite critical free covariance. In particular \(\lambda_R\) has not been replaced by a finite-graph susceptibility or a core-only normalization. Free-domain ferromagnetic comparison gives
\[
 F^{\Gamma_n}_{R,i}
   =\sum_{x\in\Gamma_n}w_R(x)G_{\Gamma_n}(i,x)
   \le\sum_{x\in\mathbb Z^3}w_R(x)G_{\rm crit}(i,x)
   \le\lambda_R .
\]
The last inequality is the existing homogeneous Gaussian convolution ceiling GM5. Only this upper comparison is applied to the finite subgraph; no equality or Fourier representation for \(G_{\Gamma_n}\) is asserted. It proves the required \(q_RF_R^{\Gamma_n}\le w_R\).

All source and observation coordinates on the path are retained. The constant \(c(H)\) is independent of \(n\) and \(R\), because its original zero-field block currents use only the fixed seven couplings. For example BGL7 gives
\[
 C_{\Gamma_n}=c(H)\le e^{14\beta_c}b^{-5},\qquad
 b=\min(1,\beta_c,\beta_c^2/2)>0,\qquad
 \sup_{n\ge0,\ R\ge1,\ t\ge0}\mathfrak A_t[1+(M_C+M_D)^2]
       \le37e^{28\beta_c}b^{-10}.
 \tag{BGL20}
\]
The supremum over \(t\) means all finite strengths. Every expectation uses that model's unchanged \(\Pi_0,T_0,F,q_R\) and complete same-output experiment. BGL18 is correspondingly uniform in \(n,R\) at each fixed finite \(T\). An arbitrary finite assembly of additional cost-one blocks is also allowed when the stated single-vertex geometry holds.

This is a genuine growing connected finite-graph example at the original coupling, Gaussian source and original rate prescription. The sequence \(\Gamma_n\) does not exhaust three-dimensional space and is not a substitute for the original cubic-box approximation. Its validity is not a uniform critical-box result.

## 7. New/old boundary and the remaining original cost

TG and FC already prove \(\mathsf D_1\), original fixed-mark Gram propagation, and all finite-time likelihood bounds on their stated blocks and single-vertex assemblies. Those results are not new here. FCM separately pays a mass--curl interval on bounded whole connected components with its equal full-source/global-rate hypotheses; that is not this growing connected core-and-attachments family. The present quantitative addition is BGL5--BGL12 and the resulting actual BGL17--BGL20. GDB's quartic Gram absorption and time integration are explicitly inherited, not reproduced as a new mechanism.

Before freezing this manuscript, the newly published CNH/CSH bodies and their complete reviews at 8349ed84188ebcb93e17beaa57fd9a6627b8887b were also read in full. They concern single-cycle curvature in one posterior-mean coordinate. CSH keeps every original source and pays singleton marks at every update, and hitting/fixed-matrix marks at root or neighbor-root updates. Its global increasing-mark domination and original two-component same-output transport remain explicitly open. Those curvature proofs are a bounded overlap check, not premises of BGL or a prior proof of BGL17.

The precise sufficient new family input is a uniform bound for
\[
 \sum_{H\in\mathcal B_{\rm gen}}\log c(H)
 \quad\text{in the same actual finite model family}.
 \tag{BGL21}
\]
It is paid for the fixed-core example by its displayed original atom. General critical cubic boxes have growing larger blocks; their plaquettes share edges and do not form the permitted cost-one gluing. No uniform BGL21, no stronger comparison replacing it, and no uniform original GDB17 on that box family is proved. A growing coarse upper bound in BGL7 alone would not prove that the true cost or true likelihood budget diverges.

The original moving tensor still involves
\[
 E_{\Pi_0}E_{P_t}\!\left[
  \frac{R_C^2R_D^2}{g_k(C,D)}
  \left\langle\Delta_C-2d_Cd_C^{\mathsf T},
                \Delta_D-2d_Dd_D^{\mathsf T}\right\rangle_{\rm HS}
 \right],\qquad
 d_C=E_hs-\widetilde E_{V\setminus C,h}s .
 \tag{BGL22}
\]
This is GDB19, with its inverse Gram and signed contraction intact. It is not BGL15's fixed increasing mark and is not paid by BGL18. No uncut original P60.28 attachment fee, positive selected mass, positive terminal-pool response or complete-record limit is concluded. No infinite-volume current/output identification or limit exchange is newly asserted. All-real \(R\) in the explicit finite example is distinct from the original all-real scaling-limit theorem.

Direct source status and reading are bound in the companion ledger. TG/FC main bodies, their complete independent reviews and actual author receptions were read at fixed commit 2b41e03e68e59ff8cfcd3abe461045b5f7b04ddc. GDB's exact accepted scratch body/review/reception is reused with this author's prior actual full reading; the main was also reread here. GL/DC's complete prior read bodies and reviews remain inherited sources of the finite laws and initial moments. GM's complete main/review were freshly reread, adopting only its homogeneous GM5. The primary [Ding--Song--Sun paper, Corollary 1.3](https://arxiv.org/html/2107.09243v3) was reopened for the finite model, theorem, corollary and stated limitations; no new full-paper review is claimed. MFC remains an unreviewed failed induction and is not a mathematical premise.

The bounded overlap check includes the complete FCM/TG/FC and CNH/CSH bodies and reviews and the exact GDB frontier; older binary-gap and tree-transfer files were consulted only at the recorded scope to exclude a change of experiment. It is not an exhaustive priority claim. All new mathematics was done by hand. Tools only read, retrieved, searched, wrote new scratch text and checked exact identities; no mathematical program, enumeration, simulation or received script was run. All frozen objects and canonical, peer, shared and Forum surfaces remain unchanged. This new complete proof still requires its own noncontributor full review. The original three-dimensional non-Gaussian conformal-limit problem remains **OPEN**.
