# What the uniform cubic raw posterior theorem transfers to allocation

Ising 3.3.3; authors transport_review and root; 2026-10-09 UTC. Author checkpoint after the separate complete FD/UC/GW source intake. This note transfers UC's odd-source approximation to the existing PAI quotient and identifies the even-source curvature term which UC alone leaves uncontrolled. Separately, the already reviewed NCS/FQP machinery proves a full-volume, complete-magnitude quotient upper bound on the original SQ, uniformly over raw times in [0,1]. That particular quotient bound does not prove general WA0, a raw-output even budget, a current-history payment, or the original conformal-limit target. Independent review of the new deductions is pending. No mathematical program was run.

## 1. The unchanged two experiments and the credited quotient

First work on a finite zero-field free ferromagnetic pair-Ising graph with original nonnegative source \(X=\sum_xw_x\sigma_x\), \(V=EX^2>0\), \(F_i=EX\sigma_i\), and \(G_{ij}=E\sigma_i\sigma_j\). To distinguish rates from allocation bits, write rates as \(\nu_i\). Assume UC's actual hypotheses
\[
A=D_{\sqrt\nu}G_ID_{\sqrt\nu}\preceq I,\qquad
\nu_iF_i\le w_i.
\tag{RG1}
\]
The observation set is finite here, and unobserved rates are zero. For \(0<t\le1\), independently observe each of two independent original spin replicas:
\[
Y_i=\sqrt{t\nu_i}\sigma_i+N_i,\qquad
Y'_i=\sqrt{t\nu_i}\tau_i+N'_i.
\tag{RG2}
\]
All noises and the two spin fields are independent. Set \(X'=\sum w_x\tau_x\), \(Q=\sigma\tau\), and retain the original allocation sources
\[
d(Q)=E(XX'/V\mid Q),\qquad m(Q)=E(X^2/V\mid Q).
\tag{RG3}
\]

The existing own-unit PAI3–7 already prove that
\[
Z_i=(|Y_i|,|Y'_i|,\operatorname{sgn}Y_i\operatorname{sgn}Y'_i)
\]
is an allocation-only product channel, also for the source insertions in RG3. Its sign-only garbling \(B_i=\operatorname{sgn}Y_i\operatorname{sgn}Y'_i\) is an independent BSC conditional on \(Q\), with reliability
\[
\beta_i(t)=[2\Phi(\sqrt{t\nu_i})-1]^2
\le (2/\pi)t\nu_i.
\tag{RG4}
\]
These mechanisms and the source-insertion Markov property are credited to PAI, not claimed new here. Indeed each conditional noise kernel depends on \((\sigma_i,\tau_i)\) only through their product; multiplying the kernels preserves this fact even when the spin coordinates are correlated. Signs at zero may be chosen arbitrarily on a null event. Either \(Z\) or \(B\), or any further allocation-only garbling, will be denoted \(\mathcal O\) below.

Raw \((Y,Y')\) itself is not replaced by an allocation-only channel. It contains the common spin orientation which the quotient removes. All conditional expectations below use the actual output law.

## 2. A rigorous UC transfer for the odd source

Write \(\mu_t(Y)=E[X\mid Y]\), and use UC's actual estimator
\[
\widehat\mu_t(Y)=L_t(Y)-t^{3/2}H_t(Y),\qquad
\|\mu_t-\widehat\mu_t\|_2\le\sqrt{13}\,t^2\sqrt V.
\tag{RG5}
\]
The covariance-normal-ordered \(H_t\), its nonnegative source adaptation and its completed-observer construction are exactly UC12/22–23. The two independent replicas have independent copies of these random variables.

For later bounds, the inherited finite FD13/15 identity and \(\Xi_C\ge1\) give
\[
P_G(t)/V\le E_{\mathcal Q_X}(1-e^{-tm_C})
\le tE_{\mathcal Q_X}m_C=t\|f\|^2/V\le t.
\tag{RG6}
\]
This also passes by FD's stated predictor limits. It uses the actual sourced-plus-vacuum component law, not a replacement law or a trace estimate.

PAI's Markov property and replica independence give the exact identity
\[
d_{\mathcal O}:=E[d(Q)\mid\mathcal O]
=E[\mu_t(Y)\mu_t(Y')/V\mid\mathcal O].
\tag{RG7}
\]
In particular \(\|d_{\mathcal O}\|_2^2\le(P_G/V)^2\le t^2\). Define the legitimate projected estimator
\[
\widehat d_{\mathcal O}
=E[\widehat\mu_t(Y)\widehat\mu_t(Y')/V\mid\mathcal O].
\]
Then
\[
\boxed{\|d_{\mathcal O}-\widehat d_{\mathcal O}\|_2
\le2\sqrt{13}\,t^{5/2}+13t^4.}
\tag{RG8}
\]
To prove this, put \(e=\mu_t-\widehat\mu_t\). The product difference is
\(e(Y)\mu_t(Y')+\widehat\mu_t(Y)e(Y')\). Independence between replicas and the triangle inequality bound its \(L^2\) norm by
\(\|e\|_2(2\|\mu_t\|_2+\|e\|_2)\).
Use RG5–6, divide by \(V\), then contract conditional expectation. There is no product of correlated errors estimated by an unjustified \(L^2\) factorization.

There is also a direct linear-product comparison. Set
\(d_{\mathcal O}^{\,L}=E[L_t(Y)L_t(Y')/V\mid\mathcal O]\). Since
\(\|\mu_t-L_t\|_2^2=P_G-P_{\rm lin}\) and \(\|L_t\|_2\le\|\mu_t\|_2\), FD21 gives
\[
\boxed{\|d_{\mathcal O}-d_{\mathcal O}^{\,L}\|_2
\le2t^2\sqrt{J_3+2t}.}
\tag{RG9}
\]
Both bounds hold for the full-magnitude quotient, not only the sign garbling.

These estimators are conditional projections in the genuine quotient law. They are not asserted to be explicit low-degree polynomials of its bits. For example \(E[L_t(Y)L_t(Y')\mid Z]\) contains cross-coordinate quantities \(E[Y_iY'_j\mid Z]\); the hidden common signs are not independent fair signs conditional on the full quotient. Dropping those off-diagonal terms would be a further, unproved step. RG8 supplies an approximation in the correct \(L^2\) space while retaining that conditional projection.

## 3. The even source is a different raw posterior

The same exact Markov property instead gives
\[
E[m(Q)-1\mid\mathcal O]
=E[(E[X^2\mid Y]-V)/V\mid\mathcal O].
\tag{RG10}
\]
The second replica disappears only from the inner conditional expectation of \(X^2\); it does not convert this object into \(\mu_t(Y)\mu_t(Y')\) or \(\mu_t(Y)^2\).

The missing term can be specified without changing the target source. Introduce the original-source tilt \(dP_h/dP=e^{hX}/Ee^{hX}\), using the same Gaussian channel. Its output likelihood with respect to the original output is
\[
D_h(Y)=\frac{E[e^{hX}\mid Y]}{Ee^{hX}},\qquad
\mathcal H_t(Y)=\left.\partial_h^2\log D_h(Y)\right|_{h=0}
=\operatorname{Var}(X\mid Y)-V.
\]
The source is bounded on a finite graph, and at fixed real Gaussian width on the infinite lattice, so these derivatives are legitimate actual-law derivatives. Consequently
\[
\boxed{E[X^2\mid Y]-V=\mu_t(Y)^2+\mathcal H_t(Y),\qquad
E\mathcal H_t=-P_G(t).}
\tag{RG11}
\]
The original even posterior is centered. Substituting only \(\mu_t^2\) already has the wrong mean whenever \(P_G>0\). Equivalently the unresolved centered components in RG10 are \(\mu_t^2-P_G\) and \(\mathcal H_t+P_G\), projected through the actual quotient. Their covariance matters as well as their individual norms.

UC controls \(\mu_t\) in \(L^2\); it proves no uniform quotient-projected \(L^2\) estimate on this source-tilt Hessian. Its \(L^2\) estimator error alone also gives only an \(L^1\) bound for the error in squaring the estimator. Neither a nonexistent arbitrary-source covariance sign nor differentiation of UC's zero-field estimate in the external tilt is used here. RG11 identifies the exact missing random quantity; it is not an assertion that no other proof could control it.

For the sign-only channel, the existing WA6 relation gives the valid, weak comparison
\[
0\le\|d_B\|_2^2-\operatorname{Var}(m_B)\le\delta,
\qquad \operatorname{Var}(m_B)\le t^2.
\tag{RG12}
\]
Its strength is not WA0: after the time conversion below the upper bound is of order \(\tau\), whereas WA0 asks for order \(\tau^2\) times its original source coefficient.

## 4. Exact time conversion and the size of the available bulk witness

For RG4 put \(\tau=t^2\) and \(u_i(t)=\beta_i(t)/t\). This is the WA convention \(\sqrt\tau\,u_iQ_i\); in particular \(u_i(t)\le(2/\pi)\nu_i\le1\). The profile is chosen separately at each fixed t; no derivative formula for fixed u is applied along this t-dependent curve. It is also a permissible WA-normalized observer. Indeed
\[
D_\nu(G\circ G)D_\nu=A\circ A\preceq \operatorname{diag}(\nu)\preceq I.
\tag{RG13}
\]
The first order inequality follows because \((I-A)\circ A\) is positive semidefinite: represent each factor by Gram vectors and their entrywise product by tensor-product vectors. Then congruence by the diagonal \(u_i/\nu_i\), whose entries lie in \([0,1]\), proves \(D_u(G\circ G)D_u\preceq I\); zero rates have the evident zero convention. This only shows that the UC-induced rates form a valid subset of WA's observers. The reverse implication from WA's \(G^2\) condition to both hypotheses RG1 was not established.

In the actual critical state at every real \(R\ge1\), take precisely
\(\nu_i=w_R(i)/\lambda_R\), \(F_i=(G*w_R)(i)\), \(V=V_R\).
The old WA source coefficient of these induced sign observations is
\[
\mathcal A_{\rm WA}(t,R)=\sum_i u_i(t)^2F_i^4/V_R^2.
\]
The all-real bounds \(F_i\le\lambda_R\), \(V_R\ge e^{-3}R^3\lambda_R\) from FD/GW, and the shifted-Gaussian sum estimate give
\[
\boxed{\mathcal A_{\rm WA}(t,R)
\le\frac4{\pi^2}\frac{\lambda_R^2}{V_R^2}\sum_iw_R(i)^2
\le \frac{4e^6(2+\sqrt\pi)^3}{\pi^2}\,R^{-3}.}
\tag{RG14}
\]
This is uniform in \(0<t\le1\) and observation restrictions. Thus the particular old WA17 linear lower witness \(\tau\mathcal A_{\rm WA}/(1+\tau)\), for \(0<t<1\), available through this bulk UC normalization has vanishing size. This is a bound on that witness, not a full odd-information upper bound of order \(R^{-3}\). It supplies no positive allocation response on the original plane schedule. Altering the rate profile to improve this witness requires rechecking spin-G operator and source adaptation, not merely retaining WA's different \(G^2\) normalization.

## 5. Original-current and limiting boundaries

There is an exact finite original-current consequence, but it does not provide a new event lower bound. Retain FD13's actual \(\mathcal Q_X\), complete component \(C\), \(m_C=\sum_{i\in C}\nu_i\), and actual deletion likelihood \(\Xi_C(t)\). UC1 rewrites that identity as
\[
\left|E_{\mathcal Q_X}[e^{-tm_C}(\Xi_C(t)-1)]
-\left\{E_{\mathcal Q_X}(1-e^{-tm_C})-\frac{P_{\rm lin}(t)}V-t^3J_3\right\}\right|
\le11t^4.
\tag{RG15}
\]
The soft occupation and likelihood are still jointly in the original current account. This is an inherited FD identity plus UC, not a new control of their spatial correlation, a single-component capacity, a plane hit, or a predictable NS history. No full infinite-dimensional deleted-output likelihood is created by this finite rewrite.

For RG7–14 in the original infinite state, use UC's completed-observer variables at each fixed \(R,t\), and two independent copies of that construction. Their products are \(L^2\) by independence. PAI's coordinatewise quotient construction on countably many coordinates gives the same source-insertion Markov identities. Fixed-source conditional expectation is a contraction and all target variables are in \(L^2\); increasing-window martingale convergence justifies their complete-observer versions. There is no interchange of a source derivative with a growing R limit and no formal infinite output density. The tilt likelihood RG11 is the bounded conditional-expectation Radon–Nikodym derivative on the actual complete observation sigma field.

All statements retain the actual full Gaussian source. On the old same-SQ defect-collapse branch, UC/GW may make \(J_3\) small on their specified windows, improving RG9 there. That does not remove \(\mathcal H_t\) from RG11, extend those windows to arbitrary meshes, or promote complete quotient information to raw information. At fixed positive raw \(t\), the UC error remains fixed. The actual weak-channel even budget and original spatial/current witnesses remain separate research obligations.

## 6. Complete bulk quotient: a separate all-degree bound

Return to the actual full-volume profile \(\nu_i=w_R(i)/\lambda_R\). This section uses the existing physical-quotient, positive-numerator and denominator theorems PAI, NCS and FQP, rather than squaring UC's estimator or estimating the two curvature terms separately. Put
\[
W_2(R)=\sum_iw_R(i)^2,\qquad \rho_i=t\nu_i,
\qquad e_i=b(\rho_i)^2\le\rho_i^2,\qquad
\vartheta_i=\operatorname{arctanh}e_i.
\tag{RG16}
\]
Here \(b\) is PAI's scalar Gaussian-channel posterior response, and \(e_i\) is the square-reliability averaged over both original magnitudes. It is not the square of the sign-only bias RG4, nor a pointwise bound on the conditional bias at unusually large magnitudes. No magnitude is discarded. Define the complete positive numerators by the countable nonnegative sums
\[
N_o=\sum_{S\ {\rm finite}}e_S[E(dQ_S)]^2,
\qquad N_e=\sum_{S\ {\rm finite}}e_S[E((m-1)Q_S)]^2.
\]
The same original allocation prior and V enter every coefficient. FQP6/10 identify these as the exact reference-sign numerators after conditional Parseval and actual magnitude averaging; the posterior denominator is still present in FQP11.

Here are explicit fixed-R bounds, before any scale sequence is used. For every real \(R\ge1\) with \(\lambda_R\ge4\), and every \(0\le t\le1\), set
\[
E_t(R)=\exp\!\left(\frac83\frac{t^4W_2(R)}{\lambda_R^3}\right).
\]
Then for the complete observer, as well as every restriction of it,
\[
\boxed{N_o\le\frac83\frac{t^2}{\lambda_R}E_t(R),
\qquad N_e\le\frac43\frac{t^4}{\lambda_R^2}E_t(R).}
\tag{RG17}
\]
To verify this, initially restrict to finitely many observed sites. Weighted Schur with vector \(\sqrt\nu\) gives \(A=D_{\sqrt\nu}GD_{\sqrt\nu}\preceq I\), since its weighted row sum is \(F_i/\lambda_R\le1\). The same bound holds on every finite restriction. For \(\lambda_R\ge4\), PAI yields
\(e_i\le t^2\nu_i^2\le1/16\), so
\(\vartheta_i\le2e_i\le2t^2\nu_i^2\).
NCS's matrix and source factor consequently satisfy
\[
\begin{aligned}
T&=D_{\sqrt\vartheta}GD_{\sqrt\vartheta}
=D_{\sqrt{\vartheta/\nu}}A D_{\sqrt{\vartheta/\nu}},
&r=\|T\|&\le2t^2/\lambda_R\le1/2,\\
a&=\sum_i\vartheta_iF_i^2/V_R,
&&a\le(2t^2/\lambda_R)\sum_i\nu_iF_i^2/V_R\le2t^2/\lambda_R,\\
\operatorname{Tr}T&=\sum_i\vartheta_i\le2t^2W_2(R)/\lambda_R^2,
&H=\operatorname{Tr}T^2&\le r\operatorname{Tr}T
\le4t^4W_2(R)/\lambda_R^3.
\end{aligned}\tag{RG18}
\]
For the source inequality, the covariance block of \(X/\sqrt{V_R}\) and \((\sqrt\nu_i\sigma_i)_i\) gives \(ff^T/V_R\preceq A\), where \(f_i=\sqrt\nu_iF_i\), and hence \(\sum\nu_iF_i^2/V_R\le1\). This retains the original V. Finally NCS6 and \((1-r^2)^{-1}\le4/3\) give RG17, including the factor one quarter in its even numerator. At t=0 the numerators vanish exactly; no division by t is used.

NCS12 supplies \(\lambda_R\ge cR^{3/2}\) on the prescribed original SQ, while the all-real Gaussian sum gives \(W_2(R)\le(2+\sqrt\pi)^3R^3\). Thus \(W_2/\lambda_R^3\to0\) on that SQ and \(E_t(R)\to1\) uniformly for \(0\le t\le1\). In particular \(N_o\le C/\lambda_R\) and \(N_e\le C/\lambda_R^2\) there. Apply the already proved complete physical denominator bridge FQP11 to these exact numerators. Its function \(\psi(x)=\sqrt x(1+\log_+(1/x))\), defined by zero at x=0, is increasing on \((0,e^{-1})\). Evaluating on the eventual small upper envelopes gives
\[
\boxed{J_o:=E[E(d\mid Z)^2]
\le C\lambda_R^{-1/2}(1+\log\lambda_R),\qquad
J_e:=E[E(m-1\mid Z)^2]
\le C\lambda_R^{-1}(1+\log\lambda_R).}
\tag{RG19}
\]
These bounds are uniform in \(0\le t\le1\), including t tending to zero arbitrarily with R. They assume no vanishing deficit. They also hold for every measurable garbling of this complete quotient, in particular the sign-only channel, by conditional-expectation contraction. RG17 is an all-real fixed-radius inequality under its explicit \(\lambda_R\ge4\) premise; RG19 is the stated same-SQ decay, not an assertion that the cited lower bound on \(\lambda_R\) has been established at every real radius.

The limiting order is the one in NCS and FQP. With finitely many observations and finite source support, pass the original finite spin-moment inequalities through free outer boxes. Restore the fixed full summable source with its full \(\lambda_R\) already chosen. The covariance, coefficient and source bounds then use the actual infinite free state. The weights \(\vartheta_i\) are summable at fixed R. Exhaust the bulk observer: the numerator sums increase by Tonelli, while true conditional expectations with all independent magnitudes and increasing sign sets converge in \(L^2\). The common estimates RG18 are uniform in these finite restrictions. FQP11 is valid for these same countable physical quotient coordinates; its denominator proof does not require that the coordinates lie in planes. No infinite reference-sign density or determinant is asserted. Only afterward is R varied along SQ. Full magnitudes are independent of the latent fields, not artificially independent of the quotient signs; conditional BSC calculations followed by magnitude averaging respect that distinction.

This gives a positive-time upper theorem for this particular complete quotient. It neither controls the raw pair \((Y,Y')\) from above nor pays WA0's stronger \(Ct^2\mathcal A\) estimate for all normalized observers. It bounds the sum in RG11 after the actual quotient projection without separately bounding its curvature components. Since all these are upper information bounds, no positive original Ising deficit or native spatial witness follows. The forced source-law consequences FQP12–14 could be applied to this quotient as well, but are inherited consequences, not new mechanisms.

## 7. Reading and contribution record

The separately frozen intake read all six FD/UC/GW main/review bodies at the stated immutable commit, 2298 LF. For this interface transport_review additionally reread PAI's exact first 110 lines, including PAI1–7, and WA's lines 1–220 plus 226–280, including WA0–13, the normalization setup and the WA17 linear witness; NCS185 and FQP127 were freshly read in full. The full source files are copied but the selected PAI/WA ranges are not advertised as new complete readings. Their earlier reading/review history remains unchanged. No whole external-primary or deeper-ancestor audit is claimed.

PAI owns the quotient, conditional-source identities and sign reliability; WA owns the source quantities, exact deficit relation and linear witness; FD/UC/GW own the raw estimates, limits and source growth. The new author deductions here are the UC product-error transfer, its linear-product variant, the explicit source-curvature comparison and the induced-observer bound RG14. The curvature formula and Hilbert-space product/contraction mechanisms are elementary identities, with no literature-wide priority claim.

Transport_review independently developed RG7–15 after root supplied the question and fixed source locations. Root then supplied the new full-volume contraction and Schur/trace proof in RG16–19, including the source factor, determinant control and same-SQ application of the FQP bridge. Transport_review checked the interfaces and explicit constants and wrote that contribution into this separate section. Both are authors of the present note. Root therefore cannot be its nonauthor reviewer. Transport_review's prior NCS authorship and FQP nonauthor review supply no additional independent-review vote; PAI/NCS/FQP keep their existing separate proof/review provenance.

During drafting root notified this author of concurrent own-unit batch 97 at fixed commit 64e28baf0c56d2c56039a506192f3edc57d2a3a2, with a negative-moment bridge QNB and a small-squared-dose quotient theorem QAB. Before this author freeze, root also relayed that QNB uses a 36-fold strengthened precision and that QAB, after paying that strengthened endpoint, could yield stronger bulk rates than RG19; root supplied that possible further application as an unreviewed author contribution. This author has not read those new proof/review bodies here, and neither the reported statements nor that application are used as premises of RG1–19. Root additionally reported another session's raw/quotient separation manuscript awaiting review. This note retains the explicitly used, already reviewed FQP bridge, and makes no repository-wide first-result claim. The earlier six-source intake remains frozen unchanged. The new package's exact proof scope and any stronger adopted consequence require their own complete intake and explicit subsequent adoption record; a notification or report summary is not that verification.

The old FQP/BQ complete-quotient results are not used as raw-posterior theorems or modified. No simulation, enumeration, numerical integration or checker was executed; all calculations were analytic and metadata scripts only bind bytes.
