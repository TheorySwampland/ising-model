# Root review of the native-path capacity theorem

Date: 2026-10-06. This review concerns native-path-capacity-anchor.md and its composition with weighted-radial-moment-growth.md. It checks a new lower-bound route, using previously audited finite native/augmented comparison as an input. No other unit is modified or treated as a higher authority.

## What was independently checked

The research lead read the complete finite capacity proof, its critical-lattice application, all source/outer-volume limit steps, the conditional power-envelope statement, and the admissible-geometry obstruction. The primary Aizenman–Duminil-Copin paper was reopened at arXiv:1912.07973v4, Lemma A.1 and Proposition A.3, equations (A.10)–(A.16), together with the finite proof. The argument is not inferred from the paper's four-dimensional main theorem.

For a fixed pair of source marks a,b, source switching sends the event of visiting x,y under the sourced-plus-vacuum ensemble to a pair of sourced currents sharing x. The double-vacuum component of y, on its nonconnection event with x, has exterior density ratios α,γ in [0,1]. Its source-pair record density is αγ. The elementary inequality αγ≥α+γ−1 gives the connection upper bound, including the subtraction of the double-vacuum connection G(x,y)². Smearing with the original source weights yields

\[
q(x)=F_x^2/V,
\qquad
q(x,y)\le[2G(x,y)F_xF_y-G(x,y)^2F_x^2]/V.
\]

The swapped x,y inequality is also valid. The simpler two-visit bound follows by dropping a nonnegative term. In the sharper quadratic version, symmetrizing F_x/F_y and using its arithmetic mean lower bound gives L=2G−G² entrywise. Positivity is needed only on nonnegative test vectors; the proof does not assert that L is a positive-semidefinite matrix. Since G≤L≤2G entrywise, every nonnegative capacity denominator is positive and the sharpened bound is at least as good as the simpler one.

Repeated labels retain their marks. When a=x or b=x the corresponding canceled pair-source ratio is one on the nonconnection event. The case a=b with x distinct retains two equal ratios which need not be one. This wording distinction was also identified in the separate source review and corrected before freezing the final proof; the displayed identities themselves cover both cases.

## Adaptive query and source averaging

For an observed native odd component S, choose any v≥0 supported on S and apply the second-moment inequality to Z=Σ(v_x/F_x)1_{x∈K}. The full-domain augmented K is independent of the complete native record. Hence conditioning and then optimizing over v changes neither the native law nor K's source distribution. It gives

\[
\theta\ge\frac{1}{2V}\mathbb E\operatorname{Cap}_{G}(F;S),
\qquad
\delta\ge\frac{1}{4V}\mathbb E\operatorname{Cap}_{G}(F;S).
\]

The second inequality uses the already adopted finite θ≤2δ−δ²≤2δ, not a comparison involving two augmented components. The variational supremum on a finite graph is measurable and can be taken on a compact simplex.

A native odd component with distinct source marks contains an ordinary nearest-neighbor path between them. First visits to successive ℓ∞ shells about the first mark satisfy |x_i−x_j|∞≥|i−j|. This is enough to upper bound their G-energy by (d+1)[1+2Σ_(j≤d)Γ(j)]. It imposes no localization condition on the remainder of the native component. The same statement for a repeated mark uses one vertex.

The source average has two distinct variance factors: one in the finite capacity-to-defect bound and one in the ordered-pair sampling law. Keeping both yields m⁴χ_R²/(16V_L²) in the finite equation (4.6). Restricting to a positive plateau supplies order N³ choices of the first mark. The variance upper bound V≤C_fN³χ_N and the correctly directed fixed-ratio sliding inequality χ_R≥c_fχ_N cancel the susceptibility factors and produce the displayed N^(−3) displacement sum. No positive fraction of source pairs at macroscopic separation is assumed.

## Order of limits and Schwartz sources

For every fixed real N, truncate the positive Schwartz source to the outer free box H_L. Absolute summability bounds all needed spin moments through degree four. The source fields F_(L,x) increase to the infinite-state fields, and only finitely many possible shell vertices lie in the fixed positive plateau. A common threshold L(N) therefore supplies the finite lower potential on those vertices. Finite free correlations upper bound the path energy by the infinite G before taking limits. Only deterministic finite sums and spin moments are passed as L→∞. There is no limit assertion for an infinite current component and no exchange of N with L.

The elementary intrinsic-distance bound uses χ_r≤C(1+r)² at r of order sqrt(χ_R), thereby deriving rather than assuming a source separation scale. The direct axial-growth consequence also checks out. The strongest unconditional estimate comes from the separately proved A₃(N)/N^(9/4)→∞ and the shell grouping against q(3j):

\[
N^{3/4}\log(2+N)\,B_{f,N}\to\infty.
\]

The consequence p_(1,N)≥B_(f,N)/3 gives the first normalized Lee–Yang zero bound r_(1,N)=o(N^(3/8)sqrt(log(2+N))). It remains compatible with B→0 and r₁→∞.

Under a genuine all-scale two-sided power envelope G(z)≍(1+|z|)^(-p), 1<p≤3/2, the path energy is summable and the displacement sum gives B≥c_fN^(1−p). This premise is kept conditional. No native mass estimate or bubble estimate is needed for that proof.

The attached cube-cycle-plus-path geometry is a legitimate odd parity component: the attachment point has odd degree three, the remote endpoint degree one, and all other occupied vertices degree two. Its size and diameter do not force the capacity scale N^p. The capacity subadditivity argument uses nonnegative cross-energy, while the cube estimate uses the lower power envelope. Its finite realizability is not a probability lower bound under the critical native law.

## Exact finite verification and its limits

The lead independently implemented check_native_capacity.py. The current sum is exact: each edge class is zero, positive even, or odd, with respective weights 1, cosh K−1, sinh K. Multiplication by a common denominator converts all weights to integers for the selected rational hyperbolic couplings. Complete integer multiplicities are therefore summed, not truncated.

Five finite graph cases cover a path, a heterogeneous square with a cycle, a partially sourced star, an isolated zero-source vertex, and a zero coupling. Independent spin sums and source-current sums agree. The checks compare the physical fourth defect to two-source current meeting, the native/independent-augmented collision probability, one- and two-visit formulas including repeated query labels, the retained subtraction, ordinary and sharpened capacity quotients, and the adaptive native average. The report records 1,115 exact rational checks. Three explicit nonnegative test vectors per set are checked; this is not a numerical solution of the capacity optimization.

A second investigator read the implementation and its report without repeating unchanged computations; the independent review is preserved separately. These finite checks supplement the written proof. They use no numerical βc, simulate no critical scaling limit, and certify no missing macroscopic capacity quantile.

## Decision

The capacity theorem, its weighted-moment composition, and their stated conditional and unconditional consequences pass this review after the repeated-label wording correction. The persistent non-Gaussian anchor, low-root convergence, fixed pure-power amplitude, full field law, and conformal hierarchy remain open.
