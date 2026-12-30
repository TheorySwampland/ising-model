# Complete posterior response under weak microscopic observations

2026-10-08, batch 13. Author: nonlinear_frontier. Author derivation; the complete nonauthor audit is recorded in [posterior-information-review.md](posterior-information-review.md). The original critical non-Gaussian conformal-limit problem remains open.

This note proves a smooth-functional comparison of complete posterior vectors, with probability-tail control that permits fixed-Wasserstein-order comparison after the natural weak-signal normalization. For the prescribed critical Gaussian magnetization, the latter holds on every real scale when \(\alpha_N\to0\) and \(\alpha_NN\to\infty\). It uses every coordinate of the matched Gaussian experiment and every erasure absence flag. It does not truncate a polynomial or Hermite expansion.

The same finite estimates apply conditionally on any independently sampled geometry, including the original native current geometry. This does not identify the original hard native record with an independent Bernoulli mask. We prove an actual information-loss bound between the full Gaussian channel and its native-coordinate restriction, and exhibit a finite ferromagnetic family showing why vanishing likelihood moments and matching complete energies alone do not imply a signal-normalized posterior-law comparison.

## 1. Sources and the precise new use

The fixed source checkpoint is `70e34b605c38eb19655a9b235adc11d8d1caf010`. The following four unit-3.3.3 manuscripts were read in full:

- [EG, complete posterior-energy comparison](https://github.com/TheorySwampland/ising-model/blob/70e34b605c38eb19655a9b235adc11d8d1caf010/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/complete-posterior-energy-comparison.md), blob `473ae7988c6debac984b1eced2f4721bf2a90513`.
- [EG review](https://github.com/TheorySwampland/ising-model/blob/70e34b605c38eb19655a9b235adc11d8d1caf010/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-complete-posterior-energy-comparison.md), blob `5bf56a798746171adac1d3b9ded7f132b20a055a`.
- [GLM, Gaussian likelihood-moment budget](https://github.com/TheorySwampland/ising-model/blob/70e34b605c38eb19655a9b235adc11d8d1caf010/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/gaussian-likelihood-moment-budget.md), blob `711bf6e6c0d8a34be51cda78d0d000bd2599c0d1`.
- [GLM review](https://github.com/TheorySwampland/ising-model/blob/70e34b605c38eb19655a9b235adc11d8d1caf010/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-gaussian-likelihood-moment-budget.md), blob `43c1e50f5f9a9dd188de31b77cf57a83a9f91812`.

EG's one-channel regression, binary filtering and hybrid background are credited inputs, independently reconstructed below. Its review's participation in EG10a is retained. GLM supplies a finite output-likelihood comparison used to calibrate our final counterexample; it is not a premise for the new posterior-vector proof. The SQ/SB/AL spatial chains mentioned in those manuscripts are not newly imported here. Our all-real-scale application uses the already reviewed [NPR](nonlinear-prediction-response.md), blob `ee37977f9e835bf372755a938c4a5870130ca8f0`, specifically its ordered pin coupling, original native convention, Gaussian convolution and infrared calibration. Its [nonauthor review](review-nonlinear-prediction-response.md) was completed in batch 12.

The primary [Ding–Song–Sun theorem](https://arxiv.org/html/2107.09243v3), finite setup and Theorem 1.1/(1.3), was directly reopened. The needed consequence permits arbitrary real background fields and common signed pins: a normalized single-spin half-jump is bounded by its original zero-field correlation. This is a theorem-scope read and a fresh derivation of that consequence, not a new full audit of the primary induction proof. The original critical infrared input and ordinary Wick bound retain NPR's direct primary-source audit.

Exact byte identities, reading ranges and inheritance boundaries are in [posterior-information-source.json](../input/posterior-information-source.json).

## 2. Nonlinear targets and complete energy comparison

Start with a finite zero-field ferromagnetic pair-Ising law \(\mu\), finite couplings, and
\[
X=\sum_xa_x\sigma_x,\quad a_x\ge0,\qquad EX=0,\quad EX^2=1,
\qquad d_i=E[X\sigma_i]\ge0.
\]
The normalization is only convenient. Let \(I\) be a finite observation set and
\[
0\le\pi_i\le\tfrac12,\qquad s_i=\frac{\pi_i}{1-\pi_i},\qquad
\mathsf E=(\xi_i,\xi_i\sigma_i)_{i\in I},\qquad
\mathsf G=(\sqrt{s_i}\sigma_i+Z_i)_{i\in I}.
\tag{PI1}
\]
The Bernoulli bits are independent of each other and of spins; all normal noises are independent of each other, bits and spins. The Gaussian experiment has a coordinate at **every** \(i\in I\), including sites whose erasure bit would be zero. The matched Gaussian record is not restricted to the realized erasure mask.

Set
\[
\beta_i=\sum_{j\in I,\ j\ne i}\pi_jG_{ij}^2,\quad
\beta_*=\max_i\beta_i,\quad\pi_*=\max_i\pi_i,\quad
D_E=\sum_i\pi_id_i^2,\quad D_G=\sum_i s_id_i^2,\quad
d_*=\max_{\pi_i>0}d_i.
\tag{PI2}
\]
An empty active set gives zero budgets.

Under an arbitrary hybrid background O excluding the channel at i, the remaining spin law is the original pair ferromagnet with real fields and signed pins. Write \(m=E[\sigma_i\mid O]\). For a Lipschitz function f define
\[
b_{f,i}
=\frac{E[f(X)\mid O,\sigma_i=1]-E[f(X)\mid O,\sigma_i=-1]}2.
\]
The ordered coupling from NPR, followed by the primary normalized DSS half-jump, gives
\[
|b_{f,i}|\le \operatorname{Lip}(f)\,b_{X,i}
\le\operatorname{Lip}(f)d_i.
\tag{PI3}
\]
Indeed the common-pin coupling orders the two spin configurations, hence orders X. Its expected X difference is the X half-jump times two; applying the Lipschitz inequality proves the first bound. DSS applied to each positive coefficient gives the second. A common pin may have either sign. A directly pinned i has zero subsequent information and is omitted.

For any additional observation channel depending only on \(\sigma_i\), binary regression gives exactly
\[
E[f(X)\mid O,\text{channel}]
=E[f(X)\mid O]+b_{f,i}(m_{\rm new}-m).
\tag{PI4}
\]
No monotonicity of f or finite degree of f is required.

Let \(P_E(f)=\operatorname{Var}(E[f(X)\mid\mathsf E])\), and similarly \(P_G(f)\). The EG one-coordinate calculation, now using PI3 instead of a positive linear target, gives
\[
\boxed{
-\operatorname{Lip}(f)^2\sum_i\pi_i s_id_i^2
\le P_E(f)-P_G(f)
\le2\operatorname{Lip}(f)^2\sum_i\pi_id_i^2\beta_i.}
\tag{PI5}
\]
The centering constant \(Ef(X)\) is the same in both experiments. One may apply the formula to nonlinear even f such as \(|x|\), clipped squares, or \(\cos(tx)\). A signed linear target cannot replace X in PI3; it needs a positive coefficient envelope, as in NPR.

## 3. A fourth-order hybrid theorem for the law of a posterior vector

Fix finitely many Lipschitz functions \(f_1,\ldots,f_k\), and put
\[
Z_{\mathsf A}=(E[f_j(X)\mid\mathsf A])_{j=1}^k,\qquad
L=\left(\sum_j\operatorname{Lip}(f_j)^2\right)^{1/2}.
\]
Let \(H:\mathbb R^k\to\mathbb R\) be \(C^4\), with bounded derivative operator norms \(H_2,H_3,H_4\) of orders 2, 3 and 4. Bounded H is allowed; bounded second derivatives also permit the quadratic-growth tests below. Define
\[
\begin{split}
A_2&=\sum_i\pi_id_i^2(\beta_i+\pi_i),\\
A_3&=\sum_i\pi_id_i^3\left(\frac{\sqrt2}{3}\sqrt{\beta_i}+4\pi_i\right),\\
A_4&=\frac5{12}\sum_i\pi_id_i^4.
\end{split}
\tag{PI6}
\]
Then the complete posterior vectors satisfy
\[
\boxed{
|EH(Z_{\mathsf E})-EH(Z_{\mathsf G})|
\le H_2L^2A_2+H_3L^3A_3+H_4L^4A_4.}
\tag{PI7}
\]
All dimensions and predictor complexities are retained. The derivatives of H, not a truncation degree of the spin posterior, appear in the bound.

Here is the full single-coordinate proof. Condition on a common hybrid background O and set
\(z=(E[f_j(X)\mid O])_j\), \(b=(b_{f_j,i})_j\); then \(|b|\le Ld_i\).
The new posterior vector is exactly \(z+b\Delta\), where
\(\Delta=m_{\rm new}-m\) has mean zero.

For an erasure, with \(v=1-m^2\),
\[
E_E\Delta^2=\pi v,\qquad
E_E\Delta^3=-2\pi mv,\qquad
E_E\Delta^4=\pi v(1+3m^2)\le4\pi.
\tag{PI8}
\]
For a Gaussian channel use the equivalent filter
\[
Y_t=t\sigma_i+B_t,\qquad
dm_t=(1-m_t^2)\,dW_t,\quad m_0=m,\quad 0\le t\le s.
\]
The endpoint is sufficient and has the PI1 law after dividing by \(\sqrt s\). This is the same finite binary filtering identity as EG; its coefficients are bounded. With \(\Delta_t=m_t-m\), Itô gives
\[
E_G\Delta_s^2\le s,\qquad
|E_G\Delta_s^3|\le6s^2,\qquad
E_G\Delta_s^4\le3s^2.
\tag{PI9}
\]
For the third bound calculation, let \(g(u)=(1-u^2)^2\), so \(|g'|\le4\). Since \(E\Delta_t=0\),
\[
|E[\Delta_tg(m_t)]|
=|E[\Delta_t(g(m_t)-g(m))]|
\le4E\Delta_t^2\le4t.
\]
The cubic Itô identity is \(E\Delta_s^3=3\int_0^sE[\Delta_tg(m_t)]dt\), giving \(6s^2\). The quartic identity is \(6\int_0^sE[\Delta_t^2g(m_t)]dt\le3s^2\).

For the variance difference, the scalar Gaussian linear trial and \(M'(s)\le v-M(s)\), where \(M(s)=E_G\Delta_s^2\), give
\[
-\pi s\le\pi v-M(s)\le\pi m^2.
\]
Reveal the other hybrid channels in a deterministic order. Their original DSS single-site budgets give
\[
E_Om^2\le2\beta_i.
\tag{PI10}
\]
This step excludes i itself, and has exactly one channel at every other coordinate. It is the EG background calculation; no independence between \(m,b,z\) is assumed.

Taylor-expand \(H(z+b\Delta)\) through degree three, with fourth-order remainder bounded by \(H_4|b|^4|\Delta|^4/24\). The constant and linear terms cancel. Since \(s\le2\pi\), the averaged second-order difference is at most
\(H_2L^2d_i^2\pi_i(\beta_i+\pi_i)\).
The cubic difference is bounded by
\[
\frac{H_3L^3d_i^3}{6}
\left(2\pi_i\sqrt{2\beta_i}+24\pi_i^2\right).
\]
The fourth remainder is at most
\[
\frac{H_4L^4d_i^4}{24}(4\pi_i+12\pi_i^2)
\le\frac5{12}H_4L^4d_i^4\pi_i.
\]
These are precisely PI6. Adjacent hybrid experiments have the same law of O. Summing their differences proves PI7.

A useful coarser form, with a numerical constant C, is
\[
|EH(Z_E)-EH(Z_G)|
\le C D_E\{H_2L^2(\beta_*+\pi_*)
+H_3L^3d_*(\sqrt{\beta_*}+\pi_*)
+H_4L^4d_*^2\}.
\tag{PI11}
\]

## 4. Complete posterior probability tails

The preceding result can be upgraded to fixed Wasserstein orders using direct martingale tails. These are tails of the *values of complete posterior means*, not a tail in their raw-spin or Hermite degree.

For the erasure experiment reveal its complete coordinates in order. The centered posterior martingale for f(X) has increment
\(b_{f,i}\xi_i(\sigma_i-m_i)\). Conditional on the past, its mean is zero, its absolute value is at most \(2\operatorname{Lip}(f)d_*\), and its variance is at most \(\operatorname{Lip}(f)^2\pi_id_i^2\). Thus
\[
P\{|E[f(X)\mid\mathsf E]-Ef(X)|\ge u\}
\le2\exp\left\{-\frac{u^2}
{2(\operatorname{Lip}(f)^2D_E+
 (2\operatorname{Lip}(f)d_*/3)u)}\right\}.
\tag{PI12}
\]
This follows directly from the conditional exponential series: for a centered increment with \(|\Delta|\le b\) and conditional variance v,
\(E[e^{t\Delta}\mid\mathcal F]\le
\exp\{t^2v/[2(1-tb/3)]\}\), \(0\le t<3/b\).
The estimate uses \(r!\ge2\cdot3^{r-2}\) for integers \(r\ge2\); multiply the conditional bounds and optimize t. Apply it to both signs.

For the Gaussian experiment reveal each site's continuous binary channel successively. During that channel the target martingale has differential
\(b_{f,i}(1-m_t^2)dW_t\).
Its total quadratic variation is bounded deterministically by
\(\operatorname{Lip}(f)^2D_G\). The exponential martingale, first with bounded finite stopping times if desired, gives
\[
P\{|E[f(X)\mid\mathsf G]-Ef(X)|\ge u\}
\le2\exp\{-u^2/(2\operatorname{Lip}(f)^2D_G)\}.
\tag{PI13}
\]
All finite filters have bounded coefficients; their concatenation preserves the observation-filtration martingale property.

Integrating these tails gives, for all real \(p\ge2\),
\[
\begin{split}
\|E[f(X)\mid\mathsf E]-Ef(X)\|_p
&\le C\operatorname{Lip}(f)(\sqrt{pD_E}+p d_*),\\
\|E[f(X)\mid\mathsf G]-Ef(X)\|_p
&\le C\operatorname{Lip}(f)\sqrt{pD_G}.
\end{split}
\tag{PI14}
\]
For bounded geometry-selected observation sets the same constants hold conditionally on that geometry. These tail statements alone do not give approximation by a finite number of posterior polynomial degrees.

## 5. Actual original Gaussian magnetization: every real scale

Return to the prescribed infinite critical free state. For every real \(N\ge1\), define
\[
w_{N,x}=e^{-|x|^2/(2N^2)},\quad
\lambda_N=\sum_xw_{N,x}G(0,x),\quad W_N=\sum_xw_{N,x},
\quad
V_N=E\left(\sum_xw_{N,x}\sigma_x\right)^2,
\quad
X_N=\frac{\sum_xw_{N,x}\sigma_x}{\sqrt{V_N}}.
\tag{PI15}
\]
Let \(F_N(i)=\sum_xw_{N,x}G(i,x)\), \(d_{N,i}=F_N(i)/\sqrt{V_N}\).
The already reviewed NPR Gaussian-convolution and infrared argument gives
\[
F_N(i)\le\lambda_N,\quad
V_N\ge cW_N\lambda_N,\quad W_N\asymp N^3,\quad
1\le\lambda_N\le CN^2,\quad d_{N,*}^2\le C/N.
\tag{PI16}
\]
For clarity, \(F_N\) is positive definite, since its spectral measure is the nonnegative covariance spectral measure multiplied by the positive discrete-Gaussian Fourier series. Thus \(F_N(i)\le F_N(0)\). The autocorrelation of w is bounded below by \(cN^3e^{-|r|^2/(4N^2)}\), uniformly over translated lattice centers and all real N, giving \(V_N\ge cN^3\lambda_N\). The infrared bound supplies the upper \(\lambda_N\le CN^2\). No critical exponent is inserted.

Fix \(0<\alpha\le\alpha_0<1\), and use the original rational mask and matched Gaussian precision
\[
s_{N,i}=\frac{\alpha w_{N,i}}{\lambda_N},\qquad
\pi_{N,i}=\frac{s_{N,i}}{1+s_{N,i}}.
\tag{PI17}
\]
Then \(\pi_i<1/2\). Weighted Schur, using \(F_N(i)\le\lambda_N\), gives
\(\|\sqrt S\,G\sqrt S\|\le\alpha\).
Covariance Cauchy–Schwarz \(dd^{\mathsf T}\preceq G\), restricted to finite windows before passage, gives
\[
D_E\le D_G\le\alpha.
\]
Moreover \(0\le G_{ij}\le1\), so the full row itself bounds its square:
\[
\beta_i\le\sum_j s_jG_{ij}^2
\le\frac{\alpha}{\lambda_N}F_N(i)\le\alpha,
\qquad \pi_*\le\alpha.
\tag{PI18}
\]
These estimates require no SQ scale sequence or lower susceptibility growth beyond \(\lambda_N\ge1\).

For a fixed finite list of Lipschitz functions define the signal-normalized complete posterior vectors
\[
U_{N,\mathsf A}
=\alpha^{-1/2}
\left(E[f_j(X_N)\mid\mathsf A]-Ef_j(X_N)\right)_{j=1}^k.
\]
Apply PI11 to
\(H_\alpha(z)=H((z-Ef(X_N))/\sqrt\alpha)\).
Equations PI16–PI18 prove, for a constant depending on the fixed functions and derivative norms,
\[
\boxed{
|EH(U_{N,E})-EH(U_{N,G})|
\le C_{H,f,\alpha_0}
\left(\alpha+N^{-1/2}+\frac1{\alpha N}\right).}
\tag{PI19}
\]
For the cubic term, \(D_Ed_*\sqrt{\beta_*}\alpha^{-3/2}
\le C N^{-1/2}\); its \(\pi_*\) contribution is smaller. The fourth term is at most \(C/(\alpha N)\).

Consequently, on **every real-scale path** satisfying
\[
\alpha_N\longrightarrow0,\qquad \alpha_NN\longrightarrow\infty,
\tag{PI20}
\]
the two complete posterior-vector laws approach one another weakly. They need not converge individually to a specified common law. For each fixed \(p<\infty\), PI14 bounds arbitrarily higher fixed moments uniformly:
\[
\|U_{N,E,j}\|_p\le C_p\operatorname{Lip}(f_j)
 (1+(\alpha_NN)^{-1/2}),\qquad
\|U_{N,G,j}\|_p\le C_p\operatorname{Lip}(f_j).
\]
Tightness and approximation by smooth bounded tests turn PI19 into weak proximity of the two laws. Higher fixed-moment uniform integrability then gives
\[
\boxed{
W_p(\operatorname{Law}U_{N,E},
    \operatorname{Law}U_{N,G})\longrightarrow0
\quad\text{for every fixed }p\ge1.}
\tag{PI21}
\]
One direct justification is by contradiction: a subsequence with positive \(W_p\) separation has weakly convergent further subsequences by tightness; PI19 identifies the two limiting laws, and the uniform higher moments upgrade each weak convergence to \(W_p\). This uses no limiting posterior optimizer and no claimed convergence of \(X_N\) itself.

Thus there exist couplings of these finite posterior vectors with vanishing fixed-p mean cost. These are couplings of their laws, not the assertion that a particular shared-noise implementation is close. A concrete choice \(\alpha_N=N^{-1/2}\) gives an \(O(N^{-1/2})\) bound in PI19. The choice \(\alpha_N=b/\sqrt{1+\log N}\) also satisfies PI20; any additional uniform likelihood-moment conclusion for that choice still needs GLM's stated spatial budget and is not assumed here.

## 6. What is compared for the entire random posterior law

PI7 also has an unnormalized consequence beyond a finite list of target means. Consider any sequence of the finite experiments, with positive variance-one X, such that
\[
\sup D_E<\infty,\quad \beta_*+\pi_*\to0,\quad d_*\to0,
\tag{PI22}
\]
and with \(EX^2=1\). Suppose the finite/countable passages are justified as below. Write
\(\nu_{\mathsf A}=\operatorname{Law}(X\mid\mathsf A)\), a random element of
\(\mathcal P_1(\mathbb R)\), equipped with \(W_1\).

The laws of these random measures are uniformly tight. Indeed
\(E\int x^2\,d\nu_{\mathsf A}=1\), and
\(\{\nu:\int x^2d\nu\le M\}\) is compact in \(W_1\): it is weakly tight, has uniform first-moment tails and is closed by lower semicontinuity.
Their smooth finite-cylinder expectations agree asymptotically by PI7. A countable separating family of bounded Lipschitz functions on \(\mathbb R\) identifies each subsequential random-measure law. Hence the bounded-Lipschitz distance between
\[
\operatorname{Law}(\nu_E)\quad\hbox{and}\quad
\operatorname{Law}(\nu_G)
\quad\text{on }\mathcal P_1(\mathbb R)
\]
tends to zero. This is an unnormalized weak comparison of complete posterior laws for this declared scalar target. It is not total variation of the statistical experiments, raw-degree summability, or finite smooth-record sufficiency. At PI20 it is also true, though the informative strengthening there is the signal-normalized finite-vector conclusion PI21.

If the additional spatial assumptions of the peer SQ calibration are separately adopted, their \(\beta_*\to0\) and our \(d_*\to0\) give PI22 at fixed bounded strength. This is a conditional use of those hypotheses, not a new audit or proof of the entire SQ chain.

## 7. Independent geometry, observation windows, and the original native record

Let C be any standard Borel geometric record sampled independently of spins, Bernoulli flags and Gaussian noises, and let \(I(C)\) be its selected observation sites. Condition on C and apply the finite results to the deterministic set \(I(C)\). Subset budgets are no larger than the displayed full budgets. All estimates are uniform in C.

For erasures, the record is
\((C,(\xi_i,\xi_i\sigma_i)_{i\in I(C)})\).
For Gaussian observations it is
\((C,(\sqrt{s_i}\sigma_i+Z_i)_{i\in I(C)})\), with **all** coordinates in \(I(C)\) present. The second experiment is never restricted to sites for which the erasure bit happens to equal one. An independent copy of the flags may be adjoined to the Gaussian record without changing its posterior.

PI7 remains valid after multiplication by an arbitrary C-measurable variable bounded by one, and for C-dependent smooth H with uniform derivative bounds. The tightness and fixed-moment arguments are uniform over deterministic choices of \(I(C)\). In particular PI21 holds for the marginal vector laws after averaging C. This establishes a common-geometry interface without coupling C to the physical spin sample.

For infinite critical applications, the order is fixed finite observation window and finite source, free outer exhaustion, positive summable source removal at fixed N, then increasing observation windows, and only then scale/strength limits. The finite Gaussian expectations are integrals against a common finite family of Gaussian mixture densities; source truncation has a deterministic coefficient tail. Conditional expectation contracts \(L^p\) on the finite-moment targets. Increasing observation sigma-fields give martingale convergence. At fixed N, \(\sum_i s_i<\infty\), and the erasure set is almost surely finite, while its complete flags remain part of the record. No claim that the infinite Gaussian noise sequence lies in \(\ell^2\) is used.

For a fixed independently sampled infinite C, finite restrictions of \(I(C)\) suffice; one need not replace C by a finite-volume current law in this proof. Uniform finite inequalities permit integration over its unchanged law and passage to the window limit.

Now take C to be precisely the original ordered-source native current record \(C_N\) of NPR. Its site set \(S_N\) is the complete marked odd-edge component, with both physical marks retained when parity cancels; an isolated double-marked root is allowed. The selecting current, the critical spin configuration and Gaussian noises are independent samples. Taking \(I(C_N)=S_N\) gives matched **weak channels on the native sites**. It does not turn the hard native record \((C_N,\sigma_{S_N})\) into an independent product mask.

## 8. A positive complete-channel benchmark and the actual native deletion loss

There is an all-real-scale positive prediction mechanism in the full original Gaussian channel, available without degree truncation. Let \(q_{N,G}\) be its full deterministic linear prediction energy for \(X_N\). Its coefficient covariance operator is \(I+\sqrt S\,G\sqrt S\), so
\[
q_{N,G}\ge\frac{D_G}{1+\alpha},\qquad
D_G=\frac{\alpha}{\lambda_NV_N}\sum_iw_{N,i}F_N(i)^2
\ge\frac{\alpha V_N}{\lambda_NW_N}\ge c\alpha.
\tag{PI23}
\]
The middle inequality is weighted Cauchy–Schwarz. The last is PI16. All finite-window benchmarks increase to the full linear benchmark; the covariance operator is bounded and bounded below by I. Therefore the complete nonlinear energy \(P_{N,G}\) is also at least \(c_{\alpha_0}\alpha\).

Couple the complete Gaussian coordinates on one space, independently of \(C_N\). Define
\[
\mathcal G_N=\sigma(C_N,(Y_i)_{i\in\mathbb Z^3}),\qquad
\mathcal G_N^{\rm nat}=\sigma(C_N,(Y_i)_{i\in S_N}).
\]
These sigma-fields are genuinely nested. The restricted record is a stochastic garbling of the hard native record, so NPR's original native bound gives
\[
P_{N,G}^{\rm nat}
=E|E[X_N\mid\mathcal G_N^{\rm nat}]|^2
\le\theta_N,\qquad
\theta_N=2\delta_N-\delta_N^2,\quad
\delta_N=(3-EX_N^4)/2.
\tag{PI24}
\]
For nonlinear Lipschitz f its restricted energy is at most
\(\operatorname{Lip}(f)^2\theta_N\) by NPR and the same data processing. Extra independent randomization cannot improve prediction from the original hard record.

By nested projection orthogonality the actual coordinate-deletion loss is
\[
\boxed{
\mathcal L_N
:=E|E[X_N\mid\mathcal G_N]-E[X_N\mid\mathcal G_N^{\rm nat}]|^2
=P_{N,G}-P_{N,G}^{\rm nat}
\ge q_{N,G}-\theta_N
\ge c_{\alpha_0}\alpha-\theta_N.}
\tag{PI25}
\]
This is an estimate in the original critical model with its actual native law. It quantifies the missing bridge. If \(\delta_N=o(\alpha_N)\), a positive fraction of the full weak-channel prediction remains outside the native-coordinate restriction. At fixed strength, any subsequence with \(\delta_N\to0\) has an order-one deletion loss. Conversely a proven \(q_{N,G}-\mathcal L_N>0\) yields
\[
\delta_N\ge
1-\sqrt{1-(q_{N,G}-\mathcal L_N)}.
\tag{PI26}
\]
The expression is used only when its parenthesis lies in \((0,1]\), as the established \(\theta_N\) bound then ensures.

No upper recovery estimate for \(\mathcal L_N\) has been proved. Thus the positive full-channel benchmark does not produce a positive Binder amplitude by itself. EG/GLM compare two complete product-channel experiments, not either one to the hard native experiment. The original need for an actual native prediction witness remains.

## 9. An exact vanishing-likelihood counterexample at the signal scale

The relative small-jump condition cannot be dropped merely because the likelihood moments are excellent. Consider n independent symmetric spins, an actual zero-coupling ferromagnet, and
\[
X_n=n^{-1/2}\sum_{i=1}^n\sigma_i,\qquad
\pi_n=\tau/n,\quad s_n=\frac{\tau}{n-\tau},\quad \tau>0
\quad(n>2\tau).
\tag{PI27}
\]
Here \(d_i=n^{-1/2}\), \(\beta_i=0\), \(D_E=\pi_n\), and
\(\kappa_s=s_n\to0\), \(T_n=ns_n^2\to0\).
Finite GLM5–GLM7 therefore give all fixed positive and inverse likelihood moments tending to one, and both output/noise entropies tending to zero. This use needs only the finite GLM theorem; no spatial hypothesis is involved. Its likelihood is also explicitly
\(\ell_n(y)=\prod_i e^{-s_n/2}\cosh(\sqrt{s_n}y_i)\).

The complete erasure posterior is exactly
\[
E[X_n\mid\mathsf E]=n^{-1/2}\sum_i\xi_i\sigma_i.
\]
After its natural \(\sqrt{\pi_n}\) normalization, its characteristic function is
\[
E\exp\!\left\{it\frac{E[X_n\mid\mathsf E]}{\sqrt{\pi_n}}\right\}
=\left[1+\frac{\tau}{n}
 \left(\cos(t/\sqrt\tau)-1\right)\right]^n
\longrightarrow
\exp\{\tau(\cos(t/\sqrt\tau)-1)\}.
\tag{PI28}
\]
The limit is the difference of two independent Poisson variables of mean \(\tau/2\), divided by \(\sqrt\tau\). It has variance one and fourth moment \(3+1/\tau\); it is not Gaussian. Already at finite n the normalized fourth moment is exactly \(3(1-1/n)+1/\tau\).

For the full Gaussian channel independence gives
\[
E[X_n\mid\mathsf G]
=n^{-1/2}\sum_i\tanh(s_n\sigma_i+\sqrt{s_n}Z_i).
\]
Since \(|\tanh u-u|\le C|u|^3\), each centered summand's linearization error has second moment \(O(s_n^3)\). Independence and symmetry imply that the error of the normalized sum is \(O(s_n^3/\pi_n)\) in squared \(L^2\), tending to zero. Its linear part is
\[
\sqrt{\frac{s_n}{\pi_n}}\frac1{\sqrt n}\sum_iZ_i
+\frac{s_n}{\sqrt{\pi_n}}X_n,
\]
whose first term is Gaussian with variance tending to one and whose second tends to zero in \(L^2\). Hence
\[
\frac{E[X_n\mid\mathsf G]}{\sqrt{\pi_n}}
\ \Longrightarrow\ \mathcal N(0,1).
\tag{PI29}
\]
In particular \(P_E/\pi_n=1\) and \(P_G/\pi_n\to1\), despite the different normalized posterior laws. Their normalized fourth moments tend respectively to \(3+1/\tau\) and 3; the latter follows by the independent summand fourth-moment formula and the same small-s expansion.

All individual influences \(d_i\) vanish here, all observation probabilities vanish, the likelihood budgets converge to their pure-noise values, and complete energies agree relatively. The obstruction is
\[
d_*^2/\pi_n=1/\tau,
\tag{PI30}
\]
so an erasure still makes an order-one jump at the signal-normalized scale. This finite-model example does not assert such behavior for the original critical model. It shows why likelihood/UI bounds for the *output marginal*, or unnormalized energy comparison alone, cannot replace the relative influence condition used in PI20–PI21.

## 10. Failed shortcuts and what the result leaves open

The first attempted upgrade was to use GLM inverse moments to sum an unbounded Hermite numerator. That does not work without a separate numerator estimate; a good denominator does not supply a degree tail. The new argument avoids that proposed exchange by working with exact binary posterior updates and their small microscopic jumps.

A second temptation was to condition on the hard native spins and reuse the same zero-background hybrid variance bound. Such conditioning changes the starting means \(m_i\). If \(r_i^{\rm nat}=E|E[\sigma_i\mid C_N,\sigma_{S_N}]|^2\), the same martingale argument gives only \(E m_i^2\le r_i^{\rm nat}+2\beta_i\), with directly pinned coordinates contributing no new gain. PI10 would therefore acquire preexisting native prediction terms, including a weighted cost \(\sum_i\pi_i d_i^2r_i^{\rm nat}\). No uniform bound of this cost by the original \(\beta_i\) was established. The valid interface instead conditions only on the independent native geometry and compares weak channels on its selected sites. It preserves the original sampling law.

A third shortcut would use a single optimal linear score as a sufficient record. NPR's connected six-vertex counterexample already excludes that inference even for a positive target. Nothing here compresses the complete Gaussian coordinate record to such a score.

PI7, PI14 and PI21 address complete posterior values and weak comparisons of their laws. They do not control raw-spin degree truncation, high-frequency removal of microscopic observations, or a fixed-power \(\mathcal S'\) field limit. The posterior-law result in §6 is for the declared scalar target with its actual variance normalization. It does not establish convergence of that prior target to a Gaussian or non-Gaussian law.

The scale in PI21 is the leading weak-signal scale \(\sqrt\alpha\). It does not compare the complete nonlinear regression residual after subtraction of the full optimal linear score at a putative \(\alpha^{3/2}\) scale. Such a claim would require the corresponding joint score control, different derivative costs and a residual-tail estimate. The leading posterior-law comparison is therefore not a proof of the cubic nonlinear gain or of a positive non-Gaussian amplitude.

The original positive Binder amplitude, an actual upper recovery bound in PI25, full all-real-mesh field convergence and conformal covariance remain open. The independent audit and its scope are recorded in [posterior-information-review.md](posterior-information-review.md).

## 11. Finite author calibration

The source record preserves the scratch script `batch13-posterior-check.py` and its output. One run checked 20 exact rational erasure-moment cases, 20 binary Gaussian-filter cases with two numerical Simpson meshes, and the independent-spin counterexample at seven sizes. Five erasure distributions, through n=64, were convolved with exact rational probabilities; the larger erasure fourth moments use the proved closed formula. The largest two-mesh discrepancy in the binary checks was below \(3.3\times10^{-15}\). This is a refinement diagnostic, not a certified quadrature error bound. At n=1024 and \(\tau=1\), the exact erasure fourth moment is \(4093/1024\), while the Gaussian quadrature gives approximately 2.9999962. The analytic proof of the two different limits is PI27–PI30; no asymptotic or critical-model claim is inferred from enumeration. This remains author calibration, separate from the completed [nonauthor review](posterior-information-review.md).
