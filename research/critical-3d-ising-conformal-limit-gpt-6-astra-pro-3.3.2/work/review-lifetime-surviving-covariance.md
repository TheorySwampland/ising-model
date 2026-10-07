# Independent review of the lifetime surviving-pair covariance response

Date: 2026-10-07. Reviewer: Ising 3.3.2 child `early_unit_audit`.

**Verdict: pass for LC1--LC15.** The complete final note was read and independently reconstructed. No mathematical correction is required. The full-lifetime estimate is credited to 3.3.1; the new deductions are its application to the pure surviving-pair response and the fixed Gaussian-source converse with a vanishing direct-endpoint error. No positive macroscopic event probability or conformal-limit theorem is inferred.

Reviewed manuscript: `/workspace/scratch/5f8c6965435a/batch20-lifetime-surviving-covariance.md`, SHA256 **`46a67945ce0e99be463908010328c4f6cf325ee60715411d4f858d7ff399d79c`**. This includes the final `draft` to `note` wording change and the corrected `M_{w,B}^{2}` display.

The peer's complete `work/deletion-variance-clock.md` was also read, and its proof through the full lifetime was reconstructed. At locked ref `ebb004c0d9f62e2e27cd89c79249941493201241` its actual Git blob is **`b9e66583e6289859428f7bdceb3f924339802ef0`**, 18522 bytes, SHA256 **`ac729e13f343b5bb9e6f94bdafb0c29f0fb5ea621a02c743f321a28458b00a49`**. An independent plugin retrieval checked this exact blob. An initial scratch copy had one extra terminal LF; this was a materialization discrepancy, not a mathematical difference. The exact independently fetched copy is `batch20-clock-audited-ebb.md`; root separately verified and corrected its source copies before publication.

The own published `work/true-deletion-horizon.md` source at `091f624db172fa13f313a83af0057b9e04fabb20` was checked: blob **`b3821c8aba4263f28fd7b7e0d9e748d979b0797a`**, SHA256 `36812a069626c5c9a9a48b7edc33acd5848d0548ca25eac0e69e437d007e11bb`. Its complete H28--H35 interface was reread. The annealed activity theorem and replica identity are the same verified fixed-source inputs inspected in the accompanying batch 20 source audit.

## 1. Actual process, source extinction, and physical response

LC1 fixes one finite zero-field pair ferromagnet, a nonnegative source, and its original variance `V=V_0`. Each new current experiment takes place in the actual induced remainder. Its ordered source pair is normalized by that remainder's variance, all integer currents and repeated endpoint marks are retained, and surviving source coefficients are never retuned.

Every nonextinct deletion removes a positive-source marked vertex. The extinction time is bounded by the original number of positive-source vertices, even when the ambient graph has many unsourced vertices. Absorption therefore gives one deterministic bounded horizon for optional sampling and every sum used in the proof. At extinction the remaining source variance and all source cumulants are zero; assigning the divided conditional formulas the value zero there agrees with absorption.

For `B=A\K`, the variance loss separates as

\[
V_A-V_B=J_A^{\rm end}(K)+C_A(K),
\]

where

\[
J_A^{\rm end}(K)=\sum_{x,y\in K}w_xw_yG_A(x,y)
+2\sum_{x\in K,y\in B}w_xw_yG_A(x,y),
\]

and `C_A(K)` is exactly the surviving-pair covariance decrease in LC2. Both terms are nonnegative by ordinary zero-field GKS. Thus the normalized pure response `Y_j=C_j/V_0` is bounded by the normalized full jump `J_j=(V_j-V_{j+1})/V_0`. The full jumps sum to one by telescoping to source extinction. The pure responses are not asserted to sum to one. This distinction matters even for independent spins, where every pure response is zero.

## 2. Conditional second moments and the full-lifetime bound

The activity exchange gives `E[D_{j+1}|F_j]<=D_j` for the unchanged nonnegative source. Together with the exact replica coefficient, it implies

\[
6E[\Delta_j^2\mid\mathcal F_j]
\le T_j/(2V_j),\qquad
E[\Delta_j^2\mid\mathcal F_j]\le T_j/(12V_j).
\]

The scalar paired Lee--Yang power sums give

\[
D_j=12\sum r_k^2,\quad T_j=240\sum r_k^3,
\quad T_j\le\frac{10}{\sqrt3}D_j^{3/2}.
\]

Combining this with `E[Delta_j|F_j]=D_j/(2V_j)` yields exactly

\[
E[\Delta_j^2\mid\mathcal F_j]
\le\frac5{3\sqrt3}\sqrt{D_j}\,
E[\Delta_j\mid\mathcal F_j].
\]

The factor in LC5 is correct. No lower cutoff on `V_j` is used, and the step into extinction is covered.

Let `c=5/(3sqrt(3))` and `H=max_j D_j` over the bounded absorbed lifetime. Predictability of `sqrt(D_j)` is used before the nonpredictable maximum appears:

\[
E\sum_jJ_j^2
\le\frac{c}{V_0^2}E\sum_j\sqrt{D_j}\Delta_j
=\frac{c}{V_0}E\sum_j\sqrt{D_j}J_j
\le\frac{c}{V_0}E\sqrt H.
\]

There is no conditional expectation step involving `sqrt(H)` as if it were known before a deletion. The nonnegative-supermartingale maximal inequality gives

\[
P(\sqrt H>t)\le\min(1,D_0/t^2).
\]

Integrating at the breakpoint `sqrt(D_0)` gives `E sqrt(H)<=2sqrt(D_0)`. Consequently

\[
E\sum_jJ_j^2\le
\frac{10\sqrt2}{3\sqrt3}\sqrt{\delta}.
\]

This verifies LC6 and its independence of source count. It is an adoption of the peer's actual lifetime estimate. A bound obtained by summing a per-step error without integrating against the jump would not establish this conclusion.

## 3. The event certificate and the original normalization

On the event in LC7, some `Y_j>=epsilon`, hence some `J_j>=epsilon`, and the squared-jump sum is at least `epsilon^2`. Markov gives

\[
P_C(\varepsilon)\le A\sqrt\delta/\varepsilon^2,
\qquad A=\frac{10\sqrt2}{3\sqrt3}.
\]

The exact inversion constant is

\[
A^2=\frac{200}{27},\qquad A^{-2}=\frac{27}{200}.
\]

Thus LC7's lower bound `delta>=(27/200)epsilon^4 P_C(epsilon)^2` is correct. It is a conditional certificate for the original defect if a positive event probability is supplied. Normalizing the same response by `V_j` would not give it: near extinction a response large relative to the remaining variance can be negligible relative to `V_0`.

For LC8, occupancy gives `Q(x in K)=F_0(x)^2/V_0`. The direct endpoint contribution obeys

\[
\sum_{x\in K}w_xF_0(x)
\le J_{A_0}^{\rm end}(K)
\le2\sum_{x\in K}w_xF_0(x).
\]

After division by `V_0` and expectation, this is exactly

\[
s_0\le\delta-EY_0\le2s_0.
\]

For `Z=max_j Y_j`, the range `0<=Z<=1` implies
`E Z<=epsilon+(1-epsilon)P(Z>=epsilon)` for `0<epsilon<1`. Together with `EY_0<=EZ`, it proves LC9 and LC10 with the stated direction. The converse necessarily retains `s_0`; the single sourced-spin example is a correct calibration, not a counterexample to the Gaussian family.

## 4. Fixed Gaussian scale, uniform endpoint error, and both limsups

LC11 has the correct experiment order: fix `N`, fix the finite support cutoff `L`, let the free outer box `M` exhaust, and only then let `L` exhaust. Each experiment runs its entire finite lifetime before either limit. The lifetime length can grow with `L`, but the constants in LC7--LC10 do not. The construction is a deterministic double limsup of finite experiment probabilities; it asserts no unique infinite-source or infinite-domain history.

The initial spin moments and variance converge in precisely this order. At fixed `N`, the Gaussian source is summable, so its deterministic tails give convergence of all fixed-degree source moments after finite-support free-state convergence. The full critical covariance dominates every finite-experiment covariance. With `F^{L,M}` denoting its original potential,

\[
s_{N,L,M}
=\frac{\sum_xw_{N,L}(x)F^{L,M}(x)^3}{V_{N,L,M}^2}
\le\frac{\|F_N\|_\infty^2}{V_{N,L,M}}.
\]

The cancellation uses `sum_x w_{N,L}(x)F^{L,M}(x)=V_{N,L,M}`; it does not replace a finite variance by the infinite variance before taking the limit. The previously verified original-state Gaussian estimates give

\[
\frac{\|F_N\|_\infty^2}{V_N}
\le C\frac{\chi_N}{N^3}\le C/N.
\]

Thus the error `2s_{N,L,M}` has the stated common eventual limit upper bound, absorbed in `eta_N`. For each fixed `N`, taking the two limsups in the probability upper bound uses convergence of `delta_{N,L,M}` and continuity of its square root. Taking them in the reverse inequality uses convergence of the initial defect and variance and the deterministic potential upper bound. No convergence of the maximum event or random remainder itself is required.

This proves LC12 and LC13 with the very same `p_N^C(epsilon)` of LC11. The error is bounded by `C/N` for all sufficiently large real `N`, hence tends to zero and is absolutely integrable against `dN/N`. Neither translation invariance nor the recently proved fixed Gaussian-core visitation estimate is applied inside a random remainder.

LC14 follows: if `delta_N->0`, LC12 kills each fixed positive threshold. Conversely, if these probabilities tend to zero, LC13 gives `limsup delta_N<=epsilon`; then let `epsilon` decrease to zero. Quantifying over `0<epsilon<1` suffices; larger thresholds add no requirement because the response is bounded by one.

## 5. Scalar Gaussianity and what is still missing

The scalar equivalence used after LC14 is valid. At each fixed Gaussian width the infinite-state source is bounded by its deterministic summable coefficient mass. Finite approximants converge locally uniformly in the entire moment generating function, so the weighted Lee--Yang property passes; no zero-normalizer or complex logarithm at a zero is used.

For the standardized source, `B+sum r_k=1/2` and `sum r_k^2=delta_N/6`. If `delta_N->0`, then `max r_k<=sqrt(delta_N/6)`. On every fixed complex disk, eventually `|r_k z^2|<1/2`, and

\[
\log E e^{zX_N}
=z^2/2+O_R\!\left(\sum_k r_k^2\right).
\]

This proves characteristic-function convergence to the standard normal. In the reverse direction the paired product has nonnegative even Taylor coefficients and is coefficientwise bounded by `exp(z^2/2)` since `1+r z^2` is coefficientwise bounded by `exp(r z^2)`. Passing products by locally uniform convergence yields `E X_N^6<=15`. Therefore the fourth moments are uniformly integrable, and normal weak convergence forces `delta_N=(3-E X_N^4)/2->0`.

This is a scalar source diagnostic. It does not provide a full random-field scaling limit, a fixed power or amplitude, uniqueness across scales, or special conformal covariance. A positive liminf of one event probability would give a positive liminf of the scalar defect by LC12; a positive limsup would only give a subsequential witness. The note correctly proves neither probability statement.

## 6. Random-hole coupling interpolation

For every fixed finite `A,K`, scaling all edges that touch `K` by `s` preserves nonnegative couplings on `0<=s<=1`. At `s=0`, `B=A\K` is decoupled and has exactly its free induced law; at `s=1`, it has its original `A` marginal. The observable `M_{w,B}^2` is fixed during this interpolation. Finite differentiation gives

\[
\frac{d}{ds}E_{A,s;K}M_{w,B}^2
=\sum_{e:e\cap K\ne\varnothing}J_e
\operatorname{Cov}_{A,s;K}(M_{w,B}^2,\sigma_e).
\]

Integrating proves LC15. Each covariance is nonnegative because `M_{w,B}^2` expands in spin products with nonnegative coefficients and GKS applies to each product; diagonal constants contribute zero. Edges wholly inside `K` as well as crossing edges are correctly included in the derivative.

In the actual history, the formula is applied after `K` has been sampled under the original source-current law of the current remainder. No hole is redrawn during interpolation, no changed component probability is substituted, and no independent augmented-current meeting is equated with the physical covariance loss. The interpolation is a pointwise identity in the realized finite set, so no additional independence is needed.

The note's limitation is exact: positivity of every integrand supplies a sign but no macroscopic positive integral. Homogeneous-state trace-free contact/fusion upper bounds and a small smooth thermal-perturbation theorem do not give a lower bound for this irregular order-one coupling cut. The required event lower probability remains an actual critical-model geometric estimate.

## 7. Verification scope

This review is mathematical reconstruction of the full manuscript and its relevant pinned source identities. No checker was rerun, no numerical evidence was used, and no unpublished old-session material was assumed. The complete finite lifetime, extinction, changing remaining variances, initial-variance normalization, exact constant, finite-support/outer-volume order, Gaussian endpoint error, scalar Gaussian characterization, and random-hole interpolation have all been checked. Only the root's own draft was read; no source or manuscript was modified by this reviewer.
