# Independent review: physical source experiments and terminal-grid information

Unit **Ising 3.3.8**, batch 04. Reviewed 2026-10-08 UTC by the curvature/contact branch, not the author of the source-response manuscript.

**Disposition: PASS.** I read the entire frozen manuscript and reconstructed its estimates and parameter distinctions. I found no required mathematical correction. The new result controls information lost between two nested observations of two specified source-tilted original-spin laws. It does not prove contraction under physical dilation or establish the normalization and uniqueness target of the unit.

## 1. Exact reviewed objects and adopted inputs

- [`work/scale-source-response-batch-04.md`](../work/scale-source-response-batch-04.md), SHA-256 `bcbba13cda71631170a435bce79ed12a43251214bea19d15d11304192fbd44b0`.
- [`check/check_scale_source_information.py`](../check/check_scale_source_information.py), SHA-256 `c8b03b2db37fb615987f2faf6ade7592aee12932cf9a6b49e2e4dc54ff6dc72f`.
- [`check/scale-source-information-result.json`](../check/scale-source-information-result.json), SHA-256 `8673d7d99c57baa40be395f5497153bf464d94d044341d1695113590da952c93`.

All three hashes were checked against the files. I read the full checker and saved result but did not rerun them. No author file was edited.

I reread the complete [`cell-scale-path-corollary.md`](../work/cell-scale-path-corollary.md) and the all-real cell-pressure derivation in Section 2 of [`source-response-batch-03.md`](../work/source-response-batch-03.md), and checked the stated relation to (CG6) of [`cell-gaussianization.md`](../work/cell-gaussianization.md). The adopted external ingredient remains the previously audited arbitrary-real-field finite-cell covariance theorem, Ding--Song--Sun, arXiv:2107.09243v3, Corollary 1.3. This review does not claim a new independent audit of that primary paper or import any new result from the peer response notes. The needed smooth-normalizer source-jet budget is an already proved input; no regular variation is assumed.

## 2. Same-space change of baseline and infinite-source passage

For real absolutely summable coefficients, all three spin observables `F_b`, `F_c`, and `W=F_c-F_b` are bounded. Thus the baseline and final measures are equivalent on one spin space, and all relative entropies appearing in the proof are finite. In particular, the observed-grid likelihood is the conditional expectation of the full likelihood:

\[
 \frac{d\nu_j}{d\mu_{b,j}}
 =\frac{\mathbb E_b(e^W\mid\mathcal F_j)}{\mathbb E_b e^W}
 =e^{K_j(1)-\Psi}.
\]

This statement is valid for the infinite grid sigma-field and does not require a counting density on infinite spin configurations.

The original grid DLR law is a product over finite interiors. An absolutely summable magnetic tilt changes the field of each finite cell and the grid marginal while preserving this conditional product structure. The added field can have arbitrary signs and size. The finite-cell covariance bound, followed by Schur's inequality, therefore applies at every interpolation value `u`, with the same deterministic proxy `a_{j,C}(w)`. It does not require a global covariance comparison for the infinite-volume tilted state.

The source truncations converge uniformly as spin observables. On each compact real `u` interval, the exponential densities and derivatives through the required orders are bounded by deterministic constants for fixed `b,c`. This justifies conditional MGF differentiation and the passage from finite cell unions to the full countable collection. Also `A_j<infinity` because `w` is in `ell^2`, and `S_j <= A_j^(3/2)`. Thus the cell second- and third-derivative bounds can be summed. The proof's constants in those bounds depend only on `w` and the zero-field cell proxy, even though the domination used to justify convergence may depend on the bounded baseline field norm.

The already proved all-real estimate gives centered second moment at most `a`, centered fourth moment at most `16 a^2`, and hence third cumulant at most `4 a^(3/2)`. Therefore (SS10), including its factor four, remains valid at the arbitrary baseline.

## 3. Entropy loss, the final-law innovation, and the coefficients

I independently obtained the unobserved entropy as

\[
 H_j=\mathbb E_\nu[W-K_j(1)]
 =\mathbb E_\nu[K_j'(1)-K_j(1)],
 \qquad K_j'(1)=\mathbb E_\nu[W\mid\mathcal F_j].
\]

The derivative at one is a **final-law** conditional expectation. Replacing it by a baseline expectation would give the wrong expansion.

Since `K_j(0)=0`, integration by parts yields

\[
 K_j'(1)-K_j(1)=\int_0^1uK_j''(u)\,du.
\]

Using the third-derivative bound and expanding at the final endpoint gives

\[
 \left|K_j'(1)-K_j(1)-\tfrac12K_j''(1)\right|
 \le4S_j\int_0^1u(1-u)\,du=\tfrac23 S_j.
\]

This checks the factor `2/3` in (SS14) and each endpoint contribution in (SS5). Independently, `0 <= K_j'' <= A_j` gives `0 <= H_j <= A_j/2` without using the cubic remainder.

For `r|s`, the coarse-grid sigma-field is contained in the fine-grid sigma-field. All conditional projections in the following identity are under the same final law:

\[
 \mathbb E_\nu\operatorname{Var}_\nu(W\mid\mathcal F_s)
 -\mathbb E_\nu\operatorname{Var}_\nu(W\mid\mathcal F_r)
 =\mathbb E_\nu\operatorname{Var}_\nu
   (\mathbb E_\nu[W\mid\mathcal F_r]\mid\mathcal F_s).
\]

Consequently `H_s-H_r=I_r-I_s` is one half of this nonnegative innovation variance up to `2(S_r+S_s)/3`. This is an averaged total-variance identity; no sign is assigned to a realized difference of conditional covariance matrices. Data processing gives `I_r-I_s >= 0`, and `H_r >= 0` gives its upper bound `A_s/2`. The innovation upper bound is `A_s`.

Each open fine cell belongs to one coarse interior when `r|s`: the fine cell cannot cross or contain a coarse-grid plane. The fine interiors omit some additional sites and `chi_r <= chi_s`, so in each coarse cell

\[
 \sum_{C_r\subset C_s}a_{r,C_r}
 \le (\chi_r/\chi_s)a_{s,C_s}\le a_{s,C_s}.
\]

Summing `a^(3/2)` first inside a coarse cell and then over coarse cells proves `S_r <= S_s`. This verifies the final factor `4/3` in (SS5). The full-observation convention `r=1` is consistent: its pressure is linear, `A_1=S_1=0`, and its unobserved variance and entropy vanish. Equal endpoints are also harmless.

Both entropy and final-law projection variances telescope across any finite divisibility chain because its endpoints, final law, and source difference are fixed. Applying the endpoint theorem therefore introduces no number-of-levels factor. This fact changes the observation sigma-field and makes no assertion about physical-scale contraction.

## 4. Physical source displacement and Fisher information

I checked (SS17)--(SS19) against the actual smooth reference normalizer. The physical derivative is

\[
 \partial_{\log L}\{\Gamma_L^{-1}f(x/L)\}
 =\Gamma_L^{-1}\{\mathsf Af(x/L)-h_Lf(x/L)\},
\]

with bounded `h_L`. The grid parameters remain fixed. On the compact ratio interval `[R,BR]`, integrating this derivative gives a Schwartz envelope with a factor `|theta| |log(L'/L)|`, uniform even when the two scales merge. It uses neither a derivative of `chi_floor(L)` nor a derivative of an adaptive grid schedule.

The complete coefficient square sum is `O(R^3/Gamma_R^2)` and the largest `s`-cell square sum is `O(s^3/Gamma_R^2)`. Together with `Gamma_R^2 asymp R^3 chi_floor(R)`, these give respectively

\[
 A_s\le C\theta^2\delta^2q_{R,s},\qquad
 a_*\le C\theta^2\delta^2q_{R,s}(s/R)^3,
\]

and hence

\[
 S_s\le A_s\sqrt{a_*}
 \le C|\theta|^3|\delta|^3q_{R,s}^{3/2}(s/R)^{3/2}.
\]

The floor convention is consistent because `s <= floor(R)`. This checks every susceptibility-ratio and geometric exponent in (SS8). The remainder is cubic in the actual source displacement, and its bound is independent of how large or signed the baseline field is. Allowing different endpoint magnetic strengths follows by splitting their difference as stated in the manuscript.

For the physical-parameter experiment the full score is `theta(Y_tau-EY_tau)`, and its observed score is its conditional expectation under that same tilted law. The displayed Fisher information and its nested-grid loss therefore follow from the same projection identity. At each fixed physical scale, the source and its first two derivatives are absolutely summable, so Taylor expansion is in the bounded-observable norm. Likelihood ratios then converge uniformly as the displacement tends to zero; conditional expectations and their second moments are continuous. This justifies the limit in (SS22), with coefficient one half.

The stronger finite-displacement bound is correctly expressed in terms of the actual source difference and the final tilted law. The manuscript explicitly avoids replacing it by a first jet with an unjustified uniform cubic error. Such a replacement would also need the second-jet cross terms.

The baseline conditional recovery kernel has precisely the claimed density and reproduces the target grid marginal. Its entropy error is `H_j`. With total variation defined as the supremum over events, Pinsker and `H_j <= A_j/2` give `TV <= sqrt(A_j)/2`, checking the factor in (SS23). The estimate need not vanish on a susceptibility plateau at a fixed physical ratio.

## 5. What the sign does not establish

I differentiated the actual grid relative entropy independently. The mean derivative of the conditional pressure cancels the derivative of the global normalization, leaving

\[
 \partial_\tau\mathscr I_j
 =\theta\operatorname{Cov}_{\mu_\tau^\theta}
       (Y_\tau,K_j^0).
\]

Subtracting at the two grids proves (SS25), and the full-space special case gives `theta^2 Cov(X_tau,Y_tau)`, as in (SS26). These formulas have no sign supplied by the preceding argument. Even a nonnegative original probe has a generally signed physical jet. The variance-one reference only forces the zero-source covariance of that reference and its derivative to vanish.

Thus the manuscript preserves three necessary boundaries: observation coarsening is not physical dilation; genuine source tilts of one spin state are not unperturbed field pushforward laws at two meshes; and the local positive Fisher metric is not a time-directed dissipation theorem. No regular variation, pure-power amplitude, full-sequence uniqueness, non-Gaussianity, or conformal covariance follows from the established estimates alone. The final section identifies the remaining signed native covariance rather than claiming it has been controlled.

## 6. Calibration audit

The checker uses a five-site path at `tanh(J)=1/3`; its edge weight `3+sigma_i sigma_(i+1)` has exactly this coupling. Baseline and target fields are integer multiples of `log(2)`, so their spin probabilities and likelihood ratios are rational. Its source increment includes both signs. The three nested observations are all sites, `{0,2,4}`, and `{0,4}`.

I checked the formulas for the full and conditional likelihoods, final conditional mean and variance, entropy chain rule, final-law innovation orthogonality, and endpoint telescope. Entropies are compared as exact rational coefficients of prime logarithms; the floating evaluation does not enter those equality checks. The saved labeled exact counts sum to **249**. The three separately labeled numerical bridge readouts calibrate the nonnegative entropy losses and cubic bounds, and are not represented as exact assertions. The finite path test does not establish any critical asymptotic fact, and the manuscript says so.

No new experiment or repeated old test was needed for this review. The mathematical conclusion is established by the full displayed original-state argument and its already audited finite-cell input, with the finite calculation serving only as a targeted algebra calibration.
