# Twin-vacancy activity response and its compulsory fourth-order contact

第67批经[root 完整非作者审稿](review-twin-activity-response-and-contact-cancellation.md)采用。下文未审措辞保留原冻结历史；数学正文保持。仅实际响应、contact 抵消与固定剂量上界已证，VT16? 下界仍开放。[来源与角色](../input/twin-activity-source-audit.md)。

2026-10-08 UTC. Ising 3.3.3. Author: **current_six_degree_continuation**. Author candidate for complete independent review. Root requested the activity-response continuation after AV/CA and emphasized retaining the strong-coupling contact; the finite response formulas, quantitative cancellation and passages below were derived by this author. The exact AV, CA, CLK and DSS antecedents retain their stated authorships and scopes. No earlier frozen file is changed.

The annealed vacancy covariance has an exact derivative involving deletion of an ordinary site. In the equivalent twin Ising graph, that derivative is a difference between a two-point product and a local fourth cumulant, divided by the activity parameter. The difference is at most the local activity times the two-point product. This proves the cancellation needed for a complete countable plane and a uniform bounded-dose SQ response bound. It does not prove a lower mean-response budget.

## 1. Finite graph, arbitrary positive sources, and the actual forced-site laws

Let \(G=(V,E)\) be a finite zero-field graph with finite pair couplings \(J_{xy}\ge0\), eligible sites \(I\subset V\), and
\[
\sum_{j:j\sim i}J_{ij}\le L\quad(i\in I),\qquad
k_L=\operatorname{sech}L.
\tag{VT1}
\]
Use AV's three-valued reference at \(i\in I\):
\[
\rho_{r_i}(\pm1)=\frac1{2(1+r_i)},\qquad
\rho_{r_i}(0)=\frac{r_i}{1+r_i},\qquad 0\le r_i\le1.
\]
Outside \(I\) use a fair ordinary spin. Tilt the product reference by
\(e^{\sum_{xy}J_{xy}S_xS_y}\). This is precisely AV's annealed spin law: the zero set \(B\) has weights proportional to the independent rational-mask probabilities times \(\bar Z_{V\setminus B}\), and conditional on \(B\) the surviving spins have the zero-field free law on \(V\setminus B\).

For deterministic \(c,d\ge0\), write
\[
X_c=\sum_xc_xS_x,\quad X_d=\sum_xd_xS_x,\quad
\mathcal A_{\mathbf r}(c,d)=E_{\mathbf r}[X_cX_d].
\tag{VT2}
\]
Both means vanish. Coefficients at a vacant site are zero through \(S_i=0\). Sources may meet \(I\); no physical coincidences are excluded.

Fix \(i\in I\) and keep every other activity fixed. Let \(\mu_i^+\) be the same model with \(i\) forced to be an ordinary fair-reference spin, and let \(\mu_i^-\) be the same model on the induced graph with \(i\) removed. Other sites keep their original three-valued references. Let \(\Xi_i^+\), \(\Xi_i^-\) be the corresponding normalized reference partitions, including the ordinary factor \(1/2\) in the plus model. Define
\[
\varrho_i=\frac{\Xi_i^-}{\Xi_i^+}
=\left[E_{\mu_i^-}\cosh H_i\right]^{-1},
\quad H_i=\sum_{j\sim i}J_{ij}S_j,\quad
u_i=\frac1{1+r_i\varrho_i}.
\tag{VT3}
\]
Summing the ordinary spin proves the displayed quotient. Since \(|S_j|\le1\), it gives
\(k_L\le\varrho_i\le1\). The quantities \(\varrho_i,\mu_i^\pm\) depend on the other activities, but not on \(r_i\). They are not the random-other-mask cavity ratios \(\rho_i(A)\) of CA.

The full partition and occupancy probability are exactly
\[
\Xi_{\mathbf r}
=\frac{\Xi_i^++r_i\Xi_i^-}{1+r_i},\qquad
P_{\mathbf r}(S_i\ne0)=u_i.
\]
Conditional on occupancy, the law is \(\mu_i^+\); conditional on vacancy, it is \(\mu_i^-\). Thus, with zero extension in the minus law,
\[
A_i^\pm=E_{\mu_i^\pm}[X_cX_d],\qquad
\Delta_i=A_i^+-A_i^-,\qquad
\mathcal A_{\mathbf r}=A_i^-+u_i\Delta_i.
\tag{VT4}
\]
The two forced laws still average all other vacancies with their correct respective annealed weights. They are not obtained by freezing an independently sampled outside mask.

## 2. An ordinary-site comparison pays for every source label

Represent every other eligible site with \(r_j>0\) by AV's pair
\[
S_j=(\tau_j+\tau_j')/2,\qquad K_j=-\tfrac12\log r_j\ge0.
\]
Sites with \(r_j=0\) remain ordinary. In the plus graph, \(i\) is one ordinary spin. Its coupling to a paired neighbor is two edges \(J_{ij}/2\); the rest of the graph and all split source coefficients are as in AV. The minus graph is exactly this finite pair-ferromagnetic graph with the ordinary vertex \(i\) deleted.

On any finite zero-field pair-Ising graph \(H\), the original DSS covariance comparison and spin-flip regression give
\[
0\le G_H(x,y)-G^{\mathrm f}_{H\setminus\{i\}}(x,y)
\le G_H(x,i)G_H(y,i),
\tag{VT5}
\]
with zero extension at \(i\). For \(x,y\ne i\), the actual conditional covariance given \(\sigma_i\) is
\(G_H(x,y)-G_H(x,i)G_H(y,i)\), and DSS bounds it above by the displayed deleted-free covariance. If \(x=i\) or \(y=i\), the upper inequality is equality, including \(x=y=i\). If \(x=y\ne i\), the left difference is zero. GKS supplies the nonnegative direction.

Define \(F_i^{c,+}=E_{\mu_i^+}[X_c\sigma_i]\), and likewise \(F_i^{d,+}\). Positive-source summation of VT5 on the expanded plus graph gives
\[
0\le\Delta_i\le F_i^{c,+}F_i^{d,+}.
\tag{VT6}
\]
At a paired site the coefficients in that summation are \(c_j/2,c_j/2\), and at the ordinary site \(i\) they are \(c_i\). Thus VT6 includes sources on the eligible set and every physical collision.

Increase all remaining finite internal pair couplings to infinity on this finite graph. By GKS, the two endpoint potentials can only increase. The normalized limit identifies each pair and restores the original graph and source. If
\(F_c^0(i)=G_G(X_c,\sigma_i)\) denotes the original undeleted covariance, this proves
\[
0\le F_i^{c,+}\le F_c^0(i),\qquad
F_i^c:=E_{\mathbf r}[X_cS_i]=u_iF_i^{c,+}\le F_c^0(i).
\tag{VT7}
\]
The second equality uses the actual occupied/vacant disintegration; the vacant branch contributes zero. No bounded-degree condition is imposed on the expanded graph in the application of DSS or GKS, and all its couplings are finite before the alignment limit.

## 3. Exact activity derivative and the twin fourth cumulant

Because the forced laws in VT4 are independent of \(r_i\), partial differentiation gives the exact finite response
\[
-\partial_{r_i}\mathcal A_{\mathbf r}
=\varrho_i u_i^2\Delta_i.
\tag{VT8}
\]
Now fix \(q_i\ge0\), put \(r_i=\alpha q_i\), and write \(\mathcal A_\alpha=\mathcal A_{\alpha\mathbf q}\). The chain rule includes all changes in the other activities through their own partial derivatives; no derivative of \(\varrho_i\) is omitted. For \(\alpha>0\),
\[
\boxed{\quad
-\mathcal A_\alpha'
=\sum_{i:q_i>0}q_i\varrho_i u_i^2\Delta_i
=\frac1\alpha\sum_{i:q_i>0}u_i(1-u_i)\Delta_i.
\quad}
\tag{VT9}
\]
Equivalently, in the actual annealed mask, \(\alpha\mathcal A_\alpha'=\operatorname{Cov}(C_B,|B|)\), where \(C_B=G^{\mathrm f}_{G\setminus B}(X_c,X_d)\) uses zero extension at deleted sites. This follows from the mask weight proportional to \(\alpha^{|B|}\prod_{i\in B}q_i\,\bar Z_{V\setminus B}\), after the common mask normalizers cancel.

For \(r_i>0\), use the full twin graph also at \(i\), and let
\[
T_i=\tau_i\tau_i',\qquad
\mathcal K_i=-\kappa_4(X_c,X_d,\tau_i,\tau_i').
\]
These are cumulants in this expanded graph, with the actual split sources. Swapping the twins at \(i\) preserves both the Hamiltonian and each source, so
\(E[X_c\tau_i]=E[X_c\tau_i']=F_i^c\). The fourth-cumulant identity, which is algebraic even for repeated labels, gives
\[
\operatorname{Cov}(X_cX_d,T_i)
=2F_i^cF_i^d-\mathcal K_i.
\]
On the occupied branch \(T_i=1\), and on the vacant branch \(T_i=-1\). Applying VT4 to this binary variable proves
\[
\boxed{\quad
F_i^cF_i^d-\tfrac12\mathcal K_i
=u_i(1-u_i)\Delta_i
=r_i\varrho_i u_i^2\Delta_i.
\quad}
\tag{VT10}
\]
Directly differentiating the internal Ising coupling
\(K_i=-\tfrac12\log(\alpha q_i)\) produces the same formula:
\[
-\mathcal A_\alpha'
=\frac1{2\alpha}\sum_{i:q_i>0}
\operatorname{Cov}(X_cX_d,T_i)
=\frac1\alpha\sum_{i:q_i>0}
\left(F_i^cF_i^d-\tfrac12\mathcal K_i\right).
\tag{VT11}
\]
The factor \(1/(2\alpha)\), followed by the factor \(2\) in the fourth-cumulant decomposition, is essential.

CLK16 applies to arbitrary finite nonnegative pair couplings and all physical labels. Positive summation therefore gives \(\mathcal K_i\ge0\). Combining VT6, VT7 and VT10 gives the quantitative contact cancellation
\[
\boxed{\quad
0\le F_i^cF_i^d-\tfrac12\mathcal K_i
\le r_i\varrho_i F_i^cF_i^d
\le r_i F_i^cF_i^d,
\qquad
2(1-r_i)F_i^cF_i^d\le\mathcal K_i\le2F_i^cF_i^d.
\quad}
\tag{VT12}
\]
The fourth term is thus close to *twice* the two-point product when \(r_i\) is small. It is not a negligible error implied by smallness of a smooth macroscopic fourth cumulant.

The response itself obeys
\[
\boxed{\quad
\frac{k_L}{4}\sum_iq_i\Delta_i
\le-\mathcal A_\alpha'
\le\sum_iq_iF_c^0(i)F_d^0(i)
=:\mathcal B_q(c,d).
\quad}
\tag{VT13}
\]
Here \(u_i\ge1/2\) follows from \(r_i\le1\), and the upper bound keeps the cancellation before division by \(\alpha\). The left side still contains the unestimated true deletion responses \(\Delta_i\).

At zero activity, use the original graph in each forced law. The right derivative is
\[
-\mathcal A_0'
=\sum_iq_i\varrho_i^0
\left\{G_G(X_c,X_d)
-G^{\mathrm f}_{G\setminus\{i\}}(X_c,X_d)\right\}.
\tag{VT14}
\]
For the homogeneous infinite cubic graph, \(\varrho_i^0=\rho\) is precisely CA's single-cavity constant. Thus the zero-dose derivative has the same exact calibration as the CA mean comparison. A site with \(q_i=0\) contributes zero throughout; it does not require division by a zero activity or a finite Ising edge of infinite strength.

## 4. Complete countable plane at fixed real scale

Work now in the prescribed critical free state on \(\mathbb Z^3\), with \(I=P=\{x_1=0\}\), \(L=6\beta_c\). Fix one real \(R\), deterministic \(\sum_iq_i<\infty\), and nonnegative summable \(c,d\). Keep these original infinite-state coefficients in all finite free boxes. For an interval \(0\le\alpha\le A\), suppose \(Aq^*\le1\).

First restrict the eligible set and sources to finite sets, then exhaust by finite free boxes. The finite forced plus law is the same annealed construction with \(q_i\) set to zero; the finite forced minus law is the construction on the graph with \(i\) removed. AV's finite-hole free passage applies to both. For fixed finite eligible sets, the mask weights have finite positive normalizers and depend continuously on the activities. The local observable \(\cosh H_i\) is bounded and its expectation is at least one. Hence all the finite forced-law formulas pass. Summable source truncation is uniform in every deleted set because \(|X_c|\le\sum c_x\), \(|X_d|\le\sum d_x\).

For completeness, the full-window passage can be made uniform on \([0,A]\), as required to pass the derivatives. Let \(Q=\sum_iq_i\). For the original mask and every window,
\[
\Pi_\alpha(\varnothing)\ge e^{-AQ},\qquad
P_\alpha(B\not\subset I_n)\le A\sum_{i\notin I_n}q_i.
\]
The annealed reweight satisfies \(0<R(B)\le1\), with denominator at least the displayed empty-set probability. Coupling \(B_n=B\cap I_n\) therefore bounds the annealed mask total variation error by a fixed-\(R,A,Q\) constant times \(\sum_{i\notin I_n}q_i\). The same argument applies to the forced plus and minus models: the latter has the fixed base graph \(\mathbb Z^3\setminus\{i\}\), and the former suppresses only the \(i\)-th activity. Conditional on each finite mask, their spin kernel is always the free state on that actual complement.

Consequently, for each fixed \(i\), \(\varrho_i,u_i,\Delta_i\) converge uniformly on \([0,A]\). The series in VT9, written as \(\sum_iq_i\varrho_i u_i^2\Delta_i\), is dominated by the deterministic summable series
\[
\sum_iq_iF_c^0(i)F_d^0(i)
\le\Big(\sum c_x\Big)\Big(\sum d_x\Big)\sum_iq_i<\infty.
\]
Uniform convergence for the retained indices, followed by this tail domination, passes both the functions and their derivatives. Thus the complete-plane \(\mathcal A_\alpha\) is continuously differentiable on this interval, with a right derivative at zero, and VT9/VT13/VT14 hold exactly. No uniform-in-\(R\) mask normalizer is needed in this fixed-scale construction.

The twin observables in VT10–VT12 also have an explicit full-plane meaning without postulating uniqueness for an infinite inhomogeneous pair graph. Sample the AV annealed spin law. At an occupied site set \(\tau_i=\tau_i'=S_i\); at a vacant site independently choose either \((1,-1)\) or \((-1,1)\) with probability \(1/2\). This is exactly the conditional orientation law of every finite twin representation, since its physical interactions depend only on \(S_i\). It defines the ordered-limit twin extension. The bounded local twin variables and summable sources pass their moments and fourth cumulants, including coincidences.

In VT11 on the full plane, the infinite sum is the series of the **already subtracted nonnegative terms**. Each is bounded by \(\alpha q_iF_c^0(i)F_d^0(i)\). Neither \(\sum_iF_i^cF_i^d\) nor \(\sum_i\mathcal K_i\) is assumed separately summable. The available original two-point estimates alone do not justify splitting this convergent difference into two infinite sums.

## 5. Original SQ bounds and the remaining lower budget

Use the exact PD/AV/CA calibration
\[
b_R(x)=w_R(x)/\sqrt{V_R},\qquad
q_{R,i}=w_R(i)/\lambda_R^{\mathrm{pl,G}},\qquad
0\le c_R\le C_cb_R,\quad 0\le d_R\le C_db_R.
\]
The original SQ facts \(\lambda_R^{\mathrm{pl,G}}\asymp\lambda_R/R\),
\(\sum_iq_{R,i}\le CR^3/\lambda_R\),
\(\sup_iF_{w_R}^0(i)\le C\lambda_R\), and \(V_R\asymp R^3\lambda_R\) imply
\[
\mathcal B_{q_R}(c_R,d_R)\le C_0C_cC_d.
\]
Together with \(q_R^*\le CR^{-1/2}\), VT12–VT13 give, on the eventual SQ tail for each fixed \(A<\infty\),
\[
\boxed{\quad
0\le-\mathcal A_R'(\alpha)\le C_0C_cC_d,\qquad
2(1-Aq_R^*)F_i^cF_i^d
\le\mathcal K_i\le2F_i^cF_i^d,
\quad 0<\alpha\le A.
\quad}
\tag{VT15}
\]
The first inequality extends to zero by VT14. This is uniform in the complete plane and in the bounded dose interval. No Binder-vanishing assumption is used for VT1–VT15.

On a hypothesized same-SQ branch \(\delta_R\to0\), AV and CA additionally concentrate the corresponding random deleted-domain covariances around their respective means. Their conclusions do not bound the contact term in VT15 by something negligible: VT15 identifies its compulsory local size relative to the two-point product.

For the positive reflected target \(c_R\) on \(x_1>0\), \(d_R=\theta c_R\), set
\[
\mathcal T_R(\alpha)=
\sum_iq_{R,i}\varrho_i^\alpha(u_i^\alpha)^2\Delta_i^\alpha
=-\mathcal A_R'(\alpha).
\]
For example, the following is a sufficient additional estimate on that same branch: there is a constant \(\gamma>0\), independent of the dose interval, such that for every finite \(A\),
\[
\mathcal T_R(\alpha)\ge
\gamma\,\mathcal A_R(\alpha)^2-e_R(A)
\quad(0\le\alpha\le A),\qquad e_R(A)\longrightarrow0.
\tag{VT16?}
\]
This estimate is **not proved**. If it held, VT15 and the uniform bound on \(\mathcal A_R(0)\) would give compactness on each bounded interval. Every limiting mean \(a\) would satisfy \(-a'\ge\gamma a^2\) in the integrated, hence almost-everywhere sense, and therefore \(a(\alpha)\le a(0)/(1+\gamma a(0)\alpha)\). Equivalently a scalar comparison before the limit gives the same bound. AV's constant-dose sandwich would then imply the original independent-screen zero tail; CA identifies its fixed-dose mean more precisely with \(\mathcal A_R(s/\rho)+o(1)\). The order is fixed \(R\) construction, \(R\)-limit at fixed bounded dose, then dose to infinity.

One may see the unpaid part already at the forced ordinary site:
\[
\Delta_i=F_i^{c,+}F_i^{d,+}-S_i,\qquad S_i\ge0.
\]
This is the actual DSS slack from VT6. Accordingly \(\mathcal T_R\) is the difference of the weighted potential budget \(\sum_iq_i\varrho_iF_i^cF_i^d\) and \(\sum_iq_i\varrho_i u_i^2S_i\). Neither a positive captured fraction of the potential budget nor its lower comparison to \(\mathcal A_R^2\) follows from AV/CA. No Gaussian Schur or continuum Markov identity is substituted.

## 6. A finite Ising calibration of the non-negligible contact

Here is an exact example within the finite theorem, not within the prescribed infinite critical/SQ calibration. Take the induced cubic graph formed by \(n\) disjoint paths
\[
x_k=(-1,3k,0),\quad i_k=(0,3k,0),\quad y_k=(1,3k,0),
\]
with edges \(x_ki_k,i_ky_k\), all of one fixed coupling \(J>0\) (one may take \(J=\beta_c\)). Let only the \(i_k\)'s be eligible, with common \(r=\alpha q\le1\). Put
\(Z_n=n^{-1/2}\sum_k\sigma_{x_k}\), \(\theta Z_n=n^{-1/2}\sum_k\sigma_{y_k}\), and \(t=\tanh J\).

Integrating the two leaves gives
\(\varrho=\operatorname{sech}^2J\) and \(u=(1+r\varrho)^{-1}\). Each occupied path has endpoint covariance \(t^2\); deleting its center leaves two independent spins. Thus directly
\[
\mathcal A_\alpha=t^2u,\qquad
-\mathcal A_\alpha'=q\varrho t^2u^2,\qquad
\sum_kF_{i_k}^{Z_n}F_{i_k}^{\theta Z_n}=t^2u^2,\qquad
\frac12\sum_k\mathcal K_{i_k}=t^2u(2u-1).
\tag{VT17}
\]
These formulas verify VT10–VT11 without a numerical calculation. For the original source \(X_n=Z_n+\theta Z_n\), independence of the paths gives
\[
V_0(X_n)=2(1+t^2),\quad
D_0(X_n)=\frac{4(1+t^2)(1+3t^2)}n,\quad
\delta_n=\frac{D_0(X_n)}{2V_0(X_n)^2}
=\frac{1+3t^2}{2n(1+t^2)}\longrightarrow0.
\tag{VT18}
\]
Nevertheless the contact sum in VT17 stays positive of order one at any fixed \(0<r<1\), and approaches the two-point-product sum as \(r\downarrow0\). This rules out discarding that trace merely from a small averaged-source fourth deficit in the general finite pair-Ising class. It does not refute VT16? or the original critical plane-screen question: the disconnected finite graph and these activities do not have the prescribed full Gaussian source or the original SQ plane normalization.

## 7. Source scope and disposition

AV's frozen author v1, its ledger/freeze, CLK303 and its complete review163, and PD234 were fully read and reconstructed during this author's immediately preceding independent AV review; the same bytes are retained. CA348, its ledger215 and freeze132 were newly read in full for this continuation. Its complete independent review320 and freeze were then read after that review was frozen; the review ledger is an identity record, not a claimed fresh full read. CA8's ordinary-site DSS comparison, including zero-extension and repeated labels, is the direct antecedent used in VT5. CA13/PD17 and the original full-source potential bound provide the deterministic SQ budget.

The fourth-order input is only the self-contained finite CLK16 theorem for arbitrary finite comparison couplings, with its mixed clock normalizers and all-label replica identity. No general higher-cumulant monotonicity premise is added. Original DSS's finite arbitrary-field covariance comparison retains the actual prior primary reading from PD/PS; this continuation did not re-fetch that paper or claim a new complete original-paper audit. QT was actually read at LF1–158 and 230–374 in the AV review; its complete upstream trace/spectral chain is not a new input here.

Root's role in this new derivation is the research request and scope guidance. The ordinary-site comparison, cavity calibration and annealed representation are credited to their prior proofs. The author alone supplied VT's response/cancellation derivation and finite calibration before this freeze; a separate complete nonauthor review is still required. No repository, peer, old freeze or original source was modified, and no simulation, parameter scan or finite-graph search was used.

The new proved statement is the finite and complete-plane response formula with compulsory fourth-order contact cancellation and a uniform bounded-dose SQ upper response budget. The lower budget VT16?, mean-screen decay, native/hard recovery, positive original Binder amplitude and the original non-Gaussian conformal-limit theorem remain open.
