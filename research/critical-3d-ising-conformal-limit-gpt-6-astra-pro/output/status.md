# Research status

Updated 2026-10-03. The [fixed critical-lattice target](../input/problem.md) remains unresolved. This unit has not established pure-power normalization, unique full field convergence, non-Gaussianity or special conformal covariance for the specified model.

## Latest: direct order for the physical fourth-defect contrast

The [direct-contrast theorem](../work/defect-preserving-channel-order.md) retains Delta=Var E[MM'|Y]-Var E[M^2|Y] for a nonnegative source M and independent coordinate observations of the replica overlap. The two rotated source squares have increasing/decreasing conditional overlap means. Conditional FKG therefore makes their exact local contrast gain nonnegative:

\[
 \Delta(O,Y_i)-\Delta(O)=\mathbb E_O[W_i F(m_i^2)],\qquad
 W_i=c_{o,i}^2-c_{e,i}^2\ge0.
\]

For a binary channel of squared reliability q_i, F(m_i^2)=q_i/(1-q_i m_i^2). All same-coordinate strength derivatives are nonnegative with the other channels fixed. These signs permit the complete Gaussian/binary channel bracket to be applied to Delta ITSELF, not merely to its individual terms. General differences of information inequalities and nonlocal readouts are not covered.

For V=E M^2 and D_4=3V^2-E M^4, all these contrast values lie in [0,D_4/2], with D_4/(2V^2)<=1. At homogeneous inverse-bubble strength, define F_B(alpha)=Delta_binary(alpha/B)/V^2 and G_B(alpha)=Delta_Gaussian(alpha/B)/V^2. The new finite estimate is

\[
 \int_0^T |F_B(\alpha)-G_B(\alpha)|\,d\alpha
 \le\frac{7T^2}{B}\frac{D_4}{2V^2}\le\frac{7T^2}{B},\qquad B>6T.
\]

The proof uses exact channel order and a translation bound for bounded monotone curves. It has no dimension-error sum, posterior-field tail cutoff or assumed continuity modulus. It is an integrated, not pointwise, information discrepancy. For B_N tending to infinity the two scalar curves have common Helly subsequential limits in local L1 and at continuity points. This does not establish uniqueness or a nonzero limit.

The previously checked critical free-state bubble estimate B_N>=c sqrt(log N) applies to growing FULL observation cubes in the INFINITE critical state. It makes the integrated discrepancy O_T((log N)^(-1/2)), uniformly over nonzero finitely supported nonnegative sources. No equality between finite-free-cube laws and infinite-state marginals is used. A positive lower bound on the normalized contrast area would imply a normalized fourth-defect lower bound; that positive-area estimate remains unproved.

The exact fixed-volume response along q_i=lambda a_i is Delta=lambda A_a-lambda^2 S_a+O(lambda^3), with S_a=sum_(i<j) a_i a_j(2 C_ij F_i^2 F_j^2+d_ij^2) and 0<=S_a<=3 Lambda_a A_a. This is not a uniform remainder estimate. Already one Ising edge at tanh K=4/5 gives a negative third derivative along the simultaneous-strength ray at q=4/5. Thus same-coordinate derivative positivity does not justify an all-strength ray-derivative sign. The example is not a small-noise or critical-model counterexample.

## Common-posterior route retained

The [common-posterior identity](../work/common-posterior-bochner.md) exactly combines the arithmetic generator's pair and diagonal contributions into one posterior covariance Sigma(u)=Cov(X|U=u) at the SAME full output. With D=diag(sqrt(q_i)/(1-q_i)), R=diag(1/(1-q_i)) and signed derivative vector g,

\[
 \|Af\|_2^2=\mathbb E[g^T(R-D\Sigma(U)D)g]
             +\sum_{i\ne j}\mathbb E(\partial_i\partial_j f)^2.
\]

A lower bound rho E(f) on the first term for every f gives full gap rho and, under inversion symmetry, even gap 2rho. A simultaneous posterior operator bound is sufficient. An ordinary average of Sigma cannot replace its random-gradient-weighted form; the previous exact Ising guard remains valid. This batch does not bound that form on the critical inverse-bubble window.

The [forest](../work/tree-binary-even-gap.md) and [tree-partition](../work/bag-tree-replica-quotient.md) envelopes supply the criterion on their stated classes. Their weighted envelope norm at most 1/4 gives a complete even gap at least 3/2. The [two-row ladder](../work/strip-binary-even-gap.md) has the all-length q=1/64 bound 7520/3969. The finite cubic-cell certificate at tanh K=1/3 and q=1/16 gives a gap greater than 943/500. These do not establish a critical-volume theorem.

A path of bags with width w and interface mass k has envelope capacity w cosh(2k), independent of length and overlapping-loop count. Its coordinate-plane application to an N-cube gives an envelope of order N^3 while the physical critical B_N is at most C N. The width loss remains; new channel-order statements do not remove it. The [global loop-factor approach](../work/loop-corrected-binary-gap.md) likewise retains its exponential bulk limitation.

## Other retained results and exact scopes

The [binary flow](../work/binary-spectral-flow.md), q I'(q)=E_q(f_q), and its even-gap non-Gaussianity criterion still require the stated source ratio and a full critical gap. The [source inverse](../work/binary-ising-source-reduction.md) is exact on all even subsets, but its source-sensitive uniform bound is missing. The [square-free theorem](../work/squarefree-source-bound.md) exactly cancels independent spectators, yet its termwise majorant fails on collective stars.

The [polynomial hierarchy](../work/polynomial-cumulant-hierarchy.md), [quadratic theorem](../work/quadratic-overlap-information.md), and [pure fourth-cycle bound](../work/overlap-fourth-cycle-control.md) retain their distinctions among finite-degree projection, pure overlap tensors and mixed source tensors. Their [critical tensor application](../work/critical-fourth-cycle-scales.md) does not control the complete source posterior. Earlier covariance-domain, amplification, readout, completion and graph-transfer results remain in their linked notes. They were not retrospectively independently certified by this batch.

## Verification and immediate task

The new standalone [checker](../checks/check_defect_channel_order.py) passes ten graph cases, 1,684 original replica-pair checks, nine complete BMS contrast brackets, 181 conditional gain-sign checks, 56 exact gain identities, 724 same-coordinate derivative checks, 20 origin-coefficient identities, 63 source-pair inequalities, 252 rational scale-endpoint checks and 24 discontinuous shift-integral checks. It separately certifies the simultaneous third-derivative guard. See [report](defect-channel-order-checks.json), [self-review](../work/review-defect-channel-order.md), and [ledger](../work/defect-channel-ledger.md).

The final script is run twice with byte-identical reports. All acceptance tests use integers and fractions; no Gaussian quadrature or eigenvalue tolerance is used. The all-size order and L1 estimates follow from the written analytic proofs. The critical bubble input was rechecked in the primary source. Earlier executable suites were not rerun. No independent-agent, proof-assistant or literature-wide novelty claim is made.

A uniform positive contrast-area estimate, a direct lower response estimate, or the existing common-posterior gradient/spectral criterion could advance non-Gaussianity. None is completed for the critical bulk model. Full scaling-limit construction and special conformal covariance remain separate obligations. All changes stay within this continuation unit; the predecessor and repository-level files are unchanged.
