# Independent review of the complete posterior-tail response

2026-10-08 UTC, batch 14. Reviewer: nonlinear_frontier / Lacia. Author: coordinating investigator. This is a nonauthor review of the entire PT1–PT31 manuscript, including its limit order, examples, failures and source ledger.

**Verdict: PASS within the stated scope.** No mandatory mathematical correction was found. The complete Hermite tail and the likelihood denominator are both controlled. PT17 retains the same numerical threshold for every fixed order; its constants need not be uniform in that order. The dense weak-observation corollary uses the same SQ sequence and the actual complete Gaussian and rational-erasure records. It supplies neither a small-defect sequence nor a positive Binder amplitude.

The frozen [author manuscript](posterior-tail-response.md) is 29,685 bytes / 520 lines, Git blob 2e1183c3e71c8c1f4d233978b6fcc0dfc5bf0f16, SHA256 f60c87ba1c6db5c170974dc5e39e9c0ed3fced58cc039e4125347f29cabc2fd8. Its [author source](../input/posterior-tail-source.json) is bound separately in [this review's source record](../input/posterior-tail-review-source.json). All 520 lines were read in three consecutive bounded ranges, and the full author source was read. The author body and source were not edited by this reviewer.

## 1. Independent reconstruction and source boundaries

The review reconstructs the finite Wick coefficient comparison, Gaussian replica integral, all-degree norm summation, denominator cancellation, fixed-order recursion, cubic noise coercivity, covariance-only linear order, binary-channel comparison, and complete-window passage. The following distinctions were explicitly tested.

- A Gaussian reference pair sums nonnegative moment envelopes in PT7–PT9; it is not the original spin prior.
- A second Gaussian auxiliary construction in PT26 compares covariance-determined linear prediction spaces only.
- The likelihood is the density of the original Gaussian-channel output relative to product noise. Its inverse moments do not alone control a posterior numerator tail.
- All ordered Hermite tensors include repeated sites. The factorial convention is retained after eliminating the full linear space.
- The source cutoff is positive and uses the final deterministic normalization throughout. Finite cutoffs have variance at most one.
- Countably many observations are treated at a fixed width before any SQ limit.
- No nonlinear-gain monotonicity under native-coordinate deletion is used.

This batch I fully read FO, SQ, SB, DS, AP and the Hardy bubble manuscript and their independent reviews for the separate OP investigation. Those reads are not inferred from batch 13's short FO screening. For PT, only SQ's selected-scale envelope and SB's same-positive-source fourth square estimate are needed from that branch. The general FO theorem, DS mask coercivity and AP gap are not premises of the Gaussian cubic estimate.

I reread all 248 lines of GLM and all 220 lines of its current independent review for this PT review, as well as the finite repeated-label Wick proof EM §2.3, lines 104–123. I directly reopened DSS's finite setup, signed/infinite-field convention, Theorem 1.1 and Corollary 1.3, and Hariya's OU convention in Introduction (1.1)–(1.2). These are theorem-level primary checks, not a new review of the complete primary papers. The adopted SQ/Hardy primary scope and prior off-axis positive-quadratic repair are recorded with the OP source; no entire unseen reflected-current chain is newly asserted here.

## 2. PT1–PT9: the reference coefficient envelope

For a finite observation set, integrating the Gaussian exponential generating function gives
\[
 E_\gamma\!\left[e^{A\cdot y-|A|^2/2}
 H_{i_1\ldots i_k}(y)\right]=A_{i_1}\cdots A_{i_k}.
\]
Thus the PT5 tensors are the actual chaos coefficients. Finite mixtures of translated Gaussian likelihoods lie in every finite \(L^p(\gamma)\), so this identity establishes their Hilbert expansions before any dimension-free estimate is invoked.

For distinct even source sets, the switching union bound based at one source yields
\[
 G(A)\le\sum_{j\ne1}G(x_1,x_j)G(A\setminus\{x_1,x_j\}).
\]
Induction gives the ordinary Wick upper bound. For repeated labels, remove a coincident pair on the left; on the right keep only matchings pairing those two occurrences, whose covariance is one, and apply induction to the remaining list. Every discarded matching is nonnegative. Consequently the same Wick statement holds for every list, including arbitrary multiplicities.

Expand the nonnegative source \(\mathcal X\) before applying that comparison. Every target coefficient is nonnegative, and all even spin moments are nonnegative. Therefore the actual tensor coefficient and its Gaussian upper envelope are both nonnegative; squaring the comparison is legitimate. The covariance matrix in PT6 is positive semidefinite because it is the actual covariance matrix. For a source cutoff of variance \(v_0\le1\), replacing its top-left covariance by one merely adds a nonnegative diagonal entry; the same one-target Gaussian moments use only the target-coordinate covariance vector. No division by \(v_0\) is required.

Here is a direct replica calculation independent of the tensor expansion. Diagonalize \(K\) with eigenvalues \(\lambda_j\). For positive eigenvalues, write
\[
 \mathcal X_g=\sum_j(v_j/\lambda_j)A_j+\varepsilon
\]
with independent centered Gaussian residual; zero eigenvalues have \(v_j=0\) by positive semidefiniteness. Under the weight
\(\exp(z\sum_j A_jA'_j)\), the two-copy Gaussian covariance between \(A_j,A'_j\) is
\(z\lambda_j^2/(1-z^2\lambda_j^2)\).
Its normalizer is
\(\prod_j(1-z^2\lambda_j^2)^{-1/2}\).
The independent target residuals contribute zero to the cross moment. This proves both PT7 identities, including the numerator factor
\[
 z\sum_j\frac{v_j^2}{1-z^2\lambda_j^2}.
\]
Singular covariances follow directly by the zero-eigenvalue argument or approximation. This calculation has no constant-\(|A_g|^2\) substitution.

Expanding the logarithm of the determinant gives
\[
 \log\det(I-z^2K^2)^{-1/2}
 =\frac12\sum_{r\ge1}\frac{z^{2r}}r\operatorname{Tr}K^{2r}.
\]
Since \(K\succeq0\),
\(\operatorname{Tr}K^{2r}\le T^r\) and
\(v^\mathsf TK^{2r}v\le QT^r\).
All coefficients are nonnegative; exponentiation and multiplication preserve coefficientwise order. Hence the two scalar majorants are exactly
\((1-z^2T)^{-1/2}\) and \(zQ(1-z^2T)^{-3/2}\).
This establishes PT8–PT9 without exchanging a scale limit with a formal infinite series.

The ordered tensor norm is
\[
 \left\|\frac1{k!}\sum_{i_1,\ldots,i_k}
 c_{i_1\ldots i_k}H_{i_1\ldots i_k}\right\|_2^2
 =\frac1{k!}\sum_{i_1,\ldots,i_k}c_{i_1\ldots i_k}^2
\]
for symmetric tensors. Repeated indices are already included by their ordered multiplicities. Restricting to distinct indices would give a different and inadequate norm.

## 3. PT10–PT15: fixed norm thresholds and the true polynomial approximation

With the OU generator \(\Delta-y\cdot\nabla\), a chaos of degree \(k\) is multiplied by \(e^{-kt}\). Apply its \(L^2\)-to-\(L^p\) contraction to
\(\sum_k(p-1)^{k/2}f_k\) at \(e^{2t}=p-1\).
Orthogonality gives exactly PT10, rather than a sum of individual \(L^p\) norms with a hidden dimension factor. Cauchy convergence of finite chaos truncations in that inequality proves the infinite-sum form.

The author's entropy identity has the correct normalization: differentiating \(E[(P_th)\log P_th]\) with \(h=g^2\) gives
\(-E|\nabla P_th|^2/P_th\). Gradient contraction and weighted Cauchy–Schwarz bound the integrand by
\(4e^{-2t}E|\nabla g|^2\).
Integration gives the Gaussian logarithmic Sobolev factor two. This agrees with the directly checked primary OU convention.

For density chaoses the weighted series parameter at \(p=8\) is \(49T\), and for numerator chaoses at \(p=4\) it is \(9T\). Both are uniformly below one when \(T\le10^{-2}\). Thus
\[
\begin{aligned}
 \|\ell-1\|_8&\le C T^{1/2},&
 \|\ell-1-\ell_2\|_8&\le CT,\\
 \|n-n_1-n_3\|_4&\le C\sqrt Q\,T.
\end{aligned}
\]
The other three PT11 norms concern only degree one, two or three and follow from finite-chaos hypercontractivity. In particular, the \(L^{16}\) estimates for \(n_1,\ell_2\) do not require the full density to possess a uniform sixteenth moment at this threshold.

For the inverse moment, FKG and the primary arbitrary-field DSS covariance bound imply nonnegative Hessian entries dominated by \(K_{ij}\), together with positive semidefiniteness. For a signed vector, take absolute values before applying the \(K\) operator bound. This proves
\(0\preceq\nabla^2\log\ell\preceq\kappa I\) and its Hilbert–Schmidt square bound \(T\); it does not prove the unused stronger Loewner comparison with \(K\).

Under the density proportional to \(e^{t\log\ell}\gamma\), the potential curvature is at least
\(c_t=1-\kappa\max(t,0)\). The invariant diffusion variance identity has factor two and the derivative flow contracts at \(e^{-c_tu}\), yielding Poincaré constant \(1/c_t\). Evenness makes every first derivative of \(\log\ell\) have tilted mean zero. The two successive Poincaré inequalities therefore give
\[
 0\le\phi''(t)\le T/c_t^2.
\]
The negative interval uses \(c_t=1\) regardless of the size of \(|t|\kappa\). From \(\phi(0)=\phi(1)=0\),
\[
 \phi'(0)=-\int_0^1(1-u)\phi''(u)\,du,
\]
and Taylor's formula at \(-r\) yields
\[
 \phi(-r)\le rTJ(\kappa)+Tr^2/2.
\]
This checks the sign and kernel of PT13. The \(r=2\) inverse moment is bounded by a numerical constant under \(\kappa\le\sqrt T\le0.1\).

Multiplying out PT3 gives the exact PT14 cancellation. Its three pieces have \(L^4\) norms at most \(C\sqrt Q\,T\):
use \(L^8\times L^8\) for each product and \(L^{16}\times L^{16}\) for \(n_1\ell_2\) within the second product. Then
\[
 E_p|M-P_3|^2
 =E_\gamma |n-\ell P_3|^2\ell^{-1}
 \le \|n-\ell P_3\|_4^2\|\ell^{-1}\|_2
 \le CQT^2.
\]
This is a statement under the actual output law. The polynomial is genuinely cubic. Projection minimizes the actual \(L^2(p)\) approximation error, proving the posterior-to-best-cubic conclusion.

## 4. PT16–PT17: why the same threshold survives fixed arbitrary degree

A possible failure would be to use an \(m\)-dependent high positive moment of the full density. The author's displayed decomposition avoids it.

Induction in the finite composition formula expresses \(Q_r\) as sums of products
\[
 n_{2a+1}\ell_{2j_1}\cdots\ell_{2j_k},
 \qquad a+j_1+\cdots+j_k=r,\quad j_\nu\ge1.
\]
For each fixed \(p,r\), use Hölder with at most \(r+1\) finite factors and apply hypercontractivity to each individual finite chaos. All necessary high moment orders are finite and affect only \(C_{p,r}\). Their powers multiply to
\[
 \|Q_r\|_p\le C_{p,r}\sqrt Q\,T^{r/2}.
\]
There is no convergence-radius restriction from such a finite polynomial.

For any integer \(k\ge1\), PT9–PT10 instead give the genuine infinite-density tail estimate
\[
 \left\|\sum_{j\ge k}\ell_{2j}\right\|_8
 \le C_k T^{k/2},\qquad T\le10^{-2},
\]
because \(49T\le0.49\). Likewise
\[
 \left\|\sum_{j\ge m}n_{2j+1}\right\|_4
 \le C_m\sqrt Q\,T^{m/2}
\]
uses only \(9T\le0.09\). In the author's exact residual formula the \(r\)-th product is \(Q_r\) times the density tail beginning at \(k=m-r\); its \(L^4\) norm is bounded by
\[
 C_{8,r}\sqrt Q\,T^{r/2}\,C_{m-r}T^{(m-r)/2}.
\]
There are only \(m\) such products. The same \(r=2\) inverse moment then proves PT17 at the identical threshold. This also covers \(m=1\).

The constants may grow rapidly, so PT17 alone supplies no growing-degree theorem. This review does not silently infer one. The one-spin calibration below explicitly tests the quotient recursion through eight fixed orders, but the uniform threshold follows from this analytic separation of finite factors and fixed-norm infinite tails.

## 5. PT18–PT20: complete linear elimination and the factor \(3!\)

The actual covariance of \(Y\) is \(I+K\), positive definite even if the spin covariance is singular. Its target covariance is \(v\). Thus the actual best linear predictor has coefficient \(a=(I+K)^{-1}v\). The simultaneous spin/noise sign flip makes the target odd and the observation distribution centrally symmetric. Even polynomials and constants are orthogonal to the target; only the odd cubic-plus-linear space is needed for \(q_{3,G}\).

For \(R_1=\mathcal X-a\cdot Y\), every \(E[R_1Y_i]=0\).
The fourth moment expansion therefore has no pairing terms involving \(R_1\), and subtracting covariance contractions in \(H^{C_Y}\) does not change its correlation with \(R_1\). Multilinearity of cumulants and independence of spins from Gaussian noise remove every mixed spin/noise cumulant. The all-noise fourth cumulant also vanishes. The remaining expression is precisely PT19 with
\(\widetilde{\mathcal X}=\mathcal X-a\cdot\sqrt S\sigma\).
This reasoning holds for every repeated triple.

Let \(c\) be symmetric and use exactly the author's normalization
\(p_c=(1/6)\sum c_{ijk}H^{C_Y}_{ijk}(Y)\).
After conditioning on the spins, the highest noise chaos is
\((1/6)\sum c_{ijk}H^I_{ijk}(Z)\).
Every lower-degree subtraction, including arbitrary \(b\cdot Y\), has no degree-three noise component. Hence its squared norm is bounded below by
\[
 \frac16\sum_{ijk}c_{ijk}^2.
\]
For an explicit mixed-index check in two coordinates, the four independent tensor entries contribute the polynomial
\[
 \frac16\{c_{111}H_3(Z_1)+3c_{112}H_2(Z_1)Z_2
 +3c_{122}Z_1H_2(Z_2)+c_{222}H_3(Z_2)\}.
\]
Its variance is
\((c_{111}^2+3c_{112}^2+3c_{122}^2+c_{222}^2)/6\).
This checks both repeated-coordinate factorials and the ordered tensor norm.

Set \(h=(I-P_{1,G})p_c\). Since \(R_1\) is linearly orthogonal,
\(E[R_1h]=\sum c_{ijk}r_{ijk}/6\). The projection variational formula gives
\[
 \sup_c\{2E[R_1h]-E h^2\}
 \le\sup_c\left\{\frac13\sum c r-\frac16\sum c^2\right\}
 =\frac16\sum r^2.
\]
This proves PT20 after elimination of the complete linear space. No claim that the covariance-normal-ordered cubics themselves are linearly orthogonal is needed.

## 6. PT21–PT25: same SQ scales and the all-label fourth fold

The spatial premise is the same selected sequence, with its one fixed quasirecord constant. It supplies an all-site envelope, not just a bound in a central box. The Gaussian mass bound
\(\mu(B_\infty(i,u))\le C(u/R)^3\) is uniform in the center because \(w_i\le1\); the exterior Gaussian tail is not dropped.

Weighted Schur with vector \(\sqrt{s_i}\) gives \(\|K\|\le\alpha\). Also
\[
 Q=\frac{\alpha}{\lambda V}\sum_iw_iF_i^2
 \le\frac{\alpha}{V}\sum_iw_iF_i=\alpha.
\]
Squaring the normalized kernel has the borderline exponent three. Each dyadic shell up to \(R\) costs a constant under \(\mu\); the innermost atom and exterior region are included. This yields \(T\le C\alpha^2L_R\) and the logarithmic row alternative. The independently available infrared row alternative gives
\[
 \sup_i\sum_{j\ne i}s_jG_{ij}^2
 \le C\alpha\min(R/\lambda,\lambda L_R/W)
 \le C\alpha\sqrt{L_R}/R.
\]
No new lower growth for \(\lambda\) or log-free endpoint bound is used.

The fourth current inequality is applied before summing the positive source, and it includes coincident labels. The minimum over three pair separations permits choosing a pair attaining the feature diameter. Consequently the normalized folded tensor \(u\) has the stated pointwise diameter envelope. For \(u>t\), both other feature points lie near the first; the two ball-mass bounds give \(Ct^{-4}\). Constants can be chosen so that a required radius below one is inconsistent with the pointwise maximal envelope; thus the all-coincident lattice atom is retained.

The low part of \(\int u^2\) is at most \(H\int u\), and the high part is bounded by
\(H^2P(u>H)+\int_H^\infty2tP(u>t)\,dt\le CH^{-2}\).
The exact identity
\(\int u=2\delta_R(V/(W\lambda))^2\le2\delta_R\)
therefore gives \(C\delta_R^{2/3}\) at \(H\) proportional to \(\delta_R^{-1/3}\). Undoing the normalization yields exactly SB16/PT24 with all four original labels allowed to coincide.

For the signed root introduced by linear regression, use the entrywise nonnegative Neumann envelope:
\[
 |a|\le\sum_{n\ge0}K^n v,\qquad
 v_i\le(\lambda/\sqrt V)\sqrt{s_i},\qquad
 K\sqrt s\le\alpha\sqrt s.
\]
This proves the author's pointwise source coefficient bound for every finite observation restriction, with the same \((1-\alpha)^{-1}\) factor. At unobserved source sites the coefficient is simply the original positive coefficient. The nonnegative fourth defect tensor consequently dominates the signed-root cumulant by \(U_X/(\sqrt V(1-\alpha))\).

Substitution into PT20 gives
\[
 \frac16\sum r_{ijk}^2
 \le C\frac{\alpha^3}{\lambda^3V(1-\alpha)^2}
       W\lambda^4\delta_R^{2/3}
 \le C\alpha^3(1-\alpha)^{-2}\delta_R^{2/3}.
\]
This includes repeated Gaussian coordinates. Together with \(QT^2\le C\alpha^5L_R^2\), it proves PT25. The assumed fixed \(\alpha_0<1\) absorbs the source-envelope denominator in the constant.

## 7. PT26–PT30: linear covariance order and actual complete-channel comparison

For PT26, form an auxiliary centered Gaussian vector with the original target/coordinate covariance. Conditional expectation under this auxiliary prior is linear after any fixed mixture of exact pins and Gaussian channels. Therefore its two endpoint complete energies reproduce exactly the two covariance-defined actual linear benchmarks, including arbitrary mask-dependent erasure coefficients.

Fix a mixed background and its mask. Its conditional covariance does not depend on observed values. If \(c\) is the remaining coordinate variance and \(b\) its target covariance, then \(0\le c\le1\). An exact erasure adds \(\pi b^2/c\), and a Gaussian channel adds \(s b^2/(1+sc)\). With \(\pi=s/(1+s)\), their difference is exactly
\[
 \frac{s b^2(1-c)}{c(1+s)(1+sc)}\ge0.
\]
If \(c=0\), the coordinate is already determined and positive semidefiniteness forces \(b=0\); both additions are zero. Averaging the common background and telescoping proves PT26. The target may be signed here. This auxiliary construction makes no assertion about either actual nonlinear Ising posterior.

The actual nonlinear comparison uses a different, original Ising mixed background. Its Gaussian coordinates add real site fields; exact erasures add signed common pins. For an unobserved coordinate, let \(q\) be its conditional mean and let \(b_i\) be the target's normalized binary half-jump. Applying DSS with the new pin perturbation and all existing fields/pins held common gives
\[
 0\le b_i\le d_i
\]
for the positive target. The covariance bound alone would leave a division by \(1-q^2\); using the half-jump theorem is essential.

Conditioned on that background, the target posterior is affine in the further posterior mean of the binary spin. Thus the erasure energy increment is exactly
\(b_i^2\pi(1-q^2)\).
In the continuous Gaussian channel \(dH_t=\sigma_i\,dt+dB_t\), the posterior mean solves
\(dm_t=(1-m_t^2)dW_t\). Its endpoint is the same information as the precision-\(s\) coordinate, and its martingale energy increment is
\[
 b_i^2\int_0^s E(1-m_t^2)^2\,dt.
\]
For \(h(m)=(1-m^2)^2\), Itô's drift is
\(\tfrac12 h''(m)(1-m^2)^2\), uniformly bounded on \([-1,1]\).
Therefore the integral differs from \(s(1-q^2)^2\) by at most \(Cs^2\).
Since \(|\pi-s|\le s^2\), the conditional discrepancy is at most
\(Cd_i^2s(q^2+s)\).

To bound the background's \(E q^2\), start at the original zero-field mean zero and reveal only its other channels. The same DSS half-jump bounds their energy increments by \(\pi_jG_{ij}^2\) or \(s_jG_{ij}^2\), respectively. Summation gives \(E q^2\le\sum_{j\ne i}s_jG_{ij}^2\). This is a finite background argument; no unspecified infinite random-field Gibbs state is used. Averaging and telescoping proves
\[
 |P_E-P_G|\le C\sum_i s_id_i^2(s_i+\beta_i)
 \le CQ(s_*+\beta_*).
\]
The spatial calibration gives PT28. Its positive-target restriction remains in force, unlike the separate covariance-only PT26.

Finally,
\[
 P_E-q_{1,E}\le(P_G-q_{1,G})+|P_E-P_G|
\]
uses the correct direction of PT26. This proves PT29 with the displayed \(\alpha^{-1}\) normalized comparison error. For \(\alpha=L_R^{-2}\), the two errors become \(L_R^{-2}\) and \(L_R^{5/2}/R\). The actual \(T\) tends to zero and the fixed \(\alpha_0\) restriction holds on a common scale tail.

Because \(s_i\le\alpha/\lambda\), \(\sum_i\pi_i\asymp\alpha W/\lambda\); with \(\lambda\le CR^2\), the expected mask size diverges on this schedule. Thus the conclusion is about a complete record with growing expected cardinality. It has not reduced that record to a bounded-size event.

The conditional implication involving \(\delta_R\to0\) retains the same SQ subsequence. Conversely, a cubic-scale lower prediction bound along this exact schedule would force a Binder lower bound. The proof constructs neither of those premises. No full CP17 quantifier set is claimed.

## 8. Countable windows and positive-source cutoffs

I checked the limit order separately from the finite estimates.

First fix finite source and observation supports and the final deterministic coefficients and precisions. Under free outer exhaustion, finite spin atom probabilities converge. Their two-point functions are bounded by those in the prescribed infinite free state. This gives uniform finite \(T,Q,\kappa\) envelopes where needed. Gaussian mixture densities and fixed polynomial moments converge explicitly. The finite target is bounded, so its complete posterior energy also converges by the common finite-mixture bound
\[
 n_H(y)^2/\ell_H(y)\le\|\mathcal X\|_\infty^2\ell_H(y).
\]
Fatou suffices for the inverse moment and posterior-error upper bound. This passage does not ask for convergence of an infinite system in arbitrary random fields.

Next remove the positive source cutoff at fixed width. The deterministic omitted coefficient sum tends to zero. With the full \(V\) retained,
\[
 E\left|\sum_{x\in F}w_x\sigma_x/\sqrt V\right|^2\le1
\]
by nonnegativity of the covariance. Target conditional expectations and linear or cubic projections are contractions; their source-tail errors vanish. The finite Wick envelope works with variance at most one as explained in §2. All full-source \(F,\lambda,V,\delta_R\) are inserted after this passage. No truncated source is renormalized or used to change the observation mask.

For increasing finite Gaussian windows \(I\), the likelihoods form a consistent mean-one martingale on the one countable product noise space. PT8 gives a uniform \(L^2\) bound for \(T<1\), so the limit \(\ell\) has mean one and the correct finite-dimensional output marginals. Fatou applied to \(\ell_I^{-2}\) gives \(\ell>0\) almost surely. Hence this density represents the original full output measure and is equivalent to product noise.

The signed numerator martingale has the same consistency and is uniformly \(L^2\)-bounded by PT8, so it converges in \(L^2(\gamma)\) and almost surely. Under the actual output law, \(n_I/\ell_I\) is the ordinary \(L^2\) conditional-expectation martingale of the bounded target. Equivalence of the two measures and positivity of \(\ell\) identify its limit as \(n/\ell\).

For each fixed chaos degree, restriction to an observation window restricts one consistent square-summable coefficient tensor. The squared coefficient norm of its omitted entries tends to zero. Fixed-degree hypercontractivity gives convergence in every fixed finite \(L^p(\gamma)\); PT9–PT10 control the full tails uniformly. Products defining \(P_{3,I}\) converge in \(L^4(\gamma)\). Since \(\ell\in L^2(\gamma)\),
\[
 E_p|P_{3,I}-P_3|^2
 \le\|\ell\|_{2,\gamma}\|P_{3,I}-P_3\|_{4,\gamma}^2\longrightarrow0.
\]
The resulting \(P_3\) lies in the closed span of finite-cylinder cubics. Finite-window linear and cubic spaces are increasing, and their projections converge to the corresponding closed-space projections. Therefore the finite tail and cubic gain bounds pass, and their orthogonal decomposition remains exact. There is no use of \(\ell^2\)-valued Gaussian sample paths.

For erasure, \(\sum_i\pi_i<\infty\) makes the full mask finite almost surely. Its increasing-window restrictions eventually equal it. Mask independence means each conditional posterior energy and each fixed-mask linear energy is bounded by the target variance one. Dominated convergence identifies both complete energies. The auxiliary covariance comparison passes through the same mask coupling and the increasing Gaussian linear spaces; the actual posterior comparison passes through its conditional-expectation martingales. Every step occurs at fixed \(R,\alpha\).

Only afterwards does the proof take the stated scale schedule. None of these passages produces a field scaling limit or an independent small-Binder sequence.

## 9. Calibration, attempted failures and final scope

I read the author's full 168-line exact calibration script. Its output and source bytes were verified against the author ledger; I did not represent that author's run as my own independent computation. The script's eleven Hermite levels, six cubic Schur cases and 72 two-spin linear comparisons have the described finite scope.

A separate reviewer script in scratch was written and run once with exact Fraction arithmetic. It computes the one-spin Hermite quotient recursively through \(m=8\), and independently computes the Taylor coefficients of \(\tanh z\) from the differential equation \(f'=1-f^2\), \(f(0)=0\). At each order the quotient polynomial is the corresponding single highest monomial, all lower residual coefficients cancel exactly, and the first omitted coefficient agrees. In particular its \(m=2\) limiting error constant is \(84/5\). The script and output identities are preserved in the review source. This tests the formal recursion; it is not evidence replacing the fixed-threshold or infinite-window proofs.

The analytical one-spin limit follows from the global remainder bound
\[
 |\tanh u-u+u^3/3|\le C|u|^5.
\]
For \(|u|\le1\) this is Taylor's theorem; for \(|u|>1\) the lower-degree terms satisfy the same bound. With \(Y=Z+\sqrt s\,\sigma\), divide by \(s^{5/2}\) and use a fixed polynomial Gaussian dominator. The limiting squared error is
\((2/15)^2E Z^{10}=84/5\).
Thus the scale \(QT^2=s^5\) can be attained even in a single repeated coordinate.

The following potential failures were actively considered and excluded within the text's scope:

- Squaring a signed Wick envelope: positivity is retained until the later fourth-cumulant residual step.
- Replacing the Gaussian signal energy by the Ising deterministic energy: PT7 uses the genuine replica Gaussian integral.
- Applying an \(m\)-dependent full-density positive moment: PT17 needs only fixed \(L^8\) and \(L^4\) infinite tails.
- Dropping repeated-index multiplicities: ordered tensors and the factor \(1/3!\) are maintained.
- Treating covariance-normal-ordered cubics as already linearly orthogonal: full linear elimination is handled by a noise-chaos lower bound.
- Using Gaussian conditional energies for actual nonlinear Ising posteriors: the auxiliary prior is confined to the covariance order.
- Passing a finite signed-pin theorem directly into an unspecified infinite random-field state: finite hybrid experiments precede the window limit.
- Renormalizing the truncated source or deleting unsampled coordinates: neither operation occurs.
- Transferring an above-linear increment to native geometry by monotonicity: no such step is present.

No mathematical revision was requested, and no unresolved proof gap was found in PT1–PT31 with these source boundaries. The original positive native witness, positive Binder amplitude, fixed-power all-real-mesh field law, full moment convergence, OS axioms and Möbius covariance remain open exactly as stated by the author.
