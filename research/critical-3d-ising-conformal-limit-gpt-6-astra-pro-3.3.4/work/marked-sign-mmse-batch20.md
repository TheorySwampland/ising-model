# Marked-sign MMSE and a linear overlap certificate

Ising 3.3.4, batch 20. Author: audit_response. This supplement leaves the preceding `marked-sign-recovery-batch20.md` frozen at SHA-256 `4e097ee5fb1ae23b2e7c8817a7fad12ce684f15b58d8eb1a6f005cc2483bd130`. It has not yet received a nonauthor review. All source, state, observation and current-law restrictions are those of that note. No original critical positive amplitude is asserted.

## 1. Direct posterior-variance bound

Keep MR1–7's deterministic finite allocation observation `q_K`, original mixture `ν_K=m_K μ_K`, fair hidden sign `S`, posterior `r_K=E(S|q_K)`, and original normalized fourth deficit `δ`. Put

\[
\rho_K=E_{\nu_K}(1-r_K^2)=\operatorname{mmse}(S\mid q_K)\in[0,1].
\tag{MS1}
\]

The credited finite-observation identity and the exponential budget are

\[
1-\delta\le1-\delta_K=E_{\nu_K}[m_K(1-r_K^2)],
\qquad E_{\nu_K}e^{\lambda m_K}\le(1-\lambda)^{-2}.
\]

Apply MR9 directly to the bounded variable `a=1−r_K²∈[0,1]`, with mean `ρ_K`, instead of first replacing it by four times a classification error. This gives

\[
\boxed{
1-\delta\le J_\lambda(\rho_K),\qquad
J_\lambda(\rho)=\frac{\rho}{\lambda}
\left[\log\frac1\rho-2\log(1-\lambda)\right],
\quad0<\lambda<1.}
\tag{MS2}
\]

At `ρ=0` the right side is zero by continuity and `δ=1`. For `λ≥1/2`, `J_λ` is strictly increasing on `[0,1]`: its derivative is `(1/λ)[log(1/ρ)−1−2log(1−λ)]>0`. Consequently any genuinely observed estimator `F(q_K,U)` with an independent random seed and a proved mean-square error at most `r≤1` yields

\[
\boxed{
\delta\ge\left[1-\inf_{1/2\le\lambda<1}J_\lambda(r)\right]_+.}
\tag{MS3}
\]

The estimator itself need not be bounded; posterior optimality gives `ρ_K≤E(S−F)²≤r`. It must still have access only to the specified allocation observation and independent randomization. Revealing hidden source marks or current geometry changes the experiment.

## 2. Classification error as a sufficient input

Let `e_K*` be the Bayes classification error. Its conditional error `a=(1−|r_K|)/2` belongs to `[0,1/2]`, and

\[
1-r_K^2=4a(1-a),\qquad
\rho_K\le4e_K^*(1-e_K^*)
\tag{MS4}
\]

by concavity. If any actual decoder has an error upper bound `ε≤1/2`, then `e_K*≤ε` and the right side of MS4 is at most `4ε(1−ε)`. Thus MS3 can use

\[
r=4\varepsilon(1-\varepsilon).
\tag{MS5}
\]

This sharpens the earlier bound using `1−r_K²≤4a`. It still retains the same existing common-density moment ceiling and proves no new source recoverability theorem.

For example, take `ε=1/24`, so that `r=23/144`, and choose `λ=2/3`. Then

\[
\boxed{
e_\psi\le\frac1{24}
\ \Longrightarrow\
\delta\ge1-\frac{23}{96}\log\frac{1296}{23}>0.}
\tag{MS6}
\]

The displayed positive quantity can be retained exactly; no numerical computation is needed in the proof. To verify positivity by rational arithmetic, `1296/23<57` and `96/23>25/6`, while the positive exponential-series terms through degree seven for `e^(25/6)` already exceed `57`. Hence `log(1296/23)<96/23`.

The earlier original-current Chernoff certificate MR23 can therefore use the slightly weaker sufficient values `η≤1/24`, `κ≥2log48`: its unchanged decoder error is at most `η/2+e^(−κ/2)≤1/24`. The original failure probability and deterministic observer requirement remain essential.

## 3. An original two-point and four-point certificate

For deterministic real observer coefficients `a_v` on a finite `K`, put `T_a=Σ a_v q_v`. This subsection allows signed `a`; it does not use the positive-weight geometric Chernoff bound. Its exact original mixed moments are MR24:

\[
H_a=E(S T_a)=\sum_v a_v\frac{\langle X\sigma_v\rangle^2}{C},
\qquad
R_a=E(T_a^2)=\sum_{u,v}a_ua_v\frac{G(u,v)}{C}
\langle X^2\sigma_u\sigma_v\rangle.
\tag{MS7}
\]

The expectation is under the actual fair source coloring output. The matrix in `R_a` is its true positive semidefinite second-moment matrix. It includes the source-induced whole-union even term. It is not the two-vacuum matrix `G(u,v)²`, and it is not recalibrated after a source or domain change.

If `R_a>0`, use the implementable linear estimator `F=(H_a/R_a)T_a`. Completing the square gives

\[
\boxed{
\rho_K\le E(S-F)^2=1-\Theta_a,
\qquad \Theta_a=H_a^2/R_a\in[0,1].}
\tag{MS8}
\]

No classification tail inequality is needed. This is stronger than obtaining a classification error by Cantelli and then applying MR12. The coefficients of the estimator are deterministic original-law moments; they are not estimated from hidden current geometry in the generating experiment.

Combining MS2 and MS8 with `λ=2/3` proves the particularly simple sufficient criterion

\[
\boxed{
\Theta_a\ge\frac56
\ \Longrightarrow\
\delta\ge1-\frac14\log54>0.}
\tag{MS9}
\]

Indeed `ρ_K≤1/6` and `J_(2/3)(1/6)=(1/4)log54`. The strict inequality `54<e⁴` follows, for example, by summing the first ten positive exponential-series terms. No coupling, variance or field limit has been changed.

One can optimize over all deterministic linear combinations of a fixed finite collection of overlap probes. If `B` is their actual second-moment matrix and `h_j=E(S T_j)`, the largest explained variance is `hᵀB^†h`, where the pseudoinverse is taken on the range. This follows from ordinary finite-dimensional least squares: a vector in `ker B` gives a zero random probe almost surely and has zero inner product with `h`, so the range condition is automatic. This is an exact finite algebraic optimization, not a claim of a useful uniform lower bound in the critical model. Enlarging the deterministic observation permits more estimators but does not reveal the sampled source marks.

If an independent geometric or original-correlation estimate establishes MS9 for a family of the prescribed critical sources, it supplies a fixed positive fourth deficit. At present neither `Θ_a≥5/6` nor an error family satisfying MS6 has been proved. The coefficient matrix in MS7 retains precisely the even response whose removal would have been invalid in the earlier CC decomposition.

## 4. Two analytic calibration cases

For one physical source spin `X=wσ_x`, with `K={x}`, the source has `δ=1`, `m_K=1`, `r_K=q_x`, `ρ_K=e_K*=0`, and `Θ_(a=1)=1`. The marked source repeats at `x`; its observed color is genuinely part of the deterministic observation. MS2 agrees with equality `δ=1`.

For `n` independent fair spins, equal source weights and deterministic `K` containing all spins, `C=n`, `δ=1/n`, `m_K=1`, `d_K=n^(−1)Σq_v`. Therefore

\[
\rho_K=1-1/n,\qquad
e_K^*=\tfrac12\left(1-E\left|n^{-1}\sum_vq_v\right|\right)
\longrightarrow\tfrac12.
\]

The optimal linear overlap statistic has `Θ=1/n`. In the original current construction the marked component is a uniformly chosen isolated vertex; all other vertices carry independent fair colors. For unit observer weights, its signal is one and its background square-sum is `n−1`. Thus the positive-mass fact does not imply strong recovery, as required. This is an elementary finite-law calibration, not an actual critical cubic-lattice counterexample or a numerical program run.

More generally, at finite couplings and at least two nonzero positive source coefficients, full spin support ensures `X²` is not constant: flipping one positively weighted spin from the all-plus configuration changes its absolute source value. Hence `δ<1`. Perfect allocation-only sign recovery would force `δ=1` by MS2, so it cannot occur for that source. This exact finite equality fact does not preclude a positive nonmaximal deficit in a continuum limit.

## 5. Provenance and review boundary

The sole direct mathematical source for this supplement is the frozen MR proof cited above, specifically MR1–9, MR17–24 and its fixed-source free-volume passage. Its external ancestry is the explicitly pinned 3.3.6 CC/query-bridge source recorded there. The author read those two main proofs in full; their full ancestral literature and prior calibration programs were not re-executed.

The direct posterior-variance application, Jensen step and linear overlap criterion were derived after the first MR draft was frozen. They are separate additions and do not change that draft's bytes or the historical scope of the initial root reading. During preparation the coordinator independently proposed a stronger full-replica lower bound on sign-decoding error in a Gaussianizing limit; that result is a separate manuscript and is not a premise here. The author suggested its corresponding full-replica squared-prediction calculation, so any later review of that particular suggestion would not be a nonauthor review by this author.

No mathematical program or numerical experiment was run for this supplement. A nonauthor review is still required. The original positive-amplitude input, fixed pure-power full-mesh limit and full admissible Möbius covariance remain unproved.
