# A same-source Gaussian Binder and nonlinear-gain sandwich

Date: 2026-10-08 UTC. Ising 3.3.4, batch 13. Author: native13. **Status: new proof candidate awaiting non-author review.** The first theorem is a finite and countable Gaussian-observation statement for the original nonnegative magnetic source. Its SQ consequence combines it with separate current-batch manuscripts; it inherits their review status. The original non-Gaussian conformal-limit conjunction remains open.

A fourth-deficit-to-cubic-gain mechanism already appears in this unit and in peer manuscripts. Section 7 identifies those overlaps. The contribution here is a direct, finite-strength lower bound with the original target, the complete additive Gaussian record, and its exact complete linear benchmark. No covariance retuning of the target or contact subtraction is used in this Gaussian calculation.

## 1. Original source, complete record, and theorem

First take a finite zero-field pair-ferromagnetic Ising model, with arbitrary nonnegative finite couplings. Let \(I\) be the nonempty support of weights \(w_i>0\); all other spins remain in the model. The matrix \(G=(E\sigma_i\sigma_j)_{i,j\in I}\) is their actual marginal covariance. Put
\[
 X=M_w=\sum_{i\in I}w_i\sigma_i,\quad
 W=\sum_iw_i,\quad F=Gw,\quad V=EX^2,\quad
 D=-\kappa_4(X),\quad \delta=\frac{D}{2V^2}.
 \tag{GB1}
\]
Choose
\[
 \lambda\ge\max_{i\in I}F_i,\qquad
 0<\alpha<1,\qquad
 s_i=\frac{\alpha w_i}{\lambda},\qquad
 S=\operatorname{diag}(s_i).
 \tag{GB2}
\]
The observations are the entire vector
\[
 Y_i=\sqrt{s_i}\sigma_i+Z_i,
 \tag{GB3}
\]
where the \(Z_i\) are independent standard Gaussians, independent of the spins. Let \(\mathcal L\) be the closed linear span of the \(Y_i\) in the actual joint \(L^2\) space, and let \(\mathcal C_3\) be the closed span of \(\mathcal L\) and all their cubic monomials, including repeated indices. Write
\[
 \ell_X=P_{\mathcal L}X,\qquad
 \Delta_{G,3}=\|P_{\mathcal C_3}X\|_2^2-\|\ell_X\|_2^2,\qquad
 \Delta_G=\|E[X\mid Y]\|_2^2-\|\ell_X\|_2^2.
 \tag{GB4}
\]
Spin flip makes the constant and even polynomial sectors orthogonal to \(X\); adding them does not change the cubic optimum. These are explained-variance improvements, equivalently reductions of squared prediction error.

**Theorem.** With these exact definitions,
\[
 \boxed{\quad
 \Delta_G\ \ge\ \Delta_{G,3}\
 \ge\frac{(1-\alpha)^2D^2}
 {15\bigl(V+\lambda W/\alpha\bigr)^3}.
 \quad}
 \tag{GB5}
\]
In particular, with \(\vartheta=V/(\lambda W)\in(0,1]\),
\[
 \boxed{\quad
 \frac{\Delta_{G,3}}{\alpha^3V}
 \ge
 \frac{4(1-\alpha)^2\vartheta^3}
 {15(1+\alpha\vartheta)^3}\,\delta^2.
 \quad}
 \tag{GB6}
\]
Section 5 proves the same theorem directly for a countable, absolutely summable source and its complete countable Gaussian record. Thus the finite theorem is not used with an unproved uniform convergence of finite-window posterior risks.

## 2. The exact linear residual retains a positive spin source

Put \(A=S^{1/2}GS^{1/2}\) and
\[
 b=(I+A)^{-1}S^{1/2}Gw,\qquad
 v=w-S^{1/2}b.
 \tag{GB7}
\]
Since \(\operatorname{Cov}(Y)=I+A\), the full linear predictor is \(b\cdot Y\). Direct substitution in the normal equations gives
\[
 (I+SG)v=w,\qquad
 b=S^{1/2}Gv,\qquad
 T_X:=X-\ell_X=M_v-b\cdot Z.
 \tag{GB8}
\]

The relevant inverse has a special positivity property for this source and precision. It is not necessary to assert entrywise positivity of an arbitrary matrix inverse. Let \(T=SG\) act on the weighted supremum norm
\[
 \|z\|_{w,\infty}=\max_i|z_i|/w_i.
\]
Nonnegativity of \(G\) and \(F_i\le\lambda\) imply
\[
 Tw\le\alpha w,\qquad \|T\|_{w,\infty}\le\alpha<1.
\]
Consequently the Neumann series converges absolutely in this norm. Grouping successive even and odd terms is therefore valid and yields
\[
 v=\sum_{k=0}^{\infty}T^{2k}(I-T)w
 \ge (I-T)w\ge(1-\alpha)w.
\]
Every grouped summand is nonnegative. Using \(v=w-Tv\) once \(v\ge0\) has been proved gives the other side:
\[
 \boxed{\qquad (1-\alpha)w\le v\le w. \qquad}
 \tag{GB9}
\]
The factors \(S\) and \(G\) occur in this order. Replacing \(SG\) by \(GS\) in the weighted-norm argument would change the required row bound.

## 3. A cubic observable with the full fourth signal

The following one-dimensional projection of the full record keeps the original target:
\[
 c_i=\frac{w_i}{\sqrt{s_i}},\qquad
 U=c\cdot Y=X+\eta,\qquad
 \eta=c\cdot Z,\qquad
 \mathcal N:=E\eta^2=\frac{\lambda W}{\alpha}.
 \tag{GB10}
\]
Here \(\eta\) is centered Gaussian and independent of the spins. It is generally correlated with the Gaussian part \(-b\cdot Z\) of \(T_X\); this correlation is retained below.

Linear optimality gives \(E[T_XU]=0\). All relevant variables are centered, so the fourth moment-cumulant identity implies
\[
 E[T_XU^3]=\kappa_4(T_X,U,U,U).
\]
The vector \((M_v,X,X,X)\) is independent of the jointly Gaussian vector \((-b\cdot Z,\eta,\eta,\eta)\). Fourth cumulants add over independent vectors, and every fourth cumulant of the latter Gaussian vector vanishes. Therefore
\[
 \boxed{\quad E[T_XU^3]=\kappa_4(M_v,X,X,X).\quad}
 \tag{GB11}
\]
This uses joint Gaussianity rather than independence of \(-b\cdot Z\) and \(\eta\).

For an explicit check of the cancellation, set
\[
 C=E[M_vX]=E[(b\cdot Z)\eta],
\]
where the equality follows from \(E[T_XU]=0\). Expanding the two Gaussian noise factors gives
\[
 E[T_XU^3]
 =E[M_vX^3]+3\mathcal NC-3VC-3\mathcal NC
 =E[M_vX^3]-3VC.
\]
The last expression is the same mixed fourth cumulant in GB11.

The labelled zero-field fourth inequality gives
\[
 U_4(i,j,k,l):=-\kappa_4(\sigma_i,\sigma_j,\sigma_k,\sigma_l)\ge0
\]
including repeated labels. Combining this with GB9 proves
\[
 -E[T_XU^3]
 =\sum_{i,j,k,l}v_iw_jw_kw_lU_4(i,j,k,l)
 \ge(1-\alpha)D.
 \tag{GB12}
\]
The repeated Gaussian observation labels are genuine nonlinear features. The spin identity \(\sigma_i^2=1\) is not an identity for \(Y_i^2\), so deleting those labels here would alter the observable.

Let
\[
 H=U^3-P_{\mathcal L}U^3.
\]
Then \(H\in\mathcal C_3\cap\mathcal L^\perp\),
\[
 E[XH]=E[T_XU^3],\qquad
 EH^2\le EU^6.
\]
The one-dimensional variational bound in this subspace gives
\[
 \Delta_{G,3}\ge\frac{(E[T_XU^3])^2}{EH^2}
 \ge\frac{(1-\alpha)^2D^2}{EU^6}
 \tag{GB13}
\]
whenever \(D>0\). If \(H=0\), GB12 forces \(D=0\), and GB5 then follows from nonnegativity of the gains without division by zero.

## 4. Sixth moment and the constant in the theorem

For a nonnegative magnetic source in a zero-field pair-ferromagnet, ordinary Wick domination gives
\[
 EX^4\le3V^2,\qquad EX^6\le15V^3.
 \tag{GB14}
\]
Only ordinary even moments are used. The finite switching proof is reconstructed in this unit's [gaussian-detection-repair, §4](gaussian-detection-repair.md): the current component of the first mark contains another source, which gives the one-mark pairing recursion; induction gives the Wick sum. The labelled leaf construction in [contact-removal, §1](contact-removal.md) includes all repeated marks. Its four-mark instance also gives the nonnegative \(U_4\) used in GB12. Neither a sixth-cumulant sign nor a discarded spectator inequality is a premise.

Independence of \(X\) and \(\eta\), and the exact second, fourth and sixth moments of a Gaussian, give
\[
 \begin{aligned}
 EU^6
 &=EX^6+15\mathcal N\,EX^4+45\mathcal N^2V+15\mathcal N^3\\
 &\le15V^3+45\mathcal NV^2+45\mathcal N^2V+15\mathcal N^3\\
 &=15(V+\mathcal N)^3.
 \end{aligned}
 \tag{GB15}
\]
The source coefficients in GB14 are nonnegative; the independent Gaussian variable is added only in the displayed expansion. There is no application of ferromagnetic correlation inequalities to a signed source or to an arbitrarily dependent noise field. Equations GB13–GB15 prove GB5. Substituting \(D=2\delta V^2\) and \(\mathcal N=V/(\alpha\vartheta)\) proves GB6.

## 5. Complete countable Gaussian observations

Now let the spins have the prescribed infinite-volume zero-field free Ising law, or any limit of finite zero-field pair-ferromagnets for which the displayed labelled inequalities hold. Suppose
\[
 w_i>0\ (i\in I),\qquad
 W=\sum_{i\in I}w_i<\infty,\qquad
 (Gw)_i\le\lambda<\infty.
 \tag{GB16}
\]
Zero source coefficients can be removed from \(I\). The target \(X\) is an absolutely convergent, bounded spin sum. The weighted supremum proof of GB9 applies unchanged on the countable index set: \(SG\) is a positive bounded operator of norm at most \(\alpha\), its norm-convergent Neumann series defines \(v\), and \(0\le v\le w\) makes \(M_v\) an absolutely convergent spin sum.

For clarity the linear predictor is also well defined for the entire record. The symmetric matrix \(A=S^{1/2}GS^{1/2}\) has operator norm at most \(\alpha\) on \(\ell^2(I)\): the weighted Schur test uses the vector \((\sqrt{w_i})_i\) and \(Gw\le\lambda\). The vector \(r=S^{1/2}Gw\) satisfies
\[
 \|r\|_2^2
 =\sum_i s_iF_i^2
 \le\alpha\sum_iw_iF_i=\alpha V.
\]
Define \(b=S^{1/2}Gv\). Positivity and \(v\le w\) first give \(\|b\|_2^2\le\alpha\lambda W<\infty\). The identity
\[
 (I+A)b=S^{1/2}G(v+SGv)=r
\]
then shows that \(b=(I+A)^{-1}r\), and also \(\|b\|_2^2\le\alpha V\). Thus
\[
 b\cdot Y
 =\sum_i(w_i-v_i)\sigma_i+\sum_i b_iZ_i
 \tag{GB17}
\]
exists in \(L^2\), with an absolutely summable spin part and a square-summable Gaussian part. Finite partial sums belong to the linear span of the coordinates \(Y_i\); their \(L^2\) limit belongs to \(\mathcal L\). For each coordinate,
\[
 E[(X-b\cdot Y)Y_i]
 =\sqrt{s_i}(Gv)_i-b_i=0.
\]
It follows that GB17 is exactly \(P_{\mathcal L}X\), not merely a trial predictor.

The coefficients in GB10 obey the required square-summability:
\[
 \sum_i c_i^2=\frac{\lambda}{\alpha}\sum_iw_i
 =\frac{\lambda W}{\alpha}<\infty.
 \tag{GB18}
\]
Hence \(U=X+\eta\) exists in \(L^6\). For growing finite sets \(J\subset I\), the spin part of \(U_J=\sum_{i\in J}c_iY_i\) converges by its deterministic \(\ell^1\) tail, and its Gaussian part converges in \(L^6\) by the \(\ell^2\) tail. Thus \(U_J\to U\) in \(L^6\) and \(U_J^3\to U^3\) in \(L^2\). This proves that \(U^3\) is in the closed complete cubic space.

The mixed fourth cumulants and GB14 pass first through the free-volume limit for finite magnetic supports, then through the deterministic \(\ell^1\) source tail. The Gaussian limits just described justify GB10–GB15 for the complete record. Each source scale and each \(\alpha>0\) is fixed during these constructions. No finite observation cutoff or free-box size is chosen as a function of a varying scale, and no infinite-dimensional posterior limit is inferred solely from finite-dimensional convergence.

## 6. Same-SQ specialization and the separate full-posterior upper bound

Use precisely the retained SB/SQ radii \(R_j=\lfloor n_j/16\rfloor\) of the preceding BQ manuscript, with the full Gaussian source and the original precision
\[
 w_x=e^{-|x|_2^2/(2R^2)},\qquad
 \lambda_R=(G*w)_0,\qquad
 s_x=\alpha w_x/\lambda_R.
\]
The already retained spatial package, restated with the same definitions in [full-posterior-cubic-reduction, PC1–PC7](full-posterior-cubic-reduction.md), supplies
\[
 F_x\le\lambda_R,\qquad
 c_0\le \vartheta_R=\frac{V_R}{\lambda_RW_R}\le1.
 \tag{GB19}
\]
All these quantities use the same original infinite-state covariance. In particular no plane spectral normalization or independently selected subsequence is inserted.

Fix any \(0<\alpha_0<1\). Equations GB6 and GB19 yield, uniformly at every retained sufficiently large radius and every \(0<\alpha\le\alpha_0\),
\[
 \boxed{\quad
 \frac{\Delta_G}{\alpha^3V_R}
 \ge\frac{\Delta_{G,3}}{\alpha^3V_R}
 \ge c\,\delta_R^2,\qquad
 c=\frac{4(1-\alpha_0)^2c_0^3}{15(1+\alpha_0)^3}>0.
 \quad}
 \tag{GB20}
\]
This lower theorem has no logarithmic error and no lower strength cutoff. It does not assert a positive lower bound for \(\delta_R\) independent of \(R\).

Here is the precise new-batch combination, whose two upper-input manuscripts remain separately attributable and reviewable. Root's [posterior-strength-window, SW2–SW3](posterior-strength-window.md), based on posterior13's complete Hermite-tail proof, gives
\[
 \frac{\Delta_G}{\alpha^3V_R}
 \le C\{\delta_R^{2/3}+\alpha^2(1+\log R)^2\},
 \qquad
 0<\alpha\le\frac{a}{3\sqrt{1+\log R}}.
 \tag{GB21}
\]
The separately frozen [native-capacity-progress, PC20–PC29](native-capacity-progress.md) combines the old original-current path-capacity mechanism with this same SQ source and proves
\[
 \delta_R\ge c_1R^{-1/2}.
 \tag{GB22}
\]
The present note does not reprove those manuscripts or strengthen their scope. Their constants and scale thresholds, together with GB19, are fixed on one and the same retained sequence.

For a concrete common schedule take exactly SW7,
\[
 \alpha_R=R^{-1/3}(1+\log R)^{-1/2}.
 \tag{GB23}
\]
It satisfies GB21 and \(\alpha_R\le\alpha_0\) on one fixed tail. Moreover
\[
 \alpha_R^2(1+\log R)^2
 =(1+\log R)R^{-2/3}
 \le C R^{-1/3}
 \le C'\delta_R^{2/3}.
\]
Consequently GB20–GB23 give the candidate sandwich
\[
 \boxed{\quad
 c\,\delta_R^2
 \le\frac{\Delta_{G,3}}{\alpha_R^3V_R}
 \le\frac{\Delta_G}{\alpha_R^3V_R}
 \le C\,\delta_R^{2/3}.
 \quad}
 \tag{GB24}
\]
The left side already holds throughout GB20's full small-strength interval; the displayed upper side has GB23's explicit schedule. In the notation of the root manuscript, \(\Delta_G=P_G-q_G\).

GB22 makes the displayed normalized gain at least \(cR^{-1}\). This is a decaying certificate. A nonvanishing Binder defect would force a nonvanishing normalized Gaussian gain by GB20, while GB24's upper side would turn an independently proved positive normalized gain into a positive Binder lower bound. Neither statement supplies that independent positive input.

## 7. Overlap, Gaussian scope, and verification record

The fourth-cumulant cubic witness and exact orthogonal-projection identity are established mechanisms. This manuscript retains the following distinctions from directly inspected predecessors.

| Predecessor and reading scope | Relation to the present calculation |
| --- | --- |
| This unit's [sparse-observation-equivalence, SO29–SO36](sparse-observation-equivalence.md), with its observation-critical-transfer cubic Gram discussion | Already uses a cubic fourth-cumulant witness after a linear approximation in a plane observation experiment. The finite-strength bulk residual GB9 and its original-source bound are the direct Gaussian specialization proved here. |
| The original unsuffixed unit's [cubic-nonlinear-excess](https://github.com/TheorySwampland/ising-model/blob/3e02da8521761cc4eb9cde1e75f6026c16565fb2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/cubic-nonlinear-excess.md), read completely | Proves a contact-corrected cubic lower certificate for binary/erasure records and transfers a lower bound to Gaussian observations. Its target is explicitly covariance-retuned, \(u=Rw\), and its macroscopic Gaussian consequence retains that target. GB5 keeps \(X=M_w\). |
| Unit 3.3.2 [complete-mask-relative-calibration, CM1–CM6 and CM25–CM28](https://github.com/TheorySwampland/ising-model/blob/3e02da8521761cc4eb9cde1e75f6026c16565fb2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/complete-mask-relative-calibration.md), definitions, theorem and scope reread | Already obtains a \(\delta^2\) relative calibration for a specified cubic trial with the same full Gaussian magnetic source, the original Bernoulli mask and its mask-adaptive complete linear benchmark. This is an independent erasure theorem with its own relative-error hypotheses; it is not a Gaussian-noise theorem. |
| Unit 3.3.3 [complete-sparse-cubic-projection, SC1–SC9 and SC35–SC40](https://github.com/TheorySwampland/ising-model/blob/3e02da8521761cc4eb9cde1e75f6026c16565fb2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/complete-sparse-cubic-projection.md), statement and gain formulas reread | Gives the complete cubic Schur formula and its small-intensity coefficient for a selected body/plane limit under explicit power/Riesz premises. Those additional premises and observation geometry are retained there and are not used in GB5. |
| Root's current [full-posterior-cubic-reduction, PC12–PC19](full-posterior-cubic-reduction.md) | Already writes the exact Gaussian residual and bounds its source coefficients for the upper estimate. GB9 sharpens the paired Neumann conclusion for the same matched precision and feeds it into an explicit cubic lower trial. |

No exhaustive priority claim is made. The actual read scopes, immutable peer paths and byte identities are recorded in the companion batch source ledger. Peer reviews attached to the overlap-only sources were not reread, and their proofs are not imported as premises of GB5. The root's SW and full-tail proof, and the native path lower floor, keep their separate authors and non-author reviews.

The Gaussian lower bound does not automatically extend to erasure prediction over its mask-adaptive linear benchmark. An exact one-spin check shows why: with \(w=\lambda=V=1\), the original spin has \(D=2\), \(\delta=1\), \(v=(1+\alpha)^{-1}\), and GB11 equals \(-2/(1+\alpha)\). The Gaussian cubic residual therefore has positive signal. For the one-spin erasure record, the posterior mean is exactly the revealed spin when present and zero when absent; it already belongs to the mask-adaptive linear class, so its nonlinear gain is zero. This finite example does not contradict CM's spatial theorem. It rules out transplanting GB20 to erasure solely by identifying its \(\delta\) and its nominal observation precision.

The author checked the matrix order in GB8–GB9, the correlated Gaussian cancellation in GB11, the coefficients in GB15, the complete-record convergence in GB17–GB18, and all normalization powers in GB6 and GB24. No new simulation, numerical Gaussian quadrature, or formal certification is claimed. The new lower bound and the combined sandwich await a complete non-author audit. The unchanged original objectives still require a scale-uniform fourth amplitude, a fixed pure-power normalization and unique full-mesh field limit, and full conformal covariance.

