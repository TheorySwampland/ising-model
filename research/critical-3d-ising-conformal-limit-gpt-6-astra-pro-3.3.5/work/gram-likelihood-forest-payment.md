# Original Gram likelihood payment on forests

2026-10-09 UTC. Ising 3.3.5, development 44. Unfrozen author checkpoint. Authors: complex_strip_author and same_component_moment_check41; root supplied the original joint-likelihood direction, required retention of the DC43 fees and the actual original Gram measure, and supplied author-side guidance on the deletion-matrix spectral constraint. None of these contributions is an independent review. No canonical manuscript or earlier frozen file is changed.

This checkpoint proves a positive-time statement about the **original component and Gram likelihood average on every finite forest**. Under any real field, the original component law weighted by its squared normalized partition ratio is dominated, on all nonnegative increasing component marks, by the original zero-field component law. Consequently the complete positive initial fees in DC43 remain paid after the actual joint-likelihood weighting, and a discounted Gram score integral has a dimension-independent bound. The moving posterior Hessian in RP5 is not paid by this argument. The complete actual fourth-tensor bound on trees was already proved in TP5--TP6 and is not claimed as a new result here. The original three-dimensional scaling-limit problem remains OPEN.

## 1. Original model, densities, and two different averages

Let the original prior be a finite zero-field pair ferromagnet on a loopless graph \(\Lambda\), with finite couplings \(J_e\ge0\). Retain
\[
 X=\sum_xw_x\sigma_x,\quad w_x\ge0,\qquad
 G_{ij}=E_0\sigma_i\sigma_j,\quad F_i=E_0X\sigma_i,\quad
 V=E_0X^2,
\]
and the original rates \(q_i\ge0\). For the quantitative DC fees assume exactly \(q_iF_i\le w_i\). In the original Gaussian-source specialization the prescription remains \(q_i=w_i/\lambda_R\); nothing here chooses new rates. Write \(I=\{i:q_i>0\}\). The source-active block is \(I_*=\{i\in I:F_i>0\}\). Source-free connected components factor from every relevant ratio and source cumulant as in GM/HM; their output coordinates, full source and full variance are not replaced.

Put \(s_i=\sqrt{q_i}\sigma_i\) on the whole observation set \(I\). Matrix and tensor indices below are restricted to \(I_*\), where \(f_i=\sqrt{q_i}F_i\), \(A_{ij}=E_0s_is_j\), and, under adaptation, \(\rho=\|A\|_{\rm op}\le1\). A component \(C\) in the old source-plus-vacuum complete-union root law \(Q_k\) contains its marked root \(k\). Use the normalized partitions
\[
 Z_U(h)=2^{-|U|}\sum_{\sigma_U}
 e^{\sum_{e\subset U}J_e\sigma_e+\sum_{i\in U}h_i\sigma_i},
 \quad a_C=Z_{\Lambda\setminus C}(0)/Z_\Lambda(0),
\]
\[
 R_C(h)=\frac{Z_{\Lambda\setminus C}(h)/Z_{\Lambda\setminus C}(0)}
                  {Z_\Lambda(h)/Z_\Lambda(0)}.
 \tag{GL1}
\]
Complement spins, means and covariances are extended by zero on \(C\). All component laws, source weights, \(q\), and initial matrices are held fixed while the real field varies.

The unchanged actual record is \(Y_i(t)=\sqrt{tq_i}\sigma_i+Z_i\), with the original spin sample and independent standard Gaussian noises. Its physical posterior field is \(h_i(t,y)=\sqrt{tq_i}y_i\). Both the actual density and the deleted density are Lebesgue densities on the **same** \(\mathbb R^I\), with the same standard Gaussian reference \(\varphi_I\):
\[
 p_t(y)=\varphi_I(y)e^{-t\sum_Iq_i/2}\frac{Z_\Lambda(h(t,y))}{Z_\Lambda(0)},
\]
\[
 p^0_{C,t}(y)=\varphi_I(y)e^{-t\sum_{I\setminus C}q_i/2}
             \frac{Z_{\Lambda\setminus C}(h(t,y))}{Z_{\Lambda\setminus C}(0)}.
 \tag{GL2}
\]
The deleted signal is zero on \(I\cap C\), so those coordinates remain pure Gaussian noise. With \(M_C=q(C)=\sum_{i\in I\cap C}q_i\), GL1--GL2 give exactly
\[
 R_C(h(t,y))=e^{-tM_C/2}\frac{p^0_{C,t}(y)}{p_t(y)}.
 \tag{GL3}
\]

Let the weighted **initial** deletion matrix and Gram factor be
\[
 B_C=\sqrt{D_q}(G-G^{\Lambda\setminus C})\sqrt{D_q},\quad
 \tau_C=\|B_C\|_{\rm HS}^2,\quad
 g_k(C,D)=\langle B_C,B_D\rangle_{\rm HS}.
\]
These matrices are symmetric and entrywise nonnegative; their diagonal is \(q_i\mathbf1_{\{i\in C\}}\), so \(\operatorname{tr}B_C=M_C\). No positive-semidefinite deletion order is assumed. Retain the original ordered-label tensor and probability measure
\[
 \mathfrak a_{kij}=-\kappa_{4,0}(X,s_k,s_i,s_j),\quad
 T_0=\|\mathfrak a\|_{\rm HS}^2
     =4\sum_kf_k^2\|E_{Q_k}B_C\|_{\rm HS}^2,
\]
\[
 \Pi_0(k,C,D)=\frac{4f_k^2}{T_0}Q_k(C)Q_k(D)g_k(C,D).
 \tag{GL4}
\]
If an active root exists, \(g_k(C,D)\ge q_k^2>0\), \(T_0>0\), and \(V>0\). If none exists, the source tensor is identically zero and no ratio or \(\Pi_0\) is formed. All pair expectations below include the original root sum. The two components are independent under each \(Q_k\otimes Q_k\) **before** the displayed Gram weighting; \(\Pi_0\) is not an actual posterior component law.

Define the likelihood-only quantity
\[
 S_{C,D}(h)=R_C(h)^2R_D(h)^2,\qquad
 \mathcal L(t)=E_{\Pi_0}E_{P_t}S_{C,D}(h(t,Y)).
 \tag{GL5}
\]
It retains the actual shared output denominator:
\[
 E_{P_t}S_{C,D}
 =e^{-t(M_C+M_D)}
   \int_{\mathbb R^I}\frac{(p^0_{C,t})^2(p^0_{D,t})^2}{p_t^3}\,dy.
 \tag{GL6}
\]
By contrast, the actual RP5 fourth-tensor ratio is
\[
 \frac{E\mathcal T_q(h(t,Y))}{T_0}
 =E_{\Pi_0}E_{P_t}
 \left[S_{C,D}\frac{\langle H_C(h),H_D(h)\rangle}{g_k(C,D)}\right],
\]
where \(H_C(h)=B_{C,h}-2d_C(h)d_C(h)^{\mathsf T}\),
\(B_{C,h}=\operatorname{Cov}_h(s)-\widetilde{\operatorname{Cov}}_{C,h}(s)\), and
\(d_C(h)=E_hs-\widetilde E_{C,h}s\). These moving matrices are not the initial \(B_C\).

## 2. General-graph joint score identity

Use the actual Brownian observation \(H_t^{\rm obs}=t s+W_t^{\rm raw}\), with its observation filtration and innovation
\[
 d\mathcal W_t=dH_t^{\rm obs}-m_t\,dt,\qquad m_t=E[s\mid H_t^{\rm obs}].
\]
The Brownian motion in the following stochastic differentials is \(\mathcal W\), **not** the raw independent noise \(W^{\rm raw}\). This is the filtration of the whole original record on \(I\). The difference \(d_C\) is zero on the unrelated source-free blocks, so the displayed active-block contractions equal the full-record contractions. The physical field is \(h_i(t)=\sqrt{q_i}(H_t^{\rm obs})_i\), which has precisely GL2 at each fixed time. The old NW11--NW12 likelihood equations give
\[
 dR_C=-R_Cd_C\cdot d\mathcal W-\tfrac12M_CR_C\,dt,
\]
\[
 dS_{C,D}=-2S_{C,D}(d_C+d_D)\cdot d\mathcal W
          +S_{C,D}(K_{C,D}-M_C-M_D)\,dt,
\]
\[
 K_{C,D}=\|d_C\|^2+\|d_D\|^2+4d_C\cdot d_D.
 \tag{GL7}
\]
The coefficient 4 is the shared-noise quadratic covariation. It would be absent under an impermissible replacement by independent outputs. For example put \(z=H^{\rm obs}\), so \(h_i=\sqrt{q_i}z_i\). The first equation follows directly from
\(\nabla_z\log R_C=-d_C\),
\(\Delta_z\log R_C=-M_C+\|m\|^2-\|\widetilde m_C\|^2\), and Itô's formula under the actual innovation.

The exact integrated equation is
\[
 \mathcal L(t)=E_{\Pi_0}e^{-t(M_C+M_D)}
 +\int_0^t E_{\Pi_0}E_{P_u}
 \left[e^{-(t-u)(M_C+M_D)}S_{C,D}(h(u))K_{C,D}(h(u))\right]du.
 \tag{GL8}
\]
The integral's integrand is nonnegative **after the original Gram average**, although \(K_{C,D}\) need not be nonnegative for a fixed pair and field. Indeed fix \(k,h\) and \(v\ge0\), set \(b_C=Q_k(C)e^{-vM_C}R_C(h)^2\), and write
\[
 U=\sum_C b_CB_C,\quad W=\sum_Cb_CB_C\|d_C\|^2,
 \quad V_\ell=\sum_Cb_CB_C(d_C)_\ell.
\]
Then exact finite expansion gives
\[
 \sum_{C,D}b_Cb_Dg_k(C,D)K_{C,D}
 =2\langle U,W\rangle+4\sum_\ell\|V_\ell\|_{\rm HS}^2\ge0.
 \tag{GL9}
\]
The first inner product is nonnegative because \(U,W\) are entrywise nonnegative. The second term is a square, even when \(V_\ell\) has mixed signs. This retains the two original component probabilities and their Gram contraction throughout.

For comparison, without a Gram mark old RP8 states
\[
 E_{Q_k}[R_C^2(M_C-\|d_C\|^2)]
 =\frac{(\operatorname{Cov}_h(s)\operatorname{Cov}_h(X,s))_k}{f_k}\ge0.
 \tag{GL10}
\]
It cannot be multiplied by \(B_C(0)\) inside the component expectation. More explicitly let
\(U_k=E_{Q_k}[R_C^2B_C]\),
\(V_{k\ell}=E_{Q_k}[R_C^2B_C(d_C)_\ell]\), and
\(G_k=E_{Q_k}[R_C^2B_C(M_C-\|d_C\|^2)]\). Then
\[
 \mathcal L'(t)=\frac4{T_0}\sum_k f_k^2E_{P_t}
 \left[-2\langle U_k,G_k\rangle+4\sum_\ell\|V_{k\ell}\|_{\rm HS}^2\right].
 \tag{GL11}
\]
The scalar sign in GL10 does not assign a sign to \(G_k\) or pay the matrix square in GL11. GL8--GL11 are exact interfaces, not a general-graph upper bound.

All quantities here are finite sums of smooth finite-spin partition ratios. On each finite time interval their derivatives have finite Gaussian moments, by finite-spin exponential envelopes. This justifies the stochastic integrals, expectations and the following finite right derivatives at zero; it does not assert a convergent observation-time Taylor series.

At zero \(d_C=0\), and the posterior mean equations give
\[
 dd_C=B_{C,h}\,d\mathcal W-\widetilde{\operatorname{Cov}}_{C,h}(s)d_C\,dt.
\]
Thus GL7 yields exactly
\[
 \mathcal L(0)=1,\quad
 \mathcal L'(0)=-E_{\Pi_0}(M_C+M_D),
\]
\[
 \mathcal L''(0)=E_{\Pi_0}
 [(M_C+M_D)^2+\tau_C+\tau_D+4g_k(C,D)].
 \tag{GL12}
\]
Here \(\tau_C,\tau_D,g\) are respectively the initial quadratic variations of \(d_C,d_D\) and their common-noise cross variation. Put \(c(\rho)=2+4\rho+8\rho^2\). DC5 in both orientations implies
\[
 0\le\mathcal L''(0)\le
 3E_{\Pi_0}[M_C^2+M_D^2+\tau_C+\tau_D]
 \le6c(\rho)\le84.
 \tag{GL13}
\]
The first bound uses \((M_C+M_D)^2\le2(M_C^2+M_D^2)\) and \(4g\le2(\tau_C+\tau_D)\). This is a likelihood-only initial curvature fee. It supplies neither a uniform positive-time remainder nor a bound on the moving RP5 Hessian.

## 3. A field-weighted original component law on a forest

Assume now that the positive-coupling graph is a forest. Fix an active root \(k\) and a source endpoint \(x\) with \(w_xG_{xk}>0\). Work in their positive-coupling tree component \(T\). Deleting zero-coupling edges is an exact factorization, not a change to a positive interaction. Define the original endpoint channel and fixed endpoint mixture by
\[
 Q_{xk}(C)=\frac{W_{xk}(C)a_C^2}{G_{xk}},\qquad
 Q_k=\sum_{x:G_{xk}>0}\omega_{xk}Q_{xk},\qquad
 \omega_{xk}=\frac{w_xG_{xk}}{F_k}.
 \tag{GL14}
\]
Here \(W_{xk}(C)\) is exactly RP's internal two-current weight, with first sources \(\{x\}\triangle\{k\}\), second sources empty, complete union connected on \(C\), and both marked endpoints retained. When \(x=k\), the parity source is empty but the marked root remains. The \(\omega_{xk}\) are the original zero-field weights and sum to one; they are never updated to a different source law.

Let \(P=[x,k]\), with \(P=\{k\}\) in the repeated-endpoint case, and set \(\theta_e=\tanh J_e\), \(p_e=\theta_e^2\). On a tree, the source-current parity is odd on \(P\) and even elsewhere, while the vacuum current is even on every edge. Edge weights therefore factor. The union contains every edge of \(P\); each other edge is independently present with probability
\(1-\cosh(J_e)^{-2}=p_e\). Hence \(Q_{xk}\) is exactly the component grown from the forced path \(P\) using these independent off-path edges. For connected \(C\supset P\), its probability is
\[
 Q_{xk}(C)=
 \prod_{e\subset C,\ e\notin P}p_e
 \prod_{e=(u,v),\ u\in C,\ v\notin C}(1-p_e).
\]
Edges entirely outside the component have already been summed out; they add no extra factor.

Orient every off-path branch away from \(P\). For an edge \(e=(\operatorname{parent}(v),v)\), let \(T_v\) be the entire hanging subtree beyond that edge and put
\[
 z_v(h)=Z_{T_v}(h)/Z_{T_v}(0),\qquad m_v(h)=E_{T_v,h}\sigma_v,
 \qquad z_T(h)=Z_T(h)/Z_T(0).
\]
If \(C\supset P\), its complement consists exactly of the subtrees beyond its closed boundary edges. Thus
\(R_C(h)=z_T(h)^{-1}\prod_{v\text{ at closed boundary}}z_v(h)\).
All other original connected components cancel from this ratio, including any source-free observed components.

Let \(K_v\) be the total contribution of this branch to
\(Q_{xk}(C)z_{T\setminus C}(h)^2\), conditional on its parent already belonging to \(C\). Closing the entering edge contributes \((1-p_e)z_v^2\); opening it deletes \(v\) and contributes \(p_e\) times the independent child branch sums. Therefore
\[
 K_v=(1-p_e)z_v^2+p_e\prod_{w\text{ child of }v}K_w.
 \tag{GL15}
\]
This formula counts a closed exterior subtree once, as its full normalized partition. It does not resample or remove the actual observed coordinates in that subtree.

For completeness define
\[
 a_v=e^{h_v}\prod_w(1+\theta_{vw}m_w),\qquad
 b_v=e^{-h_v}\prod_w(1-\theta_{vw}m_w).
\]
The exact finite tree spin sum gives
\(z_v=(\prod_wz_w)(a_v+b_v)/2\) and \(m_v=(a_v-b_v)/(a_v+b_v)\). Multiplication gives
\[
 z_v^2(1-m_v^2)=\prod_w z_w^2(1-\theta_{vw}^2m_w^2).
\]
Starting at the leaves and using GL15 now proves
\[
 \prod_wK_w=z_v^2(1-m_v^2),\qquad
 K_v=z_v^2(1-p_em_v^2).
 \tag{GL16}
\]
Empty products equal one. Finite couplings and fields give \(z_v>0\), \(|m_v|<1\), and positive denominators.

Under the normalized law proportional to \(Q_{xk}(C)R_C(h)^2\), an off-path edge whose parent is in the component opens with probability
\[
 p_e(h)=\frac{p_e\prod_wK_w}{K_v}
       =\frac{p_e(1-m_v^2)}{1-p_em_v^2}\le p_e.
 \tag{GL17}
\]
Given that it opens, the child branch laws are their independent normalized laws. Thus the entire normalized component law is exactly the component of \(P\) in independent off-path Bernoulli edges with the fixed parameters \(p_e(h)\). These parameters depend on the fixed physical field and original hanging subtrees, not on a previously explored random component. Pre-sampling all off-path edge uniforms couples this component \(C^h\) to the original component \(C^0\) with \(C^h\subset C^0\).

The total unnormalized channel mass is, by the old covariance representation,
\[
 \eta_{xk}(h)=\sum_CQ_{xk}(C)R_C(h)^2
            =\operatorname{Cov}_h(\sigma_x,\sigma_k)/G_{xk}\le1.
\]
The last bound needs no new external premise: old TP7 proves it by multiplying the real-field tree regression slopes along \([k,x]\), each at most \(\theta_e\), and then multiplying by \(\operatorname{Var}_h\sigma_k\le1\). Equivalently each one-edge slope is
\(\theta_e(1-\widehat m_v^2)/(1-\theta_e^2\widehat m_v^2)\le\theta_e\), where \(\widehat m_v\) is the cavity mean in the orientation from \(k\). These path-oriented means need not equal the off-path means in GL15--GL17. For \(x=k\), the empty slope product gives \(\eta_{kk}=\operatorname{Var}_h\sigma_k\).

It follows that, for every nonnegative function \(\phi\) increasing under inclusion of components,
\[
 E_{Q_{xk}}[R_C(h)^2\phi(C)]
 =\eta_{xk}(h)E\phi(C^h)\le E\phi(C^0).
\]
Mixing with the unchanged \(\omega_{xk}\) in GL14 proves the positive-time component statement:
\[
 \boxed{\quad E_{Q_k}[R_C(h)^2\phi(C)]\le E_{Q_k}\phi(C)
 \quad\text{on every finite forest, for all real }h.\quad}
 \tag{GL18}
\]
The endpoint may be unobserved, with \(q_x=0\); no source truncation occurred. Endpoints with \(G_{xk}=0\) have zero mixture weight and are not divided by their correlation. Source-free root channels are treated by the original unnormalized zero identity. GL18 itself does not require adaptation; adaptation is used only when importing the numerical initial fees.

## 4. Paid joint Gram and score costs on forests

On a tree, the zero-field path product gives exactly
\[
 (B_C)_{ij}=\sqrt{q_iq_j}G_{ij}\,
 \mathbf1_{\{C\cap[i,j]\ne\varnothing\}}.
\]
The repeated-label path \([i,i]\) is the singleton \(\{i\}\), and cross-tree entries are zero. Every entry is consequently a nonnegative increasing component mark. GL18 gives
\[
 0\le E_{Q_k}[R_C(h)^2B_C]\le E_{Q_k}B_C
 \quad\text{entrywise}.
\]
The original Gram square in GL4 therefore proves
\[
 \boxed{\quad E_{\Pi_0}S_{C,D}(h)
 =\frac4{T_0}\sum_kf_k^2
    \|E_{Q_k}[R_C(h)^2B_C]\|_{\rm HS}^2\le1.\quad}
 \tag{GL19}
\]
This is a pointwise real-field inequality. In particular \(\mathcal L(t)\le1\) for every finite actual observation strength, with no dependence on the number of observed vertices.

More generally let \(\Phi_k(C,D)\) satisfy that
\(g_k(C,D)\Phi_k(C,D)\) is nonnegative and separately increasing in both components. Applying GL18 first in one component and then in the other gives
\[
 E_{\Pi_0}[S_{C,D}(h)\Phi_k(C,D)]\le E_{\Pi_0}\Phi_k(C,D).
 \tag{GL20}
\]
It is the numerator \(g\Phi\) that must be increasing; no monotonicity is asserted for a quotient by \(g\). This proof leaves each original expectation inside its Gram square and never replaces it with a single-component second moment.

For example write \(K_2=\langle B_C^2,B_D\rangle/g\) and
\(K_3=\langle B_C^3,B_D\rangle/g\), exactly as in DC43. Multiplying the complete DC5 fee by \(g\) gives
\[
 (M_C^2+\tau_C)g+3M_C\langle B_C^2,B_D\rangle
                       +4\langle B_C^3,B_D\rangle.
\]
This is a sum of nonnegative entrywise matrix polynomials and is separately increasing. Products and powers here preserve entrywise order of nonnegative matrices; they do not require positive semidefiniteness. DC5--DC7 and GL20 therefore yield, for every real field on the same finite forest,
\[
 E_{\Pi_0}[S(M_C^2+\tau_C+3M_CK_2+4K_3)]\le c(\rho)\le14,
\]
\[
 E_{\Pi_0}[S(\tau_C+\tau_D)]\le2c(\rho)\le28,
\]
\[
 \boxed{\quad E_{\Pi_0}[S((M_C+M_D)^2+\tau_C+\tau_D)]
 \le6+12\rho+18\rho^2\le36.\quad}
 \tag{GL21}
\]
All three remain true after averaging over the actual output at any finite strength. These are propagated fees with the shared density quotient GL6, not moment statements under a newly chosen posterior law.

Combining GL8--GL9 with GL19 pays an actual discounted score integral:
\[
 \begin{split}
 0\le{}&\int_0^tE_{\Pi_0}E_{P_u}
 [e^{-(t-u)(M_C+M_D)}S(u)K_{C,D}(u)]\,du\\
 ={}&\mathcal L(t)-E_{\Pi_0}e^{-t(M_C+M_D)}\\
 \le{}&1-E_{\Pi_0}e^{-t(M_C+M_D)}
 \le\min\{1,\,2(\rho+1)t\}\le\min\{1,4t\}.
 \end{split}
 \tag{GL22}
\]
The penultimate bound uses \(1-e^{-x}\le x\) and the old GM bound
\(E_{\Pi_0}(M_C+M_D)\le2(\rho+1)\). The integrand's nonnegativity is the Gram identity GL9, not a sign assertion for a fixed pair's mixed score.

## 5. Exact remaining interface and attribution

The forest step is GL15: after the first closed edge, each exterior piece is a disjoint hanging subtree; the open alternative is a product of independent child branch sums. In a general graph with cycles, an exterior connected piece can touch several explored vertices, and those alternatives need not factor into these branch sums. Neither the scalar covariance comparison nor DC43 supplies the resulting marked joint-boundary comparison. This checkpoint proves no extension of GL18--GL22 to cyclic graphs and gives no counterexample to such an extension.

The operator constraint alone does not close that step. At zero, \(0\le B_C\le A\) entrywise implies \(\|B_C\|_{\rm op}\le\rho\), without a PSD claim for \(B_C\). On the active block \(I_*\), at an arbitrary real field, FKG covariance nonnegativity and Ding--Song--Sun, [arXiv:2107.09243v3, Corollary1.3](https://arxiv.org/html/2107.09243v3), give
\(0\preceq\operatorname{Cov}_h(s)\preceq\rho I\) and
\(0\preceq\widetilde{\operatorname{Cov}}_{C,h}(s)\preceq\rho I\): apply their entrywise zero-field bound to the full and induced complement graphs, followed by the norm estimate using \(A\). Hence
\(\|B_{C,h}\|_{\rm op}\le\rho\). This is a valid moving **operator** bound, not an upper bound for its squared Hilbert--Schmidt norm in GL6 and not a Loewner deletion comparison. It is not needed for the forest proof. An initial \(L^1\) bound for \(\tau_C\) does not by itself give an exponential moment or positive-time control of the moving Hessian.

Even on forests, GL19--GL22 involve initial nonnegative marks and a discounted score integral. The moving \(H_C(h)\) in RP5 is neither such a mark nor an initial matrix. These equations do not replace TP's previously proved actual fourth-tensor theorem. The source-sensitive original growing-observer problem on the critical three-dimensional lattice, and its required finite/infinite-volume passages, remain unpaid here.

Direct predecessors: RP1--RP5 for the exact component laws, densities, Gram measure and moving kernel; NW11--NW12 and RP8/NW15 for the innovation identities and the existing unmarked cancellation; GM/HM/DC43 for the unchanged initial fees; TP7 for real-field tree regression, with TP5--TP6 acknowledged as the already proved full tree budget. The author read DC43's complete 153-LF main, the relevant RP definitions and formulas, TP1--TP7 in lines1--110, and UR lines1--122. The child independently derived the branch normalization and read TP lines1--99 and UR lines1--122 after targeted searches. Those readings and local checks are author-side and add zero complete independent review votes.

The new content is GL15--GL22's original component/Gram domination and its actual positive-time score consequence, together with GL12--GL13's limited general-graph likelihood curvature calculation. No global priority claim is made. The source record will distinguish mathematical premises from search-only leads and will record exact artifact identities when this checkpoint is complete. No mathematical program, numerical or symbolic checker, enumeration, simulation, or old test has been run.
