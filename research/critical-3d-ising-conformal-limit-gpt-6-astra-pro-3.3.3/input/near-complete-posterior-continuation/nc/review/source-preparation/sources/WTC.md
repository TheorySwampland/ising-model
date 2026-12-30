# Source-tail control of all-strength posterior tensors in partial windows
Publication navigation: [batch report](../../../../../all-strength-even-continuation/own106-107-intake/sources/output/continuation-all-strength-source-tails-and-variance-2026-10-09.md) · [complete nonauthor review](../../../../../all-strength-even-continuation/own106-107-intake/sources/work/review-source-tail-posterior-tensors-in-partial-windows.md) · exact frozen originals. Historical freeze statements below retain their original scope; the reviewed mathematical body is unchanged.


Ising 3.3.3. WTC-v1, 2026-10-09 UTC. Author: retained_profile_continuation. Independent nonauthor review is pending. PAT, PFT, PQC and all peer objects remain unchanged.

The new statement extends PAT's all-strength absolute fourth-tensor conclusion from the complete bulk record to deterministic partial observation sets that miss a vanishing fraction of the original source variance. The high-strength estimate is quantitative and valid at every real scale without a small-defect hypothesis. The scale-limit conclusion uses precisely PAT's existing same-SQ, defect-zero compact-time theorem. No relative bound linear in the initial tensor energy is proved.

## 1. Original experiment and precise theorem

Keep the original critical zero-field free Ising state, and at real R>=1 set
\[
 w_i=e^{-|i|^2/(2R^2)},\quad W=\sum_iw_i,\quad X=\sum_iw_i\sigma_i,\quad
 V=EX^2,\quad \lambda=(G*w)_0,\quad q_i=w_i/\lambda,\quad s_i=\sqrt{q_i}\sigma_i.
 \tag{WTC1}
\]
All normalizers belong to this original full model. At fixed R, both W and Q=sum q are finite. The original convolution and Schur input gives
\[
 G*w\le\lambda,\qquad 0\preceq K=\sqrt q\,G\,\sqrt q\preceq\mathrm{Id}.
 \tag{WTC2}
\]
For any deterministic finite or countable I, use the actual record O_I(t)=sigma(sqrt(t)s_i+N_i:i in I), with independent standard Gaussian noises. No spin values have first been pinned. For an absolutely summable deterministic real spin coefficient array b, write X_b=sum b_i sigma_i and
\[
 \mathcal Q_b(t;I)=\frac1{6V}
 E\sum_{i,j,k\in I}|\kappa_4(X_b,s_i,s_j,s_k\mid O_I(t))|^2 .
 \tag{WTC3}
\]
The denominator remains V, including when the target is changed. Ordered triples include all repeated physical sites. Countable sums and records are justified in Section 4. Every expectation uses the original spin/noise law.

Set
\[
 C_R=\lambda W/V,\qquad
 r_R(I)=\operatorname{Var}(X_{w1_{I^c}})/V,\qquad
 m_R(I)=\frac{\sum_{i\notin I}w_i}{W}.
 \tag{WTC4}
\]
At every real R and every finite strength,
\[
 \boxed{\quad
 \sqrt{\mathcal Q_w(t;I)}
 \le\sqrt{864}\left[
 \sqrt{\frac{\lambda\sum_{i\in I}w_i}{V(t+1/2)}}+\sqrt{r_R(I)}
 \right],\qquad 0\le t<\infty .
 \quad}\tag{WTC5}
\]
Also r_R(I)<=C_R m_R(I). This is a bound on a tensor norm under the same partial record, not on a difference of tensors conditioned on two different records.

For T>0 let
\[
 \Psi_R(T)=\sup_{\substack{J\ {\rm finite}\\0\le t\le T}}\mathcal Q_w(t;J).
\]
PAT5 proves Psi_R(T)->0 on the specified original SQ branch with delta_R->0, for every fixed T. On that same branch C_R is bounded. WTC5 yields the explicit consequence, for each epsilon>=0,
\[
 \boxed{\quad
 \sup_{\substack{I\ {\rm deterministic}\\r_R(I)\le\epsilon\\0\le t<\infty}}
 \mathcal Q_w(t;I)
 \le\max\left\{\Psi_R(T),
 864\left(\sqrt{\frac{C_R}{T+1/2}}+\sqrt\epsilon\right)^2\right\}.
 \quad}\tag{WTC6}
\]
Finite and countably infinite I are both included. In particular, for every prescribed nonnegative deterministic epsilon_R->0,
\[
 \sup_{\substack{I\ {\rm deterministic}\\r_R(I)\le\epsilon_R\\0\le t<\infty}}
       \mathcal Q_w(t;I)\longrightarrow0 .
 \tag{WTC7}
\]
One first takes the original scale limit with T fixed and then sends T to infinity. No rate for delta_R and no strength chosen by a diagonal subsequence are needed. Missing Gaussian mass tending to zero is a sufficient, explicit geometric condition for WTC7.

## 2. The actual finite reverse transfer with a changed target

We state exactly the finite PAT mechanism being used, including its target dependence. Fix finite I, t>0, 0<h<1 and rho=t+h. Put K_I=Cov(s_I), d=Cov(s_I,X_b), and
\[
 \ell=(\mathrm{Id}+tK_I)^{-1}d,\qquad
 X_b^*=X_b+h\ell\cdot s_I,\qquad
 g(Z)=E[X_b^*\mid Z]-L_{\rho,I}(X_b^*),\quad
 Z=\sqrt\rho\,s_I+N.
 \tag{WTC8}
\]
Here L is the genuine best linear predictor. In the coupling Y=sqrt(t/rho)Z+sqrt(h/rho)N', direct Gaussian conditioning at fixed spins and the normal equations give
\[
 E[g(Z)\mid Y]=E[X_b\mid Y]-L_{t,I}(X_b).
 \tag{WTC9}
\]
Indeed Cov(s_I,X_b^*)=d+hK_I ell=(Id+rho K_I)ell. Thus the strong linear coefficient is sqrt(rho)ell, and E[Z|s_I,Y]=sqrt(t/rho)Y+(h/sqrt(rho))s_I. Substitution proves WTC9 without assuming the target is supported in I.

For completeness the dimension-free estimate is the existing PAT11--18 calculation. The conditional reverse density is the actual p_rho(z) times the Gaussian degradation kernel, divided by the actual p_t(y). Finite-field DSS, FKG and WTC2 give 0<=Cov(s_I|Z=z)<=Id in operator order by the absolute quadratic-form bound. Its reverse potential has Hessian at least rho(1-h)/h, so its Poincare constant is c=h/[rho(1-h)]. No Gaussian-reference denominator or mixed-field cumulant sign is used.

Under this reverse law let U=Z-EZ, C=Cov Z, and
A_ijk=U_iU_jU_k-C_ij U_k-C_ik U_j-C_jk U_i-E[U_iU_jU_k].
For any symmetric coefficient tensor H, the polynomial sum H_ijk A_ijk has mean zero, as do each of its first and second derivatives. Three Poincare inequalities give its variance at most 36c^3||H||_HS^2. Hilbert duality therefore gives
sum|kappa_4(g,Z_i,Z_j,Z_k|Y)|^2<=36c^3 Var(g|Y).
Three derivatives of the normalized reverse kernel contribute (sqrt(t rho)/h)^3. Three derivatives of E[X_b|Y] contribute t^(3/2) times the original tensor in WTC3. The linear predictor has zero third derivative. The bounded conditional target and its subtracted linear predictor make g at most linear in Z; Gaussian tails of the reverse kernel justify these finite-dimensional differentiations. After squaring and dividing by 6t^3 V all powers of t cancel:
\[
 \mathcal Q_b(t;I)\le
 \frac{6}{h^3(1-h)^3}\frac{\|g\|_2^2}{V}.
 \tag{WTC10}
\]
This reconstruction uses only a bounded centered target X_b, which absolute summability supplies. It is not specific to the full coefficients w. The curvature input is established first for genuine finite free spin boxes, with finite observation fields; their bounded mixture weights and deterministic source tails pass to the original free state at fixed R,I,t. The subsequent estimates do not modify that state.

For any finite vector z, covariance Cauchy--Schwarz gives
\[
 |z\cdot d|^2\le\operatorname{Var}(X_b)\,z^\mathsf TK_Iz
                  \le\operatorname{Var}(X_b)\|z\|^2,
 \qquad \|d\|^2\le\operatorname{Var}(X_b).
 \tag{WTC11}
\]
Consequently ||h ell dot s_I||_2<=h sqrt(Var X_b). Both targets are centered. The difference of the full conditional-expectation projection and its linear subprojection is an orthogonal projection, hence a contraction. WTC10 with h=1/2 therefore proves
\[
 \mathcal Q_b(t;I)\le864\,\operatorname{Var}(X_b)/V .
 \tag{WTC12}
\]
No sign of b and no lower bound on the target's own variance is required.

## 3. A target inside the actual observed set pays the large-strength tail

Now suppose b is supported on the finite set I. Write u_i=b_i/sqrt(q_i), so X_b=u dot s_I and d=K_Iu. In WTC8 the corrected target is u^* dot s_I, where
\[
 u^*=u+h(\mathrm{Id}+tK_I)^{-1}K_Iu,\qquad
 \|u^*\|\le(1+h)\|u\|.
 \tag{WTC13}
\]
At strong strength rho, the linear estimator rho^(-1/2)u^* dot Z has error exactly rho^(-1/2)u^* dot N. Thus its mean-square error is ||u^*||^2/rho under the original experiment. The nonlinear-minus-linear energy ||g||^2 is at most the optimal linear mean-square error, which is at most this trial error. Setting h=1/2 in WTC10 yields
\[
 \mathcal Q_b(t;I)
 \le864\,\frac{\sum_{i\in I}b_i^2/q_i}{V(t+1/2)} .
 \tag{WTC14}
\]
This estimator is only asserted for a target genuinely supported in its observation set. It does not estimate the unobserved part of the original source.

For fixed I and the same O_I(t), the conditional tensor is linear in the target. Its L2(Omega;ell2) norm is a seminorm. Split X=X_{w1_I}+X_{w1_{I^c}} and apply its triangle inequality, WTC14 to the first part and WTC12 to the second. Since sum_I w_i^2/q_i=lambda sum_I w_i, this proves WTC5 for finite I. The complement source is bounded by W and has not been conditioned on extra observations.

Positivity of G, w, and G*w<=lambda gives
\[
 \operatorname{Var}(X_{w1_{I^c}})
 =\sum_{i,j\notin I}w_iw_jG(i,j)
 \le\sum_{i\notin I}w_i(G*w)_i
 \le\lambda\sum_{i\notin I}w_i.
 \tag{WTC15}
\]
This proves the asserted sufficient missing-mass criterion.

## 4. Zero time, countable subsets and the order of limits

For finite I, actual Gaussian-mixture continuity as t decreases to zero passes WTC10--14 and WTC5 to t=0. Summable source tails justify using X_b with infinite support. There is no differentiation at a singular zero-signal parameter in this passage.

For a fixed deterministic countable I and finite J subset I, apply the PFT7 conditional-increment proof using only fresh observations in I minus J. Let Q_I=sum_I q and Q_J=sum_J q. With target X, its 26/75 partition proof gives
\[
 E\|1_{J^3}\kappa_4(X,s^3\mid O_J(t))
       -1_{I^3}\kappa_4(X,s^3\mid O_I(t))\|_{\ell^2}^2
 \le W^2\{75^2t(Q_I-Q_J)Q_J^3+26^2(Q_I^3-Q_J^3)\}.
 \tag{WTC16}
\]
One first proves the conditional-increment estimate for finitely many fresh noises, with the actual bounded conditional prior; bounded conditional-expectation martingales pass to I minus J. For each triple the partition coefficients have absolute sums 26 and 75, including repetitions. Squaring and summing the disjoint inside/outside coordinate blocks gives exactly WTC16. No uniform-in-R smallness of W or Q is asserted.

Along J increasing to I the right side tends to zero at fixed R, uniformly for t in each bounded interval. The limit is the actual tensor conditioned on O_I, independent of the exhaustion. Replacing W by sum |b_i| in this same partition argument justifies WTC3 for every stated summable target. Also X_{w1_{J^c}} tends uniformly in spin configurations to X_{w1_{I^c}}, since sum_{I minus J}w tends to zero. Hence r_R(J)->r_R(I), and sum_J w->sum_I w. Passing the finite-J WTC5 gives WTC5 for the countable I at every fixed finite t. This passage does not require an ell2-valued white-noise sample.

The same strong convergence passes Q_w(t;J)<=Psi_R(T) to every countable I and each 0<=t<=T. Therefore the compact-time part of WTC6 is uniform over all stated sets. For t>T, WTC5 and sum_I w<=W give its other term. For epsilon=epsilon_R->0 and bounded C_R, its limit superior is at most 864 sup_R C_R/(T+1/2); then T increases to infinity. This proves WTC7. The spin-box, source, observation-exhaustion and scale limits have not been interchanged, and no infinite-strength observation is constructed.

## 5. Explicit Gaussian windows and the relation to peer335 CM

An ordinary lattice Gaussian sum gives W>=cR^3 for R>=1: retain all sites with sup norm at most floor R, on which w>=exp(-3/2). Splitting the Gaussian exponent in two also gives
\[
 \sum_{\|i\|_\infty>L}w_i
 \le(1+2\sqrt\pi)^3R^3e^{-L^2/(4R^2)} .
 \tag{WTC17}
\]
This is the same elementary Gaussian tail explicitly used in peer335 CM25. Thus every prescribed family L_R/R->infinity, and every deterministic observation set containing the cube of radius L_R, satisfies the mass criterion of WTC7. No relation between this spatial exhaustion speed and the defect speed is needed. For a fixed macroscopic radius A, the same proof yields only
\[
 \limsup_{R\ {\rm on\ branch}}\ 
 \sup_{\substack{I\supset\{\|i\|_\infty\le AR\}\\0\le t<\infty}}
       \mathcal Q_w(t;I)\le C e^{-A^2/4},
 \tag{WTC18}
\]
with an inherited SQ constant C. Sending A to infinity is a separate, explicit spatial limit.

Peer335 CM1--28 and its full review were read before this manuscript was frozen, at fixed commit 0afe8224e3f75770ee7a3dade2fef47bfcbbdc0b. They prove complete terminal-calibrated moving-source tensor convergence and an explicit O_eta(R sqrt(log(2+R))) cube with square-root approximation error at most eta sqrt(J3), for the specified times at most one. The relative upper budget remains open there. Those statements are credited; their source and time dependence are not replaced here.

In particular CM26's specified cubes satisfy L_R/R->infinity, so the fixed-source tensor on those same cubes also satisfies the new WTC7 absolute all-strength conclusion on the defect-zero SQ. This does not supply CM27's bound relative to J3, does not control the moving-source budget by a new linear rate, and does not reproclaim CM's quantitative approximation. More slowly expanding macroscopic cubes are sufficient for WTC7 because its target is an absolute vanishing tensor and its high-strength tail uses source variance.

## 6. Boundaries, source credit and roles

The analytic addition is the target-dependent actual reverse-transfer norm bound, the observation-supported unbiased estimator, and their source decomposition under one partial record, followed by a uniform all-strength source-tail criterion. PAT already proved the compact-time supremum over arbitrary finite windows and the all-strength complete-bulk result. PFT already proved the 26/75 summable-rate completion mechanism. Their statements are inherited with their exact hypotheses, not counted as new results.

This manuscript does not prove vanishing for arbitrary partial windows that miss a positive source variance, random windows selected from the observed spins, a prior containing hard-spin records, or the naturally recalibrated microscopic plane. It does not analyze general adaptive queries or supply an original native occupation floor. A microscopic plane misses almost all Gaussian source mass and is outside this sufficient criterion. It does not prove the relative PF18 bound or existence of a Binder-vanishing branch. The original non-Gaussian conformal scaling-limit problem remains open.

Retained_profile_continuation is the sole author of this successor proof. Root selected possible research directions, requested a scope check, and supplied the pointer to the newly published CM; root supplied no new construction or repair of WTC's estimates. The author also authored PAT and coauthored PFT/UT. Those historical roles are disclosed, not new independent review votes. PAT is an exact frozen input whose separate review status is recorded in the metadata; no unfinished review is used as a proof. PFT has its prior complete independent review. CM's own author labelled root is the separate peer335 author identity and is not conflated with this task's root.

PAT260, PFT286 and PFT's complete review217 were freshly reread. The new peer335 report264, CM320 and full review307 were freshly read for overlap and scope. This does not claim a new audit of PAT's UT ancestry, PFT's unused high-derivative proof ancestry, CM's PM/PP ancestry, or a fresh primary-paper survey. No received helper, mathematical program, shell or filesystem was used. Only this main and its source/freeze companion are authorized new orphan objects; no path, ref, index, peer or existing frozen object is changed.
