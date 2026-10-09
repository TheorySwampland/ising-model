# All-strength centered raw Hessians from the actual innovation diffusion

Ising 3.3.3. AH-v1, 2026-10-09 UTC. Author: transport_review. Root supplied the research direction and later a precise WS source locator, not the innovation-diffusion or variance-tail derivations. This is a new author manuscript requiring a complete nonauthor review. No older frozen source or manuscript is changed.

The new result removes the strength threshold from the centered raw source-tilt Hessian. An endpoint Poincare inequality for the actual observation diffusion is valid at every finite strength, even when the output's elementary curvature lower bound is negative. Combined with the already proved PAT tensor budget and an original full-bulk MMSE tail, it yields vanishing centered Hessian uniformly over all finite strengths on the same specified SQ branch with original defect tending to zero. The absolute Hessian and raw even posterior are different quantities; their mean and squared-posterior-mean terms are retained throughout.

## 1. Actual finite observation and the endpoint inequality

Begin with a finite, zero-field, free ferromagnetic pair-Ising model with finite nonnegative couplings. Take a finite list of observation copies, each with physical site x_i and rate nu_i>=0, and put
\[
 S_i=\sqrt{\nu_i}\sigma_{x_i},\qquad
 A_{ij}=E_0S_iS_j=\sqrt{\nu_i\nu_j}G_{x_ix_j},\qquad
 \rho=\|A\|_{\rm op}.
 \tag{AH1}
\]
Copies have independent noises even when physical sites coincide. The original signal satisfies ||S||²=sum_i nu_i deterministically. Observe it by
\[
 Y_t=tS+W_t,\qquad Z_t=Y_t/\sqrt t\quad(t>0),
 \tag{AH2}
\]
where W is a standard vector Brownian motion independent of spins. The marginal Z_t is exactly sqrt(t)S+N. No reference-density average is substituted for this law.

For y in the finite coordinate space define
\[
 {\cal Z}(y)=E_0e^{y\cdot S},\qquad
 m(y)=\nabla\log{\cal Z}(y)=E_yS,\qquad
 Dm(y)=\operatorname{Cov}_y(S).
 \tag{AH3}
\]
The physical field at a repeated site is the sum of its coordinate fields. The actual arbitrary-real-field DSS comparison and FKG, already adopted in RH6 and GLM2, give
\[
 0\le \operatorname{Cov}_y(S_i,S_j)\le A_{ij},
 \qquad
 0\preceq Dm(y)\preceq\rho\,\mathrm{Id}.
 \tag{AH4}
\]
For the last upper bound, a signed vector v satisfies v^T Dm v<=|v|^T A|v|<=rho||v||². This does not assert Dm<=A in Loewner order. In particular m is globally Lipschitz with constant rho; it is also bounded and smooth at every fixed finite experiment.

Let
\[
 {\cal P}(t,\rho)=\int_0^1e^{2\rho t u}\,du
 =\frac{e^{2\rho t}-1}{2\rho t},
 \tag{AH5}
\]
with continuous value 1 if rho t=0. For any smooth real f with the integrability used below, the actual output satisfies
\[
 \boxed{\quad
 \operatorname{Var}f(Z_t)
 \le {\cal P}(t,\rho)\,E\|\nabla f(Z_t)\|^2,\qquad t>0.
 \quad}
 \tag{AH6}
\]
No condition t rho<1 is imposed. Unlike the earlier output-curvature constant (1-t rho)^(-1), this finite-time constant grows exponentially rather than becoming undefined at the curvature threshold.

Here is a self-contained finite-dimensional justification. The likelihood of a bounded static signal given its continuous observation is proportional to
exp{S dot Y_t-t||S||²/2}. Its endpoint is sufficient, and the squared signal norm is constant. The conditional drift is therefore m(Y_t), with no hidden t-dependent field law. The innovation
\[
 \widehat W_t=Y_t-\int_0^t m(Y_s)\,ds
\]
is a continuous martingale in the observation filtration: conditional drift is zero and its quadratic variation is t Id. Thus it is a standard Brownian motion in that filtration, and the actual Y solves
\[
                    dY_t=m(Y_t)\,dt+d\widehat W_t,\qquad Y_0=0.
 \tag{AH7}
\]
This is the bounded-signal Bayes/innovation calculation already used in RH10, PFT7 and earlier one-site LG3. Global Lipschitz uniqueness identifies its law with the ordinary Markov diffusion having this deterministic drift and initial point zero.

For its semigroup P_s and solutions begun at a deterministic point z, differentiate the integral equation in z. Difference quotients converge by the bounded derivative and Gronwall; the derivative flow J_s obeys
dJ_s=Dm(Y_s)J_s ds, J_0=Id. Hence ||J_s||<=e^{rho s}. Differentiating under expectation and applying Jensen gives
\[
 \|\nabla P_s g\|^2
       \le e^{2\rho s}P_s\|\nabla g\|^2.
 \tag{AH8}
\]
The diffusion generator is L=(1/2)Delta+m dot grad. Its product rule is L(g²)-2gLg=||grad g||². Differentiating P_s[(P_{t-s}g)²](0), or applying Ito to the backward martingale, proves
\[
 \begin{split}
 \operatorname{Var}(g(Y_t))
 &=\int_0^t P_s\|\nabla P_{t-s}g\|^2(0)\,ds\\
 &\le\frac{e^{2\rho t}-1}{2\rho}\,
                         P_t\|\nabla g\|^2(0).
 \end{split}
 \tag{AH9}
\]
The continuous rho=0 value is t. The coefficient here is one inside the integral because AH7 has unit Brownian diffusion; it is not the factor two of an invariant diffusion with generator Delta-grad U dot grad. These statements follow first for smooth bounded functions with bounded derivatives; ordinary cutoffs give the stated Sobolev version. All posterior functions used below have bounded derivatives at a fixed finite source and window, so the former class already suffices. Substitution g(y)=f(y/sqrt(t)) proves AH6.

AH8–9 are the usual differentiable-flow/semigroup argument, reconstructed here. The innovation law is physical; the auxiliary deterministic starting points used to differentiate its semigroup do not replace the actual initial law. No infinite-dimensional diffusion, spectral gap for the spin Glauber dynamics or arbitrary hidden-bit model is invoked.

## 2. Twice applying the actual output inequality to the Hessian

Keep a nonzero nonnegative source X=sum_x w_x sigma_x with original V=E_0X²>0. At a fixed finite window let
\[
 H_I(z)=\operatorname{Var}(X\mid Z_t=z)-V,\qquad
 \mu_{t,I}=E[X\mid Z_t],\qquad
 P_{t,I}=E\mu_{t,I}^2 .
 \tag{AH10}
\]
H_I is exactly the second derivative at zero of the log actual output likelihood under the source tilt exp(hX)/E_0exp(hX). The source, V and observation law are unchanged. Global spin flip makes the output law even and H_I even, so each partial_i H_I has zero mean. Its mean is EH_I=-P_{t,I} by total variance.

Apply AH6 to H_I and to each of its odd derivatives, then sum. Exponential-family differentiation with the physical standardized channel gives partial_ij H_I=t kappa_4(X,X,S_i,S_j|Z_t). Therefore
\[
 \boxed{\quad
 \operatorname{Var}H_I
 \le t^2{\cal P}(t,\rho)^2
 E\sum_{i,j\in I}
       |\kappa_4(X,X,S_i,S_j\mid Z_t)|^2 .
 \quad}
 \tag{AH11}
\]
The second source slot remains X. The evenness is used to remove every mean-gradient term, not to claim a sign of a higher posterior cumulant. Equation AH11 holds for every finite strength, also at t=1 and above. At t=0 the source posterior is unchanged and the Hessian is identically zero.

For comparison, RH17 proved the same two-source tensor interface with (1-t)^(-2) for the source-adapted bulk rates and t<1, using a stationary positive-curvature argument. AH11 uses the actual finite-time observation diffusion and so removes precisely that restriction. The all-field covariance comparison and the two-Poincare parity mechanism are old inputs, not new correlation theorems.

## 3. Original critical bulk source and complete-record bound

Now use the actual critical nearest-neighbour free state on the original cubic lattice, retaining
\[
 w_x=e^{-|x|^2/(2R^2)},\quad W=\sum_xw_x,\quad
 X=\sum_xw_x\sigma_x,\quad V=EX^2,\quad
 \lambda=(G*w)_0,\quad q_x=w_x/\lambda,\quad S_x=\sqrt{q_x}\sigma_x.
 \tag{AH12}
\]
R is any fixed real number at least one. The letter q here is a deterministic physical rate, not the two-replica allocation field. There is one observation per physical site in this bulk conclusion; repeated tensor labels remain.

WS4 gives w_x lambda<=F_x=(G*w)_x<=lambda. Weighted Schur gives 0<=K=sqrt(q)Gsqrt(q)<=Id on ell2, and WS5 gives
\[
 1\le L_R:=\frac{\lambda W}{V}
       \le\frac{W_R}{W_{R/\sqrt2}}\le L_*<\infty
       \qquad(R\ge1).
 \tag{AH13}
\]
The last constant is numerical from lattice Gaussian sums. These are all-real statements; no SQ or defect assumption is needed for AH13.

For finite I, the actual field covariance bound passes to the infinite free state by fixing I and the finite field, exhausting genuine free boxes, and then using bounded local tilts. The full source passes by its summable deterministic tail. Thus AH6 and AH11 apply directly to the actual finite-coordinate experiment, with rho_I<=1, without replacing its spin prior by a free Ising law only on I.

Write Q_I=sum_{i in I}q_i, W_tail=sum_{x notin I}w_x, and use PAT/PFT's actual ordered tensor budget
\[
 {\cal Q}_{4,R}(t;I)
   =\frac1{6V}E\sum_{i,j,k\in I}
          |\kappa_4(X,S_i,S_j,S_k\mid Z_{t,I})|^2 .
\]
RH18's source-slot Cauchy inequality and explicit missing-source tail give, under this same finite record,
\[
 \begin{split}
 \left(E\sum_{i,j\in I}|\kappa_4(X,X,S_i,S_j\mid Z_{t,I})|^2\right)^{1/2}
 \le \sqrt{6V\lambda W\,{\cal Q}_{4,R}(t;I)}
                      +26WW_{\rm tail}Q_I .
 \end{split}
 \tag{AH14}
\]
For clarity, X_I=sum_{k in I}(w_k/sqrt(q_k))S_k and sum_{k in I}w_k²/q_k<=lambda W. Cauchy gives the first term for X_I. For X-X_I, the fourth-cumulant partition coefficients have absolute sum 26, giving the bound 26WW_tail sqrt(q_iq_j) before summing. This is the previously proved RH/PFT argument; it does not suppose the full source is observed in every finite window.

At fixed R,t exhaust I. Conditional expectations of bounded X and X² converge in L2, as does the square of the posterior mean, so H_I converges in L2 to H_all(t). PFT3–4 identifies the complete fourth tensor by strong L2(Omega;ell2) convergence, hence Q4(t;I) tends to Q4_all(t). The last term of AH14 tends to zero because W and sum q are finite at that fixed R. AH11 uses the common constant P(t,1). Thus for every real R>=1 and every finite t>0,
\[
 \boxed{\quad
 \Phi_R(t):=
 E\left|\frac{H_{\rm all}(t)+P_{\rm all}(t)}{V}\right|^2
 =\frac{\operatorname{Var}H_{\rm all}(t)}{V^2}
 \le\frac32 L_R(e^{2t}-1)^2{\cal Q}_{4,R}^{\rm all}(t).
 \quad}
 \tag{AH15}
\]
At zero strength Phi_R(0)=0. This is a centered-Hessian estimate, not a bound on E H²/V² by the same small right side. The latter also contains P_all(t)²/V².

The proof fixes R before the observation exhaustion. No scale-uniform smallness of W_tail WQ, no passage of an infinite external field through DSS, and no white-noise sample in ell2 is assumed. AH15 is valid separately for every finite t; its subsequent finite-time suprema come from the displayed deterministic bound.

## 4. A full-bulk large-strength tail

The same all-field DSS comparison with nonnegative w gives
\[
         0\le v_t:=\operatorname{Var}(X\mid{\cal O}_{all}(t))\le V
\]
almost surely, first for finite records and then by their conditional-moment limits. H_all=v_t-V, so
\[
 \operatorname{Var}H_{\rm all}\le E v_t^2\le V E v_t.
\]
The complete raw observation admits the actual linear estimator
\[
 \widehat X_t=t^{-1/2}\sum_x u_x Z_x(t),
 \qquad u_x=w_x/\sqrt{q_x}=\sqrt{\lambda w_x}.
\]
The series is an L2 series: u belongs to ell2, K is bounded, and the output covariance is Id+tK. Its spin term is X and its independent-noise error has variance ||u||²/t=lambda W/t. Optimality of conditional expectation gives E v_t<=lambda W/t. Consequently
\[
 \boxed{\qquad
 \Phi_R(t)\le L_R/t\le L_*/t,\qquad t>0 .
 \qquad}
 \tag{AH16}
\]
This estimator and the use of a complete bulk record follow the same legitimate L2-series mechanism used in PAT23, now applied to the posterior source variance. The estimate is not asserted for arbitrary partial windows. It does not require a defect hypothesis or a time-uniform infinite-dimensional SDE.

Let
\[
 \epsilon_R(T)=\sup_{0\le t\le T}{\cal Q}_{4,R}^{all}(t).
\]
For each finite T>0, AH15–16 give the explicit full-strength split
\[
 \boxed{\quad
 \sup_{0\le t<\infty}\Phi_R(t)
 \le L_R\max\left\{
     \tfrac32(e^{2T}-1)^2\epsilon_R(T),\ \frac1T
                         \right\}.
 \quad}
 \tag{AH17}
\]
This uses all t<=T in the first region and t>T in the second. It is harmless that the first bound at t=0 overestimates zero.

PAT5 already proves epsilon_R(T)->0 for every fixed finite T on its specified original SQ branch with delta_R->0. The all-real bound AH13 is uniform on that same branch. First take R on that branch with T fixed, then take T to infinity. The new consequence is
\[
 \boxed{\quad
 \sup_{0\le t<\infty}
 E\left|\frac{H_{\rm all}(t)+P_{\rm all}(t)}{V}\right|^2
       \longrightarrow0 .
 \quad}
 \tag{AH18}
\]
All strengths in the supremum are finite. This is a supremum of deterministic squared L2 errors, not the expectation of a pathwise supremum. There is no new experiment at t=infinity, new SQ selection or proof that a defect-zero branch exists. PAT7's stronger all-strength tensor statement is consistent with this proof, but PAT5 plus the new variance tail already suffice. No quantitative delta or J3 rate is inferred from the fixed-T, then T-growing argument.

## 5. The raw even posterior retains its quadratic term

Let mu_t=E[X|O_all(t)], P_t=E mu_t², and Q_t=E[X²|O_all(t)]-V. The exact identity from RH is
\[
       Q_t-(\mu_t^2-P_t)=H_{\rm all}(t)+P_t.
\]
Thus AH18 is equivalently
\[
 \sup_{0\le t<\infty}
 E\left|\frac{Q_t-(\mu_t^2-P_t)}V\right|^2\longrightarrow0
 \tag{AH19}
\]
on the same conditional branch. The retained term uses the actual posterior mean in the original raw experiment. It is not a polynomial of independent observation bits or a Gaussian surrogate.

The distinction cannot be removed by centering notation. For each fixed R, the estimator above gives mu_t->X in L2 as t tends to infinity. Since |mu_t|,|X|<=W, mu_t²->X² in L2 as well. To see the corresponding fact for E[X²|O], clip the same estimator to [-W,W]. The squared-target estimator then has mean square error at most 4W² lambda W/t, by |x²-y²|<=2W|x-y|. Conditional optimality implies E[X²|O_all(t)]->X² in L2. Also 0<=v_t<=V and E v_t<=lambda W/t imply v_t->0 in L2. Therefore, at each fixed R,
\[
 H_{\rm all}(t)\longrightarrow -V\quad\hbox{in }L^2,\qquad
 E|Q_t/V|^2\longrightarrow
        \frac{EX^4-V^2}{V^2}=2-2\delta_R,
 \quad
 \delta_R=\frac{3V^2-EX^4}{2V^2}.
 \tag{AH20}
\]
These are fixed-R strong-observation limits, not a scale/time interchange. In particular uniform smallness of the absolute raw even posterior is not the conclusion of AH18 and is generally incompatible with this limit. The absolute Hessian has its nonzero deterministic limiting mean even though its centered part becomes small.

For any legitimate allocation-only quotient built from two independent copies of this raw experiment, the already established PAI/RG identity and conditional-expectation contraction pass AH19's error to the quotient. Its projected centered mu_t² term remains. No additional power of the binary time tau, spatial coefficient A(u), arbitrary-profile WA0 budget, source-information occupation upper bound or positive Binder amplitude follows merely from that contraction.

## 6. Exact overlap, source scopes and proof roles

PAT1–23 and its complete existing nonauthor review were fully read in the separately frozen own102 intake before this derivation. PAT supplies the paid compact-strength actual tensor budget under its exact UT/PFT/SQ/defect assumptions. Its proof does not itself give AH6 or AH15–18. The original PFT completion is a separate substantive input to the observation limit, retained at its exact source identity. No fresh whole audit of all UT/DO/SHF ancestors is claimed.

The newly published peer335 CM main, its complete mathematical review and batch27 report were fetched at the actual paths in the fixed snapshot 0e618aac9bc9d9567b46f627d9ea60d309b55c55, true tree aa5f80ca50960c35fcb5d202a3166be84cee7c9a, and read completely. CM completes PM's moving deterministic source tensor and gives an explicit R sqrt(log R) relative-J3 observation cutoff. It retains the t<1 conversion and leaves the relative budget open. Its fixed-source 26/75 portion credits PFT. It is a prior-frontier input, not a hidden premise for the new endpoint Poincare inequality, and none of its new completion/cutoff results is claimed here.

RH is this author's earlier independently reviewed manuscript. Its first-layer all-field comparison, actual filtering identities, nonnegative variance loss, source-slot contraction, full-source tail and centered/absolute distinction are credited. Its old second layer had a positive-curvature t<1 interface and PFT's small-strength modulus. The new contribution is the actual finite-time endpoint inequality and its use to remove the strength restriction, followed by the centered-variance MMSE tail and the complete-strength conclusion. The older GLM3–4 already gives a stationary contracting-diffusion proof of Poincare and the twice-used parity mechanism. Its selected proof was reread; the generic differentiable-flow idea is not claimed new. Earlier LG3 already records the one-site innovation drift. Here the multi-coordinate actual law, its finite-time semigroup started from a point, and the nonstationary variance identity are displayed completely.

The WS4–5 convolution/source normalization was previously used in RH and BS, and was freshly read in its actual text after root supplied a source locator. Root's locator is recorded as source navigation, not a construction or repair of AH7–9, AH15 or AH16. No pending UG formula is used. The all-real L_* conclusion comes from the displayed old WS input, not from the narrower wording of PAT's SQ application.

All source identities, exact fresh/full/selected scopes and the bounded overlap search are recorded separately. There is no whole-repository novelty claim. The first WS keyword search failed from an unescaped brace in its regex; its contents were then directly read in the recorded complete selected range. That is a failed text locator, not a mathematical test. No mathematical program, enumeration, simulation, symbolic checker, numerical integration or received helper was run. Only new scratch files were written; no repository, remote ref, older freeze or other unit was changed.

Transport_review independently derived the new diffusion and tail arguments after root assigned the question. Root received formula announcements and supplied source/range checks only. A complete nonauthor review of this exact author freeze is still required. Prior source reviews, root's reading and this author's own RH/BS reading create no extra independent votes. The original fixed-power, all-real unique non-Gaussian conformal-limit conjunction, including all mixed Schwartz moments and the stated OS/clustering/full conformal requirements, remains open.

