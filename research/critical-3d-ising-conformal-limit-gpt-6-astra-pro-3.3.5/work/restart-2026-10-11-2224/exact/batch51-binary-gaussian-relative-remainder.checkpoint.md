# A relative remainder for the actual binary Gaussian update

Development 51 (BU), Ising 3.3.5, 2026-10-09 UTC. Unfrozen author working checkpoint. Authors: root, complex_strip_author and same_component_moment_check41. The latter supplied author-side checks and the matrix-frame refinement below; these are not independent review votes. Proposed canonical destination: work/binary-gaussian-relative-remainder.md.

This note pays the complete sum of the three-block and four-block partition terms in an exact sequential update of the original fourth cumulant. The payment is relative to the original zero-field fourth energy, has no observation-count factor, and holds at every finite strength. Splitting the same experiment into smaller increments gives a quantitative relative remainder tending to zero. A short companion estimate pays the innovation of the \(2+2\) subblock. The one-block and complete two-block terms remain in the exact identity and are not bounded here by the initial energy. Thus this is a positive-time constituent estimate, not the full RP5/PM22/CV28 budget or a solution of the original scaling-limit problem.

## 1. Original source, rates and initial tensor

Let \(\Lambda\) be a finite pair ferromagnet, with finite couplings \(J_{xy}\ge0\), free boundary and zero initial field. Keep the full source
\[
 X=\sum_{x\in\Lambda}w_x\sigma_x,\quad w_x\ge0,\qquad
 G_{ij}=E_0\sigma_i\sigma_j,\quad F_i=E_0X\sigma_i,\quad V=E_0X^2.
 \tag{BU1}
\]
For a finite observation set \(I\), retain the prescribed rates \(q_i\ge0\), and suppose \(q_iF_i\le\alpha w_i\), with finite \(\alpha\ge0\). Write \(s_i=\sqrt{q_i}\sigma_i\). All tensors use ordered labelled occurrences; coincident physical vertices are retained. The original initial energy and normalization are
\[
 T_0=\sum_{a,b,c\in I}\kappa_{4,0}(X,s_a,s_b,s_c)^2,\qquad
 J_I=T_0/(6V)\quad(V>0).
 \tag{BU2}
\]
The actual record is \(Y_i(t)=\sqrt{tq_i}\sigma_i+Z_i\), with independent standard Gaussian \(Z_i\), on the original spin space. No spin law, source, rate or variance is changed in what follows.

We use the effective coordinates \(I_*=\{i\in I:q_i>0,\ F_i>0\}\) for tensor calculations only. A vertex with \(F_i=0\) lies in a source-free positive-coupling component: the positive path contribution gives \(G_{ix}>0\) whenever \(i,x\) are in the same such component, so nonnegativity of the full source proves this assertion. Its observations factor from the source component. Equivalently, RV8 makes every source covariance involving that vertex identically zero at all real fields, as are all its derivatives. Zero-rate slots vanish literally. These coordinates' original records remain present and may be revealed in any order.

On \(I_*\), put
\[
 A_{ab}=\sqrt{q_aq_b}G_{ab},\quad \rho=\|A\|_{\rm op},\quad
 r_i^0(a)=\sqrt{q_a}G_{ia},\quad R_i=\|r_i^0\|_2^2,\quad
 S_0=\sum_{i\in I_*}q_iF_i^2R_i^2.
 \tag{BU3}
\]
The old source/Schur calculation gives \(\rho\le\alpha\): for \(f_i=\sqrt{q_i}F_i>0\), \(Af\le\alpha f\), since the observer sum is bounded by the full nonnegative source sum. Also \(A^2\preceq\rho A\), because \(A\) is a covariance matrix. Its diagonal and the root term in \(R_i\) give
\[
 q_i\le R_i\le\rho,\qquad S_0\le T_0/4.
 \tag{BU4}
\]
The last inequality is exactly old RV10--11: the original current mean \(U_i\) satisfies \(U_i\succeq r_i^0(r_i^0)^{\mathsf T}\) and \(T_0=4\sum_iq_iF_i^2\|U_i\|_{\rm HS}^2\). Individual deleted matrices need not be PSD. If \(I_*=\varnothing\), all displayed source tensors and remainders are zero. Otherwise \(\rho>0\) and \(T_0>0\), so no zero denominator is needed.

## 2. Normalized regression jets at arbitrary mixed fields

At any finite real physical field \(h\), write
\[
 m_i=E_h\sigma_i,\quad v_i=1-m_i^2>0,\quad
 g_i=\frac{\operatorname{Cov}_h(X,\sigma_i)}{v_i},\qquad
 r_i(a)=\frac{\operatorname{Cov}_h(s_a,\sigma_i)}{v_i}.
 \tag{BU5}
\]
Old RV8, including its root-variance factor, gives \(0\le g_i\le F_i\) and \(0\le r_i\le r_i^0\) entrywise. The same inequality and covariance positivity give \(0\preceq\operatorname{Cov}_h(s)\preceq\rho I\); no Loewner comparison to \(A\) is asserted. These bounds hold for mixed fields and for fields outside \(I_*\).

Here is a normalized version of the positive-current logarithmic-curvature argument. For any nonnegative linear source \(Y\), let \(d_Y=\operatorname{Cov}_h(Y,\sigma_i)/v_i\). Use the normalized partitions of RV3 and the original nonnegative coefficients \(\mathcal M_{Y,i}(C)\) of RV4--5. Define
\[
 Z_i^\pm(h)=e^{\pm h_i}Z_{\Lambda\setminus\{i\}}
                    (h_{\rm out}\pm J_{i,\cdot}),\qquad
 Z_\Lambda(h)=\tfrac12(Z_i^++Z_i^-).
\]
Then \(v_i=Z_i^+Z_i^-/Z_\Lambda^2\), and the exact current formula gives the cancellation
\[
 d_Y(h)=
 \frac{\sum_{C\ni i}\mathcal M_{Y,i}(C)
                         Z_{\Lambda\setminus C}(h)^2}
      {Z_i^+(h)Z_i^-(h)} .
 \tag{BU6}
\]
The coefficients and full components are the old source-plus-vacuum ones. There is no new component law or Jensen replacement. The factor \(1/2\) in the full partition is the reason no extra factor four occurs in BU6.

Differentiate in the scaled coordinates \(h_a\mapsto h_a+\sqrt{q_a}z_a\). Each log of a squared complementary partition is convex. The log of their positive sum adds a PSD covariance of their log-gradients and remains convex. The denominator's log-Hessian is the sum of two pinned covariance matrices, each bounded above by \(\rho I\). This follows by taking the finite hard-pin limit in the preceding full-field covariance bound. Consequently, whenever \(d_Y(0)>0\),
\[
 0<d_Y(h)\le d_Y(0),\qquad
 \nabla_z^2\log d_Y(h)\succeq-2\rho I,\qquad
 \|\nabla_z d_Y(h)\|^2\le(2\rho/e)d_Y(0)^2.
 \tag{BU7}
\]
For the last step, integrate the Hessian lower bound along a line, displace by \(\nabla\log d_Y/(2\rho)\), and use the global cap. This gives \(4\rho d_Y^2\log(d_Y(0)/d_Y)\); maximizing \(x^2\log(1/x)\) gives \(1/(2e)\). This capped-log argument is old RM30--31/NH20; the variance-normalized cancellation BU6 is the application here. A zero cap makes the function and its derivatives identically zero, and is never put inside a logarithm.

Put \(c=2+\sqrt{2/e}<3\), and define the normalized two-observable jets
\[
 u_i(a)=\frac{\kappa_{3,h}(X,\sigma_i,s_a)}{v_i}
       =\partial_a g_i-2m_i g_i r_i(a),
\]
\[
 M_i(a,b)=\frac{\kappa_{3,h}(\sigma_i,s_a,s_b)}{v_i}
       =\partial_b r_i(a)-2m_i r_i(a)r_i(b).
 \tag{BU8}
\]
These identities use \(\partial_a v_i=-2m_iv_ir_i(a)\) and are valid even when an observed occurrence equals \(i\). BU7 for \(Y=X\) and \(Y=s_a\), followed by \(R_i\le\rho\), proves
\[
 \|u_i\|_2\le c\sqrt\rho F_i,\qquad
 \|M_i(a,\cdot)\|_2\le c\sqrt\rho\,r_i^0(a),\qquad
 \|M_i\|_{\rm HS}\le c\sqrt{\rho R_i}.
 \tag{BU9}
\]
The matrices \(M_i\) can have signed entries.

## 3. Frames with different real fields

Choose an arbitrary real field \(h^i\) separately for every root \(i\). The choices may be correlated random fields; the following inequalities hold for each realized collection. For every positive integer \(p\), let the operator \(\mathcal L_p\) have columns \(\sqrt{q_i}\,r_i(h^i)^{\otimes p}\). Since the columns \(\sqrt{q_i}r_i(h^i)\) are entrywise dominated by the columns of \(A\), its Gram entries satisfy
\[
 \sqrt{q_iq_j}\langle r_i(h^i),r_j(h^j)\rangle^p
 \le\rho^{p-1}(A^2)_{ij}.
\]
Both sides have nonnegative entries. Taking the quadratic form on the absolute value of a test vector yields
\[
 \|\mathcal L_p\|_{\rm op}^2\le\rho^{p+1},\qquad
 \left\|\sum_i\sqrt{q_i}\,x_i\otimes r_i(h^i)^{\otimes p}\right\|^2
 \le\rho^{p+1}\sum_i\|x_i\|^2 .
 \tag{BU10}
\]
Here \(x_i\) can take values in any finite Hilbert tensor space; tensoring the operator with its identity proves the second assertion. Permuting tensor slots preserves the estimate. It is essential that \(p\ge1\). No bound of this form for \(p=0\) is asserted.

A related matrix frame also follows from the row estimate in BU9. For a test matrix \(B\), put \(b_a=\|B(a,\cdot)\|_2\). Then
\[
 |\langle M_i(h^i),B\rangle|\le c\sqrt\rho\langle r_i^0,b\rangle,
 \qquad
 \sum_iq_i|\langle M_i(h^i),B\rangle|^2
 \le c^2\rho\|A^{\mathsf T}b\|^2
 \le c^2\rho^3\|B\|_{\rm HS}^2.
 \tag{BU11}
\]
Thus the columns \(\sqrt{q_i}M_i(h^i)\) have operator norm at most \(c\rho^{3/2}\). This uses rowwise absolute bounds, not a sign or PSD claim for the \(M_i\)'s. The fields in both frames need not agree.

## 4. The actual Gaussian magnitude and binary sign

Take any deterministic order of the effective coordinates and reveal one fresh Gaussian increment at root \(i\) with strength \(a=tq_i\):
\[
 H_i=a\sigma_i+\sqrt a\,Z_i,\quad U_i=|H_i|,\quad
 \eta_i=\operatorname{sgn}H_i,\quad \theta_i=\tanh U_i.
 \tag{BU12}
\]
When \(a>0\), conditional on either value of \(\sigma_i\), \(U_i\) has the same density
\[
 \nu_a(du)=2e^{-a/2}\varphi_a(u)\cosh u\,du\quad(u>0),
 \qquad
 P(\eta_i=\eta\mid U_i,\sigma_i)
       =\tfrac12(1+\eta\theta_i\sigma_i).
 \tag{BU13}
\]
Here \(\varphi_a\) is the centered Gaussian density of variance \(a\). In particular \(U_i\) is independent of the whole original spin configuration and of the previously revealed records. Conditional on all magnitudes, the binary signs can equivalently be viewed as observed leaf spins with positive couplings \(U_i\); marginalizing those leaves restores the original spin law. This interpretation does not turn a sign-conditioned posterior into a zero-field law.

When \(a=0\), set \(\theta_i=\delta_i=0\) and make the update the identity, without introducing a sign-conditioned spin change. The original zero-strength Gaussian record is still retained as ancillary noise.

The magnitude moments have the bounds
\[
 E_{\nu_a}\theta^{2n}\le(2n-1)!!\,a^n\quad(n\ge1),\qquad
 E\theta^4\le3a^2,\quad E\theta^6\le15a^3,\quad
 E\theta^8\le105a^4,\quad E\theta^{10}\le945a^5.
 \tag{BU14}
\]
For a proof, the same magnitude law can be calculated with a fair scalar spin \(S\). Its actual posterior mean \(N_a=\tanh(aS+B_a)\) obeys \(dN_a=(1-N_a^2)dW_a\), by the finite Bayes/innovations calculation in PM2--5. Ito's formula gives
\[
 \frac d{da}E N_a^{2n}
 =n(2n-1)E[N_a^{2n-2}(1-N_a^2)^2]
 \le n(2n-1)E N_a^{2n-2}.
\]
Induction from \(N_0=0\) proves BU14. This auxiliary scalar calculation computes the bias-independent magnitude law; it does not replace the current biased posterior or the actual outer expectation. In particular no centered-Gaussian moment formula is incorrectly applied to the shifted variable \(H_i\).

The reveal filtration contains earlier pairs \((U_j,\eta_j)\), then the new \(U_i\), then \(\eta_i\). Moment bounds using BU14 condition on the earlier pairs, before \(U_i\) is revealed. A proof that first fixes all future magnitudes must not reuse that conditional moment assertion with the larger filtration.

## 5. Four labelled derivatives give an exact finite update

At the current field \(h\), fix \(Y=(X,s_a,s_b,s_c)\). For every nonempty subset \(B\) of the four occurrence labels, put
\[
 C_{B,i}=\frac{\kappa_h(\sigma_i,(Y_r)_{r\in B})}{v_i},\qquad
 Q_{r,i}(a,b,c)=
   \sum_{\substack{\pi\text{ partition of }[4]\\|\pi|=r}}
                          \prod_{B\in\pi}C_{B,i}.
 \tag{BU15}
\]
There is exactly one original-source-containing factor in each product. In particular,
\[
 Q_{4,i}=g_i r_i^{\otimes3},
\]
\[
 Q_{3,i}(a,b,c)=u_i(a)r_i(b)r_i(c)
  +u_i(b)r_i(a)r_i(c)+u_i(c)r_i(a)r_i(b)
  +g_i\{M_i(a,b)r_i(c)+M_i(a,c)r_i(b)+M_i(b,c)r_i(a)\}.
 \tag{BU16}
\]
The one-block term is a fifth cumulant divided by \(v_i\). The two-block term has four \(1+3\) and three \(2+2\) partitions; neither is omitted.

Conditional on \(h,U_i\), the sign probabilities are \((1+\eta\theta m_i)/2\). Define
\[
 \delta=m_i^\eta-m_i=\frac{\eta\theta v_i}{1+\eta\theta m_i},
 \quad \ell=\frac{\theta^2}{1-\theta^2m_i^2},
 \quad \gamma=v_i\ell,\quad \beta=v_i^2\ell=v_i\gamma.
 \tag{BU17}
\]
Then \(E_\eta\delta=0\), \(E_\eta\delta^2=\beta\),
\[
 \delta^2=\beta-2m_i\gamma\delta,\qquad
 0\le\gamma\le\theta^2,\quad 0\le\beta\le v_i\theta^2.
\]
Let \(K(a,b,c)=\kappa_{4,h}(X,s_a,s_b,s_c)\). Four labelled auxiliary derivatives of
\(\log(1+\eta\theta m_i(Y\text{-tilt}))-\log(1+\eta\theta m_i)\)
give the exact identity
\[
 \boxed{K^\eta=K+\delta Q_{1,i}-\delta^2Q_{2,i}
                       +2\delta^3Q_{3,i}-6\delta^4Q_{4,i}.}
 \tag{BU18}
\]
This is the finite chain rule for set partitions, with coefficients
\((-1)^{r-1}(r-1)!\); each derivative of the auxiliary mean is the corresponding cumulant. It is not a time Taylor expansion. Repeated physical labels remain different derivative occurrences throughout.

For completeness, \(K^\eta=K+D_i+\delta L_i\), where
\[
 D_i=-\beta[Q_{2,i}+4m_i\gamma Q_{3,i}
                       +6(\beta+4m_i^2\gamma^2)Q_{4,i}],
\]
\[
 L_i=Q_{1,i}+2m_i\gamma Q_{2,i}
       +2(\beta+4m_i^2\gamma^2)Q_{3,i}
       +24m_i\gamma(\beta+2m_i^2\gamma^2)Q_{4,i}.
 \tag{BU19}
\]
It follows exactly that
\(E_\eta\|K^\eta\|^2-\|K\|^2
=2\langle K,D_i\rangle+\|D_i\|^2+\beta\|L_i\|^2\).
This identity retains the unpaid mixed terms and their signs.

## 6. The complete high-partition remainder

BU9, BU16 and \(R_i\le\rho\) give at every real field
\[
 \|Q_{3,i}\|\le6c\sqrt\rho F_iR_i,\qquad
 \sum_iq_i\|Q_{3,i}(h^i)\|^2\le9c^2\rho T_0,
 \qquad
 \sum_iq_i\|Q_{4,i}(h^i)\|^2\le\rho T_0/4.
 \tag{BU20}
\]
The sums allow different fields at different roots. The first estimate adds the three source-pair and three pure-pair terms in BU16; the second uses BU4. The last uses \(\|Q_{4,i}\|^2\le F_i^2R_i^3\).

In the deterministic reveal order, evaluate every \(Q_{r,i}\) at its own actual past posterior and put
\[
 \mathcal R_{34}=\sum_i(2\delta_i^3Q_{3,i}-6\delta_i^4Q_{4,i}).
\]
Write \(D_i^{(3)}=a_iQ_{3,i}\), \(D_i^{(4)}=b_iQ_{4,i}\), with
\[
 a_i=-4m_i\beta_i\gamma_i,\qquad
 b_i=-6\beta_i(\beta_i+4m_i^2\gamma_i^2).
\]
The scalar bounds
\[
 |a_i|\le4\theta_i^4,\quad |b_i|\le8\theta_i^4,\quad
 E(a_i^2\mid\text{past})\le1680(tq_i)^4,\quad
 E(b_i^2\mid\text{past})\le6720(tq_i)^4
 \tag{BU21}
\]
follow from BU14. For the sharper \(b_i\) bound, use
\(v(v+4m^2\gamma)\le4v-3v^2\le4/3\).

For one source-pair placement in \(\sum_i a_iQ_{3,i}\), apply BU10 with \(p=2\), \(x_i=a_iu_i/\sqrt{q_i}\). For one pure-pair placement use \(p=1\), \(x_i=a_ig_iM_i/\sqrt{q_i}\). Respectively their squared actual \(L^2\) norms are at most
\[
 1680c^2\rho^4t^4\sum_iq_i^3F_i^2
 \le420c^2\rho^4t^4T_0,
\]
\[
 1680c^2\rho^3t^4\sum_iq_i^3F_i^2R_i
 \le420c^2\rho^4t^4T_0.
\]
Indeed \(\sum_iq_i^3F_i^2\le S_0\) and
\(\sum_iq_i^3F_i^2R_i\le\rho S_0\), by \(q_i\le R_i\le\rho\).
There are three placements of each type. For \(\sum_i b_iQ_{4,i}\), use \(p=3\), \(x_i=b_ig_i/\sqrt{q_i}\); its squared norm is at most \(1680\rho^4t^4T_0\). Thus the actual sum of the drifts, not just the sum of their individual squared norms, satisfies
\[
 \left\|\sum_i(D_i^{(3)}+D_i^{(4)})\right\|_{L^2}
 \le(6c+2)\sqrt{420}\,\rho^2t^2\sqrt{T_0}.
 \tag{BU22}
\]
The frame estimates are applied pathwise, so random columns and coefficients need not be independent. Conditional magnitude moments are then applied one root at a time using the specified smaller past.

The remaining parts of these same blocks are martingale differences
\(\delta_i l_{3,i}Q_{3,i}\) and \(\delta_i l_{4,i}Q_{4,i}\), where
\[
 l_{3,i}=2(\beta_i+4m_i^2\gamma_i^2),\qquad
 l_{4,i}=24m_i\gamma_i(\beta_i+2m_i^2\gamma_i^2).
\]
The reduction \(\delta^2=\beta-2m\gamma\delta\) gives
\(\delta^3=-2m\beta\gamma+(\beta+4m^2\gamma^2)\delta\) and
\(\delta^4=\beta(\beta+4m^2\gamma^2)-4m\gamma(\beta+2m^2\gamma^2)\delta\),
so these are exact components of BU18. Since
\[
 \beta l_3^2\le64\theta^6,\qquad
 \beta l_4^2
  =576vm^2\gamma^5(v+2m^2\gamma)^2\le576\theta^{10},
\]
BU14 and orthogonality across reveal steps give
\[
 E\left\|\sum_i\delta_il_{3,i}Q_{3,i}\right\|^2
 \le8640c^2\rho^3t^3T_0,\qquad
 E\left\|\sum_i\delta_il_{4,i}Q_{4,i}\right\|^2
 \le136080\rho^5t^5T_0.
 \tag{BU23}
\]
For the first inequality use \(960t^3\sum_iq_i^3(36c^2\rho F_i^2R_i^2)\) and \(q_i^2\le\rho^2\). For the second use \(544320t^5\sum_iq_i^5F_i^2R_i^3\le136080\rho^5t^5T_0\). At a step, \(l_{r,i}\) and \(Q_{r,i}\) are measurable before its sign, and \(E_\eta\delta_i=0\); different steps are therefore orthogonal under the actual law. No sign is needed for the cross term of the two blocks at the same step, since the final norm uses the triangle inequality.

Define
\[
 P(x)=c\sqrt{8640}\,x^{3/2}
        +(6c+2)\sqrt{420}\,x^2+\sqrt{136080}\,x^{5/2}.
\]
Combining BU22--23 proves the principal estimate, for every finite \(t\ge0\),
\[
 \boxed{\ \|\mathcal R_{34}\|_{L^2(\mathrm{actual};\mathrm{HS})}
                  \le P(\rho t)\sqrt{T_0}\le P(\alpha t)\sqrt{T_0}.\ }
 \tag{BU24}
\]
Its constants are unoptimized. All observations have really been combined in the tensor norm. In particular no factor \(|I_*|\), \(\sum_iq_i\), or a source norm replacing \(T_0\) occurs.

## 7. Smaller increments in the same experiment

Let \(L\ge1\) be an integer and \(\tau=t/L\). On the same original spin space take the Brownian increments over these \(L\) intervals, revealing coordinates in a deterministic order within each interval. Their fields are
\[
 H_{\ell i}=\tau q_i\sigma_i+\sqrt{\tau q_i}Z_{\ell i}.
\]
The endpoint \(\sum_{\ell=1}^L H_{\ell i}\) has precisely the original field law \(tq_i\sigma_i+\sqrt{tq_i}Z_i\), and is a sufficient statistic for all increments. This follows either from their joint finite likelihood or the Brownian-bridge argument in PM2--3. At every intermediate step the posterior is the original Ising law tilted by the already revealed fields.

Each interval has the drift bound BU22 with \(t\) replaced by \(\tau\), and all its coefficients still satisfy the original \(F_i,R_i,T_0\) bounds. Sum these \(L\) drift norms by the triangle inequality. For each innovation block, orthogonality holds across all \(L|I_*|\) steps. The resulting exact telescoping identity and relative remainder are
\[
 K_t-K_0=\sum_{\ell,i}
       \{\delta_{\ell i}Q_{1,\ell i}-\delta_{\ell i}^2Q_{2,\ell i}\}
                         +\mathcal R_{34}^{(L)},
 \tag{BU25}
\]
\[
 \boxed{\ 
 \|\mathcal R_{34}^{(L)}\|_{L^2}
 \le\left[
 \frac{c\sqrt{8640}\,\rho^{3/2}t^{3/2}
             +(6c+2)\sqrt{420}\,\rho^2t^2}{L}
 +\frac{\sqrt{136080}\,\rho^{5/2}t^{5/2}}{L^2}
 \right]\sqrt{T_0}.\ }
 \tag{BU26}
\]
Here every coefficient on the right of BU25 is evaluated at the true sequential posterior, not an approximate one. The quantitative original-\(T_0\) remainder rate is the assertion. The ordinary passage to an Ito update is already the mechanism in PM; it is not being registered as a new stochastic identity. Nor is BU26 a closed approximation algorithm, since its low-order coefficients are not computed from an approximate posterior.

## 8. Source scope and the precise remaining cost

The same BU20--26 hold for any fixed nonnegative subsource \(X_b=\sum_xb_x\sigma_x\), \(0\le b_x\le w_x\), with the unchanged original \(T_0=T_0(w)\), \(q\), \(V\) and actual observation law. Simply use \(g_{b,i}\le F_i\) and the BU7 derivative cap \(F_i\); all pure-spin objects and the original denominator remain the same. This is a bound on the specified partition remainder only. It does not assert entrywise posterior source-Gram positivity or order of the complete averaged fourth energy.

For clarity, even the matrix frame BU11 does not finish the two-block drift. Its \(2+2\) part is the sum of three placements of \(u_i\otimes M_i\). For one placement, the available calculation is
\[
 E\left\|\sum_i\beta_i u_i\otimes M_i\right\|^2
 \le c^2\rho^3\sum_i E[\beta_i^2\|u_i\|^2/q_i]
 \le3c^4\rho^4t^2\sum_iq_iF_i^2.
 \tag{BU27}
\]
BU14 with \(n=2\) was used. The last sum is an absolute covariance budget; BU4 does not bound it by a fixed multiple of \(T_0\), because its \(R_i^2\) factors are missing. The four \(1+3\) terms in \(Q_2\), the \(Q_1\) innovation and their cross terms in BU19 also remain. No claim of their impossibility is made. These are the exact terms left after the positive-time payment BU24/26, rather than an invented sufficient condition substituted for the original task.

Keeping the factor \(v_i\) in \(\beta_i=v_i\gamma_i\) gives a more specific unpaid interface. Put \(Z_i(h^i)_a=\kappa_{3,h^i}(X,s_a,s_i)=\sqrt{q_i}v_i u_i(a)\). The same pathwise matrix frame followed by \(E(\gamma_i^2\mid\mathrm{past})\le3t^2q_i^2\) proves, for the sum of all three \(2+2\) placements,
\[
 E\left\|\sum_i\beta_i Q_{2,i}^{(2+2)}\right\|^2
 \le27c^2\rho^3t^2\sum_iE\|Z_i(h^i)\|_2^2 .
 \tag{BU28}
\]
Here \(Q_{2,i}^{(2+2)}\) denotes just those three placements. The third-cumulant terms are evaluated at different actual sequential pasts. They have not been replaced by the complete third tensor at a single terminal field, and their sum has not been paid by \(T_0\).

The innovation of this same subblock does have a relative payment. Write \(V_i^{22}=Q_{2,i}^{(2+2)}\). BU9 gives \(\|V_i^{22}\|\le3c^2\rho F_i\sqrt{R_i}\). Its innovation coefficient in BU19 is \(\delta_i(2m_i\gamma_i)\), and
\(\beta_i(2m_i\gamma_i)^2=4v_im_i^2\gamma_i^3\le\theta_i^6\).
The magnitude bound BU14, stepwise martingale orthogonality and \(q_i^2\le\rho R_i\) prove
\[
 E\left\|\sum_i\delta_i(2m_i\gamma_i)V_i^{22}\right\|^2
 \le15t^3\sum_iq_i^3(9c^4\rho^2F_i^2R_i)
 \le(135c^4/4)\rho^3t^3T_0.
 \tag{BU29}
\]
For \(L\) intervals of BU25, the right side is divided by \(L^2\), using orthogonality over all steps. The same bound holds for \(0\le b\le w\) with the original \(T_0(w)\). This does not pay the drift \(-\sum_i\beta_iV_i^{22}\) in BU28, the \(1+3\) partitions, the \(Q_1\) term, or the energy cross terms involving them.

Under the original Gaussian calibration \(q_i=w_i/\lambda\) and \(q_iF_i\le w_i\), the displayed constants have \(\alpha=1\). They are therefore uniform over every finite observation set and every finite graph to which that same calibration and full source apply. The estimates alone do not close a growing-window budget, supply a uniform Taylor interval from the initial derivatives of SE50, improve a macroscopic amplitude, or prove a conformal scaling limit. No countable-record passage is asserted by this finite note.

## 9. Provenance and novelty boundary

RV1--11 supply the retained positive current numerator, full mixed-field root-variance comparison and initial rank-one floor. PM1--6 supply the actual finite Gaussian filtering setup; its general cumulant flow already contains the infinitesimal version of a partition update. RM30--31/NH20 supply the capped-log calculation, reproduced here. The new combination is the normalized cancellation BU6--9, the independently located field frames, and the original-\(T_0\) positive-time sum in BU24/26. None of the authors' hand checks is a new nonauthor review.

The scalar complete monotonicity of the actual one-observation fourth energy was already proved in development 37 (SB) and is not claimed here. Development 34 (ET), specifically ET15--16, already warns that analytic operator bounds do not give Hilbert--Schmidt bounds or pay \(\sum_iq_iF_i^2\) by the fourth energy. A bounded read of GW's source discussion distinguishes an earlier peer's double-replica BSC observer from this original single-spin Gaussian law; no peer theorem was imported. The source record states actual reading ranges and separates routing hits from complete reads. No repository-wide or literature-wide priority claim is made.

All mathematical calculations were by hand. No mathematical program, symbolic checker, enumeration, simulation or old test was run. Only new batch51 scratch artifacts are written; no canonical file, frozen predecessor, other unit or remote ref is modified.
