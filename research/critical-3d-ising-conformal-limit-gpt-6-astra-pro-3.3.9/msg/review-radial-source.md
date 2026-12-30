# Independent review of `work/radial-source.md`

Unit: **Ising 3.3.9**. Batch 09. Reviewer: **Lacia / `patch_response`**. Author of the reviewed manuscript: **root**. Date: 2026-10-09.

## 1. Verdict and frozen identity

**PASS for the complete revised manuscript, RS1--RS28, in its stated finite-law and conditional transport scope.** The main estimates allow arbitrary signed interactions with the stated absolute row bound. Ferromagnetism and positivity of the source are required only in the explicitly identified Gaussian-moment inputs. The comparison with the actual sign marginal and the additional cost of comparison with the original finite Ising law remain separate.

| Reviewed final identity | Value |
|---|---|
| File | `work/radial-source.md` |
| Bytes | 17,585 |
| LF count | 350 |
| SHA256 | `5cb66b1cbef2b2ab89afe8c8ae37f8bae2c371c54d4cf85cc9a4b9121a765eea` |
| Git blob | `c6ef89e45d61e6128df3100fa21e0e5cd4a1a0c7` |

I read the complete manuscript, reconstructed its finite proofs, and checked the revised complete text. I did not modify the author's file or run a numerical experiment. The initial reviewed version had 17,004 bytes, 344 LF, SHA256 `aabe3c1808f45bcbf8880b304b6d832fba49dffe64cd71d7c7cb96781fc08fd4`, blob `6e80d959b70c5cc6b32f8c4deb0d16464752867e`. Three author revisions during review are recorded below; none changes a displayed mathematical estimate.

The optional matching sentence originally omitted an explicit ferromagnetic-interaction hypothesis. The author added `J >= 0`, `b >= 0`, even pinning and the positive definite M-matrix condition, and adjusted the introductory scope sentence. The field window after RS16 now explicitly uses a normalized-source parameter. Finally, the explanation of RS19 now uses the correct difference of logarithmic tilted expectations, rather than describing it as a difference of expectations of a log density. All three revisions were reread and are included in the final hash above.

## 2. External proof and dependency scope independently checked

**Brascamp--Lieb input.** I opened the original [Carlen--Cordero-Erausquin--Lieb preprint, arXiv:1106.0709v2](https://arxiv.org/pdf/1106.0709), read the assumptions and (1.3)--(1.7), and read the complete Section 2 proof. Original images of the variance formula and the main proof calculation were also checked. The imported statement concerns a full-space integrable density with a `C^2` potential whose Hessian is positive definite. For a linear observable and a Hessian lower bound `sI`, (1.3) gives variance at most `||c||_2^2/s`. No boundary extension is taken from that source.

**Matching input.** At pinned frontier `96ba7624f113684ccb593facf70e3261f019304d`, I read the actual body of Ising 3.3.7's [radial-matching.md](https://github.com/TheorySwampland/ising-model/blob/96ba7624f113684ccb593facf70e3261f019304d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/radial-matching.md), especially RM1--RM16 and their complete inverse-positivity, Wick and deletion proofs. The source identity recorded by the author is blob `5ae5a64cfe2becb8ac182b0165c91289592431b2`. My adopted check is the finite factorization and its Gaussian majorant; no critical amplitude or endpoint claim from that manuscript is used by this review.

**Non-even pinning.** I read and independently reconstructed RZ1--RZ10 in the same pinned frontier's [radial-zero-class.md](https://github.com/TheorySwampland/ising-model/blob/96ba7624f113684ccb593facf70e3261f019304d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/radial-zero-class.md), recorded source blob `3bfdd324d9c388ce6ab5cbea14c3f0cc230e78ed`. Its elementary Gamma/Kummer, orthogonality, and finite-zero-factorization arguments suffice to verify the scalar obstruction mentioned in RS Section 4. I do not claim an independent audit here of that file's later all-order Hankel hierarchy.

**Original source scale.** This unit's `work/cycle-scale.md` had already received my complete independent review in batch 08. I reread Section 4 for the actual inputs used in RS24: the variance comparison on all large real source scales, divergence of susceptibility, and ferromagnetic comparison with the containing free graph. The elementary lattice sums for the fixed smooth positive probe were also checked directly. The radial-endpoint manuscript [RE] is motivation only for RS; its asymptotic expansion is not a premise of the proofs reviewed here, and I did not independently audit that expansion for this review.

## 3. Conditional convexity and the orthant passage: RS1--RS5

The matrix estimate is valid for every sign configuration. A symmetric matrix with absolute row sum at most `B` has operator norm at most `B`; hence `diag(T+d)-K_sigma >= (T-D-B)I=sI`. Signed conditional couplings require no positivity inequality for spins.

The regularization `W_epsilon` is `C^2` at `epsilon`: its two pieces have the same value, first derivative `-T/epsilon`, and second derivative `T/epsilon^2`. It is convex, and `W_epsilon(r) >= -T log(epsilon) >= 0` on `r <= epsilon`. Thus the full-space potential retains Hessian at least `sI` even after any real linear tilt. For fixed finite dimension and tilt, its density is bounded by an integrable Gaussian times the displayed polynomial weight, uniformly in `epsilon`. At each positive coordinate it converges to the original density; at each negative coordinate it vanishes. Boundary hyperplanes have zero Lebesgue measure. The partition function has a positive finite limit, and all polynomial moments used in RS3 converge by domination.

This proves the orthant variance statement from precisely the cited full-space theorem. The constants survive the limit because they do not depend on `epsilon`, the sign configuration, or the size of the graph. It is not necessary to take the orthant regularization limit uniformly in volume: each finite inequality is first proved with the same constant.

The log moment-generating function along a real linear tilt has second derivative equal to a variance covered by RS3. Integrating over the whole interval between 0 and either sign of `h` yields RS4. The tail bound gives

`E |eta|^p <= 2 (2 ||c||_2^2/s)^(p/2) Gamma(1+p/2)`.

Its fourth-moment consequence is `16(||c||_2^2/s)^2`. Exact Gaussian even-moment domination is not inferred from this centered sub-Gaussian bound, in agreement with the author's explicit qualification.

## 4. The signed conditional mean estimate: RS6--RS7

Integration of the derivative of `r_x` times the conditional density gives the constant `T+1`, not `T`. The boundary term at zero vanishes because the relevant factor is `r_x^(T+1)`, and the quadratic coercivity controls the boundary at infinity. The resulting identity is

`(T+d_x) E r_x^2 - sum_y K_xy E(r_x r_y) = T+1`.

Choose a site maximizing `E r_x^2`. Cauchy--Schwarz bounds every `E(r_x r_y)` by that maximum. Taking absolute values of the couplings gives `(T-D-B) M_2 <= T+1`. This step does not suppose that the conditional interactions are ferromagnetic. Applying the same identity at an arbitrary site yields the stated bound on `|E r_x^2-1|`.

Since `Var(r_x) <= 1/s`, subtracting the variance controls `|(E r_x)^2-1|`; positivity of `E r_x` permits division by `E r_x+1 >= 1`. Finally `s,T-D >= T/2` and `m_2 <= 3` give exactly `(4+2D+6B)/T`. The estimate is for the untilted conditional radius law, uniformly in its sign pattern; no unwritten assertion of the same mean bound under arbitrary magnetic tilts is needed later.

## 5. Actual observables and their pressures: RS8--RS13

Conditional on the signs, the coefficient vector for `M_phi` is `(b_x S_x)_x`, whose squared norm is `Q` even for a signed source. RS4 therefore gives the centered conditional variance and exponential-moment bounds with `v_0=Q/s`. The mean estimate supplies `|g(S)-M_S| <= epsilon_T W` by the triangle inequality.

The decomposition

`M_phi-M_S = (M_phi-g(S)) + (g(S)-M_S)`

has orthogonal summands in `L^2`. This proves the sum `v_0+a_0^2` in RS9 without an unnecessary factor two. RS10 is the tail moment estimate followed by Minkowski; RS11 is the conditional variance identity and the reverse triangle inequality for `L^2` norms. Global sign reversal gives zero means for all three variables, including `g`, because the conditional radius law is unchanged by simultaneous reversal of all signs.

For every real `h`, conditional Jensen gives `E(exp(h(M_phi-g)) | S) >= 1`, while RS8 gives the Gaussian upper bound. Multiplication by the positive factor `exp(hg)` and averaging under the actual `P_T` prove RS12. The uniform pointwise mean error then proves RS13. In particular, the argument concerns the actual continuous marginal and the actual annealed sign marginal; it never identifies `P_T` with `mu_J` or identifies `g` with a linear spin source.

## 6. The complex remainder and transport hypotheses: RS14--RS17

Conditional centering cancels the first Taylor term exactly. For `r=Re(z)` and `0 <= u <= 1`, Cauchy--Schwarz gives

`|E(eta^2 exp(u z eta) | S)| <= 4 v_0 exp(u^2 r^2 v_0)`.

Here the two inputs are the fourth moment `16v_0^2` and RS4 at the real argument `2u r`; the square root of that exponential moment supplies the exponent `u^2 r^2 v_0`. Integration against `1-u` gives `2|z|^2 v_0 exp(r^2 v_0)`. The remaining deterministic conditional-mean error contributes `|z| a_0 exp(|r|a_0)`. In both terms the average multiplier is `L_g(r)`, which is at most `L_{M_phi}(r)` by conditional Jensen. Thus all factors and the coefficient 2 in RS14 are correct, and no division by a possibly vanishing complex transform occurs.

After scaling by `sqrt(V_N)`, the exact budgets are the displayed `a_N` and `b_N`. RS16 is now explicitly a window for the normalized source, with raw field `h/sqrt(V_N)`. For a compact set of complex parameters, the real part lies in a bounded interval. The pointwise real exponential bounds in RS17 bound that entire interval by convexity, so RS14 tends uniformly to zero. Cauchy's formula then transports each fixed moment. For a finite list of sources, the stated common normalization, triangle inequalities for `W` and `sqrt(Q)`, and Hölder at finitely enlarged real parameters supply the same hypotheses for every fixed linear combination; polarization gives mixed moments.

RS17 is retained as a hypothesis. Neither `L^2` closeness nor a bounded second moment for arbitrary laws alone supplies uniform exponential integrability.

The optional matching route is valid under the revised hypotheses. With `A=diag(T+d)-J` positive definite and off-diagonal nonpositive, its inverse `C` is entrywise nonnegative by the Neumann/Perron argument in RM4. The law at `T=2n` is a polynomial tilt of `N(0,C)`. Gaussian completion of the square and labeled Wick pairings give RM7, including pairings between different copies of the same site. The matching deletion ratio has positive real part in the common right half-plane; a nonzero nonnegative source then produces a Gaussian factor times positive imaginary-zero pairs. Their variance identity gives the optional real Gaussian bound. This finite algebra uses the positive definiteness of `A` itself and does not additionally require `A-TI` to be positive definite. It is not available for arbitrary signed `J` or arbitrary signed sources.

For the non-even qualification, RZ1--RZ10 give a direct finite scalar reason: the Kummer transform at a negative noninteger parameter has finitely many real zeros but infinitely many total zeros. The former follows from a derivative with a fixed-sign Beta-integral representation; the latter follows by substituting a hypothetical finite-zero exponential-polynomial factorization into its differential equation. Consequently it has off-axis zeros. This is a sufficient verified boundary for the optional matching statement; it is not an input to RS1--RS17.

## 7. Returning to the original finite Ising law: RS18--RS22

Along `u K_sigma`, all absolute row bounds and conditional mean/variance bounds remain uniform for `0 <= u <= 1`. Thus

`|E(r_x r_y)-1| <= 2 epsilon_T + epsilon_T^2 + 1/s = delta_T`.

The last covariance bound uses Cauchy--Schwarz and the two one-coordinate BL variance bounds, so its sign is irrelevant. Integrating the log radius partition function in `u` gives the exact original Ising energy plus a remainder of absolute value at most `delta_T sum_{x<y}|J_xy|`. At `u=0` the radius normalizer is independent of the signs. This proves the density identity RS18 and both sides of its ratio bound.

The corrected proof of RS19 is exact:

`p_{M_S}(h)-p_{mu_J,b}(h) = log E_{mu_{J,h}} exp(R_T) - log E_{mu_J} exp(R_T)`.

Each logarithm lies between `inf R_T` and `sup R_T`, so their difference is bounded by the oscillation, at most `2 delta_T J_H`. The estimate is valid for every real source parameter and also for signed couplings. Combining it with RS13 gives RS20 with the volume cost displayed separately. The same density ratio gives RS21 by absolute integration against `exp(Re(z) b.sigma)`.

Only at the ensuing Ising Gaussian bound are `J >= 0` and `b >= 0` used. In that scope, zero-field GHS and sign reversal give the real exponential bound in terms of the actual Ising variance. Under RS22, the already proved pressure comparisons then establish RS17, and RS14 plus RS21 prove locally uniform entire transport to the original finite Ising source. The full-field sign marginal itself is not claimed to be Lee--Yang.

## 8. Cubic source scale and remaining costs: RS23--RS28

The diagonal `d_x=6 beta_c` is retained at the free boundary, consistent with the principal lattice quadratic form. The source weights are the original `f(x/N)` on their full finite support. For every large real `N`, the fixed smooth positive probe has `W_N` and `Q_N` of order `N^3`, and the already proved critical variance scale is `V_N` of order `N^3 chi_ceil(N)`. Substitution in RS9 gives precisely

`C_f [1/(T chi_ceil(N)) + N^3/(T^2 chi_ceil(N))]`.

The containing-volume constant does not enter this radius error. The condition RS26 makes the second term vanish, and the first vanishes as well. RS27 follows by separately requiring the normalized mean error times the field and normalized conditional variance times the squared field to vanish.

The return to finite Ising has the additional cost `delta_T J_H <= C_beta |H|/T`. If `T_N/|H_N| -> infinity`, that cost vanishes; the source support already contains order `N^3` sites, so this condition also implies RS26. Ferromagnetic domain comparison bounds the finite Ising variance by the prescribed infinite-state `V_N`, verifying the remaining condition in RS22. This proves the expensive diagonal approximation claimed by the manuscript. It does not prove a smaller-pinning endpoint comparison, convergence of the original critical Ising scale family, or a nonzero fourth amplitude.

The review found no remaining mathematical defect in the final frozen version. No supplementary finite simulation is required for these analytic inequalities.
