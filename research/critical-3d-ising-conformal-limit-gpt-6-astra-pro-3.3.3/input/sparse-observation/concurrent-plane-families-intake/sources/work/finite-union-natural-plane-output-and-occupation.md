# Finite families of natural planes: actual outputs and joint current occupations

Adopted in batch 92 after the [complete nonauthor review](review-finite-union-natural-plane-output-and-occupation.md), for fixed finite plane families and the original same-SQ laws. [Frozen originals, role history and limits](../input/plane-families-source-audit.md).

2026-10-08 UTC. Unit Ising 3.3.3. Author: current_six_degree_continuation. New manuscript FUV, version 1; complete independent nonauthor review is pending. Root assigned the finite-family question and located sources; the new extension below was derived by the present author. The earlier VPR is jointly authored by this author and root, and its exact finite algebra is expressly reused. No earlier frozen object is altered.

This note pays the finite-family premise left open in RLS. The number of planes, their macroscopic normal window, and the strength window are fixed before the same-SQ scale limit. All observations use the original spins; all current statements use the same original full Gaussian pair-source-plus-vacuum component. Plane positions may vary arbitrarily with the radius, may coincide, and have no separation requirement.

On a hypothetical branch of the prescribed SQ with original fourth deficit tending to zero, the complete actual observation on any such finite family has vanishing nonlinear-minus-linear prediction advantage and vanishing survival-weighted true-output chi-square. The original and genuinely deleted complete joint output laws approach in total variation. The corresponding joint occupation vector has its Laplace transform asymptotically identified by a noncommuting operator resolvent. No simultaneous spectral measure is presumed. A fixed-family result is not a theorem uniform in a number of planes growing with the radius, and is not hard-plane recovery or a positive Binder floor.

## 1. One original experiment and the uniform finite-family statement

Work in the prescribed critical nearest-neighbor zero-field free state on \(\mathbb Z^3\). On exactly the existing SQ integer radii retain
\[
 w_R(x)=e^{-|x|^2/(2R^2)},\quad X_R=\sum_xw_R(x)\sigma_x,\quad
 V_R=EX_R^2,\quad \lambda_R=\sum_xw_R(x)G(0,x),\quad
 \delta_R=-\kappa_4(X_R)/(2V_R^2).
 \tag{FUV1}
\]
The inherited estimates include \(0\le\delta_R\le1\), \(V_R\asymp R^3\lambda_R\), \(cR^{3/2}\le\lambda_R\le CR^2\), and \(G*w_R\le\lambda_R\). No all-real-scale replacement of SQ is made.

For \(u\in\mathbb Z^2\) put
\[
 \zeta_R(u)=e^{-|u|^2/(2R^2)},\quad W_2=\sum_u\zeta_R(u),\quad
 \Lambda_R=\|\sqrt{\zeta_R}G_P\sqrt{\zeta_R}\|,\quad a_0=\Lambda_R/W_2.
 \tag{FUV2}
\]
Here \(P=\{0\}\times\mathbb Z^2\); [PC6, PC9; NP4–5] give \(W_2\asymp R^2\), \(\Lambda_R\asymp\lambda_R/R\), \(a_0\asymp\lambda_R/R^3\). All these quantities are original-state quantities.

Fix integers \(M\ge1\), a finite \(K\ge1\), and an ordered list \(\mathbf s=(s_1,\ldots,s_M)\) of integer heights with \(|s_j|\le KR\). Define
\[
 z_j(x)=\mathbf1_{\{x_1=s_j\}}\zeta_R(x_\parallel),\quad
 q_j=z_j/\Lambda_R,\quad z_\Sigma=\sum_{j=1}^M z_j,\quad
 q_\Sigma=z_\Sigma/\Lambda_R,\quad
 \nu=z_\Sigma/(MW_2).
 \tag{FUV3}
\]
Thus \(\nu\) is a probability on physical sites, including multiplicities. The rate of a plane is its natural rate: restricting \(w_R\) to that plane multiplies both its profile and its spectral norm by \(e^{-s_j^2/(2R^2)}\), which cancels in the rate. No normal Gaussian attenuation is left in \(q_j\).

Let \(\mathcal Q_R\) be the existing [ID10–13] law: ordered marks \(a,b\) have mass \(w_R(a)w_R(b)G(a,b)/V_R\); conditional on them, take one current with boundary \(a\triangle b\) and an independent vacuum current, and retain their complete marked positive-union component \(C\). Equal physical marks retain a root, including an isolated root. Its actual countable complete-record law is finite almost surely and is the finite-box TV limit. It is not a one-color native odd set. Set
\[
 m_j(C)=\sum_{x\in C}q_j(x),\qquad
 q_\theta=\sum_j\theta_jq_j,\quad m_\theta=\sum_j\theta_jm_j,\quad
 \theta\in[0,1]^M.
 \tag{FUV4}
\]
No auxiliary source or plane restriction changes \(\mathcal Q_R\).

For strengths \(\alpha=(\alpha_1,\ldots,\alpha_M)\ge0\), observe, on a fresh original spin sample independent of \(C\),
\[
 Y_{j,u}=\sqrt{\alpha_j\zeta_R(u)/\Lambda_R}\,
                   \sigma_{(s_j,u)}+N_{j,u}.
 \tag{FUV5}
\]
All noises are independent. Duplicate planes use the same spins and independent noise copies. Zero strengths give pure noise. Let \(P_{0,\alpha}^{\mathbf s}\) denote this complete copied output. For fixed \(C\), \(P_{C,\alpha}^{\mathbf s}\) uses the genuine free state on \(\mathbb Z^3\setminus C\) and pure noise on every deleted observed coordinate. The denominator is the actual original output, never a covariance-matched Gaussian.

Write \(H_R^{\mathbf s}(\alpha)\) for the residual variance of the best complete linear predictor of \(X_R/\sqrt{V_R}\), and \(A_R^{\mathbf s}(\alpha)\) for its actual conditional variance averaged over the observation. Define
\[
 \begin{split}
 L_R^{\mathbf s}(\alpha)&=E_{\mathcal Q_R}e^{-\sum_j\alpha_jm_j},\\
 D_R^{\mathbf s}(\alpha)&=H_R^{\mathbf s}(\alpha)-A_R^{\mathbf s}(\alpha),\\
 E_R^{\mathbf s}(\alpha)&=
 E_{\mathcal Q_R}\!\left[e^{-\sum_j\alpha_jm_j}
       \chi^2(P_{C,\alpha}^{\mathbf s}\Vert P_{0,\alpha}^{\mathbf s})\right].
 \end{split}\tag{FUV6}
\]
These quantities exist on the full countable record, as proved below.

**Theorem FUV.** There are \(t_M>0\) and \(C_{M,K}<\infty\), independent of \(R,\mathbf s,\theta\), such that
\[
 0\le D_R^{\mathbf s}(t\theta)+E_R^{\mathbf s}(t\theta)
 =H_R^{\mathbf s}(t\theta)-L_R^{\mathbf s}(t\theta)
 \le C_{M,K}t^2\delta_R^{1/68}\quad(0\le t\le t_M).
 \tag{FUV7}
\]
For every fixed \(T<\infty\), on any branch within this same SQ with \(\delta_R\to0\),
\[
 \begin{split}
 \sup_{\substack{|s_j|\le KR\\\alpha\in[0,T]^M}}
       [H_R^{\mathbf s}(\alpha)-L_R^{\mathbf s}(\alpha)]&\longrightarrow0,\\
 \sup_{\substack{|s_j|\le KR\\\alpha\in[0,T]^M}}
 d_{\rm TV}\!\left(\mathcal Q_R(dC)P_{C,\alpha}^{\mathbf s}(dY),
                  \mathcal Q_R(dC)P_{0,\alpha}^{\mathbf s}(dY)\right)
 &\longrightarrow0 .
 \end{split}\tag{FUV8}
\]
The geometry marginal, full source, and original normalization are identical in every term. TV uses the supremum-over-events convention. This is uniform over deterministic parameters in fixed compact sets, not a pathwise supremum of posterior processes.

## 2. The union's spatial estimates, including repeated planes

The full three-dimensional SQ envelope [QT3] is
\[
 G(x,y)\le Ca_0\,\mathcal K_R(x,y),\qquad
 \mathcal K_R(x,y)=\max\{1,(R/(1+|x-y|_\infty))^{3/2}\}.
 \tag{FUV9}
\]
It holds for every pair in space, not only pairs on the central plane. For any \(x\) and radius \(r\ge1\), each plane contributes at most \(Cr^2\) sites in that ball, and \(\zeta_R\le1\). Averaging its \(M\) copies gives
\[
 \nu(B_\infty(x,r))\le C r^2/R^2,\qquad
 (\nu\otimes\nu)(\mathcal K_R>L)\le C L^{-4/3}\quad(L\ge1).
 \tag{FUV10}
\]
The second statement follows with \(r=RL^{-2/3}\); if \(r\le1\), its strict event is empty. The diagonal and duplicate-plane multiplicities are included. These constants can be chosen independently of \(M\) and of the heights; \(M\) cancels because \(\nu\) averages the copies.

For every spatial root \(x\), every plane height \(s\), and every genuine induced descendant \(H\),
\[
 \sum_u\zeta_R(u)G_H(x,(s,u))
 \le \sum_u\zeta_R(u)G(x,(s,u))
 \le C\lambda_R/R.
 \tag{FUV11}
\]
Indeed, the constant part of \(\mathcal K_R\) sums to \(O(R^2)\). For its singular part, spatial distance is at least the transverse distance from \(x_\parallel\); transverse shells have at most \(C(1+r)\) sites. Dropping the normal separation therefore bounds the sum by
\(CR^{3/2}\sum_{r\le R}(1+r)^{-1/2}\le CR^2\).
Multiplication by \(a_0\) gives the assertion. No translation symmetry is attributed to \(H\). Thus
\(\sup_x\sum_y q_\theta(y)G_H(x,y)\le CM\).

The actual plane variables \(T_s=R\sum_u\zeta_R(u)\sigma_{(s,u)}/\sqrt{V_R}\) obey
\[
 \sup_s\|T_s\|_6\le C,\qquad
 \|T_{s+h}-T_s\|_2\le C(|h|/R)^{1/4}.
 \tag{FUV12}
\]
This is [QT6, QT19, QT24], with translation in the normal coordinate. The increment is exactly zero at \(h=0\). The sixth bound is a positive-envelope Wick bound, not an estimate by the small variance of a signed difference.

## 3. All four source slots and every genuine descendant

Keep \(M,K\) fixed. For any fixed \(B\ge1\) let
\[
 a=w_R+BRz_\Sigma,\qquad
 U=X_a/\sqrt{V_R}=X_R/\sqrt{V_R}+B\sum_{j=1}^M T_{s_j}.
\]
For an integer \(0\le h\le R\), replace each \(T_{s_j}\) by its exact average of the \(2h+1\) planes \(s_j-h,\ldots,s_j+h\), and call the result \(U_h\). By FUV12,
\[
 \|U\|_6+\|U_h\|_6\le C_{M,B},\qquad
 \|U-U_h\|_2\le C_{M,B}(h/R)^{1/4}.
\]
Every coefficient of \(U_h\), relative to \(1/\sqrt{V_R}\), is at most
\(C_{M,K,B}R/(h+1)\) times \(w_R\). In fact all participating normal coordinates satisfy \(|x_1|\le(K+1)R\), giving normal Gaussian inverse at most \(e^{(K+1)^2/2}\); each layer has multiplicity at most \(M\). This bound includes the unaveraged \(w_R\) term because \(R/(h+1)\ge1/2\).

Entrywise positivity of the negative fourth Ursell kernel, including repeated physical labels, and Hölder with exponents \(2,6,6,6\) give
\[
 0\le-\kappa_4(U)
 \le C_{M,K,B}\{\delta_R[R/(h+1)]^4+(h/R)^{1/4}\}
 \le C_{M,K,B}\delta_R^{1/17}.
 \tag{FUV13}
\]
The covariance-product terms use Cauchy–Schwarz. Take \(h=\lfloor R\delta_R^{4/17}\rfloor\). If this is zero the difference is exactly zero and \(\delta_RR^4\le\delta_R^{1/17}\). At \(\delta_R=0\), use \(h=0\) directly. Thus no rounding error is inserted.

The established finite all-label fourth comparison [CLK16], used and fully reconstructed in [VPR16; VPRR Section 5], says \(|U_\kappa|\le-U_J\) when \(J_e\ge|\kappa_e|\). Embed a genuine finite \(H\) in the original model, remove its external incident couplings, and restrict \(a\) unchanged. Finite comparison followed by original free-volume and summable-source limits yields
\[
 0\le D_{a,H}:=-\kappa_{4,H}(X_a)
       \le D_a^{\rm original}
       \le C_{M,K,B}V_R^2\delta_R^{1/17}.
 \tag{FUV14}
\]
This is only the cited fourth-order zero-field comparison. No general higher-cumulant or signed-posterior monotonicity is used.

Let \(V_{a,H}=E_HX_a^2\), \(c_H=V_{a,H}/V_R\), and let \(\mathcal Q_{a,H}\) denote the auxiliary pair-plus-vacuum law if \(V_{a,H}>0\). When it is zero, use the zero unnormalized marked measure. GKS and FUV11–12 give \(c_H\le C_{M,B}\) and \(F_{a,H}(i)\le C_{M,B}\lambda_R\) for all \(i\). Here \(\Delta_CG_H=G_H-G_{H\setminus C}\), with the genuine complement covariance zero-extended on deleted sites; it is entrywise between zero and \(G_H\). For \(b_C^H(i,z)=\Delta_CG_H(i,z)/a_0\), the existing exact response [NW18; NP7; VPR17] gives
\[
 c_HE_{\mathcal Q_{a,H}}b_C^H(i,z)
 \le \frac{F_{a,H}(i)F_{a,H}(z)}{V_Ra_0}\le C_{M,B}.
 \tag{FUV15}
\]
All products \(c_HE\) are undivided positive integrals. No local source variance lower bound is required.

Contract the same response with \(\nu\otimes\nu\). Since \(a\ge Rz_\Sigma\),
\[
 \begin{split}
 c_H u_H
 &:=
 \int c_HE_{\mathcal Q_{a,H}}b_C^H\,d\nu^{\otimes2}\\
 &=\frac{-\kappa_{4,H}(X_a,X_a,X_{z_\Sigma},X_{z_\Sigma})}
         {2V_Ra_0M^2W_2^2}
 \le\frac{D_{a,H}}{2V_RR^2M^2\Lambda_RW_2}
 \le C_{M,K,B}\delta_R^{1/17}.
 \end{split}\tag{FUV16}
\]
At zero local mass this is zero by definition. The dimensional factor \(V_R/(R^2\Lambda_RW_2)\) is of order one.

For \(\Gamma_{\Sigma,H}(C)=\sum_{i,z}q_\Sigma(i)q_\Sigma(z)\Delta_CG_H(i,z)^2\), the exact conversion is
\[
 \Gamma_{\Sigma,H}=M^2\int (b_C^H)^2\,d\nu^{\otimes2}.
\]
Define \(\Gamma_{\theta,H}\) by the same sum with \(q_\theta\) in both slots. The factor \(M^2\) is essential. Since \(0\le b_C^H\le C\mathcal K_R\), FUV10 and FUV15–16 give for \(L\ge1\)
\[
 c_HE\Gamma_{\Sigma,H}
 \le C_{M,K,B}\{L\delta_R^{1/17}+L^{-1/3}\}.
\]
Here the high-region bound uses the pointwise mean FUV15 before integrating \(\mathcal K_R\); an integrated mean alone would not suffice. Choosing \(L=\delta_R^{-3/68}\), with the zero-mean branch treated by Tonelli, proves
\[
 V_{a,H}E_{\mathcal Q_{a,H}}\Gamma_{\theta,H}
 \le V_{a,H}E_{\mathcal Q_{a,H}}\Gamma_{\Sigma,H}
 \le C_{M,K,B}V_R\delta_R^{1/68},\qquad 0\le\theta_j\le1 .
 \tag{FUV17}
\]
This is uniform in every finite genuine descendant and every finite observer restriction, while the original \(V_R,\delta_R,\Lambda_R\) remain fixed.

For later second moments, the original law has the stronger direct bound
\[
 E_{\mathcal Q_R}\Gamma_\Sigma\le C_{M,K}\delta_R^{1/36}.
 \tag{FUV18}
\]
Here is its separate proof, rather than substituting the auxiliary law. Put \(T_\Sigma=\sum_jT_{s_j}\). Average its layers as above but keep the two \(X_R/\sqrt{V_R}\) slots unchanged. The two-slot comparison and the same sixth-norm error give
\(-\kappa_4(X_R/\sqrt{V_R},X_R/\sqrt{V_R},T_\Sigma,T_\Sigma)
 \le C_{M,K}\delta_R^{1/9}\), choosing \(h=\lfloor R\delta_R^{4/9}\rfloor\), with the same exact \(h=0\) rule. In the original law FUV15 holds with \(a=w_R,c_H=1\); its integrated mean is this mixed cumulant times \(V_R/(2R^2M^2\Lambda_RW_2)\). The weak-\(4/3\) cutoff gives its quarter power, and the factor \(M^2\) is retained. This proves FUV18 directly under \(\mathcal Q_R\).

## 4. Signed reoptimization and the true vacuum-deletion semigroup

We reuse the finite algebra already proved in [VPR7–12, VPR20–25] from [DS] and [NW]. Its statements allow arbitrary finite nonnegative rates. For clarity, on a finite genuine domain \(H\), root \(z\) deletes its complete component in two fresh vacuum currents in that domain; after deletion the next pair is drawn in the new genuine remainder. An absent root does nothing. Write \(\mathcal L_q=\sum_zq_z(T_z-I)\), and \(P_t^q=e^{t\mathcal L_q}\). This is a different geometry from \(\mathcal Q_{a,H}\); their exact connection is the marked duality
\[
 P_t^qV_f(H)=V_f(H)E_{\mathcal Q_{f,H}}e^{-t\sum_Cq},\quad
 E_z^{00}\Delta_zG(i,k)=G_H(i,z)G_H(z,k),\quad
 E_z^{00}[(\Delta_zF_i^a)^2]=V_{a,H}E_{\mathcal Q_{a,H}}[\Delta_CG(i,z)^2].
 \tag{FUV19}
\]
The last identity has no extra factor two, and holds at \(i=z\). It is obtained by canceling the common two-visit term, not by identifying the two current laws.

For \(f=w_R|_H\), \(q=q_\theta\) restricted to a finite observer, \(F=G_Hf\), \(K_q=\sqrt qG_H\sqrt q\), set
\[
 \psi_t(G)=f^{\mathsf T}Gf
       -tF^{\mathsf T}\sqrt q(I+tK_q)^{-1}\sqrt qF,\quad
 r_t=f-t\sqrt q(I+tK_q)^{-1}\sqrt qGf .
\]
This is the actual linear-prediction quadratic minimum. For a genuine deletion \(G'=G-\Delta\), completion of its new quadratic at the old minimizer gives
\[
 \psi_t(G')-\psi_t(G)
 =-r_t^{\mathsf T}\Delta r_t
  -t(\sqrt q\Delta r_t)^{\mathsf T}
       (I+t\sqrt qG'\sqrt q)^{-1}(\sqrt q\Delta r_t).
 \tag{FUV20}
\]
The difference \(\Delta\) is only entrywise nonnegative, not asserted PSD. No matrices are commuted. The inverse is a positive contraction because \(G'\) is a covariance.

FUV11 gives \(\|G_Hq_\theta\|_{\infty\to\infty}\le CM\). Choose \(t_M CM\le1/2\). On the observer, the Neumann series bounds \((I+tG_Hq_\theta)^{-1}F\) by \(2\lambda_R\) in supremum norm. Since \(\lambda_R/\Lambda_R\le CR\),
\[
 |r_t|\le w_R+2t_M(\lambda_R/\Lambda_R)z_\Sigma
          \le w_R+BRz_\Sigma=a \quad(0\le t\le t_M)
 \tag{FUV21}
\]
for a fixed \(B\ge1\). This choice is after the row constant and is not circular. It is uniform over every descendant and zero rate. Off the observer the correction vanishes.

Differentiate the quadratic and use FUV19–20:
\(\mathcal L_q\psi_t=\partial_t\psi_t-t\mathcal R_t\), where
\[
 0\le\mathcal R_t(H)
 \le\sum_{z,i}q_zq_iE_z^{00}[(\Delta_zF_i^a)^2]
 =V_{a,H}E_{\mathcal Q_{a,H}}\Gamma_{\theta,H}
 \le C_{M,K}V_R\delta_R^{1/68}.
\]
The first inequality uses \(|r_t|\le a\), entrywise positivity of \(\Delta_zG\), and the inverse contraction. Positivity is propagated only by the Markov semigroup, never by the nonpositive operator \(I-T_z\). Therefore
\[
 0\le\psi_t(G_{H_0})-P_t^qV_f(H_0)
 =\int_0^t(t-s)(P_s^q\mathcal R_{t-s})(H_0)\,ds
 \le C_{M,K}V_Rt^2\delta_R^{1/68}.
 \tag{FUV22}
\]
The concluding marked law has \(f=w_R|_{H_0}\), not the auxiliary \(a\).

## 5. Fixed radius, full source, complete records, and duplicates

Keep \(R,\mathbf s,\theta,t\) fixed. First restrict the observer to finitely many physical sites, increase free outer boxes, and use the complete marked-record TV theorem [ID10–13], including ordered repeated marks and internal integer counts. For each fixed finite \(C\), the genuine complement covariance and finite spin marginals converge by [ID4–5]. The source \(w_R\) is summable, so its target and normalizer converge to the original \(X_R,V_R\). On the current side, bounded convergence on the countable record space plus TV suffices; no uniform outer-box threshold over all random holes is presumed.

Then increase finite observers. The total physical rate is \(\sum q_\theta\le MW_2/\Lambda_R<\infty\); missing component mass is bounded uniformly over \(C\) by the deterministic rate tail. Increasing closed linear spans give \(L^2\) convergence of linear predictors. Thus FUV22 passes to the actual full-source, complete-record inequality for \(H-L\).

The true-output identity needs its own denominator argument, exactly as [VPR27–30; RLS16]. At finite volume, normalized partition functions give
\(V_f\mathcal Q_{f,H}(C)=W_f(C)a_C^2\) and
\(\operatorname{Var}_hX_f=\sum_CW_f(C)r_C(h)^2\).
For the genuine deleted output its likelihood ratio is
\(D_{C,I}=e^{t\sum_{C\cap I}q/2}r_C(h)/a_C\).
All repeated labels remain in these identities. Consequently
\[
 \frac{E\operatorname{Var}(X_R\mid Y_I)}{V_R}
 =E_{\mathcal Q_R}\!\left[
 e^{-t\sum_{C\cap I}q}E_{P_{0,I}}D_{C,I}^2\right].
 \tag{FUV23}
\]
For the fixed finite observer, the free-volume passage has the component/domain-independent integrable majorant
\[
 \frac{p_{C,I}(y)^2}{p_{0,I}(y)}
 \le\varphi_I(y)\exp\!\left\{\frac t2\sum_Iq_i
                      +2\sum_I\sqrt{tq_i}|y_i|\right\}.
\]
It follows from zero-mean Jensen in the original denominator and \(|\sigma_i|\le1\) in the deleted numerator. Thus this passage uses actual densities, not Gaussian-reference KL.

On the actual joint reference \(\mathcal Q_R(dC)P_0(dY)\), the finite-observer likelihoods form a mean-one martingale. FUV23 bounds their joint second moments by \(e^{t\sum q}<\infty\). Their joint \(L^2\) limit is the complete alternative likelihood, since its finite marginals identify precisely the genuine complement outputs. Squared likelihoods converge in \(L^1\), the survival factors uniformly by the rate tail, and posterior expectations separately in \(L^2\). This proves
\[
 A=L+E,\qquad H-L=D+E,\qquad D,E\ge0
 \tag{FUV24}
\]
for each fixed finite strength and radius. The exponential construction bound is not scale-uniform and is never used as a small error.

For the copied record FUV5, put \(q_u=\zeta_R(u)/\Lambda_R\) and combine the copies at each physical site. Rotate their Gaussian noise vector so its signal vector \((\sqrt{\alpha_jq_u})_{j:s_j=s}\) lies in one coordinate. That coordinate has total precision \(\sum_{j:s_j=s}\alpha_jq_u\); the remaining coordinates are independent pure Gaussian ancillaries under both the original and genuinely deleted laws. Zero total precision means all coordinates are ancillary. This deterministic block rotation is first performed on finite observers and then on the countable product. It preserves posterior energies, linear residuals, likelihood chi-square and TV. Thus aggregation gives exactly FUV24 for the original copied experiment, including repeated planes and zero strengths. No independent spin copies are introduced. FUV7 follows.

## 6. Arbitrary fixed strength vectors without a common spectral measure

Use the original bulk rate \(q_b=w_R/\lambda_R>0\) only as operator coordinates:
\[
 K_b=\sqrt{q_b}G\sqrt{q_b},\quad u=\sqrt{\lambda_Rw_R},\quad
 v=K_b^{1/2}u,\quad
 B_j=K_b^{1/2}\operatorname{diag}(q_j/q_b)K_b^{1/2}.
 \tag{FUV25}
\]
At fixed \(R\), every multiplier is bounded: on the \(j\)-th plane it is
\((\lambda_R/\Lambda_R)e^{s_j^2/(2R^2)}\). Its bound grows with \(R\), so no bounded-bulk-profile error theorem is applied. The \(A^*A/AA^*\) identity and translation invariance give \(B_j\succeq0\), \(\|B_j\|=1\), \(\|v\|^2=V_R\). Hence for \(B_\theta=\sum_j\theta_jB_j\), \(0\preceq B_\theta\preceq MI\). The exact linear formula is
\[
 H_R^{\mathbf s}(\alpha)
 =\frac{\langle v,(I+\sum_j\alpha_jB_j)^{-1}v\rangle}{V_R},\quad
 H_R^{\mathbf s}(t\theta)=
 \int_{[0,M]}(1+t\ell)^{-1}\nu_{R,\mathbf s,\theta}(d\ell).
 \tag{FUV26}
\]
This is the finite-radius algebra of [FP18; VPR31]. The \(B_j\) need not commute; only each one-ray spectral probability is defined.

The original first and two visits, with all physical coincidences, give
\[
 E m_\theta=\langle v,B_\theta v\rangle/V_R\le M,\qquad
 E(m_\theta^2+\Gamma_\theta)
       =2\langle v,B_\theta^2v\rangle/V_R\le2M^2 .
 \tag{FUV27}
\]
At fixed radius their passage uses the deterministic bounds \(m_\theta\le MW_2/\Lambda_R\), \(\Gamma_\theta\le(MW_2/\Lambda_R)^2\), and rate tails. The uniform moment bounds follow afterwards from the operator formula.

Here is the required uniformity argument. If compact-strength convergence failed, choose bad sequences \(R,\mathbf s_R,\theta_R,t_R\), with \(0\le t_R\le T\). The laws of \(m_{\theta_R}\) are tight by FUV27, and the spectral probabilities are supported in fixed \([0,M]\). Extract weak limits \(\eta,\nu\). FUV7 identifies on \(0<t<t_M\) the Laplace transforms of \(\eta\) and of \(\ell E_0\), where \(\ell\sim\nu\) and \(E_0\) is an independent mean-one exponential. Analyticity of probability Laplace transforms on the positive axis, then uniqueness, identifies these laws on all \(t>0\). For example, after analytic continuation, integer strengths determine all moments of their pushforwards by \(x\mapsto e^{-x}\), which determines probabilities on \([0,1]\). Both transforms are \(M\)-Lipschitz in \(t\) by FUV27 and compact spectral support. Extracting \(t_R\to t\) contradicts the bad discrepancy. Writing \(\alpha=t\theta\), with \(t=\max_j\alpha_j\) and the zero-vector case separate, proves the first line of FUV8.

For the actual joint TV, write \(m_\Sigma=\sum_jm_j\). Uniformly on \(\alpha\in[0,T]^M\), for every cutoff \(A>0\),
\[
 E_{\mathcal Q_R}d_{\rm TV}(P_{C,\alpha}^{\mathbf s},P_{0,\alpha}^{\mathbf s})
 \le \tfrac12 e^{TA/2}\sqrt{E_R^{\mathbf s}(\alpha)}
                   +\mathcal Q_R(m_\Sigma>A)
 \le \tfrac12 e^{TA/2}\sqrt{E_R^{\mathbf s}(\alpha)}
                   +2M^2/A^2 .
 \tag{FUV28}
\]
Use the survival factor on \(m_\Sigma\le A\), Cauchy–Schwarz, and FUV27 with \(\theta=(1,\ldots,1)\). The joint TV equals this average because its geometry marginal is identical. First take the scale limit at fixed \(M,K,T,A\), then \(A\to\infty\). This proves FUV8. It does not remove survival damping from the chi-square expectation.

## 7. What the theorem says jointly about the sections of one component

Let \(\eta_R^{\mathbf s}\) be the law of the vector \((m_1,\ldots,m_M)\) under the same \(\mathcal Q_R\). Its first moments are at most one coordinatewise, by FUV27. Along the stated defect-zero branch it is relatively compact in quadratic Wasserstein distance. More precisely, any weakly convergent chosen subsequence converges also in \(W_2(\mathbb R^M)\), and its limit \(\eta\) is characterized by
\[
 \int_{\mathbb R_+^M}e^{-\alpha\cdot x}\eta(dx)
 =\lim_R\frac{\langle v,(I+\sum_j\alpha_jB_j)^{-1}v\rangle}{V_R}
             \quad(\alpha\in\mathbb R_+^M)
 \tag{FUV29}
\]
along that subsequence. Both the law and the operators may depend on the selected subsequence and heights. Equation FUV8 makes this assertion joint: separately knowing the \(M\) marginal plane laws would not determine its left side.

To justify the \(W_2\) assertion, extract additionally the spectral probability for \(B_\Sigma\). FUV8 identifies the weak limit of \(m_\Sigma\) with its exponential mixture. By FUV18 and FUV27, its second moments converge to the same mixture's second moment. Thus \(m_\Sigma^2\) is uniformly integrable on that subsequence. Since \(\|(m_j)_j\|_2^2\le m_\Sigma^2\), vector second moments converge too, giving \(W_2\). On an initially specified weak subsequence the same conclusion follows by applying this reasoning to every further subsequence and extracting the compact scalar spectrum; a contrary second-moment discrepancy cannot persist. This uses the vanishing square budget FUV18, not merely bounded second moments.

For explicit mixed normalization, put
\(\Gamma_{jk}(C)=\sum_{i,z}q_j(i)q_k(z)\Delta_CG(i,z)^2\).
Polarization of the exact two visits gives
\[
 E m_jm_k+E\Gamma_{jk}
 =\frac{\langle v,(B_jB_k+B_kB_j)v\rangle}{V_R},
 \qquad 0\le E\Gamma_{jk}\le E\Gamma_\Sigma\longrightarrow0.
 \tag{FUV30}
\]
This includes \(j=k\), coincident planes, and repeated physical sites. The two products in the right side have the same real scalar value but cannot be interchanged as operators. Along joint limits their entries converge to the actual mixed second moments. We do not assert that finite-radius FUV26 is a multivariate Laplace transform, a simultaneous spectral mixture, or a product of marginal exponential laws. Complete monotonicity of any limiting joint resolvent function here is a consequence of its identified actual vector law.

The original RLS experiment may now be connected at fixed \(M\). If the locations are sampled independently from \(p_R(s)=e^{-s^2/(2R^2)}/\sum_ne^{-n^2/(2R^2)}\), then
\(\Pr(\max_j|S_j|>KR)\le CM e^{-cK^2}\). Conditional on the location list use FUV8 inside the window; outside it use \(0\le H-L\le1\) and TV at most one. First taking the SQ limit at fixed \(M,K,T\), then \(K\to\infty\), proves the same averaged complete-output and conditional-on-metadata linear comparison for that actual random-layer experiment. The geometry and locations remain independent before observation. RLS already proves its reconstruction error for all \(M\) without the defect hypothesis; the present addition is its fixed-\(M\) joint vanishing-error identification, not a new reconstruction theorem. No diagonal choice \(M=M_R\to\infty\) is asserted by this argument.

## 8. Source boundaries, roles, and remaining problem

The complete canonical VPR and its complete nonauthor review were freshly read, including the adoption erratum: the linear formula is FP18, while first/two visits are FP21–22. The exact finite semigroup, all-label carré identity, noncommuting reoptimization and fixed-radius likelihood construction are reused from VPR, with DS, NW, CLK and their disclosed primary histories credited there. They are not new finite-current theorems here. The complete ID construction was freshly reread; its prior FE ancestry is retained rather than falsely represented as a new primary-paper audit.

The complete QT/NP mains and complete reviews were freshly read, including QT's all-space envelope, translated increment and positive sixth norms, and NP's original law and weak-\(4/3\) cutoff. PC1–135 and PCR1–35 were read specifically for the full Gaussian calibration. RLS was freshly read in full as the already published, separately reviewed predecessor. Those readings are distinct from older author/reviewer roles. No referenced ancestor or external paper is claimed freshly read merely because a reviewed source cites it.

The new work is the uniform union geometry, all-slot displaced-layer budget, and its use to establish the actual joint finite-family experiment and joint occupation conclusions. The root task specified the finite-union question and source locations; root supplied no additional proof step to this extension. This author earlier coauthored VPR/MNP and authored ID/IHR/CT/RLS, and reviewed several other ancestors. This new author check gives none of those ancestors another independent vote.

Notifications about peer 3.3.2 operator compactness, faithfulness and infinite-plane Dirichlet structure were received, but their proof bodies were not needed or adopted for FUV. No claim of priority over those works or of a new general Markov property is made. Source identities, exact new reading ranges and nonadopted notifications are recorded separately.

Every outer-volume, full-source, complete-current, and complete-observer limit is at fixed \(R,M,\mathbf s,\alpha\). Uniformity in \(|s_j|\le KR\) is proved in the estimates, not inferred from pointwise outer convergence. The subsequent scale limit stays on the existing SQ and assumes the unproved \(\delta_R\to0\) branch. Only afterwards are fixed auxiliary TV or random-location cutoffs removed. Neither the number of planes nor the natural strength is allowed to diverge with \(R\) in FUV8.

A single-plane zero spectral atom, ordinary hard-plane recovery, ordered crossing/connection probabilities, native odd mass, response-weighted late-clock amplitudes, an original positive Binder floor, the exclusion of the defect-zero branch, fixed-power full-mesh convergence, and conformal invariance are not established here. In particular several jointly observed soft planes are not a microscopic hard grid. The original non-Gaussian conformal-limit problem remains open.

[PC]: https://github.com/TheorySwampland/ising-model/blob/49750f735354bbf8060266fbb64bbda159d47dee/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/plane-channel-trace-recovery-batch15.md
[NP]: https://github.com/TheorySwampland/ising-model/blob/210aca4c025ef5a8908ce30d9deaacdd4933eeaa/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/natural-plane-deletion-moments-batch17.md
[QT]: https://github.com/TheorySwampland/ising-model/blob/49750f735354bbf8060266fbb64bbda159d47dee/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/sq-plane-trace-and-profile-height.md
[VPR]: https://github.com/TheorySwampland/ising-model/blob/84be39b1ff138f463055724155c0ae7b0e2f6a8a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/natural-plane-deletion-resolvent-and-actual-output.md
[VPRR]: https://github.com/TheorySwampland/ising-model/blob/84be39b1ff138f463055724155c0ae7b0e2f6a8a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-natural-plane-deletion-resolvent-and-actual-output.md
[ID]: https://github.com/TheorySwampland/ising-model/blob/4a6e7dfd0cdcba20d8a7716adf48150a04f3817a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/summable-critical-current-deletion.md
[RLS]: https://github.com/TheorySwampland/ising-model/blob/d9e22797bd21cd536d18bb0bf04b99bca742ecf4/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/random-natural-plane-recovery-and-section-mass.md
[DS]: https://github.com/TheorySwampland/ising-model/blob/dc2f081faeb40e8d6db2e76f7d93ebbe9a9bde34/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/deletion-semigroup-marked-laplace.md
[NW]: https://github.com/TheorySwampland/ising-model/blob/e43a0527ec79695d74c5f27062c1b2ae5797b290/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/native-witness-response.md
[CLK]: https://github.com/TheorySwampland/ising-model/blob/29b0c25b8764898bb24a2923ecec48dee1841edc/research/critical-3d-ising-conformal-limit-defect/work/signed-energy-product.md
[FP]: https://github.com/TheorySwampland/ising-model/blob/48a729d15f7fff5f7a7746963349c7dfac334e9e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/bounded-profile-output-and-occupation-resolvents.md
