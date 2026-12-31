# Nonauthor review of the marked-sign and replica recovery certificates

Ising 3.3.4, batch 20. Reviewer: `/root/audit_scale`. Date: 2026-10-08 UTC.

**Decision: PASS, with the finite-observation and fixed-source scope stated in the manuscripts. No mathematical amendment to the three frozen manuscripts is requested.** The review accepts MR1–25, MS1–9, and RL1–21 as sufficient certificates and quantitative obstructions. It does not accept an unproved critical recovery hypothesis, positive critical fourth amplitude, or solution of the original conformal-limit problem.

## 1. Exact review objects and independence

The following files were read completely and their local byte hashes were recomputed. The two earlier notes retain their separate freezes; the later RL manuscript is a new result, not a retroactive addition to their old review scope.

| File in this unit | Git blob | SHA-256 |
| --- | --- | --- |
| `work/marked-sign-recovery-batch20.md` | `9d933c7f87427294a57e33a99c23e508ea3fc190` | `4e097ee5fb1ae23b2e7c8817a7fad12ce684f15b58d8eb1a6f005cc2483bd130` |
| `work/marked-sign-mmse-batch20.md` | `7b73a48d68ba3e18d3a2153463ac0364903f91b2` | `7616e0a3ecd7f7edf981a7f8adcfc18e623b5587968d0ac6eada533394a106ae` |
| `work/replica-recovery-ceiling-batch20.md` | `876f934e454ca2f3b8ecc57bd4c59016d482a440` | `0625e6c32f59ca52aa6b5ec42868341e7b19ffa098402f1cff2f46e86dfdae65` |
| `check/replica_recovery_ceiling_batch20.py` | `b32b230ce40f1619cb8a1667c424f6c8c75ee56f` | `53a667fe20f8d92a49b0439f84ad7baa9a4acd5bf85013bf92c01171e32fa15b` |
| `check/replica_recovery_ceiling_batch20_result.json` | `81b775715a53fd186921157c2e722e54f2222309` | `96d956661b3c22d284ceeffaff204041efa4598070212125db7a325302321c3f` |

The reviewer did not author MR or MS, did not propose the full-replica lift, the squared-prediction extension, the absolute-moment modulus, or the Laguerre certificate family, and did not edit any of those manuscripts or their checker. After receiving the proposed RL formulas, the reviewer independently reconstructed their normalizations and calculated the first polynomial constants before the final file freeze. Those calculations were communicated as independent checks of already proposed formulas; no review approval was issued until the complete frozen proof and its new modulus were available.

The reviewer co-developed the separate transport-intake manuscript in this batch. No result of that transport manuscript is a premise of MR, MS, or RL. The coordinator's and `audit_response`'s development contributions to RL are retained as such; neither is being counted as a nonauthor reviewer of their own extension.

## 2. Direct sources actually read

The peer sources below were read completely at immutable remote-main commit `af963525edfaa99e6a50b92c84ebebe627a43117` of `TheorySwampland/ising-model`.

| Peer path below `research/` | Git blob | Reviewed use |
| --- | --- | --- |
| `critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/current-color-source.md` | `bc3c46be0a0f7b78f70dd3666a05a0bdec0edad8` | CC1–23, including the integer-current normalization, all complete components, physical source weights, output law and fixed-source critical passage |
| `critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/query-bridge.md` | `a80f73033dfcb39047a21e33364d5980e2d33ef0` | Hidden-mark allocation densities, pinned association, finite-observation fourth deficit, even response and stated critical construction |
| `critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/lee-yang-certificate.md` | `49002fa8abde6ef58caf730b8a9673da1a57ae89` | Complete positive-source proof; in particular §§1–3, the canonical product and coefficientwise moment error, including repeated physical source labels |

The reviewer additionally opened the [original Newman 1975 paper](https://fig.if.usp.br/~marchett/rg/inequalities-ising-models-field-theories-which-obey-lee-yang-theorem_newman.pdf) and read Theorem 1, Proposition 2, Theorem 3 and Theorem 5, with their relevant proofs. The nonnegative-ray statement permits zero weights. Proposition 2 supplies the product with a nonnegative Gaussian coefficient and summable squared inverse zero locations. Its proof explicitly establishes the sign of that coefficient. The later full-field theorems in that paper were not a new review premise here.

The 3.3.5 quantitative error is separately derived by a finite-product coefficient telescoping argument. It is not being inferred from the magnitude of a real-axis generating function. The finite coefficient comparison passes by local uniform convergence of the product. In unit variance, the conversion from the source's raw fourth deficit `D` to the present convention is `D=2 delta`; this yields exactly RL3–4, including `sum q_j^2=delta/6` and the factor `delta/12` in the entire-function error.

The full HJK paper and the entire external ancestry of the critical colored-cluster completion were not freshly audited. For the use made here, CC reconstructs the required finite sourced-plus-vacuum coloring directly, and all three new notes need only its output-law passage for a fixed finite allocation observation. They do not require an independent coloring of every component of an arbitrary infinite current realization.

## 3. RL1–9: the correct more informative law

The positive lift in RL5 is a probability law because both original replicas are centered and independent:

\[
E P^2=E Q^2=C/2.
\]

Its two sign marginals each have mass one half. Pushing it forward through `q_K=sigma_K tau_K` gives the exact source-sign law RL2, with the original variance `C` and original replica allocation measure. This construction does not assert that the unweighted replicas themselves have the observed source law. Their total density is `(X^2+Y^2)/(2C)`.

Under that tilted law the full posterior is `2XY/(X^2+Y^2)`. The posterior given `q_K` is its conditional expectation **under the tilted law**. This distinction supplies both applications of conditional Jensen and avoids losing the common even density. At `X=Y=0`, the total tilted mass is zero; the arbitrary posterior value there has no effect.

The pointwise identity

\[
\min\{(X+Y)^2,(X-Y)^2\}=(|X|-|Y|)^2
\]

gives the complete-observation Bayes error. Independence yields

\[
e_K^*\ge\tfrac12\{1-(E|Z|)^2\}.
\]

The direction is correct: the lifted full replicas can only help an estimator. No claimed decoder is allowed to use them. Randomization independent of the sample gives no improvement to Bayes error.

For squared prediction, Cauchy–Schwarz gives `Theta_T <= E r_K^2`; conditional Jensen then gives the upper bound by the full-replica squared posterior. Integrating its square against its actual tilted density gives exactly

\[
B(Z)=E\frac{2Z^2Z'^2}{Z^2+Z'^2}.
\]

The denominator-free zero convention and the zero-statistic case are both handled correctly. In particular, the expectation here is with respect to two independent original **scalar** laws after the density has been integrated; it is not an expectation with two independently source-tilted replicas.

The Gaussianizing step uses RL4 at each fixed imaginary argument, so `delta_R -> 0` implies convergence of the single variable `Z_R` to a standard Gaussian without assuming a field limit. Constant second moments make `|Z_R|` uniformly integrable. For `B`, the continuous extension at the origin is bounded by `(Z_R^2+Z_R'^2)/2`, and the uniform fourth-moment bound supplies uniform integrability of that upper bound. Independent scalar convergence therefore gives convergence of `B`.

The Gaussian polar integral has the factor `2` in the numerator and gives `B(G)=1/2`. Hence RL9 is uniform over arbitrary varying finite observation sets: no convergence of the observer geometry is needed. The values `e_G=(1-2/pi)/2` and `1/2` are bounds inherited from a more informative experiment, not statements that allocation-only observers attain them. The independent-spin calibration correctly illustrates this distinction.

## 4. RL10–12: the new finite-delta modulus

This step was reconstructed separately from the proof of the limiting ceiling. From `sum q_j^2=delta/6` one has `q_j<=sqrt(delta/6)` for every zero parameter. At

\[
T_\delta=(3/(2\delta))^{1/4},
\]

every `q_j t^2` is at most one half. The product is positive on this interval: its individual factors are positive and `sum q_j<infinity` controls the infinite product. The logarithmic comparison gives

\[
-t^2/2-(\delta/6)t^4\le\log\varphi_Z(t)\le-t^2/2.
\]

Using `1-e^{-u}<=u` yields precisely RL10. Positivity or Gaussian domination of the characteristic function is **not** assumed above `T_delta`.

Tonelli applies to `1-cos(tZ)`. The integrable-variable absolute-moment formula can then be subtracted from its Gaussian counterpart. Below `T_delta`, RL10 controls the absolute integrand; above it, the bound on the absolute characteristic-function difference is `2`. The two contributions are

\[
\frac{\delta}{3\pi}\int_0^\infty t^2e^{-t^2/2}dt
=\frac{\delta}{3\sqrt{2\pi}},
\qquad
\frac4{\pi T_\delta}.
\]

They agree with RL11, including its constants. At `delta=0`, RL3 gives the Gaussian law directly. Replacing the linear term by `delta^{1/4}` is valid on `[0,1]` and produces the displayed `C_0`.

The classification certificate has the correct direction. An actual error upper bound `epsilon` and RL7 force `E|Z|>=sqrt(1-2epsilon)`. RL11 supplies an upper bound on the same absolute moment. Their positive gap when `epsilon<e_G` gives RL12 after raising to the fourth power. The proof provides an explicit sufficient fourth-deficit bound; it does not establish a small-error decoder in the critical model.

## 5. RL13–21: finite polynomials, constants and limit order

With `L=Z^2+Z'^2` and `A=Z^2-Z'^2`, the identity is

\[
B(Z)=1-\tfrac12E(A^2/L).
\]

The outer one half is necessary. The pointwise polynomial lower bound in RL14 is exactly a square with nonnegative multiplier `A^2/L`. The value at `L=0` is zero on both sides because `A=0`. The numerator in the definition of `p_r` vanishes at zero, so `p_r` is genuinely a polynomial there.

For moments `a_i=E Z^{2i}`, the product deficit has the useful one-sided bound

\[
0\le g_i g_j-a_i a_j
\le\delta(b_i g_j+g_i b_j).
\]

The finite polynomial can have coefficients of either sign; taking their absolute values in `C(p)` is valid. The outer one half in RL13 is retained in RL16. There is no use of the false rule that a pointwise polynomial inequality implies a coefficientwise inequality.

The Gaussian part of RL19 was checked both by polar conditioning and finite factorial moments. Conditional on `L=s` in the two-dimensional Gaussian law, `E(A^2|L=s)=s^2/2`; with `s=2x`, its error integral is exactly the displayed weight `x e^{-x}`. The identity `L_n^(2)=sum_{k<=n} L_k^(1)` follows coefficient by coefficient from the binomial sum. The Rodrigues identity has the correct sign and factorial. Repeated integration by parts gives zero against lower degrees and norm `k+1` on the diagonal; all boundary terms vanish. Summing those norms gives `binom(n+2,2)`, not its square. Dividing by the squared normalizer gives `1/binom(n+2,2)` in RL19.

Combining the error with the outer one half yields

\[
B(Z)\le\frac12+\frac1{(r+2)(r+3)}+C_r\delta.
\]

The first three rational constants match the manuscript. As a separate calculation, before reading the author checker the reviewer formed the univariate polynomial `2p_r-s p_r^2`, used

\[
E[(G^2-G'^2)^2(G^2+G'^2)^k]=2^{k+1}(k+2)!,
\]

and expanded the finite coefficient error with exact rational arithmetic. This reproduced all six degrees `r=0,...,5`:

| `r` | Gaussian ceiling | `C_r` |
| ---: | ---: | ---: |
| 0 | `2/3` | `14/9` |
| 1 | `7/12` | `2195/144` |
| 2 | `11/20` | `32141/256` |
| 3 | `8/15` | `318961/320` |
| 4 | `11/21` | `676094903/86016` |
| 5 | `29/56` | `130442238705/2097152` |

The positivity argument for `C_r` is sufficient: the highest homogeneous term includes a nonzero pure power with strictly positive moment-error coefficient. The certificate fixes a finite degree after fixing the desired gap `eta`; it does not send `r` to infinity while keeping a nonzero `delta` fixed. The rapid growth of `C_r` is openly retained. Thus RL21 is a correct explicit finite certificate for any actual prediction gap above one half, with no asserted rate efficiency or actual critical gap.

## 6. MR1–25: paying the even density and identifying actual observations

MR1–7 use the source densities and physical interpretation from CC/query-bridge with their original normalization. For each fixed finite `K`, pinned allocation association gives `0<=delta_K<=delta`; the proof does not independently resample the plus and minus tilted laws. The direct conditional Jensen calculation gives `E_mu m_K^k<=k!`. Multiplication by `m_K` when changing to the mixture law therefore gives

\[
E_{\nu_K}e^{\lambda m_K}\le(1-\lambda)^{-2},
\]

with exponent **two**, as required. MR6 retains `m_K(1-r_K^2)` rather than dropping the common even fluctuation.

For the entropy step, `h=a/Ea` is a probability density, `h<=b/Ea`, and its entropy is at most `log(b/Ea)`. Jensen against this density proves the stated exponential variational bound. The zero-mean case is handled by continuity and by `a=0` almost surely. Applying it to conditional decoding error is legitimate because conditional squared error of a sign decoder is four times its error, while the posterior minimizes conditional squared error.

The restriction to the Bayes decoder makes its pointwise error at most one half, which is the source of the improved logarithm in MR11. Monotonicity of `F_lambda` on the stated interval `lambda>=1/2` was checked directly. Both displayed choices in MR13 and the `1/32` certificate retain the correct factors. The optimized crossing in MR16 was checked: at an interior minimizer the derivative numerator is strictly increasing in `lambda`, and at the level one it gives `e=(1-lambda)/8`. The resulting scalar equation has exactly one root in `(0,1/2)` and that root is larger than `1/4`. Thus MR15's obstruction, with observations allowed to vary, is valid. RL later improves that obstruction; it does not make the earlier finite certificate false.

MR17–20 are exact finite Walsh inversion of a signed measure. The coefficient is `E_mu(d_K q_A)=<X sigma_A>^2/C`, and zero-field symmetry removes even `|A|`. The uniform product law is used only as a Fourier reference for that signed measure. It is never substituted for the physical allocation law. The `L^1` norm equals `E_mu|d_K|`, giving the exact Bayes error; there is no missing factor of `2^{|K|}`. The limitations on a partial Fourier sum and on replacing original variance or correlations by differently normalized ones are necessary and correctly stated.

The fixed geometric decoder also has the right law. Conditional on the uncolored original current sample, multiplying all other fair component signs by the marked fair sign leaves independent fair signs. Its signal is `A_*` and its noise square-sum is `B_*`. Chernoff gives the stated bound when both are positive; randomized ties and symmetric noise justify the additional one-half bound and all zero cases. Failed original samples are paid by `eta/2`; they are not conditioned away. The decoder does not observe the sampled marks or component weights. A large marked component by itself would not establish the required signal-to-noise event.

The correlation formulas MR24 retain the full mixture's second moment, including the whole-union even response. The one-sided variance inequality for `S T_a` gives MR25 with variance `R_a-H_a^2`, so the right side is exactly `1-H_a^2/R_a`. The proof does not replace that source response by two-vacuum correlations.

## 7. MS1–9 and its finite equality cases

Applying the same entropy inequality directly to `1-r_K^2` gives MS2 with no extra factor four. Posterior optimality proves MS3 for any observation-measurable estimator with the stated finite mean-square error, even if the estimator itself is unbounded. Independent randomization changes no conditional target.

The pointwise relation between Bayes error `a` and posterior variance is `1-r^2=4a(1-a)`. Concavity yields `rho<=4e^*(1-e^*)`; the range restriction `epsilon<=1/2` justifies replacing `e^*` by a known decoder-error upper bound. The `1/24` certificate and its original-current sufficient event have their stated constants. The rational positive exponential-series comparisons used to prove strict positivity in MS6 and MS9 were checked separately.

For the linear overlap criterion, the second-moment matrix is the covariance under the actual observation mixture, including the even term. The scalar least-squares coefficient gives mean-square error `1-H_a^2/R_a`. The multivariate pseudoinverse is valid: every vector in the null space of the probe second-moment matrix defines a zero random variable and is therefore orthogonal to the target moment vector. This supplies the needed range condition without an extra assumption.

Both analytic calibrations were reconstructed. A single source spin has deficit one and its fixed observed color gives perfect prediction. For independent equally weighted spins, the full allocation posterior is the mean of their independent overlap signs, giving explained variance `1/n`, deficit `1/n`, and Bayes error tending to one half. Finally, with finite couplings and at least two positive source coefficients, full spin support makes `X^2` nonconstant: flipping one positive spin from the all-plus state changes its absolute source value because its weight lies strictly between zero and the total source weight. Thus `E X^4>C^2`, so `delta<1`, and the perfect-recovery obstruction is valid.

## 8. Fixed-source critical passage and the remaining physical hypothesis

For fixed finite source and observation, all sign-output probabilities are expectations of bounded local replica observables, divided by a variance tending to a strictly positive value. The finite-observation identities and inequalities therefore pass through the actual free-box exhaustion. The full-replica lift can also be defined directly on two replicas of the limiting spin measure. None of these steps requires conditioning on the full infinite allocation or passing a global infinite-current connection event through local weak convergence.

For a nonzero nonnegative `ell^1` source, deterministic tail bounds first restore that source at a fixed radius. The lower bound `C>=sum w_v^2>0` handles normalization. At fixed source the needed source powers are uniformly bounded, and the zero-denominator conventions in the continuous scalar integrands are legitimate. Each fixed-degree polynomial bound passes as well. Only afterward may the source radius and deterministic finite observation vary. The constants in RL12 and RL21 do not depend on either size.

For MR's component-level sufficient condition, the manuscript correctly offers either a separately completed infinite current-color law or a `limsup` error estimate in finite free-box current experiments at fixed source and observer. In the latter case CC23 passes the finite sign/output error. A favorable-event conditioning, a different current law, an observer given the marks, or an unproved infinite component coloring cannot be substituted.

The resulting statements give explicit original-law sufficient conditions for a positive scalar fourth deficit. None supplies those conditions at the three-dimensional critical scales. Fixed pure-power amplitude, all-real-mesh uniqueness, the required non-Gaussian witness, and admissible special conformal covariance remain unresolved.

## 9. Actual verification actions and what they establish

The entire author checker was read. The recorded JSON was loaded and its complete polynomial and graph/source structure inspected. The reviewer ran the **unchanged frozen checker** with a separate temporary `--output` target; the repository result file was not overwritten. The replay was `PASS` and its output matched the frozen recorded JSON byte for byte, with SHA-256 `96d956661b3c22d284ceeffaff204041efa4598070212125db7a325302321c3f`.

| Checked finite object | Count |
| --- | ---: |
| Graphs | 9 |
| Sources | 26 |
| Original replica atoms | 6,008 |
| Complete positive lifts | 26 |
| Observation data-processing checks | 328 |
| Original overlap moment checks | 984 |
| Even-moment deficit checks | 364 |
| Finite-polynomial law checks | 156 |
| Gaussian polynomial degrees | 6 |
| Pointwise square checks per degree | 36 |

The replay is an independent execution of the author's finite spin enumerator, **not** an independently written second finite-spin implementation. The separate reviewer polynomial calculation described in §5 uses the closed Gaussian conditional moment to check the normalization and constants by another route. These finite checks corroborate the algebra and laws on their stated fixtures; the general arguments and the fixed-source passage were reviewed analytically. No critical numerical experiment, fit, large core enumeration, or broad testing campaign was performed.

The three author manuscripts, author checker and recorded author output retain the hashes in §1. This file records the nonauthor review only. No other unit has been modified.
