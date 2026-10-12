# A logarithmic full-loss certificate for the original magnetic row

Unit Ising 3.3.2. Author: /root. Date: 2026-10-11 UTC. New analytic author manuscript, awaiting its own complete nonauthor review. The original non-Gaussian conformal scaling-limit problem remains OPEN.

EFNR already constructs the actual full field-normalizer ratio on complete positive two-current components and proves its fixed-subcritical row passage. Its retained quadratic moment estimate has a uniform positive floor, as the separately reviewed EFNT successor makes explicit. Here a finite Lee–Yang logarithmic lower bound supplies a different upper certificate. It keeps the actual fourth error and admits a growing normalized field only within a stated error budget. The new target is an inverse square-root full-deletion-loss row. No small upper estimate for that row is proved.

The scalar quartic logarithmic estimate itself is a standard consequence of the finite positive-real-source Lee–Yang product, already supplied by P336 MR and used in GFR25. Own UC33 also records its critical normalized form. No priority for that scalar estimate is claimed. The application to the original complete-component magnetic row, its fixed-subcritical passage, and the inverse-loss compatibility bound are the deductions recorded here.

## 1. Finite logarithmic estimate and the real full ratio

Let H be a finite free zero-field ferromagnetic Ising graph. Let f be a nonnegative nonzero source, X_f=sum_i f_i sigma_i, V_H=E_H X_f^2>0, and
\[
 K_H=3V_H^2-E_HX_f^4=-\kappa_{4,H}(X_f)\ge0.
\]
For a deterministic vertex set C, let D be its induced free complement, retaining the original f on D. Put V_D=E_D X_{f_D}^2 and Delta_C=V_H-V_D. Every variance in this section is at the same actual coupling. Write L_H(b)=Z_H(b)/Z_H(0), with L_empty=1.

The finite positive-real-source Lee–Yang product, with multiplicities, gives
\[
 L_H(tf)=\prod_j(1+a_jt^2),\quad
 V_H=2\sum_j a_j,\quad K_H=12\sum_j a_j^2.
 \tag{LNR1}
\]
For strictly positive real f these are exactly GFR25's adopted finite product and coefficients. If some coefficients vanish, add a positive constant tending to zero on this fixed graph and pass the finite moments and Laplace transform; the inequality below survives. No infinite-volume product is assumed.

For x>=0, log(1+x)>=x-x^2/2. Summing its nonnegative-product terms and using finite GHS for the upper bound yields, for every real t,
\[
 \frac{t^2V_H}{2}-\frac{t^4K_H}{24}
 \le\log L_H(tf)\le\frac{t^2V_H}{2}.
 \tag{LNR2}
\]
The lower series is legitimate because sum a_j and sum a_j^2 are finite. The inequality is global in t; it makes no assertion that its quartic error is small.

Retain EFNR's actual full ratio
\[
 {\cal R}_{H,b}(C)=\frac{L_D(b_D)}{L_H(b)}.
\]
For nonnegative fields b>=tf with t>=0, finite GKS monotonicity of each magnetization under added vertices/couplings gives
\({\cal R}_{H,b}(C)\le{\cal R}_{H,tf}(C)\le1\).
Apply the upper half of LNR2 on D and its lower half on H. Then
\[
 \boxed{\quad
 {\cal R}_{H,b}(C)^2
 \le \min\!\left\{1,
       \exp\!\left[-t^2\Delta_C+\frac{t^4K_H}{12}\right]\right\}.
 \quad}
 \tag{LNR3}
\]
Here K_H is the original unpunctured H fourth deficit for f. It is independent of the realized C. No coupling monotonicity of K_H, covariance matrix order, or identification with hard prediction is needed. If C is empty, the minimum equals one. If D is empty, its Laplace transform is exactly one. The bound concerns the full ratio, not the exterior-only ratio with its different denominator.

## 2. Original Gaussian normalization and an inverse-loss row

Use exactly the original critical Gaussian quantities
\[
 w_R(z)=e^{-|z|^2/(2R^2)},\quad
 W_R=\sum_z w_R(z),\quad
 C_R=E_cX_R^2,\quad
 \lambda_R=C_R/W_R,\qquad X_R=\sum_z w_R(z)\sigma_z .
 \tag{LNR4}
\]
The lambda is the magnetic normalization, not the rooted-response clock. Fix real R>=1 and s>0 such that
\[
 \beta=\beta_R(s)=\beta_c-\frac{s}{6\lambda_R}\in(0,\beta_c).
\]
All subcritical quantities below are defined at this fixed beta. Let
\[
 V_{\beta,R}=E_\beta X_R^2,\quad
 K_{\beta,R}=3V_{\beta,R}^2-E_\beta X_R^4,\quad
 \epsilon_R(s)=\frac{K_{\beta,R}}{2C_R^2},\quad
 D_R(s)=\frac{\chi(\beta)}{\lambda_R}.
 \tag{LNR5}
\]
Thus epsilon=delta_(beta,R)(V_(beta,R)/C_R)^2, rather than the separately standardized critical defect. From GKS, Lebowitz and Cauchy–Schwarz,
\(0\le K_{\beta,R}\le2V_{\beta,R}^2\le2C_R^2\);
hence 0<=epsilon<=1. No temperature monotonicity of either standardized defect is asserted.

For each original y, sample the genuine zero-field independent currents of sources empty and {0} triangle {y}. Let C_0^12 be their complete positive union component of the physical root. Positive even counts and the repeated-root mark are retained. Write
\[
 r_{\beta,R}(C)=\frac{\Delta_{\beta,C}(w_R)}{C_R},\qquad
 {\cal J}_R(s)=\frac1{\lambda_R}\sum_yG_\beta(0,y)
          E_\beta^{\varnothing,\{0\}\triangle\{y\}}
                 [r_{\beta,R}(C_0^{12})^{-1/2}].
 \tag{LNR6}
\]
The law and its actual source normalizer depend on y. Zero-correlation terms are zero and have no conditional source law.

Every such C contains the physical vertex 0 and w_R(0)=1. The nonnegative ordered-pair deletion decomposition in EFNR therefore gives Delta>=1: its touch part contains the (0,0) contribution, and its surviving-pair loss is nonnegative. Consequently
\[
 C_R^{-1}\le r_{\beta,R}(C_0^{12})\le1,\qquad
 D_R(s)\le{\cal J}_R(s)\le\sqrt{C_R}\,D_R(s)<\infty.
 \tag{LNR7}
\]
This is a genuine finite inverse-loss row at every fixed strictly subcritical parameter triple. It is not a reciprocal of the mean loss, and no different endpoint-mixture law replaces it.

## 3. Integrated logarithmic magnetic certificate

For epsilon>=0, u>0 and r in [0,1], put
\[
 \Psi_\epsilon(u,r)=
       \frac1u\int_0^u\min\{1,e^{-v^2r+\epsilon v^4/6}\}\,dv.
\]
At u>=2, h=u/sqrt(C_R), retain the actual normalized homogeneous response q_R(s,u)=m_beta(h)/(h lambda_R). Then
\[
 \boxed{\quad
 q_R(s,u)\le{\cal B}^{\log}_R(s,u):=
 \frac1{\lambda_R}\sum_yG_\beta(0,y)
 E_\beta^{\varnothing,\{0\}\triangle\{y\}}
       [\Psi_{\epsilon_R(s)}(u,r_{\beta,R}(C_0^{12}))].
 \quad}
 \tag{LNR8}
\]
In particular 0<=B^log<=D_R.

To prove this, first work in a finite free containing graph at the fixed beta, restricting the complete original w_R to its vertices and retaining the fixed critical upper normalization C_R. For each homogeneous field level t, w_R<=1 gives t1>=tw_R. Insert LNR3 into EFNR's exact identity
\[
 \operatorname{Cov}_{H,t1}(\sigma_0,\sigma_y)
 =G_{H,0}(0,y)
 E_{H,0}^{\varnothing,\{0\}\triangle\{y\}}
                [{\cal R}_{H,t1}(C_0^{12})^2].
\]
Sum the y row and integrate t from zero to h; the left side integrates to the actual finite magnetization. The substitution v=t sqrt(C_R) and division by h lambda_R give exactly LNR8's factors, since K/(12C_R^2)=epsilon/6.

The thermodynamic passage is at fixed beta,R,u. Full source moments through order four converge by the deterministic summable tail bound and local free-state convergence, so K_H tends to K_(beta,R). EFNR gives total variation of the complete finite component vertex set; at each fixed finite C the genuine induced-hole loss converges. The bounded continuous function in LNR3 therefore converges on each row. Its upper bound one and the summable majorant G_beta(0,y) pass the row sum and the finite v interval. The same passage applies to LNR6 because r^{-1/2}<=sqrt(C_R) and Delta>=1 also on every finite graph containing 0. No infinite partition quotient is defined or differentiated, and no critical component tightness or bound uniform in a growing u interval is used. Only after all fixed-parameter passages may R,s,u vary.

## 4. What a fourth-error budget actually buys

For every T>=0, if epsilon_R(s)u^4/6<=T, Gaussian integration gives
\[
 \Psi_{\epsilon_R(s)}(u,r)
 \le \min\left\{1,\frac{e^T\sqrt\pi}{2u\sqrt r}\right\}.
\]
Therefore
\[
 \boxed{\quad
 q_R(s,u)\le
 \min\left\{D_R(s),
       \frac{e^T\sqrt\pi}{2u}{\cal J}_R(s)\right\}.
 \quad}
 \tag{LNR9}
\]
The integral to infinity is only an upper bound for the finite integral. It does not extend the fourth-error budget beyond the actual interval [0,u].

For epsilon>0 one may, when epsilon^{-1/4}>=2, choose u=epsilon^{-1/4} and T=1/6. This gives the conditional route
\[
 q_R(s,\epsilon^{-1/4})
 \le\frac{e^{1/6}\sqrt\pi}{2}
             \epsilon^{1/4}{\cal J}_R(s).
 \tag{LNR10}
\]
Smallness of the actual right side has not been proved. In particular J>=D, so a small fourth deficit alone supplies no such bound. No unproved comparison of epsilon with the critical standardized defect is used to choose a scale.

There is also a precise fixed-amplitude limitation. Since r<=1 and epsilon>=0,
\[
 {\cal B}^{\log}_R(s,u)\ge
     \left(\frac1u\int_0^u e^{-v^2}\,dv\right)D_R(s).
 \tag{LNR11}
\]
For each fixed u this coefficient is positive. Thus on EFNT's explicit A_c>0 branch this logarithmic certificate still diverges at every fixed s,u. In contrast to EFNR's retained quadratic factor, LNR11 has no asserted positive lower coefficient uniform in unbounded u. Allowing u to grow requires the actual fourth-error and inverse-loss conditions in LNR9; it is not a free improvement of the physical response.

## 5. Compatibility with the actual critical magnetic lower response

Write delta_R=(3C_R^2-E_cX_R^4)/(2C_R^2) and E_R(u)=m_c(h)/(h lambda_R). GFR26 and ordinary inhomogeneous-to-homogeneous field domination imply, for the same actual h,
\[
 E_R(u)\ge\frac1{1+\delta_Ru^2/3}.
\]
MCF13 applied to the interaction increment from beta_R to beta_c has row bound 6(beta_c-beta_R)=s/lambda_R. If s q_R<1, it gives E_R<=q_R/(1-sq_R), hence q_R>=E_R/(1+sE_R). If s q_R>=1 the latter lower bound is automatic. Therefore in both cases
\[
 q_R(s,u)\ge\frac1{1+s+\delta_Ru^2/3}.
 \tag{LNR12}
\]
This uses the actual homogeneous comparison, not a reversal of EFNR's upper estimate.

Combining LNR9 and LNR12 proves, whenever epsilon_R(s)u^4/6<=T and u>=2,
\[
 \boxed{\quad
 {\cal J}_R(s)\ge
   \frac{2e^{-T}}{\sqrt\pi}\,
        \frac{u}{1+s+\delta_Ru^2/3}.
 \quad}
 \tag{LNR13}
\]
For example, if u>=2 also satisfies epsilon u^4<=1 and delta_R u^2<=1, then
\[
 {\cal J}_R(s)\ge
 \frac{2e^{-1/6}}{\sqrt\pi(s+4/3)}\,u.
 \tag{LNR14}
\]
This is an original inverse-loss lower requirement, not the missing upper estimate. On a fixed-s family with both positive epsilon_R(s) and delta_R tending to zero, the finite choice u_R=min(epsilon_R(s)^{-1/4},delta_R^{-1/2}) tends to infinity and eventually is admissible. LNR14 then forces J_R to diverge at the displayed rate. If one parameter is zero, use any finite admissible u; no infinite field is substituted into a fixed-parameter proof.

## 6. Sources, scope and next task

The direct mathematical inputs are the adopted EFNR full-component identity and fixed-subcritical passage, GFR25–26's finite product/Jensen conversion, and MCF13's actual homogeneous coupling comparison. Their exact main and complete review bodies were fully read by this author in the current continuation's EFNR preparation; the identities and retained-versus-new reading ranges are separately recorded. Root authored EFNR and contributed to GFR, and cannot supply an independent review of this new manuscript.

The standard scalar inequality is credited as above. UC was read here only at its first 35 LF, headings and selected LF647–711 for bounded deduplication. The distinct Gaussian-output gluing note was only read at its first 35 LF and headings; it concerns observation-law densities, not the Gibbs field normalizer in LNR3. Neither selected reading is a whole source review or an additional premise. No repository-wide priority claim is made.

The new original-model task is an upper estimate on J_R, or on the sharper full Laplace row in LNR8, strong enough at an admissible amplitude to conflict with LNR12. The elementary finite bound in LNR7, and the lower requirement LNR13, do not provide it. No native parity-current law, changed source prior, hard-prediction quantity or infinite-volume likelihood replaces the specified positive two-current component. All scale and field schedules retain their explicit actual-model parameters.

No primary paper was newly imported for this draft, no mathematical program or received helper was executed, and no peer or frozen predecessor was edited. No original exponent, positive amplitude, full-mesh law, non-Gaussianity or OS/Möbius/SCT conclusion has been proved. The already paid correct-field-law-to-required-Schwartz-moments implication remains paid. This exact new text still requires its own complete nonauthor review.
