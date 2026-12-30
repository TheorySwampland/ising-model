# Observation-supported quadratic prediction and nearly complete source windows

Publication navigation: [batch report and post-freeze NC/NQ comparison](../../../../../../output/continuation-observation-supported-windows-2026-10-09.md) · [complete nonauthor review](../../../../mce/review-preparation/received-mpc/candidate/sources/review-observation-supported-quadratic-prediction-and-source-windows.md) · [four exact frozen originals](../../../../../observation-supported-window-intake/frozen-manuscripts.json). Only this navigation was added; frozen author/review text and historical status remain unchanged.

SWQ-v1. Ising 3.3.3, 2026-10-09 UTC. New author: coordinating /root. This is a new author manuscript requiring complete nonauthor review. No prospective reviewer has received or contributed this new proof. All existing author/reviewer objects, other units and concurrent same-unit streams remain unchanged.

The first result treats every deterministic signed source supported inside its actual observation set and dominated by the original Gaussian source. The normalization stays that of the original full source, even if the new target variance vanishes. Uniform prediction, centered conditional variance and quadratic even-response calibration hold at all finite strengths on the existing original SQ deficit-collapse branch. The second result returns to the unchanged full target: any deterministic observation window missing a vanishing fraction of its original source variance has the corresponding all-strength limits. Its explicit quadratic statistic predicts the supported part of the source; we do not substitute an unproved large-strength fourth-moment bound for the partial-window optimal predictor of the whole target.

## 1. Original model, branch and both target classes

Use the fixed critical zero-field free nearest-neighbor Ising state on Z^3. At every real R>=1 retain
\[
 w_x=e^{-|x|^2/(2R^2)},\quad W=\sum_x w_x,\quad
 X=\sum_xw_x\sigma_x,\quad V=EX^2,\quad
 \lambda=(G*w)_0,\quad q_x=w_x/\lambda,\quad S_x=\sqrt{q_x}\sigma_x.
 \tag{SWQ1}
\]
The full w, V, lambda and delta=-kappa_4(X)/(2V^2) are never recalibrated for a target or window. Write u_x=sqrt(lambda w_x), K=Cov(S), and kappa_R=lambda W/V. The existing all-real convolution/Schur/Gaussian-sum inputs give
\[
 0\preceq K\preceq Id,\qquad K\ge0\ {\rm entrywise},\qquad
 Ku\le u,\qquad 1\le\kappa_R\le\kappa_*<\infty.
 \tag{SWQ2}
\]
These are the WS/PAT calibrations explicitly restated and verified in AE2--3, not new decay estimates.

The asymptotic statements use exactly UT1's specified SQ branch with delta_R->0. In addition to the original calibrations, that input list includes the normalized covariance envelope
\[
 G(i,j)\le C(\lambda/W)\max\{1,(R/(1+|i-j|_\infty))^{3/2}\}
\]
and the original infrared bound G(i,j)<=C/(1+|i-j|_infty). No existence of a deficit-collapse branch, new scale selector, covariance limit, or all-real asymptotic conclusion is asserted. The input from the fully read UT4 is, for every fixed finite B,M,
\[
 \epsilon_R(B,M):=
 \sup_{\substack{|a_x|\le B w_x\\0\le D\le M Id}}
 \frac{\|E[X_a\mid O_D]-L_DX_a\|_2^2}{V}\longrightarrow0.
 \tag{SWQ3}
\]
Here D is deterministic, O_D is the original physical product Gaussian channel with rates q_xD_xx, and L_D is its actual closed linear projection. Pure-noise zero rates supply no information. UT's original-current, likelihood and scalar-continuation ancestry is inherited at that exact stated scope.

Let I be any deterministic finite or countable physical set, and let b be any deterministic real source with |b_x|<=w_x and b_x=0 off I. Both may depend on R and on each other, but not on sampled spins, currents, vacancies, outputs or native geometry. Put
\[
 B=X_b=\sum_xb_x\sigma_x,\quad V_b=EB^2,\quad
 O_I(t)=\sigma(Z_{t,x}:x\in I),\quad Z_{t,x}=\sqrt t S_x+N_x .
 \tag{SWQ4}
\]
The N_x are independent standard Gaussians independent of the original spins. The letter B in SWQ4 is a random target, distinct from the constant envelope argument of epsilon_R(B,M). No division by V_b occurs.

Write mu_b=E[B|O_I], P_b=E mu_b^2, Z_b=Var(B|O_I), H_b=Z_b-V_b and Q_b=E[B^2|O_I]-V_b. For K_I the compression to ell2(I), u_b=(b_x/sqrt(q_x))_(x in I), d_b=K_Iu_b, define the actual optimal linear predictor
\[
 \mathcal L_b(t,I)=\sqrt t\,\langle (Id+tK_I)^{-1}d_b,Z_{t,I}\rangle,\qquad
 p_b=E\mathcal L_b^2=t\langle d_b,(Id+tK_I)^{-1}d_b\rangle .
 \tag{SWQ5}
\]
All series are L2 series; a white-noise sample is not asserted to lie in ell2. At t=0 the predictions and Q_b,H_b vanish. Empty I and b=0 are included. Since |b|<=w, 0<=V_b<=V, 0<=p_b<=P_b<=V_b and ||u_b||^2<=lambda W.

Define deterministic suprema over all such (I,b) and all individual finite t>=0:
\[
 n_R^s=\sup\frac{P_b-p_b}{V},\quad
 h_R^s=\sup\frac{\operatorname{Var}H_b}{V^2},\quad
 a_R^s=\sup\frac{\|Q_b-(\mathcal L_b^2-p_b)\|_2^2}{V^2},\quad
 c_R^s=\sup\frac{|\kappa_4(\mathcal L_b)|}{V^2}.
 \tag{SWQ6}
\]
The supported-source theorem is
\[
 \boxed{n_R^s\to0,\quad h_R^s\to0,\quad
 a_R^s\le2h_R^s+C_{\kappa_*}\sqrt{n_R^s}\to0,\quad c_R^s\to0,}
 \tag{SWQ7}
\]
and consequently
\[
 \boxed{\sup_{I,b,t<\infty}
 \left|\frac{EQ_b^2}{V^2}-2\left(\frac{p_b}{V}\right)^2\right|
 \le C_{\kappa_*}\sqrt{a_R^s}+c_R^s\longrightarrow0.}
 \tag{SWQ8}
\]
Support in the observer, signed coefficient envelope, and original V are substantive parts of this theorem. No normalized Binder defect for B or uniform positive V_b/V is required.

## 2. Compact-strength fourth tensors for all supported targets

For finite I set
\[
 \mathcal T_b(t;I)=\frac1{6V}E\sum_{i,j,k\in I}
 |\kappa_4(B,S_i,S_j,S_k\mid O_I(t))|^2,\qquad
 \Theta_R(T)=\sup_{I\ {\rm finite},\,|b|\le w,\,\operatorname{supp}b\subset I,\,0\le t\le T}
 \mathcal T_b(t;I).
 \tag{SWQ9}
\]
Triples are ordered, including all physical repeats.

We reconstruct the needed envelope extension of the existing PAT/WTC transfer rather than treating IFP17's omitted-source error as zero for a full target. Fix h=1/2, t>0 and rho=t+h. Put ell=(Id+tK_I)^(-1)d_b and B^*=B+h ell dot S_I. Under the true stronger record Z_rho=sqrt(rho)S_I+N, let g=E[B^*|Z_rho]-L_rho B^*. WTC8--10 proves, for this bounded signed target and this same physical record,
\[
 \mathcal T_b(t;I)\le384\,\|g\|_2^2/V.
 \tag{SWQ10}
\]
Its actual reverse density, positive-curvature constant h/[rho(1-h)], three centered derivative inequalities and factor 6/[h^3(1-h)^3] are retained. This is a use of the fully read WTC reconstruction, not a reference-Gaussian density or a cumulant-sign assertion at mixed fields.

For T>0 use the already established PAT/AE resolvent polynomial
\[
 P_{n,t}(z)=\frac1{1+t}\sum_{j=0}^n
 \left(\frac t{1+t}\right)^j(1-z)^j,\qquad
 \eta_T=\frac T{1+T},\qquad
 \sup_{0\le z\le1}|P_{n,t}(z)-(1+tz)^{-1}|\le\eta_T^{n+1}.
 \tag{SWQ11}
\]
Because K_I^2<=K_I, ||d_b||^2<=V_b<=V. Let B_n^*=B+h[P_{n,t}(K_I)d_b] dot S_I. Its difference from B^* has L2 norm at most h eta_T^(n+1)sqrt(V). Moreover |u_b|<=u_I, K_Iu_I<=u_I, and
\[
 |(Id-K_I)^j d_b|\le (Id+K_I)^j K_I|u_b|\le2^j u_I.
\]
Thus the deterministic physical coefficients of B_n^* are supported in I and bounded in absolute value by B_n w, where B_n=1+h(2^(n+1)-1). No bound for the exact unbounded-strength resolvent is claimed here.

The difference between the full observation projection and its linear subprojection is an orthogonal projection. Replace B^* by B_n^* inside that residual projection, use its contraction, then use SWQ3 at D=(t+h)1_I. Uniformly for 0<t<=T,
\[
 \|g\|_2^2/V
 \le2\epsilon_R(B_n,T+1/2)+2h^2\eta_T^{2n+2},\qquad
 \Theta_R(T)\le768\epsilon_R(B_n,T+1/2)+192\eta_T^{2n+2}.
 \tag{SWQ12}
\]
Finite Gaussian-mixture continuity passes the inequality to t=0. First fix T,n, then take the original scale branch, then n->infinity. Therefore Theta_R(T)->0 for every fixed T. No n(R), rate in delta, adaptive target or fresh branch was used. The polynomial/envelope method and reverse transfer remain credited to PAT/AE and WTC; this paragraph supplies the supported signed-target uniformity needed here from UT's actual envelope theorem.

## 3. Supported target scalar and centered-variance tails

For t>0 the observable linear statistic
\[
 \widehat B_t=t^{-1/2}\sum_{i\in I}\frac{b_i}{\sqrt{q_i}}Z_{t,i}
 =B+t^{-1/2}\sum_{i\in I}\frac{b_i}{\sqrt{q_i}}N_i
\]
has independent-noise error sum_I b_i^2/(q_it). Hence
\[
 0\le P_b-p_b\le V_b-p_b\le\frac{\lambda W}{t},\qquad
 n_R^s\le\max\{\epsilon_R(1,T),\kappa_*/T\}.
 \tag{SWQ13}
\]
The compact part uses SWQ3 with the supported b itself. This support condition is exactly what makes the high-strength estimator available despite missing observation sites.

The finite arbitrary-real-field DSS ceiling, in the original scope reconstructed in IFP and AE, gives
\[
 0\le\operatorname{Cov}_h(S_I)\preceq Id,\qquad
 0\le\operatorname{Var}_h(B)
 \le |b|^{\mathsf T}G|b|\le V.
 \tag{SWQ14}
\]
The operator inequality follows from the absolute-vector quadratic bound and ||K_I||<=1. It is not the false Loewner inequality Cov_h(S)<=K. For a signed B the variance ceiling in SWQ14 is V, not V_b.

IFP15 supplies the actual finite-output Poincare constant C_1(t)=(e^(2t)-1)/(2t), continuously one at zero. H_b is even in the output, so each first derivative is odd and has mean zero. IFP16's two applications and exact differentiation give
\[
 \operatorname{Var}H_b
 \le C_1(t)^2t^2 E\sum_{i,j\in I}
 |\kappa_4(B,B,S_i,S_j\mid O_I)|^2
 \le6t^2 C_1(t)^2\lambda W V\,\mathcal T_b(t;I).
 \tag{SWQ15}
\]
For the last inequality expand the second B slot as sum_(k in I)u_(b,k) S_k and apply Cauchy--Schwarz with ||u_b||^2<=lambda W. This is an exact observed-source expansion. There is no omitted-source term; no analogous zero tail is asserted for the unchanged full X when I is partial.

Pointwise 0<=Z_b<=V, so Var H_b/V^2<=E Z_b/V=(V_b-P_b)/V<=kappa_R/t. Consequently
\[
 h_R^s\le\max\{6T^2 C_1(T)^2\kappa_*\,\Theta_R(T),\kappa_*/T\}.
 \tag{SWQ16}
\]
Together with SWQ12--13, first R and then T prove n_R^s,h_R^s->0. Exponentially growing Poincare constants are used only at fixed T; the scalar tail pays the unbounded range.

## 4. Sixth moments and fourth-cumulant calibration on the same record

AE10--13's finite-field argument applies on the compressed observer. For every signed a in ell2(I), a dot S_I is centered subGaussian with proxy ||a||^2. B is centered subGaussian with proxy V by SWQ14, and conditional Jensen gives that same proxy for mu_b. Physical coefficients sqrt(q_i)a_i are summable at fixed R, because sum q<infinity.

Set beta_t=(Id+tK_I)^(-1)K_Iu_b. The signal and noise terms in mathcal L_b=t beta_t dot S_I+sqrt(t) beta_t dot N are independent. Its proxy is
\[
 (t^2+t)\|\beta_t\|^2\le\|u_b\|^2\le\kappa_*V,
 \qquad\frac{t(t+1)k^2}{(1+tk)^2}\le1\quad(0\le k\le1).
 \tag{SWQ17}
\]
The source is supported, so d_b=K_Iu_b is the exact vector. Thus all required fourth and sixth moments of B, mu_b and mathcal L_b are bounded by constants times V^2 and V^3, uniformly over I,b,R and finite t. No coordinate-count or spin trace factor enters.

The exact identity is Q_b=(mu_b^2-P_b)+(H_b+P_b), with EH_b=-P_b. Repeating AE's paid square estimate on this same law,
\[
 E|\mu_b^2-\mathcal L_b^2|^2
 \le \{E|\mu_b-\mathcal L_b|^2\}^{1/2}
       \{E(|\mu_b|+|\mathcal L_b|)^6\}^{1/2}
 \le C_{\kappa_*}V^2\sqrt{n_R^s}.
 \tag{SWQ18}
\]
Centering contracts L2. Combining with h_R^s proves the asserted a_R^s bound in SWQ7.

For completeness the uniform fourth-cumulant proof also needs the supported vector, not just SWQ18. On 0<=t<=T approximate t beta_t by tP_(n,t)(K_I)K_Iu_b. Its norm error is at most T eta_T^(n+1)sqrt(V), while its physical coefficients have absolute value at most D_(n,T)w, D_(n,T)=T(2^(n+1)-1), by the same entrywise induction as SWQ11--12. The old zero-field all-label Lebowitz sign, including repeated indices, gives
\[
 |\kappa_4(\hbox{approximating spin linear form})|
 \le2D_{n,T}^4\delta_R V^2.
 \tag{SWQ19}
\]
Keep the original independent Gaussian noise term unchanged. It has zero fourth cumulant. The signed-direction proxy bounds the difference in L4 by C T eta_T^(n+1)sqrt(V); the exact predictor has a uniform L4 bound by SWQ17, and its approximation inherits a bound independent of n by the triangle inequality. Factoring fourth powers and squared second moments therefore gives
\[
 \sup_{I,b,\,0\le t\le T}|\kappa_4(\mathcal L_b)|/V^2
 \le2D_{n,T}^4\delta_R+C_{T,\kappa_*}\eta_T^{n+1}.
 \tag{SWQ20}
\]
The same all-label sign gives |kappa_4(B)|<=2delta_R V^2 for every signed |b|<=w after taking absolute coefficient products. It does not claim kappa_4(B)<=0 for signed b.

For t>T, SWQ13 and the uniform sixth moments show
\[
 |E\mathcal L_b^4-EB^4|/V^2\le C_{\kappa_*}t^{-1/2},\qquad
 |p_b^2-V_b^2|/V^2\le2\kappa_*/t.
\]
Hence
\[
 \sup_{I,b,\,t>T}|\kappa_4(\mathcal L_b)|/V^2
 \le2\delta_R+C_{\kappa_*}(T^{-1/2}+T^{-1}).
 \tag{SWQ21}
\]
First R at fixed n,T, then n, then T proves c_R^s->0. Finally Var(mathcal L_b^2)=2p_b^2+kappa_4(mathcal L_b); the uniform fourth moments bound both ||Q_b||_2/V and ||mathcal L_b^2-p_b||_2/V. Norm comparison with a_R^s proves SWQ8.

These are the AE spectral-moment and polynomial arguments at the exact supported-source interface. Their mechanisms are credited; the result newly has all deterministic partial sets and signed supported targets, with fixed full-source normalization and explicit same-branch proof.

## 5. Return to the unchanged full target through its missing source variance

For a deterministic I now set B=X^I=sum_(i in I)w_i sigma_i and
\[
 r_R(I)=\operatorname{Var}(X-X^I)/V.
 \tag{SWQ22}
\]
Let tilde L=mathcal L_(w1_I), tilde p=E tilde L^2. For the unchanged full target write mu=E[X|O_I], P=E mu^2, H=Var(X|O_I)-V, Q=E[X^2|O_I]-V, and let L and p be the actual optimal linear predictor of X and its variance on that same partial record. In general L and tilde L are different.

All source comparisons below occur under this one fixed O_I. Orthogonal projection and its contraction give
\[
 0\le(P-p)/V\le(\sqrt{n_R^s}+\sqrt{r_R(I)})^2,\qquad
 |p-\widetilde p|/V\le2\sqrt{r_R(I)}.
 \tag{SWQ23}
\]
For the first bound use the supported predictor tilde L as a competitor for the full posterior mu, and split mu-tilde L into its supported residual and E[X-X^I|O_I]. For the second compare the two linear projections of X and X^I, whose L2 norms are each at most sqrt(V).

The nonnegative sources X-X^I and X+X^I have variances at most rV and 4V. Their zero-field fourth moments are at most three times squared variance by the original all-label Lebowitz inequality. Cauchy--Schwarz thus gives
\[
 \operatorname{Var}(X^2-(X^I)^2)
 \le E[(X-X^I)^2(X+X^I)^2]\le12r_R(I)V^2.
\]
Conditional expectation and centering contract L2, so
\[
 \|Q-Q_{w1_I}\|_2/V\le\sqrt{12r_R(I)},\qquad
 \frac{\|Q-(\widetilde L^2-\widetilde p)\|_2^2}{V^2}
 \le2a_R^s+24r_R(I).
 \tag{SWQ24}
\]
The difference of the two conditional variances is the difference of these two conditional second moments minus the difference of the squared conditional means. The latter has the same sqrt(12r)V bound, by conditional Jensen for fourth moments and Cauchy--Schwarz. Centering again contracts. Therefore
\[
 \sqrt{\operatorname{Var}H}/V\le\sqrt{h_R^s}+4\sqrt{3r_R(I)},\qquad
 \operatorname{Var}H/V^2\le2h_R^s+96r_R(I).
 \tag{SWQ25}
\]

For every prescribed deterministic epsilon_R->0, take the suprema over all deterministic I with r_R(I)<=epsilon_R and all finite strengths. SWQ23--25 prove full-target nonlinear-minus-linear vanishing, centered-Hessian vanishing, and the explicit quadratic approximation
\[
 \boxed{\sup_{\substack{I:\,r_R(I)\le\epsilon_R\\t<\infty}}
 \frac{\|Q-(\widetilde L^2-\widetilde p)\|_2^2}{V^2}
 \le2a_R^s+24\epsilon_R\longrightarrow0.}
 \tag{SWQ26}
\]
The energy calibration can use the original full-target linear explained variance p:
\[
 \boxed{\sup_{\substack{I:\,r_R(I)\le\epsilon_R\\t<\infty}}
 \left|\frac{EQ^2}{V^2}-2(p/V)^2\right|
 \le C_{\kappa_*}\sqrt{2a_R^s+24\epsilon_R}
       +c_R^s+8\sqrt{\epsilon_R}\longrightarrow0.}
 \tag{SWQ27}
\]
Indeed ||Q||_2<=sqrt(2)V by the positive full-source fourth moment, the centered tilde L square has bounded norm, and |p^2-tilde p^2|/V^2<=4sqrt(r). No comparison between conditionings on different windows was used.

## 6. An all-real large-strength reconstruction bound without deficit collapse

There is also a direct finite-strength bound for the unchanged full target that does not invoke SWQ3 or delta_R->0. At t>0 the actual partial-record statistic
\[
 Y_{t,I}=t^{-1/2}\sum_{i\in I}\sqrt{\lambda w_i}\,Z_{t,i}
 =X^I+N_{v_I(t)},\quad
 n_I(t)=v_I(t)/V=\lambda\sum_{i\in I}w_i/(Vt),\quad e_I(t)=r_R(I)+n_I(t)
\]
uses independent centered Gaussian noise N_v of variance v. The missing-source spin term and this noise are independent. Therefore
\[
 (V-p)/V\le e_I(t),\qquad
 \operatorname{Var}H/V^2\le E\operatorname{Var}(X|O_I)/V\le e_I(t).
 \tag{SWQ28}
\]
Furthermore X-Y=(X-X^I)-N_v and X+Y=(X+X^I)+N_v each have nonpositive fourth cumulant: their spin sources are nonnegative and the added independent Gaussian has zero fourth cumulant. Their variances are e_I(t)V and at most (4+n_I(t))V. Cauchy--Schwarz, without assuming the two variables are independent, yields
\[
 \boxed{\frac{\|(X^2-V)-(Y_{t,I}^2-EY_{t,I}^2)\|_2^2}{V^2}
 \le3(4+n_I(t))e_I(t),\qquad
 0\le2(1-\delta_R)-EQ^2/V^2\le3(4+n_I(t))e_I(t).}
 \tag{SWQ29}
\]
The first centered norm is Var(X^2-Y^2) and is bounded by E(X-Y)^2(X+Y)^2. The second inequality uses the optimal L2 projection Q of X^2-V, with the observable centered Y square as a competitor. This proves actual high-strength raw-even reconstruction with the original source, rather than deducing it from a small error in linear prediction alone. In particular
\[
 |EQ^2/V^2-2(p/V)^2|
 \le2\delta_R+(16+3n_I(t))e_I(t),
 \tag{SWQ30}
\]
because 0<=p/V<=1 and 1-p/V<=e_I(t). The displayed bounds are valid at each real R and every t>0, even when e is not small. They do not define a channel at infinite strength.

## 7. Countable observers, geometric windows and the exact remaining boundaries

All initial finite-field/current inputs are applied in genuine finite free spin boxes, with fixed original q and final source normalization; then the actual original spin marginal and finite fields are passed to their free limit. Deterministic summable coefficient tails restore the intended target. No finite-volume normalizer is silently exchanged for a new target variance.

For fixed R and finite t, increasing finite J inside a countable I gives actual conditional expectations of any fixed bounded target and its square in L2. For changing supported targets b1_J, the omitted target has deterministic sup norm tending to zero. Thus mu,H,Q pass in L2 to the claimed countable-record objects. The finite linear coefficients converge strongly in ell2: K_J and u_(b,J) converge strongly, their resolvents are uniformly bounded by one and satisfy the resolvent identity, so SWQ5 passes to the actual closed linear span. Its signal/noise series converge in L2 using K<=Id and independent noises.

For tensors use WTC16's actual conditional-increment/partition completion for a fixed summable target, with 26/75 constants and sum_I q<infinity at fixed R. A changing target b1_J adds only its deterministic summable tail in the same fourth-cumulant partition bound. This proves strong convergence to the tensor conditioned on O_I, and passes every finite-I inequality before a scale limit or strength supremum. In particular the finite compact Theta_R(T) ceiling applies to each countable I. The uniform proxy bounds also give the fourth/sixth moment passages when used; no white-noise ell2 sample or infinite-dimensional diffusion is invoked.

For the full target, positivity gives r_R(I)<=kappa_R sum_(I^c)w/W. The explicit WTC17 Gaussian tail therefore shows that every deterministic set containing a cube of radius L_R with L_R/R->infinity satisfies the criterion of SWQ26--27. The spatial rate need not be compared with the deficit rate. A fixed macroscopic cube need not have r_R(I)->0; sending its macroscopic radius to infinity is a separate limit. A microscopic plane does not meet this missing-source criterion.

Every supremum above is over deterministic expected errors at individual finite strengths. It includes predetermined finite t_R tending arbitrarily fast to infinity, but not output-selected times/sets, a pathwise maximum, a hard native record, or a law conditioned first on hard spins. SWQ7--8 for signed supported targets do not imply an all-strength result for every full-source target observed only on an arbitrary small set.

Most particularly, the quadratic in SWQ26 is the square of the supported-target predictor tilde L. The proof does not identify it with the square of the full-target optimal partial-record predictor L. Their L2 distance is at most sqrt(rV), but that fact alone would not pay the L2 distance between their squares. SWQ17 uses d_b=K_Iu_b with b supported; the full-target vector is P_IKu and generally differs from K_Iu_I. We have not asserted a uniform sixth-moment bound for that latter unbounded-strength predictor. The energy calibration SWQ27 nevertheless uses its exact explained variance p by the paid SWQ23 norm comparison.

A legitimate subsequent conditioning or source-independent garbling of the actual record preserves SWQ26 by conditional-expectation contraction, leaving the conditional quadratic as it stands. This is not a small bound on an arbitrary allocation quotient, an independent-bit Wick rule, a WA0 spatial coefficient, a relative tensor budget, a positive odd-spin response floor, or a positive Binder defect. The original fixed-power, full-real-mesh, non-Gaussian conformal scaling-limit goal remains OPEN.

## 8. Source credit, authorship and author self-check

The new derivation consists of the uniform supported signed-target extension SWQ9--16, its all-strength scalar/even combination SWQ7--8, the same-record source-variance transfer SWQ23--27, and the direct original quadratic reconstruction SWQ28--30. These are composed from the exact existing UT envelope theorem, WTC reverse transfer/completion, IFP finite-output Poincare, and AE spectral/sixth-moment/cumulant mechanisms. The older full-bulk AE theorem and WTC full-target tensor window theorem retain their own contributions; no exhaustive literature or repository-wide novelty claim is made.

The sole new author is this coordinating root. Root previously coauthored UT; that role is not an independent review of UT. Retained_profile_continuation authored WTC and coauthored UT; NI authored IFP and previously independently reviewed UT/WTC. Foundation_audit is the different sole AE author, and new_unit_intake its complete nonauthor reviewer. The root label occurring in the parallel AE history is not used to assign this new SWQ proof to its author or reviewer. No prospective SWQ reviewer received this derivation before the author pair froze.

Before this freeze root completely read six exact canonical objects: UT296, its review356, WTC188, IFP249, AE273 and its review112, totaling 1474 LF. Actual whole source bodies, identities and fixed path bindings are recorded in the companion ledger. This is not a fresh whole review of PAT/PFT/RH/DX/SHF/WS ancestry or the external DSS/Lebowitz primary literature. The precise finite arbitrary-field input, all-label zero-field sign, same SQ hypotheses and completion interfaces are retained from the fully read source proofs.

Author self-check reconstructed SWQ1--30 and every unnumbered estimate, including: signed versus nonnegative variance ceilings; no division by V_b; source support in the exact resolvent vector; h=1/2 constants 384/768/192; target-dependent but deterministic polynomial coefficients; all-label repeated-index cumulants; no raw-even vanishing claim; difference of full/linear projections; two different partial-window linear predictors; the 12r/24r/96r source-transfer constants; shared Gaussian noise in SWQ29; all zero-time and empty-set cases; and the ordered finite-box/source/observer/scale/n/T limits. No mathematical program, numerical integration, simulation, enumeration or received helper was executed. Only self-written metadata identity calculations and new author orphan objects are used. This self-check is not an independent review.

Fixed sources (the same exact blobs are also bound at the actual complete published tree of commit 5529b376b2298f489d2c5f0fec5fdd0cb1dcb665):

- [UT](https://github.com/TheorySwampland/ising-model/blob/2bd4c2b930c9c569578b71212c6008ee6e812621/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/gaussian-enveloped-target-prediction.md)
- [UT complete review](https://github.com/TheorySwampland/ising-model/blob/2bd4c2b930c9c569578b71212c6008ee6e812621/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-gaussian-enveloped-target-prediction.md)
- [WTC](https://github.com/TheorySwampland/ising-model/blob/2bd4c2b930c9c569578b71212c6008ee6e812621/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/source-tail-posterior-tensors-in-partial-windows.md)
- [IFP](https://github.com/TheorySwampland/ising-model/blob/2bd4c2b930c9c569578b71212c6008ee6e812621/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/innovation-flow-poincare-and-centered-source-variance.md)
- [AE](https://github.com/TheorySwampland/ising-model/blob/2bd4c2b930c9c569578b71212c6008ee6e812621/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/all-strength-even-quadratic-prediction.md)
- [AE complete review](https://github.com/TheorySwampland/ising-model/blob/2bd4c2b930c9c569578b71212c6008ee6e812621/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-all-strength-even-quadratic-prediction.md)
