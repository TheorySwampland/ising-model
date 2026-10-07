# Independent review: mesoscopic separation of the ordinary-fold sources

Ising 3.3.1, 2026-10-07 UTC. This is a non-author mathematical review of [ordinary-fold-mesoscopic-source-separation.md](ordinary-fold-mesoscopic-source-separation.md). The core estimates were independently reconstructed before receipt of the frozen manuscript; the complete frozen text was then read. Only this new scratch review was written. No author, ordinary-fold interface, repository index, publication record, or peer file was modified.

## Bound author and verdict

The reviewed manuscript has 13,754 bytes and 314 lines:

- SHA256 `8dfb8091e30cbc05bdde1a392386517c14d1dee7418305b2feeb40c2d5ba1414`;
- Git blob `7561d5417e1bf8fe1140139ada40ab6290694c3d`.

These identities were recomputed from the exact bytes. **MS1–MS18 pass. No mathematical correction is requested.** The theorem is a genuine additive reduction for the actual ordinary-model geometric certificate at every sufficiently large real source scale. It preserves its source weights, original variance, common reveal past, finite-order optimization, and specified free exhaustion. It does not prove a positive amplitude.

## 1. Finite pointwise kernel and repeated source labels

The kernel MS1 is nonnegative because each connector conditional expectation is nonnegative. Expanding the two weighted connector factors gives exactly four independent source sums, with coefficients `product_j u_R(x_j)`. Across the two factors the same source site may occur in both pairs: a product of conditional means is not the product of same-realization color indicators. The definition neither forbids these terms nor incorrectly forces them to vanish.

The pointwise estimate MS3 is not inferred from domination of a single equal-source quartic polynomial. It comes from the stronger peer theorem with four independently chosen delta profiles. In the original finite folded ferromagnet, the peer's six-partition identity and nonpositive fourth Ursell functions give

\[
K_{4,n}(x_1,x_2,x_3,x_4)
\ge\frac{4b_\beta}{3}\sum_{|P|=2}\mathcal I_{P\mid P^c}.
\]

The formal labels remain distinct slots even when their sites coincide. Selecting the nonnegative term `P={1,2}` therefore yields

\[
0\le i_{n,\eta}(x_1,x_2\mid x_3,x_4)
\le\frac{3}{4b_\beta}K_{4,n}(x_1,x_2,x_3,x_4)
\]

for every deterministic reveal order. The coefficient `3/(4b_beta)` is correct. It requires neither equality of the two complementary partition terms nor allocation symmetry under exchanging the two colors. The positive boundary rungs generally preclude that latter symmetry.

I also checked the coefficient in the inherited six-partition cancellation: in the sum of the three two-reflected cumulants minus three unreflected cumulants, each two-D term has coefficient `-4`, while the zero-D and four-D terms cancel. Odd-D terms vanish by spatial reflection. This produces the factor four in front of the sum of connected color deficits, followed by the factor `4/3` from the original Ursell sign. The finite delta-source use is within the stated peer theorem; no distinct-support assumption is added.

For every pairing `ij|kl`, physical two-current switching in the same original finite graph gives

\[
0\le K_{4,n}\le2G_n(x_i,x_j)G_n(x_k,x_l).
\]

The probability factor in that identity is at most one. Marked-root conventions include repeated formal sources. For example the contraction `K_4(x,x,y,z)=2G(x,y)G(x,z)` is consistent with the corresponding repeated-source identities, and diagonals are not discarded. No four-current augmentation, random-current FKG, or comparison of different source laws enters here.

Using any chosen pairing in this upper bound is legitimate even if it differs from the two pairs defining the connector kernel: first MS3 dominates by the symmetric original fourth cumulant, and only then is the desired physical current channel selected. This is essential when a close pair crosses the two conditional connector factors.

## 2. All-scale susceptibility and variance comparisons

The manuscript's cube argument was independently checked using only the covariance kernel `G`, its translation invariance and entrywise nonnegativity. For `Q_m={0,...,m-1}^3`,

\[
A_m=\sum_z\prod_{j=1}^3(m-|z_j|)_+G(z)
\le m^3\chi_m.
\]

In `A_(4m)`, retaining `|z|_infinity<=2m` gives `A_(4m)>=(2m)^3 chi_(2m)`. Partitioning `Q_(4m)` into 64 translates of `Q_m` and applying the L2 triangle inequality gives `A_(4m)<=64^2 A_m`. Independence is unnecessary. Dividing proves exactly

\[
\chi_{2m}\le512\chi_m,
\]

since `64^2/2^3=512`. Iteration and integer rounding give comparisons under every fixed dilation. For a fixed contraction factor, choose a finite number of doublings to reach the original radius; the constant may depend on that factor. No monotonicity in direction, MMS estimate, selected-scale susceptibility profile, or covariance power law has been used.

For a fixed nonzero nonnegative compact smooth profile `f`, its support contains at most `C_f R^3` sampled sites and its pair displacements have size at most a fixed multiple of R. Bounded coefficients and the row sum bound give `V_(f,R)<=C_f R^3 chi_R`.

Conversely, `f` has a fixed open cube on which it is at least a positive constant. For all sufficiently large real R, that scaled cube contains a translate of `Q_m` with `m` comparable to R. Nonnegative correlations give a variance lower bound by a positive multiple of `A_m`. Restricting to displacements at most `floor(m/2)` gives at least `(m/2)^3 chi_floor(m/2)`, and the fixed-dilation comparison then yields

\[
c_fR^3\chi_R\le V_{f,R}\le C_fR^3\chi_R.
\]

This checks MS8 on the full real tail, including source-location and integer-rounding issues. The nonnegative-profile hypothesis matters in the comparisons. The argument concerns the original infinite-state covariance throughout; it does not claim such a lower bound in an arbitrary small finite free box or a deleted random domain.

## 3. Uniform absolute error before optimizing the reveal order

For one chosen close pair `ij`, combining the two pointwise bounds costs `3/(2b_beta)`. Summation over the other two independent source coordinates gives exactly `V_(Lambda_n)(u_R)`, as in MS9. Free-volume ferromagnetic comparison bounds `G_n` by the original infinite-state `G`, and hence that variance by `V_(u,R)`.

The designated close-pair sum is at most `C_u R^3 chi_r`: there are `O(R^3)` possible first sites, the two coefficients are bounded, and the displacement sum is restricted to the susceptibility ball of radius r. A union bound over the six formal source pairs includes all repeats and all possible overlaps of the near-pair events. Overcounting only increases this upper bound.

Since `0<=u_R<=w_R` and `G>=0`, `V_(u,R)<=V_R`. Dividing by the **original** `V_R^2`, then using the lower part of MS8, gives

\[
0\le I^{\rm near}_{n,R,\eta}(r)/V_R^2
\le C\chi_r/\chi_R.
\]

The constants depend only on beta and the fixed profiles. They do not depend on the outer box, its reveal order, or the cutoff radius in the stated range. No finite-volume lower bound for `V_(Lambda_n)` is substituted. This verifies the actual normalization and uniformity needed for MS11.

Write `a_eta=I_eta^sep` and `b_eta=I_eta^near`. At each finite n, `0<=b_eta<=B` for every eta implies

`max_eta a_eta <= max_eta(a_eta+b_eta) <= max_eta a_eta+B`.

This verifies the optimization step even when the two maxima occur at different deterministic orders. The finite quantities have the inherited fourth-defect upper bound. For each fixed R,r the inequalities therefore pass to limsups and give MS13. There is no interchange of maximizing orders with an infinite allocation conditional law, and no claim that any sequence of maximizers converges.

## 4. Deterministic mesoscopic radius and the precise conclusion

The only extra actual critical inputs at this step are the spatial infrared bound, which gives `chi_r<=C r^2` for `r>=1`, and `chi_R->infinity`. The latter follows already from the retained critical bubble divergence and `0<=G^2<=G`. No quantitative lower susceptibility exponent is required.

For

\[
r_R=\max\{1,\lfloor\sqrt{\chi_R}/\log(2+\chi_R)\rfloor\},
\]

the expression inside the floor tends to infinity. Thus eventually the maximum with one is inactive, `r_R` diverges, and

\[
\frac{r_R}{R}\le\frac{\sqrt{\chi_R}}{R\log(2+\chi_R)}
\longrightarrow0.
\]

Here `sqrt(chi_R)/R` is uniformly bounded by the infrared estimate. Applying the same infrared bound at the radius `r_R` gives

\[
\frac{\chi_{r_R}}{\chi_R}
\le\frac{C}{[\log(2+\chi_R)]^2}.
\]

There is no circular scale selection: `r_R` is a deterministic function of the original susceptibility, and these bounds hold for every sufficiently large real R. They establish exactly

\[
0\le\Gamma_R-\Gamma_R^{\rm sep}
\le\frac{C}{[\log(2+\chi_R)]^2}\longrightarrow0.
\]

The full and separated certificates consequently have the same liminf, limsup, and vanishing branches. The result is additive. In particular, the error need not be small relative to a certificate that itself tends to zero; a ratio tending to one is not proved.

Every retained ordered source quadruple has pairwise lattice distance greater than the diverging `r_R`, while `r_R/R->0`. Thus scaled source points can still approach partial diagonals. The proof neither retains a fixed separation `epsilon R` nor produces positive normalized mass at such separation. The four endpoints in OF15 have mutual distances comparable to R and therefore survive this cutoff, but their existing exponential finite-energy lower bound still gives only nonvacuity.

Finally `delta_R>=4b_beta Gamma_R>=4b_beta Gamma_R^sep` is retained in its proved direction. No converse `Gamma_R>=c delta_R` or equivalence between the connector certificate and the original fourth deficit follows. A positive liminf of either geometric certificate remains unproved, and none of O1–O5 is closed by this reduction.

## Reading and source boundary

The following were read in this review, with exact materialized blob identities recomputed:

- The entire frozen ordinary-fold interface, 17,588 bytes / 375 lines, SHA256 `99db438802019b51641c47ff12f7f8b2d810cad8fe8c3b7a13aa1833758d76da`, Git blob `cf5f3169f76b13178e109013523be707ff3a531b`, for the exact state, profiles, common past, normalized limsup and witness. This is not a new audit of every separate scalar-prediction source cited by that interface.
- The entire defect `work/smooth-bulk-allocation.md`, Git blob `48198d0e86364ef8c23ef8ec5c84163752fdbd06`, at fixed commit `047b2744f581ba861fe41424c559588792a20d72`. Its finite theorem permits the delta profiles and repeated formal slots used here. The six-partition and coefficient steps needed for MS3 were independently reconstructed; the underlying allocation FKG and standard FK/GKS inputs retain their prior proof status.
- At the author-pinned own snapshot `545da60a15bcc9aa5bd01447194c144b2afbd353`, `work/physical-iic-deficit-interface.md`, blob `4d2714ab3fabe34025249f972edcc2debc9e6768`, PI8–PI11 and the adjacent finite ADC/Panis source attribution; `work/augmented-iic-infinite-overlap.md`, blob `220a6e7cd39fa3f1ea5c415f09727e11613ce8e4`, Section 1's actual bubble-divergence statement and attribution; and `work/selected-bubble-source-scales.md`, blob `52a3cd27eddcf7fa424140b96cbca0f200cf78a4`, Section 1's original-state and infrared-source scope.

The own materialized bytes match those pinned blobs. This bounded review does not claim to have reopened the underlying ADC, Panis or Duminil-Copin–Panis primary papers; their finite switching and critical infrared/bubble facts are retained inputs, not new primary-source proofs. No IIC overlap consequence, selected susceptibility hypothesis, or high-dimensional Gaussian-limit theorem is imported.

No numerical experiment or new checker was used. The evidence for the new reduction is the displayed finite kernel domination, exact cube counts, source summation, uniform maximum/limsup bounds and elementary cutoff estimates.
