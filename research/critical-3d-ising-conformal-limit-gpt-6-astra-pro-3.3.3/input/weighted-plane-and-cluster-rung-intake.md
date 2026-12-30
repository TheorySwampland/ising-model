# Bounded intake: weighted whole-plane transport and paid cluster-rung response

Date: 2026-10-08. Ising 3.3.3. Read-only comparison requested by the research lead; no new theorem, priority claim, or independent review vote.

## Scope and conclusion

At the immutable AS78 pin **710d79ed85f41d0b3c3fd706532c90ae9441b417**, the four requested defect-unit canonical manuscripts and complete reviews were retrieved and read in full: weighted-whole-plane-transport.md (303 LF), its review (199 LF), cluster-rung-compensation.md (392 LF), and its review (190 LF), totaling **1,084 LF**. Both reviews' final canonical SHA-256 values match the actual retrieved manuscripts. Their earlier development/source hashes remain historical identities, not hashes of the present canonical files.

Both results concern actual probability laws and pay useful quantitative costs. **Neither supplies LT's missing positive mean-screen or weighted physical thermal response bound.** Weighted transport constructs and controls full physical signed-twist plane couplings. Rung compensation retains the actual complete source-cluster weights and gives a finite lower comparison and a sharper absolute bound on a paid cluster sector. Its finite lower comparison is not proved positive.

For the comparison target, only the retained exact LT author source at LF 7–96 and 287–337 was newly re-read. The old cavity review was revisited only at LF 151–165 to identify the unchanged staircase length and its known upper-envelope limitation. The preceding PSI/cavity body collection and the other agent's PCIF/SCED collection were not reread. No ancestor proof chain, raw-to-canonical transfer, or reviewer independence was newly audited beyond the four complete current files and the targeted interfaces just specified.

## Whole-plane transport: law, cost, and limits

The [weighted transport manuscript](https://github.com/TheorySwampland/ising-model/blob/710d79ed85f41d0b3c3fd706532c90ae9441b417/research/critical-3d-ising-conformal-limit-defect/work/weighted-whole-plane-transport.md) uses the actual canonical **signed straight-twist** Gibbs states. Folding through y=1/2 gives two open layers with within-layer coupling β_c and boundary rungs +β_c for x≤0 and −β_c for x≥1. Only the selected row changes:
\[
h^{\mathbf t}_{0,1,z}=-\beta_c+2\beta_c t_z,\qquad 0\le t_z\le1.
\]
The endpoints \(\mathbf0,\mathbf1\) are the original and unit-translated straight defects. Their observed laws \(P_{\mathbf t}\) retain every physical spin of the complete z=0 plane, including both folded layers. These are not LT's annealed vacancy law, source-pair current law, or Gaussian/erasure observation law.

The finite majority-root construction couples ordered allocations and then normalized free FK color marginals. A changed allocation produces exactly one physical mismatch; a common-allocation color-sign mismatch changes both physical spins. Keeping these factors gives the real-weight endpoint bound
\[
\mathbb E_\Gamma d_{v\mathbf1_D}
 \le \frac12\sum_{a,b\in D}\min(v_a,v_b)
       [M_1(a,b)-M_0(a,b)],
\quad M_{\mathbf t}(a,b)=\mu_{\mathbf t}(\sigma_{a,0}\tau_{b,0}).
\]
It is a bound under the actual endpoint laws, not under independently sampled conditioned color systems.

If the corresponding whole-plane nonnegative double sum \(\Omega(v)\) is finite, compactness of couplings of the two fixed physical marginals and monotone convergence of finite-coordinate costs give one whole-plane coupling with \(\mathbb E d_v\le\Omega(v)\). Finite observed couplings are extended using each endpoint's actual conditional law; the free-color estimate is not reapplied after this conditioning. This proves existence separately for each ordered profile pair, not one universal joint coupling for every profile.

For
\[
v_{\zeta,p}(r,x)=e^{-\zeta r}[1+\log(1+|x|)]^{-p},
\qquad \zeta>0,\quad p>1,
\]
the total observation weight is infinite. The homogeneous cross-pair telescope and the critical infrared bound nevertheless give the explicit finite budget in equation (16). Thus this is stronger than automatic transport convergence for a summable product metric. The weight changes the mismatch cost, not which physical spins are observed.

In that same coupling, for every fixed finite integer strip depth R, the physical discrepancy count in |x|≤L is o([1+log(1+L)]^p), almost surely and in L1 as L→∞. The R in this statement is a **fixed strip depth**. It is not this unit's macroscopic SQ source scale, and no bound uniform in growing depth is supplied.

The finite profile truncation \(t_z^{(N)}=t_z1_{\{|z|\le N\}}\) has the exact finite Gibbs likelihood
\[
\frac{d\mu_{\mathbf t^{(N)}}}{d\mu_{\mathbf0}}
=\frac{\exp(2\beta_c\sum_{|z|\le N}t_z\sigma_{0,1,z}\tau_{0,1,z})}
{\mu_{\mathbf0}\exp(2\beta_c\sum_{|z|\le N}t_z\sigma_{0,1,z}\tau_{0,1,z})}.
\]
Only finite sources are differentiated. The signed pair-energy bound, including nonedge probes, bounds the physical-coupling derivative to a source rung at height z by \(2K_{\rm IR}^2/z^2\). After integrating the coupling increment and summing the remote source, equation (20) gives
\[
0\le M_{\mathbf t}(a,b)-M_{\mathbf t^{(N)}}(a,b)
 \le 8\beta_cK_{\rm IR}^2/N.
\]
Combining this with the weighted tail and finite level sets yields a profile-uniform whole-plane transport rate \(C[\log(2+N)]^{-\eta}\) for every \(0<\eta<p-1\). Local canonical stability identifies the full-profile endpoint; no infinite likelihood is constructed or differentiated.

The complete review records one corrected scope issue: a globally Lipschitz test function for an extended infinite-distance cost must also be measurable before its expectation is asserted. The current canonical manuscript includes that requirement. The review's final status receipt matches its present hash.

The bound supplies neither finite unweighted total disagreement nor absolute continuity, full-plane likelihood, finite unweighted entropy, or the unresolved unweighted susceptibility endpoint. In particular, a full unit translation in this signed-rung profile does not represent control of the original thermal cooling staircase or of the natural-plane dose derivative.

## Rung compensation: exact normalization and original source averaging

The [cluster-rung manuscript](https://github.com/TheorySwampland/ising-model/blob/710d79ed85f41d0b3c3fd706532c90ae9441b417/research/critical-3d-ising-conformal-limit-defect/work/cluster-rung-compensation.md) begins on any finite free zero-field ferromagnetic graph D. For two independent original replicas put \(\eta_v=1_{\{\sigma_v=\tau_v\}}\), \(W_B=e^{-2\sum_vB_v\eta_v}\), and \(\Xi_B=\mathbb E_DW_B\), with arbitrary finite nonnegative rungs B. Tilting by the exact \(W_B/\Xi_B\) and flipping the second replica gives the ferromagnetic duplex. Its same-layer plus cross-layer two-point sum is H_B.

The original minus-connection representation is
\[
\Xi_BH_B(z,w)=2\mathbb E_D[A_{zw}^-W_B],\qquad
\partial_{B_v}(\Xi_BH_B)=-4\mathbb E_D[A_{zw}^-\eta_vW_B]\le0.
\]
This is decreasing **unnormalized** response. The normalized H_B increases by ordinary duplex Griffiths monotonicity. Setting \(\mathcal R_B=H_B-G_D\), the manuscript proves
\[
0\le\Xi_B\mathcal R_B(z,w)
\le\min\!\left\{(1-\Xi_B)G_D(z,w),
\ \sum_v\frac{1-e^{-2B_v}}2G_D(z,v)G_D(w,v)\right\}.
\]
There is no inverse \(\Xi_B\), no small-boundary hypothesis, and no spectral-radius restriction in this finite paid bound. The kernel uses ordinary original-coupling correlations on D. The exact allocation covariance is \(-G_D(z,v)G_D(w,v)/4\), including all coincident labels. The positive Bernoulli coefficient expansion is an auxiliary identity, not a replacement source-cluster law.

For a complete first plus cluster S in the original finite graph G, the source normalization is
\[
c_S=\psi_G(S)(Z_SZ_D/Z_G)^2,\quad
\mathbb P_G(C_x^+=S)=c_S\Xi_S,\quad D=V\setminus S.
\]
Keep the four nonzero original nonnegative source weights and assume \(C_{12}C_{34}>0\), as required in the source. With \(W_i=\sum_xw_i(x)\), \(M_i=\sum_xw_i(x)\sigma_x\), \(C_{ij}=\mathbb E M_iM_j\), \(q_{ij}=C_{ij}/(2W_iW_j)\), and \(m_i(S)=\sum_{x\in S}w_i(x)\), first-pair conditioning gives
\[
\nu_{12}(S)=\frac{2c_S\Xi_Sm_1(S)m_2(S)}{C_{12}},\qquad \sum_S\nu_{12}(S)=1.
\]
This is a complete plus FK/color-cluster law with its actual first-pair normalizer. It is not a first-current native law or an independent vacancy distribution. The last two marks remain independently weighted under this conditioning; exterior correlations have zero extension for marks in S.

The exact four-source cumulant is a deletion-minus-rung average. Writing \(\Delta C_S=C_{34}-C_{34}^D\), the paid bound gives
\[
-\kappa(M_1,M_2,M_3,M_4)
\ge4\sum_Sc_Sm_1(S)m_2(S)[\Xi_S\Delta C_S-L_S],
\]
where
\[
L_S=\min\{(1-\Xi_S)C_{34}^D,\ K_S\},\qquad
K_S=\sum_{v\in D}\frac{1-e^{-2B_v}}2U_3^D(v)U_4^D(v).
\]
Here \(U_i^D(v)=\sum_z w_i(z)G_D(z,v)\). Both original pair normalizers remain present when this is divided by \(2C_{12}C_{34}\). The finite lower comparison can be nonpositive. A useful positive lower bound still requires control of its averaged boundary kernel or normalization loss relative to the deletion term. The manuscript does not claim separate infinite-volume convergence of these unrestricted counterfactual sums.

There is a genuine sector improvement that does not require that missing control. For a class \(\mathcal A\) determined by the complete first cluster and independent of the realized last two marks, the comparison mass \(J_{\mathcal A}\) drops \(\Xi_S\) and is not a probability. Exact normalization gives
\[
P_{\mathcal A}-J_{\mathcal A}\le D_{\mathcal A}\le P_{\mathcal A},
\qquad |D_{\mathcal A}|\le J_{\mathcal A}.
\]
If the existing cut-partition envelope for c_S has root-uniform sum at most F on this class, then \(|D_{\mathcal A}|\le F/q_{12}\). The extra partner factor \(1/q_{34}\) is genuinely paid by averaging its unchanged nonnegative weights. This is not valid for arbitrary partner-mark-dependent sector selections.

The application to the accepted sparse-defect class has \(\gamma=1/4096\), \(\theta=99/100\), and a paid envelope \(F_\gamma(L)=2^{15}\theta^L/(1-\theta)\). Its proof-level bound controls c_S itself before \(\Xi_S\); a probability inequality alone would not suffice. At fixed original finite source scale, actual complete-cluster signed-measure TV convergence and removal of the boundary-touching sector pass this bound to the critical state. Only afterwards does R grow. When the union of original supports has diameter at most \(C_0R\) and all first-pair distances are at least \(\rho R\) in \(\ell^1\), the accepted \(q_{12,c}\ge cR^{-2}\) gives the absolute bound \(CR^2\theta^{\rho R}\), improving the older power four. The optional relative \(CR^5\theta^{\rho R}\) bound also uses the accepted source-star floor and requires additional order-R separation of the second pair; otherwise the actual \(q_{34,c}\) stays in the displayed relative estimate.

These results pay a selected signed sector and its possible negative contribution. They do not prove a positive full macroscopic deficit, a positive finite comparison bracket, source-only FKG, or a uniform growing-scale exhaustion rate.

## LT and the unchanged required parameter order

The retained LT comparison concerns a different specified law: spin values 0,±1 with independent reference vacancy activity \(r_i=\alpha q_i\), then the actual Gibbs tilt. Its annealed mask is proportional to \(\Pi_\alpha(B)\bar Z_{V\setminus B}\), and the conditional surviving spin law is free Ising on the genuine complement. For nonnegative bulk sources c,d vanishing on the eligible plane,
\[
A_R(\alpha)=\mathbb E_\alpha[XY],\qquad
\mathcal E_q(\alpha)=\sum_iq_i\operatorname{Cov}_\alpha
 \!\left(XY,\sum_{j\sim i}J_{ij}S_iS_j\right).
\]
LT proves \(0\le\eta_*\mathcal E_q\le-A_R'\le c_+\mathcal E_q\). This comparison has scale-independent constants and preserves reannealing of the other flags in each forced-site branch. It does not provide a lower bound of \(\mathcal E_q\) by a fixed fraction of endpoint products or of \(A_R^2\).

The original natural-plane normalization remains \(q_{R,i}=w_R(i)/\lambda_R^{\rm pl,G}\). Construction is at fixed real R and bounded dose with \(\alpha q_R^*\le1\), then the same SQ R-limit at each fixed bounded dose, then dose to infinity. Neither signed-twist weighted transport nor the full plus-cluster sector bound is an estimate in this same annealed law. No law or normalization transfer between them has been supplied by the four new sources.

For the original defect cooling staircase, the previously read exact coordinate check retains \(n_R\le\lfloor R\rfloor\), physical length \(s_R\ge\beta_c/(2R)\), and tangent-coordinate length \(\tau_R\ge\beta_c/(2a_cR)\). The new transport derivative bound pays a longitudinal finite-source tail in N; the rung derivative pays an exterior normalization in B. Neither controls the thermal derivative across this entire prescribed staircase. The previous upper envelope \(\exp(CuR^2)\) and allowance \(C\tau R\,\mathbb E N\) have not become a positive response or a vanishing relative correction through these results.

Thus the remaining LT input is still a positive averaged physical thermal covariance, or a valid replacement mechanism giving mean-screen decay in its own fixed-R/SQ/dose order. The four sources provide real construction, transport, and normalization-paid compensation results, but leave that positive lower budget conditional on a further estimate.
