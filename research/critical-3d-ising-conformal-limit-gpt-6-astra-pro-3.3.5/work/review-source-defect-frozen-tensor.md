# Independent review of the actual source defect in the frozen zero-field tensor

**Unit:** Ising 3.3.5. **Reviewer:** `/root/review_source_defect`. **Decision:** **PASS for the complete frozen body identified below, including SD1–SD24 and its unnumbered argument. No mandatory mathematical correction was found.** The original three-dimensional non-Gaussian conformal scaling-limit problem remains **OPEN**.

The reviewer did not author or develop this candidate. Its substantive authors are root and survey_scale. This is one new nonauthor review of this body, not a new review vote for any ancestor. The reviewed body contains a second-moment estimate; it contains **no all-moment extension**, and this vote does not cover one added subsequently.

## 1. Frozen identity and actual reading scope

The complete candidate was read without truncated output before the proof audit:

- Body: `/workspace/scratch/d781838df207/survey_scale/source-defect-frozen-tensor.md`.
- SHA-256: `ac248363561ca8642ebd2c214d5eccf430ffdb4af543f2a54951b7c4bff2ded8`.
- Size: 20,452 bytes; 325 LF.
- Author freeze: `/workspace/scratch/d781838df207/survey_scale/source-defect-freeze.md`, read completely.
- Freeze SHA-256: `5d639ce43c4bc51d3b79929ed50eea8f0ad843cc78f2d343aa96d5fd40232445`.

The root `AGENTS.md` was read completely. `AGENTS2.md` was not read. The unit `ENTRY.md` was read through line 57, including its problem boundary, source/review rule, and allowed unit scope. The candidate's complete proof and scope statement were audited; it was not reviewed from an author summary or from a formula list.

The following supporting text was actually read from the local snapshot under `ising-model/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/`:

| Source | Actual scope read in this review | Use |
|---|---|---|
| `work/root-pair-posterior-budget.md` | Complete local file, 267 LF / 15,924 bytes | Original positive component law, RP1–RP2, repeated-label convention, fixed actual output law, and the precise initial tensor normalization. Its other results were read but are not needed as premises of SD18. |
| `work/nonisolated-root-hessian-payment.md` | Lines 1–99, 221–273, and 320–410 of the local 471-LF / 26,360-byte file | Original active-block setup, NH20 and its positive-current curvature derivation, NH27 and mean comparison, and complete §7 fixed-R construction. No new complete audit of NH1–NH32 is claimed. |
| `work/posterior-martingale-budget.md` | Lines 427–552 of the local 858-LF / 44,597-byte file | Complete §5: cumulant filtering, PM25–PM30, source-leg contraction, and boundary of the initial-slope result. |
| `work/actual-source-order-obstruction.md` | Complete local file, 264 LF / 14,053 bytes | The finite pin-revelation example and its exact large-time versus small-time scope. This is background for §7, not a premise of the new defect bound. |
| `work/review-nonisolated-root-hessian-payment.md` | Complete local file | Existing review's accepted NH input boundary and fixed-R contract. Its ancestor reading is not counted as the present reviewer's reading. |

There is a resolved source-byte detail. Each of the four main supporting files locally has one additional terminal LF beyond the connector-reported source body. The following were checked without modifying any file: removing exactly one final byte and computing the Git blob gives, respectively,

| Source | Git blob after removing the one appended terminal LF |
|---|---|
| NH | `5a80f20f4e0acaf9ce9d592f4369fcf6e47c089f` |
| RP | `016dbf0d0bddadbda6910aa0f24852657732f497` |
| PM | `ac18ce1658750fbb4e1071f61c1de743b9381451` |
| AO | `ba2e83aac214b96aeee7551cbfd08a05cf35c792` |

These are exactly the four connector-reported identifiers in candidate §8. Thus its source mathematical text is correctly identified, with the local terminal-newline difference recorded rather than hidden. The present reviewer did not independently fetch the remote main ref or reauthenticate its repository tree. The candidate's named commit remains the author's pinned source snapshot; the local content identity above was independently checked.

## 2. Inherited premise and scope

The new argument uses the existing finite-graph FKG nonnegativity, all-real-field DSS entrywise covariance cap, positive sourced-plus-vacuum complete-component covariance identity, and zero-field domain comparison. Their consequences used here were reconstructed from the read source text, but their entire external-paper and ancestral proof chains were not newly re-proved. The complete-component identity retains physical endpoints when parity labels coincide.

The fixed-R application also uses the existing DE/FD calibration for the prescribed critical free state, including `F_i <= lambda`, and the previously established free-box/complete-observation construction summarized in NH §7. No new claim of a uniform-in-R approximation rate, countable filtering SDE, or critical amplitude is admitted. These inherited boundaries are explicitly recognized in candidate §8 and are appropriate for the new result.

The local mathematics below does not rely on a moving fourth-cumulant sign, positive-time source order, independence of the covariance defects, an independently sampled field law, or a separately adapted smaller source.

## 3. SD2–SD13: original experiment, curvature and exact covariance drift

The observation likelihood is correct: conditional on the physical spins it contains
`exp(sum h_i sigma_i - t sum q_i sigma_i^2 / 2)`, and `sigma_i^2 = 1` removes the second term from the posterior tilt. The original spin sample, every output channel and the innovations filtration are retained. The terminal representation `h_i = t q_i sigma_i + sqrt(t q_i) Z_i` is the actual mixture law, not an independent Gaussian-field replacement.

If `F_i = 0`, nonnegative zero-field correlations imply that the positive-coupling connected component of that vertex has no source weight. It is independent of every source-active component. Its outputs remain present, but all derivatives of the source covariance in those directions vanish. If `q_i > 0` and `F_i > 0`, adaptation and `alpha > 0` force `w_i > 0`. Thus the Schur vector `r_i = w_i / sqrt(q_i)` is strictly positive on the stated active block. The case `alpha = 0` has no active observed channel and is correctly handled as a zero tensor case.

For the nonnegative symmetric active matrix `A = sqrt(Q) G sqrt(Q)`, source adaptation gives `A r <= alpha r`, hence `rho <= alpha`. At each posterior, FKG and DSS imply the entrywise covariance bound; testing a signed vector through its absolute value gives `Cov_h(s_active) <= rho I` in quadratic-form order. This is not a Loewner comparison with `A`. The inactive independent block need not obey the same bound and is not used by the gradient argument.

For a nonzero positive component summand, differentiation of its log likelihood ratio gives twice the deleted covariance minus the complete covariance. The first is positive semidefinite and the second has the active-block cap `rho I`. For a positive sum, the log Hessian adds the positive semidefinite covariance of its component log gradients. This proves SD10 from the inherited identity without assigning a sign to a difference of posterior covariances. Zero channels are never put inside a logarithm.

The capped-log step is valid on the whole Euclidean active field space. A lower Hessian bound `-L I` for `log f`, evaluated at displacement `grad(log f)/L`, gives

\[
\|\nabla f\|^2\le 2L f^2\log(F/f).
\]

For `L = 2 rho`, the inequality `x log(1/x) <= 1-x` yields exactly

\[
\|\nabla_z c_i\|^2\le 4\rho c_i(F_i-c_i).
\]

When `L = 0`, the bounded above convex log function is constant. No omitted division by a zero cap is required.

The finite filtering identity was independently derived by subtracting the product of the posterior means of `X` and `sigma_i` from the posterior mean of their product. All three posterior expectations are martingales. The quadratic covariation of the first two is `sum_j q_j c_j C_ij dt`; this supplies the negative drift in SD12, and the remaining noise coefficient is exactly the third cumulant, namely `grad_z c_i`. There is no extra drift or naked higher-cumulant trace. FKG and the original source adaptation then give

\[
0\le J_i=\sum_jq_jc_jC_{ij}
\le\sum_jq_jF_jC_{ij}
\le\alpha\sum_jw_jC_{ij}=\alpha c_i.
\]

The final sum correctly includes unobserved source sites. Finite bounded-spin derivatives justify the Itô expectations on every finite interval.

## 4. SD14–SD22: quadratic defect and tensor scale

Set `D_i = F_i-c_i`, `m_i = E D_i/F_i`, and `y_i = E D_i^2/F_i^2` for `F_i > 0`. The exact covariance drift gives `m_i' <= alpha(1-m_i)` and `m_i(0)=0`. Thus `m_i <= 1-exp(-alpha t)`.

Itô's rule, with the diffusion square retaining its sign, gives

\[
\frac{d}{dt}ED_i^2
=E(2D_iJ_i+\|\nabla_zc_i\|^2)
\le(2\alpha+4\rho)E(c_iD_i).
\]

Using `c_iD_i/F_i^2 = D_i/F_i-D_i^2/F_i^2`, rather than replacing `c_i` by its cap, is the decisive second-moment step. With `K = 2 alpha+4 rho`, it yields

\[
y_i'+Ky_i\le K(1-e^{-\alpha t}),\qquad y_i(0)=0.
\]

The stated convolution solution and its explicit exponential form agree:

\[
R_{\alpha,\rho}(t)
=K\int_0^t e^{-K(t-s)}(1-e^{-\alpha s})\,ds
=1-\frac{K}{K-\alpha}e^{-\alpha t}
 +\frac{\alpha}{K-\alpha}e^{-Kt}.
\]

Here `K-alpha = alpha+4 rho > 0` when the displayed division is used. Taking the increasing forcing at its endpoint gives the first SD17 bound. Dropping the exponential convolution and then using `1-exp(-alpha s) <= alpha s` gives the other two, with quadratic coefficient `K alpha/2 = alpha(alpha+2 rho)`. The bounds hold at all finite times, not just as a formal series at zero.

Zero-field fourth-cumulant coefficients are nonnegative after the minus sign in SD8. RP1 at zero field and zero-field domain comparison establish this also for all repeated physical labels. The tensor is a deterministic positive linear map at zero field. For a triple with nonzero initial contraction, the proposed weights

\[
\pi_{\beta i}
=\frac{b_{\beta i}q_iF_i}{U_0(a_0)_\beta}
\]

are deterministic, nonnegative and sum to one. Every retained denominator `F_i` is positive. Source linearity followed by scalar Jensen gives the claimed second-moment bound for that triple, with no independence requirement for the `D_i`. A zero denominator means the entire nonnegative contraction vanishes both initially and at the defect. Summing the ordered triples proves SD18.

The comparison `a_0 <= alpha w` is used only in the frozen positive map, so its energy costs exactly `alpha^2`. Under the original calibration, substituting the valid curvature cap `rho <= 1` by `1` gives `K = 6` and

\[
E\mathcal T_0(d_t)
\le\left(1-\frac65e^{-t}+\frac15e^{-6t}\right)\mathcal T_0(a_0)
\le3t^2\mathcal T_0(w).
\]

Integration gives SD19 with coefficient one on `T^3`. Dividing by the same original `V` or `6V` does not change the experiment. SD20 follows from the mean covariance bound, entrywise positivity of `U_0`, and Jensen for the tensor norm; its upper bound is pathwise. SD21 is ordinary Cauchy–Schwarz in the same actual probability space and tensor Hilbert space.

For the isolated unbiased spin, `d_t = tanh^2(t sigma+sqrt(t) Z)` and `T_0(b)=4b^2` are correct. The fixed `(sigma,Z)` coupling and the bound `|tanh(sqrt(t)(Z+sqrt(t)sigma))/sqrt(t)|^4 <= (|Z|+1)^4` justify dominated convergence. The limiting coefficient is `E Z^4=3`. This proves sharpness of the leading universal constant over the stated finite adapted class; it does not assert that the isolated spin is the original lattice or that the entire exponential envelope is optimal.

## 5. SD23 and the fixed-R complete-record passage

At each prescribed real `R >= 1`, the original Gaussian source, `X`, `V`, `lambda` and `q` remain fixed. Summability of `w` and `sqrt(q)` supplies all bounded-source and field-tail requirements. The existing calibration is sufficient for `alpha = 1` in every free spin box; no box-specific recalibration is made.

For fixed finite observations, free-box correlations and bounded-source moments converge. The finite initial source coefficients `q_i F_i^H` and each retained zero-field fourth cumulant therefore converge. On the common Wiener reference, the terminal density is precisely

\[
L_{I,t}=e^{-t\sum_{i\in I}q_i/2}\,
\mu_0(e^{h_I(t)\cdot\sigma}).
\]

The existing exponential envelope supplies integrability and identification of this density with the actual model. Multiplying the nonnegative squared contractions by this density before applying Fatou is the correct direction for the spin-box upper bound.

In the observation exhaustion, the finite-record coefficient vector is explicitly `d_i^I = 1_{i in I} q_i(F_i-c_i(h_I))`. Each fixed coordinate converges to the complete-record defect and is bounded by `w_i`. The complete terminal field lies in `ell^1`, and finite truncations converge in that norm. The bounded tilted source moments and positive denominators consequently identify the limiting posterior covariances. Uniform boundedness of each spin fourth cumulant and `sum_i w_i < infinity` then justify dominated summation over the source coordinate for any fixed tensor triple. This is enough even though the defects themselves need not increase as observations are added.

For a fixed finite triple set, use Fatou for its contractions multiplied by the same convergent actual terminal density, and then increase the triple set. On the deterministic right side, `a_0^I = Q_I F` increases entrywise and the nonnegative triple coefficients and triple index sets increase. Thus the initial energies increase to exactly `T_0(a_0)`. They are finite: a uniform fourth-cumulant bound, `sum_i w_i < infinity` and `sum_i q_i < infinity` suffice. No spatial decay estimate is missing here.

This proves SD1 for the unchanged complete record. Tonelli gives SD19. For the lower mean bound used in SD20, convergence of the bounded source covariances against the existing integrable likelihood envelope supplies dominated convergence; a reversed use of Fatou is unnecessary. SD21 follows again directly after the Hilbert-space identification. These are fixed-R statements for each real R, with uniform constants but without a claimed uniform-R convergence rate or an infinite-dimensional SDE.

## 6. SD24 and the remaining obstruction

The identity

\[
U_t(a_t)=U_t(a_0)-U_0(d_t)-(U_t-U_0)(d_t)
\]

is exact samplewise source linearity. SD18 controls only `U_0(d_t)`. SD21 permits its cross term with `U_t(w)` because both are evaluated on the same actual output record; it does not transfer the bound to `(U_t-U_0)(d_t)` or to `U_t(d_t)`. No positive-time comparison between the fixed sources `a_0 <= w` follows from the zero-field coefficient sign. The candidate states these restrictions accurately.

The read AO source uses `t_epsilon = 10 log(1/epsilon)` tending to infinity while a strongly observed pin is revealed and the weak coordinates remain asymptotically unobserved. Its actual-output counterexample therefore has the large-finite-time scope attributed in §7, and gives no universal small-time counterexample. The candidate makes no stronger deduction from it.

Consequently this batch establishes a genuine source-defect payment at its initial fourth-tensor scale. It leaves the mixed tensor-motion/source-defect term, the full relative posterior tensor budget, CV's nonlinear upper direction, positive critical amplitude, fixed pure-power full-sequence normalization, and complete non-Gaussian conformal scaling limit open.

## 7. Execution record and final decision

All mathematical checking in this review was analytic. No simulation, enumeration, numerical quadrature, symbolic algebra program or theorem prover was executed. Shell tools read files, counted bytes/lines and checked hashes. An attempted read-only `git status`/`git rev-parse` failed because the local repository path is a content snapshot without a Git directory; the chained size query in that call did not run and was subsequently run separately. This failure did not change any file. No external paper, remote ref or forum was accessed.

The reviewer wrote only this scratch review. No frozen body, freeze record, supporting manuscript, repository file or remote object was modified. No other unit was changed. The candidate was checked again for its frozen SHA-256 after the review was written.

**Final decision: one complete nonauthor PASS for the identified 20,452-byte SD1–SD24 body. Mandatory correction: none. Any subsequent mathematical body change, including an all-moment extension, requires a separately identified review target. The original research problem remains OPEN.**
