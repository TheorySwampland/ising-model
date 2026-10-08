# Original deletion energy and a uniform third occupation moment

2026-10-08 UTC. Ising 3.3.5, batch 16. Author: deletion_energy. This manuscript continues [TE](three-pin-response.md), [NL](three-pin-native-link.md), and [NW](native-witness-response.md). The new finite identities were derived here from the original component weights and actual Gaussian observation densities. A complete nonauthor review is separate. Exact inputs, reading scopes, author execution and unsuccessful routes are recorded in [source](../input/deletion-energy-source.json).

The principal result is an original source-plus-vacuum third-occupation identity with an explicit squared-fourth remainder. Its positive terms yield a uniform third mass bound of 10 for the prescribed Gaussian rate, on every real scale, every finite induced deletion graph, and every nonnegative second source, including a fixed endpoint. No pure six-chain inequality is asserted. The squared-fourth energy still has no strictly positive macroscopic floor; the original fixed-power non-Gaussian conformal full-limit problem remains open.

## 1. Original mixed-source law and the finite result

Let H be a finite zero-field free Ising graph, with finite pair couplings J_e >= 0. For nonnegative arrays w,v put
\[
 X=\sum_xw_x\sigma_x,\quad Y=\sum_xv_x\sigma_x,\quad
 G_{ij}=E\sigma_i\sigma_j,\quad F_i^X=E[X\sigma_i],\quad
 F_i^Y=E[Y\sigma_i],\quad V_{XY}=E[XY]>0.
 \tag{DE1}
\]
The letters X,Y denote two targets, not two independently sampled spin fields. Gaussian observations below use a separate symbol. All physical repeated labels are retained.

Use NW's normalized partition Z_H=2^{-|H|} sum_sigma exp(sum_e J_e sigma_e). For a complete connected union component C, let W_xy(C) be the two-current weight inside C with sources (x triangle y, empty), with both physical marks in C. In particular W_xx({x})=1. Set
\[
 a_C=Z_{H\setminus C}/Z_H,\qquad
 W_{XY}(C)=\sum_{x,y}w_xv_yW_{xy}(C),\qquad
 \mathcal Q_{XY}(C)=W_{XY}(C)a_C^2/V_{XY}.
 \tag{DE2}
\]
This is a probability law: sum_C W_xy(C)a_C^2=G_xy. Its direct experiment samples ordered endpoints (x,y) with probability w_x v_y G_xy/V_XY, then one original current with sources x triangle y and one independent original vacuum current, and takes their full positive-union component containing the marks. Zero-correlation channels have zero weight. Repeated endpoints cancel parity but keep the marked root, including an isolated root. If V_XY=0 the undivided identities below are zero identities; no probability law with that denominator is defined.

The case Y=X is NW's original pair-plus-vacuum law. The case Y=sigma_k with F_k^X>0 is NL's fixed-endpoint law Q_X,k; it remains a direct law when w_k=0. Although W_xy=W_yx, no positive semidefiniteness of the matrix W(C) is assumed.

Fix arbitrary q_i>=0. Extend the deleted-domain covariance by zero at deleted vertices and define
\[
 \begin{gathered}
 B_C(i,j)=G_{ij}-G^{H\setminus C}_{ij},\\
 D_q=\operatorname{diag}(q_i),\quad A=\sqrt{D_q}G\sqrt{D_q},\quad
 B_{q,C}=\sqrt{D_q}B_C\sqrt{D_q},\quad m_C=\sum_{i\in C}q_i,\\
 \Gamma_C=\operatorname{Tr}(B_{q,C}^2),\qquad
 T_C=\operatorname{Tr}(B_{q,C}^2A).
 \end{gathered}
 \tag{DE3}
\]
Domain comparison gives 0<=B_C(i,j)<=G_ij entrywise and B_C(i,i)=1_{i in C}. B_C need not be positive semidefinite. Nevertheless Gamma_C>=0 and T_C>=0: the latter is the squared Hilbert--Schmidt norm of B_q,C A^{1/2}. Equivalently, its explicit sum is a sum of nonnegative products q_i q_j q_k B_C(i,j)B_C(j,k)G_ki.

Write
\[
 \begin{gathered}
 U_X(i,j,k)=-\kappa_4(X,\sigma_i,\sigma_j,\sigma_k),\quad
 U_Y(i,j,k)=-\kappa_4(Y,\sigma_i,\sigma_j,\sigma_k),\\
 \Phi_r(X,Y;q)=(F^X)^{\mathsf T}D_q(GD_q)^{r-1}F^Y,
 \qquad r=1,2,3,\\
 \mathcal U_3(X,Y;q)=\sum_{i,j,k}q_iq_jq_k U_X(i,j,k)U_Y(i,j,k).
 \end{gathered}
 \tag{DE4}
\]
All sums are ordered and include coincidences. The main identity is
\[
 \boxed{\quad
 E_{\mathcal Q_{XY}}[m_C^3+3m_C\Gamma_C+6T_C]
 =\frac{6\Phi_3(X,Y;q)+\mathcal U_3(X,Y;q)}{V_{XY}}.
 \quad}
 \tag{DE5}
\]
The lower-degree identities inherited from NW by undivided source polarization are
\[
 E_{\mathcal Q_{XY}}m_C=\Phi_1/V_{XY},\qquad
 E_{\mathcal Q_{XY}}[m_C^2+\Gamma_C]=2\Phi_2/V_{XY}.
 \tag{DE6}
\]
Sections 2--4 prove DE5 without a three-visit assumption. Section 5 proves
\[
 0\le\mathcal U_3\le4\Phi_3,\qquad
 E_{\mathcal Q_{XY}}m_C^3\le10\Phi_3/V_{XY}.
 \tag{DE7}
\]
This is a third moment of the original sourced-plus-vacuum component. It is not a third moment of a collision-conditioned four-source component or a residual double-vacuum component substituted for that original law.

## 2. The actual deleted-output likelihood through cubic order

It suffices first to take Y=X. Observe the same original spins through
\[
 \mathsf Y_i(t)=\sqrt{tq_i}\,\sigma_i+Z_i,
 \qquad Z_i\text{ independent standard Gaussian},\quad t\ge0.
 \tag{DE8}
\]
Zero-rate coordinates are harmless. Let P_t be this actual output law. For a fixed C, let P^0_C,t be the output of the original induced Ising model on H minus C, with the same rates outside C and **zero signal, hence pure Gaussian noise, inside C**. The deleted coordinates are not independent fair-spin signals. NW5 gives
\[
 D_C(t)=\frac{dP^0_{C,t}}{dP_t}(\mathsf Y(t))
 =e^{tm_C/2}\,r_C(h(t))/a_C,\qquad
 r_C(h)=Z_{H\setminus C}(h)/Z_H(h),\quad
 \Xi_C(t)=E_{P_t}D_C(t)^2.
 \tag{DE9}
\]
We compute the cubic coefficient of this actual chi-square factor directly. Put s_i=sqrt(q_i) sigma_i. Relative to standard Gaussian measure gamma(dz), the actual density is
\[
 p_t(z)=E\exp(\sqrt t\,s\cdot z-t|s|^2/2)
 =1+\tfrac t2 H_2(A;z)+\tfrac{t^2}{24}H_4(M_4;z)+O(t^3),
 \tag{DE10}
\]
where H_l is contraction against the degree-l standard multivariate Hermite tensor, A=E ss^T, M_4=E s^{otimes4}, and H_2(A;z)=z^T A z-Tr A. Global spin flip removes odd degrees. The alternative has covariance A-B_q,C and the same form, with its own fourth moment. Thus
\[
 d_t(z):=p^0_{C,t}(z)-p_t(z)
 =-\tfrac t2H_2(B_{q,C};z)
   +\tfrac{t^2}{24}H_4(M^0_{4,C}-M_4;z)+O(t^3).
\]
Because Xi_C=1+integral d_t^2/p_t dgamma, Hermite orthogonality kills the product of its degree-2 and degree-4 numerators. The remaining contractions are
\[
 \int H_2(B)^2d\gamma=2\operatorname{Tr}B^2,\qquad
 \int H_2(B)^2H_2(A)d\gamma=8\operatorname{Tr}(B^2A).
\]
Consequently
\[
 \boxed{\quad
 \Xi_C(t)=1+\frac{t^2}{2}\Gamma_C-t^3T_C+O_{H,q,C}(t^4).
 \quad}
 \tag{DE11}
\]
The cubic sign is negative. No sign of the difference of fourth moments is used; that tensor contributes an orthogonal degree-4 term at this order. In particular Xi'_C(0)=0, Xi''_C(0)=Gamma_C and Xi'''_C(0)=-6T_C. Positivity of Xi_C(t)-1 for t>=0 does not require its cubic Taylor coefficient to be nonnegative.

Here and in the next section, the remainders are only fixed-finite-model remainders. For rigor set u=sqrt(t) and allow u to be real near zero. The finite signal set is bounded, and the original signal has constant squared norm Q=sum_i q_i. Jensen gives p_{u^2}(z)>=exp(-u^2Q/2), uniformly in z. Derivatives of the numerator, denominator and reciprocal through any prescribed finite order are bounded by a polynomial in |z| times exp(c|z|+c), uniformly for u in a compact interval. They are Gaussian integrable. Taylor's theorem and differentiation under the Gaussian integral are therefore valid. The whole expressions are even in u, giving the O(t^4) remainder after the cubic coefficient. No uniform bound in Q, scale, or number of observations is inferred from this argument.

## 3. The actual posterior cubic coefficient

Let
\[
 P_G(t;X)=E\{E[X\mid\mathsf Y(t)]^2\},\qquad
 f=\sqrt{D_q}F^X,\qquad
 K_{ijk}=\kappa_4(X,s_i,s_j,s_k).
 \tag{DE12}
\]
The numerator of the actual posterior mean, relative to gamma, is
\[
 n_t(z)=E[Xe^{\sqrt t\,s\cdot z-t|s|^2/2}]
 =\sqrt t\,H_1(f;z)+\tfrac{t^{3/2}}6H_3(T;z)
   +\tfrac{t^{5/2}}{120}H_5(M_{X,5};z)+O(t^{7/2}),
\]
where T_ijk=E[X s_i s_j s_k]. Then P_G=integral n_t^2/p_t dgamma. The relation between raw and truncated moments is
\[
 T_{ijk}=K_{ijk}+f_iA_{jk}+f_jA_{ik}+f_kA_{ij}.
 \tag{DE13}
\]
The coefficient of t is |f|^2, and that of t^2 is -f^T A f. To make the third coefficient independently checkable, the nonzero contractions are
\[
 \begin{aligned}
 \int H_3(T)^2d\gamma&=6\|T\|^2,\\
 \int H_1(f)H_3(T)H_2(A)d\gamma
   &=6\sum_{i,j,k}f_iA_{jk}T_{ijk},\\
 \int H_1(f)^2H_2(A)^2d\gamma
   &=2|f|^2\operatorname{Tr}A^2+8f^{\mathsf T}A^2f.
 \end{aligned}
\]
The H_1 H_5 and H_1^2 H_4 integrals vanish. Hence that coefficient before the substitution DE13 is
\[
 \tfrac16\|T\|^2-\sum_{i,j,k}f_iA_{jk}T_{ijk}
   +\tfrac12|f|^2\operatorname{Tr}A^2+2f^{\mathsf T}A^2f.
\]
For S_ijk=f_iA_jk+f_jA_ik+f_kA_ij,
||S||^2=3|f|^2 Tr A^2+6f^T A^2f and
sum f_i A_jk S_ijk=|f|^2 Tr A^2+2f^T A^2f. The cross term with K cancels exactly. Thus
\[
 \boxed{\quad
 P_G(t;X)=t\Phi_1(X,X;q)-t^2\Phi_2(X,X;q)
 +t^3\left\{\Phi_3(X,X;q)+\tfrac16\mathcal U_3(X,X;q)\right\}
 +O_{H,q,X}(t^4).
 \quad}
 \tag{DE14}
\]
Here K_ijk=-sqrt(q_i q_j q_k) U_X(i,j,k). The same finite domination argument as in Section 2 justifies every coefficient and the remainder. This derivation uses the full posterior, including its density denominator, not a projection onto unweighted third chaos.

For one independent fair spin with q=1 and X=sigma, A=f=1 and K=-2. DE14 gives P_G(t)=t-t^2+(5/3)t^3+O(t^4), while DE11 gives Xi_C(t)=1+t^2/2-t^3+O(t^4). This simple exact calibration distinguishes the signs and factors.

## 4. The third occupation identity and repeated visits

The original NW component identity gives
\[
 V_{XX}-P_G(t;X)
 =V_{XX}E_{\mathcal Q_{XX}}[e^{-tm_C}\Xi_C(t)].
 \tag{DE15}
\]
There are finitely many C. Multiplying DE11 by e^{-tm_C}, its cubic coefficient is
-m_C^3/6-m_C Gamma_C/2-T_C. Comparing with DE14 proves DE5 for Y=X. To get the mixed identity, use the undivided form with source X+epsilon Y for all epsilon>=0. W_(X+epsilon Y),(X+epsilon Y)=W_XX+2epsilon W_XY+epsilon^2 W_YY, and every term on the right is a quadratic form in the source. Compare its coefficient 2epsilon, then divide by V_XY>0. The normalizer changes with epsilon and is not held fixed during polarization. This gives exactly DE5, without assigning a sign or a probability law to signed source coefficients.

The same undivided polarization of NW21 gives, for Y=sigma_k,
\[
 \mathcal Q_{X,k}(i,j\in C)+E_{\mathcal Q_{X,k}}B_C(i,j)^2
 =\frac{G_{ij}\{F_i^XG_{jk}+F_j^XG_{ik}\}}{F_k^X}.
 \tag{DE16}
\]
It also gives Q_X,k(i in C)=F_i^X G_ik/F_k^X. These formulas include i=j, k=i and all source-feature coincidences. They are consequences of an original-law polarization, not a replacement of Q_X,k by a vacuum-root law.

For Y=X, comparing the symmetric coefficients of the cubic polynomial in q in DE5 gives the full pointwise identity. Write I_i=1_{i in C}, F_i=F_i^X, V=V_XX. Then, for all i,j,k including repeats,
\[
 \begin{aligned}
 &\mathcal Q_{XX}(i,j,k\in C)
 +E_{\mathcal Q_{XX}}\big[I_iB_C(j,k)^2+I_jB_C(i,k)^2+I_kB_C(i,j)^2\\
 &\hspace{21mm}
 +2\{G_{ij}B_C(i,k)B_C(j,k)+G_{ik}B_C(i,j)B_C(j,k)
       +G_{jk}B_C(i,j)B_C(i,k)\}\big]\\
 &=\frac{2}{V}\{F_iF_jG_{ik}G_{jk}+F_iF_kG_{ij}G_{jk}
                  +F_jF_kG_{ij}G_{ik}\}
   +\frac{U_X(i,j,k)^2}{V}.
 \end{aligned}
 \tag{DE17}
\]
All omitted terms in the associated upper bound are nonnegative. For i=j=k the left side is 10 Q(i in C), while the right side is (6+4) F_i^2/V because U_X(i,i,i)=2F_i. This verifies the repeated-label coefficient, rather than removing that case. Equality of symmetric polynomials on the nonnegative orthant determines every coefficient, with the proper multiplicity also when two or three labels coincide.

DE17 is a chain bound with an explicit fourth-square correction. Dropping the square from its right side is not licensed by the identity. A pure six-chain bound would need an additional comparison of that square with the positive deletion terms on the left. No such comparison or general counterexample is proved here.

## 5. Absorbing the fourth square at a controlled constant

NL3 and 0<=B_C(i,j)<=G_ij give, whenever F_k^X>0,
U_X(i,j,k)=2F_k^X E_Q_X,k B_C(i,j)<=2F_k^X G_ij. The undivided zero interpretation covers F_k^X=0. Symmetry of the three features gives
\[
 0\le U_X(i,j,k)\le2\min\{F_i^XG_{jk},F_j^XG_{ik},F_k^XG_{ij}\},
 \tag{DE18}
\]
and the same for Y. This restates the already inherited fourth-current minimum through the original deletion representation. No new external correlation theorem is needed.

At a formal triple of positions 1,2,3 put a_l=F^X_(i_l) G_(i_m,i_n) and b_l=F^Y_(i_l) G_(i_m,i_n). For nonnegative numbers,
\[
 (\min_l a_l)(\min_l b_l)\le\frac16\sum_{l\ne m}a_l b_m.
\]
Multiply by 4 and by q_i q_j q_k, then sum all ordered labels. Each of the six cross-products has weighted sum Phi_3(X,Y;q). This proves U_3<=4Phi_3, including every repeated physical label. For Y=X one may equivalently use min(a_1,a_2,a_3)^2 <= (a_1a_2+a_1a_3+a_2a_3)/3. Since all other terms on the left of DE5 are nonnegative, DE7 follows.

There is a convenient positive-profile formulation. Set T_q=G D_q. Since F^Y=Gv and G is symmetric,
\[
 \Phi_r(X,Y;q)=v^{\mathsf T}T_q^r F^X.
\]
If, componentwise, T_q F^X<=L F^X for some L>=0, positivity of T_q implies Phi_r<=L^r V_XY. Therefore
\[
 \boxed{\quad
 E_{\mathcal Q_{XY}}m_C\le L,\qquad
 E_{\mathcal Q_{XY}}m_C^2\le2L^2,\qquad
 E_{\mathcal Q_{XY}}m_C^3\le10L^3.
 \quad}
 \tag{DE19}
\]
The second source v is arbitrary and need not equal w. The constants do not depend on its support or its response normalizer, provided V_XY>0. L=0 simply gives m_C=0 almost surely from the first moment. This criterion is proved for the actual original law; no one-point or two-point estimate is applied to a current-adapted set.

## 6. The prescribed Gaussian rate: every real scale and every finite hole

Return to the prescribed critical free state on Z^3 and its original G. For every real R>=1 let
\[
 w_R(x)=e^{-|x|_2^2/(2R^2)},\quad
 X_R=\sum_xw_R(x)\sigma_x,\quad
 \lambda_R=(G*w_R)_0,\quad q_{R,x}=w_R(x)/\lambda_R.
 \tag{DE20}
\]
The normalization is the original infinite-state response, never a deleted-domain response. The elementary center maximum F_R(x)<=lambda_R holds at every such R, without the selected SQ list. For completeness, G is a translation-invariant positive-definite function because it is a spin covariance. Its positive spectral measure, multiplied by the nonnegative Fourier transform of the lattice Gaussian w_R, is a positive measure for G*w_R. The Gaussian transform is nonnegative by its Poisson-summation formula. Therefore |(G*w_R)(x)|<=(G*w_R)(0), while positivity of G and w gives the lower sign. This argument makes no power-law or decay assumption.

Let H be ANY finite induced subgraph of the original lattice, with any finite collection of vertices removed, its original retained couplings and free boundary. Put X_H=sum_(x in H) w_R(x) sigma_x and retain q_R on H. GKS gives G_H<=G entrywise, hence F^X_H(x)<=lambda_R. Thus
\[
 (G_H D_{q_R}F^X_H)(i)
 =\sum_{j\in H}G_H(i,j)w_R(j)F^X_H(j)/\lambda_R
 \le\sum_{j\in H}G_H(i,j)w_R(j)=F^X_H(i).
\]
Apply DE19 with L=1. For every nonzero nonnegative second source Y_H on H, including Y_H=sigma_k at ANY retained k,
\[
 \boxed{\quad
 E_{\mathcal Q^{H}_{X_H,Y_H}}q_R(C)\le1,\qquad
 E_{\mathcal Q^{H}_{X_H,Y_H}}q_R(C)^2\le2,\qquad
 E_{\mathcal Q^{H}_{X_H,Y_H}}q_R(C)^3\le10.
 \quad}
 \tag{DE21}
\]
Because w_R is strictly positive on H, its covariance with every such Y_H is positive. There is no exceptional small-response endpoint in this bound. The inequalities are uniform in R, H, its holes and the second source. They apply in particular before ANY outer-volume limit, so no scale-dependent outer threshold is needed. They do not select a new scale sequence.

### Actual infinite components and the order of limits

The peer ID theorem, [summable-critical-current-deletion.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/summable-critical-current-deletion.md), supplies an existing fixed-source complete-record passage. Its full main and full review were read here. ID2--ID5 construct the actual two-current law in every fixed finite-hole graph by conditioning a positive finite edge-zero event, using the explicitly retained FE finiteness and complete-record input. ID10--ID13 pass summable marked mixtures in total variation, including the original pair-plus-vacuum law and a fixed-root source. That qualitative FE input is adopted at its stated scope; its primary nonpercolation proof is not claimed as a new audit in this manuscript.

Here the mixed coefficient w_R(x)v_y has finite sum at fixed R whenever v is summable. With a fixed finite hole set F and source v restricted to Z^3 minus F, ID's same marked-mixture proof applies to two different source arrays: truncate the ordered tuple list, pass each fixed compatible source record, and bound the tuple tail by sum w_R(x)v_y. The normalizer tends to the positive actual E_F[X_R Y]. If v=delta_k this gives NL's original fixed-k law. The complete component is finite almost surely; repeated roots are retained. This extension uses the identical ID10 positive marked-measure class, not a new mixed-current process.

At this fixed R, q_R is summable and q_R(C)<=sum q_R deterministically. Complete-record TV thus passes all first three mass moments. To pass DE5 itself, for each fixed finite C the original and C-deleted free spin covariances converge on each fixed pair of sites. Bound |B_C(i,j)|<=1 and use the summable q_R on all pairs and triples: Gamma_C<=(sum q_R)^2 and T_C<=(sum q_R)^3. The countable complete-record coupling, bounded convergence at each fixed C, and the same summable source bounds pass both sides of DE5. Thus DE5--DE7 and DE21 hold for the actual infinite original mixed law in every fixed finite-hole graph. This argument first fixes R and F; it does not require a macroscopic complete-record coupling uniform in R or across random holes. Readers using only the earlier outer-first framework still have DE21 on every finite outer graph, and hence its identical outer limsup bound.

### Original native containment, tails and the soft-hit remainder

After sampling the ordered endpoints and first sourced current, add the independent original vacuum current used in Q_XY. The complete marked odd component S of the first current is a subset of the full C, including the repeated-root case. This is an explicit coupling of the original laws. Consequently DE21 also bounds the first three q_R-mass moments of that original native S. No collision or native-intersection conditioning is inserted; such a conditioning can cost its small event probability.

For either of these original geometries, with M its q_R mass and K>0,
\[
 P(M>K)\le10K^{-3},\quad
 E[M^2\mathbf1_{M>K}]\le10/K,\quad
 E[M\mathbf1_{M>K}]\le10/K^2.
 \tag{DE22}
\]
These are genuine uniform square-moment tail budgets, including fixed endpoints. The scalar Taylor remainder also gives, for every t>=0,
\[
 0\le E(1-e^{-tM})-tEM+\tfrac12t^2EM^2
 \le\tfrac16t^3EM^3\le\tfrac53t^3.
 \tag{DE23}
\]
This is a uniform expansion of the stated original soft-hit observable. It is not a uniform expansion of the actual Gaussian posterior, of Xi_C, or of a collision-conditioned component's transform.

## 7. Exact interface with TE's squared energy

In the unpunctured original state take Y=X_R. Keep the exact TE definitions
\[
 J_3(R)=\frac{\sum_{i,j,k}w_R(i)w_R(j)w_R(k)U_{X_R}(i,j,k)^2}
                  {6\lambda_R^3V_R},\qquad V_R=EX_R^2.
\]
Then U_3/V_R=6J_3, and DE5 becomes
\[
 \boxed{\quad
 6J_3(R)=E_{\mathcal Q_{X_R}}
 [q_R(C)^3+3q_R(C)\Gamma_C(q_R)+6T_C(q_R)]
       -6\Phi_3(X_R,X_R;q_R)/V_R.
 \quad}
 \tag{DE24}
\]
The right side is an exact excess over the explicitly specified two-point chain. By DE7 and DE21,
\[
 0\le J_3(R)\le\frac23\frac{\Phi_3}{V_R}\le\frac23
 \qquad\text{for every real }R\ge1.
 \tag{DE25}
\]
This supplies an elementary uniform energy upper bound without SQ. On the old SQ list one also retains TE's stronger small-defect bound J_3<=C delta_R^{2/3}, its source/feature localization, and K_3-J_3->0. The comparison with the three-pin observable is still made only with TE's hypotheses; DE25 does not extend TE's K/J comparison or kernel convergence to all real scales.

The identity distinguishes two operations. NL represents U_X by the mean of a fixed-endpoint deletion response, so J_3 is a square of that mean. DE24 represents the same deterministic J_3 through an ORIGINAL pair-plus-vacuum third-mass identity and additional positive deletion terms. It has not replaced a square of a mean by a mean of a square. A positive third moment by itself is insufficient: it must be assessed together with both positive deletion terms and the subtracted chain in DE24. A strictly positive lower bound for this excess remains open.

## 8. A uniform inequality for the actual complete Gaussian nonlinear gain

There is a useful posterior consequence which does not require upgrading the fixed-model Taylor remainders in Sections 2--3. Continue with X=X_R and q=q_R; the finite-graph version is identical. The weighted covariance A has norm at most 1: a Schur test with sqrt(w_R) uses F_R<=lambda_R, and the same bound holds in every induced finite graph. The exact complete linear projection energy is
\[
 P_{\rm lin}(t;X)=t f^{\mathsf T}(I+tA)^{-1}f,
 \qquad f=\sqrt{D_q}F^X.
\]
Since the full posterior contains that linear subspace, P_G-P_lin>=0. NW8 gives P_G/V<=E_Q(1-e^{-tm_C}). Use DE23 and DE6, and use the exact resolvent identity
\[
 P_{\rm lin}=t\Phi_1-t^2\Phi_2
   +t^3 f^{\mathsf T}A^2(I+tA)^{-1}f
 \ge t\Phi_1-t^2\Phi_2+\frac{t^3}{1+t}\Phi_3.
\]
Substitution of DE24 yields
\[
 \begin{aligned}
 0\le\frac{P_G-P_{\rm lin}}V
 \le{}&\frac{t^2}{2}E\Gamma_C+t^3J_3
       +\frac{t^4}{1+t}\frac{\Phi_3}V
       -\frac{t^3}{2}E[m_C\Gamma_C]-t^3ET_C\\
 \le{}&\frac{t^2}{2}E\Gamma_C+t^3J_3+\frac{t^4}{1+t}.
 \end{aligned}
 \tag{DE26}
\]
This holds for every t>=0, every real R>=1 and the actual complete Gaussian posterior. For the countably infinite observation set, first use finite observation windows. Their posterior and linear projections each converge in L2 as the windows increase. The right-side nonnegative q sums converge by Tonelli; fixed-R summability also bounds them. The already established fixed-source current passage supplies the same original infinite Q. This is a passage of an inequality, not an exchange of scale limits with derivatives of the posterior.

On the same SQ list, the existing NW deletion estimate and TE energy bound give the further valid but generally nonsharp bound
\[
 0\le(P_G-P_{\rm lin})/V
 \le C t^2\sqrt{\delta_R}+C t^3\delta_R^{2/3}+t^4/(1+t).
 \tag{DE27}
\]
It does not prove a native energy floor or a uniform cubic asymptotic for P_G-P_lin. The t^2 deletion term in this inequality has not been canceled by a matching all-scale lower bound on the actual likelihood variance. Root is independently studying a stronger full-posterior cubic limit; that separate work is not a premise of DE5--DE27.

## 9. Exact calibration, source use, and failed routes

The [author checker](../check/batch16_deletion_energy_check.py) was actually executed ONCE with uv run --offline python. Its [captured result](../check/batch16_deletion_energy_check.json) is PASS. The implementation computes both current masses and Ising moments from the original finite models, using Fraction throughout. Its exact five-category compression of each two-current edge is the method read and credited from the batch-15 NW review checker: it sums all integer counts of each parity/occupancy class, rather than truncating counts. No old checker was imported or executed. This is an author check using that known enumeration method, not an independently authored second implementation of the new theorem.

Nine graph fixtures include an isolated vertex, one edge, a three-site path, triangle, four-cycle, three-leaf star, a square with a diagonal, five-cycle, and two disconnected edges. The graphs and rational tanh couplings are finite algebraic tests; they are not critical cubic simulations. There were 7,181 compressed pair-support configurations, 763 admissible records, 94 positive-response source-pair cases and two zero-response channels. The source cases include repeated profiles and some degenerate one-site choices; they are not advertised as 94 independent positive macroscopic examples.

The exact assertions cover 856 fixed-endpoint two-visit entries, 1,335 symmetric pointwise three-visit entries, 188 mixed third identities, 188 mixed fourth-square chain bounds and 282 normalized first/second/third moment bounds. They include all feature repetitions, physical repeated roots and zero source coordinates. In addition, the same script independently integrates the actual spin-mixture density polynomials against standard Gaussian moments, without invoking the displayed coefficient formulas to construct those polynomials: eight posterior cubic coefficients and 34 deleted-output likelihood cubic coefficients agree exactly. The resulting coefficients are calculated from the finite spin law; all Gaussian polynomial integrals use exact Wick/monomial moments. No floating-point search, simulation or fitted exponent was performed.

The input use is bounded and explicit. TE/NL/NW main texts and all three complete reviews were read in full. TE's source normalization, NL's fixed-k law and NW's signed-field component identity are mathematical inputs. NW's second-order identity is polarized as stated; its third-order gap is not treated as a prior theorem. The peer ID main and full review supply the fixed-source complete-record passage, retaining their explicit FE/DS ancestry. A full new audit of every FE, DS, critical-continuity or infrared primary proof is not claimed. The new cubic finite algebra and uniform positive-profile bound do not need the critical input at all.

Several initially explored routes were not adopted:

1. A guessed pure six-chain three-visit inequality was not available from the old one/two-visit bounds. The exact calculation exposes U_3 on the right, so discarding it is unjustified. The safe constant-10 conclusion is proved; the sharper pure-chain statement is left open, not declared false.
2. Fixed-root containment alone gives only local lower deletion responses such as beta_k(i,j)>=G_ij Q_X,k(i in C). It gives no scale-independent lower bound for TE's normalized square. Deterministic one-site deletion lower bounds proportional to G_iz G_zj fail on a leaf: deleting the leaf does not change correlations between its other vertices. That finite obstruction does not constitute a critical-lattice counterexample to a separate macroscopic estimate.
3. The complete peer spatial-collision/mean-collapse main was read as context. Its law is collision-conditioned and its original-law return retains delta_R. The complete squared-correlation vacancy-influence main was likewise read as context; its annealed/independent vacancy laws control covariance fluctuations but leave their mean screen. Neither theorem is transferred to Q_X,k. Their reviews were not newly read and their conclusions are not premises of this manuscript. Three other nearby vacancy files were fetched but not mathematically read after the present exact route became productive; their contents are not adopted.
4. A bounded public-source search for a general original-current multivisit diagram bound found no directly adopted proof. Search snippets and source titles are not evidence that no such result exists. This manuscript makes no repository-wide or literature-wide priority claim.

The author first sent the cubic likelihood/occupation candidate to root and native_gain before the exact run. Root then reported a separate ongoing full-posterior Hermite project and identified its peer PC intake; the author had not read that PC text and did not use it in the finite coefficient proof. Root supplied no steps in DE5, DE7 or the positive-profile bound. Those exchanges are provenance, not independent review. All existing frozen manuscripts, navigation, other units and repository guides were left unchanged, and no Forum post or remote commit was made by this author.

The next substantive amplitude question is to force a positive excess in DE24, or to turn these now bounded original mass tails into a verified native information mechanism. The original fixed pure power, full-real-mesh field law, all Schwartz moments, OS/clustering, non-Gaussian amplitude, renormalized stress Ward closure and full finite-admissible Mobius covariance have not been proved.
