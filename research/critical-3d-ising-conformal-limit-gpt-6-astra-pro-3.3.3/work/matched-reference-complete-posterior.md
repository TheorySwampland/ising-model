# Complete SQ posterior gain from a matched Gaussian reference and a stronger experiment

Adopted in Ising 3.3.3, batch 46, after the [complete nonauthor review](review-matched-reference-complete-posterior.md), with no mathematical-body changes. Historical scratch status is retained. Its fixed-positive-strength, same-SQ, original-positive-source Binder-vanishing consequence is precise; it is not the original separating-boundary/all-bounded-Lipschitz CP17 statement. [Source scope](../input/matched-reference-source-audit.md) and [Gaussian hypercontractivity proof](../input/matched-reference/hypercontractivity-source.md).

2026-10-08 UTC. Ising 3.3.3. New coordinator/root candidate, awaiting complete independent review. This manuscript does not claim the original non-Gaussian conformal limit. It proves a candidate full-posterior implication on the already fixed SQ scales; the positive critical amplitude and the rest of the original target remain separate.

Contribution record: the native/reflection investigator supplied the new matched-reference Fisher anchor, Hessian bound, tilted-moment propagation and triangle-trace idea in contemporaneous messages, and is independently writing that theorem. The coordinator independently reconstructed that entire argument and developed the stronger-precision Gaussian coupling, its exact residual correction, and the fixed-degree cumulant composition below. The old-unit investigator checked the already published FO18/FO22 interface without participating in this new Gaussian argument. A complete nonparticipating review is required before adoption. The proof is written out here rather than treating any candidate status as a premise.

## MP1. Statement and exact scale

Retain the prescribed infinite free, zero-field, nearest-neighbor critical Ising law on the cubic lattice and exactly the existing SQ radii. Put
\[
w_x=e^{-|x|^2/(2R^2)},\quad
W=\sum_xw_x,\quad \lambda=\sum_xw_xG(0,x),\quad
X=\sum_xw_x\sigma_x,\quad V=EX^2,\quad
\delta=-\kappa_4(X)/(2V^2).
\tag{MP1}
\]
The used SQ conclusions are \(V\asymp W\lambda\), \(W\asymp R^3\), \(G*w\le\lambda\), the global normalized \(3/2\) covariance envelope, and the published fixed-order FO18/FO22 bounds. No different scale selector or Gaussianizing subsequence is silently intersected with SQ.

Observe the complete Gaussian channel with diagonal precision \(s_x=\alpha w_x/\lambda\), or its matched complete erasure channel with independent probabilities \(\pi_x=s_x/(1+s_x)\). Let \(P_G,P_E\) denote the squared norms of their complete posterior means. With \(A=\sqrt S G\sqrt S\) and \(f=E[X\sqrt S\sigma]\), the common deterministic linear score is
\[
q=f^\top(I+A)^{-1}f.
\]
For a fixed sufficiently small \(\alpha_0>0\), the claimed estimate is: for every fixed \(m\ge2\), every SQ radius in the published tail, and all \(0<\alpha\le\alpha_0\),
\[
\frac{P_G-q}{\alpha^3V}
\le C_m\delta^{1/(m+1)}
+C\alpha^{-2}(2/3)^{2m},
\tag{MP2}
\]
\[
\frac{P_E-q}{\alpha^3V}
\le C_m\delta^{1/(m+1)}
+C\alpha^{-2}(2/3)^{2m}
+C\frac{\sqrt{1+\log R}}{\alpha R}.
\tag{MP3}
\]
Constants \(C_m\) may depend on the fixed degree; \(C,\alpha_0\) do not. In particular for each fixed \(0<\alpha\le\alpha_0\), on any subsequence of this same SQ list with \(\delta_R\to0\), both normalized complete excesses tend to zero. One first fixes m, takes the indicated scale limit, and then sends m to infinity. No rate for \(\delta_R\) and no growing-degree estimate is required.

The infinite-record conclusions are reached only after the finite experiments and ordered limits below. Until the new proof is reviewed, MP2–MP3 are candidates, not published conclusions.

## MP2. Finite channels and the matched score identity

Start with a finite zero-field ferromagnetic pair-Ising law, a finite observation set I, and a nonnegative finite spin-linear X. Omit zero precisions. Write \(u=\sqrt S\sigma\), \(A=Euu^\top\succeq0\), \(\kappa=\|A\|<1\), \(C=I+A\), \(Y=u+Z\), and \(Z\sim N(0,I)\). Let p be the density of Y and Q the density of \(N(0,C)\). In whitened coordinates \(z=C^{-1/2}Y\), set
\[
\nu(z)=\frac{p(C^{1/2}z)}{Q(C^{1/2}z)},\qquad h=\log\nu,\qquad d\gamma=N(0,I).
\tag{MP4}
\]
Thus \(E_\gamma\nu=1\). The actual posterior spin means are denoted \(m_i(Y)=E[\sigma_i\mid Y]\).

The finite likelihood changes only the external fields, because \(\sigma_i^2=1\) and the precision is diagonal. The original finite DSS covariance envelope gives
\[
0\le \operatorname{Cov}(\sigma_i,\sigma_j\mid Y)\le G_{ij}.
\tag{MP5}
\]
It is an entrywise statement. No Loewner assertion \(\operatorname{Cov}_Y\preceq G\) is made.

Gaussian differentiation gives the exact score in unwhitened coordinates:
\[
\nabla_Y\log(p/Q)=\sqrt S\,m(Y)-AC^{-1}Y.
\tag{MP6}
\]
The cross covariance of \(\sqrt S\,m(Y)\) and Y is A, so \(AC^{-1}Y\) is its best linear predictor. Therefore its squared score norm under p is
\[
J(p\Vert Q)=\sum_{i\in I}s_iP_i-\operatorname{tr}(A^2C^{-1}),
\qquad P_i=E[m_i(Y)^2].
\tag{MP7}
\]

Run the Gaussian observations from zero precision to S by independent Brownian channels. For target \(\sigma_i\), the filtering martingale identity is
\[
\frac{d}{dt}E[m_i(t)^2]
=\sum_{j\in I}s_j E[\operatorname{Cov}_t(\sigma_i,\sigma_j)^2].
\]
For clarity, the posterior martingale satisfies \(dm_i=\sum_j\sqrt{s_j}\operatorname{Cov}_t(\sigma_i,\sigma_j)dW_j\) with independent innovation Brownian motions; Itô isometry gives the display. At t=0 its mean is zero. Applying MP5 at every t and integrating yields \(P_i\le\sum_js_jG_{ij}^2\). Multiplying by \(s_i\), summing, and using MP7 proves
\[
0\le J(p\Vert Q)\le
\operatorname{tr}(A^2)-\operatorname{tr}(A^2C^{-1})
=\operatorname{tr}(A^3C^{-1})
\le \operatorname{tr}A^3.
\tag{MP8}
\]
In whitened coordinates this implies
\[
E_\gamma[\nu|\nabla h|^2]\le(1+\kappa)\operatorname{tr}A^3.
\tag{MP9}
\]
The covariance-square trace has canceled. This cancellation is at the level of the actual complete score, not a Gaussian-prior replacement.

## MP3. Matched positive and inverse likelihood moments

Put \(B_Y=\sqrt S\operatorname{Cov}_Y(\sigma)\sqrt S\). It is PSD and, by MP5 and the nonnegative entries of A, for any real v,
\[
v^\top B_Yv\le |v|^\top A|v|\le\kappa\|v\|^2.
\]
Consequently \(0\preceq B_Y\preceq\kappa I\). Direct differentiation in the whitened coordinates gives
\[
\nabla^2h=C^{1/2}B_YC^{1/2}-A.
\]
Its lower bound is \(-A\succeq-\kappa I\). Its upper bound is
\(\kappa C-A=\kappa I-(1-\kappa)A\preceq\kappa I\). Hence
\[
\|\nabla^2h\|\le\kappa.
\tag{MP10}
\]
Both h and the reference density are even, so \(\nabla h(0)=0\). Thus all differentiations below are justified by quadratic growth and Gaussian domination on a strict interval.

Fix \(K\ge1\) with \(K\kappa<1\), and let
\[
\phi(t)=\log E_\gamma e^{th},\quad
d\gamma_t=e^{th-\phi(t)}d\gamma,\quad
M_t=E_t|\nabla h|^2,\quad -K\le t\le K.
\]
The potential of \(\gamma_t\) has Hessian at least \(cI\), \(c=1-K\kappa>0\). Its Poincare inequality is
\(\operatorname{Var}_t F\le c^{-1}E_t|\nabla F|^2\).
This is the same finite strongly convex inequality proved in GLM: its Langevin semigroup contracts gradients by \(e^{-ct}\); integrating the derivative of its second moment gives the factor \(1/c\). Smooth truncation gives the polynomial-growth functions used here.

Differentiating \(M_t\), applying that inequality twice and using MP10,
\[
|M_t'|
=|\operatorname{Cov}_t(|\nabla h|^2,h)|
\le \frac{2\kappa}{c}M_t.
\]
The anchor at t=1 is MP9. Thus throughout the interval
\[
M_t\le (1+\kappa)e^{2\kappa(K+1)/c}\operatorname{tr}A^3,
\qquad
0\le\phi''(t)\le C_{K,\kappa}\operatorname{tr}A^3.
\tag{MP11}
\]
Because \(\phi(0)=\phi(1)=0\), subtracting an appropriate multiple of \(t(t-1)/2\) and using concavity outside [0,1] gives, for \(1\le q\le K\) and \(0\le r\le K\),
\[
E_\gamma\nu^q\le
\exp\{C_{K,\kappa}q(q-1)\operatorname{tr}A^3/2\},
\quad
E_\gamma\nu^{-r}\le
\exp\{C_{K,\kappa}r(r+1)\operatorname{tr}A^3/2\}.
\tag{MP12}
\]
No all-r inverse moment assertion is made at a fixed nonzero \(\kappa\). The strict bound \(K\kappa<1\) suffices for every use here. In particular the reference change is not justified by multiplying an unweighted L2 tail by a finite inverse moment.

## MP4. The triangle trace on the original SQ scales

For the original calibration \(s_i=\alpha w_i/\lambda\), including any finite window, \(\kappa\le\alpha\). The SQ covariance estimate can be written
\[
G(x,y)\le C\frac{\lambda}{W}k_R(x,y),
\qquad
k_R(x,y)=\max\{1,[R/(1+|x-y|)]^{3/2}\}.
\]
With \(\mu_x=w_x/W\), the mass of a ball of radius r at most R is at most \(C[(r+1)/R]^3\). Therefore
\[
\operatorname{tr}A^3
=(\alpha/\lambda)^3\sum_{i,j,k}w_iw_jw_kG_{ij}G_{jk}G_{ki}
\le C\alpha^3\int k_R(i,j)k_R(j,k)k_R(k,i)\,d\mu^3
\le C\alpha^3.
\tag{MP13}
\]
The final finite triangle integral follows from the proved FO fractional-graph lemma: two-vertex clusters have internal exponent \(3/2<3\), and the three-vertex cluster has exponent \(9/2<6\). For an elementary check, put the largest pair distance in a dyadic bin r and the smallest in s at most r; the two large edges have comparable lengths. Their kernel product costs at most \((R/r)^3(R/s)^{3/2}\), while the two free locations have mass at most \(C(r/R)^3(s/R)^3\). Summing \(C(s/R)^{3/2}\) over the nested dyadic bins is finite. All distances at least R use one free bin, and the innermost bin includes every physical coincidence. This argument is uniform in the fixed root before its final averaging.

Finite-free covariance domination gives MP13 before outer exhaustion, with the prescribed infinite-state w and lambda. A fixed multiple \(\rho S\) has \(\operatorname{tr}(\rho A)^3\le C\rho^3\alpha^3\). Thus MP12 supplies uniform fixed matched-reference moments at fixed small alpha, with no logarithmic strength shrinkage.

## MP5. Coupling a stronger original channel to the weaker one

Fix \(\rho=4\); all notation A,u,f without a subscript refers to the weaker precision S. Put
\[
C_\rho=I+\rho A,\qquad
Y_\rho=\sqrt\rho\,u+Z_\rho,\qquad
z_\rho=C_\rho^{-1/2}Y_\rho,\qquad
\bar f_\rho=\sqrt\rho\,C_\rho^{-1/2}f.
\]
Obtain the weaker observation by
\(Y_1=\rho^{-1/2}Y_\rho+\sqrt{1-\rho^{-1}}\,Z'\),
where \(Z'\) is independent standard Gaussian. Conditional on the spins this is exactly the original weaker diagonal Gaussian experiment.

Let
\[
M=\rho^{-1/2}C_1^{-1/2}C_\rho^{1/2},
\quad
M^2=\frac{I+\rho A}{\rho(I+A)},
\quad
z_1=Mz_\rho+\zeta,
\quad
\zeta\sim N(0,I-M^2).
\tag{MP14}
\]
All matrix factors commute and M is symmetric. This same Markov kernel sends standard Gaussian reference for \(z_\rho\) to standard Gaussian reference for \(z_1\).

Write \(\Gamma_M F(z)=E[F(Mz+(I-M^2)^{1/2}Z)]\), the corresponding reference conditional-expectation operator. Let \(\nu_\rho\) be the matched likelihood, \(n_\rho=\nu_\rho E[X\mid z_\rho]\), and
\[
g_\rho(z)=E[X\mid z_\rho=z]-\bar f_\rho^\top z,
\qquad r_\rho=\nu_\rho g_\rho.
\]
Then \(\nu_1=\Gamma_M\nu_\rho\), \(n_1=\Gamma_M n_\rho\), and \(M\bar f_\rho=\bar f_1\). Gaussian integration by parts in the conditional reference gives the exact vector identity
\[
\Gamma_M(z\nu_\rho)
=Mz\,\Gamma_M\nu_\rho+(I-M^2)\Gamma_M\nabla\nu_\rho.
\]
Subtracting the weak linear predictor therefore yields
\[
r_1=\Gamma_M B_\rho,\qquad
B_\rho=r_\rho+a_\rho^\top\nabla\nu_\rho,\qquad
a_\rho=(I-M^2)\bar f_\rho.
\tag{MP15}
\]
The gradient correction is essential. Strong and weak matched residuals do not commute with the channel by themselves. All these identities use the original spin target and the same two diagonal experiments.

## MP6. Uniform L2 budget for the stronger comparison function

DSS for the positive linear target gives each component of its posterior gradient in Y coordinates between zero and the corresponding component of \(\sqrt\rho f\). Hence
\[
\operatorname{Lip}(g_\rho)
\le [\sqrt{1+\rho\kappa}+1]\sqrt\rho\,\|f\|.
\tag{MP16}
\]
The joint covariance inequality \(ff^\top\preceq VA\) implies \(\|f\|^2\le\kappa V\le\alpha V\). The function \(g_\rho\) is odd, so its mean under standard Gaussian reference is zero. Gaussian Poincare, first on \(g_\rho\) and then on \(g_\rho^2\), proves
\[
E_\gamma g_\rho^2\le L_g^2,\qquad E_\gamma g_\rho^4\le5L_g^4,
\quad L_g=\operatorname{Lip}(g_\rho).
\tag{MP17}
\]

Choose \(\alpha_0\le1/64\), also satisfying the fixed earlier SQ/FO tail requirements. For the stronger covariance, \(\rho\kappa\le1/16\), so MP12 with K=4 and MP13 give \(E_\gamma\nu_\rho^4\le C\), uniformly in R and window. Also MP11 at t=0 gives \(M_0^{(\rho)}=E_\gamma|\nabla h_\rho|^2\le C\operatorname{tr}(\rho A)^3\le C\alpha^3\). Applying Gaussian Poincare to \(|\nabla h_\rho|^2\) and using \(\|\nabla^2h_\rho\|\le\rho\kappa\) gives
\[
E_\gamma|\nabla h_\rho|^4
\le (M_0^{(\rho)})^2+4(\rho\kappa)^2M_0^{(\rho)}.
\tag{MP18}
\]
The integrals are finite in each finite experiment because the Hessian bound implies linear growth of the gradient.

Cauchy–Schwarz, MP17–MP18 and \(\nabla\nu_\rho=\nu_\rho\nabla h_\rho\) imply
\[
\|r_\rho\|_2^2
\le (E\nu_\rho^4)^{1/2}(Eg_\rho^4)^{1/2}\le C\alpha V,
\]
\[
\|a_\rho^\top\nabla\nu_\rho\|_2^2
\le \|a_\rho\|^2(E\nu_\rho^4)^{1/2}
(E|\nabla h_\rho|^4)^{1/2}\le C\alpha V.
\]
Here \(\|a_\rho\|\le\|\bar f_\rho\|\le\sqrt\rho\,\|f\|\); the second estimate is deliberately weakened. Thus
\[
\boxed{\ \|B_\rho\|_{L^2(\gamma)}^2\le C\alpha V.\ }
\tag{MP19}
\]
No trace \(\operatorname{tr}A\) or \(\operatorname{tr}A^2\) occurs in this scale-uniform bound.

## MP7. Exponential matched Hermite tail without a labelled upper inequality

If \(B_\rho=\sum_{n\ge0}B_n:H_n/n!\) in standard Gaussian Hermite tensors, MP15 gives \(r_{1,n}=M^{\otimes n}B_n\). For \(\kappa\le\alpha_0\le1/64\),
\[
\|M\|^2
\le\frac{1+4\alpha_0}{4(1+\alpha_0)}
\le\frac{17}{65},\qquad 3\|M\|^2<1.
\]
Exact Hermite orthogonality and MP19 therefore yield
\[
\sum_{n\ge0}3^n\frac{\|r_{1,n}\|_{\rm HS}^2}{n!}
\le\|B_\rho\|_2^2\le C\alpha V.
\tag{MP20}
\]
The standard Gaussian hypercontractive inequality, proved in CHR6/RH18–RH19, gives
\[
\|r_1-\Pi_{\le d}r_1\|_3^2
\le\sum_{n>d}2^n\frac{\|r_{1,n}\|_{\rm HS}^2}{n!}
\le C\alpha V(2/3)^{d+1}.
\tag{MP21}
\]
One may prove this first on finite Hermite sums; MP20 makes those sums Cauchy in L3, and L2 uniqueness identifies the actual r1. This is a full numerator estimate on the matched reference. It uses no coefficientwise positivity for the normal-ordered tensors.

MP12 for the weaker matched likelihood, with r=3, further gives
\[
\int\frac{|r_1-\Pi_{\le d}r_1|^2}{\nu_1}\,d\gamma
\le C\alpha V(2/3)^{d+1}.
\tag{MP22}
\]
The L3 step preceding Hölder is necessary. This resolves the loss that an unweighted L2 Sobolev tail alone would leave.

## MP8. Every fixed matched degree has Binder control

Here return to the weak channel and put \(H=C_1^{-1/2}\), \(b=(I+A)^{-1}f\), and \(\widehat X=X-b^\top u\). For the original precision/source calibration, its deterministic spin coefficients satisfy \(0\le\widehat w_x\le w_x\): writing \(z_x=\widehat w_x/w_x\), the equation is \((I+K)z=1\), with \(K\ge0\) and \(\|K\|_{\infty\to\infty}\le\alpha<1\). The identity \(z=(I-K^2)^{-1}(1-K1)\ge0\), followed by \(z=1-Kz\), proves \(1-\alpha\le z\le1\). This is positivity for this particular vector, not for every vector acted on by \((I+K)^{-1}\).

Under the actual conditional Gaussian channel, the Fock transform of the weak matched numerator is
\[
{\cal F}_\gamma r_1(t)
=e^{-\frac12t^\top HAHt}
\left\{E[\widehat X e^{t^\top Hu}]
-(Hb)^\top t\,E[e^{t^\top Hu}]\right\}.
\tag{MP23}
\]
The covariance of the conditional noise in z coordinates is \(H^2\), so its Gaussian factor is \(e^{-t^\top HAHt/2}\). The linear integration term is \(\bar f_1^\top H^2t=(Hb)^\top t\), while \(\bar f_1^\top Hu=b^\top u\). Both terms are retained.

As a formal Taylor identity at zero, divide the two spin generating functions and cancel the degree-two cumulant:
\[
{\cal F}_\gamma r_1(t)
=
\left[
\sum_{k\ge2}\frac{\kappa(\widehat X,(t^\top Hu)^{2k-1})}{(2k-1)!}
\right]
\exp\left[
\sum_{r\ge2}\frac{\kappa((t^\top Hu)^{2r})}{(2r)!}
\right].
\tag{MP24}
\]
Spin flip removes the odd nonroot cumulants; \(E[\widehat XHu]=Hb\) cancels the first root coefficient. For each fixed degree the right side is a finite sum of partitions with one root block of at least three nonroot legs and other blocks of even sizes at least four. There are no Gaussian pair blocks. No uniform complex zero-free radius is claimed or needed for this fixed Taylor identity.

The published FO18 and FO22 give, for each fixed \(r\ge2\) and \(k\ge2\), with every ordered index and every physical repetition,
\[
\|\kappa(u^{\otimes2r})\|_{\rm HS}^2\le C_r\alpha^{2r},
\quad
\|\kappa(\widehat X,u^{\otimes(2k-1)})\|_{\rm HS}^2
\le C_k\alpha^{2k-1}V\delta^{1/(k+1)}.
\tag{MP25}
\]
The second estimate uses the absolute source fold \(\sum_xw_x|\kappa(\sigma_x,\ldots)|\). Therefore coefficients \(0\le\widehat w_x\le w_x\) are sufficient, and delta is always the defect of the original X, not of \(\widehat X\). FO18 deliberately excludes r=1; its covariance-square logarithm is precisely why canceling the pair blocks in MP24 matters.

Applying H to each index cannot increase a Hilbert–Schmidt norm, since \(\|H\|\le1\). For each finite partition in MP24 the ordered tensor-product norm factors, and symmetrization is a contraction. Its squared norm is bounded by a fixed-degree constant times \(\alpha^n V\delta^{1/(k+1)}\), where n is the total nonroot degree and k indexes its root block. Finite summation changes only the fixed-degree constant. Thus for \(d=2m-1\), using \(0\le\delta\le1\), \(\alpha\le1\), \(n\ge3\) and \(k\le m\),
\[
\sum_{n\le2m-1}2^n\frac{\|r_{1,n}\|_{\rm HS}^2}{n!}
\le C_m\alpha^3V\delta^{1/(m+1)}.
\tag{MP26}
\]
The \(\delta=0\) endpoint follows by nonnegative absolute source-fold mass. Gaussian hypercontractivity followed by the weak matched inverse third moment proves the same bound for the weighted energy of \(\Pi_{\le2m-1}r_1\).

The exact full excess is \(\int|r_1|^2/\nu_1\,d\gamma\). Splitting it into its low-degree numerator and the tail and using \(|a+b|^2\le2|a|^2+2|b|^2\), MP22 and MP26 give MP2. The existing EG/GLM complete-channel comparison gives MP3 with exactly the same deterministic linear score q. All masks remain the original full independent masks.

## MP9. Ordered limits and final quantifiers

At a fixed width R, finite observation I and finite positive source J containing I are first placed in a containing finite free graph. Precisions use the prescribed infinite-state w and lambda. Finite-free covariance domination yields \(\kappa\le\alpha\) and the triangle trace bound uniformly in that graph. Thus the matched moments and the complete finite-channel smoothing estimate MP20–MP22 already have uniform constants. The finite higher cumulants are not assumed monotone under outer exhaustion.

First exhaust the free graph at fixed I,J. Every spin probability, covariance matrix, mixture density and finite coefficient converges. Matrices I+A have a common positive lower bound. Finite-mixture dominated integration, or a higher allowed matched moment together with the explicit positive Gaussian covariance matrices, passes the finite energy identities and estimates.

Next remove the positive summable source cutoff J at fixed I,R. The source difference has deterministic sup-norm bound given by its coefficient tail. Conditional expectation and linear projection are L2 contractions. The residual coefficient arrays converge and remain bounded by w. Only in this prescribed infinite state are the FO cumulant budgets MP25 invoked.

Finally increase I at fixed R. Posterior means converge in L2 under the original countable observation experiment by the increasing-sigma-field martingale theorem. The embedded optimal linear coefficients converge in the I+A norm by density of finite sequences; q converges. At this stage it suffices to pass the finite-window inequality MP2: its right side has already been bounded by the full deterministic infinite-state FO tensors and the uniform triangle trace. There is no need to identify a countable whitened Gaussian vector with an ell2-valued random vector, or to commute window-dependent whitenings with a martingale. Likewise the erasure energies pass under the original full mask, as in EG.

After those fixed-R passages, vary R along the same SQ list. For every fixed m and every fixed positive alpha the last term in MP3 tends to zero, and the Binder term tends to zero along any indicated subsequence with delta_R tending to zero. The remaining upper bound is \(C\alpha^{-2}(2/3)^{2m}\). Sending m to infinity proves the claimed full-posterior implication. The argument does not require alpha_R to decrease like \(1/\sqrt{\log R}\), and does not assert MP2 vanishes for every arbitrarily small varying alpha_R without further rate information.

## MP10. Sources, scope, and remaining original problem

Used published inputs: own SQ and its complete review; own FO at batch44 (commit 0521c6ce300193d6b20476b7a6943584afec9411), specifically its complete fractional integration and absolute source-fold proof; own EG/GLM at batch43 (commit 5dad00dfc00331f8a7f1d244f885dbec265f32d2), for the finite DSS envelope, Gaussian filtering conventions, common linear score and complete-channel comparison. The original covariance theorem's primary reading boundaries remain exactly those audited there. The general Gaussian hypercontractive step is proved in the already fully reviewed conditional Hermite manuscript; its unproved labelled RH10 is not used anywhere in MP1–MP26.

The native matched-reference likelihood mechanism is separately credited in the opening. Its Fisher anchor and moment proof have been supplied in full in MP2–MP4 so the present implication can be checked without assuming a verdict on that other candidate. The coordinator's new contribution begins with MP14–MP15 and the fixed-degree composition. All source indices, windows, repeated labels and law changes are explicit.

This would close an important full-posterior degree-tail interface if accepted. It does not establish a positive original Binder amplitude, identify the SQ list with a separate scale selector, prove a continuum finite-test conditional sufficiency statement such as CP17, construct the fixed-power full field limit, or prove full special conformal covariance. The original joint problem remains open.

