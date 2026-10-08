# Independent review: spatial FK shape

Unit Ising 3.3.9, batch 05. Reviewer: root, not the author of the reviewed derivation. Object: complete `work/fk-shape.md`, mathematical freeze SHA-256 `03274888ac16b74f3f1b2cda9b1a8ebb911b23f6df35b60508c715585efb5176`, Git blob `204788830f529a51860a84275b621bda7d6bbf82`, 22,616 bytes. The full proof and its source/scope sections were read. **PASS for FS1--FS30 and their stated qualifications.** No mathematical revision requested at this freeze.

## Finite mixed-moment argument

The same physical FK cluster is selected from the edges for every probe. At fixed edges, all source-profile coefficients are nonnegative, and every surviving fair-sign monomial has an even count of each cluster. Retaining just the selected cluster deletes nonnegative terms from each mixed fourth moment. This proves FS6 even for overlapping sources and repeated physical sites. Edge-dependent selection does not affect the independent fair colors.

The total-source fourth expansion contains every `i,i,j,j` difference with coefficient six. All other differences are also nonnegative, so FS7 pays their sum once. Applying the already proved scalar retained-cluster estimate to the *total* source and its actual variance gives `v^2 Psi(r)`; there is no unproved Lee--Yang assertion for the projection.

For the selected cluster, Cauchy--Schwarz on `A_i^(3/2) A_j^(1/2)` and `A_i^(1/2) A_j^(3/2)` bounds its `2,2` moment by the geometric mean of its `3,1` and `1,3` moments. FS6 and the ordinary four-spin Lebowitz inequality bound each of the latter by `3 rho_ij`. The original `2,2` Wick term is `1+2 rho_ij^2`. The resulting gap is exactly `(1-rho_ij)(1-2 rho_ij)`.

Every mixed fourth cumulant of nonnegative Ising sources is nonpositive by the same ordinary four-spin inequality. Expanding the total fourth cumulant and retaining only the six `i,i,j,j` occurrences is therefore in the correct direction. The denominator is `v=m+2 sum rho_ij`; its upper bound produces precisely

\[
c_m(\rho)=\frac{3(m-1)}m\frac{(1-\rho)(1-2\rho)}{[1+(m-1)\rho]^2}.
\]

No general higher-Ursell sign or coupling-monotonicity assertion is used.

## Constants and direction of the conclusion

The reviewer checked the exact integer comparison `8*8973018-17*4024036=3375532>0`, so the four-probe coefficient exceeds `17/8`. The general Ising bound `K<=2` then forces `Psi(r)>1/8`. The function `Psi` is increasing on `[0,1]` and `Psi(1/1024)<27/256<1/8`. Thus the strict residual lower bound `r>1/1024` follows. Choosing the largest total cluster mass minimizes this residual; the conclusion applies to that choice and hence every other edge-measurable single-cluster choice.

For two probes, `c_2(1/4)=9/25`. Two error payments bounded by `27/256` leave `477/3200`. The first-zero conversion uses `K<=6/y_1^2`, giving `y_1<=80/sqrt(159)` with the correct inequality direction. That is a conditional certificate. The four-probe residual *lower* bound does not prove its two-probe residual *upper* premise.

FS22 follows from conditional centering of the discarded signs and the second-order bound on `exp(iu)`. Its Fourier coefficients may have either sign. As the manuscript states, its upper error estimate cannot be reversed, and residual variance alone does not force a negative cosine transform.

## Actual lattice and all real scales

The four source centers are related by signed coordinate permutations, which preserve the lattice, the centered free cube and the chosen symmetric bump. This proves exact equality of the four variances at every real source scale; no noninteger lattice translation is asserted.

The plateau argument counts a uniformly positive order `N^3` number of integer pairs at each displacement up to `floor(aN/2)`, uniformly in the fractional source center. The already audited sliding susceptibility comparison then compares that smaller susceptibility from below with `chi_ceil(N)`. Together with the support count, this establishes FS25 with constants independent of the center and of `D`.

For distinct bumps, the separation is at least `(D-2)N`, which exceeds `6 ceil(N)` for `D>=16`, `N>=1`. The inherited pointwise bound therefore gives the `A_g/D` correlation ratio. In the finite cube, each reflected separation is at least `2[R-(D+1)N]`; the required scale is the actual inner distance `L-D-1`, as used in FS27. After a one-half variance capture, finite cross covariances are bounded by the original infinite ones through GKS, yielding `2A_g/D`. The order of choices—fixed `D`, then fixed `L`, then all sufficiently large real `N`—is valid.

At fixed real `N`, the source support is finite. The monotone free FK partition on that finite set stabilizes along exhaustion, and every cluster-mass expression is bounded by the fixed total source mass. This passes the finite statement to the specified infinite free state. Alternatively, the finite-partition proof can be applied after the limit. The strict numerical margin survives because the limiting correlations satisfy the same upper threshold. The proof needs no newly constructed infinite-current law.

## Scope of verification

The reused source inputs—ordinary four-spin positivity, the sliding infrared susceptibility comparison, its pointwise consequence and the reflected boundary estimate—were already proved and independently audited in earlier batches. This review checks their exact use, not a new claim to have reread their entire source literature. Peer 3.3.7's newly read notes are background only, with their hypotheses and blob identities recorded by the author; no new peer theorem is a hidden premise.

The review is analytic and includes the displayed rational constants. No simulation, fitted exponent, finite scan or rerun of an earlier check was performed. This is a theorem about spatial cluster variance at the stated source. It supplies neither a positive limiting fourth deficit nor any of the still-unproved pure-power, unique scaling-limit, OS or full Möbius requirements of the complete problem.
