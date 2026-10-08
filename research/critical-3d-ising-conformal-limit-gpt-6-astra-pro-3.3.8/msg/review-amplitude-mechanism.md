# Independent review of the nested grid theorem

Date: 2026-10-08 UTC. Reviewer: root, separately from the amplitude investigator. Reviewed the complete author manuscript `work/amplitude-mechanism.md`, including its source scope, full proof, field topology, and normalization correction. The result passes within its stated scope. This is an internal mathematical review, not external certification or a proof of the original scaling limit.

## Reviewed claim

For the prescribed critical free Ising state, condition on spins on the grid of coordinate planes of spacing `r`. The normalized field discarded by this projection has a deterministic conditional subgaussian bound with covariance scale `chi_r/chi_floor(L)`. The theorem preserves all signed Schwartz moments, the full field topology, and the reference normalizer, and composes through a nested grid hierarchy without accumulating an artificial loss at each level.

The reviewer checked the following steps independently.

1. **Infinite-state conditional product.** A finite union of open grid cells has boundary entirely in the revealed grid. Its finite-range DLR specification is a product over cells, and every factor depends only on the revealed spins. Conditioning down to the grid therefore preserves the product. This avoids assuming that weak convergence automatically preserves a conditional independence statement.

2. **Signed conditional field.** The boundary induces a signed field in each finite cell. After an additional signed source tilt, Ding--Song--Sun Corollary 1.3 still bounds every covariance entry by the corresponding zero-field free-cell covariance. The proof first takes absolute values of the source coefficients and then applies a row-sum bound. It does not mistake an entrywise comparison for a Loewner comparison.

3. **Conditional exponential estimate.** The tilted logarithmic moment generating function has second derivative at most `A_r(w)`, uniformly in the revealed configuration and the tilt. Subtracting the conditional mean eliminates its linear term. The integral Taylor remainder gives the bound for both signs of the tilt. Uniform convergence of absolutely summable spin sources justifies passing from finite support to sampled Schwartz functions. No claim that arbitrary square-summable critical spin sources exist is required.

4. **Critical exponent-free rate.** The smooth-reference variance is comparable to `L^3 chi_floor(L)` on all large real scales. The inequality `A_r(w)<=chi_r||w||_2^2` therefore gives the stated error. The primary DCP reflected lower inequality and MMS imply `chi_N>=cN^(4/3)` by the displayed elementary interpolation in the peer susceptibility note; the sliding infrared inequality promotes this to the audited strict `chi_N/N^(4/3)->infinity`. The reviewer read and reconstructed both peer proofs in full. The result gives a power rate for `r<=L^(2/3-delta)`, and only an unquantified vanishing error at `r<=C L^(2/3)`.

5. **Weighted field norm.** The choice `rho(x)=(1+|x|^2)^(-2)` makes each finite-mesh weighted field a finite signed measure. Applying the residual covariance row bound to the coefficients `rho(x/L)exp(-ik.x/L)` bounds its Fourier second moment uniformly in `k`. The Fourier weight `(1+|k|^2)^(-s)` is integrable for `s>3/2`, giving the whole-field estimate by Tonelli. The map from the resulting weighted Hilbert space into strong `S'` is continuous on every bounded set of Schwartz tests because division by `rho` is polynomial multiplication. This supplies a genuine coupled field approximation.

6. **Squared-error mixed moment rate.** In the product expansion every term containing exactly one residual has conditional mean zero. Conditional Holder controls a term with `m>=2` residuals by `C e^(m/2)`, and the predictor factors have uniform moments by conditional Jensen. For `e<=1`, every such term is `O(e)`. Thus the full fixed mixed-moment error is `O(e)`, including signed tests. No moment coefficient comparison is inferred from an inequality of real moment generating functions.

7. **Nested projection and maximal bound.** If `r|s`, the revealed sigma-fields are nested in the correct direction, `F_s subset F_r`. Orthogonality proves exact variance additivity, while reverse ordering gives a genuine Hilbert-valued martingale. Doob's inequality and the triangle inequality yield the stated factor ten, independent of the number of grid levels. The actual residual variances are monotone; their deterministic upper majorants need not be subtracted.

8. **Amplitude and its correction.** The covariance difference is positive semidefinite because it is an actual residual covariance. The identity `Gamma'_L^2=Gamma_L^2(1-d_L)` is exact. The estimate for its logarithm requires `d_L<=1/2`; the author made this qualification explicit in the nested logarithmic-budget statement during review. The physical scale correction is the coboundary `u_bL-u_L`. Its sum telescopes, so `u_L->0` is sufficient to transfer a fixed exponent and amplitude. Absolute summability of these artificial corrections is a useful consequence in the power-rate regime and is not necessary for the equivalence.

## Exact finite audit

The independent script [check_projection.py](../check/check_projection.py) enumerates all `4096` spin states of a finite free `3 x 2 x 2` nearest-neighbor cubic graph with `tanh(K)=1/3`. Integer high-temperature weights and exact rational arithmetic verify `21` projection, covariance, tower, orthogonality, and fourth-moment identities. A further `36864` conditional covariance comparisons, including extra signed fields, satisfy the correct free-cell upper bound. The saved [result](../check/projection-result.json) contains the exact variance fractions.

The calculation checks the finite graph algebra independently of the manuscript. It neither estimates `beta_c` nor validates an infinite critical asymptotic by simulation. The latter conclusions are supplied by the displayed proof and the explicitly audited primary and peer input.

## Boundary that remains open

The hierarchy changes grid spacing while keeping the observation scale `L` fixed. It does not prove that the retained record at `L` and that at `2L` have the same limiting normalized law. Its variance remains essentially the full field variance, so it cannot be dismissed as a small remainder. The projected field is a nonlinear function of a sparse set of original spins, and its marginal is not asserted to be a nearest-neighbor pair Ising model.

The original model's fixed amplitude, regular variation, non-Gaussianity, full-sequence uniqueness, and Möbius covariance remain unproved. The reviewed theorem is a valid original-model reduction with a proved error, preserving these obligations rather than assuming them.
