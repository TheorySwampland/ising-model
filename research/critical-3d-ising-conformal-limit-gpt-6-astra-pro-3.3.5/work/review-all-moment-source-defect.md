# Independent review of the all-moment source-defect extension

**Unit:** Ising 3.3.5. **Reviewer:** `/root/review_source_defect`. **Authors:** root and `/root/advance_relative_transport`. **Date:** 2026-10-12 UTC.

**Final decision: PASS for the complete frozen v2 identified below, including AM1–AM30 and every unnumbered proof and scope paragraph. No mandatory correction remains in v2.** One necessary zero-energy qualification was identified in v1 and repaired by the authors in v2. This record preserves that finding. It is one complete independent nonauthor AM review; it adds no SD or MT mathematical review vote. The original relative posterior upper and the original three-dimensional non-Gaussian conformal scaling-limit problem remain **OPEN**.

## 1. Exact identity and independence

The reviewer read the entire v1 body and its freeze, audited its proof, reported the zero-energy issue, and then read the entire actual v2 body, its freeze, the author's finding-reception record, and the complete v1/v2 diff. The body was not accepted from an anticipated edit or a summary of an unsaved file.

| Object | SHA-256 | bytes / LF |
|---|---|---:|
| `advance_relative_transport/all-moment-source-defect.md` | `50ef95a05b63613929fa8e60dea87f0531000ec91dd9f1ee793e6acac528f470` | 21,939 / 359 |
| `advance_relative_transport/all-moment-source-defect-freeze.md` | `7e7e5c80196062749c0649f425f9f9e2779f397e6b7fa8539af2c3741a788b19` | 1,763 / 13 |
| **`advance_relative_transport/all-moment-source-defect-v2.md`** | **`2fd52f50591b9e64fcabafb83b2929035ad5566b6f55907a48ed8eb9bfaade2d`** | **22,801 / 359** |
| `advance_relative_transport/all-moment-source-defect-v2-freeze.md` | `d07791f2707eacdccb1a714bbd0b8dd26f10ceb6f32bcf7c1d997d3c61a837ac` | 1,993 / 16 |
| `advance_relative_transport/all-moment-source-defect-author-reception.md` | `52589c995aa8bfded3537a59790b07b591d4f2b4215d3d5eaab5be78e6cf6993` | 2,126 / 19 |

These scratch paths are relative to `/workspace/scratch/d781838df207/`. The v2 freeze records 2026-10-12 07:01:57 UTC. The v1 body was independently checked to remain at its original hash after the v2 revision.

Root supplied the initial scalar-recursion proposal and is an AM coauthor. The named child author supplied the written extension. The reviewer did not develop AM or supply its main proof; identifying a required qualification during independent review does not convert author checking into another review vote. No circulating sixth-tensor draft was read or used in this review.

## 2. Resolved mandatory finding

In v1 AM20 the event was written as

\[
\left\{\sup_{s\le T}\|U_0(d(s))\|_2
\ge4Tu\sqrt{Z_0}\right\}.
\]

At `Z_0=0`, positivity makes the defect tensor zero, but the displayed non-strict event is still `0 >= 0` and has probability one for every u. It cannot satisfy a decreasing bound `C_* exp(-u)` for every u. Thus v1's blanket assertion that the zero-tensor case made all tensor assertions trivial was not sufficient for this particular probability statement. The reviewer immediately reported this required local scope repair to root and the author.

The complete diff confirms the following corrections, with no changed derivation, exponent or constant:

- AM13 uses `nu` only when `Z_0>0`; §3 expressly restricts all normalized arguments to that domain.
- AM20 explicitly requires `Z_0>0`, retaining its existing `T>0` and `u>=0` conditions. At zero energy or zero terminal time it asserts only the vanishing unnormalized tensor and its moment statements, not the displayed tail event.
- The full-record passage in §5 uses the maximal probability estimate only with positive initial normalization, and its zero-energy explanation has the same scope.
- Section 7 explicitly assumes `Z_0>0` throughout, covering `nu`, `xi`, the weighted operator and its norm.
- The opening historical review-status sentence records the v1 finding and pending v2 repair verification.

This resolves the mandatory finding completely. The positive-energy proof already present in v1 remains unchanged and is audited below. The preserved v1 is not described as an unqualified PASS.

## 3. Reused premise and actual source reading

The exact SD body `ac248363561ca8642ebd2c214d5eccf430ffdb4af543f2a54951b7c4bff2ded8` and its complete review `7f74731a0b45802e34d95d44db1bfc7a91b12861921cd7f9348dfe888e375309` were previously read completely and reviewed by this same reviewer in this task. Their identities were checked again during AM review. The inherited active-block covariance cap, positive complete-component log-Hessian, capped-log defect bound, actual covariance filter and original fixed-R construction are reused at exactly that scope; the SD mathematical ticket is not repeated.

That earlier SD review recorded actual reads of NH lines 1–99, 221–273 and 320–410; complete RP; PM §5; complete AO; and the complete existing NH review. The external FKG/DSS/current-decomposition and DE/FD calibration chains remain inherited, rather than freshly re-proved here.

For AM's downstream scope statement the reviewer additionally read the complete PM §6, local lines 553–663, including PM31–PM34 and its final exclusion of a complete-tensor counterexample. The same source has connector-reported blob `ac18ce1658750fbb4e1071f61c1de743b9381451`; the previously established one-extra-terminal-LF cache convention is unchanged. This confirms that the cited two-spin obstruction concerns an actual same-entry comparison, not a failure of the full initial tensor budget.

The exact MT body `4e492bacbab180f1de52b67533ce031530cca14e4f37f42333ddf28383c8c695` and its review `667662d294b55384934d0ca5001602ac3e54f15e58f287caf46f74c3eb1e26f8`, including the exterior-factor corollary in review §11, were previously read completely for the batch-38 reception check. Their hashes were again checked. MT enters AM only as a boundary on a possible later bridge; no MT inequality is required to prove AM4–AM30.

Root `AGENTS.md` had been read completely earlier in this same task. `AGENTS2.md` was not read. No fresh external paper or remote repository ref was fetched for this review, and no entire ancestor proof chain is claimed to have been reaudited.

## 4. AM1–AM11: actual scalar recursion and comparison law

The source `X`, rates q and observation filtration remain the original ones. The coefficient vector `a=QF` and its posterior contraction `a-d=Qc` have not been separately calibrated. Source-free output channels may remain in the observation record; they contribute zero to the relevant derivatives, as in the SD active-block argument. Division occurs only with `q_iF_i>0`, hence `F_i>0`.

Set `b_i=J_i/F_i` and `zeta_i=-grad(c_i)/F_i`. The reused exact covariance filtering equation gives the positive drift of `ell_i=1-c_i/F_i`, while the deficit gradient estimate gives

\[
0\le b_i\le\alpha(1-\ell_i),\qquad
\|\zeta_i\|^2\le4\rho\ell_i(1-\ell_i).
\]

The finite positive current identity supplies strict `c_i>0`, so `0<=ell_i<1` at finite fields. This is pointwise in the same actual record. No sign or drift inequality was obtained by differentiating a covariance upper bound.

For integer p at least two, Itô gives drift

\[
p\ell_i^{p-1}b_i+
\frac{p(p-1)}2\ell_i^{p-2}\|\zeta_i\|^2
\le p\{\alpha+2\rho(p-1)\}\ell_i^{p-1}(1-\ell_i).
\]

For p equal to one the linear Itô formula gives the same stated inequality directly, with no negative power at zero. Bounded finite-spin coefficients justify taking expectations. Thus AM5, including its negative `-lambda_p m_p` term, is correct. Multiplication by the integrating factor followed by induction gives `m_p<=z_p`. The positive convolution then gives `z_p<=A_p t^p`, because `lambda_p A_(p-1)/p=A_p`. If alpha is zero there is no active source defect; when the recurrence is used alpha is positive and every lambda_p is positive.

The p=2 solution is exactly the previously checked SD envelope, with `lambda_2=2 alpha+4 rho`. The deterministic comparison function also equals the CDF of the sum of independent exponential waiting times: convolution with the last exponential has the displayed recurrence and zero initial data. These auxiliaries represent z only and are not a replacement output law.

For rho positive,

\[
A_p=(2\rho)^p\bigl(\alpha/(2\rho)\bigr)_p.
\]

Summing nonnegative exponential-series terms therefore gives the binomial expression in AM9 on its stated theta domain. The rho-zero limit is `exp(alpha t theta)`. Deterministic probability averages of the ell coordinates obey the same bound by convex Jensen, without independence. This does not identify the actual defect with a Gamma random variable.

Under the original valid caps alpha=rho=1, `A_p=(2p-1)!!`. The one-spin actual observation has `ell=tanh^2(t sigma+sqrt(t)Z)`; the stated integrable bound by `(abs(Z)+1)^(2p)` proves the small-time limit by dominated convergence. Thus AM11 verifies sharpness of each fixed integer moment coefficient within the finite adapted class, with no claim about lattice asymptotics or a sharp full-time exponential envelope.

## 5. AM12–AM16: the complete norm and its first moment

The initial linear map retains every ordered observer triple. Its coefficients are nonnegative by the inherited zero-field fourth-cumulant sign, including repeated labels. Hence H is both a Gram matrix and entrywise nonnegative. For `Z_0>0`, gamma is a symmetric probability array and nu is its marginal. Source linearity gives

\[
N_t^2=\sum_{ij}\gamma_{ij}\ell_i\ell_j.
\]

For every real p at least two, convexity with exponent p/2 and then the arithmetic-geometric mean inequality yield

\[
N_t^p\le\sum_{ij}\gamma_{ij}(\ell_i\ell_j)^{p/2}
\le\frac12\sum_{ij}\gamma_{ij}(\ell_i^p+\ell_j^p)
=\sum_i\nu_i\ell_i^p.
\]

This verifies AM14 for its full real range. Applying the scalar moment envelope gives AM15 for integer p at least two. No noninteger z_p has been introduced, and no product of correlated random defects has been factored into independent expectations. The first moment instead uses Cauchy–Schwarz, giving `E N_t<=sqrt(z_2(t))`.

The independent-spin example correctly disproves use of z_1 for the full tensor norm. With n independent spins and original w=q=1, only triples `(i,i,i)` contribute, and `Z_0=4n`. Thus `N_t^2=n^(-1)sum_i tanh^4(h_i)`. For each fixed n, dominated convergence gives the displayed small-time expected norm. The sample fourth-moment average converges to three, and the square roots have uniformly bounded second moments equal to three; they are uniformly integrable in first moment. Their expectations consequently converge to `sqrt(3)`. Choosing a sufficiently large fixed n and then small t disproves `E N_t<=z_1(t)` and proves the claimed universal leading coefficient cannot be lowered. The p>=2 norm sharpness follows separately from one spin, as stated.

For AM16, write a positive homogeneous polynomial as a finite sum of monomials and normalize each coefficient by its value at a. Monomials with zero initial value have zero defect value and are omitted. Convex Jensen with r at least one leaves products of powers of ell. Hölder across the m occurrence slots bounds each expected product by the geometric mean of moments of total order mr, which is an integer by hypothesis. Each is at most z_(mr), proving the formula. A degree-zero polynomial is the trivial constant case with z_0=1. Fixed coefficients are essential; the manuscript does not extend this argument to posterior-dependent coefficients.

## 6. AM17–AM21: nonnegative submartingale and entire-path estimate

Each d_i is a bounded nonnegative submartingale in the actual filtration. Let `V_t=K_0d(t)`. Its coordinates are nonnegative submartingales, and for s<=t,

\[
E[\|V_t\|\mid\mathcal F_s]
\ge\|E[V_t\mid\mathcal F_s]\|
\ge\|V_s\|.
\]

The second inequality uses monotonicity of the Euclidean norm in the positive orthant, not a general monotonicity property of arbitrary signed vectors. It proves the asserted nonnegative submartingale property of N. Its exponential is also a submartingale because the exponential is convex and increasing. In finite experiments `0<=N<=1`, so integrability and the needed stopping/maximal arguments are unproblematic. The processes are continuous.

Doob's Lp factor is exactly `(p/(p-1))^p`, yielding AM17. For p=2, multiplication by Z_0 and the original a<=w comparison give AM18, with constants four and twelve. There is no union bound over observer coordinates.

The exponential norm estimate correctly treats the first moment separately:

\[
E e^{\theta N_T}
\le1+\sqrt3\,T\theta+
\sum_{p\ge2}\frac{(2p-1)!!}{p!}(T\theta)^p
=(1-2T\theta)^{-1/2}+(\sqrt3-1)T\theta.
\]

These numerical constants use the original caps. Taking theta=1/(4T) and applying the nonnegative submartingale maximal inequality gives `C_* exp(-u)` with precisely the displayed C_*<2. V2's `Z_0>0` and `T>0` restrictions resolve the non-strict zero-threshold issue. When u=0 and these parameters are positive the bound is harmless because C_*>1. This is a fixed-positive-coefficient tensor norm tail, not a site maximum or a moving-posterior tensor tail.

For AM21, Minkowski gives

\[
\left\|\int_0^Tg(s)\mathcal T_0(d(s))\,ds\right\|_{L^p}
\le Z_0\int_0^Tg(s)\|N_s\|_{L^{2p}}^2\,ds
\le Z_0A_{2p}^{1/p}\int_0^Tg(s)s^2\,ds.
\]

Raising to the p-th power proves the formula. The deterministic integrable nonnegative weight requirement is sufficient. For g=1 and p=1, under the original caps A_2=3, the bound is the SD value `T^3 Z_0`. The general alpha/rho constant remains A_(2p) as written. The unnormalized moment formula is also valid at Z_0=0.

## 7. AM22 and full-record path passage

The original Gaussian source, full X, variance, lambda_R and rates remain fixed at each prescribed real R. The inherited DE/FD calibration supplies the same original caps in all genuine free boxes. The manuscript does not choose a new source or normalizer after observation truncation.

For a fixed finite observed set, all tilted finite-box moments needed by the defect are finite sums over its observed spin patterns. Their coefficients converge by free-state finite-dimensional convergence and a uniformly summable bounded-source tail. This makes the convergence uniform on compact subsets of the finite field space. A Brownian path has compact range on a finite interval, hence the finite-index defect contractions converge uniformly in time. On the common Wiener reference the entire observation path has the same terminal sufficient statistic, so multiplication of a nonnegative path functional by the actual terminal density L_T is correct.

When observations are exhausted, the displayed expectation of `sum_i sqrt(q_i) sup_(s<=T)|B_i(s)|` is finite. Thus the field tail goes to zero in `C([0,T];ell^1)` almost surely. Tilted bounded-source moments are continuous under that convergence, with their positive denominators bounded away from zero on each compact path. Each fixed source coefficient converges uniformly in time; the deterministic bound `abs(d_i)<=w_i` permits summation of its tail uniformly in time.

The observer Hilbert–Schmidt tail is also controlled uniformly: a spin fourth cumulant is uniformly bounded, so a source contraction is bounded by a fixed-R constant times `sqrt(q_j q_k q_l)`. Its square has a summable triple majorant. In combination, these facts give convergence of the full unnormalized defect tensor in continuous-path Hilbert norm. Source-free and pure-noise channels are not replaced with a different experiment.

On the deterministic right side, initial energies converge by positive-coefficient monotone convergence during observation exhaustion and by fixed-source moment convergence during spin-box exhaustion. For positive limiting Z_0 the normalized paths converge as well. Fatou applied to nonnegative path functionals times the convergent actual terminal density transfers AM6, AM15, AM17, AM19 and AM21. The common likelihood envelope and the terminal-density identification are exactly the inherited fixed-R contract, not an assumed infinite-dimensional filtering equation.

The probability passage handles the non-strict endpoint correctly. For x>0 and sufficiently small epsilon>0, `{N_*>x-epsilon/2}` eventually implies the finite event `{N_*^(n)>=x-epsilon}`. Fatou with the terminal densities gives its finite tail upper bound. As epsilon decreases to zero, these limiting strict events decrease to `{N_*>=x}` and the constants converge to the desired one. At x=0 the displayed bound is trivial. V2 never applies this argument with zero initial normalization. No reverse Fatou, derivative/limit exchange, or uniform-in-R approximation speed is asserted.

The complete-record moment and path bounds are therefore established at every fixed real R, with scale-independent displayed constants. Section 7's moving operator construction returns explicitly to the finite experiment; it is not silently extended to an infinite weighted source-space operator.

## 8. AM23–AM25: the moment-information limitation

For alpha,rho>0, the positive rates lambda_p grow quadratically and their inverse sum converges. Tonelli gives finite expectation of S_infinity, hence almost-sure finiteness. To prove its positive small-time probability, the chosen tail has mean at most t/4, so Markov supplies probability at least one half of tail<=t/2. Independently, each of the first n exponentials is at most t/(2n) with positive probability. Their intersection proves delta(t)>0 for every t>0.

The CDF events for the finite waiting-time sums decrease to the event for their infinite sum, giving `z_p(t) down to delta(t)`. Thus the proposed two-point random variable with mass delta(t) at `1-epsilon` satisfies every exact scalar moment upper bound simultaneously. Nonnegative series then imply all scalar exponential consequences as well. Its inverse moment is exactly

\[
1-\delta(t)+\delta(t)\varepsilon^{-r},
\]

which diverges for every r>0 as epsilon goes to zero. Strictness below one is retained in every member of the test family.

The counterexample is explicitly a test of the information in the moment upper bounds at one fixed time. It is neither an Ising posterior nor a claimed solution of the drift/diffusion assumptions, and it does not refute an inverse estimate using additional structure. Accordingly it does not contradict the actual finite-experiment strict covariance positivity. Its purpose and its limited scope are correct: the proved moment hierarchy alone cannot pay an inverse normalization or justify discarding an exterior or shared-output likelihood factor.

## 9. AM26–AM30: initial Gram normalization and actual moving remainder

This section now assumes the finite experiment and positive Z_0 explicitly. Every retained source column a_i>0 has q_i>0. The triple `(i,i,i)` contains coefficient `2 q_i^(3/2)` of source sigma_i because a zero-field single spin has fourth cumulant -2. Consequently

\[
(Ha)_i\ge H_{ii}a_i\ge4q_i^3a_i>0.
\]

Thus nu_i is strictly positive on the prescribed source support, and its square root can be divided by. No inverse of H is taken, and no invertibility of the complete Gram matrix is needed.

The matrix `M=A_0^T A_0` has entries `gamma_ij/sqrt(nu_i nu_j)` and satisfies `M sqrt(nu)=sqrt(nu)`. It is symmetric, entrywise nonnegative and positive semidefinite. The positive weighted Schur bound gives norm at most one; the displayed nonzero eigenvector gives norm at least one. Hence `||A_0||op=1` exactly. This retains every source cross term and is not a comparison to an individual initial entry.

The diagonal map in AM26 takes xi to d exactly, proving both identities in AM28 samplewise. For every integer k>=2,

\[
\|\xi\|^k=(\sum_i\nu_i\ell_i^2)^{k/2}
\le\sum_i\nu_i\ell_i^k,
\]

so its moment bound and its positive-orthant submartingale argument have the same constants as before.

Write the moving operator norm as `K_t=||A_t-A_0||op`, as in the manuscript. Its scalar initial value zero is distinct from the earlier section's notation `K_0b=U_0(b)` for the fixed linear map; the initial-value statement in §7 refers to this newly defined scalar norm. From the exact identity,

\[
\|(U_{h(t)}-U_0)d\|^2
\le Z_0 K_t^2\|\xi\|^2.
\]

Apply Hölder with conjugate exponents p and p' to these two actual random factors, assigning exponent p to `||xi||^2`. The result is exactly

\[
E\|(U_{h(t)}-U_0)d\|^2
\le Z_0 z_{2p}(t)^{1/p}
 (E K_t^{2p'})^{1/p'}.
\]

The polynomial envelope supplies the factor `A_(2p)^(1/p) t^2`. The p=1 statement means an essential bound for K_t and the z_2 moment, not a finite p' moment with an undefined conjugate exponent. Cauchy–Schwarz with an arbitrary square-integrable random Y gives AM30 with the square roots and exponents displayed there. Neither use factors an expectation by an independence assumption: K, xi and Y may all depend on the same record.

Every fourth-cumulant coordinate is bounded in a fixed finite graph and every retained diagonal normalization is a fixed positive number, so the operators and moments here are well-defined. This supplies no common bound uniform over graphs, rate/source profiles or the original physical scale. In particular `K_0=0` and the exact initial operator norm do not pay the expectation left on the right side of AM29.

## 10. Remaining scope and execution

The reviewed result supplies all fixed integer moments and path tails of the actual source defect in the **initial** tensor, plus a correctly normalized sufficient operator remainder. It does not supply the actual moving-operator moment, a comparison for `U_h(w)` outside the observed source support, or the remaining fifth-cumulant and other PM balance terms. The PM same-entry obstruction is quoted at its correct scope. MT's annealed zero-field law and its exterior partition ratio remain separate from the actual shared-output posterior. The original relative upper and the full conformal scaling-limit goal remain open.

All mathematical checking was analytic. No simulation, enumeration, symbolic program, numerical quadrature or fitting supplied evidence. Tools read sources, compared versions and checked file identities; the reviewer wrote only this requested scratch review. No frozen body, freeze, source manuscript, repository file, other unit or remote object was modified by the reviewer.

The author-side interrupted handoff was not treated as evidence of a saved v2. The actual v2 file, freeze and reception were read and hashed after they existed. All v1 and v2 proof reads were complete without output truncation. This review was read back completely after writing, and both body hashes were checked again to remain at the identities in §1.

**Final disposition: one complete nonauthor AM v2 PASS at SHA-256 `2fd52f50591b9e64fcabafb83b2929035ad5566b6f55907a48ed8eb9bfaade2d`. The v1 mandatory scope finding is closed by the checked minimal revision. Remaining mandatory correction: none. New SD/MT votes: zero. Original problem: OPEN.**
