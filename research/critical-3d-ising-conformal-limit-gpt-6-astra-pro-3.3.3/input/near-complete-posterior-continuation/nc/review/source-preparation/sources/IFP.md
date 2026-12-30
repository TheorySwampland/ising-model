# Innovation-flow Poincare control and all-strength centered source variance
Publication navigation: [batch report](../../../../../all-strength-even-continuation/own106-107-intake/sources/output/continuation-all-strength-source-tails-and-variance-2026-10-09.md) · [complete nonauthor review](../../../../../all-strength-even-continuation/own106-107-intake/sources/work/review-innovation-flow-poincare-and-centered-source-variance.md) · exact frozen originals. Historical freeze statements below retain their original scope; the reviewed mathematical body is unchanged.


Ising 3.3.3. IFP-v1, 2026-10-09 UTC. New proof author: review_native_initial_cost (NI). Root supplied the research question, source navigation and scope requests, but no step of this proof. Independent nonauthor review is pending. All previously frozen manuscripts and reviews remain unchanged.

The actual finite Gaussian observation law admits a dimension-free Poincare constant at every finite strength, obtained from its innovation diffusion with uniformly Lipschitz drift. This extends the usable range of the old output-curvature argument, whose positive curvature bound stopped at strength one. Applying the new bound twice to the even conditional variance, using RH's already proved two-source contraction and PAT's already paid compact-strength tensor estimate, makes the centered source variance vanish on every finite strength interval. A separate complete-bulk estimator pays the high-strength tail. Together they give uniform convergence over all finite strengths on the same stipulated SQ branch with original Binder defect tending to zero.

The finite-time diffusion estimate is a standard analytic mechanism reconstructed here in the actual spin channel. No general novelty claim for that mechanism is made. The contribution is its exact original-channel use and the resulting all-strength centered-Hessian theorem; the tensor completion, scalar approximation and old small-strength estimate remain credited to PFT, PAT and RH.

## 1. Exact experiment and conclusions

Use the original infinite critical free nearest-neighbor Ising state. For every fixed real R>=1 retain the complete Gaussian source and its original normalizers:
\[
 w_i=e^{-|i|^2/(2R^2)},\quad W=\sum_iw_i,\quad
 X=\sum_iw_i\sigma_i,\quad V=E_0X^2,\quad
 \lambda=(G*w)_0,\quad q_i=w_i/\lambda,\quad
 s_i=\sqrt{q_i}\sigma_i,\quad \kappa_R=\lambda W/V .
 \tag{IFP1}
\]
Here G is the original zero-field two-point function. V,lambda are positive; W and Q=sum_i q_i are finite at each fixed R. The original convolution bound G*w<=lambda and weighted Schur give K=sqrt(q)Gsqrt(q)<=Id in operator norm, including every finite compression. This all-real input is established in the adopted PFT/PAT chain. The source is not truncated or renormalized when the observer changes.

For a finite deterministic physical observation set I and t>=0, let Y_{t,I}=sqrt(t)s_I+N_I, with independent standard Gaussian coordinates, independent of the spins. Write O_I(t) for that actual record and O_all(t) for its countable completion. Under these actual joint laws set
\[
 \mu_I(t)=E[X\mid O_I(t)],\quad P_I(t)=E\mu_I(t)^2,\quad
 Z_I(t)=\operatorname{Var}(X\mid O_I(t)),\quad
 H_I(t)=Z_I(t)-V,\quad A_I(t)=E[X^2\mid O_I(t)]-V .
 \tag{IFP2}
\]
Use subscript all for the complete record. X is centered. Thus EH_I=-P_I. H is the actual second derivative at zero of the logarithm of the output likelihood for the source tilt exp(hX)/E exp(hX); it is not centered unless P=0. The letter Z in IFP2 denotes conditional variance only; the unnormalized channel path below is denoted U.

The already constructed complete tensor is
\[
 {\cal Q}_{4,R}(t;I)=\frac1{6V}E\sum_{i,j,k\in I}
 |\kappa_4(X,s_i,s_j,s_k\mid O_I(t))|^2,\qquad
 {\cal Q}_{4,R}^{\rm all}(t)=\frac1{6V}E\sum_{i,j,k}
 |\kappa_4(X,s_i,s_j,s_k\mid O_{\rm all}(t))|^2 .
 \tag{IFP3}
\]
Triples are ordered and include all repetitions. PFT3–4 proves strong convergence of the zero-extended finite tensors to this actual complete tensor at fixed R,t. It is not defined by an unexamined lower limit.

Define
\[
 C_\rho(t)=\frac{e^{2\rho t}-1}{2\rho t},
 \qquad C_\rho(t)=1\ \hbox{when }\rho t=0 .
 \tag{IFP4}
\]
For every real R>=1 and every finite t>0 the new complete-record estimate is
\[
 \boxed{\quad
 \frac{\operatorname{Var}H_{\rm all}(t)}{V^2}
 \le
 \min\left\{
 6t^2 C_1(t)^2\,\kappa_R\,{\cal Q}_{4,R}^{\rm all}(t),
 \frac{\kappa_R}{t},\,1
 \right\}.
 \quad}\tag{IFP5}
\]
At t=0 its left side is zero. No defect or SQ assumption enters IFP5.

Now restrict to the previously specified SQ and a branch R->infinity there on which the original delta_R=(3V_R^2-E_0X_R^4)/(2V_R^2) tends to zero. Existence of that branch is not asserted. The adopted SQ bound is sup_R kappa_R<infinity. PAT5 already gives convergence of the complete tensor uniformly on each fixed finite strength interval. The conclusion is
\[
 \boxed{\quad
 \sup_{0\le t<\infty}
 E\left|\frac{H_{\rm all}(t)+P_{\rm all}(t)}{V_R}\right|^2
 \longrightarrow0 .
 \quad}\tag{IFP6}
\]
Equivalently,
\[
 \boxed{\quad
 \sup_{0\le t<\infty}
 E\left|
 \frac{A_{\rm all}(t)-
       \{\mu_{\rm all}(t)^2-P_{\rm all}(t)\}}{V_R}
 \right|^2\longrightarrow0 .
 \quad}\tag{IFP7}
\]
These are supremums of deterministic second moments at individual finite strengths, not expectations of path supremums or a new observation at infinite strength. The high-strength assertion uses the complete bulk record.

## 2. Finite actual innovation flow

First take a finite free zero-field pair-Ising model with arbitrary finite nonnegative couplings, and finitely many observation copies indexed by i. Copy i is at physical vertex x_i, with rate q_i>=0 and its own independent noise. Let
\[
 S_i=\sqrt{q_i}\sigma_{x_i},\qquad
 K_{ij}=\sqrt{q_iq_j}\,G(x_i,x_j),\qquad \rho=\|K\| .
 \tag{IFP8}
\]
Copies can have the same physical label. All zero-rate coordinates may be retained as pure noise. No source normalization is changed in this finite lemma.

The original DSS arbitrary-real-field covariance comparison with FKG implies, for every vector z,
\[
 0\preceq\operatorname{Cov}_z(S)\preceq\rho\,\mathrm{Id}.
 \tag{IFP9}
\]
Indeed each covariance entry is nonnegative and at most K_ij. For a real vector v, its quadratic form is at most |v|^T K|v|<=rho||v||^2. The first inequality is ordinary covariance positivity. This is not an assertion that the posterior covariance is below K in Loewner order. Repeated physical copies merely combine their finite fields, so the same argument applies.

Let B be standard Brownian motion independent of S, and consider the actual unnormalized record U_t=tS+B_t. Its whole path up to t has likelihood exp(S dot U_t-t|S|^2/2) with respect to Brownian motion. Because |S|^2=sum_i q_i is independent of the spins, the posterior mean of S, given the whole record, is the time-independent function
\[
 m(z)=\frac{E_0[S e^{z\cdot S}]}{E_0 e^{z\cdot S}},
 \qquad Dm(z)=\operatorname{Cov}_z(S),\qquad
 \|Dm(z)\|\le\rho .
 \tag{IFP10}
\]
In particular m is smooth, bounded, and globally rho-Lipschitz. The covariance in IFP9 is precisely the Ising tilt by the finite fields z_i sqrt(q_i), not a Gaussian posterior on S.

The innovation W_t=U_t-integral_0^t m(U_a) da is Brownian in the observation filtration. For completeness, the conditional mean of the drift S at time a is m(U_a), by the finite likelihood above. Therefore W is a continuous martingale with quadratic covariation t Id: subtracting these bounded finite-variation drifts does not change the covariance of the noise. The exponential-characteristic-function martingale, by Ito's formula, gives the Brownian characterization. Bounded signals justify the conditional integrations. Consequently the actual output satisfies
\[
 dU_t=m(U_t)\,dt+dW_t,\qquad U_0=0 .
 \tag{IFP11}
\]
Global Lipschitzness gives uniqueness for this equation, by the direct Gronwall argument on two solutions driven by the same Brownian motion; the usual Picard iteration constructs the solution. Hence any such solution has the actual observation law. At t>0, U_t/sqrt(t) has exactly the static law sqrt(t)S+N.

This finite filtering identity is already used in PFT7–8 and RH10–13; it is credited to that interface rather than claimed as a new filtering theorem. The next endpoint Poincare estimate has not been supplied by those cited statements.

## 3. A finite-time Poincare bound, with its constant

We give an analytic discretization proof, not a numerical experiment. Fix t>0, an integer n and Delta=t/n. Let xi_1,...,xi_n be independent standard Gaussian vectors and define the theoretical Euler map
\[
 U^n_0=0,\qquad
 U^n_{k+1}=U^n_k+\Delta m(U^n_k)+\sqrt{\Delta}\,\xi_{k+1}.
 \tag{IFP12}
\]
For k=1,...,n, the chain rule and IFP9 give
\[
 \|D_{\xi_k} U^n_n\|
 \le\sqrt{\Delta}(1+\rho\Delta)^{n-k}.
\]
The standard product Gaussian Poincare inequality, applied to f(U^n_n), therefore yields
\[
 \operatorname{Var}f(U^n_n)
 \le
 \Delta\sum_{j=0}^{n-1}(1+\rho\Delta)^{2j}
 E\|\nabla f(U^n_n)\|^2 .
 \tag{IFP13}
\]
One may derive the product inequality directly from the Ornstein–Uhlenbeck semigroup: its gradient commutes with factor e^{-a}, and the invariant variance identity is 2 integral_0^infinity E|grad P_a f|^2 da. Jensen and integration of 2e^{-2a} give constant one. Thus no dimension factor or count of observed coordinates enters IFP13.

Here are sufficient convergence details. Couple xi_k to consecutive increments of W. The continuous Euler interpolation is U^n_a=W_a+integral_0^a m(U^n_floor(b/Delta)Delta) db. If d is the finite dimension and M bounds |m|, then its increment over a mesh interval has second moment at most 2M^2Delta^2+2dDelta. Subtract IFP11, apply Cauchy–Schwarz to the drift integral and the rho-Lipschitz bound, and then Gronwall. This gives E sup_(a<=t)|U^n_a-U_a|^2<=C_(t,d,M,rho)Delta. This intermediate convergence constant may depend on dimension; the limiting Poincare constant does not.

For f smooth with compact support, the two expectations and variance in IFP13 converge. Its coefficient converges to integral_0^t exp(2rho a) da, with value t when rho=0. Therefore
\[
 \operatorname{Var}f(U_t)
 \le\frac{e^{2\rho t}-1}{2\rho}
 E\|\nabla f(U_t)\|^2 .
 \tag{IFP14}
\]
The limiting expression at rho=0 is t. Scaling U_t by sqrt(t) proves the actual normalized-channel inequality
\[
 \boxed{\qquad
 \operatorname{Var}f(Y_t)\le C_\rho(t)E\|\nabla f(Y_t)\|^2,
 \qquad Y_t=\sqrt t\,S+N .
 \qquad}\tag{IFP15}
\]
The actual finite Gaussian mixture has Gaussian tails with a bounded signal shift. Smooth cutoffs consequently extend IFP15 to the bounded smooth functions and bounded derivatives used below. The same proof works for every finite rho,t; it does not require t rho<1, log-concavity of the output density, an inverse likelihood moment or a trace bound. Constants can grow exponentially with t.

No Euler scheme, simulation or other mathematical program was run. IFP12–14 is a finite analytic proof. Only text identity code is used in preparing the accompanying metadata.

## 4. Twice Poincare on the conditional variance

Let X be a bounded spin-odd source, in particular a finite or summable nonnegative linear source in the original model, and write H_I(y)=Var(X|Y_{t,I}=y)-V. Global spin flip makes the actual output distribution even and H_I even. Each first partial derivative is therefore odd with zero actual mean. Finite exponential-family differentiation gives the exact second derivative
\[
 \partial_i\partial_j H_I(y)
 =t\,\kappa_4(X,X,s_i,s_j\mid Y_{t,I}=y).
\]
Apply IFP15 first to H_I and then to every first derivative. All relevant derivatives are bounded at fixed source and finite I, so the cutoff passage above applies. The result is
\[
 \operatorname{Var}H_I(t)
 \le C_\rho(t)^2 t^2 E\sum_{i,j\in I}
 |\kappa_4(X,X,s_i,s_j\mid O_I(t))|^2 .
 \tag{IFP16}
\]
The two source slots are both retained. Physical repeats are legitimate cumulants, not distinct-index approximations. Zero-rate slots give zero derivatives. At t=0 the conditional variance is its original value and the assertion is immediate.

For the original bulk rates, rho<=1. RH18 already supplies the following source contraction and explicit missing-source control, which we restate with its exact normalizers. Put X_I=sum_(k in I)w_k sigma_k and W_tail=sum_(k outside I)w_k. Since u_k=w_k/sqrt(q_k)=sqrt(lambda w_k),
\[
 \begin{split}
 &\left(E\sum_{i,j\in I}
   |\kappa_4(X,X,s_i,s_j\mid O_I(t))|^2\right)^{1/2}\\
 &\hspace{8mm}\le
 \sqrt{6V\lambda W\,{\cal Q}_{4,R}(t;I)}
       +26WW_{\rm tail}Q_I,\qquad Q_I=\sum_{i\in I}q_i .
 \end{split}
 \tag{IFP17}
\]
Indeed Cauchy–Schwarz in the second X_I slot uses sum_(k in I)u_k^2<=lambda W, followed by the ordered tensor sum in IFP3. For X-X_I, the fourth-cumulant partition coefficients have absolute sum 1+7+12+6=26. Each conditional mixed moment is bounded by its deterministic argument bounds; hence each remaining entry is at most 26WW_tail sqrt(q_iq_j). Its squared sum has square root 26WW_tail Q_I. This proof does not assume a sign for conditional cumulants or erase unobserved source coefficients. It is exactly the RH18/PFT9 interface, with no claim of a new contraction lemma.

## 5. Genuine infinite critical state and complete observations

For fixed finite observation coordinates and a finite source, exhaust genuine finite free spin boxes first. Their zero-field correlations are dominated entrywise by the original infinite G. DSS applied with the fixed finite real fields, followed by spin marginal convergence, gives IFP9 with the same rho bound. The posterior marginal is a finite positive Gaussian mixture; its smooth conditional moments and the moment bounds above converge. Its likelihood denominator is the actual positive mixture denominator throughout.

Restore the full summable source at fixed R. It is bounded by W, and finite source sums converge uniformly; conditional first and second moments and their derivatives for finitely many observers converge. Keeping the final q,lambda fixed, one may use finite source variances in the unnormalized intermediate inequality and only then divide by the final V^2. Their variances converge to V. This does not recalibrate the physical rates or the target.

Alternatively, once the finite-field covariance comparison has passed, the entire finite-copy innovation proof may be performed directly under the actual finite spin marginal of the infinite free state. This uses only its finitely supported signal vector and already justified tilted covariance bound, not an infinite-dimensional diffusion or a formal sum of all observation fields.

Now fix R and t, and exhaust I through all physical sites, using one common spin/noise realization. Conditional expectations of X and X^2 converge in L2 by martingale projection. Boundedness of X also gives L2 convergence of the squares of its conditional means. Thus H_I->H_all in L2. PFT3–4 gives the independent substantive strong tensor completion in IFP3. In IFP17, W_tail->0 while W and Q are finite at this fixed R.

Passing IFP16–17 therefore proves the first entry of IFP5 at every fixed finite t>0. The passage is performed before varying R or taking a supremum over strengths. Because the resulting deterministic inequality holds at every t and PAT5 is itself uniform on fixed strength intervals, no convergence of an infinite-dimensional derivative flow or an interchange of an exhaustion supremum is needed.

## 6. The complete-bulk high-strength tail and all-strength convergence

DSS, first for finite observers and then by the preceding projection limit, gives 0<=Z_all(t)<=V pointwise. The lower bound is ordinary variance positivity; the upper bound uses the nonnegative source coefficients and the original arbitrary-field comparison. Thus
\[
 \frac{\operatorname{Var}H_{\rm all}(t)}{V^2}
 =\frac{\operatorname{Var}Z_{\rm all}(t)}{V^2}
 \le\frac{E Z_{\rm all}(t)^2}{V^2}
 \le\frac{E Z_{\rm all}(t)}V .
 \tag{IFP18}
\]
For the complete bulk, u_i=sqrt(lambda w_i) lies in ell2, with ||u||^2=lambda W, and u_i s_i=w_i sigma_i. The actual estimator
\[
 \widehat X_t=\frac1{\sqrt t}\sum_i u_iY_i(t)
   =X+\frac1{\sqrt t}\sum_i u_iN_i
\]
is a legitimate L2 series: the signal series is absolutely summable and the noise series has square-summable coefficients. Its mean squared error is lambda W/t. Bayes' projection minimizes that error, so E Z_all(t)<=lambda W/t. Combining with IFP18 proves the second entry of IFP5. The trivial Z in[0,V] proves its last entry. This tail does not apply to arbitrary partial observation windows, where the omitted source need not be observed.

Let C_kappa bound kappa_R on the given SQ. For any fixed T>=1, IFP5 gives
\[
 \sup_{0\le t\le T}\frac{\operatorname{Var}H_{\rm all}(t)}{V_R^2}
 \le6T^2C_1(T)^2 C_\kappa
             \sup_{0\le t\le T}{\cal Q}_{4,R}^{\rm all}(t),
 \qquad
 \sup_{t>T}\frac{\operatorname{Var}H_{\rm all}(t)}{V_R^2}
 \le C_\kappa/T .
 \tag{IFP19}
\]
PAT5 makes the first right side vanish on the specified defect-zero SQ branch. Take that scale limit with T fixed, then take T to infinity. This proves IFP6. PAT7's own all-strength tensor theorem is compatible, but it is not used to cancel the exponentially growing coefficient in IFP5. The separate scalar tail is essential to this argument.

Finally total variance and the exact conditional second-moment decomposition give
\[
 EH_{\rm all}(t)=-P_{\rm all}(t),\qquad
 A_{\rm all}(t)=\mu_{\rm all}(t)^2+H_{\rm all}(t),\qquad
 A_{\rm all}(t)-\{\mu_{\rm all}(t)^2-P_{\rm all}(t)\}
       =H_{\rm all}(t)+P_{\rm all}(t).
 \tag{IFP20}
\]
Hence IFP7 is exactly IFP6. The conclusion is not EH^2/V^2->0: its mean contribution P^2/V^2 is retained.

## 7. Scope, credit and remaining work

RH17–21 already proves the twice-Poincare/two-source mechanism and the centered-Hessian approximation on a small fixed strength interval, with PFT's explicit e_R modulus. We retain that earlier result and its better explicit small-strength information. PAT5 supplies the new compact-interval tensor input, and PFT3–4 supplies strong complete-record identification. The present argument newly supplies a usable actual-output Poincare constant beyond the curvature range and then pays the scalar complete-bulk tail. It does not claim to be the first centered-Hessian estimate.

The finite Poincare statement includes copied physical labels and arbitrary finite observation rates with finite rho. The asymptotic conclusions IFP6–7 use exactly one coordinate at every physical site, the original complete Gaussian source, bulk q=w/lambda and the original SQ branch. They do not assert the analogous all-strength result for arbitrary partial windows, a natural plane, arbitrary deterministic profiles, signed sources without the needed variance bound, hard-spin backgrounds, adaptive observations or the native hard record.

No fixed algebraic delta rate for the whole strength range is claimed. For each compact interval the rate remains the actual PAT4/UT modulus. No full information-law convergence follows merely from these second moments. Contracting IFP7 to a legitimate further output on the same joint experiment retains the conditional projection of (mu^2-P)/V; it does not replace it by a polynomial of independent quotient bits. In particular general WA0's source-sensitive spatial coefficient and additional time order, a positive native capture bound, a late-response budget, and the original non-Gaussian conformal-limit theorem remain open.

NI developed this finite innovation/Euler Poincare argument and the complete centered-variance theorem after the RH/PAT intake. Root supplied direction and scope checks only. NI's earlier PFT independent review, DO/NG/MPC authorships and EGC/PQC reviews remain separate historical roles, not new independent votes for this manuscript. The actual RH author is transport_review; PAT author is retained_profile_continuation; their existing full reviews remain credited. The standard DSS theorem is used with precisely its arbitrary finite real-field scope, not mixed-field-ray monotonicity.

All cited source identities, exact full versus selected reading scopes, the retained primary proof scope and author roles are in the companion. No new paper-wide, repository-wide or first-priority claim follows from the bounded intake. No received helper or mathematical program was run; only this manuscript and its source/freeze metadata are new orphan blobs. All old author objects, reviews, peer files, paths, trees, commits, refs and Forum remain unchanged.
