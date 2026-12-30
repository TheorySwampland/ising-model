# Batch 114 — squared deletion loss in the original susceptibility probability

Ising 3.3.2. Date: 2026-10-12 UTC. **Original target: OPEN.**

This batch adopts [SX](../work/original-susceptibility-row-sixth-cumulant-bound.md) and its [complete independent review and actual author acceptance](../work/review-original-susceptibility-row-sixth-cumulant-bound.md). The new bound acts directly in the original susceptibility endpoint probability. It complements [DL in batch112](https://github.com/TheorySwampland/ising-model/commit/09c566f084176504afbe206c912168f7fc8f3d99), whose scalar sixth budget included a different, same-profile pair contraction.

## 1. A finite selected-pair inequality pays the original endpoint sum

For a finite zero-field ferromagnet and f>=0, put X=X_f, K=-kappa_4(X), F_a=E(sigma_a X) and q_a=-kappa_4(sigma_a,X,X,X). Holding f fixed while varying one unordered pair coupling gives

\[
 \partial_{J_{ab}}\kappa_4(X)
 =\kappa_6(\sigma_a,\sigma_b,X^4)-4(F_aq_b+F_bq_a)\le0.
\]

The algebra is credited to the complete peer-3.3.5 Z8 and independently rederived. Only the self-contained normalized SB fourth-order comparison supplies its coupling sign. A previously missing pair may be added at coupling zero and differentiated on the right; coincident endpoints instead give the constant-interaction identity kappa_6(sigma_a,sigma_a,X^4)=8F_aq_a. No general higher-order coupling monotonicity is needed.

DSS's all-real field covariance maximum, through the older fixed-pair fourth-matrix theorem, implies positivity of H^f(i,j)=-kappa_4(sigma_i,sigma_j,X,X). Its diagonal is 2F_a^2, its product with f is q, and its f quadratic form is K. Cauchy--Schwarz therefore gives q_a<=F_a sqrt(2K). Together with DL's separately proved mixed-sixth sign,

\[
 \boxed{0\le\kappa_6(\sigma_a,\sigma_b,X^4)
       \le8\sqrt{2K}\,F_aF_b.}
\]

At each fixed subcritical beta and nonnegative ell^1 source, bounded source tails pass this inequality to the free infinite state. Translation invariance and Tonelli give sum_y F_y=chi(beta)W, and hence

\[
 \sum_y\kappa_{6,\beta}(\sigma_0,\sigma_y,X_f^4)
 \le8\sqrt{2K}\,F_0\chi(\beta)W.
\]

DL's separate bound 16G_beta(0,y)V_beta^2 controls the entire endpoint passage. There is no infinite constant-field differentiation and no claim that finite boxes are translation invariant.

## 2. Actual currents and all original normalization factors

Use the full Gaussian w_R on Z^3, its critical variance C_R and lambda_R=C_R/W_R, and the original admissible beta_R(s)=beta_c-s/(6lambda_R), R>=1 and s>0. At this one actual subcritical temperature put V=E_beta X_R^2, K=-kappa_4,beta(X_R), rho=V/C_R and epsilon=K/(2C_R^2). Then epsilon<=rho^2 and epsilon<=delta_R, using the raw K comparison before dividing by the same critical denominator.

For the complete positive-count component C of the original sourced-plus-vacuum pair, retain the full induced free hole. Write Delta=V-V_D and script K=K-K_D, r=Delta/C_R and k=script K/(2C_R^2). The literal row is

\[
 \nu(F)=\lambda_R^{-1}\sum_yG_\beta(0,y)E_\beta^{0y,\varnothing}F(C),
 \qquad D=\nu(1)=\frac{\chi(\beta)}{\lambda_R},
 \qquad P_\chi=\nu/D.
\]

Every positive even current count and repeated physical root remains. Fixed-hole moments, complete-component total variation and the summable outer endpoint row are passed separately at fixed beta. The normalization does not substitute DL's pair prior f_a f_b G(a,b)/V, whose conversion would carry an unbounded endpoint density.

DL's exact identity and the new sixth bound now give

\[
 \mathcal S_6
 =\frac{1}{\lambda_RC_R^2}\sum_y\kappa_{6,\beta}(\sigma_0,\sigma_y,X_R^4)
 =12\nu(r^2)+4\nu(k)
 \le16a_RD\sqrt\epsilon,
 \qquad a_R=\frac{F_0}{\lambda_R}.
\]

After explicitly dividing by the actual mass D,

\[
 \boxed{E_{P_\chi}[r^2+k/3]\le\frac43a_R\sqrt\epsilon.}
\]

## 3. The full Gaussian controls the root factor at the same temperature

Exact multiplication and reflection a to -a give

\[
 (w_R*w_R)(d)
 =w_R(d)\sum_a w_R(a)^2\cosh(a\cdot d/R^2)
 \ge w_R(d)W_{R/\sqrt2}.
\]

Consequently V>=W_(R/sqrt2)F_0 and a_R<=c_R rho, with c_R=W_R/W_(R/sqrt2). The absolutely convergent Gaussian Poisson identity shows 1<=c_R<=2^(3/2) at every real R>0. This is a deterministic all-width comparison, not a profile truncation or a change from beta_R to another temperature.

Thus SX proves, with its subcritical variance factor retained,

\[
 \boxed{E_{P_\chi}[r^2+k/3]
       \le\frac43c_R\rho\sqrt\epsilon
       \le\frac{8\sqrt2}{3}\rho\sqrt\epsilon
       \le\frac{8\sqrt2}{3}\sqrt{\delta_R}.}
\]

## 4. Direction of progress and remaining gaps

Markov bounds the large-loss event: P_chi(r>=eta)<=min(1,(4a_R/(3eta^2))sqrt(epsilon)). If an admissible sequence has delta_R tending to zero, this conditionally forces the actual loss to vanish in second mean and in its own susceptibility probability. No such sequence is asserted to exist.

The physical root gives 1/C_R<=r<=rho, so the inverse moment is finite at each fixed parameter pair. Jensen supplies the lower bound

\[
 \mathcal J/D=E_{P_\chi}r^{-1/2}
 \ge(E_{P_\chi}r^2)^{-1/4}
 \ge[\tfrac43a_R\sqrt\epsilon]^{-1/4}.
\]

This is still the opposite direction from the needed inverse upper estimate. The uncentered square bound does not control the small-loss upper tail or pay DL's relative-variance criterion with its D and sqrt(C_R) costs. [WR in batch113](https://github.com/TheorySwampland/ising-model/commit/33001d7c06465afb1673ad18b630f437c10499d0) has already ruled out two blanket weighted-kernel positivity transfers in the actual model. Its correct weighted calculus and the separate unpaid nonnegative-source scalar question remain unchanged.

The complete 339-LF author main received one new independent 346-LF full review with zero required corrections. The reviewer freshly read seven complete direct repository sources totaling 2,423 LF and recorded its bounded DSS primary reading. The author then actually read and accepted the entire report at 13:17:09 UTC. Root read the whole main, report and acceptance. The canonical body changes only two explicitly reversible status sentences; all mathematical content is unchanged. No numerical search is a premise of this batch.

Only the existing Ising 3.3.2 unit changes. All thirteen peers and shared files remain read-only. The critical Binder floor, fixed pure-power exponent and amplitude, full-law uniqueness, non-Gaussianity and the full OS/Mobius/SCT target remain unresolved. Finite-support scalar and cactus successors are separate formation candidates, not results adopted by this batch. Actual publication and published-body verification are recorded only after the main update succeeds.
