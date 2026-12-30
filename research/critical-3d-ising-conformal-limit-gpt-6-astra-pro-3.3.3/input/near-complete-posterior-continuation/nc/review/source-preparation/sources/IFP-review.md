# Complete independent review of innovation-flow Poincare and centered source variance
Publication navigation: [batch report](../../../../../all-strength-even-continuation/own106-107-intake/sources/output/continuation-all-strength-source-tails-and-variance-2026-10-09.md) · [reviewed main](../../../../../all-strength-even-continuation/own106-107-intake/sources/work/innovation-flow-poincare-and-centered-source-variance.md) · exact frozen originals. Historical freeze statements below retain their original scope; the reviewed mathematical body is unchanged.


Ising 3.3.3. Reviewer: retained_profile_continuation. Reviewed author: review_native_initial_cost (NI). 2026-10-09 UTC.

**PASS for IFP1--IFP20 and every unnumbered proof and stated limit. Required mathematical or source-scope corrections: none.** This is a complete nonauthor review of the two exact IFP-v1 objects below. The original objects remain unchanged. The verdict does not count as another review of PAT, PFT, RH or any earlier source.

## 1. Exact candidate, first access and roles

The exact main is innovation-flow-centered-variance/innovation-flow-poincare-and-centered-source-variance.md, Git blob 15df06920a56080733cf4f8795a956e8c239808a, 20044 UTF-8 bytes /247 LF, SHA256 6c731fb197be2a1693a53f7d81c677ac36031f6d8891bf3e1590cbff82cdeed6. Its source-and-freeze.json is blob f1159c67086afe0de1afb9e4581ed266de0a1125, 19896 bytes /263 LF, SHA256 f94e5af05cc4bd641794fcfc5f7a14059c4cad2b2ff13c44b192f7053ba5316a.

The author/coordinator reported preparation at03:41:40 UTC, two creations at03:41:58 and complete remote readback at03:42:05. My first retrieval request was actually clocked at03:42:54; both complete objects were first obtained and identity-checked at03:42:55 UTC. I read the entire247-LF main and263-LF metadata, then reconstructed the proof and needed source passages. Before this freeze I received only a possible future review assignment, no unpublished proof, construction or repair. I supplied no IFP mathematical input.

NI is the sole new IFP author. Root supplied the problem, navigation and scope requests, with no new proof step recorded. I authored PAT and coauthored PFT/UT; my review of their uses below is not independent review of my own older theorems. Their separately frozen nonauthor reviews remain separate events. My WTC successor was frozen before this assignment; NI had not read it before the IFP freeze, and it is not an IFP premise or a premise of this review. Previous NI reviews of PFT/EGC/PQC and NI's earlier DO/NG/MPC authorships do not give NI an independent vote for IFP.

## 2. Original law, source and finite covariance: IFP1--IFP9

The complete source X=sum w_i sigma_i is bounded by W at each fixed real R. Its original V and lambda remain positive and finite; q=w/lambda is unchanged when the source is temporarily truncated or the observer is exhausted. The stationary positive-definite covariance and nonnegative lattice-Gaussian Fourier transform give G*w<=lambda; weighted Schur then gives 0<=K<=Id on ell2. This is the stated all-real input, not a new choice of SQ.

The definitions satisfy Z_I=Var(X|O_I), H_I=Z_I-V and A_I=E[X²|O_I]-V. In particular H_I is not a centered random variable in general. The usual source-tilt output likelihood is E[e^(hX)|O_I]/E[e^(hX)], so its second logarithmic derivative at zero is indeed H_I. The complete tensor uses original6V, ordered triples and all repeated physical indices.

In the finite lemma each observation copy has its own independent noise. Copies may refer to the same physical spin. The original covariance K_ij=sqrt(q_i q_j)G(x_i,x_j) includes those repetitions, and rho is its actual operator norm, which may increase with copying. For every finite real field DSS and FKG give nonnegative posterior entries bounded entrywise by K. For a signed v,
v^T Cov_z(S)v<=|v|^T K|v|<=rho||v||².
Ordinary covariance positivity gives the other inequality. This justifies IFP9; it does not assert the generally stronger Loewner bound by K itself. Zero-rate coordinates are pure noise.

## 3. The actual innovation equation: IFP10--IFP11

For a fixed signal realization, U_a=aS+B_a has Brownian path likelihood exp(S dot U_t-t|S|²/2). Since |S|²=sum q_i is deterministic, even with repeated physical copies, the posterior equals the original spin law tilted by U_t dot S. This leaves the couplings unchanged and aggregates finite real fields at coincident physical sites. Thus its conditional mean is exactly the time-independent
m(z)=E_0[S e^(z dot S)]/E_0[e^(z dot S)],
and differentiating gives Dm(z)=Cov_z(S).

The signal is bounded in finite dimension; hence m is bounded, smooth and globally rho-Lipschitz by IFP9. The endpoint is sufficient for the complete observation path. For a bounded observation-past test function, conditioning the signal drift yields E[S|past]=m(U_a). Subtracting its integral therefore makes W_a=U_a-integral m(U_b)db a continuous observation-filtration martingale. Its quadratic covariation remains aId. The Brownian characterization, equivalently the exponential-characteristic-function martingale calculation, proves that W is Brownian in this actual filtration.

It follows that the actual output satisfies dU=m(U)dt+dW with U_0=0. Bounded Lipschitz drift gives a pathwise Picard solution and Gronwall uniqueness. The actual construction is one such solution, so using that SDE for the output law does not introduce a replacement prior. At t>0, U_t/sqrt(t) has the exact static mixture sqrt(t)S+N. For rho=0, K_ii=q_i forces all rates to be zero, and the equation is pure Brownian motion.

## 4. Dimension-free endpoint Poincare: IFP12--IFP15

For Delta=t/n the mathematical Euler recursion has derivative
D_(xi_k)U_n=sqrt(Delta) product_(j=k)^(n-1)[Id+Delta Dm(U_j)].
Order is relevant to that matrix product, but its norm is bounded by sqrt(Delta)(1+rhoDelta)^(n-k) without commutativity. Applying product-Gaussian Poincare and the chain rule therefore gives
\[
 \operatorname{Var} f(U_n)
 \le a_n E|\nabla f(U_n)|^2,\qquad
 a_n=\Delta\sum_{j=0}^{n-1}(1+\rho\Delta)^{2j}.
\]
This is a bound on the norm of each whole Jacobian acting on the same gradient. It does not sum entrywise matrix bounds with a hidden dimension cost. The standard Gaussian constant one also follows from the OU variance identity with factor2 and gradient factor e^(-a), as recalled by the author.

I checked the convergence argument explicitly. Couple the Euler increments to one driving Brownian motion, and write its continuous interpolation. The mesh increment has second moment at most2M²Delta²+2dDelta, where |m|<=M and d is finite. If E_a denotes the difference from the exact SDE, Cauchy--Schwarz and Lipschitzness give
\[
 E\sup_{s\le a}|E_s|^2
 \le 2t\rho^2\int_0^a E\sup_{r\le b}|E_r|^2\,db
       +C_{t,\rho}\int_0^a(2M^2\Delta^2+2d\Delta)\,db .
\]
Gronwall yields the claimed O(Delta) mean-square path error at fixed finite dimension. Dimension enters this intermediate convergence bound only. For compactly supported smooth f, f and grad f are bounded continuous, so both sides of the Poincare inequality pass to the actual endpoint law.

The coefficient tends to integral_0^t e^(2rho a) da=(e^(2rho t)-1)/(2rho), with limit t at rho=0. Substituting f(u)=g(u/sqrt(t)) divides the coefficient by t and gives exactly
C_rho(t)=(e^(2rho t)-1)/(2rho t).
There is no extra factor2 and no residual factor t. Gaussian-mixture tails with bounded shifts permit smooth cutoffs for the bounded functions and bounded derivatives used later. The result requires neither output log-concavity nor t rho<1. It holds at every finite rho,t, with an exponentially growing constant; it is not claimed uniform in strength.

The Euler scheme is an analytic proof device. Neither the author nor this reviewer executed an Euler computation or any other mathematical program.

## 5. Two uses of Poincare and the full second source: IFP16--IFP17

For a bounded spin-odd target, global spin/noise flip makes the actual output law even and H_I(y) even. Every first derivative is odd and has actual mean zero. The first Poincare inequality applies to H_I after subtracting its mean; the second applies separately to the already centered first derivatives. Hence
Var H_I<=C_rho(t)² E||D²H_I||_HS².

Exponential-family differentiation of Var(X|Y) inserts an observed signal in the joint cumulant. Twice differentiating gives exactly
partial_ij H_I=t kappa_4(X,X,s_i,s_j|Y).
Both X slots are retained, including when physical labels coincide. This proves IFP16 with t² and no additional factorial. For the bounded source and finite observation list, the required conditional moment derivatives are bounded, making the cutoff justification valid. At t=0, the record is pure noise and H_I=0.

The second-source contraction is the earlier RH18 mechanism, not a new IFP discovery. Split X=X_I+(X-X_I). In the X_I slot use u_k=w_k/sqrt(q_k) and Cauchy--Schwarz:
\[
 \sum_{ij\in I}|\kappa_4(X,X_I,s_i,s_j)|^2
 \le\left(\sum_{k\in I}u_k^2\right)
       \sum_{ijk\in I}|\kappa_4(X,s_k,s_i,s_j)|^2.
\]
Since sum u_k²<=lambda W, taking expectation and square root gives sqrt(6V lambda W Q4(t;I)). For the other slot, the four argument bounds are W,W_tail,sqrt(q_i),sqrt(q_j). The absolute fourth-partition coefficient sum26 gives each entry at most26WW_tail sqrt(q_iq_j). Its ordered double-square norm is26WW_tail Q_I. The triangle inequality in the same actual L2 tensor space proves IFP17 exactly. No conditional cumulant sign or assumption that the source lies in the window is used.

## 6. Free-state and complete-record passages

Fix finite source and observation coordinates and exhaust genuine finite free spin boxes. Their zero-field correlations are entrywise bounded by the original free G; finite arbitrary real-field tilts have bounded local likelihood ratios before fixing the output. The resulting finite observation law is a strictly positive finite Gaussian mixture. Its source-weighted moments and derivatives converge, with a common Gaussian/exponential-linear integrable envelope at fixed parameters. Thus the covariance ceiling, endpoint Poincare statement and target bounds reach the actual original finite-coordinate marginal.

Restore the full summable source with the final q and lambda unchanged. Source sums converge uniformly in spin configurations, as do their first two powers; conditional cumulants and their fixed-window derivatives therefore pass. The author correctly allows intermediate source variances in unnormalized formulas and divides only by the intended final V². This is not a window-dependent normalization.

At fixed R,t, exhaust observers on one common spin/noise realization. Conditional expectations of X and X² converge in L2. Since |X|<=W, the squared conditional means converge in L2 as well. Hence H_I->H_all in L2 and its variance converges. Independently, PFT3--4 gives strong L2(Omega;ell2) convergence of the ordered fourth tensor, using Q<infinity, the 26 envelope and the 75 conditional-increment bound. This is a substantive strong completion, not a reversal of Fatou.

In IFP17 the explicit extra term tends to zero because W and Q are fixed while W_tail decreases to zero. Using rho<=1 and the monotonicity C_rho(t)<=C_1(t) then proves the first term in IFP5. All limits are taken for each fixed finite t before scale asymptotics. No infinite-dimensional innovation process, formal infinite external field or passage through an exhaustion supremum is needed.

## 7. High-strength scalar tail and centering: IFP18--IFP20

The full source has nonnegative coefficients. For each finite observer, arbitrary-field DSS therefore bounds its posterior variance between0 and V. The fixed-R projection limit passes this almost surely (or through an L2-convergent subsequence for each fixed t) to0<=Z_all(t)<=V. Consequently
\[
 \operatorname{Var}H_{\rm all}
 =\operatorname{Var}Z_{\rm all}
 \le E Z_{\rm all}^2\le V E Z_{\rm all}.
\]
This use of the sign of the original source is essential; it is not an arbitrary signed-source statement.

In the complete bulk record, u_i=sqrt(lambda w_i) has squared norm lambda W. The linear series t^(-1/2)sum u_iY_i equals X plus independent Gaussian noise of variance lambda W/t. The signal sum is absolutely summable, and the noise series is L2 convergent. It is a legitimate estimator, so Bayes optimality gives E Z_all<=lambda W/t. Together with the trivial bound Z_all<=V, this proves the second and third entries of IFP5. The constant1 there is valid, though not asserted optimal. An omitted-source partial window would not support this estimator.

For t<=T, both t² and C_1(t)=integral_0^1 e^(2tu)du are increasing, so the compact bound in IFP19 is correct. On the given SQ, kappa_R is bounded and PAT5 sends the compact-time tensor supremum to zero. For t>T the separate scalar bound is C_kappa/T. First take the scale limit at fixed T, then T to infinity. This proves IFP6. The proof does not multiply an all-strength vanishing tensor by an unbounded exponential coefficient and call the product small.

Finally E Z_all=V-P_all, hence EH_all=-P_all. Also A_all=mu_all²+H_all pointwise. Thus IFP20 gives IFP7 exactly. The centered error is Var H_all/V²; EH_all²/V² also contains the generally nonzero term P_all²/V². Neither that mean nor the true quotient projection of mu_all²-P_all is discarded.

## 8. Disposition and source-reading boundaries

| Portion | Independent disposition |
|---|---|
| IFP1--4 | Original source, actual record and complete repeated-index tensor; centered versus noncentered quantities correct |
| IFP8--11 | Correct copied-coordinate norm, deterministic likelihood compensator, actual innovation equation and Lipschitz drift |
| IFP12--15 | Correct full Jacobian estimate, finite Euler convergence and normalized endpoint Poincare constant at every finite strength |
| IFP16--17 | Exact two-source derivative, even/odd centering, previously paid source contraction and explicit missing-source term |
| Free/source/observer limits | Fixed parameters first; actual mixture and strong tensor completion, no false Fatou or infinite SDE |
| IFP5 and IFP18 | Correct all-real three-term upper bound and complete-bulk estimator tail |
| IFP6--7 and IFP19--20 | Correct same-SQ all-strength centered conclusion, original mean retained, deterministic supremum of moments only |
| Scope and attribution | RH small-strength priority and PAT/PFT inputs correctly retained; no native floor, natural-plane or full information-law claim |

Fresh full source readings for this new review are RH232, its full review205 and PAT's complete published review289. PAT's raw260, PFT286 and PFT's review217 were completely reread immediately before this assignment during WTC, and retained here as such. PAT's published262-LF body was freshly acquired and shown to equal that exact260-LF raw after deleting only the two navigation lines; its new navigation was read. PFT LF1--145 was additionally reread in this review. These are distinct actual full, partial and retained scopes, not multiple reviews of the same theorem.

The four RH/PAT published main/review paths were independently fetched at their immutable pins, with exact whole strings and returned path SHAs matching their blobs. PFT and its review are their exact raw frozen objects. No full repository tree census was performed. The author's GLM deduplication object and EGCR metadata are not mathematical premises for the new proof and were not newly retrieved in this review. No whole-paper or repository-wide priority claim is made.

I attempted to reopen official DSS v3 at its theorem/corollary ranges, but both web returns were timeouts (turn773view0 and turn773view1). They supply no new primary reading. The needed finite arbitrary-real-field covariance theorem remains the previously read, exactly scoped input: my EGC work read the setup/statements at renderer45--84 and the two corollary proofs263--286, not the entire paper. NI's separate complete finite-proof reading in its source metadata is NI's reading, not mine. The adopted RH and PAT proofs also explicitly restate the precise DSS contract. The IFP diffusion and Gaussian Poincare proof are reconstructed in the manuscript and above, without an unexamined new primary theorem.

No received helper, mathematical program, simulation, symbolic checker, enumeration, shell or filesystem was used. Identity checks use my own preexisting calibrated pure-JavaScript UTF-8/SHA256/Git-blob routine. Only this review and its source/freeze companion are new authorized orphan blobs. The two IFP objects and all prior sources remain unchanged. The original non-Gaussian conformal scaling-limit problem remains open.
