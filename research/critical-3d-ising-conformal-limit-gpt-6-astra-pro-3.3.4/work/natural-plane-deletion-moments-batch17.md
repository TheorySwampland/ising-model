# Natural-plane covariance deletion: a quantitative fourth-defect bound and the codimension threshold

2026-10-08 UTC, batch 17. Author: plane17. **Author v1; complete independent nonauthor review is required before adoption.** Only this new own-unit manuscript and scratch provenance are written. All earlier texts and other units are unchanged.

The original ordered source-pair-plus-vacuum current law now has a small static covariance-deletion square at the actual natural plane precision. On the same existing SQ list, this note proves
\[
 E_{\mathcal Q_R}\Gamma_R^{\rm pl}\le C_\zeta\delta_R^{1/36}.
 \tag{NP1}
\]
No existence of a branch with vanishing original defect is assumed or established. The finite-scale inequality holds on the stated SQ tail and becomes small if such a branch is considered. Every fixed moment below order \(3/2\) then vanishes as well. The proof combines the existing QT normal-translation estimate with the original-current pointwise mean behind peer GE, but pays the change from three-dimensional bulk weights to the genuine two-dimensional plane weights.

The plane kernel has a weak-\(L^{4/3}\) envelope under its own pair probability. Accordingly the same cutoff mechanism gives a polynomial first-moment tail, rather than GE's bulk exponential tail. An explicit abstract example shows the sharp endpoint of that cutoff information. A final short corollary compares the covariance-matched Gaussian reference outputs at every finite plane strength. It does not compare the actual Ising outputs and does not pay the LR nonlinear-response budget.

## 1. One original source law and the actual plane normalization

Retain exactly the prescribed critical zero-field nearest-neighbor free state, its existing SQ integer radii, and
\[
 \begin{gathered}
 w_R(x)=e^{-|x|_2^2/(2R^2)},\quad W_R=\sum_x w_R(x),\quad
 \lambda_R=\sum_xw_R(x)G(x),\\
 X_R=\sum_xw_R(x)\sigma_x,\quad V_R=E X_R^2,\quad
 Z_R=X_R/\sqrt{V_R},\quad
 \delta_R=-\frac{\kappa_4(X_R)}{2V_R^2}\in[0,1].
 \end{gathered}
 \tag{NP2}
\]
Thus \(V_R\asymp R^3\lambda_R\), \(cR^{3/2}\le\lambda_R\le CR^2\), and \(G*w_R\le\lambda_R\). None of these quantities is recomputed after a deletion or after restricting an observer.

The geometry law \(\mathcal Q_R\) is the actual law already constructed in ID and retained in DO/DX: choose ordered physical endpoints \(a,b\) with probability \(w_R(a)w_R(b)G(a,b)/V_R\), then one sourced current with boundary \(a\triangle b\) and an independent vacuum current. Keep their complete marked positive-union component \(C\). Repeated physical endpoints retain a marked root, including an isolated root. The whole marked component is finite almost surely. It is not a one-color native odd component, the new CP two-sourced-current record, a collision-conditioned law, a vacancy mask, or a posterior geometry. Any fresh spins and observation noises used below are independent of this auxiliary geometry under the original joint experiment.

For every fixed finite \(C\), let \(G_{\mathbb Z^3\setminus C}^{\rm f}\) denote the actual genuine free-complement covariance, extended by zero on deleted coordinates. Define
\[
 \Delta_C(i,j)=G(i,j)-G_{\mathbb Z^3\setminus C}^{\rm f}(i,j),
 \qquad 0\le\Delta_C(i,j)\le G(i,j).
 \tag{NP3}
\]
The comparison is entrywise. The matrix difference need not be positive semidefinite.

Let \(P=\{0\}\times\mathbb Z^2\). Fix either a nonzero nonnegative smooth compact profile \(\zeta\), or the full Gaussian profile \(\zeta(z)=e^{-|z|^2/2}\). The original natural plane objects are
\[
 \begin{gathered}
 W_R^\zeta=\sum_{z\in\mathbb Z^2}\zeta(z/R),\qquad
 \lambda_R^\zeta=
 \left\|\bigl(\sqrt{\zeta(z/R)}\,G((0,z-w))
                  \sqrt{\zeta(w/R)}\bigr)_{z,w}\right\|,\\
 q_i^{\rm pl}=\zeta(i_\parallel/R)/\lambda_R^\zeta,\qquad
 \mu_R^\zeta(i)=\zeta(i_\parallel/R)/W_R^\zeta,\qquad
 a_R^\zeta=\lambda_R^\zeta/W_R^\zeta .
 \end{gathered}
 \tag{NP4}
\]
The last two objects are a probability on the full weighted plane and a scalar normalization. Zero profile sites have zero weight. QT proves the compact-profile calibration; PC/MD establish it also for the stated full Gaussian profile:
\[
 W_R^\zeta\asymp_\zeta R^2,\qquad
 \lambda_R^\zeta\asymp_\zeta\lambda_R/R,\qquad
 a_R^\zeta\asymp_\zeta\lambda_R/R^3,\qquad
 \sup_i\mu_R^\zeta(i)\le C_\zeta R^{-2}.
 \tag{NP5}
\]
The Gaussian profile observes the full plane; a compact profile observes only its actual positive patch. In both cases \(\sum_iq_i^{\rm pl}<\infty\) at fixed \(R\).

Write
\[
 \begin{split}
 b_C(i,j)&=\Delta_C(i,j)/a_R^\zeta,\\
 \Gamma_R^{\rm pl}(C)
 &=\sum_{i,j\in P}q_i^{\rm pl}q_j^{\rm pl}\Delta_C(i,j)^2
   =\int b_C^2\,d(\mu_R^\zeta)^{\otimes2},\\
 m_R&=E_{\mathcal Q_R}\Gamma_R^{\rm pl},\qquad
 u_R=\int E_{\mathcal Q_R}b_C\,d(\mu_R^\zeta)^{\otimes2}.
 \end{split}
 \tag{NP6}
\]
Every ordered pair, including the diagonal and every coincidence with a physical source mark, is present. At fixed \(R\), \(\Gamma_R^{\rm pl}\le(\sum_iq_i^{\rm pl})^2<\infty\). This fixed-scale bound is only for construction and outer passage.

## 2. The exact original-current mean and the changed pair dimension

The finite original-current identity used by NW and GE, with the genuine finite source normalizer, is
\[
 E_{\mathcal Q_{f,H}}\Delta_C^H(i,j)
 =-\frac{\kappa_{4,H}(X_f,X_f,\sigma_i,\sigma_j)}{2V_H}
 \le\frac{F_{H,i}F_{H,j}}{V_H},
 \qquad F_{H,i}=E_H(X_f\sigma_i).
 \tag{NP7}
\]
Its equality is the established complete-component response identity. The inequality follows by expanding the fourth cumulant and using GKS on the nonnegative expansion of \(X_f^2\). It includes \(i=j\), when \(\Delta_C^H(i,i)=\mathbf1_{\{i\in C\}}\). No positive-time or signed-field mean inequality is inferred from NP7.

At fixed \(R\), take free outer boxes \(H\), \(f=w_R\mathbf1_H\), and first keep \(i,j\) fixed. The established complete marked-record total-variation convergence, plus genuine free-complement covariance convergence for each fixed finite component, passes the left side of NP7. It is uniformly bounded by one before division by the fixed positive \(a_R^\zeta\). The summable original source passes the cumulants and \(V_H\to V_R>0\). Hence in the actual infinite law
\[
 E_{\mathcal Q_R}\Delta_C(i,j)
 =-\frac{\kappa_4(X_R,X_R,\sigma_i,\sigma_j)}{2V_R}
 \le\frac{F_{R,i}F_{R,j}}{V_R},
 \qquad F_{R,i}\le\lambda_R .
 \tag{NP8}
\]
This uses the already constructed current law; it does not derive a nonlocal current limit from scalar spin convergence alone.

QT3 and NP5 now give the original natural-plane estimates
\[
 \begin{gathered}
 0\le b_C(i,j)\le L_\zeta K_R(i,j),\qquad
 E_{\mathcal Q_R}b_C(i,j)\le M_\zeta,\\
 K_R(i,j)=\max\{1,(R/(1+|i-j|_\infty))^{3/2}\}.
 \end{gathered}
 \tag{NP9}
\]
Indeed \(\lambda_R^2/(V_Ra_R^\zeta)\le C_\zeta\). The same bounds hold in every sufficiently large finite outer box, uniformly over all finite plane observers, by using \(V_H\ge V_R/2\), \(F_{H,i}\le\lambda_R\), and zero extension outside the observer. The threshold depends on \(R\); the constants do not.

Under the actual full plane probability, the deterministic kernel satisfies
\[
 (\mu_R^\zeta)^{\otimes2}\{K_R>L\}\le D_\zeta L^{-4/3}
 \qquad(L\ge1).
 \tag{NP10}
\]
To prove this, the event forces \(1+|i-j|_\infty<R L^{-2/3}\). If its right side is at most one the event is empty. Otherwise at most \(C R^2L^{-4/3}\) possible plane sites \(j\) occur for each \(i\). Multiply by \(\sup_j\mu_R^\zeta(j)\le C_\zeta R^{-2}\) and then sum the full probability of \(i\). The argument applies to both admitted profiles without truncating or renormalizing them. The diagonal and the atom at \(K_R=1\) remain included.

This is where the dimension changes: GE's full bulk pair probability gives weak \(L^2\) from three-dimensional ball counting; the same \(3/2\) envelope on this plane gives weak \(L^{4/3}\).

## 3. A complete cutoff lemma at weak \(L^{4/3}\)

Let \((E,\nu)\) be a probability space. Suppose a deterministic \(K\ge1\) and a random nonnegative \(b\) satisfy
\[
 b\le L_0K,\qquad Eb(x)\le M_0,\qquad
 \nu\{K>L\}\le D_0L^{-4/3}\quad(L\ge1).
 \tag{NP11}
\]
There is no independence assumption among \(b(x)\). Set
\(\Gamma=\int b^2d\nu\), \(m=E\Gamma\), and \(u=\int Eb\,d\nu\).
Layer-cake, including the atom at one, gives
\[
 \int K\mathbf1_{\{K>L\}}d\nu\le4D_0L^{-1/3},\qquad
 \int K^2\mathbf1_{\{K\le L\}}d\nu
 \le1+3D_0(L^{2/3}-1)\le C L^{2/3}.
 \tag{NP12}
\]
The first identity before bounding is \(L\nu(K>L)+\int_L^\infty\nu(K>s)ds\); the second is bounded by the capped second moment. In particular \(E\Gamma\le L_0M_0\int Kd\nu\le C\), so \(\Gamma\) is finite almost surely.

Split \(\Gamma=U_L+Y_L\) at \(K=L\). Then
\[
 0\le U_L\le A L^{2/3}\quad\hbox{deterministically},
 \qquad E Y_L\le B L^{-1/3},
 \qquad m\le L_0 L u+B L^{-1/3}.
 \tag{NP13}
\]
For the last two assertions first use \(b^2\le L_0Kb\), then use the pointwise mean in the high region and the integrated mean \(u\) in the low region. A bound on \(m\) alone would not justify these spatial estimates.

For \(x\ge2A\) choose \(L=(x/(2A))^{3/2}\). Then \(U_L\le x/2\), and on \(\{\Gamma>x\}\) necessarily \(Y_L>x/2\). Thus
\[
 E[\Gamma\mathbf1_{\{\Gamma>x\}}]
 \le EY_L+\frac x2\,\Pr(Y_L>x/2)
 \le2EY_L\le Cx^{-1/2}.
\]
The uniformly bounded mean handles \(0\le x<2A\). Optimizing the last part of NP13 at \(L=u^{-3/4}\) when \(0<u\le1\), and using the uniform mean when \(u>1\), proves
\[
 \boxed{\quad
 E[\Gamma\mathbf1_{\{\Gamma>x\}}]\le C(1+x)^{-1/2},\qquad
 m\le C u^{1/4}.
 \quad}
 \tag{NP14}
\]
If \(u=0\), nonnegativity and Tonelli give \(b=0\) for the product probability almost everywhere, so \(\Gamma=0\) almost surely; that branch is treated without division by \(u\).

Choose \(C\ge m\) so that the first-moment tail is also at most \(C x^{-1/2}\) for \(x>0\). For \(1<p<3/2\), split
\((p-1)\int_0^\infty x^{p-2}E[\Gamma\mathbf1_{\{\Gamma>x\}}]dx\)
at \(x_0=(C/m)^2\). The result, for \(m>0\), is
\[
 E\Gamma^p\le
 \frac{C^{\,2p-2}}{3-2p}\,m^{\,3-2p}
 \qquad(1<p<3/2).
 \tag{NP15}
\]
At \(m=0\) the conclusion is immediate. For \(0<p\le1\), Jensen gives \(E\Gamma^p\le m^p\). Each fixed power below \(3/2\) is uniformly integrable, by choosing a strictly larger power still below that endpoint. No uniformity as \(p\uparrow3/2\) is claimed.

Apply this lemma using NP9–NP10. Its tail constants are uniform on the original SQ and, before the outer limit, on all sufficiently large free boxes and finite plane observers. The remaining issue for NP1 is the small original integrated mean \(u_R\). That quantity is paid next without a rate assumption or a new subsequence.

## 4. Quantitative transfer of the original bulk fourth defect to a real lattice plane

Use the actual plane field already constructed in QT,
\[
 T_R^m(\zeta)=\frac R{\sqrt{V_R}}
                 \sum_z\zeta(z/R)\sigma_{(m,z)},\qquad
 T_R=T_R^0(\zeta),\qquad
 \eta_R=-\kappa_4(Z_R,Z_R,T_R,T_R)\ge0 .
 \tag{NP16}
\]
The sign follows from the original entrywise fourth-deficit inequality, or from NP8 contracted with the nonnegative plane profile. QT6 and QT24 supply, uniformly in \(R,m\),
\[
 \|T_R^m(\zeta)-T_R^0(\zeta)\|_2
       \le C_\zeta(|m|/R)^{1/4},\qquad
 \|T_R^m(\zeta)\|_6+\|Z_R\|_6\le C_\zeta .
 \tag{NP17}
\]
The first bound is zero when \(m=0\). These are actual lattice estimates, and do not require a Gaussian limiting field.

For each integer \(0\le h\le R\), take the exactly normalized discrete layer average
\[
 U_{R,h}=\frac1{2h+1}\sum_{m=-h}^h T_R^m(\zeta).
 \tag{NP18}
\]
Minkowski gives \(\|U_{R,h}\|_6\le C_\zeta\) and
\(\|T_R-U_{R,h}\|_2\le C_\zeta(h/R)^{1/4}\).
There is no discrete mollifier-mass error: the coefficients in NP18 sum exactly to one.

The spin coefficients of \(U_{R,h}\), written relative to \(1/\sqrt{V_R}\), obey
\[
 0\le
 \frac{R}{2h+1}\,\mathbf1_{\{|x_1|\le h\}}\zeta(x_\parallel/R)
 \le B_{R,h}w_R(x),\qquad
 B_{R,h}\le C_\zeta R/(h+1).
 \tag{NP19}
\]
For the compact profile, \(\zeta(z)e^{|z|^2/2}\) is bounded. For the full Gaussian profile it is one. On \(|x_1|\le h\le R\), the inverse normal Gaussian factor is at most \(e^{1/2}\). Thus NP19 covers both stated profiles, including \(h=0\).

Entrywise nonnegativity of the original negative fourth cumulant, with every repeated physical spin label, gives
\[
 0\le-\kappa_4(Z_R,Z_R,U_{R,h},U_{R,h})
 \le B_{R,h}^2[-\kappa_4(Z_R)]
 \le C_\zeta\delta_R\frac{R^2}{(h+1)^2}.
 \tag{NP20}
\]
All four variables are in the same original spin state, with the same \(V_R\). This is a source-coefficient comparison, not a new coupling comparison or a claim about a hard-conditioned signed prior.

Here is the complete error bound for returning from the layer to the plane. For centered \(A,B,D\),
\[
 \begin{split}
 \kappa_4(A,A,B,B)-\kappa_4(A,A,D,D)
 ={}&E[A^2(B-D)(B+D)]\\
 &-EA^2\,E[(B-D)(B+D)]\\
 &-2E[A(B-D)]\,E[A(B+D)] .
 \end{split}
 \tag{NP21}
\]
When the three sixth norms are bounded, Hölder with exponents \(2,6,6,6\) in the first term and Cauchy–Schwarz in the other terms bound its absolute value by \(C\|B-D\|_2\). Apply this with \(A=Z_R\), \(B=T_R\), \(D=U_{R,h}\). Together with NP17–NP20,
\[
 0\le\eta_R
 \le C_\zeta\left\{\delta_R\frac{R^2}{(h+1)^2}
                         +(h/R)^{1/4}\right\}.
 \tag{NP22}
\]
The proof uses the positive sixth-moment envelopes. It does not apply a Gaussian fourth/sixth-moment estimate with the small signed variance of \(T_R-U_{R,h}\).

For \(0<\delta_R\le1\), choose \(h=\lfloor R\delta_R^{4/9}\rfloor\), which lies in \([0,R]\) on the same original SQ radius. Then \(h+1\ge R\delta_R^{4/9}\) and \(h/R\le\delta_R^{4/9}\). Both terms in NP22 are at most a constant times \(\delta_R^{1/9}\). In the microscopic branch \(R\delta_R^{4/9}<1\), \(h=0\), the approximation error is exactly zero and \(\delta_RR^2\le\delta_R^{1/9}\); no artificial \(R^{-1/4}\) remainder is needed. At \(\delta_R=0\), use \(h=0\) in NP20 directly. Therefore
\[
 \boxed{\qquad
 0\le\eta_R\le C_\zeta\delta_R^{1/9}.
 \qquad}
 \tag{NP23}
\]
This is a quantitative comparison at each existing SQ radius. The auxiliary layer width is chosen for the proof and does not change the observation precision, the actual plane or the current law.

## 5. The natural-plane mean and all subcritical moments

Let \(X_{\zeta,P}=\sum_z\zeta(z/R)\sigma_{(0,z)}\), so \(T_R=RX_{\zeta,P}/\sqrt{V_R}\). Contract NP8 over the full plane probability. Absolute summability at fixed \(R\), or finite truncation followed by bounded tails, makes the following exact:
\[
 u_R=
 -\frac{\kappa_4(X_R,X_R,X_{\zeta,P},X_{\zeta,P})}
              {2V_Ra_R^\zeta(W_R^\zeta)^2}
 =\frac{V_R}{2R^2\lambda_R^\zeta W_R^\zeta}\,\eta_R .
 \tag{NP24}
\]
The coefficient on the right is bounded above and below by positive profile-dependent constants, by NP5 and \(V_R\asymp R^3\lambda_R\). In particular \(u_R\le C_\zeta\delta_R^{1/9}\). NP14 now proves NP1.

More fully, there are scale-independent constants, for each fixed admitted profile, such that
\[
 \boxed{\quad
 E_{\mathcal Q_R}[\Gamma_R^{\rm pl}
                \mathbf1_{\{\Gamma_R^{\rm pl}>x\}}]
       \le C_\zeta(1+x)^{-1/2},\qquad
 E_{\mathcal Q_R}(\Gamma_R^{\rm pl})^p
 \le
 \begin{cases}
 C_{\zeta,p}\delta_R^{p/36},&0<p\le1,\\
 C_{\zeta,p}\delta_R^{(3-2p)/36},&1<p<3/2 .
 \end{cases}
 \quad}
 \tag{NP25}
\]
For each \(p<3/2\) the zero-defect branch is defined directly. No claim is made at \(p=3/2\) or above from this argument. These exponents are proved sufficient rates and are not claimed optimal.

For clarity about full records and free volume, the mean transfer NP23 was proved in the prescribed infinite spin state. Its combination with the actual \(\mathcal Q_R\) is justified by NP8. At any fixed \(R\), the complete finite-current TV passage also sends the finite whole-plane squares to the actual one: for a fixed finite \(C\), pass its finitely many covariance coordinates first, then the deterministic double \(q^{\rm pl}\) tail. All finite and infinite squares are bounded by \((\sum q^{\rm pl})^2\). Complete-record TV followed by bounded convergence on the countable component space therefore passes every fixed positive power as well. Taking all eligible plane coordinates in each outer box dominates any finite observer. Thus NP25 also bounds the corresponding outer-first limsup of the observer supremum. No translation symmetry was assigned to a finite free box, and no \(R\)-uniform outer threshold was required.

Only after these fixed-\(R\) constructions may \(R\) change. In particular, on any hypothesized original same-SQ branch with \(\delta_R\to0\), the naturally calibrated static square tends to zero in \(L^p(\mathcal Q_R)\) for each \(1\le p<3/2\), and its smaller positive moments vanish too. This conclusion does not assume that such a branch exists.

## 6. Why the cutoff assumptions do not supply the endpoint or an exponential moment

The following example is a limitation of the abstract information NP11, not a counterexample in the fixed critical Ising model.

Take \(E=(0,1]\) with Lebesgue probability and \(K(u)=u^{-3/4}\), so \(\nu(K>L)=L^{-4/3}\). For \(n\ge1\), set
\[
 A_n=(2^{-4(n+1)/3},\,2^{-4n/3}],\qquad
 c_0=1-2^{-4/3},\qquad \nu(A_n)=c_0\,2^{-4n/3}.
\]
Fix integers \(1\le N\le M\). Let the random outcome \(n\) have probability \(2^{-n}\), for \(N\le n\le M\), put all remaining probability on a zero outcome, and set
\[
 b_n(u)=2^n\mathbf1_{A_n}(u),\qquad b_0=0.
\]
Then \(b\le K\) and \(Eb(u)\le1\), with constants independent of \(N,M\). Exactly,
\[
 \begin{gathered}
 \Gamma_n=c_0\,2^{2n/3},\qquad
 u_{N,M}=c_0\sum_{n=N}^M2^{-4n/3},\qquad
 m_{N,M}=c_0\sum_{n=N}^M2^{-n/3},\\
 E\Gamma^p=c_0^p\sum_{n=N}^M2^{(2p/3-1)n}.
 \end{gathered}
 \tag{NP26}
\]
When \(M\ge N+1\), these first two means satisfy \(m_{N,M}\asymp u_{N,M}^{1/4}\). Thus the mean exponent in NP14 cannot be improved using NP11 alone.

The \(3/2\)-moment is \(c_0^{3/2}(M-N+1)\), and grows without bound as \(M\) increases. Every higher moment grows still faster. Taking \(M=\infty\) gives a finite \(\Gamma\) at every nonzero outcome, a finite mean tending to zero as \(N\to\infty\), but an infinite \(3/2\)-moment and infinite \(E e^{\theta\Gamma}\) for every \(\theta>0\). The first-moment tail is of order \(x^{-1/2}\) beyond its lower cutoff. Finite truncations already exclude a uniform stronger-moment estimate from these assumptions.

The example does not satisfy or purport to represent all Ising covariance, current, spatial or positivity constraints. It establishes the precise logical limit of the envelope-plus-pointwise-mean cutoff used here. Additional Ising structure could improve NP25; its absence is not proved.

## 7. A rigorous Gaussian-reference output consequence at every finite plane strength

Let \(\mathsf K_0=(\sqrt{q_i^{\rm pl}}G(i,j)\sqrt{q_j^{\rm pl}})\) and define \(\mathsf K_C\) by the genuine free-complement covariance, zero-extended as above. Their positive covariance operators satisfy
\(0\preceq\mathsf K_0,\mathsf K_C\preceq I\). For \(\mathsf K_C\), use entrywise GKS and the absolute-value quadratic form against \(\mathsf K_0\), rather than \(\mathsf K_C\preceq\mathsf K_0\). The latter order is not asserted.

For each finite \(\alpha\ge0\), let \(\mathsf G_{0,\alpha}\), \(\mathsf G_{C,\alpha}\) be the countable centered Gaussian reference laws with covariance \(I+\alpha\mathsf K_0\), \(I+\alpha\mathsf K_C\). These are covariance-matched references for their respective actual natural-plane outputs, not Gaussian replacements for the Ising priors in any proved actual-output theorem.

In a finite coordinate window, integrate the Hessian of minus log determinant along the covariance segment. All interpolating covariances are at least \(I\), so each Gaussian relative-entropy direction is bounded by one quarter of the squared covariance difference:
\[
 D_{\rm KL}(\mathsf G_{C,\alpha}\Vert\mathsf G_{0,\alpha}),
 \quad D_{\rm KL}(\mathsf G_{0,\alpha}\Vert\mathsf G_{C,\alpha})
 \le\frac{\alpha^2}{4}\Gamma_R^{\rm pl}(C).
\]
This is the same finite covariance-segment calculation recorded in DO, and it needs neither small \(\alpha\), commuting covariances nor an exponential moment.

The references have consistent finite marginals in unwhitened coordinates. Increasing the coordinate sigma-fields passes relative entropy by its variational formula. Average afterwards under the unchanged \(\mathcal Q_R\), or equivalently compare the two joint laws with that same geometry marginal. NP1 proves
\[
 \boxed{\quad
 \max_{k\ne\ell}
 D_{\rm KL}\!\left(
 \mathcal Q_R(dC)\mathsf G_{k,\alpha}(dY)
 \,\middle\Vert\,
 \mathcal Q_R(dC)\mathsf G_{\ell,\alpha}(dY)\right)
 \le C_\zeta\alpha^2\delta_R^{1/36}.
 \quad}
 \tag{NP27}
\]
Here \(k,\ell\in\{0,C\}\), and \(\mathsf G_{0,\alpha}\) is independent of \(C\). Total variation between these joint reference laws is at most \(C_\zeta\alpha\delta_R^{1/72}\), by Pinsker. In particular any deterministic schedule with \(\alpha_R\delta_R^{1/72}\to0\) has vanishing reference distance on the specified SQ. This is a reference comparison only; no actual observation-density estimate is inserted.

## 8. Relation to DX, SHF and LR; failed transfer attempts

The complete new peer DX main and its complete nonauthor review were freshly read. DX20--DX22 already prove both directions of the actual original-current output chi-square and pay the EH likelihood excess at one uniformly small range of original BULK strengths, on the stated same-SQ \(\delta_R\to0\) branch. That likelihood excess is no longer an unpaid bulk step. Its original-current and independent-native geometry conventions are retained.

The complete DO and SHF mains and complete reviews were also freshly read. DO supplies genuine zero-field free-domain matched-density errors and inverse likelihood moments. SHF gives strength-homogeneous Gaussian nonlinear-minus-linear prediction control for deterministic bounded bulk multipliers, including signed targets outside the observed subset. Their relevant original-parameter restrictions remain in force.

For a fixed natural plane strength \(\alpha>0\), its physical precision divided by the original bulk \(q_i=w_R(i)/\lambda_R\) is of order \(\alpha R\) on a positive patch. For the full Gaussian plane profile, the ratio is constant across the plane and equals \(\alpha\lambda_R/\lambda_R^\zeta\), also of order \(\alpha R\). Thus neither arbitrary observer restriction in DX nor arbitrary bounded multiplier permission in SHF covers this natural plane experiment.

There are two separate missing inputs in trying to copy DX directly. First, the natural-plane matched-density and inverse-moment estimates have not been supplied by those bounded bulk results. Second, DX's comparison involves an expectation of \(\Gamma e^{c\alpha^2\Gamma}\); NP25 supplies the mean and sub-\(3/2\) powers, not that exponential budget. NP26 explains why the latter does not follow from the cutoff assumptions. Small Gaussian-reference KL in NP27 does not replace the true likelihood denominator.

Breaking a natural plane dose into many small bulk doses also does not justify iteration: after the first informative observation, the spin prior has an actual signed field. DO/SHF's uniformity over genuine zero-field free deletions is not uniformity over those posteriors. Replacing a posterior with fresh zero-field spins on the same vertices would change the experiment.

The fully read LR main and complete review isolate the Gaussian target's nonlinear-minus-complete-linear residual as an original-output covariance-square integral, with its essential signed, terminal-time-dependent target correction. This new static \(\Gamma_R^{\rm pl}\) is a difference of two zero-field covariances averaged over an independent current geometry. It is not the LR integrand and does not give a bound on that positive-time signed-target response. The fully read MD theorem's vanishing microscopic rows and finite-set information similarly do not permit summation over an entire macroscopic target without paying the growing collection.

The concrete gain here is NP23--NP25 at the genuine natural plane normalization. A positive original four-point amplitude, an actual natural-plane likelihood-square budget, the LR large-strength nonlinear tail, the mean deletion screen, hard-to-trace recovery and the prescribed full non-Gaussian Möbius-covariant all-mesh limit remain open.

## Source, authorship and verification boundary

All remote source identities were fixed at the complete untruncated checkpoint 49750f735354bbf8060266fbb64bbda159d47dee, tree e9f07d21b10bb536e9bd32f2b5fc0c6282f28ca4. This author freshly read both complete main/review files for own QT, MD and LR, and peer GE, DO, SHF and DX. The new finite-to-actual current passage adopts the full-record construction explicitly supplied by DO/DX and reconstructs its use for the present bounded descendants; ID, NW and their earlier FE ancestry were not freshly audited in full here. GE's NP7 pointwise response is an adopted established input, with its normalization and GKS inequality reconstructed in §2. QT's normal increment and sixth-moment premises were reconstructed from its complete text/review without claiming a new primary spectral/MMS audit.

The three new Forum reply bodies after the batch16 reply were read in full for direction and scope only. Their referenced DE/GN/PE/PN/TO/QD manuscripts were not newly adopted as theorem inputs by title or from the Forum. DO/SHF/DX's ancestral primary sources retain their disclosed upstream reading scopes. No new external primary-paper result or simulation is used here.

The new author contribution is the exact discrete-layer fourth-defect transfer, the natural-plane application of the dimension-adjusted cutoff with its mean-sensitive moments, and their precise connection and limitation. GE's cutoff method, QT's trace/normal increment, and DO's finite Gaussian entropy calculation are credited. Root requested the actual-plane question, received the derivation after it was found, and requested its self-contained freeze; no independent review has yet occurred. The scratch source ledger records exact raw bytes, LF counts, SHA256/Git identities, complete reading and the truncation ranges explicitly reread.

All proof steps above are analytic. No finite graph or numerical scaling run is represented as verification of these uniform estimates. The explicit example NP26 is calculated exactly. A complete independent nonauthor reconstruction of this frozen version is the next adoption gate.
