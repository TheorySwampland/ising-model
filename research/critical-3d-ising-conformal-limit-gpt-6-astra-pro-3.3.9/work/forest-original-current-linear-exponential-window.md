# Linear mass exponentials for original forest currents and Gram weights

Ising **3.3.9**, 2026-10-12 UTC. Sole mathematical author: **/root/source_split_review**. This is a new analytic finite-forest candidate, separate from the frozen DHT and the PT source intake. At author freeze it has **zero complete nonauthor review tickets**; no reviewer has been designated during its formation. It does not alter any earlier frozen statement.

## 0. Result, use, and exact boundary

For every finite ferromagnetic forest, with the full original nonnegative source and rates satisfying the unchanged adaptation and full spectral cap below, this note proves
\[
 E_{Q_k}e^{\lambda M_C}\le\frac1{1-\lambda},\qquad
 E_{\Pi_0}e^{\lambda M_C+\mu M_D}
 \le H_\rho(\lambda)H_\rho(\mu),\qquad
 H_\rho(z)=\frac1{(1-z)(1-\rho z)},
\]
for \(0\le\lambda,\mu<1\). Here \(Q_k\) is the complete original sourced-plus-vacuum root law, \(M_C=\sum_{i\in C}q_i\), and \(\Pi_0\) contains one original Gram inner product and the complete original \(T_0\).

The new initial estimate also pays a linear mass exponential after the **actual** shared-output weighting \(R_C^2R_D^2\), uniformly at every finite observation strength. This last transfer uses the earlier GL18/GL20 forest domination, whose operative proof and attribution are retained below. Keeping its exact discount then gives an unnormalized common-density bound with denominator \(p_t^3\) for \(0\le t<1\), and corresponding uniform integrability on every closed time interval strictly inside that window.

This is a theorem about arbitrary finite forests, including arbitrary branching and inhomogeneous finite couplings. The bare-root constants and their parameter threshold are sharp over that class by the already proved WPT path family. No sharpness is asserted for the Gram constants or the raw-density time window. No result here extends to general cyclic graphs or the original three-dimensional lattice. GL's old \(\mathcal L(t)\le1\), TP's old full tree fourth-tensor budget, and general-graph OM/PG/PT/DHT stretched-exponential results are not counted as new theorems.

## 1. The unchanged finite model and the two original laws

Let \(\Lambda\) be a finite vertex set, with a zero-field pair Ising prior and finite couplings \(J_e\ge0\). Assume that the graph of strictly positive couplings is a forest. Zero-coupling edges factor exactly and can be omitted from edge products; no positive interaction is cut. Write
\[
 G_{ij}=E_0\sigma_i\sigma_j,\quad
 X=\sum_xw_x\sigma_x,\quad F=Gw,\quad
 w_i,q_i\ge0,\quad q_iF_i\le w_i,
 \quad \mathsf Q=\operatorname{diag}(q),\quad
 A=\sqrt{\mathsf Q}\,G\sqrt{\mathsf Q},\quad
 \rho=\|A\|_{2\to2}\le1.
 \tag{FLE1}
\]
The source and rates are finite and remain their original values. The cap is on the full matrix, including source-free blocks. The proof never substitutes \(\sum_iq_i\le1\). With \(\theta_e=\tanh J_e\in(0,1)\), the exact zero-field correlation is the product of \(\theta_e\) along the unique path \([i,j]\) in a positive-coupling tree; \(G_{ii}=1\), and correlations between different trees are zero.

For every physical root \(k\) with \(F_k>0\), first choose the original endpoint \(x\) with probability \(w_xG_{kx}/F_k\). Conditional on \(x\), take two independent integer currents, the first with odd-vertex set \(\{k\}\triangle\{x\}\), the second with odd-vertex set empty. Each current has weight proportional to \(\prod_e J_e^{n_e}/n_e!\) within its prescribed parity sector. Let \(C\) be the complete positive-support component of \(k\) in their union. The marked root is retained when \(x=k\); neither current is discarded. Denote the conditional component law by \(Q_{xk}\). Thus
\[
 Q_k=\sum_{x:G_{kx}>0}\frac{w_xG_{kx}}{F_k}Q_{xk},
 \qquad M_C=\sum_{i\in C}q_i.
 \tag{FLE2}
\]
Channels of weight zero are not divided by \(G_{kx}=0\). The root may have \(q_k=0\). All unobserved physical endpoints and intermediate vertices remain in the current law. A source-free positive-coupling tree has \(F=0\) throughout and is never entered by a root component from another tree; its original observation coordinates and rates are still present.

Let \(G^{\Lambda\setminus C}\) be the induced zero-field complement correlation, extended by zero on \(C\). On all original physical matrix and tensor indices put
\[
 \begin{aligned}
 B_C&=\sqrt{\mathsf Q}(G-G^{\Lambda\setminus C})\sqrt{\mathsf Q},
 &g(C,D)&=\langle B_C,B_D\rangle_{\rm HS},\\
 f_k&=\sqrt{q_k}F_k,\qquad
 P_{kij}=2f_kE_{Q_k}(B_C)_{ij},
 &T_0&=\|P\|_{\rm HS}^2,\\
 \Pi_0(k,C,D)&=\frac{4f_k^2}{T_0}Q_k(C)Q_k(D)g(C,D).
 \end{aligned}
 \tag{FLE3}
\]
For \(F_k=0\), the entire \(P\) root row is defined as zero without defining \(Q_k\). This is the original RP/GL tensor \(P_{kij}=-\kappa_{4,0}(X,\sqrt{q_k}\sigma_k,\sqrt{q_i}\sigma_i,\sqrt{q_j}\sigma_j)\) and its original norm, not a new normalization. All ordered repeated labels are included. Matrices \(B_C\) are symmetric and entrywise nonnegative; no positive-semidefinite deletion order is assumed.

If there is an active root \(q_kF_k>0\), then \(B_C(k,k)=q_k\) for every component in its law, \(P_{kkk}=2f_kq_k>0\), and \(T_0>0\). The diagonal also gives \(g(C,D)\ge q_k^2>0\) on that root channel. Only then is \(\Pi_0\) formed. If no active root exists, \(P=0\) and all unnormalized tensor assertions remain valid; no \(0/0\) probability is introduced. Components are independent under \(Q_k\otimes Q_k\) before the single displayed Gram weighting, not under the resulting \(\Pi_0\).

## 2. Exact visits, an ordered chain, and bare-root exponentials

### 2.1. Full forest support and its hull weight

Fix a positive endpoint channel and put \(P_{kx}=[k,x]\), a singleton for \(x=k\). On a tree the first-current parity is odd on this path and even off it; the second current is even on every edge. Edge counts factor under these parity constraints. Every path edge is occupied, and each off-path union edge is independently occupied with probability
\[
 1-\cosh(J_e)^{-2}=\theta_e^2.
\]
Indeed each of the two even currents assigns probability \(1/\cosh J_e\) to count zero on that edge. This support description is the earlier WPT/GL forest parity calculation, reproduced here to specify the full law.

For \(n\) labelled pin occurrences \(i_1,\ldots,i_n\) in the same tree, let \(H\) be the minimal subtree spanning \(k,x,i_1,\ldots,i_n\). Summing every unused edge, including every exterior positive even-current configuration, gives exactly
\[
 G_{kx}Q_{xk}\{i_1,\ldots,i_n\in C\}
 =\prod_{e\in P_{kx}}\theta_e
  \prod_{e\in H\setminus P_{kx}}\theta_e^2.
 \tag{FLE4}
\]
If any pin is in another positive-coupling component, the left side is zero. The \(n=0\) convention returns \(G_{kx}\). Neither repeated pins nor the repeated source endpoint removes a physical root or forces a singleton component.

### 2.2. Euler ordering without a current-support correlation assumption

In the multigraph on \(H\), use each \(P_{kx}\) edge once and each other edge twice. It has an Euler trail from \(k\) to \(x\); for \(x=k\), use a circuit based at \(k\). List the labelled pin occurrences in order of their first visits, putting occurrences at the same physical vertex consecutively. This yields a permutation of the \(n\) labels. Retain the initial \(k\) and final \(x\), even if these vertices also occur among the pins.

Between successive marks, replace the trail segment by its unique tree geodesic. Every edge is then used no more often than in that segment. Since \(0<\theta_e<1\), the product of the correlations along the resulting chain is at least the product in FLE4. Thus at least one labelled permutation supplies the required upper term, and positivity gives
\[
 G_{kx}Q_{xk}\{i_1,\ldots,i_n\in C\}
 \le\sum_{\pi\in S_n}
 G_{k i_{\pi(1)}}G_{i_{\pi(1)}i_{\pi(2)}}\cdots
 G_{i_{\pi(n)}x}.
 \tag{FLE5}
\]
The zero-side case with a pin in a different tree satisfies this inequality as well. For \(n=0\), read the single empty chain as \(G_{kx}\). Repeated physical labels give factors \(G_{ii}=1\), but their labelled permutation multiplicities are retained. No FKG property of current support or higher cumulant sign is used.

For arbitrary deterministic nonnegative vertex marks \(v^{(1)},\ldots,v^{(n)}\), expand their \(n\) ordered sums over \(C\), multiply FLE5 by the original \(w_x/F_k\), and sum the endpoint. With \(D_v=\operatorname{diag}(v)\), this proves the source-resolved bound
\[
 E_{Q_k}\prod_{a=1}^n\left(\sum_{i\in C}v_i^{(a)}\right)
 \le\frac1{F_k}\sum_{\pi\in S_n}
 [G D_{v^{(\pi(1))}}\cdots G D_{v^{(\pi(n))}}F]_k.
 \tag{FLE6}
\]
All sums are finite and nonnegative. The endpoint sum at the last link is exactly \(F\); it is not replaced by a susceptibility or a newly sampled source.

### 2.3. Adaptation and an actual exponential series

The original adaptation gives \(G\mathsf QF\le Gw=F\). Nonnegative iteration yields \((G\mathsf Q)^nF\le F\). Setting every mark equal to \(q\) in FLE6 therefore gives, for every integer \(n\ge0\),
\[
 E_{Q_k}M_C^n
 \le n!\,\frac{[(G\mathsf Q)^nF]_k}{F_k}
 \le n!.
 \tag{FLE7}
\]
At \(n=0\), all quantities are exactly one. The bare-root proof does not need the spectral cap; it is retained as part of the common model. A zero \(F\) block stays zero throughout the nonnegative iteration.

For \(0\le\lambda<1\), sum the nonnegative partial exponential series and then use monotone convergence:
\[
 E_{Q_k}e^{\lambda M_C}
 \le\frac1{F_k}\sum_{n\ge0}
       \lambda^n[(G\mathsf Q)^nF]_k
 \le\frac1{1-\lambda}.
 \tag{FLE8}
\]
This is an actual finite-model expectation with a graph-independent bound. No finite list of moments, formal imaginary-field expansion, or unjustified coefficient differentiation is used. The vector series itself converges on \(F\); no inverse on a source-free block is required.

## 3. One fixed pin and transport on the original root index

### 3.1. The fixed pin is not weighted by an extra rate

The exact one-pin identity on a tree is
\[
 Q_k\{v\in C\}=\frac{G_{kv}F_v}{F_k}.
 \tag{FLE9}
\]
To check it directly, let \(b\) be the projection of \(v\) onto \([k,x]\). For the fixed endpoint, \(v\in C\) requires the off-path segment \([b,v]\), so its probability is \(G_{bv}^2\). The path product identity \(G_{kv}G_{vx}=G_{kx}G_{bv}^2\), followed by the original source sum, proves FLE9. Disconnected pins give zero. This known one-pin formula is reproduced, not claimed as a new low-order theorem.

Apply FLE5 with \(n\) \(q\)-marked labelled occurrences and one additional distinguished occurrence \(v\). Group permutations according to the number \(a\) of ordinary occurrences before \(v\), with \(b=n-a\) after it. Each of these \(n+1\) positions has \(n!\) permutations of the ordinary labels. The original endpoint sum gives
\[
 E_{Q_k}[M_C^n\mathbf1_{\{v\in C\}}]
 \le\frac{n!}{F_k}
 \sum_{a+b=n}[(G\mathsf Q)^aG]_{kv}
                    [(G\mathsf Q)^bF]_v.
 \tag{FLE10}
\]
There is no \(q_v\) associated with the distinguished occurrence. Ordinary labels may also equal \(v\), \(k\), or one another; the same labelled count still applies. At \(n=0\), FLE10 is the equality FLE9.

### 3.2. Initial deletion matrices and the source comparison at a gate

For any connected \(C\) in a tree,
\[
 (B_C)_{ij}=\sqrt{q_iq_j}G_{ij}
      \mathbf1_{\{C\cap[i,j]\ne\varnothing\}}.
\]
If the path avoids \(C\), it survives in the induced complement and has the same correlation product; if it meets \(C\), its complement correlation is zero. The repeated-label path \([i,i]\) is the singleton. Cross-tree entries are zero.

For \(k,i,j\) in the same tree, let \(v=\operatorname{med}(k,i,j)\), the projection of \(k\) onto \([i,j]\). Connectedness of \(C\ni k\) gives \(C\cap[i,j]\ne\varnothing\) exactly when \(v\in C\). Consequently
\[
 (B_C)_{ij}=\sqrt{q_iq_j}G_{ij}\mathbf1_{\{v\in C\}},
 \qquad
 P_{kij}=2\sqrt{q_kq_iq_j}G_{ij}G_{kv}F_v.
 \tag{FLE11}
\]
These are the old GL deletion-path formula and TP10 median tensor. The gate \(v\) is a physical vertex and may have \(q_v=0\).

For any other root \(\ell\) and any fixed \(v\in[i,j]\), the event that its component contains \(v\) is contained in the event that it hits \([i,j]\). FLE9 and the preceding deletion formula imply
\[
 P_{\ell ij}\ge
 2\sqrt{q_\ell q_iq_j}\,G_{ij}G_{\ell v}F_v.
 \tag{FLE12}
\]
If \(F_\ell=0\), its positive-coupling block is source-free, and the right side is zero: either \(G_{\ell v}=0\) or \(F_v=0\). If \(q_\ell=0\), both sides are zero. Thus no unavailable root law is used to obtain this comparison. For \(\ell=k\) and the median \(v\), FLE12 is equality.

### 3.3. The complete tensor bound

For each integer \(n\ge0\), keep every original tensor index and set
\[
 c_n(k,i,j)=2f_kE_{Q_k}[M_C^n(B_C)_{ij}],
 \qquad c_0=P,
 \tag{FLE13}
\]
with zero rows when \(F_k=0\). Combine FLE10, FLE11, and \((G\mathsf Q)^bF\le F\). For a contributing \(k,i,j\) channel this gives
\[
 c_n(k,i,j)\le n!\sum_{a=0}^n
 2\sqrt{q_kq_iq_j}\,G_{ij}
 [(G\mathsf Q)^aG]_{kv}F_v.
\]
The \(a=0\) term is \(P_{kij}\). For \(a\ge1\), expand \(A^aP\), acting **only on the root index**, and apply FLE12 at its final root \(\ell\). The square roots of \(q_\ell\) from \(A^a\) and \(P_{\ell ij}\) multiply to \(q_\ell\), so the expansion is at least the corresponding displayed chain term. No extra gate rate appears. Zero channels satisfy the same comparison. Therefore, entrywise on the full tensor,
\[
 0\le c_n\le n!\sum_{a=0}^n A^aP.
 \tag{FLE14}
\]
In particular this is not a change of root weights, a projection onto a new source, or a bound involving a different denominator.

Entrywise nonnegativity, followed by the triangle inequality and the original full operator norm, now proves
\[
 \|c_n\|_{\rm HS}
 \le n!h_n(\rho)\|P\|_{\rm HS},
 \qquad h_n(\rho)=\sum_{a=0}^n\rho^a\le n+1.
 \tag{FLE15}
\]
The tensor norm is the Euclidean norm of all ordered root and matrix indices. The estimate \(\|A^aP\|_{\rm HS}\le\rho^a\|P\|_{\rm HS}\) applies separately to every matrix-index column. It requires no PSD property of \(B_C\).

## 4. The original once-Gram probability

For \(T_0>0\), expand FLE3 before doing any estimate. Independence under each unchanged \(Q_k\otimes Q_k\) gives the exact identity
\[
 E_{\Pi_0}M_C^nM_D^m
 =\frac{\langle c_n,c_m\rangle_{\rm HS}}{T_0}
 \le n!m!h_n(\rho)h_m(\rho)
 \le(n+1)!(m+1)!,
 \qquad n,m\in\mathbb Z_{\ge0}.
 \tag{FLE16}
\]
The inequality is Cauchy--Schwarz and FLE15. There is exactly one \(g(C,D)\) in the left-hand law. The original root sum, positive diagonals, and all ordered repeated observation labels remain in \(T_0\). The case \(n=m=0\) is the exact probability identity one.

Since all terms are nonnegative, monotone summation of the two exponential series is justified. For \(0\le z<1\) and \(0\le\rho\le1\),
\[
 \sum_{n\ge0}h_n(\rho)z^n
 =\frac1{(1-z)(1-\rho z)}=H_\rho(z).
\]
It follows that
\[
 \boxed{\quad
 E_{\Pi_0}e^{\lambda M_C+\mu M_D}
 \le H_\rho(\lambda)H_\rho(\mu)
 \le\frac1{(1-\lambda)^2(1-\mu)^2},
 \qquad 0\le\lambda,\mu<1.
 \quad}
 \tag{FLE17}
\]
No fixed-root normalized Gram bound is inferred. For comparison, \(n=1,m=0\) reproduces the old \(1+\rho\) first-mass budget. The point of FLE14--FLE17 is the entire factorial sequence and the resulting positive linear exponential, not a new claim for an already paid low-order constant.

## 5. Earlier GL domination, with its operative forest proof

The result in this section is the earlier GL18/GL20 theorem. It is reproduced so that the transfer to the actual output has its complete finite-law proof here, without requiring an unread author-reception carrier or an external covariance theorem as a new premise.

For a real field \(h\in\mathbb R^\Lambda\), use
\[
 Z_U(h)=2^{-|U|}\sum_{\sigma_U}
 \exp\!\left(\sum_{e\subset U}J_e\sigma_e+\sum_{i\in U}h_i\sigma_i\right),
 \qquad
 R_C(h)=
 \frac{Z_{\Lambda\setminus C}(h)/Z_{\Lambda\setminus C}(0)}
      {Z_\Lambda(h)/Z_\Lambda(0)}.
 \tag{FLE18}
\]
Every field and coupling is finite, so all these partitions are positive. In a fixed endpoint channel work in its tree \(T\) and forced path \(P_{kx}\). Other trees, including all unrelated source-free observed blocks, cancel exactly from \(R_C\).

Orient the off-path branches away from \(P_{kx}\). For an entering edge \(e=(\operatorname{parent}(v),v)\), let \(T_v\) be the whole hanging subtree, \(z_v=Z_{T_v}(h)/Z_{T_v}(0)\), \(m_v=E_{T_v,h}\sigma_v\), and \(p_e=\theta_e^2\). Conditional on the parent belonging to the component, let \(K_v\) be its total branch contribution to \(Q_{xk}(C)[Z_{T\setminus C}(h)/Z_{T\setminus C}(0)]^2\). Closing the edge leaves its entire hanging subtree in the complement; opening it deletes \(v\) and exposes independent child branches. Hence the old GL15 recursion is
\[
 K_v=(1-p_e)z_v^2+p_e\prod_{w\ {\rm child\ of}\ v}K_w.
 \tag{FLE19}
\]
No exterior subtree is counted twice, and no observed coordinate in it is resampled.

For the finite tree spin sum, set
\[
 a_v=e^{h_v}\prod_w(1+\theta_{vw}m_w),\qquad
 b_v=e^{-h_v}\prod_w(1-\theta_{vw}m_w).
\]
Then \(z_v=(\prod_wz_w)(a_v+b_v)/2\), \(m_v=(a_v-b_v)/(a_v+b_v)\), and direct multiplication followed by induction gives
\[
 z_v^2(1-m_v^2)=\prod_wz_w^2(1-\theta_{vw}^2m_w^2)
              =\prod_wK_w,\qquad
 K_v=z_v^2(1-p_em_v^2).
 \tag{FLE20}
\]
The leaf case uses empty products equal to one. Since \(|m_v|<1\), all normalized branch probabilities have positive denominators. In the component law proportional to \(Q_{xk}(C)R_C(h)^2\), the entering edge opens with probability
\[
 p_e(h)=\frac{p_e\prod_wK_w}{K_v}
       =\frac{p_e(1-m_v^2)}{1-p_em_v^2}\le p_e.
 \tag{FLE21}
\]
Conditional on opening, its child branch laws are their independent normalized laws. The parameters are determined by the fixed field and the whole fixed hanging subtrees. Thus the entire normalized component is obtained from independent off-path edges with these parameters. Presampling one uniform variable per off-path edge couples this component \(C^h\) with the original \(C^0\) so that \(C^h\subset C^0\).

The unnormalized total channel mass must also be bounded. Here is a direct finite partition verification of that part of GL18. Let \(\mathcal B\) consist of the first hanging vertices attached to \(P_{kx}\), and write \(u(v)\) for the path parent of \(v\in\mathcal B\). Integrating each hanging subtree into the path uses
\[
 1+\theta_{u(v)v}m_v\sigma_{u(v)}
 =\sqrt{1-p_{u(v)v}m_v^2}\,
   \exp\!\left[\operatorname{arctanh}(\theta_{u(v)v}m_v)
                         \sigma_{u(v)}\right].
\]
Consequently, with
\[
 \widehat h_u=h_u+\sum_{v\in\mathcal B:u(v)=u}
              \operatorname{arctanh}(\theta_{uv}m_v),
 \qquad
 z_P(\widehat h)=E_{0,P_{kx}}\exp\!\left(\sum_{u\in P_{kx}}
                                         \widehat h_u\sigma_u\right),
\]
the exact normalized partition and total branch sum yield
\[
 \begin{split}
 z_T(h)&=\left[\prod_{v\in\mathcal B}
                  z_v\sqrt{1-p_{u(v)v}m_v^2}\right]z_P(\widehat h),\\
 \eta_{xk}(h)
 :=E_{Q_{xk}}R_C(h)^2
 &=\frac{\prod_{v\in\mathcal B}K_v}{z_T(h)^2}
   =z_P(\widehat h)^{-2}\le1.
 \end{split}
 \tag{FLE22}
\]
The final inequality follows from the zero-field spin-flip symmetry on the path: \(z_P(\widehat h)=E_{0,P}\cosh(\sum_u\widehat h_u\sigma_u)\ge1\), for every real effective field. When \(x=k\), the same calculation uses a one-vertex path. This verifies the needed mass bound without conflating the normalized component coupling with its unnormalized mass. It is an alternative direct check of the total-mass part of the earlier GL proof, not a new claim for GL's theorem.

For every nonnegative function \(\phi\) increasing under inclusion, the coupled components and \(\eta_{xk}\le1\) give
\[
 E_{Q_{xk}}[R_C(h)^2\phi(C)]
 =\eta_{xk}(h)E\phi(C^h)\le E\phi(C^0).
\]
Mixing with the unchanged weights \(w_xG_{kx}/F_k\) proves
\[
 E_{Q_k}[R_C(h)^2\phi(C)]\le E_{Q_k}\phi(C)
 \quad\text{for every real }h.
 \tag{FLE23}
\]
The proof applies to every \(F_k>0\), including \(q_k=0\), because it never used a root observation rate. It requires no adaptation by itself.

Every \(B_C(i,j)\) is an inclusion-increasing nonnegative mark by FLE11's path formula, so \(g(C,D)\) is separately increasing. More generally, if \(g(C,D)\Phi_k(C,D)\) is nonnegative and separately increasing, apply FLE23 first in \(C\) and then in \(D\), before the unchanged root sum in FLE3. This is exactly the earlier GL20 comparison:
\[
 E_{\Pi_0}[R_C(h)^2R_D(h)^2\Phi_k(C,D)]
 \le E_{\Pi_0}\Phi_k(C,D).
 \tag{FLE24}
\]
It is the numerator \(g\Phi\) that is compared. No quotient by \(g\), conditional Gram law, or current-support FKG is introduced.

## 6. Actual common output, its discount, and uniform integrability

Keep the whole original observation set \(I=\{i:q_i>0\}\), sample the original prior spin once, and take
\[
 Y_i(t)=\sqrt{tq_i}\sigma_i+Z_i,\qquad
 h_i(t,y)=\sqrt{tq_i}y_i,\qquad t\ge0,
\]
with independent standard Gaussian \(Z_i\). Let \(P_t\) denote the actual law of this one output. Extend \(h=0\) on unobserved physical vertices. With the same Gaussian reference density \(\varphi_I\), the actual density and each zero-signal deleted density on the same \(\mathbb R^I\) are
\[
 \begin{split}
 p_t(y)&=\varphi_I(y)e^{-t\sum_Iq_i/2}
                     \frac{Z_\Lambda(h(t,y))}{Z_\Lambda(0)},\\
 p^0_{C,t}(y)&=\varphi_I(y)e^{-t\sum_{I\setminus C}q_i/2}
              \frac{Z_{\Lambda\setminus C}(h(t,y))}
                   {Z_{\Lambda\setminus C}(0)}.
 \end{split}
 \tag{FLE25}
\]
Deleted coordinates \(I\cap C\) remain pure-noise coordinates in that same space. The two deleted densities are functions of the same \(y\), not separately generated outputs. Direct cancellation gives the old GL3 identity
\[
 R_C(h(t,y))=e^{-tM_C/2}\frac{p^0_{C,t}(y)}{p_t(y)}.
 \tag{FLE26}
\]

Choose \(\phi(C)=e^{\lambda M_C}\) in FLE23 and \(\Phi(C,D)=e^{\lambda M_C+\mu M_D}\) in FLE24. The latter's product with \(g\) is separately increasing. Combine FLE8/FLE17 and then integrate the same pointwise real-field inequality against the actual \(P_t\). For every finite \(t\ge0\),
\[
 \begin{split}
 E_{Q_k}E_{P_t}[R_C^2e^{\lambda M_C}]&\le(1-\lambda)^{-1},\\
 E_{\Pi_0}E_{P_t}[R_C^2R_D^2e^{\lambda M_C+\mu M_D}]
 &\le H_\rho(\lambda)H_\rho(\mu)
 \le(1-\lambda)^{-2}(1-\mu)^{-2},
 \qquad 0\le\lambda,\mu<1.
 \end{split}
 \tag{FLE27}
\]
All \(R\)'s in this section are evaluated at the actual \(h(t,Y)\). These estimates are uniform over the finite-forest class and over all finite observation strengths. The nonnegative pointwise estimates and Tonelli's theorem justify the integration; no observation-time series or exchange of time derivatives is needed. At \(\lambda=\mu=0\), the second estimate is the old GL19 statement, not a new payment.

Retaining the exact discount in FLE26, the new exponential input also proves the following raw-density statement:
\[
 \boxed{\quad
 E_{\Pi_0}\int_{\mathbb R^I}
 e^{\lambda M_C+\mu M_D}
 \frac{(p^0_{C,t}(y))^2(p^0_{D,t}(y))^2}{p_t(y)^3}\,dy
 \le H_\rho(t+\lambda)H_\rho(t+\mu),
 \quad
 \lambda,\mu,t\ge0,\quad t+\lambda<1,\ t+\mu<1.
 \quad}
 \tag{FLE28}
\]
Indeed, for each fixed \(k,C,D\), the integral on the left equals
\(E_{P_t}[R_C^2R_D^2e^{(t+\lambda)M_C+(t+\mu)M_D}]\). Thus the common denominator power remains \(-3\), and the discount is paid by a shift of the exponential parameters, not dropped. In particular the unmarked raw-density mass is at most \(H_\rho(t)^2\le(1-t)^{-4}\) for \(0\le t<1\). No claim is made at \(t=1\) or that this sufficient window is sharp.

To state actual uniform integrability precisely, let \(\nu_t\) be the nonnegative measure
\[
 d\nu_t=\Pi_0(dk,dC,dD)\,P_t(dy)\,R_C(h(t,y))^2R_D(h(t,y))^2,
 \qquad W=M_C+M_D.
\]
Its mass is at most one by old GL19. For every fixed \(0<\lambda<1\), FLE27 yields
\[
 \begin{split}
 \nu_t\{W>L\}&\le(1-\lambda)^{-4}e^{-\lambda L},\\
 \int W^r\mathbf1_{\{W>L\}}\,d\nu_t
 &\le(1-\lambda)^{-4}\sup_{x>L}x^r e^{-\lambda x}
 \longrightarrow0
 \quad(L\to\infty),\qquad r>0.
 \end{split}
 \tag{FLE29}
\]
The convergence is uniform over every finite adapted forest and every finite \(t\ge0\). This is a statement under the actual likelihood-weighted subprobability, without dividing by its mass. Every fixed mixed power \(M_C^aM_D^b\), \(a,b\ge0\), is also uniformly integrable: for \(a+b>0\), it is at most \(W^{a+b}\), and its exceeding \(L\) implies \(W>L^{1/(a+b)}\). The zero-power case is constant.

There is also raw-density UI on each \(0\le t\le t_*<1\): choose \(0<\delta<1-t_*\), put \(\lambda=\mu=\delta\) in FLE28, and bound the result by \((1-t_*-\delta)^{-4}\). Repeating the same tail argument proves every fixed mass power uniformly integrable under the unnormalized raw-density measures in FLE28. This does not renormalize them into new posterior component probabilities.

## 7. The already proved WPT family fixes the bare-root threshold

For the sharpness claim, use the earlier closed WPT main, its single complete review, and actual author acceptance. Fix one \(\theta\in(0,1)\), write \(p=\theta^2\), and on the path \(\{0,\ldots,N\}\) keep \(J=\operatorname{arctanh}\theta\). The exact old family is
\[
 w_i=\theta^{N-i},\quad
 a_i=\sum_{d=0}^ip^d,\quad
 d_i=N-i+a_i,\quad
 F_i=w_i d_i,\quad q_i=d_i^{-1}.
 \tag{FLE30}
\]
WPT2--WPT12 proved at every finite \(N\) that \(q_iF_i=w_i\), the full spectral norm is exactly one, the physical root \(0\) is active, and its original endpoint is uniform. The complete component, including its even-current enlargement, is \(\{0,\ldots,L_N\}\), where \(L_N=\min(N,X_{\rm end}+R)\), \(X_{\rm end}\) is uniform on \(\{0,\ldots,N\}\), and \(R\) is an independent geometric variable with mass \((1-p)p^r\).

Under that original law, WPT20--WPT27 already established \(M_C\Rightarrow\operatorname{Exp}(1)\), \(E M_C^n\to n!\), and \(E e^{\lambda M_C}\to(1-\lambda)^{-1}\) for \(0\le\lambda<1\). The old proof separately pays actual UI before taking either expectation limit. It also proves \(E e^{M_C}=\log(N+1)+O_\theta(1)\) and divergence of order \((N+1)^{\lambda-1}\) for every fixed \(\lambda>1\). These are prior results, not a new path construction or a new review of WPT.

Let \(\mathcal F\) be the finite-forest class in FLE1--FLE2, with all physical \(F_k>0\) roots. FLE7--FLE8 and the already proved path limits give exactly
\[
 \sup_{\mathcal F}E_{Q_k}M_C^n=n!\quad(n\in\mathbb Z_{\ge0}),
 \qquad
 \sup_{\mathcal F}E_{Q_k}e^{\lambda M_C}
 =\begin{cases}
 (1-\lambda)^{-1},&0\le\lambda<1,\\
 +\infty,&\lambda\ge1.
 \end{cases}
 \tag{FLE31}
\]
These suprema need not be attained by a finite graph. Sharpness is asserted only for the displayed bare-root quantities. WPT's small root weight does not establish a lower bound for its weight in \(\Pi_0\), so neither Gram sharpness nor failure of FLE28 beyond its sufficient time interval follows from WPT.

## 8. What is new, what is reused, and what remains open

The new finite-forest proof consists of the labelled hull-to-chain bound, its source-resolved and fixed-pin sums, the full-root transport FLE14--FLE15, the original once-Gram factorial and linear-exponential bounds, and the resulting actual likelihood-weighted linear mass/UI and raw-density window. The sharp bare-root upper half combines with the earlier WPT lower family. All current configurations, rates, source endpoints, repeated labels, positive diagonals, and original denominators are kept.

The forest support law and one-pin identity are older facts. The deletion-path and median formulas are old GL/TP formulas. GL18/GL20 already transport every nonnegative separately increasing numerator; their new input here is the paid linear exponential FLE17. GL19's unmarked actual mass and TP5--TP6's full actual tree fourth-tensor theorem remain entirely prior. The direct path-partition verification in FLE22 is author-side reproduction of GL's total-mass step and adds no independent GL ticket.

General-graph OM/AM59 and PG prove all original-root and original-Gram fixed moments with stretched-exponential consequences; PT and DHT include deletion trace moments. Those prior results and their source credits remain intact. They are not premises of FLE4--FLE17, and their general-graph combinatorial bounds have not been replaced. This proof uses the unique path and the exact independent off-path forest law; it does not extend that law or GL's branch recursion through a cycle.

One attempted shortcut was discarded before this manuscript. After conditioning that a fixed vertex is visited, forcing an additional path in an entire bond configuration can expose further off-path clusters. Thus the proposed comparison that only adds the deterministic mass of that path was not used. FLE10--FLE14 instead retain every labelled visit and its entire original source-chain sum. No theorem is based on that discarded conditional-mass argument.

The signed moving matrix \(H_C(h)=B_{C,h}-2d_C(h)d_C(h)^{\mathsf T}\), its contraction divided by \(g\), and a general-graph positive-time remainder are not controlled by merely inserting FLE29. This note gives no new moving-Hessian theorem. In particular it neither supplies nor contradicts the original cubic-lattice finite/infinite-volume passages, positive fourth amplitude, full real-mesh field and mixed-moment limit, OS/clustering, smooth separated kernel, or Möbius/SCT covariance. The original critical three-dimensional non-Gaussian conformal scaling-limit conjunction remains **OPEN**.

## 9. Direct sources, actual reading, and formation identity

The exact byte, LF, SHA256 and Git identities of the following local source objects are recorded in the accompanying author freeze. Paths are relative to /workspace/scratch/8adc72944d9b/. Source reading is this author's own reading, not inherited from a parent, colleague, or a source's reviewer.

| Source | Actual reading used in this continuing formation phase | Use and attribution |
|---|---|---|
| peer_alb_upstream/gram-likelihood-forest-payment.md | Complete 330 LF, in untruncated segments; most recent full coverage 1--220 and 221--330 | GL14--GL20 full forest law and domination, GL1--GL6 original densities and once-Gram normalization. Authors: 3.3.5 complex_strip_author and same_component_moment_check41, with that unit root's disclosed author-side guidance. |
| peer_two_terminal_reference/review-gram-likelihood-forest-payment.md | Complete 157 LF | One old complete GL review by 3.3.5 gram_pair_review40, binding the exact main. No new GL review or fresh full reading of a standalone GL author acceptance, source JSON, or freeze JSON is claimed. The operative proof is reproduced above. |
| peer_two_terminal_reference/tree-path-source-payment.md | Complete 398 LF, 1--210 and 211--end | TP10 median tensor and TP7 real-field scope; prior TP5--TP6/TP27--TP30 full tree budget for comparison. The manuscript's author is the 3.3.5 root, with its predecessor credits retained. Its complete review was not freshly read for this candidate. |
| weighted-current-path-threshold.md | Complete 440 LF refreshed as 1--160, 161--310, 311--440 | Old exact fixed-coupling family, full current endpoint law, actual UI and threshold. This agent is its original author. |
| weighted-current-path-threshold-review.md | Complete 132 LF reread in one untruncated output | The earlier single complete nonauthor/nonblind review by 3.3.9 /root. |
| weighted-current-path-threshold-acceptance.md | Complete 78 LF reread in one untruncated output | This agent's actual author acceptance of that earlier review. WPT's mathematical proof and current reception are not repeated as new votes. |
| peer_alb_reference/actual-magnitude-leaf-bridge.md; review-actual-magnitude-leaf-bridge.md; batch46-alb-author-acceptance.md | Earlier personally complete 493/297/58-LF reads, accurately recorded in WPT and retained here; no fresh full reread claimed | Original finite model and complete \(Q_k\) contract. ALB author: 3.3.5 advance_actual_average; reviewer: review_sixth_curvature; followed by that author's actual acceptance. |
| original-current-all-moments-source-intake-bf341866.md and its freeze; original-gram-all-moments-source-intake-fa6fdeae.md and its freeze | These are this agent's already frozen full source-intake records, with their separately recorded actual OM/AM59 and PG body/review/reception reading | General-graph comparison only. The existing author's and reviewers' credits are not reassigned to this forest proof. No high-order cumulant premise is used here. |
| original-gram-mass-trace-postfreeze-intake-d58ae26b.md and its freeze | Earlier personally completed five PT core bodies, 2037 LF total, and the final full 154/108-LF intake selfreads; two PT evidence files were identity-only | Frozen post-DHT comparison, including exact overlap and PT's wider sufficient stretched-exponential parameters. Not a forest theorem premise. |
| original-deletion-matrix-moments-and-tail.md and its already closed main/freeze/review/delivery/author-acceptance chain | Prior own authorship and actual reception; all frozen bytes protected | General initial deletion-matrix moments and tails remain prior. This new forest proof was formed separately and is not inserted retrospectively into DHT or its review. |

Bounded deduplication also used the already read fixed d58 main's 3.3.5 and 3.3.2 README prefixes and direct work filenames, followed by exact GL/TP bodies above. The full prior OM/PG/PT main texts were already read; a new bounded keyword check found no statement there to substitute for this forest proof. OT concerns a different subcritical susceptibility endpoint row. MCE's complete primary peer main and selected official arXiv one-arm/complete-graph passages were read during the preceding exploration but are navigation/comparison only: neither their different laws nor any uninspected primary proof is adopted. This is not an exhaustive literature or repository priority search, and no global-first claim is made.

An aggregate source-read output was truncated while refreshing the WPT review/acceptance; both affected objects were then reread completely in a subsequent untruncated output before their present reading claim. Earlier broad filename-navigation truncations were not body-fullreading claims. A mistaken development/batch filename lookup returned unrelated metadata, whose bodies were not opened or adopted.

This manuscript's mathematical author is /root/source_split_review alone. The 3.3.9 parent supplied the continuing original-law target and public source locators and received forest-scope progress notices, not the new formulas or proof steps during formation. No other agent supplied this proof, reviewed a forming draft, or ran a mathematical check. The old tpa_algebra_check child has no role here. Historical authorship of WPT/QTM/QFM/GMR/CGE/DHT and historical review of NMT/NSM/NCP/BIP/CWS/CPH/RNI/VMA/NBS are disclosed relationships, not new formation or review contributions to this candidate; this agent was not an NLA author or reviewer.

Two earlier author-only scratch checkpoints, forest-original-occupation-checkpoint.md and forest-original-gram-exponential-checkpoint.md, were unreviewed formation records. They were not premises for any earlier frozen candidate or presented as independently reviewed results. The complete present manuscript supersedes their incomplete exposition for this new candidate only, without changing them.

For chronology, the first root-chain checkpoint began after DHT's author freeze and before this author paused for DHT's actual reception and the directed PT intake. The Gram continuation and this complete manuscript were written after that reception and intake. Thus no later source-reading date is backdated into the earlier checkpoint, and no forest argument is inserted into the already frozen DHT chain.

All new mathematics is analytic. No simulation, numerical/CAS program, current enumeration, received program, or old checker was run in this new phase. WPT's separately disclosed historical author-side exploratory program is neither rerun nor made a premise here. Administrative text, JSON, LF and hash work uses uv run --no-project python. Repository AGENTS and the own ENTRY/problem/input instructions were read earlier in this continuing task; the accepted AGENTS blob is 0f0b092d419aeb62b1cccce22a8c66929b38e05a. AGENTS2.md was not read.

Only new scratch files are written. No frozen manuscript, review, acceptance, source, canonical/staging file, other unit, shared file, or remote object is modified. The following author freeze records the final whole selfreading and exact protected inputs. A later complete nonauthor review and this author's actual full reception must be new, explicitly designated actions; neither is pre-signed here.

