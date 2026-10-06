# Self-review: native path capacity and the original fourth defect

Ising 3.3.1. Research date: 2026-10-06. Baseline: `21bffd256553e5c1d07b0ba5a71c80418b238a84`. This is a mathematical self-review of `native-path-capacity-defect.md`, accompanied by independent exact spin/current oracles. It is not independent-agent, external-referee or formal verification.

## Original probability law and adopted comparison

The first component is the marked ODD component of a single original w-sourced current. The second is an independently drawn full-H augmented component with source v. The exact source-pair probabilities retain G and their own V_w,V_v; this independence is only in the auxiliary native/augmented experiment, not a claim about the two components of an original physical union.

The only peer comparison used as a premise is the finite upper inequality theta_na<=2delta-delta^2. Its complete relevant argument was read at the pinned commit and rederived in Section 2: full-record avoidance contains a^2, physical nonmeeting contains ab and the actual surviving-variance factor, and 0<b<=1 plus Cauchy--Schwarz gives the upper comparison. Even-partition log-supermodularity is not needed for this upper-only argument. GKS is still needed for 0<=ell<=1 and the later covariance comparisons. Independent even crossing counts and the V_D=0 branch are retained. No proof of theta_aa<=Cdelta is implied.

## Capacity direction and local geometry

The trial capacity uses the FULL-H covariance, not an assumed Dirichlet covariance on a deleted domain. The second-moment variable is c_x/F_v(x) times the augmented visit indicator. Zero-F sites are removed only after noting that this cannot increase the denominator. The diagonal is kept, and C_H<=V_v is independently checked. The factor 1/4 in the defect certificate comes from two distinct factors of 1/2: the same-domain second-moment hitting bound and theta_na<=2delta.

A native component with distant marks necessarily connects them in the finite nearest-neighbor graph. The construction stops a selected path at its first exit FACE, then uses one point per level of a signed coordinate. The selected points, not every point indexed along the path, are mutually separated by their level differences. They remain in a fixed local cube even when the remainder of the native component makes a large excursion. No localization theorem, probability lower bound for a preset path, or random-domain regularity theorem enters this step.

The two-point finite bound retains the UNCONDITIONED weight of the chosen ordered pair event. It is not divided by the probability of that event. This prevents converting a rare long source pair into a spurious order-one signal.

## All-scale critical calculation

Choose a fixed positive plateau of the original f, two separated cubes A_N,B_N inside it, and r=floor(alpha N), alpha<=1/20. The first-exit segment stays in U_N; every site there sees a radius-r positive source cube. The potential is therefore at least m chi_r. The two cubes give at least m^2(2r+1)^6 g(10r) raw source-pair mass, using the LOWER MMS direction with the L1 norm. Their max-norm gap is at least 2r.

The finite proof is first applied in genuine outer free boxes with their actual spin covariances. The infinite axial g is only an UPPER bound for their two-point kernel, by GKS and MMS in the infinite lattice. The lower source potential is used only after fixed-N finite-spin passage. This avoids assuming MMS in an off-center finite free box or prematurely replacing its source law. All minima and source sums are finite at this stage.

The variance upper bound V_N<=C_f N^3 chi_N and the reverse fixed-ratio susceptibility comparison chi_r>=K^-1(r/N)^2chi_N follow from the named sliding infrared theorem. They are all-scale statements at beta_c in d=3, not regular-scale selections. In the explicit lower bound, r^7 chi_r^2/V_N^2 leaves a constant times N, after the fixed alpha factors; 10r<=N lets g(10r) be replaced from below by g(N). The final denominator is 1+2sum_(j<=N)g(j). No pointwise power law is used in the theorem.

Under a two-sided power p>1 the axial sum is uniformly finite; the lower bound is N^(1-p). At p=1 the denominator has a logarithm, and no positive constant follows. Close to p=3/2 the peer's independently recorded boundary bound is stronger; the comparison of exponents does not enter the new proof. It remains a vanishing lower bound at every fixed p>1.

## Separated-label consequence

For a close pair of labelled marks, the four-point bound is used with a CROSS pairing. The other two source sums then produce p_N(x)p_N(y), where p_N=w_N F_N/V_N is the one-mark marginal of the true pair law. Under the two-sided power, max p_N<=C N^-3. Removing all six close pairs costs C((s+1)/N)^3. Equating this with a small fraction of the new N^(1-p) bound gives s=aN^((4-p)/3). The separation is mesoscopic, not a fixed positive continuum separation. Repeated labels are counted in the loss rather than deleted from the model.

## Executed finite and algebraic checks

The pinned pre-existing oracle was not modified. Its SHA-256 is verified by the new script before use. Eight finite models give exact spin mixed fourth deficits, independent original physical-current meeting sums, independent native/augmented laws, one-/two-visit checks, trial capacity bounds, and first-exit transversal energy comparisons. Full integer current multiplicities are analytically summed in exact zero/positive-even/odd classes. The general count-resolved source factorization is a proof, not a claim of enumerating infinitely many states.

The run contains 97 native records, 23,588 augmented class states, 201,348 original physical class states, 435 capacity checks, and 94 native path-energy checks. A separate exhaustive walk routine verifies 11,980 transversals with winding, loops and backtracking. Finite models include hidden source-free vertices, distinct sources, repeated marks, zero couplings and disjoint source components. These are regression coverage, not statistical evidence for a critical exponent or infinite-volume estimate.

Three negative controls are preserved: deleting the covariance diagonal yields a false probability lower bound 4/3; using index distance along a winding square path underestimates its exact energy; and independent w/W endpoint sampling gives 1/4 where the true ordered source-pair mass is 3/16. None is corrected by relaxing a tolerance.

## Remaining research obligation

The missing N^(p-1) between forced line capacity and the N^p capacity scale is genuine. Neither the number of path vertices nor the all-order total-mass transport from the preceding batch establishes the additional branching or energy spread. A positive limit needs an original-law capacity lower bound on that stronger scale, or a different spatial mechanism. The current conditional power consequence, all-scale correlation relation and mesoscopic separation do not complete O3, and they do not address fixed normalization, full convergence or conformal covariance.

Only new Ising 3.3.1 files are written. Other units remain read-only, equal-status sources. Ordinary Git was attempted and failed to resolve github.com. A complete checkout has not been obtained, so the full consistency checker and central generated-view regeneration are not claimed. No validation rule or historical checker was changed. Publication status and hash read-back are recorded after the branch update, not predicted here.
