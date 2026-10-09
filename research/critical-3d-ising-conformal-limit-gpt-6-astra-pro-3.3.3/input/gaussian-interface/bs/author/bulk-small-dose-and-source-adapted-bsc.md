# Complete bulk quotient and a Gaussian-profile even BSC budget

Ising 3.3.3. Authors: root and transport_review. 2026-10-09 UTC. Author candidate requiring complete nonauthor review. The main result is a uniform positive-time even-source estimate for the fixed profile u=w_R/lambda_R, on every observation window and the complete bulk record, along the original SQ. It is an application of the already reviewed QAB complete-posterior theorem, not a new denominator bridge or a solution of general WA0.

The existing Binder frontier is stronger than the incidental lower bound obtainable here. For the same full Gaussian source on the retained SQ, own SMC5 already gives delta_R>=c R^(-2/5)[log(2+R)]^(-7/5). Earlier peer334 PC1 gives delta_R>=c R^(-1/2) on its explicitly retained same SB/SQ sequence and original integer-scale convention. Neither is an all-real-scale or fixed positive-amplitude theorem. The R^(-3) consistency consequence below is weaker than both; PAI12's deliberately unoptimized R^(-9) diagonal bound is not treated as the current frontier. This note's actual increment is the restricted channel budget and its precise small witness, not an improved Binder rate.

## 1. Unchanged physical source and the two channels

Use the prescribed zero-field nearest-neighbor critical free state on Z^3. Its two-point function G is nonnegative, even, translation invariant and positive definite, with G(0)=1. For every real R>=1 keep
\[
w_x=e^{-|x|^2/(2R^2)},\quad X=\sum_xw_x\sigma_x,\quad
V=EX^2,\quad F_x=EX\sigma_x,\quad \lambda=F_0,\quad
\nu_x=w_x/\lambda,\quad W_k=\sum_xw_x^k.
\tag{BS1}
\]
All source sums are over the whole lattice. With an independent original spin replica \(\widetilde\sigma\) and its source X', let
\[
q=\sigma\widetilde\sigma,\qquad d=E(XX'/V\mid q),\qquad
m=E(X^2/V\mid q),\qquad s_x=F_x^2/V,
\qquad \delta=\frac{3V^2-EX^4}{2V^2}.
\tag{BS2}
\]
These are the unchanged PAI/WA source functions. In particular Ed=0 and Em=1. An observation window I is any deterministic finite or countable subset of Z^3; the source is not restricted to I.

The weak physical experiment at bulk strength t has two independent raw channels with precision r_x^-=t nu_x. Its complete quotient records both absolute values and the product sign at every x in I, with all noises independent across coordinates and replicas. Denote it Z_I(t). It keeps all magnitudes; it is PAI's actual allocation-only kernel, not a sign-only approximation or a product prior on q. Separately, for 0<=tau<=1 the fixed-profile binary experiment is
\[
P(\xi_x=y\mid q)=\frac{1+\sqrt\tau\,\nu_x yq_x}{2},\qquad x\in I.
\tag{BS3}
\]
Conditional on q its noise bits are independent. The profile nu depends on R but is fixed as tau varies. Every posterior expectation below is in the actual physical or binary output law. For any output O, write J_o(O)=E|E(d|O)|^2 and J_e(O)=E|E(m-1|O)|^2.

## 2. Exact QAB input and stronger precision

For the physical quotient choose r_x^+=36t nu_x and r_0=1/2. When max r_x^+<=1/2, the ratio r_x^-/r_x^+=1/36 is exactly the QNB/QAB3 permitted degradation, not a comparison at equal precision. Put
\[
e_x=b(r_x^+)^2\le(r_x^+)^2,
\quad A_I^+=\sum_{x\in I}e_xs_x^2,
\quad T_I^+=\sum_{x\in I}e_xs_x,
\quad J_I^+=\sum_{x,y\in I}e_xe_yG(x-y)^2.
\tag{BS4}
\]
Here b is PAI's one-spin Gaussian posterior square response. The deterministic e is averaged over the true magnitudes at the stronger precision; it is not a pointwise bound on the conditional bias of an unusually large magnitude. The QAB costs include diagonal terms. Its proved complete-observer theorem gives, if J_I^+<=1/2 and A_I^+,T_I^+ are finite,
\[
E|E(d\mid Z_I(t))|^2\le112 A_I^+,
\qquad E|E(m-1\mid Z_I(t))|^2\le20(T_I^+)^2.
\tag{BS5}
\]
These constants and the full real-denominator bridge are inherited QAB5/14. QAB sums every source coefficient degree and pays the stronger base-density moment. We do not replace that theorem by a finite-degree estimate, or apply a weak-precision numerator as though it were the stronger one.

## 3. Paying the full bulk costs

The already proved all-real WS4–5 inequalities are
\[
w_x\lambda\le F_x\le\lambda,\qquad
\lambda W_2\le V\le\lambda W_1.
\tag{BS6}
\]
For the lower convolution inequality, the exact WS proof pairs z and -z in
F_x=w_x\sum_z G(z)w_z\exp(x\cdot z/R^2), giving cosh>=1. This uses the full translation-invariant kernel after the critical-state passage, not a symmetric finite free box. The upper inequality follows from the positive spectral measure and the positive Fourier multiplier of the Gaussian. Both facts and their proof belong to WS; the independent calculation made while developing this application is not claimed as a new lemma.

Weighted Schur with vector sqrt(nu) gives the positive spin-covariance operator
\(C_\nu=D_{\sqrt\nu}G D_{\sqrt\nu}\preceq I\).
Its weighted row is F_x/lambda<=1. On each finite restriction the source covariance block also gives
\[
\sum_x\nu_xs_x=\sum_x\nu_xF_x^2/V\le1.
\tag{BS7}
\]
Indeed the cross-covariance vector of X/sqrt(V) and sqrt(nu_x)sigma_x has squared norm at most ||C_nu||. The complete bound follows by increasing nonnegative sums.

Write k=36^2=1296. From e_x<=k t^2 nu_x^2, the matrix E_I=D_sqrt(e)G_I D_sqrt(e) has
\[
\|E_I\|\le k t^2/\lambda,\qquad
\operatorname{Tr}E_I\le k t^2W_2/\lambda^2,
\qquad J_I^+=\operatorname{Tr}E_I^2
\le k^2t^4W_2/\lambda^3.
\tag{BS8}
\]
The first inequality is the diagonal congruence of C_nu by sqrt(e/nu); the last uses positivity and Tr(E_I^2)<=||E_I|| Tr(E_I). Thus this is the spin G matrix and its squared Hilbert–Schmidt norm, not a G^4 budget.

For the source costs, BS7 and s_x<=lambda^2/V give
\[
T_I^+\le k t^2/\lambda,\qquad
A_I^+\le k t^2\lambda/V.
\tag{BS9}
\]
Fix any finite L>0. At every real radius satisfying
\[
\lambda\ge72L,\qquad k^2L^4W_2/\lambda^3\le1/2,
\tag{BS10}
\]
all QAB hypotheses hold simultaneously for every 0<=t<=L and every I. Hence
\[
\boxed{J_o(Z_I(t))\le112k t^2\lambda/V,
\qquad J_e(Z_I(t))\le20k^2t^4/\lambda^2.}
\tag{BS11}
\]
At t=0 both posteriors are their prior means and both energies are zero. No division by t is used there. BS10–11 are fixed-radius statements with explicit conditions.

On the unchanged original SQ, the already adopted source calibration gives lambda>=c_SQ R^(3/2), while W_2<=C R^3 at every real radius. Thus BS10 holds eventually for each fixed L, uniformly in t and I; W_2/lambda^2 is uniformly bounded there. BS6 then yields the complete bulk rates
\[
J_o(Z_I(t))\le C_L t^2R^{-3},\qquad
J_e(Z_I(t))\le C_L t^4\lambda^{-2},\qquad0\le t\le L.
\tag{BS12}
\]
No small-deficit assumption is involved. These are sharper in this bulk geometry than the older FQP-dependent RG19 bounds. QAB is the credited stronger bridge. No raw-pair information upper bound is inferred by undoing the quotient.

## 4. The fixed profile and its exact window coefficient

Set
\[
\mathcal A_{\nu,I}=\sum_{x\in I}\nu_x^2s_x^2.
\tag{BS13}
\]
It is the WA coefficient of BS3 with the full original source and that very window. The normalization is valid: C_nu circle C_nu=D_nu(G circle G)D_nu<=diag(nu)<=I. To see the first inequality, (I-C_nu) circle C_nu is positive semidefinite by the Gram tensor-product proof of the Schur product theorem. Also lambda>=1 and w_x<=1, so nu_x<=1. Every restriction is therefore a permissible WA observer.

For the complete window the exact WS bounds give
\[
\boxed{\frac{W_6}{W_1^2}\le\mathcal A_{\nu,\mathbb Z^3}
\le\frac1{W_2},\qquad
c_A R^{-3}\le\mathcal A_{\nu,\mathbb Z^3}\le C_A R^{-3}.}
\tag{BS14}
\]
The lower side uses F_x>=w_x lambda and V<=lambda W_1; the upper side uses F_x<=lambda and V>=lambda W_2. Each W_k for fixed k>0 is comparable to R^3 for R>=1, by elementary lattice Gaussian sums. Thus the full coefficient is small at every real radius. No analogous lower bound is claimed for an arbitrary tiny or remote window I.

## 5. Paying the even budget with each window's own coefficient

The following weighted Cauchy inequality keeps that distinction:
\[
(T_I^+)^2\le\left(\sum_{x\in I}e_x\right)A_I^+
\le k^2t^4\frac{W_2}{\lambda^2}\mathcal A_{\nu,I}.
\tag{BS15}
\]
Here A_I^+<=k t^2 A_nu,I, and sum_I e<=k t^2 W_2/lambda^2. QAB5 consequently proves, under BS10,
\[
J_e(Z_I(t))\le20k^2t^4(W_2/\lambda^2)\mathcal A_{\nu,I}.
\tag{BS16}
\]
This additional form pays the exact smaller window coefficient, not merely the complete coefficient or a window-independent error. It uses a bounded total squared bulk profile W_2/lambda^2 on SQ; it is not an estimate for all operator-normalized WA profiles.

To obtain exactly BS3 with a profile independent of tau, let
\[
c_0=2/(\pi\mathrm e),\qquad \kappa=c_0^{-1}=\pi\mathrm e/2,
\qquad t=\kappa\sqrt\tau.
\tag{BS17}
\]
PAI's product-sign bias at physical precision rho is
\(\beta(\rho)=[2\Phi(\sqrt\rho)-1]^2\).
For 0<=rho<=1,
\[
\beta(\rho)\ge(2/\pi)\rho e^{-\rho}\ge c_0\rho,
\tag{BS18}
\]
because the defining Gaussian integral is at least its interval length times its minimum integrand. On the eventual SQ tail satisfying BS10 for L=kappa, rho_x=kappa sqrt(tau)nu_x<=1/72, so beta(rho_x)>=sqrt(tau)nu_x. Discard the two magnitudes, and independently multiply each product-sign bit by a fresh sign of mean sqrt(tau)nu_x/beta(rho_x). This is a source-independent coordinatewise garbling. Its exact conditional bias is sqrt(tau)nu_x, hence it gives precisely BS3 under the original q law, including all its source insertions. At tau=0 use independent fair signs directly.

True conditional-expectation contraction, BS16, and the bounded same-SQ ratio W_2/lambda^2 now prove the main result:
\[
\boxed{\quad
E\big|E(m-1\mid\xi_I)\big|^2
\le K\tau^2\mathcal A_{\nu,I},
\qquad 0\le\tau\le1,
\quad R\ge R_0\text{ on the original SQ}.
\quad}\tag{BS19}
\]
One may take K=20 k^2 kappa^4 sup_SQtail(W_2/lambda^2), a finite constant independent of R,tau,I. The strengthened physical precision is 36kappa sqrt(tau)nu_x throughout this argument. No derivative along a changing u profile is used. Empty windows and zero coefficients have zero information, and the same bound covers the complete countable window.

For comparison, the literal product-sign garbling of the original UC time t in [0,1] has tau=t^2 and profile u_x(t)=beta(t nu_x)/t for t>0. Bounds c_0nu_x<=u_x(t)<=(2/pi)nu_x show that its coefficient is comparable to A_nu,I, so BS16 gives the same quadratic estimate for that induced family. Its profile changes with t, unlike BS3. At t=0 its continuous profile convention is u_x(0)=(2/pi)nu_x, but the observation itself is pure noise with zero posterior energies. The fixed-profile assertion BS19 relies on the extra garbling just proved, not on confusing these two time parameterizations.

A transparent bounded-squared-profile corollary explains the limitation. For any original finite zero-field pair-ferromagnet with a nonnegative source, and any copied profile 0<=u_i<=1 with sum_i u_i^2<=K_0<infinity, use physical weak precision kappa sqrt(tau)u_i and stronger precision 36 times this. For K_0>0 set
\[
\tau_* = \min\{1,(72\kappa)^{-2},
 (\sqrt2 k\kappa^2K_0)^{-1}\}.
\]
For 0<=tau<=tau_*, all stronger precisions are at most 1/2 and
\(J^+\le(\sum_i e_i)^2\le(k\kappa^2\tau K_0)^2\le1/2\), using G^2<=1 with all copied diagonals retained. The same Cauchy step and garbling give
\[
\boxed{J_e(\xi_I)\le20k^2\kappa^4K_0\tau^2
\sum_{i\in I}u_i^2s_{x_i}^2.}
\tag{BS19a}
\]
The original source and variance remain unchanged. If K_0=0 the observation is pure noise. QAB's permitted countable setting also follows because s_x<=1, so its positive source costs are finite. This direct QAB corollary needs no covariance-operator normalization for its even upper bound; when that normalization is additionally imposed it has the corresponding WA interpretation. Its constant and time interval depend on K_0. For nu on SQ, K_0 is bounded uniformly; the extra bulk estimate J^+ tending to zero, rather than the trace estimate alone, extends BS19 to the whole interval [0,1]. Neither statement permits an unbounded K_0 to disappear from the estimate.

## 6. A consistency consequence, below existing Binder bounds

For the complete fixed-profile BSC, inherited WA6 and WA17 give
\[
\delta_R\ge J_o(\xi)-J_e(\xi)
\ge\left(\frac\tau{1+\tau}-K\tau^2\right)
\mathcal A_{\nu,\mathbb Z^3}.
\tag{BS20}
\]
The complete lower bound follows from its finite-window form and the two L2 posterior limits with A_nu,I increasing to the finite full coefficient. It suffices to take tau<1, as in WA. Choose tau_0=min(1/2,1/(4K)) when K>0. Then the parenthesis is at least tau_0/4, so BS14 gives delta_R>=c R^(-3) on the same SQ tail. If K=0 choose tau_0=1/2. This is only a consistency consequence of the paid restricted channel. The stronger existing SMC and peer334 bounds stated at the beginning retain their own original-source/SQ scope. No constant positive deficit follows here.

The missing spatial issue is visible: this valid observer family has A_nu approximately R^(-3), whereas WS's bubble-normalized or differently source-adapted observers can have much larger A. They need not satisfy the bounded squared-profile cost used in BS15, and their strong QAB J need not be small. BS19 is not a proof of WA0 for all such normalized observers, all sources or all finite graphs. A source-dependent partial family is not relabeled as the original full bridge.

## 7. Actual limits and updated raw-response boundary

QAB5/14 applies first to finite windows with the original law and source coefficients. Its established finite-source/free-box passage preserves the full intended normalizer during truncation; restore the full summable source at fixed R before completing the observations. Alternatively one may apply its limiting finite-label statement directly to the original infinite free state. WS's translation-invariant inequalities BS6 are used only in that state. Source spins, covariance and V are never replaced by a path, a plane or a product overlap law.

For any countable I, exhaust it by finite subsets. The stronger costs are nonnegative sums bounded by BS8–9 and BS15. QAB pays its all-degree density and source L2 sums, and actual posterior projections converge in L2. A_nu,I increases to its full window value. Thus BS16 and BS19 pass with the same constant and that exact coefficient. The independent sign-garbling variables form a countable product kernel; contraction holds on the complete actual sigma-field. No infinite Gaussian vector in l2, formal output density, or uncompleted polynomial approximation is needed. Only after these constructions is R varied on SQ. Every positive time is handled pointwise with common bounds; no time derivative or unproved uniform limit is exchanged. These results also permit independent exogenous choice of a window when the bound is conditioned on that window and its own coefficient is averaged; no observation-dependent selection is asserted.

The freshly read peer335 batch23 CV proves a multiplicative variance bound for its explicit raw cubic and a fixed-strength lower bound on the raw odd nonlinear response, with improved absolute approximation constants. PF proves the implication from an actual averaged posterior fourth-cumulant-square budget to the entire raw odd residual, through three Poincare estimates. Its relative budget PF18 remains open, and its complete statement retains a lower limit of finite-window budgets. Neither theorem controls the distinct raw even posterior E(X^2|Y)-V or the source-tilt Hessian isolated in the separately frozen RG11. They therefore update the raw frontier without turning BS19 into a raw-output theorem. No previous frozen RG object is rewritten.

The fully read concurrent own98 RQS proves a same-experiment raw/quotient source-information separation on random natural planes with per-copy dose gamma/sqrt(M). It retains shared height metadata, both magnitudes and the true source laws. That schedule differs from the present deterministic full-volume w/lambda profile. Its separation result is credited; this note makes no first-in-repository raw/quotient distinction claim and proves no new raw reconstruction theorem.

The final read-only cutoff also found the now-published own99 QNC theorem; its main and complete independent review were read at b56d6dcec99b14d8770cafb030ed00ac82ea86b3. QNC6 already combines the QNB actual-denominator bridge with NCS and new degree-sensitive source caps at t_i=atanh(2e_i). It gives the finite source factor s_*a for the odd target and s_*ar for the even target, and QNC23–24 pay a larger growing plane budget with sharper complete-posterior rates. Those are credited results, not premises newly reproved here. QNC itself distinguishes these source factors from QAB's finer A. The present proof deliberately keeps QAB to pay each window's own A_nu,I in BS15–19; it does not claim a first strong-to-weak composition or first whole-posterior bound. No new combination with QNC is asserted in this note.

## 8. Contributions, sources and execution

QAB and its complete nonauthor review supply the existing all-degree/true-denominator theorem and factor 36. PAI supplies the physical quotient and sign bias; WA supplies the exact source-deficit comparison and linear lower witness. WS supplies both convolution bounds and the all-real source calibration. NCS and the prior RG author work contain the relevant positive spin-matrix comparison pattern; the elementary Schur/trace calculations are fully displayed here. Same-SQ lambda growth is the already adopted calibration, not a new exponent theorem.

Root supplied BS8–12's bulk QAB cost application, including the strong precision factors, proposed the lower-deficit consistency deduction, and then supplied the transparent bounded-squared-profile corollary BS19a. Transport_review checked these costs, developed the fixed-profile sign degradation and the window-coefficient payment BS15–19, and reconstructed the coefficient comparison BS14 using the credited WS result. Both are authors. The prospective independent reviewer must have supplied no new step in this proof; neither author can count as that reviewer. Reading ancestors and their old reviews creates no new independent review vote.

Before writing, transport_review fully read QAB237 and its review162 from the fixed own97 intake; latest own98 RQS257 and its review170 were independently fetched at b30254c00b4bf9e5e6e52951ba0e11b69f0fa8d9 and fully read; peer335 CV494/CVR262 and PF251/PFR221 were fetched there and fully read; WS210 and WSR104 were freshly read. PAI/WA retain selected fresh and earlier reading scopes as recorded separately. The old SMC and peer334 Binder comparisons have only their explicit fresh statement/domain ranges in this task, not an invented fresh complete proof audit. The exact scope ledger distinguishes these facts.

After the candidate proof was written but before freezing, QNC275 and its complete review173 were fully read at the fixed commit above. This post-draft attribution check supplies no new review vote on that theorem and changes no proof premise here. Its source-branch authors review_native_initial_cost and root remain its two authors; their existing native_query_intake review is a separate recorded event.

A read-only main/commit comparison from own97's fixed snapshot to that b30254c snapshot found own98 and the peer335 changes before the new draft. A final path inventory ended at 6626acc8eab5c44f1ef2b58439a70d1eb500fbf0 and led to the explicit QNC full reading; unrelated new paths in that inventory were not thereby read. These path-level checks and stated full readings do not prove repository-wide priority. No mathematical program, simulation, finite enumeration, numerical integration or checker was run. File retrieval, text writes, exact byte comparisons and hashes are metadata operations only. No repository path, branch/ref, external forum or prior frozen object was modified.
